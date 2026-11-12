"""Read-only: saves questions from assignments you have already submitted.

Only uses each assignment's "Review" button. Never clicks Start, Resume or Retake,
and never touches answer options, so nothing on the portal changes.
Saves question, options and the correct answer; leaves out your answers and scores.
"""
import re
from pathlib import Path
from urllib.parse import urljoin, urlparse
from playwright.sync_api import sync_playwright
import sys, time
sys.stdout.reconfigure(line_buffering=True, encoding="utf-8")
_print = print
def print(*a, **k): _print(time.strftime("[%H:%M:%S]"), *a, **k)

PORTAL = "https://app.onlinedegree.iitm.ac.in"
SEEK = "seek.onlinedegree.iitm.ac.in"
OUT = Path("scraped"); OUT.mkdir(exist_ok=True)

EXPAND_ALL = "() => document.querySelectorAll('button.unit-header[aria-expanded=false]').forEach(b => b.click())"
OUTLINE = """() => [...document.querySelectorAll('.unit-container')].flatMap(u =>
    [...u.querySelectorAll('button.child-row')].map(k => ({
        unit: (u.querySelector('.unit-title') || {}).innerText || '',
        title: k.querySelector('.child-title').innerText,
        kind: k.querySelector('.child-type').innerText})))"""
CLICK_ITEM = "i => document.querySelectorAll('button.child-row')[i].click()"
# Only ever press a content-panel button whose label is exactly "Review" or the "List view" layout toggle
CLICK_REVIEW = """() => { const b = [...document.querySelectorAll('.unit-pane button')]
    .find(b => b.innerText.trim() == 'Review'); if (b) b.click(); return !!b }"""
BUTTONS_READY = """() => [...document.querySelectorAll('.unit-pane button')]
    .some(b => /^(Review|Start Assessment|Resume Assessment|Retake Assessment)$/.test(b.innerText.trim()))"""
LIST_VIEW ="""() => { const b = document.querySelector('.unit-pane button[aria-label="List view"]');
    if (b && b.getAttribute('aria-pressed') != 'true') b.click() }"""
# Every question (standalone or inside a shared-context group) is a section[data-index].
# txt() works on an off-screen copy: KaTeX maths becomes its LaTeX source and images become
# [image: url], so the page itself is never modified.
QUESTIONS = """() => {
    const scratch = document.createElement('div');
    scratch.style.cssText = 'position:fixed;left:-99999px;top:0;width:800px';
    document.body.appendChild(scratch);
    const txt = e => {
        if (!e) return '';
        const c = e.cloneNode(true);
        c.querySelectorAll('.katex-display').forEach(k => {
            const a = k.querySelector('annotation'); k.replaceWith(a ? ' $$' + a.textContent + '$$ ' : k.textContent) });
        c.querySelectorAll('.katex').forEach(k => {
            const a = k.querySelector('annotation'); k.replaceWith(a ? '$' + a.textContent + '$' : k.textContent) });
        c.querySelectorAll('img').forEach(i => i.replaceWith(' [image: ' + i.src + '] '));
        scratch.replaceChildren(c);
        return c.innerText.replace(/[ \\t]+\\n/g, '\\n').replace(/\\n{3,}/g, '\\n\\n').trim();
    };
    const out = [];
    let lastIntro = null;
    document.querySelectorAll('.unit-pane section[data-index]').forEach(q => {
        const group = q.closest('.group-card');
        const introEl = group && group.querySelector('.intro-block');
        const intro = introEl && introEl !== lastIntro ? txt(introEl) : '';
        if (introEl) lastIntro = introEl;
        const choices = [...q.querySelectorAll('button.choice')].map(c => {
            const badge = txt(c.querySelector('.reveal-badge'));
            return {letter: txt(c.querySelector('.choice-letter')), text: txt(c.querySelector('.choice-text')),
                    answer: /is-correct|is-expected/.test(c.className) || badge == 'Correct' || badge == 'Expected'};
        });
        // Typed-answer questions: keep only the expected answer, never "Your answer"
        const expected = [...q.querySelectorAll('.expected-answer')].map(txt).join('\\n');
        out.push({intro, label: txt(q.querySelector('.question-label')), marks: txt(q.querySelector('.question-marks')),
                  prompt: txt(q.querySelector('.prompt-text')), choices, expected});
    });
    scratch.remove();
    return out;
}"""


def settle(page, ms=10000):
    """Wait for network idle, but don't fail on pages that keep polling."""
    try:
        page.wait_for_load_state("networkidle", timeout=ms)
    except Exception:
        pass


def safe(s, n=60):
    return re.sub(r"\W+", "_", s).strip("_")[:n]


def format_assignment(it, url, questions):
    out = [it["title"], f"{it['unit']} | {url}", ""]
    for q in questions:
        if q["intro"]:
            out += ["----- " + q["intro"], ""]
        out += [f"{q['label']} ({q['marks']})", q["prompt"], ""]
        for c in q["choices"]:
            out.append(f"  {c['letter']} {c['text']}" + ("   <-- answer" if c["answer"] else ""))
        if q["expected"]:
            out.append("  Answer: " + q["expected"].replace("\n", " "))
        out.append("")
    return "\n".join(out)


def scrape_course(page, link):
    course = safe(urlparse(link).path.rstrip("/").split("/")[-1])
    folder = OUT / course / "assignments"; folder.mkdir(parents=True, exist_ok=True)
    page.goto(f"https://{SEEK}/courses/{course}/outline")
    settle(page)
    page.wait_for_selector("button.unit-header", timeout=20000)
    page.evaluate(EXPAND_ALL); page.wait_for_timeout(1000)
    items = page.evaluate(OUTLINE)
    targets = [(i, it) for i, it in enumerate(items) if it["kind"] == "Assignment"]
    print(f"{course}: {len(targets)} assignments")
    saved = 0

    for i, it in targets:
        page.evaluate(EXPAND_ALL)
        page.wait_for_function("i => document.querySelectorAll('button.child-row').length > i", arg=i, timeout=15000)
        page.evaluate(CLICK_ITEM, i)
        settle(page)
        try:  # status buttons can render a few seconds after the page settles
            page.wait_for_function(BUTTONS_READY, timeout=10000)
        except Exception:
            pass
        if not page.evaluate(CLICK_REVIEW):
            print(f"  Skipped (not submitted, no Review): {it['title']}")
            continue
        try:
            page.wait_for_selector(".unit-pane section[data-index]", timeout=15000)
        except Exception:
            print(f"  No questions shown in Review: {it['title']}")
            continue
        page.evaluate(LIST_VIEW); page.wait_for_timeout(1500)
        questions = page.evaluate(QUESTIONS)
        url = re.sub(r"\?.*?(id=\d+).*", r"?\1", page.url)
        name = f"{i + 1:03d}_{safe(it['unit'], 30)}_{safe(it['title'])}.txt"
        (folder / name).write_text(format_assignment(it, url, questions), encoding="utf-8")
        saved += 1
        print(f"  Saved {name} ({len(questions)} questions)")
    print(f"{course}: saved {saved} of {len(targets)} assignments")


with sync_playwright() as p:
    browser = p.chromium.connect_over_cdp("http://localhost:9222")
    page = browser.contexts[0].pages[0]
    page.set_default_timeout(30000)
    page.goto(PORTAL + "/student_dashboard/")
    settle(page)
    page.wait_for_selector(f"a[href*='{SEEK}/courses/']", state="attached", timeout=30000)

    links = {urljoin(page.url, a.get_attribute("href") or "") for a in page.query_selector_all("a")}
    courses = sorted(l for l in links if urlparse(l).netloc == SEEK and urlparse(l).path.startswith("/courses/"))
    print(f"Found {len(courses)} course links")

    for link in courses:
        try:
            scrape_course(page, link)
        except Exception as e:
            print(f"Failed on {link[:80]}: {e}")
