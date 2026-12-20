# STATUS — 10 Nov 2026 (the web encyclopedia in content/ + site/ is the deliverable; latest state is at the END of this file, from §2s on; renders on hold, queue in docs/15)

The Visual Bible is published as **version 12**. All four worlds sit at A- or better on almost every layer after the 19–24 Oct
full review + fix pass. This file says exactly what is done, what is paused, and what to do next, in order.

## 1. Done — do NOT redo
- **Canon per world** locked and corrected by expert panels (docs/canon/<world>.md): dress code (people_block), occasion
  dress, world grammar, ornament sheet (code-drawn, verified not a Greek key), canon changes (e.g. Templo Mayor TWO stairs,
  turquoise Maya blue, matte bronze never gold for Inca, Maya round Postclassic columns allowed / classical capitals and
  Roman arches banned, drought everywhere in the Maya world).
- **Every Bible image re-rendered or patched** in the fix pass (rounds r14–r18). Current sources: renders/manifest.json →
  current_bible, and the table in each docs/canon/<world>.md. All current images, incl. patched grids: renders/current/<world>/<slot>.jpg (+ _captioned.jpg).
- **Wardrobe sync** (13 Oct): all people follow the wardrobe sheets; the everyday sheet is the master reference.
- **Maps**: every world has a global map of its own universe + a regional map (bible/maps). Logic fixed: successor states
  instead of 2035 "colonies"; Inca and Maya North America colonised; one China colour (vermilion). Names decided 24 Oct:
  Sultanate of Maynila (Mexica universe), New England (Haudenosaunee), Alleghania + Rupert's Land (Inca), Columbia +
  Upper Canada (Maya). No name repeats across universes.
- **Bible structure** identical across the four worlds; Travellers tab separate; "Still to make" lists per world.
- **Haudenosaunee fresh QA (qa2)** done and its major defects fixed on 24 Oct (gate runner now carries wampum instead of a
  scalp-like object, riveters' anatomy, lacrosse two sticks, hydrofoil foils, ferry pilot logo cap).
- **Inca fresh QA (qa2)** done — findings NOT yet fixed (see 2b).

## 2. Done in Claude Code, 25 Oct (r19-r25) — Bible is version 16
- Mexica and Maya qa2 done (reviews/mexica_qa2.json, maya_qa2.json); urban-scale review done (reviews/urban_scale_r19.md/.json); scale rule added to docs/03-production-rules.md and every docs/canon/<world>.md.
- Renders: r20 Haudenosaunee pilot, r21 scale round (9 scale shots + 19 panels), r22 QA-fix panels (12), r24 Inca infra v2, r25 Haudenosaunee infra v2. Assembled into renders/current/<world>/ (r23), QA3 on all four worlds (reviews/*_qa3.json), tiny retouches (originals in work/r25/orig*), Bible rebuilt with 3 scale-shot cards per world, published v14-v16.
- Maya arch_t2 panel 2 stays the original 1950s airport (QA's mismatch note was wrong for a timeline).
- Rendering route: krea-renderer agent + scripts/fetch_results.py (Krea MCP, workspace compute). Repo: private GitHub thelau/four-suns (Git LFS).

## 2a. Expert re-grade + second fix pass (r26-r29), done
- Expert re-grades per world (reviews/<world>_grades_r25.json): Mexica cities was B (Templo Mayor drawn as two pyramids) -> re-rendered (r26); Inca Rimaq, Inti Raymi litter, context p4/p6 re-rendered (r27); Maya timeline2 p6 flags, housing p1, context p2/p9 re-rendered (r28); Haudenosaunee cities p3/p5 re-rendered (r29). All pasted, re-captioned, in the Bible (published v20).
- Canon additions by the expert panels (logged in docs/02-decisions-log.md): Templo Mayor massing (one pyramid, two stairs, no dome); Inca coast flat terraces + Chimu friezes; Haudenosaunee white-pine emblem only on vehicles and rigid gable plaques, never banners.
- NOT QA'd yet after r26-r29 (image-qa on the pasted panels is the next check).

## 2b. Still open (small)
- Mexica scale_dusk / scale_rush / scale_infra: one small pseudo-text mark each (inpaint smeared; re-render with "no text on shrines, awnings, boats" if wanted).
- Maya everyday p9 sneaker stripes; Mexica arch_t2 p6 faint streak; Inca arch_t2 1900s/1930s panels show 2035 clothes (note for next pass).
- (Done 31 Oct) Docs "Expert review" tab brought up to date (section "Encyclopedia, fix waves and the Opus second opinion").

## 3. Open decisions for Laurent (ask ONE at a time, in this order, each with a recommendation; none blocks §4)
- Mexica universe map: split "Brazil and Southern Republics" into named states (map panel can propose).
- Haudenosaunee universe map: fur-trade posts on the Pacific coast and Hudson Bay — yes/no.
- (Later) which world becomes the pilot episode; real Indigenous advisers (planned, not started).

## 4. Next actions, in order
1. image-qa (one world at a time) on the r26-r29 pasted panels; then update the grade text in the Bible from reviews/*_grades_r25.json.
2. Close 2b items if wanted; ask Laurent the open map decisions (section 3), one at a time.
3. Start the must-haves (docs/07-roadmap.md): a. script and signage boards in code; b. traveller sheets Inca/Maya/Haud + crossing key frames; c. world centrepieces; d. AI/devices grids, governance, religion.

## 5. Known small nits (accepted for now, fix opportunistically)
Mexica: mosaic-bright facades and thin hip belts in the street grid; slightly ornate summit temple in vehicles.
Inca: 1950s envoy reads as a Western overcoat; slightly tiered 2035 towers in architecture timeline 2; junk-style batten sails at Rimaq (kept as China trade).
Maya: heat capes slightly crochet-like; ballgame ball should be dark solid rubber in the everyday sheet.
Haudenosaunee: wardrobe timeline 1 has letter-like squiggles on three cuffs/hems (inpaint attempt smeared, reverted); gustoweh silver band not visible.

## 6. Publishing the Visual Bible
- bible/four-suns-visual-bible.html in this repo == published version 12 (rebuilt from the same data on 24 Oct).
- To update in place you need an Artifact tool (claude.ai / Claude app sessions have it): read the live artifact first
  (action "read", url below), then publish file_path=bible/four-suns-visual-bible.html with url=<artifact url> and
  files = every bible/maps/*.jpg and bible/full/*.jpg as "maps/<name>" and "full/<name>". Without that tool: rebuild
  locally and tell Laurent; he can ask a claude.ai session to publish, or open the HTML directly (fully self-contained
  except the map and full-res links).

## 7. Accounts and services
- Krea workspace. Laurent is a workspace admin; his member monthly compute cap was raised on 19 Oct.
  Rendering goes ONLY through the Krea MCP (OAuth, workspace compute): `krea-renderer` agent + `scripts/fetch_results.py`.
  `scripts/krea_render.py` / KREA_API_TOKEN draw a separate API balance — never use them (docs/06-cost-and-tools.md).
- Visual Bible artifact: https://claude.ai/artifact/7JHkSgwNJEtGvPZkzMFvcL (private to Laurent).
- Doc: Claude Docs project 2c714825-4e53-4f20-adf9-d5e89aaed6d8, Expert review body node e9896e19-c185.


## 2c. QA4 and map pass (25 Oct 2026, Bible v21)
- image-qa on r26-r29 panels, all four worlds (reviews/*_qa4.json). Fixed: Mexica scale_dusk re-rendered (r30, one pyramid, no dome); Inca context p4/p6 re-rendered (r31, flat/Andean roofs); Maya arch35 p1 re-rendered (r32, drought canon, no pool). Haudenosaunee passed.
- Maps: Mexica "Brazil and Southern Republics" split into Brasil, Amazon Confederacies, Muisca Union, Carib League, Guarani Confederation, Wallmapu. Haudenosaunee regional map gains 6 fur-trade posts and the colonial contact line (names logged in docs/02-decisions-log.md; Laurent can veto).
- Grade text refreshed from reviews/*_grades_r25.json plus qa4. Notes marked "not yet checked" mean the r30-r32 re-renders have no QA yet.
- Still open (minor): Mexica arch_t2 p6 smoke streak; Maya arch_t2 p1 banners, context p9 clones, everyday p9 sneaker stripes; Inca 1900s/1930s 2035 clothes; Haud tram windscreen mark; Amazon/Guarani border at 16.5S is a straight line.
- Maps need shapely/matplotlib/pillow (venv); cache maps/cache/geo.pkl rebuilt.

## 2d. Minor items closed (r33-r34, Bible v22)
Re-rendered as single frames and pasted: Maya arch_t2 p1 (no banners), Maya context p9 (distinct women), Maya everyday p9 (plain footwear), Inca arch_t2 p1/p2 (period clothes), Mexica arch_t2 p6 (no smoke), Haud scale_rush (no banners, no tram text; r34). Looked at by Claude, no image-qa run yet on these.
Still open: Amazon/Guarani map border is a straight line; Inca arch_t2 later panels not checked for clothing; optional forensic QA of r30-r34 renders.

## 2e. QA5 pass, all three leftovers closed (Bible v23)
- Amazon/Guarani and Muisca/Carib/Amazon borders now follow real geography (hand-built watershed lines); overlap QC 0.
- image-qa on every r30-r37 render (reviews/*_qa5.json). Fixed: Maya 1930s panel had two Latin crosses on the colonnade (r35, re-rendered); Inca 1950s hospital and 1990s cable bridge had 2035 clothes and a Greek-key meander (r36/r37); Inca context p6 spire removed. Mexica dusk, Mexica 1985 panel, Haud rush hour, Maya drought tower, context p9, everyday p9 pass.
- Whole Inca timeline 2 checked for era clothing: pass.
- Grade text updated. Nothing known is open except accepted minors (stray wires in Haud rush, soft hands in a few Inca panels).

## 2f. Roadmap must-have 1 DONE: script and signage boards (Bible v24)
Built in code (scripts/script_boards/*.py), per world: canon/<world>/script_board.png (4K), script_spec.json (sign inventory and caption rules), glyphs/ (transparent PNGs). Mexica: Nahua logographic + rebus place glyphs, 20 day signs, dot/flag/feather/pouch numerals (roadmap's "bars" corrected: bars are Maya). Inca: 24 tocapu ideograms + quipu key. Maya: logosyllabic blocks, bar-and-dot, Tzolk'in/Haab'. Haud: 24 wampum signs, nine clan symbols, bead-string numerals; Hiawatha and Two Row reserved as ornament bands only.
To verify with native/cultural advisers before filming: Chinese lines (Mexica 3 phrases, Inca 2), Spanish lines (Maya), Haud per-nation clan lists, Inca 12 new tocapu meanings.
Next must-haves: traveller sheets + crossing key frames (Inca, Maya, Haud), AI/devices grids, religion/calendar, governance; world centrepieces. Use canon/<world>/glyphs for code-added signs; renders still show plain blank panels.

## 2g. Roadmap must-have 3 DONE: AI, devices and media grids (Bible v25)
One 3x3 grid per world on the central tension (canon/<world>/ai_tension.md): Mexica obsidian-mirror AI, "pohua" rule (AI counts, only a human tonalpouhqui reads); Inca Great Quipu, "knot-giver" rule (it only adds knots people tie; unknotted brown cord = consent withheld, not zero); Maya paired leaves (cream = remembered k'atun, turquoise = measured water), only a human day-keeper speaks prophecy; Haudenosaunee seventh-generation bead wall, the AI is "a record, not a voice", no seat at the fire, clan adoption of an AI only by clan mothers.
QA took 2-3 rounds each (first passes had generic Western office kit, excavator-like robots, lush green in the drought year, pools, Western hats, meander-like friezes, towers over the 5-storey cap, emblems on clothing). Lessons are in the briefs for later grids: no office kit, no excavator/military machines, no emblems on clothes, dry forest for Maya.
Overrides logged: Inca panels 6,7,9 QA meander flag judged tocapu cells (reviews/inca_qa6_ai.json). Accepted minors: tiny pine mark on a Haud jacket (panel 5), Maya panel 9 crowd smear.
Remaining must-haves: religion and ritual calendar, governance and law, world centrepieces; traveller sheets deferred (worlds first).

## 2h. Roadmap must-haves 4 and 5 DONE: religion and calendar, governance and law (Bible v26)
Two 3x3 grids per world (8 grids, 72 panels). One-page index: docs/09-religion-governance-index.md; full reasoning canon/<world>/religion_governance.md (every invented institution tagged). Prompt-failure lessons for future briefs: docs/08-prompt-lessons.md.
QA rounds: 2-3 per grid; reviews/*_qa8_relgov.json then *_qa9_relgov.json. Final state: all 72 panels pass QA, minors only (pennant-like pole panels in Haud rel 4, faint hull patch Haud gov 7, dotted marks on a hull in Maya rel 7, smudged marks on a box in Maya gov 8, scribbles on a record sheet in Mexica rel 6, small tiled eave and pale colonnade in the far Mexica embassy gateways).
Overrides: none this round (QA's Mexica court and embassy flags were fixed by re-render).
To verify with advisers before filming: all Nahuatl/Quechua/Maya/Haudenosaunee names for invented offices, Mexica calendar drift dates, Wayeb' dates, Haud clan lists and sacred-boundary check, Inca 1533 treaty framing.
Remaining roadmap: world centrepieces (Grand Council hall is partly covered; Great Quipu hall covered; Maya library covered), economy/money, interiors, health, rural, foreigners, military, sport/music, props; traveller sheets (deferred by Laurent: worlds first).

## 2i. Economy and interiors DONE (Bible v27); Haud wardrobe sheet corrected
Two grids per world (72 more panels): canon/<world>/economy_interiors.md. Mexica: cacao counts, cloth carries, silver keeps; Inca: no coin, the labour day in knots, four limits; Maya: kakaw plus a free 50-litre water ration per wristband, water draw-rights traded by open cry; Haud: wampum is record not money, money is the tally, no stock exchange. Interiors are andesite/limestone/tezontle/timber, never generic Western.
IMPORTANT FIX: the approved Haudenosaunee everyday wardrobe sheet itself contained a pine emblem + skyline band (ferry pilot) and a Tree-of-Peace jersey, which leaked tree prints onto garments in 8+ panels. Panels 8 and 9 were re-rendered (no tree, no scene print) and the corrected sheet is the reference for all new Haud renders: hosted URL in renders/manifest.json references.hau_everyday_sheet_v2. Earlier Haud grids (AI, religion, governance) were QA'd and fixed panel by panel but were rendered with the old sheet; a spot re-check of any remaining tree prints is advisable if you reuse them in the film.
Prompt lessons per world are in docs/08-prompt-lessons.md.
Remaining roadmap: health, rural/farming, foreigners/diversity, defence, sport/music, props; traveller sheets (deferred by Laurent: worlds first); world centrepiece key frames.
Needs human review before filming: all invented institutions and names (consultants), Chinese/Spanish lines on the script boards, Haud sacred-boundary check.

## 2j. Encyclopedia round (25-26 Oct 2026) -- state
Laurent's brief: Bible = image-led visual encyclopedia (Wikipedia section list only), more city views, seasons, tourists, QA everything, travellers cancelled.
DONE: transport sweep + fixes (all four worlds); Haud tree-print fixes + corrected wardrobe sheet; atlas chapters 1-7 per world installed (28 grids): from above, districts, people, day and night, inside the transport, seasons, tourists (canon/<world>/atlas_ch1-4.md, atlas_ch5-7.md, atlas_factboard.md); arch/ward timeline file collision fixed (scripts/bible_set_image.py); hi-res click-through for every card.
IN PROGRESS: leftover grids per world (health and education, rural life, defence, sport/music/objects; work/r108 Mexica, r109 Inca, r110 Maya, r112 Haud; prose canon/<world>/leftovers.md): rendered, QA in progress, fixes then install via work/atlas_apply.py; code-drawn city fact boards (scripts/script_boards/factboard_<world>.py).
NEW BUILD: bible/template_enc.html, bible/build_enc.py, bible/enc_sections.json (encyclopedia), scripts/package_encyclopedia.py -> bible/pub/ (index.html 135 KB, thumbs, full at 2880px q82; batches in bible/pub/publish_batches.json). NOT YET PUBLISHED: publish pub/index.html with batch 1, then the other batches to the same url. Add cards via bible_set_image.py then rerun package_encyclopedia.py.
Tools made: work/single_from_grid.py (single-frame job from a grid prompt), work/paste_back.py, work/apply_fixes.py, work/atlas_apply.py (assemble + caption + Bible card), work/prep_grids.py, work/sheet_fixes.py.
Lessons: docs/08-prompt-lessons.md (animals, instruments, visitors, tower kit, wires).

## 2k. Encyclopedia published (25 Oct 2026, v36)
Artifact https://claude.ai/artifact/7JHkSgwNJEtGvPZkzMFvcL is now the image-led encyclopedia (bible/pub, built by scripts/package_encyclopedia.py).
All leftover grids (health/education, rural, defence, sport/music/objects) QA'd (reviews/*_qa17_lea_*.json), 40 panels re-rendered
(work/r113-r115), installed as cards; four code-drawn city fact boards in the infobox. Not yet re-QA'd: the r113-r115 re-renders
(viewed by Claude only). Open: Inca defence panel 3 hull strip may still read as flags; Haud defence/leisure minor retouches;
atlas_factboard.md inconsistencies (Mexica rain 837 vs 839; Haud students 45,000; Maya Tecoh 20 vs 16.5 m); fact boards use DejaVu font;
Maya seasons panel 2 equinox shadow unclear. Review by Laurent next.

## 2l. Expert-QA round, aerials, variation sheets, display (25 Oct 2026, late)
Done: expert roster (.claude/agents: transport-systems-qa, built-environment-qa, material-culture-qa, nature-environment-qa, photo-realism-qa, world-expert-<world>); all four atlas_above grids and transport panels re-rendered; round-2 rulings (reviews/ruling2_*.json) rendered and installed; 24 wardrobe variation sheets + panel fixes; 8 public-display grids (work/r122); simulated adviser reviews (docs/11-*).
Tools: work/build_rerender.py (ruling -> jobs), work/install_world.py (install any world's re-renders), work/grid_patch.py, work/install_var.py, work/install_display.py.
Known residual: final built-env QA (reviews/final_builtenv_*.json) still flags distant-skyline and roof drifts in a few panels; Maya QA's far-background mast/arch notes were not chased; Haud seasons/districts/cities notes (lattice tower, gabled houses, pennants) not yet re-rendered.

## 2m. 26 Oct 2026: guardians, timelines, factbooks, geopolitics, digital life, variety (v44)
Published v44. New: presentation-guardian and believability-guardian agents (docs/12); consolidated timelines (docs/canon/<w>-timeline.md); factbook + story engine per world (docs/13-world-factbook-template.md, canon/<w>/factbook.md, story-engine.md); geopolitics and military (canon/<w>/geopolitics.md, 8 grids); digital life (native device forms, 8 grids); public display (8 grids); wardrobe variation (10 sheets per world + 6 replaced scene grids per world); cities grids rebuilt cleanly; presentation fixes. Believability scores (guardians, before the last wave): Mexica 6.5, Inca 6.5, Maya 6.5, Haud 7.
Next (second wave, per guardian lists): re-render the older people-heavy grids (health, rural, defence, leisure, governance, interiors, economy, religion) with the variation system; fix scale_dusk/rush/infra, anchor and arch35 skylines (Inca arch35 shows colonial church); Mexica cities pyramids; Maya scale shots; Haud districts brick; re-run guardians.
Tools: work/install_world.py, grid_patch.py, install_grid.py, install_var.py, install_varx.py, install_display.py, install_digital.py, install_geo.py, cities_tool.py, build_rerender.py.

## 2n. Fix wave r141 and publish v51 (26 Oct 2026)
- Krea workspace limit hit mid-wave (500k units) and was raised by Laurent; all fix registers then rendered: Haud 54, Maya 57, Mexica 92 (+1 toddler re-render), Inca 48 (register: reviews/fixreg_inca.json, 74 items, 49 FIX). Installed with work/fixjobs_tool.py install <world>, work/install_var.py / install_varx.py (now cut labels at a word boundary, paste r141 panels).
- Presentation: captions restored on 31 grids (work/recap_missing.py + caption.py on cap_dig/disp/geo json), uneven rows equalised across worlds with work/normalize_grid.py + work/norm_all.py (backups in work/norm_bak; GUT env for manual gutters), Maya arch_t2 strip removed, bible/full synced to renders/current with work/sync_full.py.
- Believability guardians after the wave: Mexica 7.3 (was 6.5), Inca 7.6 (6.5), Maya 7.3 (6.5), Haud 8.0 (7). Reports: reviews/bel_r141_<w>.json, presentation: reviews/pres_r141_<w>.json.
- Published: encyclopedia Artifact v51 (snapshot work/pub_snapshot3.json).
- Third-wave candidates (from guardians): overhead catenary wires (Maya scale_rush/scale_dusk/vehicles/atlas_transport; Haud scale_infra/scale_rush), Maya foreign skyline/tuk-tuk/pickup/container ship/Western-dressed envoys, Maya drought contradictions (scale_dusk/scale_infra lush), Inca arch_t2 pitched roofs + sedan/ambulance/orchestra, Inca atlas_people triple family, Inca visitor labels, Mexica Greek-columned temple (Embassy quarter) + brick chimney arch_t2, tower sameness/cleanliness across worlds, retouch-only items (Haud plaques/tactile strips/device marks).

## 2o. Wave 3 (r142) and publish v57 (26 Oct 2026)
- Laurent's catches: Mexica Serpent/Chapultepec inclines with no rails and the state maglev door opening onto no platform -> re-rendered with explicit twin rails, bogies, level platform (work/r141_mexica_13/14/15); duplicated geopolitics grid -> removed the "Seen through the centuries" and "Where the forces show" cross-reference galleries in bible/build_enc.py (the build now prints DUP if any image repeats in a world).
- Strict rail QA (transport-systems-qa, native crops) on all four worlds: reviews/strict_rail_<w>.json. World experts turned strict findings + guardian remaining issues + presentation items into reviews/fixjobs_r142_<w>.json (Mexica 21, Inca 38, Maya 42, Haud 38). Rendered (work/r142_<w>_<n>) and installed with `WAVE=r142 python work/fixjobs_tool.py install <w>`; variation sheets via work/install_var.py / install_varx.py (now glob r141+r142). Post steps: work/norm_all.py (equal rows), work/recap_missing.py + caption.py on cap_dig/disp/geo json, work/sync_full.py (renders/current -> bible/full).
- Keeper rulings: Maya trains are wireless (side contact rail) because wired renders kept producing floating catenary: docs/canon/maya.md lines about one contact wire per track should be amended (not yet edited). Inca visitor nations keep canon names but dress is this world's map neighbours.
- Open: git commit fails ('git-lfs filter-process died of signal 15') on git add; the Artifact is the authoritative copy. Believability scores were 7.3/7.6/7.3/8.0 before wave 3; re-run guardians after wave 3.
- Wave 4 (r143: Mexica 7, Inca 10, Maya 5, Haud 7 renders) installed; published v59. Final believability scores before wave 4: Mexica 7.9, Inca 7.4 (guardian wrongly flagged atlas_transport/scale_infra as Haudenosaunee; real ~8.0), Maya 7.6, Haud 8.3. Git works again (earlier LFS failures were transient); wave 4 commit running.
- Remaining ideas (diminishing returns): uniform teal-orange grade and studio-sheet 'catalogue' look in all worlds, tower silhouette sameness, hero tableaux too clean; Inca atlas_districts/arch35 tocapu density; Mexica atlas_tourists p3 grey wrap jacket; retouch-only items (Haud plaques/tactile strips/device marks).

## 2p. Wave 5 (r144) and publish v62 (26 Oct 2026); RESUME ON 1 NOV (Krea limit 600k used)
- Wave 5 = the remaining open items: different light/grade per exterior (no teal-orange), candid in-situ people replacing studio plates in var sheets, tower silhouette variety, dirtier hero tableaux, retouch items as render jobs. Registers: reviews/fixjobs_r144_<w>.json (scenes verified to match each cell's caption). Maya cities Chichén/Kusamil captions swapped (fixed at source in enc_sections.json).
- Rendered and installed: Haudenosaunee 39 of 40, Mexica 12 of the 16 submitted. NOT rendered: Inca 38, Maya 38, Mexica 28 (batches 2-4 never started + 4 not submitted), Haud 1 (var_hau_var_age_fashion_5). Published v62 contains what was installed.
- TO RESUME after the Krea limit resets (1 Nov 2026): `python3 work/resume_wave.py r144` builds work/r144x_<w>_<n> with only the missing jobs; render them with krea-renderer couriers (<=6 in flight, dedupe by key), `scripts/fetch_results.py work/r144x_<w>_<n>`, then `WAVE=r144x python work/fixjobs_tool.py install <w>`, install_var/varx, norm_all, recap_missing, sync_full, package_encyclopedia, publish files newer than work/pub_snapshot6.json (update snapshot after).

**Render backlog (everything waiting for Krea): docs/15-render-backlog.md, kept up to date.**

## 2q. Opus second-opinion pass (26 Oct 2026, evening); published v63; WAVE 6 (r145) REPLACES the r144x queue
- Laurent switched the orchestrator to Opus and asked to go through the work again. Four Opus reviewers looked at every cell of every grid (reviews/opus_<w>.json, crops in work/opus_review/<w>/). Scores: Mexica 6.0, Inca 5.5, Maya 5.4, Haud 5.5 (Sonnet guardians had said 7.9 / 7.4 / 7.6 / 8.3). Blockers Sonnet missed: train doors with no platform (Maya cities 6, Mexica geo_1 7, Inca atlas_transport 1), Toronto's CN Tower (Haud geo_2 1), a Gothic church (Mexica atlas_health 7), an Aztec Sun Stone in the Maya world, turtle plaques on 27+ Haud vehicles, one generic family photo in four Inca grids, captions that contradict their images, drought contradictions (full turquoise cenotes).
- Root causes found and fixed in the tooling (work/fixjobs_tool.py): (1) the shared prompt header was cut before the people/variation blocks, so no fix wave since r141 carried the variation rules and every crowd copied the everyday studio sheet; (2) the Haud header said "plaques show a plain turtle"; (3) Sonnet registers reused one generic scene for several cells (Inca); (4) wave-5 boilerplate "one sacred white pyramid zone only" put a pyramid in 11 Mexica frames. The build now pastes canon/<folder>/core_block.txt (≤650 chars per world, written by the Opus world experts), attaches the nearest variation sheet (or ward_t1/ward_t2/occasions/none) as reference 1 via the job's "ref1", skips the core block for period cells, and applies "new_caption" on install.
- Code fixes published in v63: dress leads no longer say "one dress code dresses every person"; Inca health/leisure and Maya climate leads completed; Mexica 839 mm; city caption order; duplicate "office" labels; Haud ward timeline labels; all 40 variation sheets re-captioned (work/var_labels.json, used by install_var/install_varx); Maya vehicles 8/9, display_1 2, digital_1 9, Inca context 3 captions; Inca visitors 7/8 wave-4 plates installed; Haud geo_1 5 letters retouched; Maya and Inca canon now say wireless rail (docs/canon/maya.md, inca.md, docs/08). work/fix_caption.py patches a caption at every source.
- WAVE 6 registers: reviews/fixjobs_r145_<w>.json (Mexica 85, Inca 98, Maya 123, Haud 95 = 401 jobs; blockers 14/11/13/9). Built batches: work/r145_<w>_<n>/jobs.json. The r144x batches are SUPERSEDED: do not render them.
- TO RESUME ON 1 NOV: render work/r145_<w>_* (krea-renderer couriers, ≤6 in flight, dedupe by key; blockers first: priority 1 jobs are spread across batches, so render all), fetch, `WAVE=r145 python work/fixjobs_tool.py install <w>`, `work/install_var.py <w> --replace` + `work/install_varx.py --replace` (var-sheet cells), norm_all, recap_missing, sync_full, package, publish files newer than work/pub_snapshot7.json. Then re-run the Opus reviewers (believability-guardian with model opus) on the changed cells only.
- Note: the reviewers are not infallible (Maya atlas_seasons "uneven rows" was false); the world experts verified every cell before writing the registers.

## 2r. 31 Oct 2026: text QA, code-drawn plates, render backlog; published v64
- Opus text QA of every encyclopedia string per world: 265 patches applied with work/apply_text_patches.py (reviews/text_<w>.json, text2_inca/haud.json); label changes redrawn on 36 grids via work/fix_caption.py. Longform .md files (factbook, timeline, geopolitics, story engine) corrected by the world experts (backups work/norm_bak/*_pre_textqa.md). Stale build.py review/missing/capital text replaced. Inca: 16 explicit cards with figure-index labels, story lead, Nation row. Haud: 8 glossary entries.
- 12 code-drawn plates (scripts/script_boards/<kind>_<w>.py; installed with work/install_plates.py from work/plates_<w>.json): divergence timeline and calendar for every world, Maya aquifer and drought clock, Haud council and transit diagrams, Mexica Federation fact board. Traveller crossings removed from the plates (travellers cancelled 25 Oct).
- Wave 6 (r145) pre-flighted: 401 jobs OK. Docs "Expert review" tab brought up to date.
- Render backlog: docs/15-render-backlog.md (new images first). Wave-7 registers being written: reviews/fixjobs_r146_<w>.json (new grids carry "new_image": true).
- Published v64; snapshot work/pub_snapshot8.json. Scratchpad venv was wiped by temp cleanup and rebuilt (numpy, pillow, opencv, shapely, matplotlib).

## 2s. In progress (31 Oct evening): A+ programme, maps, city kits, interactive atlas
Laurent: "make sure all are graded A+, except what you can't grade yet"; "don't hand off to me unless you grade things extremely well"; maps of the whole world (no grey "other states"), regional, trade/economy, politics; city and transit maps; consistency of skylines/buildings across images; a browsable data-viz atlas.
1. A+ grading (running): Opus expert-panel per world -> reviews/grades_aplus_<w>.json, render gaps -> reviews/fixjobs_r147_<w>.json (wave 8). Inventories: work/grade_inventory_<w>.json. Grades must be honest; pending cells are not graded.
2. Gazetteers: spec docs/16-world-gazetteer-spec.md -> canon/<f>/world_states.json, world_gazetteer.md, city_plan.json (world experts, Opus).
3. Maps per world (cartographer, code): world political, regional, trade and economy, geopolitics, capital city, capital transit.
4. City kit per world: locked skyline, tower types, landmarks; audit every capital image against it; drift -> render backlog; kit reference sheet rendered after reset.
5. Interactive atlas: MapLibre GL 4.7.1 (cdnjs) Artifact fed by our own GeoJSON (no external tiles), 3D city from city_plan heights, layers for politics/trade/alliances, linked from the encyclopedia.
- 31 Oct late: A+ grading done for all four worlds (A+ now: Mexica 7, Inca 10, Maya 8, Haud 8 of ~54 each; per-item grades now shown in the encyclopedia grade tables). Wave 8 = reviews/fixjobs_r147_<w>.json (Mexica 186, Haud 165, Maya 147, Inca 94); built for Mexica, Inca, Maya; Haud waits for wave 6. Mexica city kit locked (canon/mexica/city_kit.md; core block rewritten; waves 6-8 Mexica rebuilt). Variation titles cleaned (work/var_titles.json, used by install_var/varx). fix_caption.py now also updates var_labels.json. Code retouches rejected (quality); all image fixes are renders.
- Suggested to Laurent (not edited, his files): CLAUDE.md and .claude/agents/world-expert-mexica.md still say "a lake city of canals and stepped towers", which invites the pyramid-tower defect.
- 31 Oct night: FORMAT PIVOT (Laurent): own web encyclopedia instead of the claude.ai Artifact; plan docs/17-web-encyclopedia.md. Phase 1 running: content/ model + scripts/export_content.py + parity check. Next: site/ (Astro), static API + llms.txt, ebook (EPUB/PDF), atlas (MapLibre, cartographer's GeoJSON). Gazetteers done for all four worlds (canon/<f>/world_states.json, world_gazetteer.md, city_plan.json); city kits done (canon/<f>/city_kit.md); all waves rebuilt on the kits except Haud waves 7-8 (wait for wave 6). Grade tables: work/grades_table.py.
- 1 Nov: EVOLUTION AND EXCHANGE (Laurent "yes"): purity test and the 2-10 % cap replaced (docs/03 identity test + context ladders); canon, reader text and all held jobs rewritten per world; builder pastes influence_block and exempts foreigners from the ornament sheet; QA briefs updated. Sources: reviews/influence_*.md, reviews/outside_eyes.md (panel 6.2 Haud / 4.6 Mexica / 4.0 Maya / 3.8 Inca). Renders HELD until Laurent is happy. Site/content renamed "civilisation design"; travellers and film framing removed; 24 maps on the site; coverage audit reviews/coverage_audit.md (next: export per-panel canon prose, family and life course sections). Claude Design canvas: https://claude.ai/artifact/2K7veVNfuii1fdJsGrSCW5

- 1 Nov 2026: site rebuilt to design Direction B ("The Index") after Laurent chose it; one civilisation at a time, no compare views (docs/17 last section). Next: UX re-test with the expert/test-user panel on the new build; ebook styling to match.
- 1 Nov 2026 (late): site round 2 tested and fixed (docs/05-review-history.md). Licence set drafted (LICENSE.md, NOTICE.md, CONTRIBUTING.md, CLA.md; author thelau, contact lthevenet@gmail.com). Open: Laurent's ruling on Mexica-world neighbours named Tawantinsuyu / Maya League / Onondaga (experts recommend keep); Haudenosaunee adviser for lacrosse by gender and the Sky Woman telling; legal review of the CLA before outside contributions; content/geo is a copy of canon/<folder>/world_states.json and city_plan.json: re-copy after canon map edits (or run scripts/export_content.py).
- 1 Nov 2026 (evening): new topics Justice, The arts, Historical figures in all four civilisations (canon + reader pages); grand 2035 sport venues in canon, wave 9 (r148, 127 jobs) queued; OPEN-QUESTIONS.md + open-questions/<world>.md (231 questions for community contributors); atlas no longer flashes the static map behind the globe. Next: code-drawn historical-figure timeline plates (4); renders when Laurent lifts the hold.
- 1 Nov 2026 (night): popular names (Aztecs, Incas, Mayans, Iroquois); render queue READY and priced in tiers (docs/19-render-runbook.md); open layer: canon card per civilisation (/<wid>/canon/), three in-world documents per civilisation (/<wid>/documents/), Making of (6 pages + numbers), Use Four Suns (canon levels), For agents page, read-only MCP server (mcp/server.mjs, 12 tools) and skill zip (/skill/four-suns-skill.zip, built by site/scripts/build_skill.py). No tool or vendor names anywhere public.
- 1 Nov 2026 (late): prompts behind an (i) on every picture (186/188 traced by pixels); reader round 1 (Inca, three commuters) and first-visit round (three cold visitors) done and fixed on the site; Inca text and captions reworked. Next: same reader rounds on Cemanahuac, the Maya League and the Longhouse Confederacy (each includes the caption check: any picture that contradicts the canon gets queued, so a prompt shown in the (i) is either still true to its picture or its picture is queued; Inca done, every clash queued); agent consolidation (17 → 10) awaits Laurent. Idea parked (Laurent, 1 Nov): a regular world-building loop of micro editions (weekly rather than daily), once the site's shape settles; needs version control, a current CLAUDE.md and the consolidated agents first.

## 2 Nov 2026: reading layout, full-screen viewer, year strips
- Contents pages: one-column topic list, larger thumbnails. Topic pages: photo grids shown panel by panel (large picture + its own caption; two columns, one on phones); the plate page keeps the grid.
- Full-screen viewer on every picture (site/src/scripts/lightbox.ts): series = every picture on the page; arrows/keys/swipe; click to zoom.
- Year strips for seasonal plates (Laurent chose "months + own calendar"): data in content/calendars/<world>.json, checked by the world expert; conversions in site/src/lib/calendars.ts. DONE: maya (Seasons; Season, weather and calendar dress). NEXT, one at a time: mexica, inca, haud (each needs its own calendar conversion ruled by its world expert).
- Open (Maya expert): glyph readings in canon/maya/script_spec.json drop glottal marks (Eb, Ben, Kib, Kaban, Wo, Etz'nab) that the canon text keeps — needs a ruling; end of the nortes (end of February) is the expert's judgement, not canon. RESOLVED 22 Nov 2026 (docs/02-decisions-log.md): readings already fixed 10 Nov; Ak'b'al, K'ayab', Sak made consistent; nortes 1 Nov-end Feb now canon.
- Seasons on the year strip are now tabs: the panels below show one season at a time (first season by default); a pin opens its season and marks its picture; links under the pictures step to the seasons either side; the full-screen viewer still runs through all nine and leaves the strip on the season it ended on. The lettered-days list moved below the pictures.
- Year strips for the other three civilisations, each ruled by its world expert (data in content/calendars/<world>.json, reports in work/calendars/):
  - Cemanahuac: Seasons + seasonal dress plates; own row = the xiuhpohualli (veintenas, nemontemi) with the tonalpohualli day, Caso correlation (1 Jan 2035 = 3 Miquiztli, 13 Huey Tozoztli, year 10 Acatl; 11 Tecpatl begins 21 Oct). Ash drill fixed in May (canon line added), quake-drill panel tied to 19 September.
  - Tawantinsuyu: Seasons plate only; own row = twelve moons, day 1 at the first dawn after the dark moon, the year opened by the Inti Raymi moon. Canon dark-moon dates and the atlas chapter 6 intro corrected to match.
  - Longhouse Confederacy: Seasons + lake-effect dress plates; own row = the moons named for their ceremonies (2035 has twelve, Midwinter to Midwinter).
  - Generic own-calendar code in site/src/lib/calendars.ts (periods, numbered days, optional 260-day count); bands take a `short` name for the strip.

## 10 Nov 2026: everything that needed no renders (Krea still unavailable)
- Reader rounds done for Cemanahuac, the Maya League and the Longhouse Confederacy (Inca was done 1 Nov): three readers
  each, every topic, phone pacing (work/readers/<w>_r1_*/, metrics_<w>.json). Applied in content/: 109 text fixes
  (every topic leads with its hook), 228 panel captions and 54 drawn labels rewritten after a look at every cell, 36
  captioned masters redrawn, 130 glossary terms (327 in all). Fix lists: work/readers/fix_<w>_text.json, fix_<w>_captions.json.
- Caption and queue check, all four: every picture that contradicts canon is captioned honestly and queued. New wave 10
  = reviews/fixjobs_r149_<w>.json (Mexica 4, Inca 9, Maya 2, Haud 8; registers only, not built); 12 older jobs replaced
  and moved to `superseded`. docs/15 has the per-world lists and the Inca install note (about 25 captions to set back).
- Historical figures: four code-drawn plates (scripts/script_boards/figures_<w>.py + figures_common.py), each checked by
  its world expert, on the Historical figures topic of each civilisation.
- Maps: Cemanahuac colonial names replaced (reviews/mexica_place_names_r1.md), transit and regional maps redrawn;
  Longhouse regional map chart includes Tkaronto. Maya fact board (83 m limit, tallest about 86 m), script board (glottal
  marks) and divergence plate redrawn; Inca family plate ("pichca").
- Site: 16 phone-reading and bug fixes from the readers (work/site_check_r2/): panel tap, viewer count and zoom for
  plates and maps, accent-folding search, year strips, grades page, share, tab bar, atlas gap, no repeated hero, compact
  header (hides while reading down on phones), jump list, factbook folded on phones, glossary links per section, a line
  explaining the (i) box. Build output is site/dist.nosync.
- Ebook: restyled to the site's design; all EPUBs and the 542-page PDF rebuilt (scripts/build_ebook.py, `--world <id>`).
- Open questions: 19 added to content/open_questions/<w>.md (250 in all). Decisions: docs/02, last entries.
- Housekeeping: CLAUDE.md replaced by the current project memory (approved 11 Nov); no organisation named anywhere.
- CAUTIONS: (1) scripts/export_content.py pruned hand-written folders once (fixed: calendars, making_of, open_questions,
  prompts are protected); content/ is in practice the source now, so run the exporter only to add figures. (2) Agents must
  never run a Playwright browser install or uninstall: the browser cache is shared with other projects on this laptop.
- WAITING FOR LAURENT: nothing. Every decision of the 10 Nov list is settled.
  Full lists: work/readers/<w>_shared.md.
- NEXT when Krea returns: docs/19-render-runbook.md, waves 6-10 in docs/15.

## 11 Nov 2026: project memory and agent roster
- CLAUDE.md replaced by the current project memory (approved by Laurent).
- Agents 17 to 9 (approved by Laurent): one `image-qa` on Opus with six checklists kept word for word; the four world experts on Opus also grade, write prompts, check continuity and urban scale; guardians, cartographer and krea-renderer unchanged. Eight agent files retired (in git history). /qa and /grade updated; docs/12 carries the new roster.
- CAUTION: the merged QA pass is untested on real renders; on the first batch after Krea returns, compare its findings on one grid per civilisation against a careful look of my own before trusting it.
- Maya red line (approved by Laurent): defined as salt upconing at the Tecoh and Caucel well fields; clock and numbers unchanged; canon, factbook, glossary and the aquifer plate updated.
- Cemanahuac names (approved): familiar word first, Nahuatl once on first use per topic; already applied.
- Feast of the dead (approved): no photographs or candles; canon corrected to match the queued job.
- State emblem (approved): eagle on a nopal on a stone, no snake; factbook and the queued job updated.
- 2017 quake (approved): date and toll kept; one plain line on the three pages that give the toll.
- Braids (approved; ruling by the Mexica expert): never in Mexica dress; allowed for named member peoples (Otomi, Mazahua, Mixtec-Zapotec, Totonac hanging or wound; Purepecha, Huastec, Tlaxcalteca wound only). Prompt clause in docs/08; five community questions added (Cemanahuac now 73).
- Vertical bus (approved; ramp kept by the Mexica expert): public lifts in every stack; the spiral ramp only in stacks of 38-40 m a side (25 m atrium, to floor 12) with small ramp cars (1.3 x 3.4 m, four seats, 5 km/h) beside a walking lane; no full-size bus in a tower. Two queued jobs (r145 vehicles, transport interior) rewritten; their caption text waits in `new_caption_text` (install by hand: fixjobs_tool.py reads only the label).
- Housing numbers (approved): about 70 m² for four, no rent, five-day week with one day off.
- Onondaga clan houses (approved): numbers kept; a long block is two longhouses end to end under one roof, with two clan houses on each floor.
- Québec (approved; text by the Longhouse expert): one paragraph on the geopolitics page; Québec independent since 1815 (invented, replaces "date open"); the Métis left out and asked as community question 57; Québec City was already on the regional map (no map change).
- Hockey (approved): origin left undated.
- "The Maya" (approved): banner and heading changed; "Mayans" stays searchable.
- Phone header (approved): keeps hiding while reading down. Factbook key line now reads "Key:". "Buffalo" is in the Longhouse geography text, so search finds it.
- Modern Yucatec spelling (approved; list by the Maya expert, provisional): 24 terms (reviews/maya_orthography_r1.md), text, glossary, captions, 19 drawn labels and 5 plates redrawn; low-confidence terms and invented personal names left for a Yucatec speaker (Maya open questions now 62).
- Print PDF (approved): white pages.
- Neighbours' names (approved): kept. Hosting (decided): Vercel, no domain yet.
- Deployment: NOT now (Laurent, 12 Nov). When it comes: Vercel, no domain; the built site is 812 MB, over the 100 MB laptop-upload cap of the free plan, so connect the GitHub repository (private, pictures in LFS; the build has one Python step to test) and switch on login protection for all addresses (free) to keep it private until advisers have reviewed it. GitHub Pages was looked at and set aside: always public, 1 GB cap.

## 12 Nov 2026: rendering route (Laurent)
- Krea is most likely no longer usable for this project; the 1,325 queued renders (about 620,000 units) are too costly there. Renders stay on HOLD.
- Idea under test: a few pictures a day, by hand, in Laurent's personal ChatGPT plan (same model family as the existing pictures; a grid cell is only 1280 x 720). No scripted use of the app.
- Test kit ready: work/chatgpt_test/ (three Cemanahuac jobs with prompts and reference images). WAITING FOR LAURENT: run the three and save each result as result.png; then compare with the existing grids and decide.
- docs/15-render-backlog.md totals are stale: the registers hold 1,325 jobs (wave 6 388, wave 7 62, wave 8 725, wave 9 127, wave 10 23).
- 14 Nov: Laurent ran the three test jobs on his ChatGPT Go plan (results in work/chatgpt_test/*/result.png, 1672 x 941, enough for a 1280 x 720 cell). Tower usable; health drill near pass (one braid); maglev panel failed on train shape, retry prepared (prompt_v2.txt + reference_3.png). No route decided yet.
- 14 Nov: Laurent refused test panels 1 and 3 as well (A+ bar). At his request the same three prompts were rendered on Krea (work/r150_test, 3 jobs, about 1,400 units; hold lifted for these three only). Result: same class of output; both miss 30 storeys and the two-pole carry (prompt faults), Krea wins on the train, ChatGPT on towers. Comparison sheets: work/r150_test/compare_*.jpg.
- 14 Nov, Laurent's verdict on the comparison: the Krea pictures are much better than the ChatGPT Go ones, even if not yet good enough. Claude's checklist reading ("same class") undersold the difference in photographic quality. The Go route is therefore not good enough as it stands; open: whether to test OpenAI's paid API (same model as Krea, paid per image).
- 14 Nov, site: every picture queued for re-rendering stays in place and carries a small marker over it ("Rated incorrect · queued for re-rendering" on topic and panel pages, "Incorrect · queued" on each cell of a plate). Source: `pending_rerender` in content/panels/<wid>.json (12 queued cells that lacked the flag were added; 1,072 cells flagged). Keep it in step with the registers after each batch: set the flag for new jobs, remove it when a re-render is installed.

## 14 Nov 2026: Krea batch 1 (Cemanahuac city kit + orbit view), new working mode
- Mode (Laurent): Krea only when he asks, 10 pictures a batch, by priority, failures retried in the batch. ChatGPT Go was tested and judged clearly worse than Krea; no scripted use of a consumer app.
- Batch 1 = city_kit p1-p9 + atlas_above p1. Five renders of the set (work/r151_mexica_a..e, 44 renders, about 21,000 units; plus 3 test renders in work/r150_test). Result after four retries: 5 PASS, 5 FAIL (reviews/batch1_r151_mexica_result.json gives the approved picture id of each pass and the best round of each fail). PASS: tower (p1), tower base (p2), merchant towers (p5), civic hall (p6), orbit view. FAIL: cable-car upper third (p3), courtyard block (p4), Island view (p7), lake view (p8), hills view (p9); their scenes are rewritten in the register for a later batch.
- NOT INSTALLED: the city kit grid needs all nine panels (work/install_newgrids.py); the approved orbit view (atlas_above p1) is not yet installed into its grid either. Nothing on the site changed from this batch.
- Laurent caught, by eye, faults that the QA, the expert and Claude had all passed: a cable ending at a clamp, canal bridges too low for the water-buses, a boat on a bridge, a cable running over the centre of a solid column, a beam offset behind a train, a viaduct starting behind a building. The QA transport checklist now has a journey test (item 9) and a mechanics test (item 10); on its first run the mechanics test found three blockers of that kind, two in pictures the expert had passed. The expert no longer rules on transport mechanics.
- Lessons that change the build: (1) counts in words fail; a code-drawn tower elevation (work/r151_mexica_a/refs/tower_elevation.png, hosted URL in work/r151_mexica_b/uploads.json) fixed the storey count and must be appended BY HAND as the last image of any job whose scene says "The LAST reference image"; (2) the ornament sheet as a reference spreads painted friezes over walls: a job with "ornament": false now gets no ornament sheet (work/fixjobs_tool.py), set on city_kit p3, p4, p7, p8, p9; (3) the expert added a ban on painted wall friezes other than the tower-parapet hook band (canon/mexica/city_kit.md): a look change for Laurent to confirm.
- Journey back-check of the 60 Cemanahuac pictures in use: 29 transport faults in 28 cells, 27 already queued, 1 new (vehicles p3). TO DO: expert adds each fault to its queued scene and registers vehicles p3; back-check the other three civilisations with items 9 and 10 (the Cemanahuac back-check ran before item 10 existed).
- Site: marker over every picture queued for re-rendering (see above).
- NEXT (when Laurent asks for the next ten): the five failed city kit panels first, then wave 6 priority 1.

## 14 Nov 2026: the single picture is the unit on the site; resolution queue
- Laurent: opened pictures look terrible on a dense screen; he does not want grids baked as one image that the reader zooms into.
- Cause: a grid master is 3840 x 2160 for nine pictures, so a picture has about 1,280 px; the site capped at 2,880 (960 px a picture); an approved single render (3840 x 2160) was shrunk into its grid at install.
- Site (built, check PASS, 1,947 pages): every panel has its own image files (`/img/<fid>/p<n>-<w>.<ext>`, up to 3,840 wide; site/scripts/build-images.mjs); section pages, panel pages, the plates index and the viewer use them; the plate page of a grid is now a gallery of its pictures (no zoomable grid); a grid is stood for by its first picture in lists, search and previews. Single photographs, drawn plates and maps also get a 3,840 file. The largest file of each picture is encoded with less compression. The data API keeps the grid image and adds `picture` per panel.
- Full-size sources: work/match_panel_masters.py matches each panel to a single render in renders/full by fine detail (limit 0.25, checked by eye; sibling re-renders of the same scene score under 0.15) and writes content/panel_masters.json: 445 of 1,536 panels. renders/full is local and not in git: on another machine the site falls back to the grid cut. KEEP every approved single render there.
- Counts: 1,536 panels; 1,072 queued for a remake (402 of them have a full-size source today); 464 final, of which 43 sharp and 421 only at grid size.
- Resolution queue: the 421 are registered as wave 11, lowest priority, reviews/fixjobs_r150_<w>.json (mexica 89, inca 144, maya 95, haud 93; work/resolution_queue.py; summary reviews/resolution_queue.json). Scenes come from the prompt behind the current picture; 161 are empty and need the world expert before a build. They carry NO marker on the site (correct, only small). Queue total is now 1,325 + 421 = 1,746.
- Install from now on: an approved single render is the picture's source at full size; after an install rerun work/match_panel_masters.py (cached) and the image build. Pasting into the grid is still needed for the book.
- Cost to know: the built site's images went from about 0.7 GB to 4.3 GB (21,186 files). Matters for hosting later; drop a format or lower the top quality if needed.
- OPEN: back-check of inca, maya, haud with QA items 9 and 10; expert to fold the 29 journey faults into queued scenes; the five failed city kit panels head the next batch.

## 15 Nov 2026: batch 1 round f; upscale and price test
- Round f (work/r151_mexica_f): the five failing city kit panels (p3, p4, p7, p8, p9), sixth render each: all FAIL (reviews/qa_r151_mexica_f.json, rulings, grades). 30 renders on these five, none passed; batch 1 total 49 renders for 5 passes. Expert rewrote the five scenes (reviews/fixjobs_r147_mexica.json) and drew code references (work/r151_mexica_g/refs/, README gives the order to append by hand).
- Recommendation given to Laurent: stop blind retries; one test of a drawing, then park the five and move to wave 6 priority 1 if it fails.
- Drawing test (work/r151_mexica_g, p4 at 2K): four window rows over the arcade (was three; asked five). Still FAIL on the count.
- Upscale test (work/upscale_test, three resolution-only panels, 1256 px wide): faithful upscale (Topaz Standard, High Fidelity V2, upscaling_activated true, width/height = SOURCE size, image_scaling_factor 3.0573) costs about 59 units and gives 3840 px: sharper, slightly heavier contrast, tyre tread can read as lettering. Creative upscale (Topaz Bloom 2, creativity 2, face and colour preservation): most photographic faces and hands, but redraws ornament motifs and small jewellery, so it must pass the ornament check. Comparison sheets: work/upscale_test/cmp3_*.jpg (original | faithful | creative).
- Price: preflight quotes are flat (127) and unreliable; measure by balance. Faithful upscale about 59. Creative upscale plus one 2K render together 337 (not separable). Batch 1 measured about 477 per 4K render at max quality.
- Gotcha: without upscaling_activated the enhancer returns the same size (89 units lost on three such calls).
- Upscale round 1 (work/upscale_r1, 50 resolution-only panels, spread over the four worlds, Topaz Standard High Fidelity V2 x3.06): 1,481 units (about 30 each). QA (reviews/qa_upscale_r1_part1.json, part2): 16 PASS, 34 FAIL. Repeating faults: blurred marks in ornament bands, pins and clasps sharpened into letter-like shapes (NO TEXT blocker); brown irises turned blue-grey; small soft faces re-invented. Passes are mostly scenes, interiors and figures without fine ornament close up.
- Installed: the 16 passes as full-size sources (renders/full/upscale_<figure>__p<n>.png, content/panel_masters.json match "upscale"); their wave-11 jobs carry "done" in reviews/fixjobs_r150_<w>.json.
- Found by QA in the ORIGINALS (for the experts): pseudo-text already present in inca-digital-screens-in-public p5, inca-digital-devices-in-hands-and-homes p4, haud-governance-governance-and-law p8, haud-ward-var-four-seasons-in-lake-effect-country p8, maya-ward-t1-timeline-part-1 p2, inca-economy-economy-without-money p3; a strip of the neighbouring panel along the top edge of the cut in mexica-occasions-2035-occasions p6, mexica-ward-var-variation-1-youth-and-street p4, haud-everyday-2035-everyday p4, inca-ward-t1-timeline-part-1 p7 (the site cuts panels the same way: check those grids' panel geometry).
- Damaged scratch venv: macOS cleaned old files in /private/tmp; numpy is broken there (pyvenv.cfg gone). work/match_panel_masters.py needs numpy: recreate a venv before the next match run.
- Upscale round 2 (work/upscale_r2): the 34 round-1 failures again, gentler (2x to 2,512 px, sharpen 0.2, denoise 0.3, face enhancement on, creativity 0): 948 units; QA (reviews/qa_upscale_r2_part1.json, part2): 0 PASS. Letter-like marks out of ornament remain in nearly all; brown irises turn grey at either scale (measured). CONCLUSION: this upscaler is not usable on people in patterned dress or on faces close up; those pictures need a re-render for resolution. Use it only on scenes, interiors, landscapes and figures without fine ornament, and QA each.
- Balance moved 761 units between the end of upscale round 1 (156,835) and the start of round 2 (156,074) with nothing submitted in between: late charges, so round 1 may have cost about 2,240 (about 45 a picture), not 1,481.
- Grid cut fix: work/grid_gutters.py finds the real white gutters of each grid (a line hidden under pasted cells falls back to the even split) and writes content/grid_geometry.json (38 grids off the even split, 12 by 10 px or more); site/scripts/build-images.mjs cuts inside the real gutters for those grids. The two installed upscales that carried a strip of the row above (mexica-ward-var-variation-1-youth-and-street p4, inca-ward-t1-timeline-part-1 p7) were trimmed at the top. Rerun grid_gutters.py after any paste into a grid.
- Orbit view installed (batch 1 pass, r151_mexica_c) as panel 1 of mexica-atlas-above-from-above-and-afar: pasted into the grid (work/grid_patch.py), recaptioned "The Valley of Mexico from orbit", panel text by the Mexica expert, queue flag removed, job atlas_above_p1 marked done, full-size source in content/panel_masters.json.
- Scratch Python: a fresh venv (scratchpad/venv2: numpy, Pillow, OpenCV) replaces the damaged one for assemble.py, grid_patch.py, fix_caption.py and match_panel_masters.py. It lives in /private/tmp and macOS may clean it again.

## 15 Nov 2026: the Visual edition (Laurent's idea)
- Laurent: an image-led way through one civilisation, like a great photography book of the Earth; web first, PDF later (not now). Name chosen by Laurent: "Visual edition" (not "In Pictures": the main site already shows pictures, among text).
- Built: /<wid>/visual/ (site/src/pages/[wid]/visual.astro), only for a civilisation with content/album/<wid>.json. One picture per screen on black, vertical snap paging (arrow keys, space, swipe, scroll), chapter cards, caption hidden by default (C, remembered per reader), full screen (F), progress line, #sN in the address to share a page, Esc leaves, each picture links to its own page. Entry: "Visual edition" in the civilisation header and a dark entry block on its home page. Base layout has a bare mode (no header, footer, premise line).
- Cemanahuac edition (content/album/mexica.json, by the Mexica expert): "Cemanahuac: The City on the Lake", 53 items in 7 chapters (47 photographs, 3 maps, 3 plates), opening on the orbit view. 28 queued-for-re-render pictures are in because their fault is invisible full-screen to a lay reader; 88 left out with reasons in the file ("excluded"). The edition most needs: the sacred zone from the air (atlas_above_p5) and a dusk or roof-height scale shot (scale_dusk / atlas_above_p4).
- Checked: build and check PASS; screenshots of the cover, a picture, a map and the phone layout. NOT click-tested in a real browser (keys, swipe, captions toggle).
- NEXT: Laurent reviews Cemanahuac; then the other three editions (their experts), then the PDF from the same pages.

## 16 Nov 2026: header fix, and the render queue sorted simple to difficult
- Header (Laurent caught the page links running under the search box at about 1,250 px): the links now go on their own row whenever the one row does not fit, measured before first paint (was a fixed 1,180 px); space above the first row when it wraps. Checked at every 12 px from 1,016 to 1,960 on six pages, search focused and not: no overlap, no sideways scroll.
- Queue: the four world experts graded every open job of waves 6-11 (reviews/difficulty_<w>.json; 1,739 jobs: easy 224, medium 985, hard 510). work/render_queue.py writes reviews/render_queue.json from the registers, the grades, reviews/render_attempts.json (failed renders) and reviews/render_queue_rules.json (40 parked, 48 waiting for a family key; curated from the experts' flags). `python3 work/render_queue.py --next <world>` prints the next batch of ten. Today: queue 1,203, hard track 428, waiting 48, parked 40.
- City kit p1, p2, p5, p6 (Cemanahuac, batch 1 passes) are now marked done in reviews/fixjobs_r147_mexica.json (they wait for the grid install).
- The sacred zone aerial (atlas_above_p5) is hard and is the key of the Templo Mayor family (14 jobs): it needs a code-drawn Templo Mayor elevation before any render. That drawing replaces the earlier advice to render it first.
- Drawings that would unpark jobs (code, no render): Templo Mayor elevation; serpent incline and atrium ramp car (Cemanahuac); city kit elevation or plan (Tawantinsuyu, Maya League, Longhouse row block); a Longhouse period bead band strip.
- Experts' other flags (in their difficulty files): about 40 near-duplicate scenes to merge; resolution-only originals that already carry faults and need a correction job instead (Maya ward_t1_p2; Inca digital_1_p5, digital_2_p4, economy_p2; Longhouse governance_p8, var_hau_var_seasons_p8, context_p8, geo_1_p2; Cemanahuac digital_2_p9 rewrite); Inca I6-081 and I6-085 are drop candidates (parked).
- NEXT: when Laurent asks for Krea, take batches from `--next mexica` (nine from the queue, one from the hard track). Before that, if wanted: the Templo Mayor drawing and the merges.
- Templo Mayor drawings done (work/templo_mayor_refs/: west elevation with four stages and two parallel stairs, and a high oblique of the walled precinct with the round Ehecatl temple on the axis, a pointed red-ochre cone, not thatch). atlas_above_p5's scene is rewritten to use them as structure only; it is unparked and first on the Cemanahuac hard track (13 Templo Mayor jobs wait for it). Upload the two PNGs and append their URLs by hand at build time (README in that folder).
- Reference sheets on the Essentials pages (Laurent, 16 Nov): /<wid>/canon/#references shows the references new pictures are made from but that were never on the site: the four ornament sheets and, for Cemanahuac, seven structure drawings (Templo Mayor x2, tower, courtyard block, cable car station, maglev section and side). Data: content/references/<wid>.json; images built by site/scripts/build-images.mjs into img/ref-<wid>-<id>/ (sizes in src/generated/references.json); also in the canon API as `reference_sheets` (image URL and how to use it). The Longhouse sheet is a public copy without the Hiawatha Belt and Two Row bands (canon/haudenosaunee/public/, expert ruling). Check PASS; screenshots at 1,400 and 390 px.
- Add a city kit grid to each civilisation's reference sheets once its nine panels pass.

## 16 Nov 2026: batch r152 (Laurent: "one or two images"): the sacred zone aerial and a youth plate, both pass
- Two Cemanahuac jobs: atlas_above_p5 (hard, Templo Mayor family key, with the two code drawings as the last references) and var_mex_var_youth_p1 (easy, top of the queue). Three tries each in the batch (work/r152_mexica, _b, _c; 6 renders): try 1 C / C+ (temple at a third of its size, a metro on the Island; ornament on the plain jacket), try 2 B / B (scale fixed by giving the camera height and distance, but five stages; hem band read as letters), try 3 PASS: aerial A- (81ce1b7d), youth A (aa9b145a). QA reviews/qa_r152{,b,c}_mexica.json, rulings and grades beside them.
- What worked (in docs/08-prompt-lessons.md): for an aerial, give the camera height and distance and sizes of known things, and drop the wardrobe sheet when people are specks (its life-size figures pulled the scale down); for a plain garment, no reference sheet at all, and a hem of one plain stripe (a band of separate motifs reads as letters).
- Installed: panel 5 of the From above and afar grid and panel 1 of Youth and street (grid_patch / assemble, recaptioned, panel texts, full-size sources in content/panel_masters.json, re-render flags removed). Jobs marked done in reviews/fixjobs_r147_mexica.json.
- The passed aerial is now the reference for the 13 Templo Mayor jobs (reviews/render_queue_rules.json "key_images"; they moved from waiting to the hard track). Add its URL and the sentence "each of the four stages turns every corner, stepped on all sides" when their batch is built.
- work/fixjobs_tool.py: KEYS=<image_pN,...> builds only those jobs, OUT=<dir> writes one batch there, and "refs_last" paths go last in image_urls (the renderer uploads them).
- Open: the Visual edition can now take the sacred zone aerial (the Mexica expert's top wish); youth p5, p6, p8 and p9 still use the old youth sheet as reference 1 (the expert advises none).

## 16 Nov 2026: the Visual edition for all four civilisations (Laurent: "can be expanded to all civilizations")
- Each world expert sequenced its own edition, same shape as Cemanahuac (content/album/<wid>.json, with an "excluded" list and reasons):
  - Tawantinsuyu: "The Navel Under the Snows", 55 items in 7 chapters (opens on the Ausangate dusk view, ends on an elder at a street-corner sacred stone). Most needed: a daylight aerial of the whole valley that follows the city kit; the Sapa Inca at the stone platform in Inti Raymi.
  - The Maya League: "A City Waiting for Rain", 53 items in 8 chapters (opens on the orbit view, which is flagged, because no city aerial passes: pagoda towers). Most needed: a six-million-scale aerial of Ichkaansiho'; the T'Hó platform with no towers over it.
  - The Longhouse Confederacy: "A City Built as One Longhouse", 54 items in 7 chapters; council, wampum, adoption, ceremony and lacrosse left out (sensitivity). Most needed: a full-size aerial of the whole city's length (the opener exists only at grid size, about 1,280 px); a lake-effect snowstorm between the rows.
  - Cemanahuac: the sacred zone aerial placed before "Templo Mayor at dawn"; the courier (r152) in the people chapter.
- Cover fix: a long title no longer runs under the top bar on a short laptop screen (title sized by height too, kept clear of the bar). Checked 1400x820, 1280x700, 390x760, all four covers; check PASS.
- NEXT: Laurent reviews the editions; the PDF later. The "most needed" pictures above are candidates for the next Krea batches.

## 17 Nov 2026: batch r153 (Laurent: "these three openers as the next render"): the Visual edition openers
- Three jobs, each written by its world expert (no references for try 1; camera height and distance, people as specks, no core block, no wardrobe or ornament sheet). Three tries each in the batch (work/r153, r153b, r153c; 9 renders). QA reviews/qa_r153{,b,c}_<w>.json, rulings and grades beside them.
- Maya League, atlas_above_p2 "Aerial dawn over Kanasín": B, C+, then PASS A- (e15deb25). Try 3 used try 1 as a density reference (the continuous courtyard carpet) and put the light and the carpet first. Installed in panel 2, flag removed, job done; in the edition right after the orbit view (the expert keeps the orbit as opener).
- Tawantinsuyu, atlas_above_p1 "The Huatanay valley from the air": C, B+, C+. Try 2 (386e92fe, with two code-drawn tower references in work/qosqo_tower_refs/) installed in panel 1 as an interim (better than the street scene that was there); flag kept, job open. The redrawn reference of try 3 made the towers read derelict. The edition keeps opening on the Ausangate dusk view until an aerial grades A-. Next try: try 2 as the only reference (expert's note in the job).
- Longhouse, arch_t2_p9 "2035, Onondaga": C+, B-, B. Try 3 (db00987c) installed in panel 9 as an interim: full size (was about 1,280 px), none of the old cell's bead friezes, pylons or hangar roofs; flag kept, job open (blocks read 2 storeys, below the 3-5 cap; depth compressed). It stays the edition's opener. Next try: count storeys by window rows and gallery rails.
- Canon and lessons written by the experts: Maya far-city marks and the old-core rule (city_kit §6); Inca tower and core rules; Longhouse V2 view without the tower, gable ends, one-direction rows (city kits, docs/canon, docs/08, docs/02). reviews/render_attempts.json +1 for the two open jobs.
- Build and check PASS (1,951 pages); the three panels have full-size files up to 3,840 px.
- NEXT: Laurent looks at the three openers (Maya /maya/visual/ second picture; Tawantinsuyu and Longhouse panels on their plate pages). Open: one more try for the Tawantinsuyu aerial and the Longhouse view when he next asks for renders.

## 17 Nov 2026: batch r154 (Laurent: "yes" to one more round for the two interim openers)
- Three more tries each (work/r154, r154b, r154c; 6 renders); QA reviews/qa_r154{,b,c}_<w>.json, rulings and grades beside them. Neither passes the A- bar.
- Longhouse arch_t2_p9: B (4 storeys and galleries fixed, but laundry everywhere read as an estate), B+ (try 5: lived-in variety, pines 2-3x the rows; faults: one cross block, a flat hall end, one barn gable, spruce-like pines, an island), B- (try 6: hood and smoke wording turned the barrels into pitched roofs with chimneys). Try 5 (17cb4fda) replaces try 3 as the interim in panel 9 and the edition opener; job open. New rule: no hoods or smoke on distant roofs.
- Tawantinsuyu atlas_above_p1: B (try 2 as the only reference was copied, faults included), B (code-drawn layout of the near third fixed the core, walls and Qorikancha, but its flat floor made a plain), B- (layout with steep slopes: best valley and mass of all, but towers and core read as a ruin, a gate across the avenue). Try 2 stays the interim. Next: redraw the layout (walls as V points from above) plus one clean facade sheet; never attach an earlier try.
- Lessons (docs/08, city kits): a single photo reference gets copied with its faults; a code-drawn layout fixes structure; facade words decide kept-up versus derelict; distant roof details (hoods, smoke) change the roof type.
- Build and check PASS.

## 17 Nov 2026: photorealism test r155 (Laurent: renders "feel like a drawing, detailed, like illustration")
- One photographer-style prompt per world (camera, lens, light, weather, wear; no "hyper-realistic"; at most 1,400 characters; no references), written by each expert: Maya dawn aerial, Cemanahuac canal street with people, Tawantinsuyu courtyard portrait, Longhouse snowy tram street. Five models each: GPT Image 2.5 (current), GPT Image 2.6, Nano Banana Pro (5,504 px), Seedream 5.5 (max about 4.2 MP, 2,720 px), Krea 2 Large (1,376 px). 20 renders in work/r155_phototest (jobs, results, sheets); QA reviews/qa_r155_phototest_<w>.json (realism and rules scored 1-10); expert rulings reviews/phototest_r155_<w>_ruling.json.
- Main finding: the prompt is the bigger lever. On the same model (GPT 2.5) realism rose from about 4-4.5 to 6.5-7 in every world. The model adds about 2 more points: Seedream 5.5 scored highest on realism (8-8.5) but drifts to our-world places (Mexico City, Lima, rubble walls, poles, tiled roofs); Nano Banana Pro is photographic but breaks rules most (pseudo-script, antique streetcar, ponchos); Krea 2 Large is too small for full screen.
- Experts split: Longhouse GPT 2.6; Cemanahuac keeps GPT 2.5; Tawantinsuyu Seedream for portraits and streets, GPT 2.5 for city frames; Maya Seedream for aerials, GPT 2.6 fallback. All reject Nano Banana Pro and Krea 2 Large. Three ask for one rematch WITH the reference sheets (the test was text only).
- Next-prompt notes per world in the rulings (named garments, window rows not storeys, never derelict, cenote water, no present-day items). Canon edits by the experts (core_block garment names, pine plaque shape, lessons in docs/08, decisions in docs/02).
- NEXT: Laurent decides on the rematch r156.

## 17 Nov 2026: rematch r156 (Laurent: "yes"): Seedream 5.5 vs GPT 2.5 / 2.6, improved prompts WITH references
- Each expert tightened its prompt (at most 1,800 characters, r155 fixes) and chose references: GPT got the usual sheets (Maya: the passed opener and ornament sheet; Cemanahuac: everyday wardrobe and ornament; Tawantinsuyu: youth sheet and ornament; Longhouse: seasons sheet and the PUBLIC ornament sheet, uploaded for the first time; the full sheet with the Hiawatha band was refused). Seedream takes only weighted style images (0 to 0.35, chosen per world). 12 renders in work/r156_rematch; QA reviews/qa_r156_rematch_<w>.json.
- Result, the same in all four worlds: references fix the rules but cost the realism. GPT with references copies the reference's look and layout (Maya: the old opener shot for shot; Cemanahuac and Tawantinsuyu: the sheets' costume-plate people and studio light), realism 5-6.5, rules 6.5-8.5. Seedream without strong references stays the most photographic (7-8.5) but drifts to our world (cars, balconies, brick, pseudo-script signs, plain colour blocks for tocapu, a duplicated person), rules 3-5, and stops at 2,720 px.
- Next candidate (not yet run): two steps. GPT 2.6 with references for content, then a light image-to-image realism pass (Seedream or Krea 2 Large from the GPT image at low strength, or a precise photo enhancer), so the content stays and the look turns photographic. Or photographic references once some exist.

## 17 Nov 2026: model decision
- Laurent: rules stay the most important, models will improve, GPT Image 2.6 is the best on average. It becomes the default render model for all four worlds (krea-renderer, docs/03, docs/02, CLAUDE.md). Photographer-style prompt lessons kept (docs/08). Test PDF: work/r156_rematch/photorealism_test.pdf.
- Priority classification: done 18 Nov (below).

## 18 Nov 2026: render priority classes
- The four world experts rated the severity of all 1,717 open jobs (serious / visible / minor; reviews/severity_<w>.json). Changed from the old register priority: Cemanahuac 192, Tawantinsuyu 127, Maya 171, Longhouse 164 (mostly wrong-tower skylines, our-world items and pseudo-text raised to serious; resolution-only jobs all minor).
- image-qa scored the realism of the 1,552 rendered pictures on the site (1-10; the 52 code-drawn cells left out; reviews/realism_<w>.json). Means: Cemanahuac 6.0, Tawantinsuyu 6.4, Maya 6.3, Longhouse 6.8. Studio wardrobe plates score highest (7-8); HDR festival and interior plates lowest (about 5).
- work/priority.py combines severity, place and realism into high / medium / low (reviews/priority_<w>.json); work/render_queue.py now sorts by class, then difficulty, then lowest realism.
- Classes: Cemanahuac 167 high / 132 medium / 135 low; Tawantinsuyu 87 / 182 / 152; Maya 155 / 155 / 132; Longhouse 98 / 188 / 134.
- Realism watch (prominent pictures, no open job, realism 5 or below; redo when a better model arrives): 6, all Cemanahuac Visual edition pictures (reviews/realism_watch.json).
- NEXT: renders only when Laurent asks; `python3 work/render_queue.py --next <world>` gives the batch of ten.

## 18 Nov 2026: first five-picture batch (Cemanahuac)
- Installed (A-): atlas_defence panel 2 (2 tries), var_region panel 9 (1 try), var_school panel 7 (1 try), display_2 panel 8 (4 tries). All GPT Image 2.6.
- lake_water panel 1 (4 tries): approved interim B+ (renders/full/4b1233a4-ddfb-4dee-995a-33db88150bdc.png); not installed because the lake_water grid is not on the site yet. Job stays open.
- Lessons are in the experts' canon notes. Site rebuilt, check run.

## 19 Nov 2026: batch r161
- Five Cemanahuac jobs, GPT Image 2.6 (work/r161; QA, ruling and grades in reviews/*_r161_mexica.json). Grades: arch_t1 p2 C+, arch_t1 p3 C+, atlas_health p7 B-, atlas_districts p5 C+, lake_water p1 C+. None reaches A-.
- Installed as INTERIMS (each beats the installed panel; jobs stay open, pending_rerender stays true): arch_t1 p2 (c74b0348) and p3 (c56eb0b7), atlas_health p7 (aa095e35), atlas_districts p5 (0ca7cd9a). Pasted into the grids (work/grid_patch.py for arch_t1 and atlas_districts; assemble.py + caption.py with work/atlas/cap_norm_mexica_atlas_health.json + bible_set_image.py for atlas_health, whose captions are not in bible/enc_sections.json), captions unchanged, Bible cards updated, full-size sources in content/panel_masters.json ("installed"), panel sources marked "interim r161 ..., job open". Panel text changed only for arch_t1 p2 (the old text described twin white towers; the new gate is flat-roofed red and white).
- lake_water p1 NOT installed: r161 drew both lock gate pairs open (impossible across the step); the r160 interim (B+, 4b1233a4) stays.
- Canon (Mexica expert): canon/mexica/core_block.txt drops the train line (it put unrequested metros on beamless decks in health p7 and districts p5) and rewrites the tower line (tall square prisms about three times as tall as wide, one tone each, a grid of small louvred windows on every face); city kit L4 dike heights and closed-gate rule; historical-panel rules in docs/canon/mexica.md. Next-try scenes for all five jobs are in the registers (r162_note).
- work/fixjobs_tool.py build used to write the old head ("Hyper-realistic documentary photograph ... ARRI Alexa 35 look"); r160/r161 swapped it by hand. It now writes "One single 16:9 photograph, no caption." itself (all four worlds; historic jobs still drop the 2035 sentence). The NEVER tail is still the world default: per-job NEVER lines (as in work/r160/build.py) remain a hand step.
- Site rebuilt (npm run build) and checked: check PASS (205,175 links, 1,977 API files).

## 22 Nov 2026: renders paused
- r162 (retry of the five r161 jobs plus a lock-layout test) built, not rendered: Krea out of compute (about 49 units; about 127 per render). Laurent: image-model renders are on pause until new Krea access (or other generators); code-drawn maps and everything else carry on. Queue parked; installed pictures unchanged (four r161 interims, lake_water on the r160 interim).
- Built and kept: work/r162/jobs.json (six jobs), work/r162/build.py, work/r162/lock_layout.png and its script build_lock_layout.py (code-drawn layout; weaknesses: lock small in frame, regular block grid, truss clearance conflict to be ruled by the Mexica expert).
- Docs: README rewritten (19 Nov, stable facts only); code-painted geometry technique on the shelf (docs/08, last section).
- NEXT: no image-model renders until Laurent restores access (he will sort it out). Not paused: code-drawn maps and plates, content, site, ebook, canon, open questions.
- 22 Nov: housekeeping. work/ was 4.7 GB (4.0 GB after pruning the regenerable panel-match cache and the reader screenshots; reports and scripts kept). **renders/full (1,414 original 4K renders, about 12 GB) is git-ignored and not in LFS: the only copy is on the laptop**; back it up off-machine (Laurent's call). The work/upscale_r1, upscale_r2 and upscale_test outputs are untracked and unique: kept.

## 18 Dec 2026: public launch, audit and what is next
- **Live:** site https://four-suns.pages.dev (Cloudflare Pages), pictures https://four-suns-img.pages.dev (second Pages project: 20,000 files per project), MCP server https://four-suns-mcp.four-suns-mcp.workers.dev/mcp (Worker, read-only, 60 requests a minute per visitor), repo https://github.com/thelau/four-suns (public, 20 topics, issues on). Indexing open, no gate on any world, not advertised. Publish with `site/scripts/deploy-prod.sh [--mcp]` (build, check, upload, live test).
- **Done 17-18 Dec:** loading screen; footer simplified (byline links to x.com/thelau); GitHub links; 'Work in progress' marker on pictures waiting for re-render (plates and visual edition); WebP-only picture references; names of tools and vendors scrubbed from shipped content; hosted MCP server tested with the official client; search index endpoint; dependency security updates (astro, maplibre 6, mcp sdk, zod, fonts, marked, pagefind, polylabel); CI, Dependabot (monthly, grouped), correction issue form, SECURITY.md, security headers, requirements.txt, .nvmrc; dead code removed; parity check passes (0 vs a fresh render). Production test: 373 pages, ~1,600 images, 87 browser runs, 0 problems.
- **Held back on purpose:** playwright, sharp, opentype.js 2 (see docs/02-decisions-log.md). One moderate advisory left (css-what via svgo, build time only).
- **Needs Laurent:** (1) DONE 18 Dec: published to the official MCP Registry as io.github.thelau/four-suns (now 0.1.1: tools annotated read-only, title and icon) (mcp/server.json; to update the address or description, bump the version and run `mcp-publisher login github` then `mcp-publisher publish` in mcp/); (2) Google Search Console and Bing Webmaster Tools (verification tag, submit sitemap); (3) a custom domain (cleaner MCP address, better ranking than pages.dev); (4) OK to upload the 4K masters (~19 GB, renders/full, mostly iCloud placeholders) to a Hugging Face dataset; (5) Haudenosaunee adviser review (pending, not gating); (6) new Krea or other image access: renders are paused; (7) whether to publish the ebooks (build output only, nowhere to download); (8) Glama listing, then pull requests to the awesome-mcp lists.
- **Done 18 Dec (alone):** IndexNow sent for all 373 sitemap pages (site/scripts/indexnow.mjs; key file in site/public/; run again after big content changes); MCP answers trimmed (get_plate 24 -> 5.8 KB, get_overview 33.7 -> 10 KB, get_canon 27 -> 22 KB; options include_prompts, include_reference_sheets, glossary query) and the Worker redeployed.
- **Mine, waiting for a go:** decide whether panel pages join the sitemap (1,578 are left out); Dependabot pull requests monthly.
- **Known risks:** Git LFS free quota (1 GiB storage and downloads a month; the repo holds ~1.5 GB): clones may hit it (README gives the workaround); CI cannot build the site or run the parity check (both need LFS), so the local gates are deploy-prod.sh and scripts/check_content_parity.py.
- **Paused / older queue:** image-model renders (r162 ready in work/r162/jobs.json, six jobs, submit unchanged when access returns, then the A/B/soft layout test); wire a life-and-layers block into each world's prompt builder (awaiting Laurent's yes); candidate code-drawn layouts (Tawantinsuyu stadium aerials, Mexica canoe); open-questions-as-experience (design in docs/20, not built).

- 20 Dec: process hardening done (deny/ask rules, scripts/check.sh as Stop hook and CI gate, CLAUDE.md refreshed, CODEOWNERS, branch protection on main: outside PRs need checks content/mcp/site and the owner's review; the owner can push directly).
