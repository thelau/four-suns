# Four Suns — project memory for Claude Code

Read this file fully, then the END of `STATUS.md` (from §2s on; the older sections are history). Do NOT restart work that
is already done. Continue from the latest "Next" lines in `STATUS.md`.

## What this is
"Four Suns" is a personal civilisation-design project by **Laurent** (GitHub: thelau; Singapore, UTC+8). It is a personal
project with no organisation behind it: never refer to one. Reader-facing name: **Four Suns**, "Civilisation design for four parallel
worlds" (never "encyclopedia" in reader text). Four **parallel universes**, each seen in **2035**. In each universe
exactly ONE Indigenous civilisation was never conquered, because of ONE turning point; everything else follows from that
single change. The universes never coexist: each has its own world map. Readers meet ONE civilisation at a time: no
compare views, no cross-civilisation comparisons in text. Travellers and the film framing were cancelled (25 Oct, 1 Nov).

| World (id) | Universe (popular name) | Turning point | Capital 2035 |
|---|---|---|---|
| `mexica` | Cemanahuac (Aztecs) | 1520: Cortés dies at Otumba; smallpox arrives late | Tenochtitlan, ~30 M, lake city of canals; towers are broad square blocks with straight walls, never stepped or pyramid-tiered (canon/mexica/city_kit.md) |
| `inca` | Tawantinsuyu (Incas) | 1532: Atahualpa refuses to meet Pizarro at Cajamarca | Qosqo, ~4 M, in its valley |
| `maya` | The Maya League (Mayans) | The conquest of the Yucatán fails | Ichkaansiho', ~6 M, garden city in forest; 2035 is a drought year |
| `haud` (canon folder `haudenosaunee`) | The Longhouse Confederacy (Iroquois) | The 1600s epidemics never come; colonies stay coastal | Onondaga, linear longhouse city, 3–5 storey cap; large through extent, never height |

## The deliverables (one content source, three outputs; plan: docs/17-web-encyclopedia.md)
- `content/` — the structured source (JSON + Markdown; rules in content/README.md and content/EDITING.md). Files carrying
  `edited: true` are hand-edited and are never overwritten by `scripts/export_content.py`.
- `site/` — Astro static website, design Direction B "The Index" (`npm run build`, `npm run check` in site/), with the
  static API for bots, llms.txt, the atlas (MapLibre, our own GeoJSON in `atlas/`), a read-only MCP server (`mcp/`) and
  a skill zip. Live at https://four-suns.pages.dev (pictures on four-suns-img.pages.dev, the MCP server as a Cloudflare Worker, the repo public). Publish with `site/scripts/deploy-prod.sh`.
- `ebook/` — build output, not committed: EPUB per civilisation, whole-book EPUB and print PDF (`scripts/build_ebook.py`).
- The old claude.ai Artifact (Visual Bible / encyclopedia v64) is frozen; `bible/` is kept as a source for the exporter.
- Project doc (Claude Docs): project `2c714825-4e53-4f20-adf9-d5e89aaed6d8`, "Expert review" tab body node
  `e9896e19-c185`. Each round appends a dated section; without the connector, write it into docs/05-review-history.md.

## How Laurent works (standing preferences)
- **Rely on experts.** Simulated expert panels and the world experts settle decisions; only creative/director decisions
  go to him. Review and grading agents run on Opus (Sonnet missed cell-level blockers).
- **One question at a time**, each with a recommendation.
- Look at the images yourself before reporting. Grade honestly at an A+ bar; do not hand off half-checked work.
- **Test what you ship.** It is a side project, but it must work: after every deploy run the live test (`site/scripts/qa-prod.mjs`, which `deploy-prod.sh` does) and look at a few screenshots before saying it is done. Test a hosted service with a real client, not only curl.
- Concise progress reports: what is done, what is production-ready, what is open.
- Commit and push to thelau/four-suns after each round, unasked.
- **Docs are never adrift (19 Nov).** Each round, before committing, check that README.md, CLAUDE.md and the end of STATUS.md still
  match the repo (folders, commands, deliverables, rules). README.md holds stable facts only and points to STATUS.md for live
  state; fix any drift in the same commit. `npm run check` (site/) runs scripts/check_docs.py and fails on missing paths.
- Public text names no tool, vendor or model, and no site used as inspiration.

## Production rules (full list: docs/03-production-rules.md)
1. No text in renders (no letters, numbers, pseudo-script, logos, flags): image models garble it, so captions and plates are drawn in code.
2. **Evolution and exchange** (1 Nov): heritage survives as rules, proportions, materials and ornament on 2035 density
   and technology; each world mixes local, hybrid and borrowed culture from the partners on ITS OWN map. Identity test:
   a stranger names the world in three seconds; nothing from our world's post-divergence history; nothing reads as a
   1500s original. Exactly one sacred zone per city.
3. **People sync**: every 2035 prompt carries the world's core block, variation and device blocks, and the nearest
   wardrobe or variation sheet as reference 1 (docs/14, canon/<folder>/core_block.txt).
4. **Ornament sync**: the code-drawn ornament sheet as reference 2 (foreigners are exempt).
5. **City kit**: skylines, tower types and landmarks follow canon/<folder>/city_kit.md. Cities read at their stated size.
6. Grids 3x3 or 3x2; fix a bad cell by rendering that ONE cell and pasting it in code. Code retouches were rejected.
   **The single picture is the unit on the site (14 Nov)**: a grid is a page layout, never shown as one image. Every
   panel has its own image files (site/scripts/build-images.mjs), made from its full-size single render when one exists
   (content/panel_masters.json, written by work/match_panel_masters.py), else cut from the grid (about 1,280 px wide,
   soft on a dense screen). Keep every approved single render in renders/full: it is that picture's source.
7. Haudenosaunee: sensitivity first (public moments only; open questions go to an adviser, see OPEN-QUESTIONS.md).

## Rendering and cost (docs/06-cost-and-tools.md, docs/19-render-runbook.md)
Render only through the Krea MCP (OAuth, workspace compute) with the `krea-renderer` agent and `scripts/fetch_results.py`.
Model: GPT Image 2.6 (`openai/gpt-image-2.6-flare`) since 17 Nov 2026; rules come first, realism second (photorealism tests r155/r156).
Do not use `scripts/krea_render.py` / `KREA_API_TOKEN`: it draws a separate paid API balance, not the workspace compute. Everything waiting for Krea is in **docs/15-render-backlog.md**
(keep it current: new images first, then fix waves). Renders are HELD until Laurent lifts the hold. At most 3–4 agents in
parallel; short-lived agents with a narrow brief; keep the orchestrator light.

## Where to look, and what not to lose
- `STATUS.md` (live state; read the end) · `docs/02-decisions-log.md` (every decision, dated) · `docs/05-review-history.md`. The folder table is in `README.md`.
- Canon is the source of truth: `docs/canon/<world>.md` and `canon/<folder>/` (core blocks, city kit, gazetteer, factbook, timeline). `reviews/` holds grades, QA and render registers; `work/` the round folders and tools.
- `.claude/agents/`: `image-qa` (Opus, six checklists in one pass), four `world-expert-<w>` (rule on QA, grade, write prompts, continuity, urban scale), `believability-guardian`, `presentation-guardian`, `cartographer`, `krea-renderer`.
- **`renders/full` is the only copy of the 4K masters** (about 19 GB, git-ignored, mostly iCloud placeholders). Never delete, move or overwrite it; a deny rule enforces this.

## Checks and safety
- `scripts/check.sh` is the fast gate (docs, JSON, syntax, secrets, masters still present). A Stop hook (`.claude/hooks/on-stop.sh`) runs it before a session may finish: exit 2 means fix it and try again. CI runs the same script. Slow checks stay out of it: `npm run check` in `site/`, `scripts/check_content_parity.py`, the live test.
- `.claude/settings.json` denies what cannot be undone (deleting the masters, `git reset --hard`, force-push, reading `.env`) and asks before outward actions (publishing to the MCP Registry, changing repo settings, merging). A rule in this file is a request; the deny rules and the hook are what make it hold. Start Claude Code from the repo root so they load.
- The repo is public: no secrets, no employer, no tool or vendor names in shipped text.
