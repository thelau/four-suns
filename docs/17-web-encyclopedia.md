# Four Suns website: civilisation design for four parallel worlds (plan, 31 Oct 2026)

Naming, 1 Nov 2026 (Laurent): "I would not call it an encyclopedia but like a civilization design." Reader-facing name: **Four Suns**, descriptor **"Civilisation design for four parallel worlds"** (British spelling); never "encyclopedia" in reader text. The file name stays. Travellers and the film framing are dropped from all reader-facing material (same day).

Laurent, 31 Oct: "I don't think an artifact on claude.ai is the right format anymore … we should build our own web-based
encyclopedia, knowing we may make it available as a service, to bots, but also something you could put an ebook together
about to read." The claude.ai Artifact (v64) stays as it is; new work goes here.

## Principle: one content source, three outputs

```
canon/, bible/build.py data, bible/enc_sections.json, renders/current/, maps (today's sources)
        │  scripts/export_content.py  (phase 1; later content/ becomes the only source)
        ▼
content/   structured, versioned, human-editable (JSON + Markdown)
        ├──► site/      Astro static website: people
        ├──► site/ api  static JSON API + llms.txt + OpenAPI; MCP server later: bots and services
        └──► ebook/     EPUB 3 + print PDF: readers
```

## content/ schema (v1)

- `content/site.json`: title, intro, how_to_read, credits, world order, chapters (id, title, lead, section ids), sections (id, title, chapter).
- `content/glossary.json`: [{term, world|null, definition, see_also}].
- `content/worlds/<wid>/world.json`: id, name, universe, turning_point {year, text}, capital, core, tension, accent, pattern, lead, infobox [[k, v]], canon_notes {attested, invented, ...}, people_note, review, grades_summary.
- `content/worlds/<wid>/sections/<sid>.md`: YAML front matter {id, title, chapter, order, groups: [{name, lead, figures: [fid, ...]}]} + the section lead and any prose (Markdown).
- `content/worlds/<wid>/longform/<lid>.md`: factbook, timeline, geopolitics, story engine (front matter {id, title, lead}).
- `content/figures/<wid>/<fid>.json`: id, world, section, group, title, caption, kind, rows, cols, cells [{n, label, text}], master {path (repo-relative 4K source), width, height}, alt (written for screen readers: what the image shows, built from caption + cell labels), grade {grade, note}, credits {made_with: "GPT Image via Krea" | "drawn in code", date}, tags.
- `content/geo/<wid>/`: world_states.json and city_plan.json (copies of canon) + the cartographer's GeoJSON export.
- Every id is a stable slug; URLs and API paths derive from ids, never from titles.

### Schema v1 as built (31 Oct, phase 1: scripts/export_content.py, checked by scripts/check_content_parity.py)

Fields added or made precise while exporting the live Artifact encyclopedia (the predecessor) (the list above stays the summary; this is the contract):

- `site.json`: + `schema` ("four-suns-content/1"), `subtitle`, `eyebrow`, `images_note`, `canon_general` {intro, kinds [{name, text}], note} (the reference page's canon notes), `credits` as [{name, text}], `worlds` (order), `sections` also carry `groups` (default group order) and `textual`; `generated` {by, date, sources}.
- `glossary.json`: + `id` (`<wid>-<term slug>`); `world` is the world id or null (general); `see_also` = ids of other terms (same world or general) named in the definition.
- `world.json`: + `order`, `infobox_figures` {map, factboard, hero} (figure ids), `sections` (section ids in page order), `longform` (ids), `canon_folder`. `turning_point.year` is an int or null. `infobox` does NOT include "Central question": renderers append ["Central question", tension]. `grades_summary` = {items [{item, grade, note}], fixes [...]} as published; also `review` [{verdict: good|drift, text}], `missing` [{priority, item, why}], `kit` [{item, done}], `gaps` (the "still to make" line under the lead), `to_make_notes` {section: text} (editor notes from enc_sections, not shown today).
- `sections/<sid>.md` front matter: + `world`, `textual`, `longform` [lid] (long-form texts attached under the section), `to_make` [text]; each group has `row` (true = maps/scale shots shown side by side). A group named "" is the section's single untitled group. Body = the section lead (Markdown). Special blocks are rendered from world.json: history = turning point box, dress = `people_note`, grades = canon notes + grades + review + missing + kit.
- `longform/<lid>.md`: ids are `factbook`, `geopolitics`, `story`, `timeline` (the old Artifact's `lf-` prefix dropped); front matter + `world`, `sources` (canon files, joined with a blank line when several); body = the canon Markdown verbatim.
- `figures/<wid>/<fid>.json`: `fid` = `<wid>-<kind>[-<title slug>]` (title without its "Atlas:/Variation:/Display:/Digital:/Geopolitics:/Scale:" prefix; omitted when it only repeats the kind), e.g. `inca-arch-t1-timeline-part-1`, `inca-atlas-seasons`. `section`/`group` are null for the infobox-only fact board. + `form` (photo | photo-grid | plate | map; plates and maps are "drawn in code"), `labels_from` ("figure index" (was "encyclopedia" until 1 Nov 2026), or "caption spec (<file>)" when the labels exist only as captions drawn into the image), `bible_url` (the file the current encyclopedia shows; phase-1 bridge, dropped in phase 2). `rows`/`cols` come from the caption spec of the master (cities: 2 across, 3 down); `cells` is empty for single frames. `master` = the best 4K file with the same content (renders/current, canon plates, maps/out PNGs), chosen by content match: largest, then not the bible copy, then newest, then lossless. `grade` = {grade, note (as published), after_fixes, date, source}.
- `geo/<wid>/`: world_states.json and city_plan.json. The cartographer's GeoJSON export stays in `atlas/data/<folder>/` and is read by the site build directly (served as `/api/v1/geo/<wid>/<layer>.geojson` with the manifest `atlas.json`; see site/README.md, Atlas).

### Panel captions (1 Nov 2026)

- `figures/<wid>/<fid>.json` `cells[]` is now `{n, label, text, pending_rerender?}`. `text` is the reader caption of the
  panel: 1-2 sentences, at most 220 characters, British English, saying what the panel shows in the world and why it
  matters, written from the canon paragraph for that panel (atlas chapters, leftovers, economy_interiors,
  religion_governance, ai_tension, digital, display, geopolitics, variation-sheet specs, spec.json, the fix-job scenes
  that made the current picture). `pending_rerender: true` (present only when true) marks a panel that a held render
  wave will replace; its text describes the picture shown now. Labels are unchanged (they are drawn into the images).
- Source: `content/panels/<wid>.json` (hand-written, never generated or pruned): `{schema: "four-suns-panels/1", world,
  figures: {fid: [{n, label, text, basis: "canon" | "conservative", source, pending_rerender}]}, mismatch: [{fid, n,
  note}]}`. `basis: "conservative"` = no canon paragraph exists for that panel; written from the section text and the
  label only, and listed for the world expert in content/EDITING.md. `source` points at the canon passage; `mismatch`
  lists panels whose current picture does not match its label (for the render backlog). `basis`, `source` and
  `mismatch` stay in the sidecar; only `text` and `pending_rerender` reach the figure files.
- The exporter copies the texts into the cells (matched by n; a label that differs from both the export and the figure file skips the text with a warning). Edited
  figure files take new or changed texts through the usual NOTICE and `--merge`, which now merges `cells` panel by panel
  (by n) and key by key, so a hand edit of one panel's text in a figure file survives and does not block the others.
- Outputs: the figure page lists each panel's label with its text (the list item lights its panel on hover or focus; the
  label button zooms to it and is described by the text); section pages show the same list under every plate; the API
  figure JSON carries `cells[].text` and `cells[].pending_rerender` (OpenAPI `Cell`); llms-full.txt lists
  "n. label: text" per panel; the EPUB/PDF figcaptions give each numbered label its text.

### Reader edition (31 Oct): edited files and added keys

content/ is now edited by hand to publication quality (content/EDITING.md). A file carrying `edited: true` is never
overwritten by the exporter (bases in content/.upstream/, notices on upstream change, `--merge` / `--rebase`). Keys added,
none renamed: `edited` (every edited file; on each glossary entry), `site.json` `author`, `creators` [{name, role}],
`how_to_read_web` and `how_to_read_book` (`how_to_read` stays = the web variant), figure `credits.date_basis` (the date is
when the picture last changed, not the export date). General glossary terms have `world: null` and ids `general-<term>`.

## site/ (Astro, static output)

Routes: `/` hub · `/<wid>/` world overview with chapter nav · `/<wid>/<sid>/` one page per section · `/<wid>/figures/<fid>/` one page per image (zoomable 4K, cell labels, grade, alt text) · `/atlas/` and `/atlas/<wid>/` (MapLibre GL, our own GeoJSON, no outside tiles) · `/glossary/` · `/about/` · search (Pagefind, built at compile time).
Images: responsive AVIF/WebP derivatives (640/1280/1920/2880) from the 4K masters at build; masters never shipped inline.
Design: carry over the old Artifact encyclopedia's design system (bible/enc_assets/enc.css tokens, fonts, world accents, light/dark).
Accessibility: alt text on every image, keyboard nav, contrast checked in both themes.

## API for bots (static first)

`/api/v1/index.json` (worlds, sections, counts, version) · `/api/v1/worlds/<wid>.json` · `/api/v1/worlds/<wid>/sections/<sid>.json` · `/api/v1/figures/<fid>.json` · `/api/v1/glossary.json` · `/api/v1/geo/<wid>/states.geojson` (and routes, city) · `/openapi.json` · `/llms.txt` (short index) and `/llms-full.txt` (all text) · `sitemap.xml`. Later: an MCP server (search, get_world, get_section, get_figure, get_state) on the same data, and usage terms.

## ebook/

`scripts/build_ebook.py` → `ebook/four-suns.epub` (whole book) and one EPUB per world: EPUB 3, XHTML chapters in the site's chapter order, figures at 1600 px with captions and cell labels as figure captions, glossary and index, cover per world. Print PDF from the same HTML through the headless browser (Playwright) with print CSS.

## Open decisions for Laurent (one at a time)

1. Hosting and access (recommended: Cloudflare Pages for the site, R2 for the 4K images, Cloudflare Access keeping it private until the Indigenous advisers have reviewed it; public later by switch).
2. Domain name.
3. Terms for bots (licence, rate limits) when the API goes public.

Until 1 is decided the site runs locally (`npm run dev` in site/) and builds to site/dist/.

## 1 Nov 2026 — rebuilt to Direction B, "The Index" (Laurent: "I like B")
- One civilisation at a time (docs/02, 1 Nov): no compare views anywhere. Removed the atlas Compare drawer and four-world switcher (src/scripts/atlas/compare.ts deleted), the home divergence chart, "previous / next world" links.
- Home `/` = choose a civilisation: one row per civilisation (scales to N), sortable by turning point or name.
- Header: brand · civilisation menu (src/components/CivMenu.astro; lands on the same topic / atlas / plates / glossary of the chosen civilisation; filter box once >6) · that civilisation's pages (Contents, Atlas, Plates, Glossary) · search scoped to it (`/search/?w=<id>` on the search page).
- `/<wid>/` contents: turning point, lead, question of 2035, map + key facts, numbers strip, anchor image, every topic in its chapters (first-panel thumbnail, two-line summary, plate count), long form.
- `/<wid>/<sid>/` three columns: contents rail · reading column (key facts table, plates, long texts, pager with `[` `]` keys) · data rail (on this page, plates, JSON).
- New: `/<wid>/figures/` (plate index, filter by kind, chapter, words) and `/<wid>/glossary/` (its terms + general); `/glossary/` is now general terms only; `/atlas/` lists the atlases.
- Type: Newsreader / Inter Tight / IBM Plex Mono (@fontsource 5.3.0); paper #f2f1ec / ink #16150f, hairline rules; light and dark.
- Build 366 pages, `npm run check` PASS (42,441 links, 412 API files). Previous stylesheet kept in the session scratchpad only.
