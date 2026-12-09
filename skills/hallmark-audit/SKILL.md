---
name: hallmark-audit
description: Final browser check for any web page before the user sees it or it goes live (client sites, landing pages, estate-agent pages, app screens). Runs the Hallmark linter's sloplint (github.com/Nutlope/hallmark, MIT, by Together AI) at 8 screen widths and reports only what a visitor would notice. Use after building or changing a page, or when the user says "hallmark", "slop check", "audit the page". Uses the checker only, not Hallmark's page builder.
---

# Hallmark audit (checker only)

We use Hallmark's linter, not its builder: your design skills (impeccable, design-taste-frontend, etc.) stay the builders.

## Requires
The Hallmark linter: https://github.com/Nutlope/hallmark (MIT). Install once:
```
git clone https://github.com/Nutlope/hallmark.git <work-dir>/apps/hallmark
cd <work-dir>/apps/hallmark && npm install puppeteer-core
```
Install puppeteer-core inside the Hallmark folder (a global install may not be found). An installed Chrome is picked up automatically.

## Run
Live or local server URL (preferred, so absolute paths like /img/x.webp load):
```
cd <scratch dir>   # shots go to ./.hallmark/shots
node <work-dir>/apps/hallmark/skills/hallmark/scripts/sloplint.mjs --url <url> --render
```
A single file: `node <work-dir>/apps/hallmark/skills/hallmark/scripts/sloplint.mjs <file.html> --render` (writes `.hallmark/` next to the file, so copy the file to a scratch dir first; root-absolute image paths show as "image does not load" there, a false alarm).
Redesign safety: `--before` on the old page, then `--kept` on the new one: fails if a link, form field, handler or heading went missing.

## Read the report: what to act on
Act on (a visitor sees these):
- 40 contrast below 4.5:1 against the real pixels behind.
- 44a-d hero taller than the screen or sitting low.
- 54 a small label ("eyebrow") above every heading: the classic AI tell. Keep one or two at most.
- 62 content hidden until a script runs (blank page if JS fails, and for crawlers).
- 73 text under another element; 76 image that does not load (check it on the live URL before believing it).
- 70 success message with no request behind it: CHECK the code; it can misfire on non-form scripts (it did on an animated product spin).
- F26 a heading that leaves one word alone on a phone line.
- 19 buzzwords / triad headings, 58 too many words per screen: copy notes, the user decides.

Ignore (house style or code tidiness, not visible): 7a/7b pure black/white, 48 colour literals outside tokens, 24b 4px spacing scale, 20 Hallmark stamp, 50 bare 1fr tracks, 67 uppercase labels when the brand is uppercase on purpose, 26b :active/:disabled, F-series typography polish unless trivial.

## Output to the user
Never forward the raw report (a real client site returned 162 FAILs, mostly noise). Send: the 3-6 visible problems in plain words, which ones are already fixed, and any that need the user's call. Say which alarms were checked and turned out false.
