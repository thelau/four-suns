# Four Suns website: expert review, round 2

1 Nov 2026. I reviewed the rebuilt site (`site/dist.nosync`, built 1 Nov 13:40) on localhost:4321, using Playwright (Chromium) at 390, 768, 1024, 1440 and 1920 px in light and dark themes. I also ran axe-core 4.10 (WCAG 2.2 A/AA plus best practice) on 15 pages: light at 1440 and 390, and dark at 1440. Keyboard, reduced-motion, search, civilisation-menu and plate-viewer tests were scripted. I measured weight, LCP and CLS from the Performance API. Screenshots are in `reviews/ux_shots/r2_expert/` (`NN_*.png/jpg`). No site code was changed.

Panel: UX lead (IA, findability, heuristics), visual and interaction designer (Awwwards bar), accessibility and front-end performance specialist (WCAG 2.2 AA).

## Verdict

The structure is now right. You choose one civilisation, the civilisation menu takes you to the same topic in another one, the `[` and `]` keys work, search is scoped, and the per-panel captions finally explain the pictures. Plumbing is excellent: axe is almost clean in both themes, CLS is close to 0 and LCP is under 100 ms locally. Three things keep it from the "world class but fast" bar:

1. **The production layer is still shown to readers.** Grades, "panels to be remade", "Made with GPT Image via Krea", kit status and believability scores all appear on reader pages. This was blocker CD-1 in round 1, and it has not been fixed.
2. **Topic pages open on text, not images.** The first image sits at y=1079 on Transport and y=1800 on Inca Dress at 1440 px (y=2755 on a phone).
3. **The grids are still flat contact sheets with the labels burned in.** The labels duplicate the new HTML captions and are about 5 px tall on a phone.

## Scorecard

| Area | Score | One line |
|---|---|---|
| IA and navigation | 7.5 | One civilisation at a time works well: the menu lands on the same topic, the pager and the `[` `]` keys work, and search is scoped. Single-topic chapters still repeat their names, and the names of things are inconsistent. |
| Visual design | 6 | The editorial grid and the Newsreader/Inter Tight pairing are calm and good. But topic heads are text walls, the grids carry burned-in labels, eyebrows are 11.2 px mono, the maps use the wrong colours and two thumbnails are grey boxes. |
| Image handling | 6 | Main figures are never cropped (natural aspect, good). But the thumbnail of a 3x2 grid shows the wrong crop, phone panels are 118 px wide, the zoom stops at 2880 px, and map plates cannot be read at column width. |
| Interaction | 8 | The civilisation menu (Escape, click outside, focus return), the header search with arrow keys, the phone contents menu and the plate viewer keys all work. The header button is misaligned, and the sticky bar leaves a gap. |
| Responsive | 7 | No horizontal overflow at any width. On a phone the sticky header and contents bar take 164 px (19%). Tablets get the phone layout up to 1080 px. |
| Accessibility | 9 | axe finds 0 serious issues on 45 runs, only nested `complementary` landmarks. Contrast passes in both themes, the skip link now lands on the article, focus rings are visible and reduced motion is honoured. |
| Performance | 7.5 | LCP is 40–90 ms locally and CLS ≤ 0.017 everywhere except /search/ (0.27). Fonts are 319 KB in 16 files on every page, five times the images on a phone topic page (63 KB). |
| Leftovers (production, cross-civilisation) | 3 | Grades on 334 pages, "panels to be remade" on 152, "Krea" on 189, file paths inside plates and on About and the atlas. "China, on every map" hints at the other universes. |
| **Overall** | **6.5** | Fast and sound, but not yet an editorial product. Fix P0 and the P1 items and it reaches 8+. |

## Prioritised fixes

### P0: blocks the bar

**P0-1. The production tracker is reader-facing (round-1 CD-1 and CD-2, unchanged).**
- Evidence:
  - The plate chip (`C+`, `B-`, `pending`, `to redraw`) appears on every plate block, 334 pages in all (shots 09, 18).
  - The plate aside says *"Expert grade … 8 panels to be remade before A+. Main issue: … Italian cypress"* (152 pages), *"Made with GPT Image via Krea"* (189 pages), "Panel names from: figure index" and "Master 3840 × 2160 px; shown up to 2880 px" (shot 18).
  - The topic "Expert grades and canon notes" exists in all four civilisations. It shows a 60-row grade table, "Open fixes", "believability 5.5/10", "Kit status: To do: World bible" and "being remade from 1 Nov 2026" (shot 15).
- Fix:
  - `components/FigureBlock.astro`: delete the `{fig.grade && <span class="chip grade" …>}` line.
  - `pages/[wid]/figures/[fid].astro`: remove the Expert grade, Made with, Panel names from and Master rows from `.meta`. Keep Form and Tags.
  - `lib/content.ts` `worldChapters()`: drop the `grades` section from reader builds, behind a `STUDIO` env flag so Laurent can still build the studio edition. Move the Attested/Invented canon notes into Overview, where `.realnote` already links to them.
  - Put one credits line on About: "Images made with AI image models under the direction of Laurent".

### P1: large gain in quality or speed

**P1-1. Topic pages open with no image.**
- Evidence: the first image starts at y=1079 on `/mexica/transport/`, y=1800 on `/inca/dress/` and y=1258 on `/haud/city/` at 1440 and 1920 px. On a 390 px phone it starts at y=1505 and y=2755 (shots 08, 10, 13). The fold is the h1, the lead and an 8-row "Key facts" table.
- Fix: in `pages/[wid]/[sid].astro`, render the first group's first `FigureBlock` directly after `.shead`, then the `.specs` block. Alternatively, at ≥1320 px move `.specs` into `.drail` (it is data, so it belongs in the data rail), and below that width wrap it in `<details class="specs" open>` collapsed to 3 rows.

**P1-2. The contents page opens on a map and repeats the turning point five times.**
- Evidence: "1520" (turning-point tag), the subtitle "Cortés dies at Otumba…", the lead "…Cortés dies at Otumba in 1520…", "The idea", then "1520 the turning point" in the numbers row (shots 05, 07). The only image above the fold is the world map at 400 px, where Mexica is green and China is the reddest shape. The city image starts at y≈1010 (1440) and after y=1106 on a phone, below the map.
- Fix:
  - `pages/[wid]/index.astro`: put the city anchor (`.wh-hero`) in the `.wh-side` slot instead of the world map; the map lives on Geography and in the Atlas.
  - Remove the `.qa` "The idea" row, and remove the turning-point year from `.nums`.
  - On phones, use `order` to place `.wh-side` straight after the h1.

**P1-3. The grid images still have their captions burned in (round-1 VD-1).**
- Evidence: every 3x3 plate shows white bold pills ("Lake water-bus") that repeat the HTML captions directly below. On a 390 px phone a panel is 118 px wide and its pill is about 5 px tall (shots 17, 19). The pill on panel 4 is also clipped at the gutter ("( Vertical bus").
- Fix: in `scripts/build-images.mjs`, build the web derivatives from the uncaptioned masters in `renders/current/<world>/` (not `_captioned`); keep the captioned files for the ebook. The `.cell i` number badges already exist. On `(hover: none)`, show them all the time (`.cells .cell i { opacity: 1; scale: 1 }`) so readers can match a panel to its caption.

**P1-4. A 3x2 grid thumbnail is cropped wrongly (it breaks the no-crop rule).**
- Evidence: the "Five cities" thumbnail in the data rail of `/mexica/geography/` shows panel 1, the white gutter and the top of panel 3 (shot 41). `Picture.astro` (`c1`) sets the image width to `cols × 100%` inside a 16:9 box. That only works when rows equal cols.
- Fix: in `Picture.astro`, pass `--gr:${fig.rows}` too and set `.ph.c1 { aspect-ratio: calc(16 * var(--gr)) / calc(9 * var(--gc)); }` (the panel's own aspect). Or crop from `cellBoxes(fig)[0]` with `object-view-box: inset(…)`, with a fallback.

**P1-5. File paths and internal notes are printed inside images and pages (round-1 CD-3).**
- Evidence:
  - The divergence plate footer: *"Sources: docs/canon/mexica-timeline.md (its rulings win), canon/mexica/factbook.md … await a Nahuatl and a calendar consultant"*.
  - The transit map: *"Network: Four Suns city plan (canon/mexica/city_plan.json)"* (scratch crops, shot 37).
  - About, "This edition": *"scripts/export_content.py … bible/build.py, bible/enc_sections.json, renders/current/, canon/, docs/canon/"*.
  - The atlas attribution: *"Drawn from canon/inca/world_states.json … the cartographer's elevation cache; labels set in Alegreya"*.
  - About, "Type": it still says *"Alegreya … served by Google Fonts"*. The site uses Newsreader, Inter Tight and Plex Mono, self-hosted, which contradicts the line "fonts are served from this site" on the same page (shot 23).
- Fix:
  - Re-export the drawn plates and maps (`maps/src/*`, the divergence script) with "Sources: the Four Suns canon".
  - `pages/about.astro`: delete the "This edition" sources row and correct the Type row.
  - `pages/atlas/[wid].astro`: shorten the attribution to "Natural Earth; relief from public elevation data".

**P1-6. Search excerpts run words together and double up.**
- Evidence: "cacao**A** stallholder", "Xoconochco**A** grower", "classroom**Children**", "Tram interior**Riders**", "Made with**drawn in code**", and a trailing "zoom" (shots 21, 28). The same text appears twice, as "Mexica · Plate 35 Economy and money" and "Cemanahuac · Economy".
- Fix:
  - `FigureBlock.astro` and `[fid].astro`: put a real space or separator between `<span class="lb">` and `<span class="tx">` (`{c.label}</span>{" "}<span class="tx">`).
  - Add `data-pagefind-ignore` to the plate `.meta` aside and to the "zoom to this" button text.
  - Index plate pages under a `type:plate` filter, and drop a plate hit when its section is already in the results (`scripts/search.ts`).

**P1-7. Fonts weigh more than the content.**
- Evidence: 16 woff2 files and 319 KB on every page. Inter Tight latin-ext is downloaded in three weights (110 KB) on Transport, against 63 KB of images on a phone.
- Fix: in `layouts/Base.astro`, switch to `@fontsource-variable/inter-tight` and `@fontsource-variable/newsreader` (one file per face, latin only). Load latin-ext only for Newsreader 400, which covers Indigenous names with macrons. Drop Plex Mono 400. Target: under 120 KB of fonts.

**P1-8. Search page layout shift: CLS 0.27.**
- Evidence: the footer jumps when the results arrive (measured on `/search/?q=tram`). The page also loads 1.4 MB of 26 thumbnails for 150 px slots.
- Fix: in `styles/global.css`, add `.searchpage { min-height: calc(100vh - 160px); }`. In `scripts/search.ts`, request the 640 AVIF (or a 320 w size) for result images and set `width`/`height` on them.

### P2: polish that judges notice

| # | Page | Evidence | Fix |
|---|---|---|---|
| P2-1 | Header, every civilisation page | The civilisation button sits 3 px high at 1440 (`.civ` box 45 px tall against a 38 px button), and at ≤1180 px it touches the top edge (y=0; shots 12, 13, 19) | `global.css`: `.civ { display:flex; align-items:center; height:38px; } .civ::details-content { display: contents; }`; at ≤1180 px add `.top-in { padding-top: 6px; }` |
| P2-2 | Topic pages ≤1080 px | The sticky "Contents" bar is at `top:105px` but the header is 97 px, so text shows through an 8 px slit while scrolling (shot 33) | Set the header height in a variable (`--hdr: 97px` at ≤1180 px) and use `.railm { top: var(--hdr); }` |
| P2-3 | Phones | Header, nav row and Contents bar together take 164 px of 844 | At ≤760 px, hide `.nav` (Contents, Atlas, Plates and Glossary are already in the Contents menu's `.side`), or merge the Contents bar into the header row |
| P2-4 | Atlas `/atlas/<wid>/` | The Layers panel opens by default; with the info card it covers about 40% of the 1440 map. Labels are in Alegreya (the old face). The Mexica state is green while the Mexica accent is red; China is red. The legend says "China, on every map", which points at the other universes (shot 38) | Start with `#am-layers` closed at all widths; set map labels in Newsreader; colour the state with the civilisation's accent and China in a neutral hatch (also in `maps/src/map*.py` for the static maps, round-1 VD-3); legend: "China" |
| P2-5 | Topic pages, map and infographic plates | The transit map shown at 862 px has 6–8 px type (shot 37) | `FigureBlock` gets `class="fig wide"` for `kind: map/drawn`; `.article .fig.wide { grid-column: 2 / -1; }`, and add "Open at reading size" |
| P2-6 | Plate page | The title and caption sit below the stage (only "Plate 51" in the breadcrumb at the fold). The top size is 2880 px for a 3840 px master. The tags ("photo-grid") are not links. The "Description" is templated alt text (shots 17, 18) | Put the h1 and caption in `.fp-head` above `.stage`; add a 3840 derivative used past 100% zoom; remove `.tags`; replace the Description with written alt text |
| P2-7 | Contents | Chapter 09 shows two empty grey thumbnails (Story engine, Grades) (shot 06) | Use `.tcard.nothumb` without the grey box (`grid-template-columns: 0 1fr`) or a small icon; Grades disappears with P0-1 |
| P2-8 | Rail and phone menu | Single-topic chapters repeat their names ("Overview › Overview", "History and divergence › History and divergence"). At 1440x900 the rail auto-scrolls past "Contents / Cemanahuac" and chapter 01 (shots 08, 31) | `WorldRail.astro`: when `c.items.length === 1`, render only the link; pin `.rail .home` with `position: sticky; top: 0; background: var(--paper)` and scroll only the list |
| P2-9 | Naming | Search labels say "Mexica · Plate 35" in one place and "Cemanahuac · Economy" in another. The 404 page lists "Mexica / Cemanahuac" while the header uses "Cemanahuac". The atlas h1's accessible name reads "Atlas of the Mexica world · 2035Cemanahuac" | Use the universe name everywhere in the UI, with the people's name as a secondary line. Add a space or `<br>` in the atlas h1 |
| P2-10 | Every topic page | "For machines /api/v1/…json" block in the data rail, "This plate as JSON", "JSON" in the contents infobox | Keep the API in the footer's Data column and on About only |
| P2-11 | Type | Eyebrows, rail chapter labels and `.pl` are 10.5–11.2 px tracked mono capitals (`.eyebrow 0.7rem`, `.rail .ch 0.66rem`) (round-1 VD-2, unchanged) | Raise to 0.78rem, or set them in Inter Tight 600 small caps (`font-variant-caps: all-small-caps; letter-spacing: .04em`); keep mono for numbers and the API |

### P3: small

- **Search input focus:** there is no outline, only a 1 px border colour change (the only stop without a ring in the tab test). Add `.search input:focus-visible { box-shadow: 0 0 0 2px var(--a-ink); }`.
- **Brand link on phones:** the target is 18×34 (icon only). Add `.brand { min-width: 44px; }` at ≤760 px.
- **Nested landmarks:** axe reports `landmark-complementary-is-top-level` on `/mexica/` (`.realnote`, `.wh-side`) and in the atlas (`#am-layers`). Use `<section aria-labelledby>` instead of `<aside>`.
- **Counts disagree:** the home page says "58 plates" for Mexica while `/mexica/figures/` says "59 plates". About says "236 plates" while the home cards add up to 232.
- **Search clear button:** `/search/` shows the default blue WebKit clear (x). Style `::-webkit-search-cancel-button` or hide it and add your own.
- **Copy:** the 404 page says "it may have moved when the site was rebuilt. Addresses are built from stable ids" (developer speak). The Story engine text says "what a Seldon model would…". The Factbook tables still use "Row / Entry" headers. "Story engine and seeds" is still writers'-room language (round-1 IA-6).
- **Glossaries:** still 7–14 terms per civilisation (round-1 IA-5).
- **`sizes` too small:** the attribute gives an 820 px slot while the reading column renders at 862 px. Correct the `sizes` string in `[sid].astro`.

## Regression table against round 1

| Round-1 id | Status | Note |
|---|---|---|
| ENV-1 no search index | Fixed | `pagefind/` is present; header and page search work |
| ENV-2 images vanished (iCloud) | Fixed | `dist.nosync` |
| UX-1 hub text-first | Mostly fixed | Images at y=447 (1440) and 598 (390); a strong list layout |
| UX-2 world head repeats the turning point, image low | Not fixed | Now stated five times; city image at y≈1010 (P1-2) |
| UX-3 26 thin pages | Partly | 27 topics; contents cards now have 2-line leads; thin sections remain |
| UX-4 panel index far from panel | Changed | Captions are richer, but the list is now longer below the image; hover still lights panels off-screen |
| UX-5 rail auto-scroll hides the top | Not fixed | At 1440x900 (P2-8) |
| UX-6 phone nav off-screen | Fixed | Second row |
| UX-7 last world has no onward link | Fixed | The pager wraps to Contents |
| UX-8 plate title below the stage | Not fixed | P2-6 |
| UX-9 header see-through | Fixed | Opaque |
| UX-10 zoom capped at 2880 | Not fixed | Button still says "Open the 2880 px copy" |
| VD-1 burned-in captions | Not fixed | P1-3 |
| VD-2 mono eyebrows | Partly | New faces; eyebrows still 11.2 px mono |
| VD-3 map colours | Not fixed | P2-4 |
| VD-4 drawn plates at column width | Not fixed | P2-5 |
| VD-5 thumbnails | Partly | First panel used (good); grey boxes remain; 3x2 bug (P1-4) |
| VD-6 long texts raw | Partly | A/I badges and key added; "Row / Entry" remain |
| VD-7 atlas layout | Not fixed | Layers panel open by default |
| IA-1 compare view, IA-4 travellers | Superseded | Out of scope by the approved rules (one civilisation at a time, no travellers) |
| IA-2 naming | Partly | The header uses the universe name; search, 404 and atlas still mix names |
| IA-3 Overview duplicates the world page | Not fixed | Overview topic still exists; single-topic chapters repeat |
| IA-5 glossary thin | Not fixed | 7 Mexica terms |
| IA-6 section names | Not fixed | "Story engine and seeds" |
| IA-8 tags | Not fixed | "photo-grid" chip |
| A11Y-1 skip link | Fixed | Lands on the article; the next stop is in the content |
| A11Y-2 templated alt text | Not fixed | Description still templated |
| A11Y-3 `aria-expanded` on the search input | Fixed | |
| A11Y-4 label in name | Fixed | Panel buttons: "1 Lake water-bus, zoom to this" |
| A11Y-5 touch targets | Mostly fixed | Phone min-height rules; brand icon 18 px wide |
| A11Y-6 duplicate landmarks | Fixed, but a new nesting issue | P3 |
| A11Y-7 contrast, focus, motion | Still passing | 0 contrast failures in 45 runs |
| CD-1 grades reader-facing | **Not fixed** | P0-1 |
| CD-2 toolchain and JSON in the reading flow | Not fixed | P0-1, P2-10 |
| CD-3 file paths in plates | Not fixed; also on About and the atlas | P1-5 |
| CD-4 panel captions | **Fixed** | 1–2 sentence captions on every grid; the biggest gain this round |
| CD-5 A/AD/I codes | Partly | Badges and key |
| CD-6 developer copy in search | Fixed | |
| CD-7 hub step 4, population label | Fixed | |
| CD-8 "production team" tone | Mostly fixed | Glossary lead rewritten |

## What to keep

- **Civilisation menu.** The universe name, the people and capital, and the year; you land on the same topic, and Escape returns focus. This is the right control and it scales: the filter appears after 6 entries.
- **Topic-page skeleton.** Contents rail, reading column, data rail ("On this page", plates); the topic pager with `[` `]` key hints; "Topic 21 of 27".
- **Per-panel captions.** Numbered, with label and sentence, in reading order. This is now an encyclopedia layer, not a gallery.
- **Key facts tables.** Dense and well set, with a source line and a link to "What is real, what is invented". Keep the content; just move it below the first image (P1-1).
- **The home list.** Year, image, name, turning point and the 2035 question, with the facts beside them and a turning-point/name sort.
- **Plate viewer.** Dark stage, keyboard zoom (`+ − 0 F`), panel zoom from the caption list, true full screen.
- **Plates index.** Kind and chapter filters plus a text filter and a live count.
- **Plumbing.** Opaque sticky header, explicit width/height and colour placeholders on images (CLS ≈ 0), AVIF/WebP/JPEG `srcset`, reduced motion, light and dark via `light-dark()` with AA accents in both themes, print styles, and no third-party requests.

## Method

- **Pages:** `/`, `/mexica/`, the Transport, Inca Dress, Maya History, Haudenosaunee Grades, Maya Food and Haudenosaunee City topic pages, `/mexica/figures/`, two plate pages, both glossaries, `/search/?q=tram`, `/atlas/`, `/atlas/mexica/` (WebGL through SwiftShader), `/about/` and the 404 page.
- **Scripts and raw output** (scratchpad `uxexpert2/`): `shots.mjs`, `interact.mjs`, `axe.mjs` with `axe_results.json`, `res.mjs`, `fy.mjs`, `thumbs.mjs`, `metrics.json`.
- **Leftover counts** come from a scan of the built HTML with scripts and styles stripped (`ctx.py`).
- **Timings** are localhost figures. Read LCP as relative, not as field data.
