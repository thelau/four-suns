Render the batch $ARGUMENTS (a round folder such as work/r19 holding jobs.json) through the Krea MCP, never the API token:
1. Spawn the `krea-renderer` agent on that folder (for a first batch of the session, ONE test job first and ask Laurent to
   confirm in Krea that it used workspace compute).
2. When it reports, run `python3 scripts/fetch_results.py <folder>` (no model).
3. Open 2-3 previews yourself, report map.txt and anything that looks wrong at a glance.
