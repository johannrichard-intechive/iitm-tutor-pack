# IITM BS portal scrapers and tutor pack

Read-only scrapers for the IITM BS learning portal (seek.onlinedegree.iitm.ac.in), and
`tutor_pack/`: question sets from submitted assignments, with correct answers, organised for
tutoring with Claude. See `tutor_pack/README.md`.

## Use
1. Start Chrome with the debug port and a logged-in profile:
   `chrome.exe --remote-debugging-port=9222 --user-data-dir=C:\Development\IIT\chrome-profile`
   and sign in to the portal.
2. `pip install -r packages.txt` and `python -m playwright install chromium` (first time only).
3. Run the full scrape (worksheets, lessons, linked Drive files, weeks 1-12):
   `python scrape_portal.py --weeks 1-12`
   → `courses/<Course>/week_NN/{worksheets,lessons}/`, one `INDEX.md` per course, and one file per
   course week in `claude_upload/` to upload to a Claude Project. A re-run continues where it stopped;
   `--redo` scrapes saved items again (e.g. to add answer keys after you submit). Drive downloads need
   `pip install gdown`. Run it in your own terminal, not as a background task, on long runs.

   Older scripts:
   - `python scrape_worksheets.py [--start]` — question sets → `tutor_pack/` (live log: `scrape_live.log`)
   - `python scraper_1.py` — lesson text, transcripts and links → `scraped/`
   - `python scrape_assignments.py` — older plain-text assignment export → `scraped/`

By default the scripts only press **Review** on submitted sets. `--start` also opens unsubmitted sets (ungraded always, graded only after the deadline) to read questions;
it never answers or submits anything.
