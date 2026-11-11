# Cost and tools

## Why the claude.ai session was so expensive (24 Oct diagnosis)
1. Image reading: QA and expert agents cropped 4K grids into panels and read each as an image — 100–200 image reads per agent per world.
2. Up to nine parallel agents, all on the top model, each re-reading briefs, specs and images from scratch.
3. Long-lived agents resumed again and again built up contexts of 300–450k tokens; the render-wrangler agent used ~450k
   tokens just to submit and download jobs.
4. A very long orchestrating conversation re-processed on every turn.

## Rules for this repo
- Rendering: `krea-renderer` agent (haiku, Krea MCP) to submit/poll, `scripts/fetch_results.py` to download. It never judges or
  downloads; prompts are passed by file, never retyped. Never use `scripts/krea_render.py`.
- Image QA: `image-qa` agent (model: sonnet). Read each panel once at ~1280 px; zoom (crop at native resolution) only on
  suspects. One world per agent run. Write JSON, return ≤100 words.
- Expert panels: the `world-expert-<w>` agent (since 11 Nov 2026 it holds the old `expert-panel` role; model: opus; for routine re-grades of small patches you may run it with model sonnet) only for canon questions and grading new images; give it the exact files
  to read; never re-review images already approved unless something changed.
- Spawn fresh, short-lived agents with a narrow brief; don't resume an agent whose context is already huge.
- Max 3–4 agents in parallel. The orchestrator reads JSON results, not every image; it looks at a few images itself
  (Laurent likes Claude's own read) — previews at 1800 px are enough.
- Use previews (`*.jpg`, 1800 px) for overviews; native crops only for defects.

## Krea access
- **The Krea MCP (OAuth, workspace compute) is the only route.** API tokens (`KREA_API_TOKEN`, `scripts/krea_render.py`) draw a
  separate API balance that a plan upgrade does not replenish: never use them.
- Flow: `krea-renderer` agent (Haiku; generate_image / get_job / get_upload_url) -> `work/rNN/results.json` ->
  `scripts/fetch_results.py work/rNN`. Test one job first and check in Krea's usage page that it used workspace compute.
- Workspace: Krea. Member monthly compute caps are set by workspace admins (Laurent is one; his cap
  was raised on 19 Oct). Error MEMBER_USAGE_LIMIT_REACHED = cap hit; the agent stops and reports.

## Other tools used
- Python 3 with Pillow, numpy, opencv-python (inpaint), shapely + matplotlib + geopandas-free GeoJSON (maps), playwright
  (page screenshots, `scripts/shot4.py`). `pip install pillow numpy opencv-python shapely matplotlib playwright && playwright install chromium`.
- Fonts: DejaVu Sans Bold for captions (`/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf` on Linux; on macOS install
  DejaVu or edit the path in scripts/caption.py).
