# Decisions log (most recent last). Binding unless Laurent changes them.

## Early October (world-building foundations)
- Four universes, one turning point each; they never coexist. 2035 is the "present" in every universe.
- Rendering model: Krea, GPT Image 2.5 (openai/gpt-image-2.5-flare), 16:9, 4K, quality max, opaque. Grids with thin white gutters.
- The country is just "China" (no dynasty names).
- Inca: "guests of the mountain" — snow peaks never touched, lesser hills carved only after an offering, cut stone returns as
  terraces; Qosqo sits in its valley; courtyard-compound (kancha) towers on sightline avenues.
- Haudenosaunee: capital is Onondaga (council fire); Tkaronto (Toronto site) is a shared treaty port.
- Haudenosaunee crossing: the real total eclipse of 8 April 2024; the traveller enters totality in our 2024 and arrives in their 2035.
- Second sign language (for the future signage kit): Mexica and Inca → Chinese; Maya → Spanish; Haudenosaunee → English.
  The local script is always larger; the second line never appears alone. (Renders are text-free; signage is composited in code.)
- Mexica inclines: temple stairs are walked; a temple-run incline runs beside them; towers carry serpent inclines that stop one
  terrace below any summit shrine. (Later: no funicular on sacred stairs; incline moved to a wooded hill in vehicles.)
- Niagara (Onguiaahra) is a shared Neutral–Haudenosaunee treaty city; Ganondagan is the Western Door; Skahnéhtati the Eastern Door.
- Zacatecco: Mexica prospectors in the 1540s, with Chinese smelting know-how (parallel: Iwami Ginzan).
- Putuqsi (Potosí): negotiated, underground mining.
- Cholula (Cholollan): a living temple; summit = small ROUND plain-stucco Ehecatl temple with conical thatch; university city.
- Seneca–Erie ruling (c. 1600–1630): Seneca west edge ≈ 77.95°W; Wenro a separate small nation plus a shared hunting ground;
  a Neutral enclave east of the Niagara; Erie as a coastal band Buffalo→Presque Isle; Whittlesey peoples marked uncertain;
  Mahican on the Hudson with the Confederacy edge at Cohoes (1661 Schenectady flats purchase from the Mohawk); Tkaronto a
  striped treaty enclave; a "2035 treaty zone" in the Ohio valley; a larger Wendat.
- Mexica map: borders on physical geography; Purépecha and Tlaxcallan as federated members; Cuba as Free Caribbean;
  Tawantinsuyu along the Andes; British North and the Atlantic Republic on physical lines; Pacific-centred, unbroken Silver Route.
- Maps are drawn IN CODE (Natural Earth + shapely + matplotlib); AI-drawn maps were rejected (D grades).

## 12 Oct — text-free method
- Renders are text-free; captions are drawn in code (caption.py). Reason: the model produced wrong Chinese/Latin/Maya text.
- Evolution rule added (see production rules). Boats and ports had looked unevolved (Laurent's note); naval and urban panels added.
- Rejected expert suggestions: a wampum LED band on a ship (breaks protocol), an Acapolco serpent breakwater (theme park).

## 13 Oct — continuity pass (Laurent: "make sure the whole simulated 2035 is in sync")
- One canonical dress code per world (people_block / occasion_block) pasted into every 2035 prompt; the everyday wardrobe
  sheet attached as image reference to every render.
- The canon wardrobe sheets themselves were corrected (Western gowns, logo cap, log canoe, braids, colonial lace and roses,
  Greek-key hems, wrong Seneca feather count).
- All four world tabs share one structure; travellers moved to their own Travellers tab (Laurent).

## 19–24 Oct — full review (Laurent asked for historians, futurists, urban planners, fashion, transport experts AND people
analysing images for artefacts: missing limbs, impossible physics, wrong design, wrong scale)
- Multidisciplinary panel per world + separate forensic image QA. Every world gets a global AND a regional map.
- Systemic fix: code-drawn ornament reference sheets attached to every render (Mexica xicalcoliuhqui with spiral hook;
  Inca separate tocapu squares; Maya stepped triangles + turquoise Maya blue; Haudenosaunee wampum belts).
- Canon corrections: Templo Mayor = one platform, TWO parallel stairs, blue Tlaloc north/left, red Huitzilopochtli south/right
  seen from the west plaza; upright ahuejote trees not willows; grackles not pigeons; maize tortillas. Maya: turquoise not
  cobalt; round Postclassic columns allowed, classical capitals and Roman arches banned; drought visible everywhere; flat
  northern horizon. Inca: matte bronze never gold; no clay tile; no round arches; no domes/pyramids/spires.
- Superseded anchors retired from the Bible.
- Maps: Inca and Maya North America colonised (only one turning point per universe), shown as 2035 successor states; all
  remaining "colonies" relabelled as successor states; China one colour (vermilion) on all maps.
- 24 Oct (Laurent followed the recommendations): Manila in the Mexica universe = **Sultanate of Maynila** (no Spanish
  Philippines without New Spain); canonical names: **New England** (Haudenosaunee universe), **Alleghania** and
  **Rupert's Land** (Inca), **Columbia** and **Upper Canada** (Maya).
- 24 Oct: **urban scale** becomes an explicit graded criterion (Laurent: cities don't feel large / urban enough).
- 24 Oct: project migrated to Claude Code to cut usage (Laurent).

## 25 Oct — Mexica r19–r25 grading (expert panel)
- Canon clarification, Templo Mayor massing: ONE stepped pyramid, a single mass, whose TWO parallel stairs climb side by side to two small shrine houses on the one summit (blue-white Tlaloc left/north, red-white Huitzilopochtli right/south); never two separate pyramids each with its own stair, never a dome. The round Ehecatl temple is a low cylinder on a round stepped base with a conical roof, smaller than either shrine, never a domed rotunda. Reason: the new cities panel 1 drew two separate pyramids and the dusk scale view a capitol-like dome. Grades: reviews/mexica_grades_r25.json.

## 25 Oct — Inca r19–r25 grading (expert panel)
- Canon clarification, coastal roofs: Rimaq uses flat roof terraces with solar shade canopies (rainless desert). The steep thatch-shaped bronze roof is highland-only. Coastal friezes are Chimu-derived clay reliefs in the wall colour, with painted tocapu only on livery. Reason: the new cities panel 3 put steep dark pyramid roofs and flag-like painted tocapu friezes on the coast, so it read as chateau or art-deco and lost the regional difference. Grades: reviews/inca_grades_r25.json.

## 25 Oct — Haudenosaunee r19–r25 grading (expert panel)
- Canon clarification, white-pine emblem: only on vehicle and vessel liveries and as one small rigid gable plaque or pictogram sign panel; never on hanging cloth banners, pennants or pole flags. Reason: scale_dusk hung about eight green and oxblood pine banners from the gables, which read as Western civic heraldry (the cities panel 4 pole panels come close). Grades: reviews/haud_grades_r25.json.

## 25 Oct — Map tasks (cartographer; Laurent approved the two tasks, names open to veto)
- Mexica world map: "Brazil and Southern Republics" split. Logic: Cortes dies 1520, no Spanish American empire; Portugal (Cabral 1500) keeps only a thin Atlantic-coast state without Spanish silver or an interior; the rest is Indigenous. Regions: **Brasil** (Portuguese-speaking Atlantic coast, same coast polygon as the Inca map), **Amazon Confederacies** (hatched, Amazon basin and Bolivian lowlands), **Muisca Union** (Colombian highlands/Caribbean plain, western Venezuela), **Carib League** (eastern Venezuela and the Guianas), **Guarani Confederation** (Paraguay, Plata basin, southern Brazilian interior, Uruguay), **Wallmapu** (Mapuche south of ~35 S, Chile and Argentina, same line as the Inca map). Tawantinsuyu unchanged. Legend gains "South American nations" and "Brasil". Source: maps/src/map1_mexica.py (backup .bak7).
- Haudenosaunee regional map: six fur-trade posts (new brown diamond marker, regional view only) and a dashed "colonial contact line" along the inland edge of the English and French coastal strips: Tadoussac, Trois-Rivieres, Montreal (French St Lawrence, Indigenous trading partners), Esopus (Hudson, outside the Confederacy, in Mahican country), Cushnoc (Kennebec, Abenaki trade), Susquehanna Flats (head of Chesapeake, Susquehannock trade). Deliberately no post at Albany/Fort Orange: Skahnehtati holds the Eastern Door. Source: map4_haudenosaunee.py + render.py (post marker, 'post' legend swatch; backups .bak7).
- Build note: maps/cache/geo.pkl was missing; rebuilt with `build_cache.py data cache/geo.pkl`. Needs shapely/matplotlib/pillow (a venv was used).
- Outputs refreshed in bible/maps/ (mexica_map, mexica_regional, haudenosaunee_map, haudenosaunee_regional .jpg). Bible not republished.

## 25 Oct — Mexica map: natural South American borders (cartographer)
- Guarani/Amazon border was a straight line at 16.5 S. Now a hand-built watershed polyline (Paraguay-Parana vs Amazon basin): Chiquitania foothills (66W,19S), north rim of the Pantanal, Cuiaba rim, Serra dos Parecis / Mato Grosso plateau edge, Araguaia-Parana divide in Goias, to the Brasil coast polygon at ~16 S. Muisca/Carib/Amazon: the old box edges (72W, 3N, 67.5W) replaced by Andean foothills, Guaviare, Orinoco (Puerto Carreno bend, Apure confluence) and the edge of the Guarico llanos. No Natural Earth elevation data in maps/data, so waypoints are hand-built. Left as is: the Wallmapu line near 35 S (already hand-drawn, shared with the Inca map) and the Brasil inland edge (shared coast polygon in common.py). Source: map1_mexica.py (backup .bak8). QC 0 problems; bible/maps/mexica_map.jpg and mexica_regional.jpg refreshed. Bible not republished.
