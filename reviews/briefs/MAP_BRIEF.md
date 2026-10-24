# Four Suns — cartography and alt-history geopolitics panel

Working dir: /tmp/claude-0/-home-claude/e3ced52e-f5fd-53f2-bbe0-a6c86f31de92/scratchpad

Four Suns: four PARALLEL universes in 2035, each with ONE turning point where ONE Indigenous civilisation was never conquered.
They do not coexist: each universe has its own world map. Turning points (from bible/build.py):
- Mexica (Cemanahuac): 1520, Cortés dies at Otumba and smallpox arrives late.
- Inca (Tawantinsuyu): 1532, Atahualpa refuses to meet Pizarro at Cajamarca.
- Maya League: see bible/build.py dict id="maya" (turn field).
- Haudenosaunee: the epidemics of the 1600s never come; colonies stay coastal.
Agreed decisions to respect: China is just "China" and a major partner of Mexica and Inca; the Mexica map is Pacific-centred with a
Silver Route, Purépecha and Tlaxcallan federated, Cuba as Free Caribbean, Tawantinsuyu along the Andes, British North and the Atlantic
Republic on physical lines; Haudenosaunee map has the Seneca–Erie ruling, Wenro, a Neutral enclave, Erie coastal band, Mahican on the
Hudson with the Confederacy edge at Cohoes, Tkaronto as a treaty enclave, a 2035 treaty zone in the Ohio valley, larger Wendat.
Pending polish: Haudenosaunee colonies relabelled as successor states (by 2035 colonies would mostly be independent states); add the Petun.
Second sign languages: Mexica and Inca Chinese, Maya Spanish, Haudenosaunee English.

Existing maps are drawn IN CODE (Natural Earth + shapely + matplotlib): `maps/src/` (common.py, mapkit.py, render.py,
map1_mexica.py, map2_inca.py, map3_maya.py, map4_haudenosaunee.py), data in `maps/data/`, outputs in `maps/out/`
(<world>_map.png = global, <world>_map_americas.png, <world>_map_detail_*.png). Re-render: `python3 -I maps/src/mapN_*.py`.
Back up any source file into maps/backup/ before editing.

## Task 1 — Review (as a panel: alt-history historian, geopolitical futurist, cartographer)
For each universe, read every map image and the source. Judge: is the WHOLE world consistent with that ONE turning point and 500
years of butterfly effects? (Example to check: the Inca global map shows all of North America as "Indigenous nations" although in
that universe only Pizarro failed; would England/France/Spain still colonise North America? Are 1500s-style "colonies" still shown in
2035 where they would have become independent states?) Check names, borders, labels, legend, typography, overlaps, and consistency
of style across the four worlds.

## Task 2 — Make the set consistent
Every world must end up with the SAME set: (a) a GLOBAL map of that universe in 2035, (b) a REGIONAL map of the civilisation's
homeland and neighbours at legible scale (cities named in the Bible, main 2035 corridors: rail, sea routes, ports), consistent style.
Build the missing regional maps (Mexica: central Mexico / Cemanahuac and neighbours; Inca: the Andes from Kitu to the south, with
Qosqo, Kitu, Rimaq, Chukiwitu, Putuqsi). City names to use are in bible/build.py life captions. Apply the pending Haudenosaunee polish.
Fix clear errors (labels, overlaps, legend). For GLOBAL LOGIC changes that alter world-building (who holds North America in the Inca
universe, etc.), do NOT change the maps: write a recommendation with the reasoning so the director can decide.

## Deliverable
- Updated/new PNGs in maps/out (keep file naming: <world>_map.png global, <world>_map_regional.png regional).
  Also write 2400px JPEG copies to bible/maps/<world>_map.jpg and bible/maps/<world>_regional.jpg (quality 88).
- `review2/maps_review.json`: {"<world>": {"grade","issues":[...],"fixed":[...],"recommendations":[{"change","reasoning","impact"}]}}
Return a summary under 200 words: what you built, what you fixed, and the global-logic recommendations needing a decision.
