# Workflow: one production round

Use a new folder per round: `work/r19/`, `work/r20/` … (rounds r1–r18 happened in the claude.ai session).

1. **Scope** — read STATUS.md, decide the images to make or fix. Note it in `work/rNN/README.md`.
2. **Prompts** — the world's `expert-panel` or `continuity-supervisor` agent writes prompts from `docs/canon/<world>.md`
   (people_block, occasion_block, world_block, canon changes, ornament) into `work/rNN/jobs.json` in the prompts/*.json format:
   `[{"key":"<world-short>_<slot>", "input":{prompt, aspect_ratio, resolution:"4K", quality:"max", background:"opaque",
   image_urls:[everyday sheet URL, ornament URL]}}]`. Single-panel fixes also record grid, rows, cols, idx in `work/rNN/panels.json`.
   Everyday sheet URLs: https://app-uploads.krea.ai/abe41024-3231-495a-9044-e48d99c94a02/<id>-image.png with id from
   renders/manifest.json → current_bible.<world>.everyday. Ornament URLs: prompts/ornament_ref_urls.json.
   If a job must use a sheet rendered in the same batch, use `"depends_on"` + `"ref_from_dependency": true`.
3. **Render** — spawn the `krea-renderer` agent (Haiku) on `work/rNN/jobs.json`; it submits through the Krea MCP (workspace
   compute) and writes `work/rNN/results.json`. Then `python3 scripts/fetch_results.py work/rNN` (no model) downloads to
   renders/full, writes previews `work/rNN/<key>.jpg`, map.txt and the manifest. Check previews yourself. Never use scripts/krea_render.py.
4. **Assemble** — for single panels: write `work/rNN/assemble.json` (see scripts/assemble.py docstring) and run it.
   Inspect every seam at full resolution.
5. **Caption** — `python3 scripts/caption.py work/rNN/cap.json` with labels from the canon (spec: {key:{src,dst,rows,cols,labels}}).
6. **Grade** — the world's `expert-panel` agent grades each new image (brief: reviews/briefs/GRADE_R14.md) →
   `work/rNN/grades.json`. Then `image-qa` (Sonnet) on the changed images only → `work/rNN/qa.json`.
   Loop on anything below A- or with critical/major defects.
7. **Bible** — for each approved image: `python3 scripts/bible_set_image.py <world> <section> "<title>" <captioned file>
   [--url <krea url>]`. Update grades/fixes text in bible/grades_bible.json and the "Still to make" list if items got made
   (they are stored in bible/build.py world data: panel, review, missing). Rebuild. Screenshot a tab with
   `python3 scripts/shot4.py bible/four-suns-visual-bible.html work/rNN/tab.png <worldid>` and look at it.
8. **Publish** — the published page is a claude.ai Artifact (URL in CLAUDE.md). From Claude Code, if an Artifact tool is
   available use it with files = bible/maps/*.jpg + bible/full/*.jpg; otherwise tell Laurent the page is rebuilt locally
   (he can open bible/four-suns-visual-bible.html or ask a claude.ai session to publish it).
9. **Record** — update STATUS.md, docs/05-review-history.md, docs/02-decisions-log.md (if canon changed),
   docs/canon/<world>.md (current images, grades, nits), renders/manifest.json (fetch_results.py does rounds automatically;
   add composites by hand). Commit.
10. **Report to Laurent** — concise: grades, what is production-ready, what is still open, one question if a decision is needed.
