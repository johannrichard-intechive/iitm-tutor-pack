# IITM BS portal scrapers and tutor pack

Read-only scrapers for the IITM BS learning portal (seek.onlinedegree.iitm.ac.in), and
`tutor_pack/`: question sets from submitted assignments, with correct answers, organised for
tutoring with Claude. See `tutor_pack/README.md`.

## Use
1. Start Chrome with the debug port and a logged-in profile:
   `chrome.exe --remote-debugging-port=9222 --user-data-dir=C:\Development\IIT\chrome-profile`
   and sign in to the portal.
2. `pip install -r packages.txt` and `python -m playwright install chromium` (first time only).
3. Run:
   - `python scrape_worksheets.py` — question sets → `tutor_pack/` (live log: `scrape_live.log`)
   - `python scraper_1.py` — lesson text, transcripts and links → `scraped/`
   - `python scrape_assignments.py` — older plain-text assignment export → `scraped/`

The scripts only press **Review** on submitted sets. They never start, resume or retake an
assessment and never change an answer.
