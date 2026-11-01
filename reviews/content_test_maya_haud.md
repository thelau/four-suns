# Content test: the Maya League and the Longhouse Confederacy (1 Nov 2026)

Three testers read both civilisations on the local site (index, all 27 topics, glossary, plate pages), the source files in `content/`, the atlas data (`site/dist.nosync/api/v1/geo/<wid>/atlas.json`, `world_states.json`) and the canon. Previous reviews (`outside_eyes.md`, `coverage_audit.md`, `content/EDITING.md`) were read first; items already on their lists are only repeated when still open. Sample checked image by image: 12 plates per civilisation (Maya: food, five cities, seasons, people, religion, governance, leaders, economy, screens in public, interiors, leisure, defence, plus the fact board; Haudenosaunee: five cities, seasons, people, food, religion, governance, leaders, economy, day and night, tourists, markets, on board).

Ready-to-apply text fixes: `reviews/content_patches_maya_haud.json` (41 patches, every `old` string checked to occur exactly once).

## 1. Scores

### The Maya League

| Tester | Score | One line |
|---|---|---|
| General reader | 6/10 | Vivid and rich, but dense: dozens of Yucatec and in-world terms (halach winik, batab, holpop, nakom, pati, k'aal, ha', Holkan, jar-sitters, Columbia) appear before or without any explanation, and the glossary has only 7 Maya terms. |
| Editor and fact-checker | 6/10 | The numbers are remarkably tight (populations, seats, GDP, lens arithmetic, every calendar date), but grades and "to be remade" bookkeeping sit on every plate, two texts name other Four Suns worlds, and a few hard contradictions remain (K'iche' share, "no parties" against the k'atun party). |
| Mayanist | 7/10 | Excellent attested scaffolding (Landa, Chumayel, caputzihil, hetzmek, k'altun, nakom elected for three years, GMT-correct Long Count). Weak spots: the highlands after 1524 (Santiago de Guatemala, converts), the Chontalpa lies mostly west of the Grijalva, the Mam are on the wrong border, and the k'atun-seat note reads as an unfinished check. |

### The Longhouse Confederacy

| Tester | Score | One line |
|---|---|---|
| General reader | 7/10 | The clearest of the two: the family chapter, the doors and the review make sense quickly. Still hard going in places (Tadodaho, Kaswentha, Dish with One Spoon, Covenant Chain, carrying place, Southern Sea Republic, Atlantic Concord) with a 14-term glossary. |
| Editor and fact-checker | 6/10 | Factbook arithmetic all checks out (10.0 M, 41,400 + 58,600, T 26 B exports, 45.5 % urban), but three versions of the street crowd mix, the superseded "slender lookout", livery colours that disagree with the pictures, and production notes ("atlas day", "illustrations", "dates not fixed", grades) remain. |
| Historian working with Haudenosaunee communities | 7/10 | The text is careful and explicit about what is never described (masks, condolence, naming, antlers, real belts) and labels its inventions. Points to fix: the "no Handsome Lake reform" phrasing, women playing with wooden sticks in a plate, gustoweh at the Green Corn feast against canon, a depicted Great Law recitation, and adoption presented without its attested history. |

## 2. Top issues by severity

Counts: **3 critical, 15 major** (both civilisations together), plus the minor list.

### Critical

1. **Production bookkeeping is the reader's page (both).** Topic 27 "Expert grades and canon notes" lists "panels to be remade before A+", "believability 5.4/10 (an earlier review had given 7.6)", "123 images, 13 with serious faults, are being remade", "Kit status: To do: World bible", "Still missing". Every topic page prints a grade badge under each plate ("B+", "pending", "World map to redraw"); every plate page shows "Expert grade ... 9 panels to be remade", "Made with GPT Image via Krea" (model name), "Master 3840 x 2160 px", "Panel names from figure index". Grade notes name brands and our-world things ("New-Balance-like N patch", "US-bunting read", "powwow drum", "Mexica huehuetl read"). Site-level fix: hide grades, review notes, kit, "missing" and the credits model line from the reader edition (keep them in the API or an internal page); rename topic 27 to "Canon notes".
2. **Texts that name the other Four Suns worlds.** Maya timeline ("There is no Mexica empire in this universe: Cortés lived ..."; note 3 "There are no Mexica in this universe"), Maya story engine §7 "Cross-world pressure" ("no Mexica empire ..., no Tawantinsuyu, no Longhouse Confederacy"), Haudenosaunee factbook §8 ("The worlds of the other three suns do not exist here"), Haudenosaunee story §7 ("The other three Four Suns worlds ..."). The general glossary, shown on each world's glossary page, uses Mexica examples ("in our history Cortés survives", "Cortés dying at Otumba", "calpolli land ... cable cars") and lists Cemanahuac, Tawantinsuyu and the other universes as entries. Patched except the universe entries (a site decision: move them to the general glossary page only).
3. **File paths drawn into the fact boards.** Maya fact board footer: "Figures are canon estimates (see docs/canon/maya.md and canon/maya/atlas_factboard.md)"; Haudenosaunee: "Figures: canon/haudenosaunee/atlas_factboard.md". Code-drawn, so a cheap redraw (image note 1).

### Major

Maya
4. **K'iche' share contradiction.** "One woman in five is highland K'iche'" (dress code, Everyday dress panel 8) against K'iche' 13 % of capital homes (factbook, fact board, plate 16 panel 1, timeline). Canon's own frequency caps put about a quarter of a crowd in non-Yucatec regional dress. Patched to "one woman in five wears highland or other regional dress, most often K'iche'".
5. **"No parties as such" against "the K'atun party"** (factbook §4 against factbook §9, story engine §4, dress plates 19 and 21). Patched: the K'atun current is "popularly called the k'atun party".
6. **Mam on the wrong border.** "Mam families live on both sides of the League's southern border" (plate 16 panel 5; canon gazetteer: "Mam and Ixil kin" across the Isthmian Union border). The Mam live in western Guatemala and Chiapas, i.e. across the border with Mexico; the Ixil are in central Guatemala, nowhere near Honduras. Patched in the caption; the canon line needs the same fix.
7. **K'atun seat written as an open production check** ("[INVENTED, provisional] ... neither claim has been checked. Chichén stands until an epigrapher has checked the wheel"). The story engine already turns the Kob'a reading into an in-world dispute (seed 3, "The unsaid"). Patched.
8. **Chontalpa geography (Mayanist).** The League holds "only Tabasco east of the Grijalva" yet its cacao kingdom is called Chontalpa. In our world the Chontalpa cacao country (Comalcalco, Cunduacán, Cárdenas) lies west of the Grijalva, in what the text gives to Mexico. Needs a ruling: rename the kingdom (Acalan or Centla), move the border to the Mezcalapa/Río Seco channel of 1546 (the river changed course in 1675), or say Mexico holds the cacao heartland.
9. **The highlands after 1524 are unexplained (Mayanist).** Q'umarkaj and Iximche' fell in 1524; Santiago de Guatemala, the Audiencia (1543) and 25-30 years of Dominican and Franciscan conversion existed before the 1550s revolts. "No cross, saint or candle enters Maya religion" and Verapaz "joins without war" (it was a Dominican mission) need a sentence on what happened to the Spanish capital, settlers and highland Christians.
10. **Glossary far too thin for the vocabulary** (7 Maya terms). Undefined or defined only in passing: halach winik, batab, holpop, multepal, nakom, Holkan, Ak'ab' House, h-men, aj k'iin, ajq'ij, pati, kakaw, pik, k'aal, ha', chultun, pib, saka', balche', ipil, corte, tzute, Ch'a Chaak, hetzmek, caputzihil, Hanal Pixán, pitz, bul, screenfold/leaf, pop-mat, heat leaf, jar-sitters, three-hands rule, Columbia (readers will read it as a typo for Colombia; the explanation exists only in `world_states.json`), Isthmian Union, "the big four", "Basin Council".
11. **World map caption against the atlas**: "174 states" (plate 3) vs 182 states in `atlas.json`. The map is marked "to redraw"; the caption should change with it.

Haudenosaunee
12. **Three versions of the street crowd.** Dress code: 20/28/22/10/8/6/6 % (sums to 100) yet the same paragraph and the topic lead also say "about a third wear plain coast-made basics"; society: "about half local, a third hybrid and the rest plainly foreign"; canon table: 55/30/15. Needs one ruling (canon itself carries both); not patched.
13. **The tower.** Timeline 2030 "one slender timber lookout" and architecture plate T2 panel 8 "a slender timber lookout rises among pines" against the key facts and canon city kit: one closed, shingle-clad square tower, 70 m, on the Lake End quay. Timeline patched; picture in image notes.
14. **Livery.** Transport key facts and canon: forest green with an oxblood stripe on all rolling stock. Captions describe "rust-and-cream" trams and trains (city plate panels 4, 5; day and night 9) and "indigo" trams (five cities 1; day and night 7), because the pictures show them. Image notes; captions are honest to the pictures.
15. **Handsome Lake phrasing (specialist).** Rural lead: "no Handsome Lake reform shifted farming to them". The Gaiwiio is the heart of today's Longhouse religion; casting it as the thing that took the fields from women reads as a judgement the timeline promises never to make. Patched to neutral wording. The factbook's bare "no 1799 visions" in History hooks deserves the same care.
16. **Sacred and gendered matters in the pictures (specialist).** Tourists panel 9 shows the red side as women playing with wooden sticks (traditionalist communities hold the wooden stick for men; the caption says "young men"); the Green Corn feast (religion panel 5) shows feathered caps although canon bars gustoweh and feathers in these grids; religion panel 8 depicts the interior of a Great Law recitation (public in life, but the text says recitations are never broadcast). Ask advisers; image notes.
17. **Glossary too thin** (14 terms). Missing: Tadodaho, Elder and Younger Brothers, Dish with One Spoon, Covenant Chain, Thanksgiving Address, Three Sisters, carrying place, the four city names (Skahnéhtati, Tkaronto, Onguiaahra, Ganondagan), hearth hall, clan house, Mothers' Table, peacemaker court, palm-stone, scroll-panel, guest slab, vouch slat, New England (as a state), Québec, Southern Sea Republic, Atlantic Concord, Indian Ocean League, Treaty Zone, Wendat, "Whittlesey".
18. **Film language in a heading (both).** The city topic has a group called "Scale shots". Not patched because the name is a key in `content/site.json` and in the three scale figures of every world (Mexica and Inca too): rename all at once, e.g. "The city at scale".

### Minor

- Spellings: Tzotzil/Tzeltal (dress plate 16) vs Tsotsil/Tseltal (factbook, fact board); Itza vs Itza'; balché and balche' in one caption (leisure 6); "seven-generation" and "land and weather model" (AI plate 8, patched).
- Maya: "Seldon-style model" (story §2, patched); "the big four" in land power (factbook §7) undefined; "Basin Council" (story flashpoint 1) undefined; "Visitors come only from this world's map" (patched); "The two plates" heading while the chapter has three (patched); "the boom is attested elsewhere" for henequen, which boomed in Yucatán (patched); "dated provisionally" (patched); the fact board gives "tower 100 m" against the 83 m cap (25 storeys) and 85 m in the atlas; "Regional dress is reworked in League motifs, never copied from one village" while the Mam, Kaqchikel, Ixil and Tzotzil panels show recognisable single-town traje (Todos Santos, Sololá, Nebaj, Chamula); Tzotzil and Tzeltal heartlands are highland Chiapas, which the map leaves in Mexico; twill is Columbian in the society text but "Mexican twill" on plate 20 panel 8.
- Haudenosaunee: "provisional", "dates not fixed", "atlas day", "city atlas illustrations", "geopolitics illustrations", "that review is still needed" (all patched); "Wampum (bead pictograms)" in the infobox presents an invented script as fact (patched to label it); floral beadwork dated "from the 1650s" in the timeline against the 1800s in the dress plate (patched); gustoweh "on public council business only" against "and occasions" (patched); transport modal shares add to 94 % (walk 31, tram 28, bike 19, rail 9, vans 7: ferry and winter shuttle missing); "Nothing becomes a uniform" against the ferry and tram crews' "navy quilted wrap jacket of the service"; "nobody wears headwear" on a night out against the everyday beaded knit caps; "Lake End" used in the defence plate before it is introduced; "1941-45 neutrality, ironwork for both sides' arsenals" with no word on which war exists in this world; the atlas note for the Whittlesey says the name is "a production label and is never on screen" while the factbook, timeline and story print it, and the Southern Sea Republic note says "The China-successor of canon" (both in `canon/haudenosaunee/world_states.json`, served by the API).
- Both: "14 %" and "14%" spacing mixed; "Yucatec Maya forms are provisional until reviewed" and "Onondaga and Mohawk forms are provisional" are honest but repeated in every long text; one consolidated note per world would read better.

## 3. Contradictions

| Fact | Value A @ place | Value B @ place | Right per canon |
|---|---|---|---|
| K'iche' share of the capital | "One woman in five is highland K'iche'" @ dress code (world.json), Everyday dress panel 8 | K'iche' 13 % of capital homes @ factbook §3, fact board, plate 16 panel 1, timeline | Canon has both; its frequency caps (25 % non-Yucatec regional dress = 13 % K'iche' + 15 % other Mayan) support B. Patched A. |
| Parties | "No parties as such, but four standing currents" @ factbook §4 | "the K'atun party" @ factbook §9, story §4, dress plates 19 and 21 | Canon: "k'atun party" in quotes, a colloquial name. Patched as such. |
| Mam kin across which border | "League's southern border" @ plate 16 panel 5; canon gazetteer (Isthmian Union) | Q'umarkaj kingdom includes the Mam highlands, which border Chiapas @ canon kingdom list | Attested geography: the border with Mexico. Patched caption; canon needs fixing. |
| Number of states on the world map | 174 @ world map caption | 182 @ atlas.json counts | Atlas (new gazetteer); map is "to redraw". |
| League area | about 311,000 km² @ infobox, factbook | 313,419 km² @ atlas.json focus | 311,000 (canon, rounded); atlas geometry is within 1 %. |
| Tallest tower | 10-25 storeys, 33-83 m @ architecture key facts | "tower 100 m" @ fact board elevation panel; 85 m @ atlas.json | 83 m (canon city kit). |
| K'atun 13 Ajaw seat | Chichén "provisional until an epigrapher has checked" @ timeline | Chichén by a political trade; the Kob'a doubt is an in-world dispute @ story seed 3 and "The unsaid" | Chichén, invented; patched A toward B. |
| Borrowed twill | Columbian indigo twill @ society, dress code | "Mexican twill and leather" @ plate 20 panel 8 | Canon: Columbian twill. |
| Water accord renewal | each tun @ factbook §4 | "In the drought ... renewed every tun" @ governance panel 6 | Each tun (factbook). |
| Street crowd (Haud.) | 20/28/22/10/8/6/6 % @ dress code | "a third plain coast-made basics" @ same paragraph and dress lead; "half local, a third hybrid, rest foreign" @ society | Canon carries both the percentages and "about a third"; table 55/30/15. Needs a ruling. |
| The tower (Haud.) | "one slender timber lookout" @ timeline 2030; "rises among pines" @ architecture T2 panel 8 | closed, square, shingle-clad, 70 m, Lake End quay @ architecture key facts | Canon city kit H4 (B). Timeline patched. |
| Rolling-stock livery (Haud.) | forest green with oxblood stripe @ transport key facts | rust-and-cream and indigo trams and trains @ city, cities, day-and-night captions | Canon: forest green and oxblood; pictures are wrong. |
| Gustoweh | "on public council business only" @ timeline | "council business and occasions" @ glossary, occasions plate | Canon: public business or occasion dress. Patched A. |
| Floral beadwork | "from the 1650s" @ timeline cross-cutting facts | "spread ... in the 1800s" @ dress timeline 1 panel 7 | Attested: 1800s. Patched A. |
| Trips by mode (Haud.) | 31 + 28 + 19 + 9 + 7 = 94 % @ transport key facts | 100 % expected | Missing 6 % (ferries, winter shuttles); canon to state. |
| Screens in bedrooms (Haud.) | "bedrooms have none" @ devices plate 2 | teen with palm-stone on her sleeping alcove @ interiors 5 | Canon digital.md: no screens in bedrooms (known, still open). |
| Whittlesey name | "never on screen" @ world_states.json note | printed in factbook §8, timeline, story §7 | Needs a ruling; the reader text already flags it as an outside label. |

## 4. Coverage gaps (priority order)

Items already in `coverage_audit.md` are marked (CA); new specialist items are unmarked. The family chapters written since the audit close most of the CA family gaps in both worlds.

### Maya League
1. Glossary of about 40 terms with a pronunciation key (glottal stop, x = sh, ' marks) (CA, still open).
2. The highlands 1524-1560s: Santiago de Guatemala, the Audiencia, converts, Spanish settlers and what the League did with them; Christianity's status in Verapaz and the highlands.
3. Gods and cosmology in public terms: Chaak, Itzamna, Ix Chel, K'uk'ulkan, the four directions and colours, the Popol Wuj (never mentioned, though K'iche' is 13 % of the capital) and the priesthood (aj k'iin, h-men, ajq'ij) as institutions (CA).
4. The library's holdings: what the unburned books are (the four surviving screenfolds of our world, the Chilam Balam, the Ritual of the Bacabs, Rabinal Achí), and how ts'íib is taught and standardised; a public reading culture (CA in part).
5. The ten kingdoms one paragraph each, including the Chontalpa ruling and Belize's history (no British Honduras) (CA).
6. The wider world: why Columbia, New Granada, the Isthmian Union, Upper Canada; the gazetteer's butterfly chains (CA).
7. Historical figures 1546-2035 with dates and tags (CA).
8. Justice beyond water offences: violent crime, prison or none (CA).
9. Arts, theatre, film, music (marimba origins via Guatemala and Chiapas as well as the Caribbean) (CA).
10. Ecology and wildlife (CA); domestic animals after contact (pigs are in the pib, so they exist).
11. Language policy: the status of Spanish speakers, schooling for K'iche' and Q'eqchi' children, the Yucatec standard.

### Longhouse Confederacy
1. Glossary with pronunciation; place names with meanings (CA, still open).
2. The Great Law story at public level (Peacemaker, Hiawatha, Jigonhsasee, the Tadodaho, the Tree of Peace), decided with advisers (CA).
3. Beliefs in public terms: the order of the Thanksgiving Address; whether Sky Woman is told; what the Longhouse way is without the Gaiwiio, written without judgement (CA in part).
4. Adoption's attested roots (requickening and mourning-war captives) labelled honestly, since the site presents adoption only as a welcome.
5. The wider world: interior nations, the Southern Sea Republic, Atlantic Concord, Indian Ocean League; which world wars happened (CA).
6. Oral literature, press and film without a phonetic script (CA).
7. Visual arts and crafts (CA).
8. Historical figures 1633-2035 (CA).
9. Water, sewers and waste (CA).
10. Lacrosse rules by gender and the wooden-stick tradition; the attested Iroquois Nationals and Haudenosaunee passport as real-world anchors for "the Confederacy abroad".
11. Self-names of neighbours (the "Whittlesey"), left to consultants but flagged as open.

## 5. Image notes (fixes on hold)

Maya
1. Fact board: footer prints repository paths (docs/canon/maya.md, canon/maya/atlas_factboard.md); elevation panel says "tower 100 m" (canon cap 83 m). Haudenosaunee fact board footer prints canon/haudenosaunee/atlas_factboard.md.
2. Spiky tiered "pagoda" towers isolated on empty plains recur in food 2, 3, 5, 6; five cities 1-3; governance 1, 6, 8, 9; leaders 1-6; religion 1, 5, 6, 9; screens 2 (refinery-like stacks); known scale and tower-kit defect.
3. Religion 1: skyscraper towers directly behind Chichén's Castillo; the light triangles are not visible. Religion 9: the home-altar funeral is on an outdoor roof at sunset with a sun disc (canon: east-wall altar in the flat, dusk-grade ban).
4. Food 1: hooded crochet heat cape (known). Food 2: Western backpack on the customer.
5. Economy 3: a white car-like vehicle on the salt pans (no private cars). Economy 6: orange sun disc.
6. Screens 9 (bus cab): stepped pyramids and mountains on the horizon of a flat plain. Interiors 9: a stepped pyramid behind the market hall (second sacred zone read).
7. Leisure 4: upright skin drum on a stand (huehuetl read, also in the grade notes). Leisure 1 and religion 8: feet, jerseys, no hip yokes (known).
8. Technology 8 caption says "her phone": the device shown is a slab phone; canon device is the screenfold.
9. People 9: most "Columbian and Brazilian visitors" wear Maya ipils and headbands (known; rule: no foreigner wears Maya bands).
10. Screens 1: the platform wall shows a painted rail car (caption patched from "tram" to "train").

Haudenosaunee
11. Five cities 4 and 6: turtle plaque on a tram body (canon: pine plaque only on vehicles, turtle never on vehicles); 4 is a wooden heritage clerestory streetcar (banned as post-divergence import); 1: indigo tram and brick-looking flat-roofed blocks behind; 5: a man in a military-style jacket.
12. Seasons 1: fur-trimmed parka hood (canon: parkas without fur).
13. People 6, governance 7, markets 7, economy 6, tourists 6 and 9, leaders 1: open, braced lattice lookouts on legs (canon: one closed shingle-clad tower, at most 2 of 9 panels).
14. Economy 6: a pickup truck and a lorry at the toll (no private cars, no lorries). Tourists 2: a black SUV with a turtle plaque at the council ground.
15. Markets 4: rectangular card-payment terminals on the counter (canon: two devices side by side). Markets 9: several towers and snowy mountains behind the winter market.
16. Economy 1: turtle medallions on the bags (canon: no turtle medallion on any garment or bag).
17. Food 7: a man in hard hat and harness walking the market (work gear on site only).
18. Governance 4: the standing young man and another figure read as soldiers in olive uniform and cap; governance 7: painted floral livery and a turtle plaque on the barge hull.
19. Religion 5: feathered caps at the Green Corn feast (canon: no gustoweh or feathers in these grids); religion 8: interior of a Great Law recitation (adviser check).
20. Tourists 9: the red team reads as women playing with wooden sticks while the caption says "young men" (sensitive; adviser check).
21. Day and night 7 and 9: indigo and rust-and-cream trams; flat-roofed high blocks and domed cylinders in the background; day and night 8: large log drum (known powwow-drum read). Leaders 9: runners without the white sash with purple diamonds.

Captions in the sample otherwise match their pictures; the only new caption/picture mismatches found are the Screens 1 vehicle (patched), Technology 8's phone and Tourists 9's players. Two suspected mismatches (Maya seasons 7 rain; leaders 3 and 6) were checked at 2880 px and are correct.

## 6. What works well

- **Numbers that add up.** Maya: kingdom populations sum to 38.0 M and council seats to 90; GDP, per-head and capital shares, the lens (recharge, draw, deficit, 16-month margin, Ghyben-Herzberg 40:1) and the tariff all reconcile; the fact board's district populations sum to 6.00 M and its land use to 2,600 km². Haudenosaunee: 7.6 + 1.1 + 1.3 = 10.0 M, 45.5 % in the five cities, exports T 26 B = 5.4 %, forces 41,400 + 58,600 = 100,000, partner and language shares all sum to 100.
- **The Maya calendar is exact.** Every date checked against the GMT 584283 correlation is right: 13.1.0.0.0 on 7 Sep 2032, 13.2.0.0.0 13 Ajaw on 25 May 2052, 0 Pop = 11 Eb' on 28 Mar 2035, Wayeb' 23-27 Mar, equinox 13.1.2.10.4 3 K'an 17 Kumk'u, 16 May 8 Imix 9 Sip, 1 July 2 Manik' 15 Sek, tun ending 23 Aug 3 Ajaw 8 Mol, Hanal Pixán 0-2 Keh; 9.17.0.0.0 13 Ajaw (771) as the collapse k'atun's namesake. The Haudenosaunee new moons (9 Jan, 8 Apr, 7 May 2035) and May sunrise and sunset on standard time also check.
- **Honest labelling.** Attested, adapted and invented tags throughout; the Tawagonshi forgery, the 1142/1450 dispute, "seventh generation" as a modern reading and the Whittlesey outside label are all stated plainly.
- **Respect.** The Haudenosaunee texts say what is never described (masks, False Face and Husk Face societies, condolence, naming, antlers, real belts, tobacco) and keep to it; chief titles are never given holders; Onondaga names are not guessed.
- **Family chapters.** Both are excellent and well sourced: Yucatec naal names, hetzmek, caputzihil, bride service; Haudenosaunee matrilineal clans, kin terms, the mother's brother, wedding bread, the tenth-day close of mourning.
- **Trading worlds.** Borrowings trace to partners on each map (Columbian workwear, Caribbean madras, Cantonese tea houses, sour-orange pork pib; New England boiled wool, the Québec capot and arrow sash, Southern Sea tea, Anishinaabe wild rice and bandolier bags), as the 1 Nov rule asks.
- **Captions.** In 24 sampled plates, almost every panel caption describes what is in the picture; the known mismatches in `EDITING.md` are accurate.
