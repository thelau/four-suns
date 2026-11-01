# Four Suns — project memory for Claude Code

Read this file fully, then `STATUS.md`, before doing anything. Do NOT restart work that is already done: everything
approved so far is listed in `STATUS.md` and `docs/canon/<world>.md`. Continue from the "Next actions" in `STATUS.md`.

## What this is
"Four Suns" is a personal civilisation-design project by **Laurent** (GitHub: thelau; based in Singapore, UTC+8). No
organisation or employer is involved: never refer to one. Four **parallel universes**, each seen in **2035**. In each universe exactly ONE Indigenous civilisation was
never conquered, because of ONE turning point; everything else in that universe follows from that single change (butterfly
effects included). The universes never coexist: each has its own world map. A traveller from OUR world crosses into each one.

| World (Bible id) | Universe | Turning point | Capital 2035 | Traveller / crossing |
|---|---|---|---|---|
| Mexica (`mexica`) | Cemanahuac | 1520: Cortés dies at Otumba; smallpox arrives late | Tenochtitlan, ~30 M, lake city of canals and stepped towers | Ximena, Templo Mayor conservator from our Mexico City / earthquake, 19 Sep 2035 |
| Inca (`inca`) | Tawantinsuyu | 1532: Atahualpa refuses to meet Pizarro at Cajamarca | Qosqo, ~4 M, in its valley ("guests of the mountain") | Cusco tour guide / dawn of the June solstice, Inti Raymi |
| Maya (`maya`) | The Maya League | The conquest of the Yucatán fails; the kingdoms never fall | Ichkaansiho' (Mérida), ~6 M, garden city in forest; 2035 is a drought year | Yucatec Maya woman from our Mérida / spring equinox serpent shadow at El Castillo |
| Haudenosaunee (`haud`) | The Longhouse Confederacy | The 1600s epidemics never come; colonies stay coastal | Onondaga, linear longhouse city on a small Onondaga Lake (3–5 storey cap) | Mohawk ironworker from our New York / total eclipse of 8 Apr 2024, arriving in their 2035 |

Goal: **hyper-realistic, consistent, slop-free visual world-building** ("the whole simulated 2035 in sync"), rendered with
**Krea → GPT Image 2.5 (`openai/gpt-image-2.5-flare`)**, 16:9, 4K, quality max, background opaque.

## The deliverables
- **Visual Bible** (`bible/`): one HTML page, a tab per world plus a Travellers tab. Published as a claude.ai Artifact:
  https://claude.ai/artifact/7JHkSgwNJEtGvPZkzMFvcL (version 12, 24 Oct 2026). Rebuild locally with
  `python3 scripts/bible_set_image.py --rebuild`. Supporting files that must be published with it: `bible/maps/*.jpg`,
  `bible/full/*.jpg`. Every world tab has the SAME structure: facts → City anchor → Architecture (timeline 1, timeline 2,
  2035 by building type) → Wardrobe (dress code text, timeline 1, timeline 2, 2035 everyday, 2035 occasions, 2035 in context)
  → Cities, vehicles and food (cities, world map, regional map, vehicles, food) → Expert panel grades → Still to make →
  Review notes → Kit status. Travellers live ONLY in the Travellers tab (Laurent's rule, 13 Oct).
- **Project doc** (Claude Docs connector, claude.ai): project id `2c714825-4e53-4f20-adf9-d5e89aaed6d8`; tabs "Four Suns"
  (node `0d581da7-099c`) and "Expert review" (file `a71ffc61-4929`, body node `e9896e19-c185`). Each round appends a dated
  section to the Expert review tab. If the Docs connector is not available in Claude Code, write the section into
  `docs/05-review-history.md` and tell Laurent so it can be pasted/added from a claude.ai session.

## How Laurent works (standing preferences — follow them)
- **Rely on experts.** Decisions are settled by simulated expert panels (historian of that civilisation, futurist,
  urban planner, fashion/textile, transport engineer, food/agriculture, production designer, cartographer) plus separate
  **forensic image QA** (anatomy, scale, physics, objects, leftover text, grid). Laurent: "ok do what needs to be, always rely
  on experts". Only genuinely creative/director decisions go to him.
- **Ask questions one at a time** (one decision per message, with a recommendation).
- He likes Claude's own analysis of renders too: look at the images yourself before reporting.
- **Keep the Visual Bible updated** after every round that changes images ("update the artifact once good").
- Quality bar: no slop, nothing that reads as a 1500s original; each world is a trading society that mixes local, hybrid and borrowed culture from its own partners (identity test, docs/03, 1 Nov 2026); everything in sync across the world.
- He wants concise progress reports: grades, what is production-ready, what is still open.

## Production rules (full list: docs/03-production-rules.md)
1. **NO TEXT RULE**: renders contain no letters, numbers, pseudo-script, logos or flags. Captions are drawn in code
   (`scripts/caption.py`). Image models kept producing wrong Chinese/Latin/Maya text, so this is permanent.
2. **Evolution rule**: heritage survives as rules, proportions, materials and ornament on 2035 density and technology.
   Exactly ONE sacred zone per city. Vessels show ≥2 post-1980 technologies; never raw logs, reeds, thatch or paddles as the
   2035 vessel. Identity test (1 Nov 2026): a stranger names the world in three seconds; every borrowed element traces to a partner on this world's map; nothing from OUR world's post-divergence history; nothing reads as a 1500s original.
3. **People sync** (updated 26 Oct: also paste the world's `variation_block` and `device_block`/`screen_block`; the people_block is only the core, and its old 'charcoal by default' style lines are capped by the variation rules; see docs/14-parallel-worlds-principle.md): every 2035 prompt pastes the world's `people_block` (and `occasion_block` only for festive/night/ceremony
   panels) from `docs/canon/<world>.md`, and attaches the world's **everyday wardrobe sheet** as reference image 1.
4. **Ornament sync**: attach the world's code-drawn **ornament sheet** (`canon/<world>/ornament_ref.png`) as reference image 2.
   The renderer otherwise turns every native pattern into a Greek-key meander.
5. **Urban scale** (added 24 Oct after Laurent's note): cities must read at their stated size and as real urban fabric
   (extent to the horizon, density, infrastructure, street life). Don't let foreground people shrink the city. Haudenosaunee
   reads large through extent and density, never height. The scale review is in progress (see STATUS).
6. Grids: 3x3 (sheets, food, vehicles, timelines) or 3x2 (cities), thin white gutters, text-free; captions in code.
   Single frames for anchors and key frames. Fix a bad panel by rendering ONE panel as its own image and pasting it in code
   (`scripts/assemble.py`), not by retouching anything larger than a tiny mark.

## QA experts (added 25 Oct)
Every image gets domain experts (transport, built environment, material culture, nature, photo realism) plus the world-expert
for its world, who adjudicates. Roster and protocol: docs/12-expert-roster-and-qa-protocol.md.

## Cost rules (why this matters: the claude.ai session burned Laurent's limits)
Read docs/06-cost-and-tools.md. In short: render through the Krea MCP (OAuth, workspace compute) with the `krea-renderer` agent (Haiku courier) and
download with `scripts/fetch_results.py` (no model). NEVER use `scripts/krea_render.py` / `KREA_API_TOKEN` (separate API balance); image QA uses the `image-qa` agent (Sonnet) at ~1280 px per panel, zooming only on suspects; spawn
short-lived agents with a narrow brief instead of resuming huge ones; at most 3–4 agents in parallel; keep the orchestrator
light (read JSON summaries, not every image).

## Map of the repo
- `STATUS.md` — where we are, what is paused, the ordered next actions. START HERE after this file.
- `docs/01-premise-and-worlds.md` premise, worlds, cities, travellers · `docs/02-decisions-log.md` every decision, dated ·
  `docs/03-production-rules.md` · `docs/04-workflow.md` the round procedure · `docs/05-review-history.md` rounds and grades ·
  `docs/06-cost-and-tools.md` · `docs/07-roadmap.md` what to make next · `docs/canon/<world>.md` canon per world (source of truth).
- `canon/<world>/` spec.json (blocks, labels, history), ornament_ref.png, fixpass.json (latest prompts), grades_r14.json,
  panel_jobs*.json, swaps.json, retouch.json.
- `reviews/` panel, QA, maps and consolidated JSON from the 19–24 Oct review; `reviews/briefs/` the reusable briefs;
  `reviews/history/` 13 Oct board reviews.
- `prompts/` every batch actually sent (inputs verbatim) + `ornament_ref_urls.json` (hosted reference URLs).
- `renders/manifest.json` every render id by round + what the Bible uses now; `renders/current/<world>/` every image the Bible uses now (4K JPEG, + _captioned); `renders/full/` is where downloads go (gitignored, ~15 MB each).
- `scripts/` fetch_results.py, krea_render.py (API balance — do not use), download_renders.py, caption.py, assemble.py, swap2.py, bible_set_image.py, shot4.py (page screenshot).
- `maps/` code-drawn maps (Natural Earth + shapely + matplotlib): `maps/src/map{1..4}_*.py`, data, outputs.
- `.claude/agents/` krea-renderer, expert-panel, image-qa, continuity-supervisor, cartographer, urban-scale.
  `.claude/commands/` /status, /render, /qa, /grade, /bible.
- `work/` scratch for new rounds (one folder per round: r19, r20, …).
