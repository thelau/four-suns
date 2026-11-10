# Reader round 1, the Maya League (brief shared by the three simulated readers)

Site: "Four Suns", a personal civilisation-design project: four alternate-history worlds in 2035. You read ONE civilisation:
the Maya League (/maya/), where the Spanish conquest of Yucatán failed in 1546. Built site served read-only at
http://127.0.0.1:4332/ (do not build or edit the site).

## What is already captured (phone, 390x844, 85 % swipes)
work/readers/maya_r1_screens/<page>/sNN.png plus screens.json (per screen: visible text, word count, pictures visible).
Pages: home, maya_contents, then the 30 topics in reading order: overview history notables geography climate society family
dress food health language religion government justice geopolitics defence economy rural display architecture city
interiors transport technology digital leisure arts tourism story grades; then plates (/maya/figures/) and glossary.
If a folder is missing or has no screens.json yet, it is still being captured: read other topics first, come back later.
Phone metrics per topic (words, pictures, longest run of screens with no picture): work/readers/metrics_maya.json.

## How to read
- You must cover EVERY topic (all 30), spread over five days of commuting (two rides a day). The text of every screen is in
  screens.json: read it all, in order, as the reader would. LOOK at the screenshot (PNG) of every screen that shows a
  picture, a table, a chart or a map, and at the first two screens of every topic; skip the PNG of screens that are plain
  text (you have their words).
- To try an interaction (tap a glossary word, open the full-screen viewer, the (i) prompt, search, "carry on where you
  stopped"), use: <venv> act.py <url> <out.png> 390 844 click:<css or text=...> wait:500   (venv python:
  /private/tmp/claude-501/-Users-laurentthevenet-Documents-four-suns/4d779556-8248-463e-bd8a-c9a917ccf5c9/scratchpad/venv/bin/python,
  script: /private/tmp/claude-501/-Users-laurentthevenet-Documents-four-suns/4d779556-8248-463e-bd8a-c9a917ccf5c9/scratchpad/act.py;
  run from /Users/laurentthevenet/Documents/four-suns). Put any extra screenshots in your own folder. Keep it to a handful.
- To check a grid panel against its caption at full size: work/readers/maya_cells/<grid>__<n>.jpg.

## What to report (be concrete: topic + screen number, quote the words)
1. Where you got bored or lost (and why), where you stopped each ride.
2. What you did not understand; every word used without a definition (list them).
3. Topics with no hook in their first screen (what would have hooked you, from what is further down or elsewhere).
4. Questions the text leaves unanswered (the ones you really wanted answered).
5. Captions that do not match what the picture shows (topic, screen, panel name, what you see instead).
6. Anything that read as unfinished, repeated, contradictory, or as a note to the makers rather than to you.
7. Cultural flags: anything that feels disrespectful, stereotyped or wrong about real Maya people today.
8. Layout/navigation problems (not content): tables, pictures far from their words, links, the menu.
9. Your ranking of the topics, best to worst, and: would you keep reading after a week?

## Output (your folder only)
- report.md: a first-person report (400-900 words), in your own voice, like a real person.
- report.json: {"persona": {...}, "sessions": [{"day","slot","pages","screens","stopped_at","why","best","worst"}],
  "lost_or_bored": [...], "not_understood": [...], "undefined_words": [...], "no_hook_topics": [{"topic","first_screen","hook_found_later"}],
  "questions": [...], "caption_mismatches": [{"topic","screen","panel","caption_says","picture_shows"}],
  "unfinished_or_contradictory": [...], "cultural_flags": [...], "layout": [...], "rewrites": [{"topic","old","new"}],
  "ranking": [...], "would_continue_after_week": "..."}
Do not edit any other file. Return a 150-word summary.
