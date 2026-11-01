# Render backlog (Krea)

Everything waiting for Krea, in one place. Krea's monthly limit resets on 1 Nov 2026. Update this file whenever an item is rendered, added or dropped.
Pipeline: docs/04-workflow.md and STATUS.md §2q (krea-renderer couriers, ≤6 in flight, then fetch, install, publish).

## Family and the life course (1 Nov 2026)\n\nEach world gained a "Family and the life course" section (canon, reader text, a code-drawn kinship plate) and a 3x3 "life_course" grid in wave 8 (9 jobs per world; rite panels influence:false; Haudenosaunee public moments only). Totals now: 1199 registered jobs, 991 built (Haudenosaunee waves 7-8 still wait for wave 6).\n\n## Evolution and exchange (1 Nov 2026): all queued jobs rewritten

Laurent approved the evolution-and-exchange rule (docs/03). The world experts rewrote the held queues: streets, markets, food, homes, youth, ports, work and leisure scenes now follow each world's context ladder (mix tags, partner-form foreign and hybrid objects, foreigners in their own dress); ritual, state, sacred, studio, historic and aerial jobs carry "influence": false. New jobs for the purest cells were appended to wave 8 (Mexica 13, Inca 8, Maya 12, Haudenosaunee 17). The builder pastes canon/<f>/influence_block.txt (EXCHANGE) into 413 prompts and exempts foreigners from the ornament sheet; single-panel prompts may now run to 3,000 characters.
Totals: 1,163 jobs (built: wave 6 400, wave 7 58, wave 8 506; Haudenosaunee waves 7-8, 199 jobs, wait for wave 6). Budget at ~470 units each: about 550k units.
Re-render the foreign and youth variation sheets before using them as references (they still dress foreigners in the host's ornament).

## Totals and budget (31 Oct, late)

Registered jobs: wave 6 (r145) 400, wave 7 (r146) 63, wave 8 (r147) 650 (Mexica 186, Haudenosaunee 177, Maya 159, Inca 128, including the four 9-panel City kit reference grids) = 1,113 renders. All rebuilt on the city kits (canon/<f>/city_kit.md) except the Haudenosaunee waves 7-8, which wait for the wave-6 everyday sheet.
Budget: October used about 600k Krea units for about 1,290 renders (~470 units each). The queue is about 520k units: it fits November's 600k cap, but leaves little room for re-renders after QA. Raising the cap to about 900k would cover one full QA-and-redo cycle (Laurent is a workspace admin).
Order: City kit reference grids first (they become reference images for every skyline prompt), then wave 6 priority 1, wave 6, wave 7, wave 8 priority 1, the rest.

## A. New images still to generate (wave 7, r146: registers written, jobs built)

Gaps the Opus world experts found on 31 Oct 2026. Registers: reviews/fixjobs_r146_<w>.json; grid list: work/new_grids_<w>.json; jobs: work/r146_<w>_<n>/jobs.json (pre-flighted 31 Oct: no duplicates, prompts 1,468-2,384 characters, all 23 reference URLs live).

| World | New grid (section) | Shape | What it shows | Jobs | Priority |
| --- | --- | --- | --- | --- | --- |
| Inca | The negotiated mountain (technology) | 3x3 | Putuqsi mine-mouth offering, lithium salar to a cairn line, altiplano solar, Urubamba gorge hydro, glacier-melt gauges, Rumiqolqa wire-saw quarry, consent ceremony, copper refinery, puna wind | 9 | must |
| Maya | Key story locations (city) | 3x2 | Dry pump gallery, Commission divers at the halocline, Tecoh data halls, night crisis session, the aguada at its lowest, first rain on 1 July | 6 | should |
| Maya | Foreigners and migrants (society) | 3x3 | Grijalva border hall, Canton house at Kusamil, Columbian grain, hurricane arrivals at Pole, Mexican residents, highland migrants, Yucatec class, dawn canteen, mixed wedding | 9 | should |
| Mexica | Lake, water and ecology (geography) | 3x3 | Dike from the air, sluices, aqueduct, water forest, saltworks, the lake swing, ash day at the Chalco intake, wild axolotls, storm flood gate | 9 | should |
| Mexica | Member nations and treaty provinces (geopolitics) | 3x3 | Tlaxcallan, Tzintzuntzan, Huaxyacac, the Huasteca, Gulf-coast vanilla, Xoconochco cacao yard, quetzal sanctuary | 9 | should |
| Mexica | The Canton quarter (society) | 3x3 | Chinese-Mexica Tlatelolco: lacquered gateways, courtyard houses, Silver Route houses, family and feasts, jaguar-lion dance | 9 | could |

Haudenosaunee has no new grid open: its gaps were drawn in code. Already made in code on 31 Oct (no render needed): divergence timelines and calendars for all four worlds, the Maya aquifer and drought clock, the Haudenosaunee council and transit diagrams, the Mexica Federation fact board.

## B. Wave 6 (r145): fix re-renders, built and pre-flighted

401 jobs in work/r145_<w>_<n>/jobs.json (registers: reviews/fixjobs_r145_<w>.json). Pre-flight passed on 31 Oct: no duplicate keys, prompts 999-2,156 characters, all 52 reference URLs live, "no text" in every prompt, period cells without "2035".

| World | Jobs | Blockers (priority 1) | Main blockers |
| --- | --- | --- | --- |
| Maya | 123 | 13 | train doors and platforms onto nothing, Aztec Sun Stone, full turquoise cenotes in the drought year, a duplicated woman, Western high-rises, a candle on the altar |
| Inca | 98 | 11 | one family photo reused in five grids, glass towers in the core, train door over empty track, "from orbit" captions on street scenes, catenary wires |
| Haudenosaunee | 95 | 9 | anchor with no city, turtle on a tram pillar, towers over the 5-storey cap, CN Tower, pseudo-text on boards and a door, a cabin hanging from one wire, Midwinter grove doors open |
| Mexica | 85 | 14 | Gothic spires, a maglev door onto air, 11 cells with the boilerplate white pyramid, "from orbit" caption on a terrace group |

The r144x batches are superseded: do not render them.

## B2. Wave 8 (r147): A+ fixes from the Opus grading of 31 Oct

Every published item was graded at an A+ bar (reviews/grades_aplus_<w>.json); each gap became a render job in reviews/fixjobs_r147_<w>.json. Code retouches were tested and rejected (masks caught skin, inpaint blurred), so every image fix is a render.

| World | Jobs | Built | Notes |
| --- | --- | --- | --- |
| Mexica | 186 | yes, 24 batches | city kit locked 31 Oct (canon/mexica/city_kit.md): the pyramid-like stepped bases came from the prompt words talud/tablero/setbacks; core block and 172 queued scenes in waves 6-8 rewritten, waves 6-7 Mexica rebuilt; includes the 9-panel City kit reference grid |
| Haudenosaunee | 165 | after wave 6 is installed | uses the everyday sheet re-rendered in wave 6 (see D2) |
| Maya | 147 | yes, 19 batches | three jobs carry new captions (Scribe of Maní, Columbian grain trader, Man paying at a stone reader) |
| Inca | 94 | yes, 12 batches | includes 13 cells first proposed as retouches (gold to silver/bronze, a watch, a spire, a gabled house) |

Pre-flight 31 Oct (Inca + Maya): 241 jobs, no duplicates, prompts 1,047-2,187 characters, all 29 reference URLs live; no cell is queued in two waves (699 distinct keys across waves 6-8).
Render order after the reset: wave 6 (blockers first), wave 7, wave 8 priority 1, then the rest.

## C. Cell fixes (wave 7, r146)

| World | Image, cell | Problem | Status |
| --- | --- | --- | --- |
| Haudenosaunee | atlas_daynight 5 "15:30 Lacrosse practice" | a woman player; canon makes lacrosse a men's game | register written; build AFTER wave 6 (see D2) |
| Haudenosaunee | ward_t1 5, 6, 9 | letter-like squiggles on cuffs and hems; cell 9 not 1880s dress | register written; build after wave 6 |
| Haudenosaunee | occasions 1 | gustoweh has no silver band (a headband with a feather) | register written; build after wave 6 |
| Maya | everyday 4 | heat cape reads as crochet (fishnet with a hood) | built |
| Maya | everyday 9 | ballgame ball mottled like stone; no hip yoke | built |
| Mexica | context 1, 5, 6, 7, 9 | poled rowboat and chimneys; mosaic parapet and glass strip; backpacks and hoodie; thin hip belts and brimmed hats; braids, box lanterns, kimono-like robe | built |

Wave 7 totals: 58 jobs built (Mexica 32, Maya 17, Inca 9) plus 5 Haudenosaunee jobs to build after wave 6.

## D. After rendering

1. Install wave 6: `WAVE=r145 python3 work/fixjobs_tool.py install <w>`, then install_var/install_varx --replace, norm_all, recap_missing, sync_full, package, publish files newer than the latest work/pub_snapshot*.json (now pub_snapshot8.json, v64).
2. Reference sheets: wave 6 re-renders a Haudenosaunee everyday cell, so update its hosted reference URL (renders/manifest.json references.hau_everyday_sheet_v2) before building the Haudenosaunee wave 7 batch. Wave 7 fixes Maya everyday cells 4 and 9: re-host that sheet too (manifest current_bible.maya.everyday) after installing them, before any later Maya render.
3. Wave 7 (r146): build with `WAVE=r146 python3 work/fixjobs_tool.py build <w>`; install cell fixes with `WAVE=r146 python3 work/fixjobs_tool.py install <w>` and the new grids with `WAVE=r146 python3 work/install_newgrids.py <w>` (needs every panel of a grid; grid list in work/new_grids_<w>.json). Build the Haudenosaunee batch only AFTER step 2: all its jobs use the everyday sheet as reference 1.
4. City kits: render the four `city_kit` grids first, QA them (Opus world expert + presentation guardian), install with work/install_newgrids.py, host the approved sheet, then add it as a third reference image to every job whose scene shows the capital's skyline or towers (extend work/fixjobs_tool.py: `KITURL` per world, attach when the scene matches tower/skyline/city wording) and rebuild those batches before rendering them.
5. Re-run the Opus reviewers (believability-guardian, model opus) on the changed cells only; anything they find goes back into this file. Watch Haudenosaunee occasions cell 4 (wave 6): if the gustoweh still has no silver band, add it to the next wave.
