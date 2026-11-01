# Four Suns web encyclopedia: expert UX/UI review

1 Nov 2026. Reviewed the built site (`site/dist`, built 31 Oct 23:08) served on 127.0.0.1:4610. I captured it at 1440x900, 1024x768 and 390x844 in light and dark, plus 200% zoom, keyboard only, reduced motion, axe-core 4.x (WCAG 2.2 A/AA plus best practice, 12 pages x 2 themes), and the interactive atlas under software WebGL. Screenshots are in `reviews/ux_shots/`. No site code was changed.

The panel has five voices: senior UX designer (UX), visual/UI designer (VD), information architect (IA), accessibility specialist (A11Y) and content designer (CD).

## Read this first: the build Laurent may be looking at is broken

- **ENV-1. No search index.** `dist/` has no `pagefind/` folder, either on 4610 or on the 4321 preview. The header search tells readers *"Search is built with the site. Run npm run build and npm run preview to use it."* (shot 29), and `/search/?q=tram` shows an empty page (shot 28). The build seems to have stopped before the Pagefind step, and `npm run check` does not catch this.
- **ENV-2. Images vanished mid-review.** At 00:33 `dist/img` was renamed to `dist/img 8`. Nothing in this review did that. The suffix looks like an iCloud "Desktop & Documents" sync conflict on a 650 MB tree of hard links. Since then the 4321 preview shows alt text instead of every image (shot 30). For the rest of the review my own server read from `img 8`. I did not touch dist.

If Laurent opened the site in either state, part of "not convinced" is simply a broken build. Fix: move `site/dist` and `site/.cache` out of iCloud (for example a `dist.nosync` folder with a symlink, or a path outside `~/Documents`), rebuild, and make `scripts/check.mjs` fail when `dist/pagefind/pagefind.js` or `dist/img/` is missing.

## Executive summary: the five things that would most change Laurent's mind

1. **It reads as a production tracker, not an encyclopedia.**
   - Every plate carries a letter grade (C+, B-, "pending", "to redraw").
   - The plate page shows QA notes: *"8 panels to be remade before A+. Main issue: … Italian cypress"*. That phrase appears on 171 pages.
   - A whole section per world lists "Open fixes", "believability 5.4/10", "banned grade" and "Kit status: To do: World bible".
   - Pages also show "Made with GPT Image via Krea", master pixel sizes, "This section as JSON", and canon file paths inside a drawn plate.

   A reader is told on every page that the images are wrong, which breaks the illusion the film needs. **Fix: build a reader edition and a studio edition from the same content.** One flag (`STUDIO=true` at build time, or a `/studio/` route) hides grades, QA notes, kit status, toolchain credits and JSON links from readers. (CD-1, CD-2, CD-3)

2. **The images have no explanation.**
   - A plate is a contact sheet of nine panels with 2–4 word labels ("Vertical bus", "Tug and barge train").
   - The "Description" under each plate is the templated alt text, which repeats the same labels.
   - 16 of the 26 sections in every world hold one plate and about 50 words: 104 thin pages in total.

   An encyclopedia earns trust by saying what you are looking at, how it works and what it descends from. That layer is missing, so the site feels like a gallery with a table of contents. **Fix: write a 1–2 sentence caption per panel**, drawn from the canon you already have; start with Transport, Dress and The city. **Merge the thin sections into about 9 chapter pages.** (CD-4, UX-3)

3. **Images are presented as flattened grids.**
   - Each 3x3 grid is one JPEG with the captions burned in (white bold sans on dark pills, clashing with Alegreya), so every label appears twice.
   - On a phone each panel is about 118 px wide and the burned-in labels are about 5 px tall (shots 10, 14).
   - Zooming into a panel upscales it: the largest derivative is 2880 px while the master is 3840 px, so a 960 px panel is stretched to about 1190 px (shot 13).
   - Pointing at a panel name lights a panel that is often scrolled under the sticky header (shot 09).

   **Fix: on the web, show each panel as its own image** in a CSS grid with an HTML caption, using the crop boxes the figure JSON already has. Add a swipeable panel lightbox and a 3840 px (or tiled) zoom source. This one change would make the site feel like a premium visual product on every screen size. (VD-1, UX-4, UX-11)

4. **The premise has no comparison view.** Four worlds diverge from one change each, yet I cannot put Mexica dress beside Inca, Maya and Haudenosaunee dress, nor compare transport or food. The only cross-world view is the atlas's bar charts of numbers. The travellers, who carry the film from our world into each one, are absent from the site. **Fix: add `/compare/<section>/`** (the same section from the four worlds, side by side), a "this section in the other worlds" strip at the foot of every section, and a "The crossings" page for the four travellers. (IA-1, IA-4)

5. **The first five seconds are text, not world.**
   - On the hub at 1440 px the fold is the title, an 85-word paragraph and a line chart; the four world images begin below 650 px. On a phone the first screen has no image at all (shots 01, 02).
   - On a world page the hero image begins at about y=800, below three statements of the same turning point (shots 04, 05).
   - The visual system speaks in small, tracked IBM Plex Mono capitals (10.5–12.5 px eyebrows, breadcrumbs, plate numbers, infobox keys). It reads like a spec sheet, not National Geographic or Monocle.
   - Colour coding contradicts itself: on the Mexica page the reddest shape on the map is China, while the Mexica state is green (shot 06).

   **Fix: image-led hub and world heads**, the mono face kept for data only, and maps redrawn in the world accents. (UX-1, UX-2, VD-2, VD-3)

What already works, and should be kept:
- Clean semantic structure: one h1, landmarks, a skip link.
- No contrast failures in either theme.
- Visible focus, reduced motion honoured, no horizontal overflow at 390 px or at 200% zoom.
- The contents rail and the previous/next model are sound.
- A strong, original divergence chart.
- The interactive atlas is genuinely impressive.

The problems are about editorial stance and presentation, not plumbing.

## Findings

Severity: **blocker** (stops the product from doing its job), **major** (would visibly change the impression), **minor** (polish). Effort: S (under half a day), M (1–3 days), L (a week or more). Evidence paths are relative to `reviews/ux_shots/`.

### Environment

| id | severity | page/area | finding | evidence | recommendation | effort |
|---|---|---|---|---|---|---|
| ENV-1 | blocker | Search, everywhere | `dist/pagefind/` is missing, so header search shows a developer instruction and the search page returns nothing. `npm run check` passes without it. | 28, 29 | Rebuild; add a check that fails when `pagefind/pagefind.js` is absent; never show npm commands to readers (see CD-6). | S |
| ENV-2 | blocker | All images | `dist/img` was renamed to `dist/img 8` at 00:33 (likely an iCloud sync conflict on the hard-linked image tree); the 4321 preview now shows alt text instead of images. | 30 | Keep `dist` and `.cache` out of iCloud-synced `~/Documents` (a `.nosync` folder or another path); make `check` verify `dist/img/<fid>/640.avif` for every figure. | S |

### Senior UX designer

| id | severity | page/area | finding | evidence | recommendation | effort |
|---|---|---|---|---|---|---|
| UX-1 | major | Hub, first 5 s | The fold is title, an 85-word intro and the divergence chart; the world images start below 650 px (1440) and are entirely off the first screen on a phone. A visitor sees a text page about a visual encyclopedia. | 01, 02, 03 | Make the hub image-led: four full-bleed world panels (anchor image, year, name, one-line turning point) as the fold; shorten the intro to one sentence; move the divergence chart to sit directly under the worlds as the "how they split" explainer. | M |
| UX-2 | major | World overview | The turning point is said three times (turning-point box, lead, infobox "Divergence"), and "Universe" repeats the subtitle; the anchor image starts about 800 px down, under text. | 04, 05, 06 | Open on the anchor image full-width with the world name over it; keep one turning-point statement; drop the "Universe" and "Divergence" infobox rows. | S |
| UX-3 | major | Navigation model | 26 sections per world; 16 have exactly one plate and about 50 words (all four worlds). Reading a world means 26 page loads, many of them a single image and a paragraph. Contents thumbnails are 128 px crops of 3x3 grids, so every row looks the same (low information scent). | 04 | Make the chapter the page (9 per world) with sections as anchored blocks, or let one-plate sections render inline on their chapter page. Thumbnails: one representative panel at 3:2, at least 200 px. | L |
| UX-4 | major | Section page, panel index | The panel index sits below the plate. Hovering "5 Causeway maglev" lights panel 5, which is often scrolled under the sticky header, so the feedback is invisible. | 09 | On wide screens put the index beside the plate (or as numbered hotspots on it); when an item is hovered or focused and its panel is off-screen, scroll it into view or show a mini-map of the grid next to the list. | M |
| UX-5 | minor | Section rail (desktop) | The rail auto-scrolls to the current item on load, which hides the world name and the first chapters; the list is also cut at the bottom ("Tourism and visi…"). | 07 | Pin the world header at the top of the rail and scroll only the list; fade the cut edge. | S |
| UX-6 | major | Header, phone | At 390 px, Atlas, Glossary and About sit off-screen (x = 371–496 px) in a horizontally scrolling strip; the only cue is a faint "A". | 02, 05 | Add a menu button or a second row; at least fade the edge and show a scroll affordance. | S |
| UX-7 | minor | World pager | The last world (Haudenosaunee) has only "Previous world"; there is no route onward or back to all worlds. | 31 | Wrap to Mexica, or add "All four worlds". | S |
| UX-8 | minor | Plate page | The first fold shows only the image and "Plate 47" in the breadcrumb; the title sits below the stage. The plate pager crosses sections (Interiors, Plate 46, to On board, Plate 48) without saying so. | 12, 14 | Put the title and caption in the stage bar; label the section on the pager when it changes. | S |
| UX-9 | minor | Sticky header | The header is 92% opaque with no blur, so text and images ghost through it while scrolling. | 09, 15 | Make it opaque, or add `backdrop-filter: blur()`. | S |
| UX-10 | major | Plate viewer | The largest derivative is 2880 px while masters are 3840 px. "Zoom to panel" upscales a ~960 px panel, which reads soft, including the burned-in label. The button says "Full size 2880 px", which contradicts "full-resolution". | 13 | Add a 3840 px derivative (or a tiled deep zoom) used only past 100%; label the button with the true master size. | M |

### Visual / UI designer

| id | severity | page/area | finding | evidence | recommendation | effort |
|---|---|---|---|---|---|---|
| VD-1 | major | Every plate | Grids are flat images with captions burned in (bold sans in dark pills: a different typeface from the site, and duplicated by the HTML index). On a phone each panel is about 118 px and its label about 5 px. The thin white gutters and pills read as a contact sheet, not a publication. | 08, 10, 14, 32 | For the web, crop panels at build time from the boxes already in the figure JSON and lay them out as a CSS grid of individual images with HTML captions; keep the composite for the ebook and print. A phone then shows a swipeable 1-up carousel. | L |
| VD-2 | major | Type system | Four voices: Alegreya, Alegreya Sans, and IBM Plex Mono for eyebrows, breadcrumbs, chapter labels, plate numbers, infobox keys and grade chips, in 10.5–12.5 px tracked uppercase. The mono gives a spec-sheet or dev-tool tone, and 10.56 px eyebrows are below a comfortable size. | 01, 04, 07, 12 | Keep mono for data only (numbers, API, coordinates). Set eyebrows and breadcrumbs in Alegreya Sans small caps at 12–13 px. Introduce a display size between h1 (70 px) and h2 for plate titles, which are 18 px today and too quiet beside the image. | M |
| VD-3 | major | Colour, maps | World accents are Mexica red, Inca ochre, Maya teal and Haudenosaunee purple. The static maps colour the Indigenous state green (Mexica, Haudenosaunee) or blue (Maya), and China always vermilion, so on the Mexica page the strongest red is China. The four atlas cards look nearly identical at a glance. | 06, 24, 25 | Redraw the static maps with the Indigenous state in its world accent and China as a neutral dark hatch; use the same rule in the atlas's "Relation" palette. | M |
| VD-4 | minor | Drawn plates (divergence, script, fact board) | Information-dense infographics are shown at text-column width; their type renders at about 7–9 px and cannot be read without opening the plate. | 17 | Show drawn plates full-bleed (break out of the column) with an "Open at reading size" call, or rebuild the divergence timeline as HTML/SVG on the history page. | M |
| VD-5 | minor | World contents | Thumbnails are whole 3x3 grids at 128 px; two rows (Story, Grades) show empty grey boxes. | 04, 31 | Use a single representative panel; give text-only sections an icon or no thumbnail column. | S |
| VD-6 | minor | Long texts | Factbook and timeline are raw Markdown: "ROW / ENTRY" table headers, inline `[ADAPTED]` and `(A, I size)` codes, and a page-long bullet list. They are the richest content and the least designed. | 18, 19, 20 | Style A / AD / I as small coloured badges with one legend; render the timeline as a vertical timeline with era bands (Survival, Silver Route century, Engineered lake, Modern federation) that already exist in the divergence plate. | M |
| VD-7 | minor | Atlas, layout | Editorial pages and the atlas use two design languages (GIS-style pills, 20 checkboxes). At 1440 the layers panel and the info card cover about 40% of the map; the globe opens centred on the Pacific with the Mexica state at the rim. On a phone, two world switchers stack (header and atlas). | 25, 27 | Open with layers collapsed and the camera centred on the state; start in Story mode for first-time visitors; hide the header world strip on atlas pages. | M |
| VD-8 | minor | Atlas, capital 3D | The capital view reads as a flat zoning diagram (pastel polygons, ×3 heights barely visible) rather than a city of 30 million; district cards have no pictures. | 26 | Put the street-level plate for each district in its card; default to ×8 or a lower camera pitch for scale. | M |

### Information architect

| id | severity | page/area | finding | evidence | recommendation | effort |
|---|---|---|---|---|---|---|
| IA-1 | major | Cross-world | The same 26 section ids exist in all four worlds, but nothing uses that. You cannot compare dress, transport, food, the city or government across worlds; the atlas "side by side" shows only five numeric bar charts. | 24 | Add `/compare/` (a matrix of 26 sections x 4 worlds) and `/compare/<sid>/` (four columns, same groups); add a "Transport in the other worlds" strip of three thumbnails at the foot of every section. The data is already there. | M |
| IA-2 | major | Naming | Each world carries three or four names: Mexica / Cemanahuac / Excan Tlatoloyan / the Mexica Federation; Haudenosaunee / The Longhouse Confederacy / Haudenosaunee Confederacy. The header uses the people, atlas cards use the universe, the atlas map and cards use the state, and none of them explains the others. | 01, 24, 25 | State one rule ("the Mexica world, Cemanahuac; its state, the Excan Tlatoloyan") in the world head and infobox (a "Names" row) and use it the same way on every page. | S |
| IA-3 | major | World vs Overview | The world page and the "Overview" section duplicate each other. The Factbook, the most complete reference, is buried under the Overview section's single image. The "Long texts" block on the world page lists the four long texts again. Chapters holding one section repeat the title (Overview › Overview, History and divergence › History and divergence). | 04, 20 | Fold "Overview" into the world page; give each long text its own page (Factbook, Timeline, Geopolitics, Story engine) linked from the infobox; collapse single-section chapters. | M |
| IA-4 | major | Travellers | The four travellers (Ximena and the others) and their crossing events, the film's narrative spine, have no page or block; they appear only inside long texts. The Visual Bible has a Travellers tab. | (none: absent) | Add "The crossings": one page with the four travellers, their crossing moments and a link into each world; one "The traveller" block on each world page. | M |
| IA-5 | minor | Glossary | 58 terms: 21 general and largely production meta-terms (Attested, Adapted, Canon), 7 Mexica, 9 Inca, 7 Maya, 14 Haudenosaunee. Body text never links to the glossary. | 23 | Grow to about 30–40 terms per world; auto-link the first occurrence of each term in leads and captions; move meta-terms into an "About the canon" note. | M |
| IA-6 | minor | Section names | Overlaps: "Geopolitics, leaders and military" vs "Defence and civil protection"; "Technology and AI" vs "Digital life and devices". "Story engine and seeds" is writers'-room language. | 04 | Merge the overlapping pairs; rename "Story engine" to "Tensions and futures" (or similar) for readers. | S |
| IA-7 | minor | Encyclopedia to atlas | Atlas cards link back to sections (good), but places named in the text (Tlatelolco, Acapulco, the causeway) are not linked to the atlas. | 08, 26 | Link place names to `/atlas/<wid>/#s=<id>`; add a small locator map to the city and transport sections. | M |
| IA-8 | minor | Tags | Plates carry tags (mexica, transport, vehicles, photo-grid) rendered as chips that are not links; "photo-grid" is a format, not a subject. | 12 | Make subject tags link to filtered search or tag pages; hide format tags. | S |

### Accessibility specialist (WCAG 2.2 AA)

| id | severity | page/area | finding | evidence | recommendation | effort |
|---|---|---|---|---|---|---|
| A11Y-1 | major | Section pages, keyboard | "Skip to content" targets `<main>`, which contains the 30-link rail, so a keyboard user still tabs through every section link before the first plate (the first plate is tab stop 44). It technically meets 2.4.1 but does not help in practice. | probe log | Point the skip link at the article (`h1`) and add a second "Skip the contents" link before the rail. | S |
| A11Y-2 | minor | Alt text | Alt text is templated ("A 3x3 grid of nine photographs from the Mexica world… Panels, left to right and top to bottom: …"), so a screen-reader user hears the panel list twice (alt, then the index). It names the panels but does not describe what is visible. | 12 | Write real per-plate alt text (scene, people, setting) and, with VD-1, per-panel alt text; name the tile link with the plate title only. | M |
| A11Y-3 | minor | Header search | `aria-expanded` on `input type=search` is not allowed for that role (axe: critical, every page). | axe | Give the input `role="combobox"` (ARIA 1.2 pattern) or drop `aria-expanded`. | S |
| A11Y-4 | minor | Brand link, panel buttons, hub chart | Accessible names do not contain the visible text (2.5.3 Label in Name): the brand link, the plate page's "Panel 1: …" buttons (10 per plate), and the chart labels. | axe | Start each aria-label with the visible text, or drop the aria-label and add visually hidden text after it. | S |
| A11Y-5 | minor | Touch targets | At 390 px the hub card links "Atlas" and "Contents" are 12 px tall; breadcrumb links 16 px; the atlas comparison table links 17 px (axe target-size on /atlas/). | 02 | Pad inline links to a 24 px hit area. | S |
| A11Y-6 | minor | Landmarks | Two navs named "Mexica sections" (rail and phone menu), repeated "Table" regions in long texts, and a duplicate "Reference" nav on the hub (axe landmark-unique). | axe | Name them uniquely (or hide the inactive one from the accessibility tree at each breakpoint); give table regions their caption. | S |
| A11Y-7 | pass | All | No colour-contrast violations in light or dark on 12 pages. 2 px accent focus ring on every stop. `prefers-reduced-motion`: 0 transitions and 0 animations. No horizontal overflow at 390 px or at 200% zoom. One h1 per page. Atlas: reduced motion stops knots and flights. (The map canvas itself could not be axe-tested.) | 33 | Keep. Add an axe run to `npm run check`. | S |

### Content designer

| id | severity | page/area | finding | evidence | recommendation | effort |
|---|---|---|---|---|---|---|
| CD-1 | blocker | Grades everywhere | Production grades are reader-facing: a chip on every plate (A+ to C, "pending", "to redraw"); on the plate page *"8 panels to be remade before A+. Main issue: A stepped-pyramid hill town on the horizon and Italian cypress"* (171 pages); the "Expert grades and canon notes" section with *"believability 5.4/10"*, *"banned grade"*, *"Open fixes"*, *"Kit status: To do: World bible"*. For a film-world encyclopedia this destroys suspension of disbelief and tells every reader the pictures are wrong. | 12, 15, 16 | Build a reader edition and a studio edition from the same content (`STUDIO=true` at build, or a `/studio/` route behind access). The reader edition drops the grade chips, notes, grades section, kit and fixes; keep "Attested / Adapted / Invented" as reader-facing canon notes. | M |
| CD-2 | major | Plate metadata, footer | "Made with: GPT Image via Krea, 26 Oct 2026", "Panel names from: encyclopedia", "Master 3840 × 2160 px; shown up to 2880 px", "Form: Plate of photographs"; "This section as JSON" and "JSON" links in the reading flow; the footer on every page says "No render contains writing". "Render" is production jargon on 333 pages. | 08, 12 | One credits paragraph on About ("images made with AI image models under the direction of …"); JSON links only in the footer Data column and on About; footer line becomes "Every caption and sign is set in type, never drawn by the image model". Move the rest to the studio edition. | S |
| CD-3 | major | Drawn plates | The divergence plate prints its source paths inside the image: *"Sources: docs/canon/mexica-timeline.md (its rulings win), canon/mexica/factbook.md …"*. | 17 | Re-export the drawn plates without file paths (credit "Sources: the Four Suns canon" in the HTML caption). Check all four worlds' drawn plates. | S |
| CD-4 | major | Captions | Panel labels are 2–4 words; the plate "Description" is the templated alt text; there is no "what you are looking at / how it works / where it comes from" layer. The canon has the facts (transport mode shares, materials, heritage rules), but they never reach the image. | 08, 12 | Write per-panel captions of 1–2 sentences in a consistent pattern (what it is · how it works or who uses it · the heritage rule it follows). Start with Transport, Dress (Everyday and Occasions), The city, Food. This is the single biggest lift in perceived quality. | L |
| CD-5 | minor | Long texts | Each long text opens with "Key: A = attested … AD = adapted … I = invented" and carries inline `[ADAPTED]`, `(A, I size)`, `~` codes and "Row / Entry" table headers. | 18, 19, 22 | Explain the A / AD / I system once (About and glossary); render the codes as badges (VD-6); give tables meaningful headers. | S |
| CD-6 | minor | Search error | Reader-visible developer copy: "Search is built with the site. Run npm run build and npm run preview to use it." | 29 | Use "Search isn't available in this preview." (Developers can read the console.) | S |
| CD-7 | minor | Hub "How to read" and cards | Step 4 ("A section appears only when its images exist") is false: every world has all 26 sections, including image-less Story and Grades. Hub cards label the capital's population "Population: About 30 million (capital)". | 03 | Rewrite step 4 or drop it; label the field "Capital, people". | S |
| CD-8 | minor | Tone | "the production team's best reading of the sources" (glossary lead, grades page) puts the production team in the reader's frame. The mono line under the canon notes reads like a disclaimer. | 16, 23 | "Names in Indigenous languages are our best reading of the sources and will be reviewed by language consultants and the peoples concerned." Set it as an editor's note, not in mono. | S |
| CD-9 | minor | Mexica Story section | There is no section lead (0 words), so the page goes from the title straight to a horizontal rule and "Long text". | 22 | Add a two-sentence lead (the central question, the main tension). | S |

## Suggested order

1. **Today:** ENV-1 and ENV-2 (a working build), CD-6, CD-3.
2. **This week (largest change in impression):** reader/studio split (CD-1, CD-2), image-led hub and world head (UX-1, UX-2), mono face kept for data only (VD-2), header fixes (UX-6, UX-9), skip-link fix (A11Y-1).
3. **Next:** individual panels with HTML captions and a 3840 px zoom (VD-1, UX-4, UX-10), compare pages and the crossings page (IA-1, IA-4), maps in world accents (VD-3).
4. **Editorial pass:** per-panel captions (CD-4) and the consolidation from 26 thin pages to chapter pages (UX-3, IA-3).

## Method notes

- Pages captured: hub, two world pages, overview, history, dress, transport, grades, story, geopolitics, one plate page, glossary, about, atlas index, Mexica atlas (world and capital 3D), search, 404. Each at three widths and both themes, plus full-page captures.
- Interactions tested: header search (`/` then typing), figure viewer (panel hover and click-to-zoom, `+ − 0` and arrow keys, click zoom), section panel index hover, phone contents menu, theme toggle, keyboard tab order (45 stops), 200% zoom (720x450), reduced motion, atlas mode switch.
- Content counts are from `content/` (sections front matter, figure grades, glossary).
- Scripts and raw outputs are in the session scratchpad (`uxqa/shots.mjs`, `probe.mjs`, `axe.mjs`, `axe_results.json`).
