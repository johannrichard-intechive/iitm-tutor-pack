"""Builds a tutoring pack of every question set (worksheet) in your IITM courses.

Default is read-only: only presses "Review" on question sets you have already submitted.
With --start it also presses Start/Resume on unsubmitted sets (ungraded always, graded only after
the deadline) to read the questions. That opens an attempt but never answers or submits anything.
Saves each question, its options, the correct answer and the question type. Your own answers
and scores are left out.

Output: tutor_pack/<Course>/<Week>/<Type>/<NN Title>.md, plus images/, a per-course INDEX.md,
a per-course ALL_QUESTIONS.md (one file to upload to a Claude Project) and tutor_pack/README.md.
Live log: scrape_live.log
"""
import json, re, sys, time
from collections import Counter
from pathlib import Path
from urllib.parse import urljoin, urlparse
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding="utf-8")
PORTAL = "https://app.onlinedegree.iitm.ac.in"
SEEK = "seek.onlinedegree.iitm.ac.in"
OUT = Path("tutor_pack")
LOG = open("scrape_live.log", "w", encoding="utf-8", buffering=1)


def log(*a):
    line = time.strftime("[%H:%M:%S] ") + " ".join(str(x) for x in a)
    print(line, flush=True); LOG.write(line + "\n")


def settle(page, ms=10000):
    try:
        page.wait_for_load_state("networkidle", timeout=ms)
    except Exception:
        pass


def safe(s, n=70):
    return re.sub(r"[^\w.-]+", "_", s).strip("_")[:n] or "untitled"


# Which kind of worksheet a title is. Order matters: first match wins.
TYPES = [
    ("Activity_Questions", r"\bAQ\s*\d|activity question"),
    ("Practice", r"practice"),
    ("Programming", r"programming|\bGrPA\b|\bPPA\b|coding"),
    ("Mock_Exams", r"mock"),
    ("Quizzes_and_Exams", r"\bquiz\b|end ?term|\bexam\b|\bOPPE\b"),
    ("Graded", r"graded|assignment"),
]


def classify(title):
    for name, rx in TYPES:
        if re.search(rx, title, re.I):
            return name
    return "Other"


EXPAND_ALL = "() => document.querySelectorAll('button.unit-header[aria-expanded=false]').forEach(b => b.click())"
OUTLINE = """() => [...document.querySelectorAll('.unit-container')].flatMap(u =>
    [...u.querySelectorAll('button.child-row')].map(k => ({
        unit: ((u.querySelector('.unit-title') || {}).innerText || '').trim(),
        title: k.querySelector('.child-title').innerText.trim(),
        kind: k.querySelector('.child-type').innerText.trim()})))"""
CLICK_ITEM = "i => document.querySelectorAll('button.child-row')[i].click()"
PANEL_BUTTONS = """() => [...document.querySelectorAll('.unit-pane button')].map(b => b.innerText.trim())
    .filter(t => /^(Review|Start Assessment|Resume Assessment|Retake Assessment)$/.test(t))"""
CLICK_REVIEW = """() => { const b = [...document.querySelectorAll('.unit-pane button')]
    .find(b => b.innerText.trim() == 'Review'); if (b) b.click(); return !!b }"""
CLICK_BUTTON = """t => { const b = [...document.querySelectorAll('.unit-pane button')]
    .find(b => b.innerText.trim() == t); if (b) b.click(); return !!b }"""
# Start may open a confirm dialog; accept it (never a Submit button).
CONFIRM_DIALOG = """() => { const b = [...document.querySelectorAll('[role=dialog] button, .modal button, dialog button')]
    .find(b => /^(start|confirm|yes|proceed|continue|ok|begin)/i.test(b.innerText.trim())
               && !/submit/i.test(b.innerText)); if (b) b.click(); return !!b }"""
LIST_VIEW = """() => { const b = document.querySelector('.unit-pane button[aria-label="List view"]');
    if (b && b.getAttribute('aria-pressed') != 'true') b.click() }"""
DETAILS = """() => Object.fromEntries([...document.querySelectorAll('.unit-pane .card-row')].map(r =>
    [((r.querySelector('.key') || {}).innerText || '').trim(), ((r.querySelector('.value') || {}).innerText || '').trim()]))"""
# KaTeX becomes its LaTeX source, tables become Markdown-ish rows, images become {{IMG:url}}.
# Works on an off-screen copy so the page itself is never modified.
QUESTIONS = r"""() => {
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
        scratch.replaceChildren(c);
        return c.innerText.replace(/[ \t]+\n/g, '\n').replace(/\n{3,}/g, '\n\n').trim();
    };
    const out = []; let lastIntro = null;
    document.querySelectorAll('.unit-pane section[data-index]').forEach(q => {
        const group = q.closest('.group-card');
        const introEl = group && group.querySelector('.intro-block');
        const intro = introEl && introEl !== lastIntro ? txt(introEl) : '';
        if (introEl) lastIntro = introEl;
        const btns = [...q.querySelectorAll('button.choice')];
        const roles = new Set(btns.map(c => c.getAttribute('role')));
        const choices = btns.map(c => {
            const badge = txt(c.querySelector('.reveal-badge'));
            return {letter: txt(c.querySelector('.choice-letter')), text: txt(c.querySelector('.choice-text')),
                    answer: /is-correct|is-expected/.test(c.className) || badge == 'Correct' || badge == 'Expected'};
        });
        const expected = [...q.querySelectorAll('.expected-answer')].map(txt).join('\n')
            .replace(/^(Expected answer|Correct answer|Expected)\s*:?\s*/i, '');
        const type = roles.has('checkbox') ? 'Multiple choice (select all that apply)'
                   : roles.has('radio') ? 'Single choice' : btns.length ? 'Choice'
                   : q.querySelector('.short-answer') ? 'Typed answer (numeric / short text)'
                   : q.querySelector('textarea, [class*=code]') ? 'Code / long answer' : 'Other';
        out.push({intro, label: txt(q.querySelector('.question-label')), marks: txt(q.querySelector('.question-marks')),
                  prompt: txt(q.querySelector('.prompt-text')), type, choices, expected});
    });
    scratch.remove();
    return out;
}"""


def save_images(page, text, img_dir, rel, prefix=""):
    """Download portal images with the logged-in session so Claude can see them."""
    def repl(m):
        url = m.group(1)
        name = prefix + safe(Path(urlparse(url).path).name or "image", 60)
        if not Path(name).suffix:
            name += ".png"
        dest = img_dir / name
        try:
            if not dest.exists():
                r = page.request.get(url, timeout=20000)
                if not r.ok:
                    raise RuntimeError(r.status)
                img_dir.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(r.body())
            return f"![image]({rel}/{name})"
        except Exception:
            return f"[image not downloaded: {url}]"
    return re.sub(r"\{\{IMG:(.*?)\}\}", repl, text)


def to_markdown(meta, questions):
    head = ["---"] + [f"{k}: {json.dumps(v, ensure_ascii=False)}" for k, v in meta.items()] + ["---", "",
            f"# {meta['title']}", "",
            f"**Course:** {meta['course']} · **Section:** {meta['week']} · **Type:** {meta['type'].replace('_', ' ')} · "
            f"**Questions:** {meta['questions']}", ""]
    out = head
    for q in questions:
        if q["intro"]:
            out += ["## Shared context", "", q["intro"], ""]
        out += [f"## {q['label'] or 'Question'}  ({q['marks']}) — {q['type']}", "", q["prompt"], ""]
        for c in q["choices"]:
            out.append(f"- **{c['letter']}** {c['text']}")
        if q["choices"]:
            right = ", ".join(c["letter"].rstrip(".") for c in q["choices"] if c["answer"]) or "not shown"
            out += ["", f"**Correct answer:** {right}"]
        if q["expected"]:
            out += ["", f"**Correct answer:** {q['expected'].replace(chr(10), ' ')}"]
        out += ["", "---", ""]
    return "\n".join(out)


def course_links(page):
    page.goto(PORTAL + "/student_dashboard/")
    settle(page)
    page.wait_for_selector(f"a[href*='{SEEK}/courses/']", state="attached", timeout=30000)
    page.wait_for_timeout(2000)
    hrefs = page.evaluate("() => [...document.querySelectorAll('a[href]')].map(a => a.href)")
    names = {urlparse(h).path.rstrip("/").split("/")[-1] for h in hrefs
             if urlparse(h).netloc == SEEK and urlparse(h).path.startswith("/courses/")}
    return sorted(n for n in names if n and n != "courses")


UNGRADED = {"Activity_Questions", "Practice", "Mock_Exams"}


def deadline_passed(text):
    """True only when the Deadline field parses and lies in the past."""
    from datetime import datetime
    t = re.sub(r"\s+", " ", (text or "").replace(",", " ")).strip()
    t = re.sub(r"(\d)(st|nd|rd|th)\b", r"\1", t)
    t = re.sub(r"\b(IST|GMT|UTC)\b.*", "", t).strip()
    for fmt in ("%d %b %Y %I:%M %p", "%d %B %Y %I:%M %p", "%b %d %Y %I:%M %p", "%B %d %Y %I:%M %p",
                "%d %b %Y %H:%M", "%d %B %Y %H:%M", "%d %b %Y", "%d %B %Y", "%b %d %Y", "%B %d %Y",
                "%d/%m/%Y %H:%M", "%d/%m/%Y", "%Y-%m-%d %H:%M", "%Y-%m-%d"):
        for cand in (t, re.sub(r"^[A-Za-z]{3,9}\s+", "", t)):  # drop leading weekday
            try:
                return datetime.strptime(cand, fmt) < datetime.now()
            except ValueError:
                pass
    return False


def may_start(wtype, details):
    """Ungraded sets: always. Graded/programming/exam sets: only once the deadline is over."""
    return wtype in UNGRADED or deadline_passed(details.get("Deadline", ""))


def open_questions(page):
    page.wait_for_timeout(1500)
    try:
        page.wait_for_selector('.unit-pane button[aria-label="List view"]', timeout=20000)
        page.evaluate(LIST_VIEW)
    except Exception:
        pass
    page.wait_for_selector(".unit-pane section[data-index]", timeout=20000)
    page.wait_for_timeout(1500)
    return page.evaluate(QUESTIONS)


def week_no(unit):
    m = re.search(r"week\s*(\d+)", unit or "", re.I)
    return int(m.group(1)) if m else None


def scrape_course(page, code, weeks=None, start=False):
    page.goto(f"https://{SEEK}/courses/{code}")
    settle(page); page.wait_for_selector(".course-title", timeout=20000)
    cname = page.inner_text(".course-title").strip()
    folder = OUT / safe(f"{cname} ({code})")
    page.goto(f"https://{SEEK}/courses/{code}/outline")
    settle(page); page.wait_for_selector("button.unit-header", timeout=20000)
    page.evaluate(EXPAND_ALL); page.wait_for_timeout(1000)
    items = page.evaluate(OUTLINE)
    # Number over every assignment first so file names match a full run, then filter by week.
    targets = [(n, i, it) for n, (i, it) in enumerate(
        ((i, it) for i, it in enumerate(items) if it["kind"] == "Assignment"), 1)]
    if weeks:
        targets = [t for t in targets if week_no(t[2]["unit"]) in weeks]
    log(f"== {cname} [{code}]: {len(targets)} question sets found")
    index = []

    for k, (n, i, it) in enumerate(targets, 1):
        wtype = classify(it["title"])
        row = {"title": it["title"], "week": it["unit"] or "General", "type": wtype, "status": "", "file": "", "qtypes": ""}
        index.append(row)
        try:
            page.evaluate(EXPAND_ALL)
            page.wait_for_function("i => document.querySelectorAll('button.child-row').length > i", arg=i, timeout=15000)
            page.evaluate(CLICK_ITEM, i)
            settle(page)
            try:
                page.wait_for_function(PANEL_BUTTONS + ".length > 0", timeout=12000)
            except Exception:
                pass
            details = page.evaluate(DETAILS)
            buttons = page.evaluate(PANEL_BUTTONS)
            note = ""
            if "Review" in buttons:
                page.evaluate(CLICK_REVIEW)
                qs = open_questions(page)
            elif start and may_start(wtype, details) and (
                    btn := next((b for b in ("Resume Assessment", "Start Assessment") if b in buttons), None)):
                # Opens an attempt only to read the questions; never answers or submits.
                page.evaluate(CLICK_BUTTON, btn)
                page.wait_for_timeout(1500)
                page.evaluate(CONFIRM_DIALOG)
                settle(page)
                qs = open_questions(page)
                note = ", not submitted: no answer key"
            else:
                why = ("graded and still open" if start and not may_start(wtype, details)
                       else "no Start button" if start else "questions hidden until you attempt it")
                row["status"] = f"Not submitted yet ({why})"
                log(f"  [{k}/{len(targets)}] SKIP  {wtype:<18} {it['title']}  ({why}; deadline {details.get('Deadline', '?')!r})")
                continue

            sub = folder / safe(row["week"], 40) / wtype
            name = f"{n:03d}_{safe(it['title'])}.md"
            meta = {"title": it["title"], "course": cname, "course_code": code, "week": row["week"], "type": wtype,
                    "mode": details.get("Mode", ""), "deadline": details.get("Deadline", "").replace("\n", " "),
                    "questions": len(qs), "question_types": dict(Counter(q["type"] for q in qs)),
                    "source": re.sub(r"\?.*?(id=\d+).*", r"?\1", page.url)}
            md = to_markdown(meta, qs)
            md = save_images(page, md, sub / "images", "images", f"{n:03d}_")
            sub.mkdir(parents=True, exist_ok=True)
            (sub / name).write_text(md, encoding="utf-8")
            row.update(status=f"Saved ({len(qs)} questions{note})", file=str((sub / name).relative_to(folder)).replace("\\", "/"),
                       qtypes=", ".join(f"{v}× {k}" for k, v in meta["question_types"].items()))
            log(f"  [{k}/{len(targets)}] SAVED {wtype:<18} {it['title']}  ({len(qs)} q)")
        except Exception as e:
            row["status"] = f"Error: {str(e).splitlines()[0][:80]}"
            log(f"  [{k}/{len(targets)}] ERROR {it['title']}: {str(e).splitlines()[0][:120]}")

    if weeks:  # partial run: keep the full INDEX.md / ALL_QUESTIONS.md untouched
        write_course_index(folder, cname, code, index, f"_weeks_{min(weeks)}-{max(weeks)}")
    else:
        write_course_index(folder, cname, code, index)
    saved = sum(r["status"].startswith("Saved") for r in index)
    log(f"== {cname}: saved {saved} of {len(index)} question sets")
    return cname, folder, index


def write_course_index(folder, cname, code, index, suffix=""):
    folder.mkdir(parents=True, exist_ok=True)
    lines = [f"# {cname} ({code}) — question sets", "",
             "| Section | Type | Title | Status | Question types | File |", "|---|---|---|---|---|---|"]
    for r in index:
        link = f"[open]({r['file']})" if r["file"] else ""
        lines.append(f"| {r['week']} | {r['type'].replace('_', ' ')} | {r['title']} | {r['status']} | {r['qtypes']} | {link} |")
    (folder / f"INDEX{suffix}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    # One combined file per course — easiest to upload to a Claude Project
    parts = [f"# {cname} ({code}) — all saved questions\n"]
    for r in index:
        if r["file"]:
            parts.append((folder / r["file"]).read_text(encoding="utf-8").split("\n---\n", 1)[-1])
    (folder / f"ALL_QUESTIONS{suffix}.md").write_text("\n\n".join(parts), encoding="utf-8")


README = """# IITM BS — tutoring pack

Questions from the portal question sets (worksheets) you have submitted, with correct answers.
Your own answers and scores are not included.

## Layout
```
tutor_pack/
  <Course (code)>/
    INDEX.md              every question set: section, type, status, question-type mix
    ALL_QUESTIONS.md      all saved questions for the course in one file
    <Week N>/
      Activity_Questions/ ungraded checks after each lecture (AQ x.y)
      Practice/           ungraded weekly practice assignments
      Graded/             weekly graded assignments
      Programming/        programming assignments
      Mock_Exams/         mock quizzes / exams
      images/             figures used in the questions
```
Each question is labelled with its type: *Single choice*, *Multiple choice (select all that apply)*,
or *Typed answer (numeric / short text)*. Maths is in LaTeX ($...$).

## Instructions for Claude (tutor)
- Use these files to learn the style, difficulty and question types of each course and week.
- When tutoring, write **new** questions in the same style rather than repeating these verbatim.
- Do not give answers to any question set listed in INDEX.md as "Not submitted yet" — those may be
  open graded work. Explain the concepts instead.
"""

def parse_args():
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--courses", help="only these course codes, matched by suffix (e.g. cs2007,cs2004,ms2001)")
    ap.add_argument("--weeks", help="only these weeks, e.g. 5-8 or 5,7")
    ap.add_argument("--start", action="store_true",
                    help="also open unsubmitted sets: ungraded ones always, graded ones only after their deadline")
    a = ap.parse_args()
    weeks = None
    if a.weeks:
        weeks = set()
        for part in a.weeks.split(","):
            lo, _, hi = part.partition("-")
            weeks.update(range(int(lo), int(hi or lo) + 1))
    courses = [c.strip() for c in a.courses.split(",")] if a.courses else None
    return courses, weeks, a.start


def main():
  courses, weeks, start = parse_args()
  with sync_playwright() as p:
    ctx = p.chromium.connect_over_cdp("http://localhost:9222").contexts[0]
    page = ctx.new_page()
    page.set_default_timeout(30000)
    log("Connected. Reading courses from the dashboard...")
    codes = course_links(page)
    if courses:
        codes = [c for c in codes if any(c.endswith(x) for x in courses)]
    log(f"Found {len(codes)} courses: {', '.join(codes)}")
    OUT.mkdir(exist_ok=True)
    summary = []
    for code in codes:
        try:
            cname, folder, index = scrape_course(page, code, weeks, start)
            summary.append(f"- [{cname}]({folder.name}/INDEX.md): "
                           f"{sum(r['status'].startswith('Saved') for r in index)} of {len(index)} question sets saved")
        except Exception as e:
            log(f"FAILED course {code}: {str(e).splitlines()[0]}")
    if not (courses or weeks):
      (OUT / "README.md").write_text(README + "\n## Courses\n" + "\n".join(summary) + "\n", encoding="utf-8")
    page.close()
    log("DONE. Output in tutor_pack/")


if __name__ == "__main__":
    main()
