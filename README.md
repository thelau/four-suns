# Four Suns

**Civilisation design for four parallel worlds.**

**Read it: https://four-suns.pages.dev** · MCP server for AI agents: `https://four-suns-mcp.four-suns-mcp.workers.dev/mcp` · Data: [`/api/v1/`](https://four-suns.pages.dev/api/v1/index.json), [`llms.txt`](https://four-suns.pages.dev/llms.txt)

Four parallel universes, each seen in 2035. In each, exactly one Indigenous civilisation was never conquered, because of one
turning point; everything else follows from that single change. The universes never coexist: each has its own world map.

| World | Universe | Turning point |
|---|---|---|
| Mexica | Cemanahuac | 1520: Cortés dies at Otumba; smallpox arrives late |
| Inca | Tawantinsuyu | 1532: Atahualpa refuses to meet Pizarro at Cajamarca |
| Maya | The Maya League | The conquest of the Yucatán fails |
| Haudenosaunee | The Longhouse Confederacy | The 1600s epidemics never come; colonies stay coastal |

A personal project by [thelau](https://github.com/thelau). Readers meet one civilisation at a time.

## What is in this repo

One content source, three outputs.

| Folder | What it is |
|---|---|
| `content/` | The structured source (JSON and Markdown). Rules: `content/README.md`, `content/EDITING.md`. |
| `site/` | The static website (Astro), with a static API for bots, `llms.txt`, and the atlas. |
| `atlas/` | The atlas data: our own GeoJSON, drawn per world. |
| `mcp/` | A read-only MCP server over the content: runs locally (`server.mjs`) or as a Cloudflare Worker (`worker.mjs`, `npx wrangler deploy`; address on the For agents page). |
| `ebook/` | One EPUB per civilisation, a whole-book EPUB and a print PDF. |
| `canon/`, `docs/canon/` | The canon, the source of truth: core blocks, city kits, gazetteers, factbooks, timelines. |
| `renders/` | The pictures in use (`renders/current/<world>/`) and the history of every round. |
| `maps/`, `scripts/` | Code-drawn maps, plates and the build tools. |
| `reviews/` | Quality reviews, grades and render registers. |
| `OPEN-QUESTIONS.md`, `content/open_questions/` | Questions for community contributors and advisers. |

The old Visual Bible (`bible/`) is frozen; it remains a source for the content exporter.

## Build and check

```bash
cd site
npm install
npm run build      # images, glyphs, terrain, skill zip, site, search index
npm run check      # link, API and content checks
npm run preview    # serve the build on http://localhost:4321
```

Published at https://four-suns.pages.dev (Cloudflare Pages, direct upload), with the pictures on a second project,
https://four-suns-img.pages.dev (one project holds at most 20,000 files). To publish: build with
`SITE_URL=https://four-suns.pages.dev PUBLIC_INDEXING=true PUBLIC_IMG_BASE=https://four-suns-img.pages.dev`, run
`node scripts/prepare-pages.mjs`, then deploy `dist-pages.nosync` to `four-suns` and `dist-img.nosync` to `four-suns-img`
with `wrangler pages deploy` (run it from outside `site/`). Then run `node scripts/qa-prod.mjs <url> <folder>` and look at the screenshots.

The ebooks are built with `python3 scripts/build_ebook.py`. Python dependencies: pillow, numpy, opencv-python, shapely,
matplotlib. Images are stored with Git LFS (see `.gitattributes`): run `git lfs install` before cloning. If a clone stops on an LFS quota error, clone without the pictures (`GIT_LFS_SKIP_SMUDGE=1 git clone ...`) and fetch them later with `git lfs pull`.

## Where things stand

The live state is never written here, so this file does not go stale: see **`STATUS.md`** (read its end) and
`docs/02-decisions-log.md`. Production rules are in `docs/03-production-rules.md`; the render queue is
`docs/15-render-backlog.md`. Agent instructions sit in the repo root.

## Contributing and licence

Read `CONTRIBUTING.md` and `CLA.md`. Sensitivity comes first for the Haudenosaunee world: see `OPEN-QUESTIONS.md`.

- The civilisations (texts, canon, images, maps): CC BY-NC-SA 4.0.
- The code (`site/`, `scripts/`, `mcp/`): Apache 2.0.

Details: `LICENSE.md` and `NOTICE.md`.
