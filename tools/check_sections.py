#!/usr/bin/env python3
"""Self-check all 5 IMPQ portal sections, local + live. Exit 1 on any fail."""
import re, sys, time, urllib.request, pathlib

PAGES = {
    "index.html": "impq", "papers.html": "pyq", "c2d.html": "c2d",
    "convert.html": "md", "ddcet.html": "ddcet",
}
BASE = "https://aakashmehta108.github.io/gtu-important-questions/"
ROOT = pathlib.Path(__file__).resolve().parent.parent

def check(name, html, cls):
    problems = []
    tiles = re.findall(r'class="opt ([a-z0-9]+)( here)?"', html)
    if len(tiles) != 5:
        problems.append(f"{len(tiles)} nav tiles, expected 5")
    here = [t for t in tiles if t[1]]
    if len(here) != 1 or here[0][0] != cls:
        problems.append(f"here tile = {here}, expected {cls}")
    if 'class="opt %s here" style="background:#123c69' % cls not in html:
        problems.append("dark blue inline style missing on here tile")
    if "You are here" not in html:
        problems.append("You are here tag missing")
    return problems

fails = 0
for page, cls in PAGES.items():
    local = (ROOT / page).read_text()
    for label, html in [("local", local)]:
        p = check(page, html, cls)
        print(page, label, "OK" if not p else "FAIL " + "; ".join(p))
        fails += bool(p)
    url = BASE + page + "?check=" + str(int(time.time()))
    try:
        live = urllib.request.urlopen(url, timeout=20).read().decode("utf-8", "ignore")
        p = check(page, live, cls)
    except Exception as e:
        p = [f"live fetch error {e}"]
    print(page, "live ", "OK" if not p else "FAIL " + "; ".join(p))
    fails += bool(p)

print("ALL OK" if not fails else f"{fails} FAILURES")
sys.exit(1 if fails else 0)
