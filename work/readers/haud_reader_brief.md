# Reader round 1, the Longhouse Confederacy (haud): brief for each simulated reader

You are a simulated reader testing the Four Suns web encyclopedia (an alternate-history civilisation-design site; a personal
project, never mention any employer or organisation). Read ONLY the Longhouse Confederacy (world id `haud`, the
Haudenosaunee / "Iroquois" world that was never conquered). You read on a phone (390x844), on the train, in short sessions
(about 8-15 screens each, a stop cuts you off), over five weekdays, morning and evening: about ten sessions. Read every topic
of the civilisation (all 31 pages listed on the contents page, including the long texts that sit at the bottom of Overview,
History, Geopolitics and the Story page), plus the home page and the contents page.

## What you have (read-only; do not rebuild or edit the site)
- The site is served at http://127.0.0.1:4333/ (built pages; contents page /haud/, topics /haud/<topic>/, plates
  /haud/figures/<id>/, one panel /haud/figures/<id>/<n>/, glossary /haud/glossary/, documents /haud/documents/,
  essentials /haud/canon/).
- Every page already cut into phone screens as a thumb scrolls (85% per swipe):
  work/readers/haud_screens/<page>/s01.png, s02.png ... and screens.json (per screen: the visible text, word count,
  pictures visible). <page> = home, haud (contents), and each topic id: overview history notables geography climate society
  family dress food health language religion government justice geopolitics defence economy rural display architecture city
  interiors transport technology digital leisure arts tourism story grades.
- Phone pacing numbers per topic: work/readers/metrics_haud.json (words, pictures, screens, screens with no picture,
  longest run with no picture, words before the first picture).
- To do something like a visitor (tap, open the glossary, search, open a plate or panel page) and screenshot it:
  `node /private/tmp/claude-501/-Users-laurentthevenet-Documents-four-suns/4d779556-8248-463e-bd8a-c9a917ccf5c9/scratchpad/tools/act.mjs <url> <out.png> 390 844 [click:<css or text=Visible text>] [type:<css>=<text>] [press:<Key>] [scroll:<px>] [wait:<ms>] [full]`
  (prints the final URL and the first 600 characters of the page text). To cut another page into screens:
  `node .../tools/shoot.mjs <url> <outdir>`. Put any new screenshots in your own folder.
- Read the text from screens.json (it is what is on the screen); LOOK at the screenshots wherever a picture is on screen and
  wherever layout matters (tables, plates, the first screen of every page), at least one screen in three. When a caption sits
  under a picture, compare the caption with what the picture actually shows: open the panel at full size if needed
  (/haud/figures/<id>/<n>/ or the cell crops in work/readers/haud_cells/<fid minus 'haud-'>__<n>.jpg).

## Report on (be concrete, cite page + screen, e.g. "religion s05")
1. Where you got bored or lost, and why (the screen where you stopped each session).
2. What you did not understand; undefined words (list each word and where it first appears without a definition).
3. Topics with no hook (the first screen gives no reason to keep reading).
4. Questions the text leaves unanswered (for each: answered / there but hard to find (say where) / missing).
5. Captions that do not match what the picture shows (page, screen, panel, what the caption says, what you see).
6. Best moments (the "wait, really?" lines) and a ranking of topics.
7. Anything that felt preachy, repetitive, like production notes, or like a 1500s museum piece rather than a living 2035.
8. Things not yours to settle (cultural sensitivity: ceremony, names, lacrosse, beliefs): list them for Haudenosaunee
   contributors; do not judge them yourself.
9. Phone layout problems (tables cut off, unreadable plates, keyboard hints, long runs with no picture).
10. Would you keep reading after a week? What would bring you back?

## Output (in your folder work/readers/haud_r1_<yourname>/)
- report.md: your honest week, first person, in your own voice, about 500-900 words, same headings as the Inca round
  (What hooked me / What lost me / Questions I'm left with / For Haudenosaunee contributors (not mine to settle) /
  Saving / Verdict). Example of the format: work/readers/r1_valeria/report.md.
- report.json: {"persona", "sessions": [{"day","slot","pages","screens","stopped_at","why","best","worst",
  "come_back_tomorrow"}], "questions": [{"q","page","status","why_it_matters"}], "undefined_words": [{"word","page"}],
  "no_hook": [{"page","why"}], "picture_text": [{"page","screen","panel","caption_says","picture_shows","severity"}],
  "spacing": [...], "rewrites": [{"page","problem","suggested_fix"}], "sensitivity": [...], "ranking": [...],
  "would_continue_after_week": "..."}. Example: work/readers/r1_jun/report.json.
Rules: write plain English, no em dashes, no tool or vendor names. Never compare this civilisation with the other three
worlds on the site. You are not a Haudenosaunee person; do not speak for Haudenosaunee people.
Final hand-back message: under 200 words, your top 6 findings.
