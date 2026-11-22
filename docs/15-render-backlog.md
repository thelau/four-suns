# Render backlog (Krea)

**Order (18 Nov 2026): reviews/render_queue.json, built by work/render_queue.py with classes from work/priority.py.** Each job is high, medium or low: high = a serious fault (the world expert's rating, reviews/severity_<w>.json) or a visible fault in the Visual edition; medium = a visible fault elsewhere, a minor fault in the Visual edition or on a first panel, or realism 5 or below there (image-qa scores, reviews/realism_<w>.json); low = the rest. Within a class easy, then medium, then the least photographic picture first; hard jobs on a separate track, one per batch of ten; families wait for their key; parked jobs need a drawing, an adviser or a decision. Next batch: `python3 work/render_queue.py --next <world>`. Classes: reviews/priority_<w>.json; prominent pictures with no job but low realism: reviews/realism_watch.json (redo first when a better model arrives). The order lines in older sections below are superseded.

Everything waiting for Krea, in one place. Krea's monthly limit resets on 1 Nov 2026. Update this file whenever an item is rendered, added or dropped.
Pipeline: docs/04-workflow.md and STATUS.md §2q (krea-renderer couriers, ≤6 in flight, then fetch, install, publish).

## Wave r148, Maya: Justice, The arts, Sport venues (1 Nov 2026, late)

Laurent's late directions (three new topics; arenas at full 2035 scale, never antique). Register: reviews/fixjobs_r148_maya.json; grids: work/new_grids_maya.json; built: work/r148_maya_0..3 (31 jobs, prompts 2,149-2,985 characters). New grids: `justice` (9, priority 2), `arts` (9, priority 2; Rabinal Achí priority 3, consultant check first), `sport_venues` (9, priority 1 and 2). Re-renders, priority 1: context p7, atlas_leisure p1-p2, religion p8 (courts too small or antique); their r145 and r147 jobs were moved to the registers' `superseded` lists and removed from work/r145_maya_8, r145_maya_10 and r147_maya_1, so no cell is queued twice. Historical figures: a code-drawn timeline plate, not a render. Not submitted (renders on hold).

## Wave r148, Inca: Justice, The arts, Sport venues (1 Nov 2026, late)

Laurent's late directions (three new topics; arenas at full 2035 scale, never antique). Register: reviews/fixjobs_r148_inca.json; grids: work/new_grids_inca.json; built: work/r148_inca_0..4 (33 jobs, prompts 1,633-2,721 characters). New grids: `justice` (9, priority 2; the open case of 2035 priority 1), `arts` (9, priority 2), `venues` (9, section leisure, priority 1 and 2: Larapa National Stadium 82,000, Wanchaq Ball Stadium 64,000, Wanchaq Arena 20,000, velodrome, Rimaq Sea Stadium 92,000, Anta Circuit, Kitu). Re-renders, priority 1 unless noted: atlas_leisure p3, p6 (2), p7 (new caption "Kicked-ball league, Wanchaq"), arch_t2 p5 (also had brass trumpets) and p7, religion p7 (stands too small or antique stone tiers); the jobs they replace (r147 I8-004, I8-107, I8-110, I8-129, I8-136; r145 I6-047) keep their text as `superseded_scene` with `superseded_by`, and were removed from work/r145_inca_5, r147_inca_0, r147_inca_13 and r147_inca_16, so no cell is queued twice. Historical figures: a code-drawn timeline plate, not a render. Not submitted (renders on hold).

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

## Content test image notes (1 Nov 2026, round 2)

The content testers and world experts listed picture faults in reviews/content_test_mexica_inca.md §5 and
reviews/content_test_maya_haud.md §5 (plus the experts' notes below). Many are already queued ("known"). Before the next
render wave, each world expert checks the rest against reviews/fixjobs_r14[5-7]_<w>.json and adds a job for any fault
that is not yet queued. New since the queue was built:
- Mexica: foreign residents wear the Mexica fret; Tlatocan speaker must be a Tlaxcaltec man of 61; food #5 delivery van
  and rolls, #8 spoons; interiors #8 temple colours; religion #7 framed photographs; leisure #6 label/picture, #9 plastic
  cape; rural #7 Matlalcueye shape; governance #2/#4 dress colours; script board Chinese line (full characters).
- Inca: governance #9 a non-royal face on a screen; visitors #3/#4/#7 and tocapu on foreigners, #5/#8 duplicate; vehicles
  #1 rack railway, #5 reed hulls, #9 sweater in a 1530s panel; religion #4 old carriage; display #4 conch; interiors #9 cut
  rock; family plate and leisure #5 label: "pichca" (ruling).
- Maya: fact board "tower 100 m" (cap 83 m, code-drawn: redraw); two panel labels Tzotzil/Tzeltal -> Tsotsil/Tseltal
  (re-caption); religion #1/#9; economy #3 car; screens #9 and interiors #9 pyramids; technology #8 slab phone; visitors in
  Maya dress (known).
- Haudenosaunee (sensitivity first, per the 1 Nov rulings): tourists #9 women with wooden sticks (lacrosse shown as a men's
  game); religion #5 feathered caps at Green Corn; religion #8 inside view of a Great Law recitation (show from outside or
  the open door only); interiors #5 stick in a girl's alcove; from above #5 rust-and-cream corridor train (forest green with
  oxblood stripe); five cities #4 wooden streetcar and turtle plaques; lattice lookouts on several panels; economy #6 trucks;
  tourists #2 SUV; seasons #1 fur hood.

## Wave 9 (r148, 1 Nov 2026): justice, the arts, sport venues
New 3x3 grids per civilisation for Justice, The arts and Sport venues (stadiums and arenas at real 2035 scale, Laurent:
"arenas can be grandiose", never antique), plus re-renders of every panel whose arena read too small or antique.
Registers reviews/fixjobs_r148_<w>.json, grids in work/new_grids_<w>.json, jobs built in work/r148_<w>_<n>/jobs.json
(all prompts <= 3,000 characters): Mexica 32, Inca 33, Maya 31, Haudenosaunee 31 = 127 jobs. Superseded older jobs were
removed from r145-r147 (no cell is queued twice). Historical figures get code-drawn timeline plates, not renders.
The Maya Rabinal Achi panel is held until a community member answers (OPEN-QUESTIONS.md).


## Inca: pictures that contradict the canon (caption check after reader round 1, 1 Nov 2026)
Captions now describe these pictures honestly; the pictures themselves should be remade when renders resume.
- Vehicles 8: the airship moors at a city rooftop mast; canon puts the masts outside the city.
- Governance 9 and Civic display 8: plaza screens show a woman / a gold-crowned figure; canon: only the Sapa Inca's face, no crown.
- Leaders 1: the Sapa Inca has no red fringe (mascapaicha) and could read as a woman.
- Day and night 9, Rush hour, People 8: overhead wires (canon: none in Qosqo).
- The Wanchaq interchange sits in a steep gorge; canon: flat valley floor.


## Cemanahuac: pictures that contradict the canon (caption check after reader round 1, 10 Nov 2026)
Captions now describe these pictures honestly (content/panels/mexica.json and content/figures/mexica/, 86 captions and
18 drawn labels changed, 13 captioned masters redrawn: work/readers/recap_mexica.sh). The pictures themselves should be
remade when renders resume. Cell-level checks: work/readers/mexica_caption_check_A.json and _B.json (384 grid cells, 4 single photos).
- 144 cells contradict the canon; 141 already have a job in r145-r148. The most common fault, in about 100 cells: towers
  on stepped or pyramid bases, chimney-thin towers, towers standing in open water, and a white stepped pyramid behind
  districts far from the centre (freight port, Iztapalapa, Chapoltepec, Cuauhtitlan, the Xochimilco canoe race). The
  city kit forbids all of these (canon/mexica/city_kit.md).
- Single shots: the city anchor promises the twin-stair Templo Mayor, which is not in the picture (caption changed to
  "Canal market quay with a water-bus at its moorings"); Rush hour is a calm canal walk with lattice masts and glass slabs.
- People and objects: Tlatocan speaker drawn as a young woman (geo_1 #3); spotted and feather-print officer coats
  (geo_1 #8); palm mirrors drawn as handled paddles or hand mirrors (ai #6, atlas_leisure #8, governance #8); emblem
  cactus on an arch without the eagle (geo_1 #6); slab tablets (everyday #8, ward_t2 #8); road van (food #5); framed
  photographs at the feast of the dead (religion #7; see the open question in the reader-round notes).
- New jobs (reviews/fixjobs_r149_mexica.json, 4, prompts 1,451-2,465 characters): governance #2 (Cihuacoatl in a cream
  robe with black facings; Speaker cast to canon), atlas_health #8 (Iztaccihuatl as a long ridge, screenfold instead of
  bead cords), var_mex_var_foreign #6 (British North trader without the Mexica fret; the sheet's last fret cell), and
  atlas_rural #7 (the Matlalcueye as a broad mountain, not a snowy cone). atlas_rural_p7 supersedes r147: drop the r147
  entry before building so the cell is queued once.
- Content test §5 (reviews/content_test_mexica_inca.md): every Mexica item is now queued or fixed. Religion #9 and
  interiors #8 were caption faults (fixed). The script board's Chinese line now uses full characters (code plate
  redrawn 10 Nov: canon/mexica/script_board.png).


## The Maya League: reader round 1 (10 Nov 2026): pictures that contradict the canon

Every Maya grid panel (384) was checked against its caption and the canon, cell by cell. 73 panels contradict the canon strongly
enough to remake; their captions now describe what is shown (work/readers/fix_maya_captions.json). 71 were already queued in
r145-r148; the two that were not (language groups #4 Q'eqchi' woman and #6 Tsotsil man, Yucatec ornament bands on highland dress,
ruling 4) are in reviews/fixjobs_r149_maya.json. The content-test notes (reviews/content_test_maya_haud.md §5) are all queued or
done: fact board "tower 100 m" redrawn in code (86 m), Tzotzil/Tzeltal labels recaptioned (Tsotsil/Tseltal). Recurring minor
faults not listed per cell: tiered or needle towers on most outdoor skylines, background hooded mesh capes, hills on the northern
horizon; the city-kit reference sheet (step 4 above) is the fix.

- AI, devices and media #6 (ai): stepped wedding-cake towers on the skyline (city kit: broad flat-roofed blocks only); cenote water reads blue-teal rather than dark, with no pale drought ring Queued: 145:ai_p6.
- AI, devices and media #7 (ai): saturated orange sunset with the sun disc (drought palette); slab tablet instead of a screenfold leaf; needle/pagoda terraced towers; people are not dressed as technicians Queued: 145:ai_p7.
- AI, devices and media #8 (ai): lit candle on the home altar (no candles); slab phone instead of a screenfold leaf; saturated orange sunset with sun disc; stepped tower at right Queued: 145:ai_p8.
- AI, devices and media #9 (ai): a train runs on the pedestrian deck among walkers (no rail in any street, plaza or pedestrian way); lit stepped ziggurat towers on the skyline Queued: 145:ai_p9.
- Architecture through time, part 1 #5 (arch_t1): anachronism: a railway track in a 1700s scene; the Chenes earth-monster doorway of the label is absent Queued: 145:arch_t1_p5.
- Architecture through time, part 2 #7 (arch_t2): people swimming in a cenote (no swimming in any cenote; the city drinks the lens); 2027 high water itself is allowed Queued: 145:arch_t2_p7.
- Architecture through time, part 2 #9 (arch_t2): stepped pyramid tower in the capital and mountains on the northern Yucatán horizon (flat horizon; city kit towers only) Queued: 145:arch_t2_p9.
- Architecture in 2035, by building type #1 (arch35): stepped wedding-cake / pagoda towers (city kit G1: broad flat-roofed blocks with straight walls); saturated orange sky (drought palette) Queued: 147:arch35_p1.
- Architecture in 2035, by building type #7 (arch35): label promises transit but nothing of it is shown; stepped pagoda towers; saturated orange sunset with sun disc Queued: 145:arch35_p7.
- Architecture in 2035, by building type #8 (arch35): cenote water reads teal-turquoise (must be dark, deep in shadow); stepped planted towers on the skyline Queued: 145:arch35_p8.
- Architecture in 2035, by building type #9 (arch35): minor: dark teal water rather than dark shadow; a faint hill at the right edge Queued: 145:arch35_p9.
- Ichkaansiho' from above and afar #2 (atlas_above): stepped wedding-cake tower and needle towers standing alone in forest (city kit G1 blocks rising from courtyard streets; scale rule) Queued: 145:atlas_above_p2.
- Ichkaansiho' from above and afar #3 (atlas_above): tiered needle towers (city kit: broad flat-roofed blocks); open ponds of standing water in a drought year Queued: 145:atlas_above_p3.
- Ichkaansiho' from above and afar #4 (atlas_above): stepped pagoda-like towers on the skyline; sun disc in frame Queued: 147:atlas_above_p4.
- Ichkaansiho' from above and afar #7 (atlas_above): viaduct carried on round Roman arches; round tiered pagoda towers standing alone in forest Queued: 145:atlas_above_p7.
- Ichkaansiho' from above and afar #8 (atlas_above): stepped towers crowd the sacred zone (no towers in T'Hó; only stepped form is the summit temple base); the towers read as further temples Queued: 145:atlas_above_p8.
- Ichkaansiho' from above and afar #9 (atlas_above): label is the rail interchange but no rail or viaduct shows; bright turquoise cenote water; stepped pyramids on the skyline Queued: 145:atlas_above_p9.
- Ichkaansiho' by day and night #7 (atlas_daynight): saturated orange sunset with the sun disc (dusk is cool blue with a thin pale amber band); stepped towers Queued: 145:atlas_daynight_p7.
- Ichkaansiho' by day and night #9 (atlas_daynight): viaduct on round Roman arches; a hill silhouette on the northern plain Queued: 145:atlas_daynight_p9.
- Districts of Ichkaansiho' #1 (atlas_districts): stepped towers in T'Hó (city kit: no towers in T'Hó; the only stepped form is the summit temple base) Queued: 145:atlas_districts_p1.
- Districts of Ichkaansiho' #3 (atlas_districts): stepped towers on a terraced platform read as a second sacred zone (one sacred zone; city kit flat-roofed blocks) Queued: 145:atlas_districts_p3.
- Districts of Ichkaansiho' #5 (atlas_districts): sea reads clear blue (must be milky grey-green); stepped towers on the far shore Queued: 145:atlas_districts_p5.
- People of Ichkaansiho' #1 (atlas_people): hills and generic glass high-rises behind (flat horizon; city kit only); a harbour scene cannot be inland Kanasín Queued: 145:atlas_people_p1.
- People of Ichkaansiho' #6 (atlas_people): if read as Mexican residents, they wear Maya bands and ipils (foreigners wear their own dress: guayabera, striped rebozo, plain cotton dresses) Queued: 145:atlas_people_p6.
- People of Ichkaansiho' #8 (atlas_people): Caribbean-cyan sea (2035 sea is milky pale green-grey); stepped tower on the skyline Queued: 145:atlas_people_p8.
- People of Ichkaansiho' #9 (atlas_people): if they are visitors they wear Maya ipils and bands (foreigners wear their own dress, never Maya bands); no Columbian or Brazilian dress shown Queued: 145:atlas_people_p9.
- Seasons #2 (atlas_seasons): stepped towers stand beside the pyramid (Chichén's sacred zone has no towers; only Chichén's Castillo is the K'uk'ulkan stair); the light triangles sit on the stair centre, not the balustrade Queued: 145:atlas_seasons_p2.
- Seasons #3 (atlas_seasons): embroidered turquoise-banded dress during the Wayeb' (plain undyed cotton for all five days); stepped towers in what the caption calls the old core Queued: 145:atlas_seasons_p3.
- Seasons #5 (atlas_seasons): cenote water turquoise and close to the rim (must be dark, metres down, inside a wide pale ring); capes read as round-hole netting, not the flat 3 mm leno-gauze grid Queued: 145:atlas_seasons_p5.
- Tourists and visitors #7 (atlas_tourists): canyon, hills and a stepped pyramid on a height behind the stalls (flat northern plain; no distant stepped temple) Queued: 145:atlas_tourists_p7.
- Tourists and visitors #9 (atlas_tourists): 2035 vessel rule (white composite hull, electric pods, solar awning; no poles or raw wooden hulls); saturated orange sunset with sun disc; no hammocks on the 'hammock-boat' Queued: 145:atlas_tourists_p9.
- On board and in the stations #3 (atlas_transport): mountains on the northern plain (flat horizon); stepped towers; the cab framing reads as a van rather than a tricycle Queued: 145:atlas_transport_p3.
- Five cities #3 (cities): skyline of spiky spires and pagoda towers (no spires; city kit blocks); a lit flame at the marker reads as a candle offering (no candles) Queued: 145:cities_p3.
- Five cities #6 (cities): a hillside city of lit stepped buildings on the lowland line (flat horizon; city kit); hooded open-mesh shawl reads as crochet Queued: 145:cities_p6.
- Dress in daily life, 2035 #1 (context): spiky stepped towers (city kit) and a faint ridge on the horizon (flat northern plain) Queued: 145:context_p1.
- Dress in daily life, 2035 #6 (context): saturated orange sunset with the sun disc; stepped towers; the cenote is not dry and its water is not far down Queued: 145:context_p6.
- Devices in hands and homes #6 (digital_2): legionnaire-style cap with neck flap (banned); the cape reads as crochet with round holes rather than flat 3 mm square leno-gauze Queued: 145:digital_2_p6.
- Screens in public #8 (digital_1): spiky spire and pagoda towers (no spires; city kit flat-roofed blocks); saturated pink-orange sky Queued: 145:digital_1_p8.
- Screens in public #9 (digital_1): stepped pyramids and mesas on the horizon (flat plain; no distant stepped temple) Queued: 147:digital_1_p9.
- Civic, state and religious display #1 (display_2): cenote water turquoise and level with the rim in 2035 (must be dark, metres down); taps pour into the cenote (no-sink rule); the water lamp is a hanging lantern, not a round stone lamp in an indigo housing Queued: 145:display_2_p1.
- Civic, state and religious display #5 (display_2): embroidered and banded dress during the Wayeb' (plain undyed unembroidered cotton for all five days); towers in what the caption calls the old core Queued: 147:display_2_p5.
- Civic, state and religious display #9 (display_2): two stepped temple mounds in view (one sacred zone: one low broad platform with a small summit temple); goods laid out at the zone edge Queued: 145:display_2_p9.
- Markets and commerce #8 (display_1): the building above the shop bays is a stepped pyramid with a lattice crown (city kit G1: walls straight from street to roof, flat roof with a low solar screen) Queued: 145:display_1_p8.
- Economy, money and work #5 (economy): lit stepped ziggurat towers fill the skyline (city kit: broad flat-roofed blocks); lush palms in a drought year Queued: 145:economy_p5.
- Everyday dress, 2035 #3 (everyday): a dark glass slab phone in her hand (no slab phones on League people; the pocket device is a three-leaf screenfold) Queued: 147:everyday_p3.
- Everyday dress, 2035 #4 (everyday): the heat cape is hooded and reads as crochet with large round holes (canon: flat woven leno-gauze, tiny 3 mm square grid, short open cape to the hips, NO hood) Queued: 146:everyday_p4.
- Everyday dress, 2035 #5 (everyday): legionnaire-style hat with neck flap (banned with baseball caps); no Maya core marker visible Queued: 147:everyday_p5.
- Everyday dress, 2035 #9 (everyday): pitz league kit incomplete: no black padded hip yoke of quilted cotton and leather, no knee guard, no wrap trousers Queued: 146:everyday_p9.
- Food in 2035 #1 (food): hooded crochet cape (heat cape is a flat 3 mm leno mesh, no hood, never crochet); the food reads as an unwrapped roast turkey lifted from an open pit rather than a sealed leaf bundle; pit is not stone-lined as the caption says Queued: 147:food_p1.
- State visits and embassies #4 (geo_2): the man being tied as the visitor wears League stepped-band dress; foreigners never wear Maya bands (keeper rule, foreigners grid) Queued: 147:geo_2_p4.
- State visits and embassies #6 (geo_2): the Chinese envoy's robe carries Maya stepped-triangle borders (foreigners never wear Maya bands); the round carved disc reads as the Aztec sun stone with pseudo-glyphs; a lit slab screen stand behind Queued: 145:geo_2_p6.
- State visits and embassies #8 (geo_2): hooded eyelet-look mesh cape (heat cape is a flat 3 mm leno mesh with no hood); tall banner poles read as flags Queued: 145:geo_2_p8.
- State visits and embassies #9 (geo_2): ships read as wooden period galleys with no post-1980 technology (2035 vessel rule); deep blue sea and hilly coast (drought palette, flat Yucatán coast); no coast guard escort is visible although the label names one; staffs are banded, not plain Queued: 145:geo_2_p9.
- Interiors, 2035 #4 (interiors): low orange sun disc with golden glow (drought palette: no orange sun disc; cool pale dawn) Queued: 147:interiors_p4.
- Sport, music and objects #9 (atlas_leisure): saturated orange-pink sunset sky (drought palette: cool blue dusk, thin pale amber band); hills and a rocky islet on a flat island coast; canoes show no electric pods or solar awnings Queued: 145:atlas_leisure_p9.
- Dress for occasions, 2035 #7 (occasions): the indigo ikat cloth hangs draped and unknotted over one shoulder and reads as a rebozo (canon: knotted backstrap-woven cloth, never a draped rebozo); the caption claims it is knotted Queued: 147:occasions_p7.
- Religion and ritual calendar #1 (religion): the Castillo is crowned by a windowed multi-storey block (its summit is a small temple); the light triangles run along the top terrace instead of down the north stair balustrade toward the serpent head; tiered towers beside Chichén's sacred zone, which has none Queued: 145:religion_p1.
- Religion and ritual calendar #2 (religion): canon Ch'a Chaak uses a pole altar table with four boys at its four legs; the picture shows a solid painted block and three boys Queued: 147:religion_p2.
- Religion and ritual calendar #5 (religion): people wear embroidered and coloured dress during the Wayeb' (canon: plain undyed, unembroidered cotton for all five days); the street is busy rather than closed Queued: 147:religion_p5.
- Religion and ritual calendar #8 (religion): players kick the ball in football kit (pitz kit: black padded hip yoke, knee guard; the ball is struck with the hip) Queued: 148:religion_p8.
- Religion and ritual calendar #9 (religion): orange sun disc at the horizon (drought palette: cool blue dusk with a thin pale amber band) Queued: 145:religion_p9.
- Rural life and farming #9 (atlas_rural): orange sunset with the sun disc (drought palette); tall needle towers around a village plaza (towers only in city districts, broad flat-roofed blocks); hooded mesh cape (no hood) Queued: 145:atlas_rural_p9.
- Vehicles of 2035 #1 (vehicles): orange sunset with the sun disc (drought palette: no orange sky or sun disc); needle towers on the horizon Queued: 147:vehicles_p1.
- Vehicles of 2035 #5 (vehicles): cenote water is clear turquoise and right at the rim (2035 canon: dark water metres down inside a wide pale limestone ring) Queued: 145:vehicles_p5.
- Vehicles of 2035 #9 (vehicles): hooded crochet-look cape on the woman at right (heat cape is a flat 3 mm leno mesh, no hood); dry hills behind a Kusamil crossing Queued: 147:vehicles_p9.
- Dress through time, part 2 #7 (ward_t2): hooded cape of large crochet-like holes (heat cape: flat 3 mm leno mesh, no hood); a dark slab tablet (League devices are screenfold leaves) Queued: 147:ward_t2_p7.
- Dress through time, part 2 #8 (ward_t2): a dark slab tablet in her left hand (League devices are screenfold leaves); the 'screenfold codex' reads as a patterned case Queued: 147:ward_t2_p8.
- Dress through time, part 2 #9 (ward_t2): the cape has a hood and large crochet-like diamond holes, and the caption itself says 'hooded' (canon heat cape: flat 3 mm leno-gauze mesh, short to the hips, no hood, never crochet) Queued: 147:ward_t2_p9.
- Foreigners and outside influence #2 (var_may_var_F): in a grid of foreigners she wears the ornament sheet's stepped-triangle bands (foreigners never wear Maya bands), and neither picture nor caption says who she is; a highland reading fails ruling 4 too, since highland peoples wear their own town's garment, not Yucatec bands Queued: 147:var_may_var_F_p2.
- Foreigners and outside influence #4 (var_may_var_F): the visitor's shirt and trousers carry the ornament sheet's stepped-triangle bands (foreigners wear their own dress and patterns, never Maya bands); the head tie does not clearly read as madras Queued: 147:var_may_var_F_p4.
- Foreigners and outside influence #5 (var_may_var_F): the Chinese trader's robe and sash carry Maya stepped-triangle and lattice bands (foreigners never wear Maya bands) Queued: 147:var_may_var_F_p5.
- The Mayan language groups of the League #4 (var_may_var_B): her huipil and skirt carry the Yucatec ornament sheet's stepped triangles, lattice and turquoise bird bands (ruling 4: highland peoples wear their own garment, not Yucatec bands); no ribbon in her hair although the caption names one Queued: 149:var_may_var_B_p4.
- The Mayan language groups of the League #6 (var_may_var_B): the tunic carries the Yucatec ornament sheet's turquoise flower yoke, lattice, bird and stepped-triangle bands (ruling 4: highland and other Mayan peoples wear their own garment, never the Yucatec bands); it reads as cotton rather than wool Queued: 149:var_may_var_B_p6.


## Longhouse Confederacy: pictures that contradict the canon (caption check after reader round 1, 10 Nov 2026)
Captions now describe these pictures honestly; the pictures themselves should be remade when renders resume. 107 of the 113
cells with a clash were already queued in r145-r148; new and superseding jobs: reviews/fixjobs_r149_haud.json (8 jobs).
- Drop before submitting: r145_haud_15, r145_haud_61, r145_haud_83, r145_haud_11 (wave 6) and r147_haud_108, r147_haud_156
  (wave 8). Their scenes still carried the fault (rust-and-cream corridor trains, a one-car tram for the corridor rail,
  no livery named, a gustoweh at the Green Corn feast, a recitation seen from inside); r149_haud_01, 02, 06, 07, 03, 04
  replace them.
- Our-world landmark: State visits 1, the CN Tower and Toronto's glass skyline behind the Two Row ships (queued r145_haud_08).
- Open braced lattice lookouts on legs (city kit H4): Architecture part 2 #8, 2035 by building type #1, From above #2,
  Tourists #6 and #9, People #6, 2035 in context #2, Markets #7, Economy #6, Leaders #1, State visits #7, Governance #7,
  Defence #7 (a white concrete tower), Sport #7 (all queued).
- Cars and lorries (no private cars, no lorries): From above #3 (military-style trucks) and #5, Tourists #2 (black SUV),
  Defence #3 (box truck), Economy #6 (pickup and flatbed), Districts #1 and #6, Vehicles #4, Architecture part 2 #1
  (a 1930s private car) (all queued).
- Turtle on vehicles and vessels (pine plaque only): about twenty cells, among them Day and night #2, #7, #9; Tourists #3;
  Inside the transport #1, #4, #7, #9; Seasons #4 (field robot); Governance #7; State visits #8; Vehicles #1; the city
  anchor (all queued).
- Corridor trains and ferries off livery (forest green with an oxblood stripe; city trams may be rust and cream, indigo and
  cream or green): From above #5, Five cities #3 and #6, Infrastructure, State visits #8, Markets #8 (queued; From above #5,
  Five cities #6 and Infrastructure re-queued in r149 because their jobs named the wrong livery or none).
- Ceremony and sensitivity (adviser): Religion #8 recitation from inside, #5 gustoweh at the Green Corn feast, #2 feathered
  cap at the Maple thanks; Architecture part 2 #7 a speaker holding long bead strings at the council fire; Architecture
  part 1 #5 a belt held up between two speakers; Governance #2 reads as the raising of a chief; 2035 by building type #8 a
  walk inside the grove.
- Lacrosse shown with women or girls holding wooden sticks: Everyday #9, Day and night #5, Tourists #9, 2035 in context #1
  (queued; the gender question itself is open for advisers).
- Guests in the Confederacy's beaded border and moccasins: Guests, port workers and neighbours #1-3 (queued); Québec and
  New England spouses who read as locals: People #7 (queued).
- Fur-trimmed hoods: Seasons #1, 2035 in context #9 (queued). Slab devices: Markets #4 card readers, 2035 in context #7,
  Religion #7, Occasions #7, Occupations #1 and #4, Architecture part 2 #7 (queued).
- The city does not read at its size: the city anchor, Dusk, From above #1, #3, Tourists #6, Five cities (no city in any
  panel), Sport plate (one-storey barrel huts behind most panels); glass towers behind Rush hour (all queued).
- New in r149 only: Economy #1 turtle medallions on the bags; Occupations #9 letter-like marks on a satchel edge.
- Labels redrawn in code (no render needed): 20 panel labels on 11 masters (recap_haud.sh).


## Wave 10 (r149, 10 Nov 2026): faults found by the reader rounds and the queue check, not queued before
Registers only, no batches built: reviews/fixjobs_r149_<w>.json (Mexica 4, Inca 9, Maya 2, Haudenosaunee 8 = 23 jobs).
Each world expert checked every known picture fault against waves 6-9 (r145-r148): Mexica 141 of 144 already queued,
Maya 71 of 73, Haudenosaunee 107 of 113, Inca 47 of 58 (2 need no render).
Done on 10 Nov: these older jobs, which r149 replaces because their scene would repeat the fault, were moved to their
register's `superseded` list and removed from the built batches (no cell is queued twice):
- Mexica: r147 atlas_rural_p7.
- Inca: I6-082, I6-094, I6-084 (r145); I8-089, I8-018 (r147).
- Haudenosaunee: r145_haud_15, r145_haud_61, r145_haud_83, r145_haud_11; r147_haud_108, r147_haud_156.
Inca, at install: about 25 queued re-renders bring back a subject that the 1 Nov caption fixes had removed and carry no
`new_caption`; set their labels and texts back when each is installed (I6-001, 002, 003, 004, 008, 009, 010, 019, 022,
028, 030, 031, 034, 035, 052, 057, 058, 063, 067, 068, 089; I8-029, 044, 075). Details: reviews/fixjobs_r149_inca.json.
Haudenosaunee: the four lacrosse jobs wait for an adviser's answer on who plays (OPEN-QUESTIONS.md).

## Journey back-check, Cemanahuac (14 Nov 2026)
After Laurent caught a cable with nowhere to go and canal bridges too low for the water-buses, the QA transport checklist gained a "journey test" and the 60 Cemanahuac pictures in use were re-checked on transport only (reviews/qa_journey_mexica_0..2.json): 132 panels show transport, 29 faults in 28 cells (4 critical, 11 major, 14 minor). 27 of the 28 cells were already queued for re-render in r145-r149; one is new (vehicles panel 3: a worker on the funicular track, the line ending under the upper station floor). TO DO before those cells are rendered: the Cemanahuac expert adds the journey fault to each queued scene and registers vehicles panel 3. The other three civilisations are not yet back-checked.

## Batch mode (14 Nov 2026)
Krea runs only when Laurent asks, ten pictures a batch, in this order: city kit grids, wave 6 priority 1, wave 6, wave 7, wave 8 priority 1, the rest. Batch 1 (Cemanahuac city kit + atlas_above p1): 5 passed, 5 failed and return to the head of the queue with rewritten scenes (city_kit p3, p4, p7, p8, p9); result in reviews/batch1_r151_mexica_result.json. The register totals in this file's older sections are stale: the registers hold 1,325 jobs (wave 6 388, wave 7 62, wave 8 725, wave 9 127, wave 10 23).

## Wave 11 (r150, 14 Nov 2026): resolution only
421 pictures that are approved but exist only inside their grid (about 1,280 px wide): mexica 89, inca 144, maya 95, haud 93 (reviews/fixjobs_r150_<w>.json, built by work/resolution_queue.py). Lowest priority, after waves 6 to 10. 161 scenes are empty: the world expert writes them before a build. Each new picture goes through QA and grading like any other. Queue total: 1,746.

## Tawantinsuyu Visual edition opener (17 Nov 2026)
work/r154c_inca/jobs.json: atlas_above_p1 (register r147), try 6, the LAST try of this round, of the daylight aerial of the whole Huatanay valley (try 5, r154b, graded B: reviews/grades_r154b_inca.json; try 2, B+, stays the interim p1). One reference, LOCAL: work/qosqo_core_refs/qosqo_valley_layout_t6.png (redrawn layout: steep slopes, windowless tower massing wall to wall; the renderer uploads it). 2,993 chars. Render first in the next Inca batch; if below A-, close the round with try 2 as the interim.

## Longhouse Confederacy Visual edition opener (17 Nov 2026)
work/r153_haud/jobs.json: arch_t2_p9 (register r147), "Onondaga from the hills above the rows", full size, city kit V2 day view from the South Hill; text only, no references. Render first in the next Longhouse batch; it supersedes r145_haud_92 (removed from work/r145_haud_11).

## Batch r161, Cemanahuac (19 Nov 2026)
Five jobs (GPT Image 2.6; lake_water p1 its fifth try, the other four their first; reviews/qa_r161_mexica.json, ruling_r161_mexica.json, grades_r161_mexica.json). None reaches A-. Four beat the installed panel and are installed as interims, jobs open: arch_t1 p2 (C+, c74b0348), arch_t1 p3 (C+, c56eb0b7), atlas_health p7 (B-, aa095e35), atlas_districts p5 (C+, 0ca7cd9a). lake_water p1 (C+, b8e47fb5: both lock gate pairs open) does not beat the r160 interim (B+, 4b1233a4), which stays. All five stay at the head of reviews/render_queue.json; the expert's rewritten scenes for the next try are already in the registers (`r162_note` in reviews/fixjobs_r145/r146/r147_mexica.json). Build them with work/fixjobs_tool.py, which now writes the photographer head ("One single 16:9 photograph, no caption.") itself.

## Renders paused (22 Nov 2026)
Batch r162 (work/r162, six jobs: lake_water_p1 tries A and B with a code-drawn lock layout, atlas_districts_p5, atlas_health_p7, arch_t1_p2, arch_t1_p3) was built and checked but NOT rendered: Krea returned INSUFFICIENT_BALANCE (about 49 units left, about 127 needed per render; Enterprise plan, top-up only through the account manager). Laurent (22 Nov): image-model renders are paused until Krea access (or another generator) is restored; code-drawn maps and plates and all other work continue. The whole queue is parked, not dropped; open jobs stay open, with the experts' r162 notes in the registers. The batch is ready to submit unchanged if rendering resumes (work/r162/jobs.json, lock layout work/r162/lock_layout.png, already uploaded).

## Templo Mayor camera layouts (22 Nov 2026)
Six code-drawn layouts for the Templo Mayor family jobs, one per camera (11 of the 13 served; atlas_above_p7 and vehicles_p9 not): work/templo_mayor_refs/README.md (files, jobs, how to attach LAST, weaknesses).

## 22 Nov 2026: Longhouse opener layout
arch_t2_p9 (Onondaga from the South Hill, V2): code-drawn layout work/haud_aerial_ref/haud_v2_south_hill.png, attach LAST when renders resume; see work/haud_aerial_ref/README.md.
City layers pass (22 Nov 2026, city kit s.10): attach the layered `_v2` files (haud_v2_south_hill_v2.png, haud_drone_length_v2.png) instead of the originals, and name at most two layers in the scene (words in the README, "City layers").

## Maya six-million aerial and T'Hó platform layouts (22 Nov 2026)
Three code-drawn layouts (main aerial over Kanasín, T'Hó platform with the horizon, T'Hó platform for atlas_above_p8): work/maya_aerial_ref/README.md (files, jobs served, how to attach LAST, weaknesses).

## Qosqo valley aerial layout (22 Nov 2026)
atlas_above_p1 (register r147, try 7 when renders resume): attach work/inca_aerial_ref/qosqo_valley_aerial.png LAST (and optionally qosqo_tower_facades.png just before it), never with an earlier render; how-to and weaknesses in work/inca_aerial_ref/README.md.

arch_t2_p9 drone option (Onondaga length view, city kit V4, 22 Nov 2026): code-drawn layout work/haud_aerial_ref/haud_drone_length.png, the Visual edition opener candidate; attach LAST ("a layout of masses and heights only; paint it as a photograph"), never with an earlier render or the V2 layout; scene words in work/haud_aerial_ref/README.md.
