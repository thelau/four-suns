# Four Suns web encyclopedia: site/

The website, the static API for bots and the search index, built from `../content/` (schema `four-suns-content/1`,
see `docs/17-web-encyclopedia.md` and `content/README.md`). Astro 7, static output. Nothing here is deployed.

## Run it

```sh
cd site
npm install                 # once (Node 22.23+ or 24)
npm run build               # images (incremental) + astro build + image links + search index -> dist.nosync/
npm run preview             # http://localhost:4321  (the built site, with search)
```

For editing pages and styles with live reload:

```sh
npm run dev                 # http://localhost:4321  (search is only available in build + preview)
```

Build output and caches live in `dist.nosync/` and `.cache.nosync/` (never `dist/` or `.cache/`): the repo is in iCloud
"Desktop & Documents", and iCloud once renamed `dist/img` to `dist/img 8` mid-session, which broke every image and the
search index. Folders ending in `.nosync` are never synced. `npm run preview` serves `dist.nosync/`; any static server
pointed at `dist.nosync/` works too (URLs are root-relative, below), e.g. `python3 -m http.server 4630 --directory dist.nosync`.

The first `npm run build` makes the image derivatives from the 4K masters: about 10 minutes on this Mac
(216 figures x 4 widths x 3 formats, 650 MB in `site/.cache.nosync/img/`). Later builds only redo figures whose master
changed; a warm build takes a few seconds.

Other scripts:

| Command | What it does |
|---|---|
| `npm run images` | Only the image step (`scripts/build-images.mjs`; `--force` redoes all, `--only=<fid,fid>` some). |
| `npm run check` | After a build: fails if `dist.nosync/pagefind/pagefind.js` or `dist.nosync/img/` is missing; checks every internal link and anchor in dist.nosync/ (pages, API JSON, llms.txt, sitemap; root-relative or SITE_URL URLs; `#k=v` page-state fragments are not anchors), fails on any `localhost` URL when SITE_URL is unset, validates every API file against `openapi.json`, and checks one `<h1>`, title, description, Open Graph and alt text on every page. Must print `check: PASS`. |
| `npm run search` | Only the search index (`scripts/pagefind.mjs`): Pagefind over dist.nosync plus one record per glossary term. |
| `npm run shots:atlas` | With `npm run preview` running: each world's atlas (world view and capital in 3D) at 1440 and 390 px, light and dark, into `shots/atlas/`; reports console errors. `WORLDS`, `WIDTHS`, `THEMES`, `VIEWS` env vars. |
| `npm run glyphs` / `npm run dem` | The atlas's build steps (both run inside `dev` and `build`, skipped when up to date): label glyphs and relief tiles, below. |
| `npm run shots` | With `npm run preview` running: screenshots of hub, a world, two sections, a figure and the glossary at 1440 and 390 px, light and dark, into `shots/`, and reports layout shift (CLS) and horizontal overflow. `PAGES`, `WIDTHS`, `THEMES` env vars change the set. |

## Settings (environment variables at build time)

| Variable | Default | Meaning |
|---|---|---|
| `SITE_URL` | unset | Unset: every URL in the API, openapi.json (`servers: "/"`), llms.txt, sitemap, canonical and Open Graph is root-relative, so one build works on any host or port. Set it (e.g. `https://foursuns.example`) when the host is decided: every one of them becomes absolute at once. |
| `PUBLIC_INDEXING` | unset (closed) | `true` opens robots.txt (Allow + sitemap) and drops the `noindex` meta. Until Laurent decides access, robots.txt is `Disallow: /`. |
| `CONTENT_DIR` | `../content` | Where the content lives. |

## Routes

| Route | Page |
|---|---|
| `/` | Hub: masthead, the divergence chart (our timeline and the four forks, drawn from `turning_point.year`), the four world cards, how to read, reference links. |
| `/<wid>/` | World overview: a sticky "Contents" menu (every section within the first screen), turning point, lead, idea, capital, "What is real, what is invented" (canon notes), anchor image, infobox (world map, capital and nation population, area, facts, central question), contents (chapters and sections with thumbnails), long texts, previous / next world. |
| `/<wid>/<sid>/` | One section: lead, the special block (turning point, 2035 dress code, or canon notes + grades + review + missing + kit), "Specifications" (front matter `specs`), figure groups with cell indexes, attached long texts with their own contents and A / AD / I badges (one-line key before the first tagged text), previous / next section. "Skip to content" lands on the article, after the rail. |
| `/<wid>/figures/<fid>/` | One plate: zoomable image on a dark stage (click, +/-, 0, arrows, drag, pinch, ctrl-scroll; Full screen button or F, and a panel tapped on a phone opens full screen), the panel index (hover lights the panel, click zooms to it), description (alt text), grade with note, made-with credit, master size, tags, links back, previous / next plate. |
| `/glossary/` | Terms by world, filter box and world chips, see-also links. |
| `/about/` | Credits (from site.json), attested / evolved / invented, the images, data for bots. |
| `/atlas/` | The four world maps as cards (each with a "<capital> in 3D" link to `/atlas/<wid>/#m=city`), and "the four worlds side by side" (small multiples drawn from the atlas manifests; whole state with its core named where the canon counts both). |
| `/atlas/<wid>/` | The interactive atlas (MapLibre GL, below), then the tables of cities and districts, more maps and the map data endpoints. A world whose GeoJSON export is not made yet shows its code-drawn map, the world switcher and the comparison. |
| `/search/` | Full search page (`?q=`), world filter. The header box searches as you type (press `/` anywhere). Both use `searchAll()` in `src/scripts/search.ts`: glossary terms named by the query first, then pages with every word, then pages with some of the words. |
| `404` | Not found. |

## Atlas (interactive maps)

`src/scripts/atlas/` (`boot.ts` wires the page and lazy-loads `map.ts`, so MapLibre GL JS 5.24.0, an npm dependency, is
fetched only on atlas pages; `palette.ts` the light and dark map palettes; `compare.ts` the four-worlds small multiples,
shared with `/atlas/`). Nothing comes from outside the site:

- Data: the cartographer's export `../atlas/data/<folder>/` (`maps/src/export_atlas.py`; `<folder>` is the world id or
  the canon folder name, so `haud` reads `haudenosaunee`; override with `ATLAS_DIR`). Copied verbatim into the build as
  `/api/v1/geo/<wid>/<layer>.geojson`; `/api/v1/geo/<wid>/atlas.json` (`src/lib/atlas.ts`) adds views, palette, layer
  URLs, label points (pole of inaccessibility) and areas, counts and top partners, for every world (`atlas: false`
  until its export exists). A new export appears on the next build, nothing else to change.
- Labels: `scripts/build-glyphs.mjs` makes MapLibre glyph PBFs (signed distance fields) from the self-hosted Alegreya
  and Alegreya Sans into `public/glyphs/`.
- Relief: `scripts/build-dem.mjs` resamples the cartographer's elevation cache (`../maps/cache/dem`, terrarium tiles)
  into `public/dem/`: a world hillshade (z0-3, sea floor flattened) and, for each capital with z14 detail and real
  relief, a terrain pyramid (lossless WebP, about 160 tiles at the top zoom). Flat capitals get none.
- Map: globe for the world, flat near the capital; layers political (by relation to the Indigenous state, or the static
  maps' atlas colours; China vermilion), subdivisions, trade routes (width by volume, moving knots show the direction,
  goods on hover), alliances (per bloc), flashpoints, military posture, cities (area by population), relief; the
  capital as 3D districts by use (heights true, x3 or x8), water, the one sacred zone, landmarks, transit lines and
  stations, terrain. Cards for every state, route, line, district, station, landmark, flashpoint and base. Story button:
  world, region, capital, sacred zone. State lives in the URL hash (layers `l`, colouring `c`, blocs `b`, height `x`,
  projection `p`, selection `s`, camera `v`, `m=city` to open on the capital in 3D); layer choices carry over when switching worlds.
- Motion respects `prefers-reduced-motion` (no knots, pulses or flights; the story steps by hand).

## Images

`scripts/build-images.mjs` reads `master.path` (repo-relative) from every `content/figures/<wid>/<fid>.json` and writes
AVIF, WebP and JPEG at 640, 1280, 1920 and 2880 px wide to `.cache.nosync/img/<fid>/<width>.<ext>`, plus
`src/generated/images.json` (sizes, bytes, dominant colour used as the placeholder). The masters never enter the bundle.
After `astro build`, `scripts/link-images.mjs` hard-links `.cache.nosync/img` into `dist.nosync/img/` (no second copy on disk); in
`npm run dev` a small middleware serves `/img/` from the cache. Pages use `<picture>` with AVIF / WebP sources, `width` and
`height` on the `<img>` (no layout shift), `loading="lazy"` below the fold and `fetchpriority="high"` on the first image.

## API for bots (static, generated at build from content/)

`/api/v1/index.json` · `/api/v1/worlds/<wid>.json` · `/api/v1/worlds/<wid>/sections/<sid>.json` ·
`/api/v1/figures/<fid>.json` (image URLs per size and format, panel labels with their boxes as fractions of the image) ·
`/api/v1/glossary.json` · `/api/v1/geo/<wid>/world_states.json` and `city_plan.json` (verbatim canon copies) · `/api/v1/geo/<wid>/atlas.json` and `/api/v1/geo/<wid>/<layer>.geojson` (atlas manifest and GeoJSON layers) ·
`/openapi.json` (OpenAPI 3.1 with JSON Schemas) · `/llms.txt` · `/llms-full.txt` (all prose as plain text, in reading order)
· `/sitemap.xml` · `/robots.txt` (closed). Builders: `src/lib/api.ts`; schema: `src/lib/openapi.ts`.

## Layout of the code

```
astro.config.mjs        static, trailing slashes, dev middleware for /img
src/lib/content.ts      the only reader of ../content (types follow "Schema v1 as built")
src/lib/urls.ts         every URL (pages, API, images); SITE_URL (unset = root-relative), PUBLIC_INDEXING
src/lib/markdown.ts     marked: leads, long texts (headings shifted, tables wrapped, A / AD / I badges), Markdown to plain text
src/lib/api.ts, openapi.ts, present.ts
src/layouts/Base.astro  head (title, description, canonical, Open Graph, JSON-LD, theme before paint, font preloads)
src/components/         Header (search, theme), Footer, Picture, FigureBlock, WorldRail, GradesBlock, Divergence, Icon, PFMeta
src/pages/              routes above + API endpoints (*.json.ts), llms*.txt.ts, sitemap.xml.ts, robots.txt.ts
src/scripts/            search.ts (Pagefind, shared ranking), cells.ts (index <-> panels), zoom.ts (figure viewer, full screen)
src/styles/global.css   the design system (tokens with light-dark(), world accents and patterns)
scripts/                build-images, link-images, pagefind (search index + glossary records), check, shots
```

Design: carried over from `bible/enc_assets/enc.css` (paper and ink palette, Alegreya / Alegreya Sans / IBM Plex Mono, the
four world accents, light and dark) and rebuilt as a product: fonts self-hosted (no third-party requests), world patterns
drawn as CSS masks, accent text colours checked for WCAG AA in both themes.
