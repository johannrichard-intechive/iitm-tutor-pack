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
CLICK_TRANSCRIPT = """() => { const b = [...document.querySelectorAll('.unit-pane button.tab-item')]
    .find(b => b.innerText.trim() == 'Transcript'); if (b) b.click(); return !!b }"""


def settle(page, ms=10000):
    """Wait for network idle, but don't fail on pages that keep polling."""
    try:
        page.wait_for_load_state("networkidle", timeout=ms)
    except Exception:
        pass


def safe(s, n=60):
    return re.sub(r"\W+", "_", s).strip("_")[:n]


def content(page):
    c = page.query_selector(".unit-pane")
    text = c.inner_text() if c else page.inner_text("body")
    # Keep links to attached worksheets, PDFs, notebooks and docs
    links = page.evaluate("""() => [...document.querySelectorAll('.unit-pane a[href]')]
        .filter(a => !a.closest('.unit-nav') && !a.href.startsWith('javascript'))
        .map(a => (a.innerText.trim() || a.href) + ' -> ' + a.href)""")
    if links:
        text += "\n\n===== LINKS =====\n" + "\n".join(dict.fromkeys(links))
    return text


def scrape_course(page, link):
    course = safe(urlparse(link).path.rstrip("/").split("/")[-1])
    folder = OUT / course; folder.mkdir(exist_ok=True)
    page.goto(f"https://{SEEK}/courses/{course}/outline")
    settle(page)
    page.wait_for_selector("button.unit-header", timeout=20000)
    page.evaluate(EXPAND_ALL); page.wait_for_timeout(1000)
    items = page.evaluate(OUTLINE)
    print(f"{course}: {len(items)} items")

    for i, it in enumerate(items):
        # Expanded state can reset when a lesson loads, so re-expand before each click
        page.evaluate(EXPAND_ALL)
        page.wait_for_function("i => document.querySelectorAll('button.child-row').length > i", arg=i, timeout=15000)
        page.evaluate(CLICK_ITEM, i)
        settle(page); page.wait_for_timeout(1500)
        # Keep only ?id= — the ?source= token carries your account details
        url = re.sub(r"\?.*?(id=\d+).*", r"?\1", page.url)
        text = f"{it['title']}\n{it['unit']} | {it['kind']} | {url}\n\n{content(page)}"

        if page.evaluate(CLICK_TRANSCRIPT):
            page.wait_for_timeout(1500)
            transcript = content(page)
            if "Transcript is not available" not in transcript:
                text += "\n\n===== TRANSCRIPT =====\n\n" + transcript

        name = f"{i + 1:03d}_{safe(it['unit'], 30)}_{safe(it['title'])}.txt"
        (folder / name).write_text(text, encoding="utf-8")
        print("  Saved", name)


with sync_playwright() as p:
    browser = p.chromium.connect_over_cdp("http://localhost:9222")
    ctx = browser.contexts[0]
    page = ctx.pages[0]
    page.set_default_timeout(30000)
    page.goto(PORTAL + "/student_dashboard/")
    settle(page)
    page.wait_for_selector(f"a[href*='{SEEK}/courses/']", state="attached", timeout=30000)
    print("Connected to:", page.url)

    links = {urljoin(page.url, a.get_attribute("href") or "") for a in page.query_selector_all("a")}
    courses = sorted(l for l in links if urlparse(l).netloc == SEEK and urlparse(l).path.startswith("/courses/"))
    print(f"Found {len(courses)} course links")

    for link in courses:
        try:
            scrape_course(page, link)
        except Exception as e:
            print(f"Failed on {link[:80]}: {e}")
