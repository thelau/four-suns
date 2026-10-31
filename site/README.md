# Four Suns web encyclopedia: site/

The website, the static API for bots and the search index, built from `../content/` (schema `four-suns-content/1`,
see `docs/17-web-encyclopedia.md` and `content/README.md`). Astro 7, static output. Nothing here is deployed.

## Run it

```sh
cd site
npm install                 # once (Node 22.23+ or 24)
npm run build               # images (incremental) + astro build + image links + Pagefind index -> dist/
npm run preview             # http://localhost:4321  (the built site, with search)
```

For editing pages and styles with live reload:

```sh
npm run dev                 # http://localhost:4321  (search is only available in build + preview)
```

The first `npm run build` makes the image derivatives from the 4K masters: about 10 minutes on this Mac
(216 figures x 4 widths x 3 formats, 650 MB in `site/.cache/img/`). Later builds only redo figures whose master
changed; a warm build takes a few seconds.

Other scripts:

| Command | What it does |
|---|---|
| `npm run images` | Only the image step (`scripts/build-images.mjs`; `--force` redoes all, `--only=<fid,fid>` some). |
| `npm run check` | After a build: checks every internal link and anchor in dist/ (pages, API JSON, llms.txt, sitemap), validates every API file against `openapi.json`, and checks one `<h1>`, title, description, Open Graph and alt text on every page. Must print `check: PASS`. |
| `npm run shots` | With `npm run preview` running: screenshots of hub, a world, two sections, a figure and the glossary at 1440 and 390 px, light and dark, into `shots/`, and reports layout shift (CLS) and horizontal overflow. `PAGES`, `WIDTHS`, `THEMES` env vars change the set. |

## Settings (environment variables at build time)

| Variable | Default | Meaning |
|---|---|---|
| `SITE_URL` | `http://localhost:4321` | Absolute origin used in the API, sitemap, llms.txt, canonical and Open Graph URLs. Set it when the host is decided. |
| `PUBLIC_INDEXING` | unset (closed) | `true` opens robots.txt (Allow + sitemap) and drops the `noindex` meta. Until Laurent decides access, robots.txt is `Disallow: /`. |
| `CONTENT_DIR` | `../content` | Where the content lives. |

## Routes

| Route | Page |
|---|---|
| `/` | Hub: masthead, the divergence chart (our timeline and the four forks, drawn from `turning_point.year`), the four world cards, how to read, reference links. |
| `/<wid>/` | World overview: turning point, lead, idea, capital, anchor image, infobox (world map, facts, central question), contents (chapters and sections with thumbnails), long texts, previous / next world. |
| `/<wid>/<sid>/` | One section: lead, the special block (turning point, 2035 dress code, or canon notes + grades + review + missing + kit), figure groups with cell indexes, attached long texts with their own contents, previous / next section. |
| `/<wid>/figures/<fid>/` | One plate: zoomable image on a dark stage (click, +/-, 0, arrows, drag, pinch, ctrl-scroll), the panel index (hover lights the panel, click zooms to it), description (alt text), grade with note, made-with credit, master size, tags, links back, previous / next plate. |
| `/glossary/` | Terms by world, filter box and world chips, see-also links. |
| `/about/` | Credits (from site.json), attested / evolved / invented, the images, data for bots. |
| `/atlas/`, `/atlas/<wid>/` | Placeholder for the MapLibre atlas: the slot `#atlas-map` carries `data-states` and `data-city` (the geo endpoints) for the next phase; meanwhile the code-drawn world map, the capital's districts and the country's cities. |
| `/search/` | Full search page (`?q=`), world filter. The header box searches as you type (press `/` anywhere). |
| `404` | Not found. |

## Images

`scripts/build-images.mjs` reads `master.path` (repo-relative) from every `content/figures/<wid>/<fid>.json` and writes
AVIF, WebP and JPEG at 640, 1280, 1920 and 2880 px wide to `.cache/img/<fid>/<width>.<ext>`, plus
`src/generated/images.json` (sizes, bytes, dominant colour used as the placeholder). The masters never enter the bundle.
After `astro build`, `scripts/link-images.mjs` hard-links `.cache/img` into `dist/img/` (no second copy on disk); in
`npm run dev` a small middleware serves `/img/` from the cache. Pages use `<picture>` with AVIF / WebP sources, `width` and
`height` on the `<img>` (no layout shift), `loading="lazy"` below the fold and `fetchpriority="high"` on the first image.

## API for bots (static, generated at build from content/)

`/api/v1/index.json` · `/api/v1/worlds/<wid>.json` · `/api/v1/worlds/<wid>/sections/<sid>.json` ·
`/api/v1/figures/<fid>.json` (image URLs per size and format, panel labels with their boxes as fractions of the image) ·
`/api/v1/glossary.json` · `/api/v1/geo/<wid>/world_states.json` and `city_plan.json` (verbatim canon copies) ·
`/openapi.json` (OpenAPI 3.1 with JSON Schemas) · `/llms.txt` · `/llms-full.txt` (all prose as plain text, in reading order)
· `/sitemap.xml` · `/robots.txt` (closed). Builders: `src/lib/api.ts`; schema: `src/lib/openapi.ts`.

## Layout of the code

```
astro.config.mjs        static, trailing slashes, dev middleware for /img
src/lib/content.ts      the only reader of ../content (types follow "Schema v1 as built")
src/lib/urls.ts         every URL (pages, API, images); SITE_URL, PUBLIC_INDEXING
src/lib/markdown.ts     marked: leads, long texts (headings shifted, tables wrapped), Markdown to plain text
src/lib/api.ts, openapi.ts, present.ts
src/layouts/Base.astro  head (title, description, canonical, Open Graph, JSON-LD, theme before paint, font preloads)
src/components/         Header (search, theme), Footer, Picture, FigureBlock, WorldRail, GradesBlock, Divergence, Icon, PFMeta
src/pages/              routes above + API endpoints (*.json.ts), llms*.txt.ts, sitemap.xml.ts, robots.txt.ts
src/scripts/            search.ts (Pagefind), cells.ts (index <-> panels), zoom.ts (figure viewer)
src/styles/global.css   the design system (tokens with light-dark(), world accents and patterns)
scripts/                build-images, link-images, check, shots
```

Design: carried over from `bible/enc_assets/enc.css` (paper and ink palette, Alegreya / Alegreya Sans / IBM Plex Mono, the
four world accents, light and dark) and rebuilt as a product: fonts self-hosted (no third-party requests), world patterns
drawn as CSS masks, accent text colours checked for WCAG AA in both themes.
