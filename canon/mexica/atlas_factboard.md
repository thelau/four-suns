# Mexica: city fact board for Tenochtitlan, 2035 (atlas chapter 3, code-drawn)

Expert panel, 25 Oct 2026: urban historian of Tenochtitlan and the Basin of Mexico; demographer; urban planner;
transport engineer; climatologist and lake hydrologist; Nahua script historian (numerals); production designer. This
file is the data for a CODE-DRAWN board, like `canon/mexica/script_board.png`. It is never rendered by an image model.
Proposed builder: `scripts/script_boards/mexica_factboard.py`, reusing `glyphkit.py` and the sign library in
`canon/mexica/glyphs/`. Output: `canon/mexica/factboard.png`, 3840x2160, cream ground (#EFE5CF), palette from
`script_spec.json`.

Tags: **ATTESTED** means a real figure or a real 1519 fact (sources named). **INVENTED** means a 2035 figure the panel
reasoned out; the reasoning is the one-line justification. Every figure is consistent with docs/canon/mexica.md
(30 million; about 3,000 calpolli; no private cars; the open lake behind the dike; 2,240 m).

## 1. How numbers are written on the board

- **In-world line (large):** additive vigesimal, no zero, no bars (script_spec.json): dot = 1 (rows of five, half-dot
  gap), flag = 20, feather = 400, pouch = 8,000. Signs are written largest first, left to right.
- **Big numbers (INVENTED script convention, from ATTESTED Nahuatl number words):** a count written in front of a pouch
  multiplies it. Two compound signs are used: the **flag-pouch** (a pouch with a small flag on its tie) = 20 x 8,000 =
  160,000 (Nahuatl *cempohualxiquipilli*), and the **feather-pouch** (a pouch with a plume on its tie) = 400 x 8,000 =
  3,200,000 (*centzonxiquipilli*). So 30,000,000 = 9 feather-pouches + 7 flag-pouches + 10 pouches. The two compounds
  must be added to script_spec.json and the glyph library before the board is built (open item for the script
  historian).
- **Shares are counted "of every 400" (one feather), INVENTED.** The Mexica had no percentages or fractions, and 400
  (*tzontli*, "countless as hair") is the natural whole. 1 in 400 = 0.25 %. Every share below is a whole number out of
  400, so the Arabic percentage is exact.
- **No fractions:** use a smaller unit instead (centimetres, not tenths of a metre; "per 20 women", not 1.6).
- **No zero:** an empty quantity is an empty cell, never a sign.
- **Reader line (small, out-of-world):** under every block, a plain English label and Arabic digits in DejaVu Sans,
  in caption grey, at most 40 % of the glyph height. Like the Bible captions, it is a reader's aid and not part of the
  fiction.
- **Unit signs.** Existing signs: tepec hill (height), atl water (lake level), quiahuitl rain (rainfall), footprints
  (walking), the rail, water-bus, cable-car and bicycle mode signs, speech scroll (language). New signs to add
  (INVENTED, consultant check): a standing person (people), a furrowed field square (square kilometres), a plain sun
  disc (daytime high), a star-eye (night low; codex stars are drawn as eyes, ATTESTED).

## 2. Board layout (3840x2160, eight tiles)

| Tile | Position | Content |
|---|---|---|
| A | top left | Headline: place glyph of Tenochtitlan (stone + nopal), population, areas, density, calpolli count |
| B | top centre, double width | District map (code-drawn from maps/src outlines: lake, dike, chinampa belt, 12 numbered districts) + district table |
| C | top right | Age pyramid by sex, nine ten-year bands, plus three life figures |
| D | bottom left | Languages spoken at home, a single bar of 400 cells |
| E | bottom centre left | How people move: trips by mode, a single bar of 400 cells, plus freight |
| F | bottom centre right | Climate of the year 10 Acatl, by veintena: high, low and rain |
| G | bottom right | Elevation section: lake, canals, city datum, dike, hills and volcanoes |
| H | bottom strip | Key to the numerals (dot, flag, feather, pouch, flag-pouch, feather-pouch; "of every 400") |

District numbers on the map are dots 1-12 in rows of five. The map uses the existing place glyphs for Tenochtitlan,
Tlatelolco, Chapoltepec, Coyohuacan and Xochimilco. The other seven district glyphs (Tlacopan, Azcapotzalco,
Tepeyacac, Cuauhtitlan, Iztapalapa, Tetzcoco, Tlalpan) are to be drawn from their Codex Mendoza forms where they exist,
for example Azcapotzalco = an ant among grains, Cuauhtitlan = a tree with teeth, Tepeyacac = a hill with a nose
(ATTESTED forms, to be confirmed by the script historian). Tlalpan has no attested 1519 glyph, so it needs a new one
(INVENTED).

## 3. The figures

### A. Headline

| Figure | In-world numerals | Reader line | Justification | Tag |
|---|---|---|---|---|
| Population | 9 feather-pouches, 7 flag-pouches, 10 pouches | 30,000,000 | Canon. The capital district counted at the calpolli census of 10 Acatl (2035). | canon |
| Capital district area | 13 feathers | 5,200 km² | The valley floor, the open lake and the inner slopes, about half of the 9,600 km² Basin of Mexico. | INVENTED (basin size ATTESTED) |
| Built-up area | 5 feathers | 2,000 km² | Thirty million at the density below. That is smaller than our Mexico City's urban area, because there are no cars, no roads and no sprawl. | INVENTED |
| Density, built-up land | 1 pouch, 17 feathers, 10 flags | 15,000 per km² | 6-12 storey fabric at a floor-area ratio of about 3.5, half of it housing at 45 m² per person, gives about 40,000 per km² of residential land. Residential land is about 40 % of the built area once canals, markets, workshops and parks are counted. Seoul and inner Paris are in the same range. | INVENTED |
| Density, whole district | 14 feathers, 8 flags, 10 dots | 5,770 per km² | 30 million over 5,200 km², lake and forest included. | INVENTED |
| Calpolli | 7 feathers, 10 flags | 3,000 | Canon: about 3,000 calpolli of 5,000-20,000 people, averaging 10,000. | canon |
| Districts | 12 dots | 12 | The four campan of the Island, the twin city, the two alliance seats and the eight absorbed altepetl rings, grouped into 12 census districts. | INVENTED (names ATTESTED) |

### B. Land use of the capital district (5,200 km²)

| Use | In-world numerals | Reader line | Justification | Tag |
|---|---|---|---|---|
| Built-up city | 5 feathers | 2,000 km² | As above. | INVENTED |
| Open lake | 2 feathers, 12 flags, 10 dots | 1,050 km² | Saline Texcoco (850 km²) behind the dike and fresh Xochimilco-Chalco (200 km²). The western lagoon became the canal city over five centuries. | INVENTED (lakes canon) |
| Chinampa belt | 1 feather, 1 flag | 420 km² | Chinampas covered roughly 120 km² in 1519 (ATTESTED order of magnitude, Armillas, Parsons). Kept, extended and protected, the belt now feeds about a tenth of the city's greens and flowers. | INVENTED |
| Forest and protected mountain | 3 feathers, 10 flags | 1,400 km² | The Ajusco, Sierra de las Cruces and Sierra Nevada slopes inside the district are held as calpolli water forest, because rain on them refills the springs and the lake. | INVENTED |
| Milpa and maguey farmland | 14 flags | 280 km² | Edge farmland on the northern plain (city-edge panel, chapter 2). | INVENTED |
| Dike, salt and spirulina works | 2 flags, 10 dots | 50 km² | The stone dike, its AI halls, the locks, the saltworks and the tecuitlatl raceways (canon). | INVENTED |

### C. The twelve districts (map tile B)

Columns: population, built-up area, density. Each row's last cell is its one-line justification. All twelve rows add
up to 30,000,000 people and 2,000 km².

| # | District | Population | In-world | km² | In-world | Density /km² | In-world | Justification |
|---|---|---|---|---|---|---|---|---|
| 1 | The Island (Moyotlan, Teopan, Atzacualco, Cuepopan, the precinct) | 2,100,000 | 13 flag-pouches, 2 pouches, 10 feathers | 85 | 4 flags, 5 dots | 24,700 | 3 pouches, 1 feather, 15 flags | The old core: 3-5 storey courtyard houses, but every lot built and the reclaimed western lagoon added; dense like inner Paris. |
| 2 | Tlatelolco | 700,000 | 4 flag-pouches, 7 pouches, 10 feathers | 25 | 1 flag, 5 dots | 28,000 | 3 pouches, 10 feathers | The twin city: market, exchange and merchant towers over a small footprint, so it is the densest district. |
| 3 | Tlacopan | 2,400,000 | 15 flag-pouches | 120 | 6 flags | 20,000 | 2 pouches, 10 feathers | Alliance seat of the treasury and tribute hall, embassy row on the causeway canal; mid-rise and dense. |
| 4 | Azcapotzalco | 3,200,000 | 1 feather-pouch | 190 | 9 flags, 10 dots | 16,800 | 2 pouches, 2 feathers | The freight port, rail yards and workshops take land, so density is lower than the tower belt. |
| 5 | Tepeyacac-Ecatepec | 5,200,000 | 1 feather-pouch, 12 flag-pouches, 10 pouches | 255 | 12 flags, 15 dots | 20,400 | 2 pouches, 11 feathers | The working tower belt on the northern shore, where most 1950s-2000s migrants were housed in 20-30 storey stacks. |
| 6 | Cuauhtitlan and the northern plain | 3,500,000 | 1 feather-pouch, 1 flag-pouch, 17 pouches, 10 feathers | 360 | 18 flags | 9,700 | 1 pouch, 4 feathers, 5 flags | The newest ring: tower clusters along rail lines with fields between, so density is half the core's. |
| 7 | Chapoltepec and the western hills | 1,500,000 | 9 flag-pouches, 7 pouches, 10 feathers | 140 | 7 flags | 10,700 | 1 pouch, 6 feathers, 15 flags | The wealthiest district: low terraced blocks with deep gardens. In the Mexica city wealth shows as space and gardens, not height. The spring park is counted outside the built-up area. |
| 8 | Coyohuacan | 2,600,000 | 16 flag-pouches, 5 pouches | 150 | 7 flags, 10 dots | 17,300 | 2 pouches, 3 feathers, 5 flags | The university quarter on the Pedregal lava field, with large college courts among dense housing. |
| 9 | Iztapalapa-Huixachtlan | 3,800,000 | 1 feather-pouch, 3 flag-pouches, 15 pouches | 180 | 9 flags | 21,100 | 2 pouches, 12 feathers, 15 flags | Middle-income towers on the peninsula between the two lakes, round the protected New Fire hill. |
| 10 | Xochimilco-Chalco | 1,600,000 | 10 flag-pouches | 180 | 9 flags | 8,900 | 1 pouch, 2 feathers, 5 flags | The lake towns of the chinampa south; building is capped to protect the beds, so it is the least dense. |
| 11 | Tetzcoco and the eastern shore | 2,400,000 | 15 flag-pouches | 210 | 10 flags, 10 dots | 11,400 | 1 pouch, 8 feathers, 10 flags | Alliance seat of the high court and codex archive, joined to the Island by the lake causeway; a garden city since Nezahualcoyotl (ATTESTED gardens). |
| 12 | Tlalpan and the Ajusco foothills | 1,000,000 | 6 flag-pouches, 5 pouches | 105 | 5 flags, 5 dots | 9,500 | 1 pouch, 3 feathers, 15 flags | The edge on the volcanic slopes, held down by the water-forest rule. |

### D. Age and life (tile C)

The pyramid uses nine ten-year bands, shown as people of every 400, men to the left and women to the right. One
person in 400 is 75,000 people (in-world: 9 pouches, 7 feathers, 10 flags).

| Band | Men (of 400) | Women (of 400) | Band total | In-world (men / women) | Reader line | Justification |
|---|---|---|---|---|---|---|
| 0-9 | 22 | 20 | 42 (10.5 %) | 1 flag, 2 dots / 1 flag | 3,150,000 children | About 330,000 births a year (a fertility rate of 1.6 on 30 million) times ten years; slightly more boys at birth (ATTESTED biology). |
| 10-19 | 24 | 22 | 46 (11.5 %) | 1 flag, 4 dots / 1 flag, 2 dots | 3,450,000 | Born in the 2015-2025 years, when fertility was a little higher. |
| 20-29 | 32 | 32 | 64 (16 %) | 1 flag, 12 dots / 1 flag, 12 dots | 4,800,000 | Swollen by students and young workers from the member nations and the provinces; the capital draws the young. |
| 30-39 | 33 | 33 | 66 (16.5 %) | 1 flag, 13 dots / 1 flag, 13 dots | 4,950,000 | The largest band: the young migrants of the 2010s who stayed. |
| 40-49 | 27 | 29 | 56 (14 %) | 1 flag, 7 dots / 1 flag, 9 dots | 4,200,000 | Born in the 1990s, when fertility began to fall. |
| 50-59 | 23 | 25 | 48 (12 %) | 1 flag, 3 dots / 1 flag, 5 dots | 3,600,000 | Women outlive men from middle age (ATTESTED pattern everywhere). |
| 60-69 | 19 | 21 | 40 (10 %) | 19 dots / 1 flag, 1 dot | 3,000,000 | The large post-war generations reaching retirement. |
| 70-79 | 12 | 14 | 26 (6.5 %) | 12 dots / 14 dots | 1,950,000 | High survival in a city with calpolli clinics and no car traffic. |
| 80+ | 4 | 8 | 12 (3 %) | 4 dots / 8 dots | 900,000 | Twice as many women as men at the top, as in every long-lived population. |
| All | 196 | 204 | 400 | 9 flags, 16 dots / 10 flags, 4 dots | 14.7 / 15.3 million | 96 men for every 100 women, a usual figure for a capital that draws young women for work and study. |

| Life figure | In-world | Reader line | Justification | Tag |
|---|---|---|---|---|
| Median age | 1 flag, 17 dots | 37 years | Read from the pyramid; our Mexico City is about 35 today and ageing. | INVENTED |
| Life expectancy at birth | 4 flags | 80 years | Rich-country level: no road deaths without cars, plus the vaccination culture born of the late epidemic (canon turning point). | INVENTED |
| Children per 20 women | 1 flag, 12 dots | 32 (a fertility rate of 1.6) | A capital with universal schooling and no property market sits below replacement, like Seoul or Mexico City today, but higher than them because flats are a calpolli right. | INVENTED |

### E. Languages spoken at home (tile D; one bar of 400 cells)

Each language is shown as a speech scroll plus a sign. Nahuatl has the scroll alone. Member and partner nations use
their gateway sign from the embassy rule where one exists: China a red lacquered gate, Tawantinsuyu a trapezoid
doorway, the Atlantic Republic a two-column doorway. Others: Purepecha a keyhole yacata platform (ATTESTED Tzintzuntzan
form), Maya a corbel-vault doorway, Maynila a raised stilt-house gable (INVENTED signs, consultant check).

| Language | Of 400 | In-world | Reader line | Justification |
|---|---|---|---|---|
| Nahuatl | 268 | 13 flags, 8 dots | 67 % | The Federation's language, never displaced. Tlaxcaltecs and Cholollan people are Nahua and are counted here (ATTESTED: Tlaxcallan spoke Nahuatl). |
| Otomi and Mazahua | 24 | 1 flag, 4 dots | 6 % | Otomi were a large population of the Basin itself in 1519 (ATTESTED: Xaltocan, the northern valley) and never stopped speaking it. |
| Mixtec, Zapotec and other Oaxacan languages | 20 | 1 flag | 5 % | The southern provinces are the oldest source of migrants to the capital, as in our world. |
| Purepecha | 14 | 14 dots | 3.5 % | A federated member with its own language (canon), a few hours away by rail. |
| Totonac, Huastec and other Gulf languages | 10 | 10 dots | 2.5 % | The Gulf provinces and the Coatzacualco port route. |
| Maya languages | 10 | 10 dots | 2.5 % | The autonomous Maya League (map): cacao traders, students and families. |
| Chinese | 22 | 1 flag, 2 dots | 5.5 % | Five centuries of the Silver Route from Canton and Maynila (canon); Chinese is the second line on every sign. |
| Quechua and Aymara | 8 | 8 dots | 2 % | Tawantinsuyu, the other great Indigenous state on the map: engineers, buyers and students. |
| Tagalog and Malay | 6 | 6 dots | 1.5 % | The Sultanate of Maynila, the Pacific end of the Silver Route (map). |
| English | 6 | 6 dots | 1.5 % | The Atlantic Republic and British North: diplomats, traders, students. |
| Others | 12 | 12 dots | 3 % | Northern and Southeastern nations, Muisca, Guarani, Brasil (Portuguese), Japan, Europe. |
| All | 400 | 1 feather | 100 % | |

Also on the tile: speak Nahuatl at all 388 of 400 (19 flags, 8 dots; 97 %); read the Chinese second line 100 of 400
(5 flags; 25 %). Justification: schooling is in Nahuatl, and Chinese is the trade language of the Pacific.

### F. How people move (tile E; one bar of 400 cells)

| Mode | Of 400 trips | In-world | Reader line | Justification |
|---|---|---|---|---|
| Walking (footprints) | 120 | 6 flags | 30 % | Mixed-use 6-12 storey fabric puts daily needs within ten minutes on foot; walking-heavy cities like Tokyo and Paris reach 25-35 %. |
| Rail, elevated and underground | 104 | 5 flags, 4 dots | 26 % | The backbone of a 30-million city without cars; Tokyo's rail share is near 50 %, held lower here by the canals and the bicycle. |
| Bicycle and cargo trike (own) | 64 | 3 flags, 4 dots | 16 % | Flat lake-bed city with canal towpaths; Amsterdam and Copenhagen reach 25-35 %. Steep hills and the rainy season keep it lower here. |
| Water-bus | 52 | 2 flags, 12 dots | 13 % | The canal network is a second metro, as in Venice; it is strongest on the Island and the south. |
| Hired trike and water-taxi | 24 | 1 flag, 4 dots | 6 % | The car-free city's taxis: electric trikes on streets and small launches on canals. |
| Cable car | 20 | 1 flag | 5 % | Climbs to the hill districts (Ajusco foothills, Chapoltepec, Tepeyacac), like La Paz's network. |
| Other (lake ferries, tower inclines) | 16 | 16 dots | 4 % | The Tetzcoco ferries and the inclines that serve tall stacks. |
| All | 400 | 1 feather | 100 % | No private cars (canon), so no car share. |

| Figure | In-world | Reader line | Justification | Tag |
|---|---|---|---|---|
| Trips per day | 17 feather-pouches, 16 flag-pouches, 5 pouches | 57,000,000 | 1.9 trips per person per day; our Mexico City makes about 34 million weekday trips for 22 million people (EOD 2017, ATTESTED). | INVENTED |
| Freight carried by water | 14 flags of 400 | 70 % of tonnes | No trucks: barges on the canals carry bulk, rail carries 20 % and trikes and robots the last 10 %. Venice and 1519 Tenochtitlan (canoe freight, ATTESTED) both moved by water. | INVENTED |

### G. Climate of the year 10 Acatl, by veintena (tile F)

The chart has 18 columns of 20 days plus the five nemontemi, for the year 10 Acatl (21 Oct 2034 to 20 Oct 2035;
canon dates). Each column is labelled with its veintena number in dots (1-18) until the veintena glyphs are in the
library; the reader line gives the Gregorian dates. Because the count is never leap-corrected (canon), the veintenas
slip about one day every four years against the seasons. The chart is valid for this year only, and the board says so
with a small drifting-footprint mark. Values: the daily high (sun disc), the night low (star-eye) and the rain total
(quiahuitl). **Basis:** our world's Tacubaya normals (1981-2010, ATTESTED, rounded), with highs left unchanged (the
open lake's cooling of about 0.7 °C cancels 2035 warming), lows raised 0.6 °C (warming plus the lake's humidity), and
rain raised 6 % (lake-breeze storms), all INVENTED adjustments.

| # | Veintena | Dates | High °C | Low °C | Rain mm | In-world high / low / rain |
|---|---|---|---|---|---|---|
| 1 | Atlcahualo | 21 Oct-9 Nov 2034 | 23 | 10 | 30 | 1 flag, 3 dots / 10 dots / 1 flag, 10 dots |
| 2 | Tlacaxipehualiztli | 10-29 Nov | 22 | 9 | 9 | 1 flag, 2 dots / 9 dots / 9 dots |
| 3 | Tozoztontli | 30 Nov-19 Dec | 22 | 8 | 4 | 1 flag, 2 dots / 8 dots / 4 dots |
| 4 | Huey Tozoztli | 20 Dec-8 Jan 2035 | 22 | 7 | 5 | 1 flag, 2 dots / 7 dots / 5 dots |
| 5 | Toxcatl | 9-28 Jan | 22 | 7 | 5 | 1 flag, 2 dots / 7 dots / 5 dots |
| 6 | Etzalcualiztli | 29 Jan-17 Feb | 23 | 8 | 5 | 1 flag, 3 dots / 8 dots / 5 dots |
| 7 | Tecuilhuitontli | 18 Feb-9 Mar | 25 | 9 | 6 | 1 flag, 5 dots / 9 dots / 6 dots |
| 8 | Huey Tecuilhuitl | 10-29 Mar | 26 | 10 | 8 | 1 flag, 6 dots / 10 dots / 8 dots |
| 9 | Tlaxochimaco (Miccailhuitontli) | 30 Mar-18 Apr | 27 | 11 | 17 | 1 flag, 7 dots / 11 dots / 17 dots |
| 10 | Xocotl Huetzi (Huey Miccailhuitl) | 19 Apr-8 May | 27 | 12 | 26 | 1 flag, 7 dots / 12 dots / 1 flag, 6 dots |
| 11 | Ochpaniztli | 9-28 May | 27 | 13 | 36 | 1 flag, 7 dots / 13 dots / 1 flag, 16 dots |
| 12 | Teotleco | 29 May-17 Jun | 26 | 13 | 87 | 1 flag, 6 dots / 13 dots / 4 flags, 7 dots |
| 13 | Tepeilhuitl | 18 Jun-7 Jul | 25 | 13 | 102 | 1 flag, 5 dots / 13 dots / 5 flags, 2 dots |
| 14 | Quecholli | 8-27 Jul | 24 | 13 | 114 | 1 flag, 4 dots / 13 dots / 5 flags, 14 dots |
| 15 | Panquetzaliztli | 28 Jul-16 Aug | 24 | 13 | 112 | 1 flag, 4 dots / 13 dots / 5 flags, 12 dots |
| 16 | Atemoztli | 17 Aug-5 Sep | 24 | 13 | 108 | 1 flag, 4 dots / 13 dots / 5 flags, 8 dots |
| 17 | Tititl | 6-25 Sep | 23 | 13 | 94 | 1 flag, 3 dots / 13 dots / 4 flags, 14 dots |
| 18 | Izcalli | 26 Sep-15 Oct | 23 | 12 | 59 | 1 flag, 3 dots / 12 dots / 2 flags, 19 dots |
| - | Nemontemi (5 days) | 16-20 Oct | 23 | 11 | 12 | 1 flag, 3 dots / 11 dots / 12 dots |

| Figure | In-world | Reader line | Justification | Tag |
|---|---|---|---|---|
| Rain in the year | 2 feathers, 1 flag, 17 dots | 837 mm | Sum of the columns: a monsoon climate, with 4 mm in the driest veintena and over 110 mm in the wettest. | INVENTED (basis ATTESTED) |
| Rainy season | veintenas 12-18 (dots) | late May to mid-October | Teotleco to Izcalli bring 81 % of the rain (676 of 837 mm), mostly as afternoon storms (the "afternoon downpour" panel, chapter 4). | INVENTED (pattern ATTESTED) |
| Frost nights at the city edge | 6 dots | about 6 a year | The coldest nights fall in Huey Tozoztli and Toxcatl (late December and January) on the foothills and northern plain. The Island has none, because the lake holds the heat. The volcano summits freeze every night. | INVENTED |
| Hottest veintena | 1 flag, 7 dots | 27 °C | Tlaxochimaco to Ochpaniztli (April-May), before the rains, as in our world. | ATTESTED pattern |

Note for the board: Atemoztli, "the descent of the water", was a rain feast in 1519. In 10 Acatl it falls in the wettest
weeks of the year. This is a coincidence of the drift. The field rites still follow the forecast (canon).

### H. Elevation and lake level (tile G, a west-east section)

| Figure | In-world | Reader line | Justification | Tag |
|---|---|---|---|---|
| City datum, the Templo Mayor plaza | 5 feathers, 12 flags | 2,240 m | Canon, and the real elevation of the Zocalo benchmark. | canon / ATTESTED |
| Lake Texcoco, mean level | 5 feathers, 11 flags, 16 dots | 2,236 m | Texcoco was the lowest, saline sink of the basin (ATTESTED). It is held about 4 m below the city datum by the dike and its locks. | INVENTED (regulated level) |
| Texcoco seasonal swing | 4 flags (unit: centimetres) | 80 cm | Lowest in Ochpaniztli (May) after the dry season, highest in Izcalli (October) after the rains; the dike keeps the 1604 and 1629 style floods of our world from happening. | INVENTED |
| Xochimilco-Chalco, fresh lake | 5 feathers, 11 flags, 19 dots | 2,239 m | The southern lakes stood a few metres above Texcoco and drained north into it (ATTESTED), which is why they stayed fresh. | INVENTED (level) |
| City canals | 5 feathers, 11 flags, 18 dots | 2,238 m | Fed from the southern lake and the springs and held by locks between the two lakes, 2 m below the quays. | INVENTED |
| Dike crest | 5 feathers, 12 flags, 2 dots | 2,242 m | 6 m above the mean saline lake, 2 m above the city datum: the successor of the 1449 albarradon of Nezahualcoyotl (ATTESTED), raised after every flood. | INVENTED (height) |
| Ground subsidence, old core | 2 dots (unit: centimetres a year) | 2 cm a year at most | Our Mexico City sinks up to about 40 cm a year from aquifer pumping (ATTESTED). Here the lake, the water forests and a pumping cap keep the clay wet. | INVENTED |
| Huixachtlan, the New Fire hill | 6 feathers, 3 flags | about 2,460 m | Cerro de la Estrella, about 220 m above the plain. | ATTESTED |
| Ajusco | 9 feathers, 16 flags, 10 dots | about 3,930 m | The highest summit inside the district, under its water forest. | ATTESTED |
| Iztaccihuatl | 13 feathers, 1 flag, 10 dots | about 5,230 m | On the eastern horizon in every dawn panel. | ATTESTED |
| Popocatepetl | 13 feathers, 11 flags, 6 dots | about 5,426 m | Active, smoking and watched by the warning AI (canon). | ATTESTED |

## 4. QA watch list for the built board
- No Arabic digits or Latin letters inside the in-world layer; they appear only in the small grey reader lines.
- No bars anywhere (bars are Maya and Zapotec). Dots in rows of five. No zero sign.
- Compound pouches are drawn identically everywhere, and the key (tile H) shows them.
- No four-fold symmetric figure in the pyramid, bars or map ornament. Borders use only the xicalcoliuhqui with the round
  spiral hook, never a Greek key.
- The map shows ONE sacred zone (the Templo Mayor glyph on the Island) and the open lake east and south.
- The totals check: districts add up to 30,000,000 and 2,000 km²; the language and mode bars each add up to 400; the
  pyramid adds up to 400.
