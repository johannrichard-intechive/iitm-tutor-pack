"""Scrape the IITM BS portal into an organised, Claude-ready study pack.

For every course on your dashboard, for every week, it saves:
  - worksheets (question sets): every question, its options, images and a screenshot,
    plus the answer key when the portal shows one (sets you submitted, or closed ones);
  - lessons: objectives, transcript text, video link and any linked files;
  - Google Drive resources linked from the course (transcripts, slides, quiz papers).

What it presses on the portal:
  - "Review" on submitted sets.
  - "Start Assessment" / "Resume Assessment" on ungraded sets, and on graded sets whose
    deadline has passed, then the question-number buttons to move between questions.
  - Never an answer option, "Clear Selection", "Flag for review" or "Submit Assessment".
  - Graded sets that are still open are skipped and listed in INDEX.md.

Output:  courses/<Course>/week_NN/{worksheets,lessons}/...  and  claude_upload/<Course>_week_NN.md
Resume:  progress is kept in courses/<Course>/manifest.json; a re-run skips finished items.
         Use --redo to scrape finished items again (e.g. after submitting, to add answer keys).
Needs:   Chrome running with --remote-debugging-port=9222 and the portal signed in.
"""
import argparse, json, re, sys, time, traceback
from collections import Counter
from pathlib import Path
from urllib.parse import urlparse, parse_qs
from playwright.sync_api import sync_playwright
import scrape_worksheets as w

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parent
COURSES = ROOT / "courses"
UPLOAD = ROOT / "claude_upload"
DEBUG = ROOT / "debug"
LOG = open(ROOT / "scrape_portal.log", "a", encoding="utf-8", buffering=1)
FAST = 10000  # ms to wait for any one thing before giving up on an item
MAX_FILE = 50 * 1024 * 1024


def log(*a):
    line = time.strftime("[%H:%M:%S] ") + " ".join(str(x) for x in a)
    print(line, flush=True); LOG.write(line + "\n")


# ---------- page scripts -------------------------------------------------------------

# Shared text converter: KaTeX -> LaTeX, images -> {{IMG:url}}, code -> fences, tables -> rows.
TXT = r"""
const scratch = document.createElement('div');
scratch.style.cssText = 'position:fixed;left:-99999px;top:0;width:900px';
document.body.appendChild(scratch);
const txt = e => {
    if (!e) return '';
    const c = e.cloneNode(true);
    c.querySelectorAll('.katex-display').forEach(k => {
        const a = k.querySelector('annotation'); k.replaceWith(a ? '\n$$' + a.textContent + '$$\n' : k.textContent) });
    c.querySelectorAll('.katex').forEach(k => {
        const a = k.querySelector('annotation'); k.replaceWith(a ? '$' + a.textContent + '$' : k.textContent) });
    c.querySelectorAll('img').forEach(i => i.replaceWith(' {{IMG:' + i.src + '}} '));
    c.querySelectorAll('pre').forEach(p => p.replaceWith('\n```\n' + p.innerText + '\n```\n'));
    c.querySelectorAll('tr').forEach(r => r.replaceWith('| ' + [...r.children].map(x => x.innerText.trim()).join(' | ') + ' |\n'));
    c.querySelectorAll('a[href]').forEach(a => a.replaceWith((a.innerText.trim() || 'link') + ' <' + a.href + '>'));
    scratch.replaceChildren(c);
    return c.innerText.replace(/[ \t]+\n/g, '\n').replace(/\n{3,}/g, '\n\n').trim();
};
"""

# One question in the attempt (paged) view.
ATTEMPT_Q = "() => {" + TXT + r"""
    const left = document.querySelector('.unit-pane [topleftcontent]') || document.querySelector('[topleftcontent]');
    const right = document.querySelector('.unit-pane [toprightcontent]') || document.querySelector('[toprightcontent]');
    // The panel holding .question-label has the question; the other one (if any) has shared context.
    const blocksOf = p => p ? [...p.querySelectorAll('.backend-html')]
        .filter(b => !b.closest('button.choice, legend')).map(txt).filter(Boolean) : [];
    const qOnRight = !!(right && right.querySelector('.question-label'));
    const blocks = blocksOf(qOnRight ? right : left);
    const intro = qOnRight ? blocksOf(left).join('\n\n') : '';
    const btns = right ? [...right.querySelectorAll('button.choice')] : [];
    const roles = new Set(btns.map(c => c.getAttribute('role')));
    const choices = btns.map(c => ({letter: txt(c.querySelector('.choice-letter')),
                                    text: txt(c.querySelector('.choice-text')), answer: false}));
    const typed = right && right.querySelector('input[type=text], input[type=number], input:not([type])');
    const code = (right || document).querySelector('textarea, .monaco-editor, .cm-editor, .CodeMirror');
    const type = roles.has('checkbox') ? 'Multiple choice (select all that apply)'
               : roles.has('radio') ? 'Single choice' : btns.length ? 'Choice'
               : code ? 'Code / long answer' : typed ? 'Typed answer (numeric / short text)' : 'Other';
    const extra = right && !btns.length && !qOnRight ? txt(right) : '';
    const out = {label: txt(document.querySelector('.question-label')), marks: txt(document.querySelector('.question-marks')),
                 prompt: blocks.join('\n\n'), type, choices, expected: '', intro, extra};
    scratch.remove();
    return out;
}"""

CHIPS = """() => [...document.querySelectorAll('.assessment-paginator button.chip')]
    .map(b => b.getAttribute('aria-label') || '').filter(l => /^Question \\d+$/.test(l))"""
CLICK_CHIP = "n => { const b = document.querySelector(`.assessment-paginator button.chip[aria-label='Question ${n}']`); if (b) b.click(); return !!b }"

# Lesson / video / resource page.
LESSON = "() => {" + TXT + r"""
    const u = document.querySelector('.unit-pane .unit-body') || document.querySelector('.unit-pane');
    const out = {text: txt(u),
        links: [...(u || document).querySelectorAll('a[href]')].map(a => ({text: a.innerText.trim(), href: a.href})),
        frames: [...document.querySelectorAll('.unit-pane iframe, .unit-pane video')].map(f => f.src || (f.querySelector('source') || {}).src).filter(Boolean)};
    scratch.remove();
    return out;
}"""
SHOW_TRANSCRIPT = """() => [...document.querySelectorAll('.unit-pane button')]
    .filter(b => /^(Transcript|Objectives)$/.test(b.innerText.trim()) && b.getAttribute('aria-expanded') == 'false')
    .forEach(b => b.click())"""
PLAY = """() => { const b = document.querySelector('.unit-pane button[aria-label="Play video"]')
    || [...document.querySelectorAll('.unit-pane button')].find(b => b.innerText.trim() == 'Play video');
    if (b) b.click(); return !!b }"""
TITLE_SELECTOR = ".unit-pane h1.title"


# ---------- helpers ------------------------------------------------------------------

def week_dir(unit):
    n = w.week_no(unit)
    return f"week_{n:02d}" if n is not None else "general/" + w.safe(unit or "General", 40)


def short_course(cname, code):
    name = re.sub(r"^\w{3} \d{4} - ", "", cname)  # drop "Sep 2026 - "
    return w.safe(f"{name}_{code.split('_')[-1]}", 50)


def wait(page, fn, arg=None, ms=FAST):
    page.wait_for_function(fn, arg=arg, timeout=ms)


def dump_debug(page, tag):
    DEBUG.mkdir(exist_ok=True)
    try:
        page.screenshot(path=str(DEBUG / f"{tag}.png"), full_page=True)
        (DEBUG / f"{tag}.html").write_text(page.content(), encoding="utf-8")
    except Exception:
        pass


def open_item(page, code, idx):
    """Open outline item number idx in the course sidebar and wait for its pane."""
    if f"/courses/{code}/outline" not in page.url:
        page.goto(f"https://{w.SEEK}/courses/{code}/outline"); w.settle(page, 8000)
        page.wait_for_selector("button.unit-header", timeout=20000)
    page.evaluate(w.EXPAND_ALL)
    wait(page, "i => document.querySelectorAll('button.child-row').length > i", idx)
    page.evaluate(w.CLICK_ITEM, idx)
    w.settle(page, 8000)
    page.wait_for_timeout(1200)


def item_id(page):
    return parse_qs(urlparse(page.url).query).get("id", [""])[0]


def element_shot(page, selector, path):
    try:
        el = page.query_selector(selector)
        if el:
            path.parent.mkdir(parents=True, exist_ok=True)
            el.screenshot(path=str(path))
            return True
    except Exception:
        pass
    return False


# ---------- worksheets ---------------------------------------------------------------

def read_review(page, folder):
    """Submitted set: Review shows every question with the answer key in List view."""
    page.evaluate(w.CLICK_REVIEW)
    page.wait_for_timeout(1500)
    try:
        page.wait_for_selector('.unit-pane button[aria-label="List view"]', timeout=FAST)
        page.evaluate(w.LIST_VIEW)
    except Exception:
        pass
    page.wait_for_selector(".unit-pane section[data-index]", timeout=20000)
    page.wait_for_timeout(1500)
    qs = page.evaluate(w.QUESTIONS)
    for n, sec in enumerate(page.query_selector_all(".unit-pane section[data-index]"), 1):
        try:
            sec.scroll_into_view_if_needed(); sec.screenshot(path=str(folder / "screenshots" / f"q{n:02d}.png"))
        except Exception:
            pass
    return qs, True


def read_attempt(page, folder, button):
    """Unsubmitted set: open it and step through the question-number buttons. Never answers."""
    page.evaluate(w.CLICK_BUTTON, button)
    page.wait_for_timeout(1500)
    page.evaluate(w.CONFIRM_DIALOG)
    try:
        wait(page, CHIPS + ".length > 0", ms=20000)
    except Exception:
        # single-question sets may have no paginator
        page.wait_for_selector(".question-label", timeout=FAST)
    total = len(page.evaluate(CHIPS)) or 1
    qs, last_intro = [], None
    for n in range(1, total + 1):
        if total > 1:
            page.evaluate(CLICK_CHIP, n)
            wait(page, "n => (document.querySelector('.question-label') || {}).innerText?.trim().startsWith('Question ' + n + ' ')", n)
        page.wait_for_timeout(700)
        q = page.evaluate(ATTEMPT_Q)
        if q["intro"] and qs and q["intro"] == last_intro:
            q["intro"] = ""  # shared context printed once, above its first question
        elif q["intro"]:
            last_intro = q["intro"]
        qs.append(q)
        element_shot(page, ".unit-pane .resizable-panel-group", folder / "screenshots" / f"q{n:02d}.png")
    return qs, False


def questions_md(meta, qs, has_key):
    out = ["---"] + [f"{k}: {json.dumps(v, ensure_ascii=False)}" for k, v in meta.items()] + ["---", "",
           f"# {meta['title']}", "",
           f"**Course:** {meta['course']} · **Week:** {meta['week']} · **Type:** {meta['type'].replace('_', ' ')} · "
           f"**Questions:** {meta['questions']}", "",
           "**Answer key:** " + ("included (from the portal's Review page)" if has_key else
                                 "not available yet — the set is not submitted. Re-run the scraper after "
                                 "submitting or after the deadline to add it."), ""]
    for n, q in enumerate(qs, 1):
        if q.get("intro"):
            out += ["## Shared context", "", q["intro"], ""]
        out += [f"## {meta['qid']} Q{n} — {q['label'] or 'Question'} ({q['marks']}) — {q['type']}", "",
                q["prompt"], "", f"![screenshot of Q{n}](screenshots/q{n:02d}.png)", ""]
        for c in q["choices"]:
            out.append(f"- **{c['letter']}** {c['text']}")
        if q.get("extra"):
            out += ["", q["extra"]]
        if has_key:
            if q["choices"]:
                right = ", ".join(c["letter"].rstrip(".") for c in q["choices"] if c["answer"]) or "not shown"
                out += ["", f"**Correct answer:** {right}"]
            if q.get("expected"):
                out += ["", f"**Correct answer:** {q['expected'].replace(chr(10), ' ')}"]
        out += ["", "---", ""]
    return "\n".join(out)


def scrape_worksheet(page, ctx, folder):
    """Returns (status, n_questions)."""
    try:
        wait(page, w.PANEL_BUTTONS + ".length > 0")
    except Exception:
        pass
    details = page.evaluate(w.DETAILS)
    buttons = page.evaluate(w.PANEL_BUTTONS)
    wtype = w.classify(ctx["title"])
    ungraded = wtype in w.UNGRADED or "practice" in details.get("Mode", "").lower()
    closed = w.deadline_passed(details.get("Deadline", ""))
    folder.mkdir(parents=True, exist_ok=True)
    if "Review" in buttons:
        qs, has_key = read_review(page, folder)
    elif not (ungraded or closed):
        return f"skipped: graded and still open (deadline {details.get('Deadline', '?').replace(chr(10), ' ')})", 0
    elif (btn := next((b for b in ("Resume Assessment", "Start Assessment") if b in buttons), None)):
        qs, has_key = read_attempt(page, folder, btn)
    else:
        return f"skipped: no Review/Start button (buttons: {buttons})", 0
    meta = {"title": ctx["title"], "course": ctx["course"], "course_code": ctx["code"], "week": ctx["unit"],
            "type": wtype, "mode": details.get("Mode", ""), "deadline": details.get("Deadline", "").replace("\n", " "),
            "questions": len(qs), "question_types": dict(Counter(q["type"] for q in qs)),
            "answer_key": has_key, "qid": ctx["qid"], "source": f"https://{w.SEEK}/courses/{ctx['code']}/outline?id={ctx['id']}"}
    md = questions_md(meta, qs, has_key)
    md = w.save_images(page, md, folder / "images", "images")
    (folder / "questions.md").write_text(md, encoding="utf-8")
    return f"saved: {len(qs)} questions, " + ("with answer key" if has_key else "no answer key yet"), len(qs)


# ---------- lessons ------------------------------------------------------------------

def scrape_lesson(page, ctx, folder, drive_links):
    page.evaluate(SHOW_TRANSCRIPT); page.wait_for_timeout(500)
    played = page.evaluate(PLAY)
    if played:
        page.wait_for_timeout(2500)
    data = page.evaluate(LESSON)
    if played:  # stop the video so it does not keep playing in the background
        page.evaluate("() => document.querySelectorAll('video').forEach(v => v.pause())")
    folder.mkdir(parents=True, exist_ok=True)
    name = f"{ctx['n']:03d}_{w.safe(ctx['title'], 60)}.md"
    videos = [u for u in data["frames"] if u and not u.startswith("about:")]
    videos = [re.sub(r"^https://www\.youtube\.com/embed/([\w-]+).*", r"https://www.youtube.com/watch?v=\1", u) for u in videos]
    for l in data["links"]:
        if "drive.google.com" in l["href"] or "docs.google.com" in l["href"]:
            drive_links.append({"title": ctx["title"], "week": ctx["unit"], **l})
    md = [f"# {ctx['title']}", "", f"**Course:** {ctx['course']} · **Week:** {ctx['unit']} · **Kind:** {ctx['kind']}",
          f"**Source:** https://{w.SEEK}/courses/{ctx['code']}/outline?id={ctx['id']}", ""]
    if videos:
        md += ["**Video:** " + " · ".join(videos), ""]
    md += [data["text"] or "(no text on this page)", ""]
    text = w.save_images(page, "\n".join(md), folder / "images", "images", f"{ctx['n']:03d}_")
    (folder / name).write_text(text, encoding="utf-8")
    has_tr = "Transcript not available" not in data["text"] and len(data["text"]) > 400
    return f"saved: lesson{' + transcript' if has_tr else ''}{' + video link' if videos else ''}", 0


# ---------- Google Drive resources --------------------------------------------------

def fetch_drive(links, dest):
    """Download linked Drive files/folders (public links) with gdown. Files over 50 MB are removed."""
    try:
        import gdown
    except ImportError:
        log("  gdown not installed: Drive resources listed in RESOURCES.md but not downloaded")
        return []
    results, seen = [], set()
    for l in links:
        href = l["href"]
        if href in seen:
            continue
        seen.add(href)
        target = dest / w.safe(l["title"], 60)
        target.mkdir(parents=True, exist_ok=True)
        try:
            if "/folders/" in href:
                gdown.download_folder(url=href, output=str(target), quiet=True, remaining_ok=True)
            else:
                gdown.download(url=href, output=str(target) + "/", quiet=True, fuzzy=True)
            big = [f for f in target.rglob("*") if f.is_file() and f.stat().st_size > MAX_FILE]
            for f in big:
                f.unlink()
            got = [f for f in target.rglob("*") if f.is_file()]
            results.append((l, f"{len(got)} files" + (f", {len(big)} over 50 MB left out" if big else "")))
        except Exception as e:
            results.append((l, f"not downloaded: {str(e).splitlines()[0][:100]}"))
        log(f"  drive: {l['title']}: {results[-1][1]}")
    return results


# ---------- per course -----------------------------------------------------------------

def scrape_course(page, code, weeks, kinds, redo, limit):
    page.goto(f"https://{w.SEEK}/courses/{code}"); w.settle(page, 8000)
    page.wait_for_selector(".course-title", timeout=20000)
    cname = page.inner_text(".course-title").strip()
    croot = COURSES / short_course(cname, code)
    croot.mkdir(parents=True, exist_ok=True)
    mpath = croot / "manifest.json"
    manifest = json.loads(mpath.read_text(encoding="utf-8")) if mpath.exists() else {}

    page.goto(f"https://{w.SEEK}/courses/{code}/outline"); w.settle(page, 8000)
    page.wait_for_selector("button.unit-header", timeout=20000)
    page.evaluate(w.EXPAND_ALL); page.wait_for_timeout(1000)
    items = page.evaluate(w.OUTLINE)
    log(f"== {cname} [{code}]: {len(items)} items in outline")
    drive_links, done = [], 0
    for idx, it in enumerate(items):
        n = idx + 1
        wk = w.week_no(it["unit"])
        if weeks and wk is not None and wk not in weeks:  # sections without a week (resources, mocks) always run
            continue
        is_ws = it["kind"] == "Assignment"
        if ("worksheets" if is_ws else "lessons") not in kinds:
            continue
        key = f"{n:03d}|{it['unit']}|{it['title']}"
        prev = manifest.get(key, {})
        if prev.get("status", "").startswith("saved") and not redo:
            continue
        if limit and done >= limit:
            break
        done += 1
        if done % 20 == 0:  # fresh tab now and then keeps memory low
            url = page.url; page.close(); page = page.context.new_page(); page.set_default_timeout(30000); page.goto(url)
        sub = croot / week_dir(it["unit"]) / ("worksheets" if is_ws else "lessons")
        ctx = {**it, "n": n, "course": cname, "code": code, "id": "",
               "qid": f"{short_course(cname, code).split('_')[0]} W{wk if wk is not None else 0} #{n:03d}"}
        try:
            open_item(page, code, idx)
            ctx["id"] = item_id(page)
            if is_ws:
                status, nq = scrape_worksheet(page, ctx, sub / f"{n:03d}_{w.safe(it['title'], 60)}")
            else:
                status, nq = scrape_lesson(page, ctx, sub, drive_links)
        except Exception as e:
            status = f"error: {str(e).splitlines()[0][:120]}"
            dump_debug(page, f"{code}_{n:03d}")
            LOG.write(traceback.format_exc())
        manifest[key] = {"week": it["unit"], "title": it["title"], "kind": it["kind"], "id": ctx["id"],
                         "status": status, "path": str(sub.relative_to(croot)).replace("\\", "/")}
        mpath.write_text(json.dumps(manifest, indent=1, ensure_ascii=False), encoding="utf-8")
        log(f"  [{n:03d}] {it['kind']:<10} {it['title'][:60]:<60} {status}")
        # leave the assessment view so the next item opens from the outline
        if is_ws and f"/courses/{code}/outline" not in page.url:
            page.goto(f"https://{w.SEEK}/courses/{code}/outline")

    if drive_links and "resources" in kinds:
        res = fetch_drive(drive_links, croot / "resources")
        lines = ["# Linked resources (Google Drive)", "", "| Week | From | Link | Downloaded |", "|---|---|---|---|"]
        lines += [f"| {l['week']} | {l['title']} | {l['href']} | {s} |" for l, s in res] or \
                 [f"| {l['week']} | {l['title']} | {l['href']} | listed only |" for l in drive_links]
        (croot / "RESOURCES.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    write_index(croot, cname, code, manifest)
    write_uploads(croot, cname, code)
    return page


def write_index(croot, cname, code, manifest):
    lines = [f"# {cname} ({code})", "", "Every outline item and what the scraper saved.", "",
             "| Week | Kind | Title | Status | Folder |", "|---|---|---|---|---|"]
    for k in sorted(manifest):
        m = manifest[k]
        lines.append(f"| {m['week']} | {m['kind']} | {m['title']} | {m['status']} | {m['path']} |")
    counts = Counter(m["status"].split(":")[0] for m in manifest.values())
    lines += ["", "**Totals:** " + ", ".join(f"{v} {k}" for k, v in counts.items())]
    (croot / "INDEX.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_uploads(croot, cname, code):
    """One Markdown file per week (lessons + worksheets) for uploading to a Claude Project."""
    UPLOAD.mkdir(exist_ok=True)
    for wdir in sorted(p for p in croot.glob("week_*") if p.is_dir()):
        parts = [f"# {cname} — {wdir.name.replace('_', ' ').title()}", "",
                 "Images are referenced by path inside the pack; upload the week's images or screenshots "
                 "alongside this file if a question depends on a figure.", ""]
        for sec in ("lessons", "worksheets"):
            files = sorted((wdir / sec).rglob("*.md")) if (wdir / sec).exists() else []
            if files:
                parts += [f"# {sec.title()}", ""]
            for f in files:
                body = f.read_text(encoding="utf-8")
                body = body.split("\n---\n", 1)[-1] if body.startswith("---") else body
                rel = f.parent.relative_to(ROOT).as_posix()
                body = re.sub(r"\]\((images|screenshots)/", rf"]({rel}/\1/", body)
                parts += [body, ""]
        (UPLOAD / f"{croot.name}_{wdir.name}.md").write_text("\n".join(parts), encoding="utf-8")


def parse_weeks(s):
    if not s:
        return None
    out = set()
    for part in s.split(","):
        lo, _, hi = part.partition("-")
        out.update(range(int(lo), int(hi or lo) + 1))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--courses", help="course codes, matched by suffix, e.g. cs2004,cs2007")
    ap.add_argument("--weeks", default="1-12", help="weeks to scrape, e.g. 1-12 or 5 (default 1-12); 'all' adds general sections")
    ap.add_argument("--only", default="worksheets,lessons,resources", help="any of worksheets,lessons,resources")
    ap.add_argument("--redo", action="store_true", help="scrape items again even if already saved")
    ap.add_argument("--limit", type=int, help="stop each course after this many items (for testing)")
    a = ap.parse_args()
    weeks = None if a.weeks == "all" else parse_weeks(a.weeks)
    kinds = set(a.only.split(","))
    with sync_playwright() as p:
        ctx = p.chromium.connect_over_cdp("http://localhost:9222").contexts[0]
        page = ctx.new_page(); page.set_default_timeout(30000)
        page.goto(w.PORTAL + "/student_dashboard/"); w.settle(page)
        if "login" in page.url:
            sys.exit("Not signed in: sign in to the portal in the debug Chrome window, then run again.")
        codes = w.course_links(page)
        if a.courses:
            codes = [c for c in codes if any(c.endswith(x.strip()) for x in a.courses.split(","))]
        log(f"Courses: {', '.join(codes)} · weeks: {a.weeks} · {a.only}")
        for code in codes:
            try:
                page = scrape_course(page, code, weeks, kinds, a.redo, a.limit)
            except Exception as e:
                log(f"FAILED course {code}: {str(e).splitlines()[0]}")
                dump_debug(page, f"{code}_course")
        page.close()
    log("DONE")


if __name__ == "__main__":
    main()
