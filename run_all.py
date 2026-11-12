"""Runs both scrapers in sequence; streams their output to the console and to scrape_live.log."""
import subprocess, sys, time
LOG = "scrape_live.log"
with open(LOG, "w", encoding="utf-8", buffering=1) as log:
    def out(line):
        sys.stdout.write(line); sys.stdout.flush(); log.write(line)
    out(f"=== Scrape started {time.ctime()} ===\n")
    for title, script in [("Lessons, videos, transcripts, links", "scraper_1.py"),
                          ("Assignment questions (Review only)", "scrape_assignments.py")]:
        out(f"\n--- {title} ---\n")
        p = subprocess.Popen([sys.executable, "-u", script], stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                             text=True, encoding="utf-8", errors="replace")
        for line in p.stdout:
            out(line)
        out(f"--- {script} exited with code {p.wait()} ---\n")
    out(f"\n=== Scrape finished {time.ctime()} ===\n")
