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

## 25 Oct — Inca script and signage board (expert panel: Andean recording-systems historian, wayfinding designer, futurist, fashion/production designer)
- Decision: Tawantinsuyu writes with tocapu as a closed **ideogram** set (24 signs, one square = one word) and the **quipu** as its number/ledger system. Not an alphabet: tocapu scholarship (Dumbarton Oaks royal unku, ~300 nearly all different cells) supports identity/place/office signs, and no phonetic reading has been demonstrated. Quipu rules follow Locke 1912 (decimal knots; single, long, figure-eight), Ascher and Ascher (colour categories, top cords as sums), Urton (recto/verso binary, extended in 2035 to intake vs allotment), Garcilaso (yellow = gold, red = soldiers).
- Signs: 12 reuse ornament_ref cells, 12 are 2035 coinages in the same woven grammar; the four suyu cells double as transit line colours; PURIY is the only rotating sign; MIKHUY/UNU are mirrored so no pair differs by colour alone; health is never a cross.
- Grammar: ornament bands 6-8 different cells (dress, livery, architecture); message bands 1-4 cells (signs, screens, packs) read WHAT, WHERE, WHICH WAY + knot numeral. Knot numerals are the only in-world numerals (knots grouped in fives on screens, zero = open ring). Chinese second line smaller (max 40% of cell height), never alone, hubs and export packs only; example on the board only.
- Great Quipu interface defined: glowing pendants by category, live top-cord sums; brown "inside the mountain" cords dashed and unknotted (consent withheld) = the episode's tension.
- Renders stay text-free; exact signs only by code compositing from canon/inca/glyphs/. Files: canon/inca/script_board.png, canon/inca/script_spec.json, canon/inca/glyphs/ (24 signs + knot numerals + knot types), scripts/script_boards/inca.py. Canon: docs/canon/inca.md "Script and signage"; spec.json canon_changes. Bible not touched.

## 25 Oct — Mexica script and signage board v1 (expert panel: Nahua writing historian, wayfinding designer, futurist, production designer)
- Cross-world must-have 1 built in code for Mexica: `canon/mexica/script_board.png`, `script_spec.json` (70 signs, usage rules, rules for code-added signs), `glyphs/` (colour + mono PNGs); builder `scripts/script_boards/mexica.py` with a reusable kit (`glyphkit.py`) for the other three worlds.
- Decisions: the 2035 script is tlahcuilolli (logograms + rebus syllables, Codex Mendoza place-name forms, 20 day signs). Numerals are dot / flag 20 / feather 400 / pouch 8000, no bars: the roadmap's "dots and bars" was a Maya/Zapotec error and is corrected. Direction = footprint trails (codex journey sign), never arrows. Ollin = the earthquake sign (the Fifth Sun ends on 4 Ollin). Transit lines = colour + day sign + dot count, frame by mode. Warning frame = stepped talud triangle; prohibition = obsidian-blade slash, keeping the ISO logic for visitors. No cross on clinics (herb sign). Screens are "mirrors" (tezcatl). Chinese only as a smaller second line under glyphs, verified phrases only (大神庙站, 出口, 地震预警).
- Calendar facts used: 2035 = year 10 Acatl, 2027 = 2 Acatl (New Fire), 19 Sep 2035 = 4 Mazatl (Caso correlation, 13 Aug 1521 Julian = 1 Coatl).
- NO TEXT RULE unchanged: renders still show plain panels; legible signs are composited in code. Bible not touched.

## 25 Oct — Maya script and signage board (expert panel: epigrapher, wayfinding designer, futurist, production designer)
- Built in code, not rendered: canon/maya/script_board.png (3840x2160), canon/maya/script_spec.json (100 signs + 15 composed words, usage, colour and caption rules), canon/maya/glyphs/ (135 transparent PNGs), builder scripts/script_boards/maya.py. Canon section "Script and signage" added to docs/canon/maya.md; canon_changes line added to spec.json.
- System: ts'íib stays logosyllabic (about 400 logograms + about 90 CV syllables), because the libraries and scribal schools never broke. Kept from the real script: block grammar (main sign + affixes, left before right, top before bottom), doubling dots, phonetic complements, synharmony, paired-column reading (A1 B1 A2 B2). Added for 2035: single-line "line mode" for screens and signs. Only 9 syllables are drawn; the rest wait for a font brief so nobody invents shapes.
- Numerals: bar-and-dot, shell zero, base 20 stacked bottom-up with at least half a numeral between places (so 2 over 5 never reads as 7); vertical bars when the numeral is left of a sign. Calendar: 20 Tzolk'in signs in red cartouches on pedestals, 18 Haab' months + Wayeb' in indigo frames (Wayeb' red). The crossing date, 20 Mar 2035 = 13.1.2.10.4 3 K'an 17 Kumk'u (GMT 584283).
- Design calls made on sight: K'an is an outlined cross with seed dots (a plain cross read as first aid on the phone, four blocks as an app icon); Ik' is a negative T with breath dots, and the syllable u is a knobbed bar (both had read as Latin letters); Chuwen lost its smile arc (it read as an emoji). Affixes are drawn square and then squeezed into their slot, never more than 2:1.
- Emblem glyphs (K'UH + AJAW + place sign) are the city badges and operator emblems; the League seal is the Pop mat. Currency: kakaw bean mark, pati (cotton mantle) = 400 kakaw. Library shelf mark = Long Count k'atun (collapse chronicles at 10.0, AD 830). Water-ledger dashboards pair today's k'atun with the 9th-century drought, which puts the episode's tension on screen.
- Spanish is the only second language: a smaller line under the glyph line (at most 55% of glyph height), never alone, never above, never on money. Renders keep blank sign panels; glyphs are composited in code. Not yet checked by real Maya-speaking advisers (planned project-wide).

## 25 Oct — Haudenosaunee script and signage board (expert panel: historian of wampum and clan systems, wayfinding designer, futurist, production designer)
- Decision: no phonetic script and no invented syllabary (none existed; a fabricated one would read as costume; the roadmap's "syllabary sample" is dropped). The Confederacy signs with **wampum pictograms**: 24 signs on a 13x13 bead cell, one cell = one word, strung into message belts of 1-4 cells read WHAT · WHERE · WHICH WAY + numeral. Three polarities carry meaning: white on purple (default), purple on white (care and peace), white on red (hazard; red paint once marked urgent news). Sign names are English production labels; spoken names are left to a language consultant.
- Directions follow the longhouse metaphor: EASTERN DOOR (Mohawk keep it) = eastbound / Skahnéhtati, WESTERN DOOR (Seneca) = westbound / Ganondagan, COUNCIL FIRE = Onondaga. GO is the only rotating sign; the paired doors are mirrored so they differ by shape.
- **Clan symbols** (the canon nine) are a second register: smooth silhouettes on rigid plaques, after painted clan emblems on longhouse ends and pictographic treaty signatures. They name WHO (clan houses, women-led cooperative maker marks, signatures, seating, device profile), never a direction. Per-nation clan lists shown are best-attested historic lists (Mohawk and Oneida 3; Onondaga 9; Cayuga 5; Seneca 8) and must be confirmed with Haudenosaunee advisers.
- **Bead-string numerals** (1-4 tubes, 5 a diamond, 0 an open ring) are the only in-world numerals; the English line carries words only.
- Sacred care: the Hiawatha and Two Row belts stay ornament bands exactly as canon; their meanings are not restated or extended. Not depicted: medicine (False Face) masks, condolence strings, the Circle Wampum, new meanings for any real belt. Every other belt is a labelled 2035 invention. White pine allowed on rigid sign panels (W01 CONFEDERACY, W22 GROVE) under the 25 Oct pine rule. LEARNING, HOME, EXCHANGE and the pine were redrawn during the build because early versions read as a Latin "Y", an "=" sign or a CJK-like character.
- Seventh-generation review made visible: a digital wampum wall with a seven-segment review belt (white clear, hollow concern, empty not yet woven) and the matter's path across the fire (Elder Brothers, Younger Brothers, back, then the firekeepers). Reviewed AI carries the SEVEN GENERATIONS mark.
- Files: canon/haudenosaunee/script_board.png, canon/haudenosaunee/script_spec.json, canon/haudenosaunee/glyphs/ (24 signs, 9 clan plaques + silhouettes, numerals 0-9 light/dark, white-pine livery emblem), scripts/script_boards/haudenosaunee.py. Canon: docs/canon/haudenosaunee.md "Script and signage"; spec.json canon_changes. Bible not touched; nothing rendered.
