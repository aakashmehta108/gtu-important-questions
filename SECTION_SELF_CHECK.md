# Section self-check (standing rule, 25 Dec 2026)

Aakash instruction: future section/nav problems must be caught by self-check,
he should not have to inform us.

Before reporting any portal section/nav change done:
1. Run `python3 tools/check_sections.py` (checks local files AND live site).
2. All 5 sections must pass: index.html (IMPQ), papers.html (PYQ),
   c2d.html (MCQ), convert.html (PDF2MD), ddcet.html (DDCET).
3. Each page: exactly one `.opt.here` tile, dark blue #123c69 inline style,
   "You are here" tag, all 5 nav tiles present, nav links cache-busted.
4. Subject pages (subjects/*.html) have no section nav; only back link.
5. If live check fails (cache/deploy lag), wait and re-check; do not report
   done on local files alone. Bump the `?v=` cache-bust on nav links when
   nav styling changes, so phones do not show stale pages.
