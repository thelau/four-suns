# Inca: city fact board for Qosqo, 2035 (atlas chapter 3, code-drawn)

Expert panel, 25 Oct 2026: urban historian of Inca Cusco and the Huatanay valley; demographer; urban planner; transport
engineer; high-Andean climatologist; Andean recording-systems historian (quipu numerals); production designer. This file
is the data for a CODE-DRAWN board, like `canon/inca/script_board.png`. It is never rendered by an image model. Proposed
builder: `scripts/script_boards/inca_factboard.py`, reusing `scripts/script_boards/inca.py` and the knot-numeral and sign
PNGs in `canon/inca/glyphs/`. Output: `canon/inca/factboard.png`, 3840x2160, cream ground (#EAE0C8), palette and cord
colours from `canon/inca/script_spec.json`.

Tags: **ATTESTED** means a real figure or a real fact about Inca Cusco (sources named). **INVENTED** means a 2035 figure
the panel reasoned out; the reasoning is the one-line justification. Every figure is consistent with docs/canon/inca.md
(4 million; no coin or cash; no private cars; one sacred zone; guests of the mountain) and with the atlas prose in
`canon/inca/atlas_ch1-4.md`.

## 1. How numbers are written on the board

- **In-world line (large): knot numerals** (script_spec.json `knot_numerals`). Each number is a short vertical cord with
  its decimal places stacked top (highest) to bottom (units): single knots in the upper places, the figure-eight for 1
  and a long knot of 2-9 turns in the units place, and an **open ring for zero** (the screen form, so an empty place never
  vanishes). Knots are grouped in fives. This is the real Inca decimal code (Locke 1912; Ascher and Ascher 1981), ATTESTED.
- **Cord colour = category** (script_spec.json `quipu.colour_key`, canon): cream = people; brown = earth and land
  (areas, elevations); wine = transit and freight; navy = water (rain); black = time (months, ages, years); ochre =
  energy (temperature, as heat; INVENTED use of the canon "energy" colour); red = labour (mit'a); purple = ritual (moon
  names are drawn as their signs, not as cords).
- **Large numbers: the hunu tag (INVENTED convention, ATTESTED words).** Inca administration counted in decimal units with
  names: chunka 10, pachaka 100, waranqa 1,000, hunu 10,000 (ATTESTED: the decimal hierarchy of household heads). Real
  quipus rarely carry more than five places, so any figure of 100,000 or more is drawn as a count of hunu: the cord carries
  a small black **hunu tag** (a short subsidiary cord with one knot, tied at the top) that multiplies it by 10,000. So
  4,000,000 = 400 with a hunu tag. To add to script_spec.json and the glyph set before the board is built (open item for
  the recording-systems historian).
- **Shares are counted "of every waranqa" (per 1,000), INVENTED.** The waranqa is the natural administrative whole, and
  per 1,000 needs no fractions. Every share below is a whole number out of 1,000, so the reader-line percentage is exact to
  one decimal.
- **No fractions and no negatives:** the quipu has neither. Use a smaller unit (millimetres, square metres). Monthly mean
  temperatures in 2035 never fall below zero; if a sub-zero value is ever needed (a record low), it is tied verso (on the
  back of the main cord), an INVENTED extension of the canon recto/verso binary.
- **Signs on the board** reuse canon tocapu cells: T02 QOSQO (centre, you are here), T03-T06 the four suyu (navy, green,
  red, ochre; they double as the line colours), T08 rail, T09 cable, T13 storehouse, T16 water, T22 APU (protected
  mountain). New unit signs needed (INVENTED, consultant check): a standing person (people), a field square (square
  kilometres), a sun disc (daytime high), a frost star (night low), a raindrop column (rainfall), a footprint (walking).
- **Reader line (small, out-of-world):** under every block, a plain English label and Arabic digits in DejaVu Sans, in
  caption grey, at most 40 % of the numeral height. Like the Bible captions, it is a reader's aid and not part of the
  fiction. No Latin letters or Arabic digits inside the in-world layer. No Chinese line on this board (it is not a hub sign).

## 2. Board layout (3840x2160, eight tiles)

| Tile | Position | Content |
|---|---|---|
| A | top left | Headline: T02 QOSQO sign, population, areas, densities, ayllu count, elevation datum |
| B | top centre, double width | District map (code-drawn from maps/src: the Huatanay valley, the ridgelines, the ceque fan, 12 districts in suyu colours) + district table |
| C | top right | Age pyramid by sex, nine ten-year bands per 1,000, plus four life figures |
| D | bottom left | Home languages: one bar of 1,000 cells (40 x 25) |
| E | bottom centre left | How people move: trips by mode, one bar of 1,000 cells, plus network and freight |
| F | bottom centre right | Climate by moon: high, low and rain for the twelve moons of 2035 |
| G | bottom right | Elevation section along the valley, NW to SE, with the apu above |
| H | bottom strip | Key to the knot numerals (0 ring, 1 figure-eight, 2-9 long knots, places, the hunu tag, "of every 1,000") and cord colours |

District numbers on the map are knot numerals 1-12. The map shows ONE sacred zone (T21 INTI on the Qorikancha), the 41
ceque lines as thin bronze rays from it, and T22 APU on every protected peak and ridgeline.

## 3. The figures

### A. Headline

| Figure | Knot numeral (cord) | Reader line | Justification | Tag |
|---|---|---|---|---|
| Population | 400, hunu tag (cream) | 4,000,000 | Canon. The household cords counted at the ten-year wool audit of 2035, which falls in the census year (canon tukuyrikuq audit). | canon |
| Built-up area | 160 (brown) | 160 km² | The Huatanay floor from Saqsaywaman to Rumiqolqa (about 30 km by 2-4 km), plus the side valleys of Huancaro and Ch'oqo and the terraced lower slopes up to the 3,750 m line. A statistical figure (ruling 1 Nov 2026): the buildings stand on about 150 km² below the line; the other 9.5 km² are the terrace gardens that the core, Qolqampata and Kayaukachi-Chakillchaka count as district land above it. | INVENTED (valley ATTESTED) |
| Density, built-up land | 25,000 (cream) | 25,000 per km² | Towers average 10 storeys at about 30 % site cover (courts open to the sky, ceque gaps), a floor-area ratio of 3. Three quarters of it is housing, at 30 m² a person, which gives about 75,000 per km² of residential land. Residential land is a third of the built area once avenues, plazas, qollqa, rail and terraces are counted. Inner Paris and Manhattan are in the same range. | INVENTED |
| Capital district area | 900 (brown) | 900 km² | The valley, its slopes and the rim up to the ridgelines, about the size of our Cusco and Quispicanchi valley districts together. | INVENTED |
| Density, whole district | 4,444 (cream) | 4,444 per km² | 4 million over 900 km², protected mountain and farmland included. | INVENTED |
| Ayllu in the city | 1,600 (cream) | 1,600 | An urban ayllu is a few kancha towers of about 2,500 people (canon: "a neighbourhood corporation of a few kancha compounds"); 4,000,000 / 2,500. | INVENTED |
| Districts | 12 (cream) | 12 | The puma core plus eleven districts grouped by suyu, as 1532 Cusco was divided into four quarters meeting at the plaza. | INVENTED (quarters ATTESTED) |
| Elevation datum | 3,399 (brown) | 3,400 m (Haukaypata, 3,399 m) | Canon 3,400 m; the real plaza benchmark is about 3,399 m. | canon / ATTESTED |

### B. Land use of the capital district (900 km²)

| Use | Knot numeral (brown) | Reader line | Justification | Tag |
|---|---|---|---|---|
| Built-up city | 160 | 160 km² | As above. | INVENTED |
| Protected apu slopes and ridgelines | 440 | 440 km² | Everything above the 3,750 m terrace line and every ridgeline is unbuildable (canon: peaks and ridges untouched). It is grazed and holds the springs. | INVENTED |
| Terraced farmland and side-valley fields | 230 | 230 km² | Each ayllu keeps its valley floor of maize and quinoa (canon vertical archipelago). These fields cannot be built on, which is why the city grows up and not out. | INVENTED |
| Parks, heritage and wetland | 40 | 40 km² | Saqsaywaman park, the Tipón water gardens, the Huacarpay lake and reedbeds, the Rumiqolqa gate. | INVENTED (sites ATTESTED) |
| Qollqa, rail, water works and the Great Quipu hall | 30 | 30 km² | The Qayra yards and storehouse terraces, the reservoirs and channels, the hall cut into a lesser hill at the valley edge (canon). | INVENTED |
| All | 900 | 900 km² | | |

### C. The twelve districts (map tile B)

Columns: suyu, population, district area, density, floor space per person (the clearest measure of class in a city where
homes are allotted, not bought). Knot numerals on the board are cream for people, brown for area and density. The rows add
up to 4,000,000 people and 160 km². District areas are statistical areas (ruling 1 Nov 2026): in the steep head of the
valley three districts count their unbuilt terrace gardens above the 3,750 m building line as district land, so the city
plan (canon/inca/city_plan.json) draws their built footprint smaller: core 4.5 km² built + 1.5 terraces, Qolqampata 3.8 +
5.2, Kayaukachi-Chakillchaka 9.2 + 2.8. Densities are per km² of district land.

| # | District | Suyu | Population | km² | Density /km² | m² per person | Justification |
|---|---|---|---|---|---|---|---|
| 1 | Hanan and Hurin Qosqo (the puma core, Qorikancha) | centre | 90,000 | 6 | 15,000 | 30 | The 1532 grid at its 1532 heights (two storeys round courts), so the lowest density on the valley floor. Of its 6 km², 1.5 are terrace gardens above the building line. |
| 2 | Saqsaywaman and Qolqampata | Chinchaysuyu | 110,000 | 9 | 12,222 | 60 | The puma's head and the panaca terraces below it: low compounds in deep gardens, the city's highest-status district. The park is counted outside the built area. Of its 9 km², 5.2 are panaca terrace gardens above the building line; the houses stand on 3.8. |
| 3 | Toqokachi and the Yachaywasi | Antisuyu | 220,000 | 10 | 22,000 | 32 | The university quarter and the weaving courts on the north-east slope; student halls raise the density. |
| 4 | Karmenqa and the north-west rim | Chinchaysuyu | 300,000 | 12 | 25,000 | 28 | The rack-railway terminus and the Chinchaysuyu road exit; carved terrace districts climb to the rim. |
| 5 | Kayaukachi and Chakillchaka | Kuntisuyu | 330,000 | 12 | 27,500 | 32 | Middle-income towers on the south-west slope, among the oldest suburbs of the Inca city (ATTESTED names). Of its 12 km², 2.8 are terrace gardens above the building line. |
| 6 | Wanchaq | Qullasuyu | 260,000 | 10 | 26,000 | 30 | The state houses and the main interchange: the tallest towers, but much of the floor space is work space. |
| 7 | Rimaqpampa and the Huatanay channel | Qullasuyu | 330,000 | 11 | 30,000 | 32 | The market district and the middle-income waterfront towers of 10-14 storeys. |
| 8 | Larapa | Antisuyu | 620,000 | 16 | 38,750 | 22 | The working tower district on the north bank: plain 18-20 storey towers built for puna and Antisuyu arrivals; the densest district. |
| 9 | Qayra | Qullasuyu | 330,000 | 18 | 18,333 | 26 | Rail yards and qollqa terraces take land, so density is below that of the tower districts. |
| 10 | Huancaro and Ch'oqo | Kuntisuyu | 400,000 | 14 | 28,571 | 26 | Two side valleys to the south-west filled with working and middle towers along tram spurs. |
| 11 | Tipón and Saylla | Qullasuyu | 480,000 | 16 | 30,000 | 28 | Down-valley towers round the protected Tipón water gardens. |
| 12 | Huacarpay and the Rumiqolqa edge | Qullasuyu | 530,000 | 26 | 20,385 | 30 | The newest ring at the valley neck, with fields between tower clusters, ending at the gate wall and the reed lake. |
| | All | | 4,000,000 | 160 | 25,000 | 29 (mean) | |

By quarter: Qullasuyu 1,930,000 (48 %), Antisuyu 840,000, Kuntisuyu 730,000, Chinchaysuyu 410,000, the core 90,000.
Justification: the valley runs south-east, so the down-valley quarter has most of the flat land.

### D. Age and life (tile C)

The pyramid uses nine ten-year bands, shown per 1,000 people, men to the left and women to the right. One person in 1,000
is 4,000 people. Ages are black cords; counts are cream cords.

| Band | Men (per 1,000) | Women (per 1,000) | Band total | Reader line | Justification |
|---|---|---|---|---|---|
| 0-9 | 63 | 60 | 123 (12.3 %) | 492,000 children | About 49,000 births a year (a fertility rate of 1.7 on about 1.04 million women aged 15-49) over ten years; slightly more boys at birth (ATTESTED biology). |
| 10-19 | 60 | 57 | 117 (11.7 %) | 468,000 | Born 2016-2025, when fertility was a little lower than now. Housing by right and mit'a credit for new parents (canon) have held fertility steady. |
| 20-29 | 80 | 80 | 160 (16.0 %) | 640,000 | The capital draws the young: students from all four suyu and the treaty nations, and the year-long mit'a turn at 18 brings many to the city (canon). |
| 30-39 | 77 | 77 | 154 (15.4 %) | 616,000 | Young arrivals of the 2010s who stayed and started families. |
| 40-49 | 70 | 72 | 142 (14.2 %) | 568,000 | Born in the 1990s, the decade of the Larapa build-out. |
| 50-59 | 57 | 60 | 117 (11.7 %) | 468,000 | Women outlive men from middle age (ATTESTED pattern everywhere). |
| 60-69 | 42 | 47 | 89 (8.9 %) | 356,000 | The first generation exempt from mit'a and credited for life (canon). |
| 70-79 | 25 | 31 | 56 (5.6 %) | 224,000 | High survival with free clinics, staple allotments and no road traffic. |
| 80+ | 16 | 26 | 42 (4.2 %) | 168,000 | Many more women than men at the top, as in every long-lived population. |
| All | 490 | 510 | 1,000 | 1.96 / 2.04 million | 96 men for every 100 women: the city draws women for study and the state houses. |

| Life figure | Knot numeral | Reader line | Justification | Tag |
|---|---|---|---|---|
| Median age | 36 (black) | 36 years | Read from the pyramid (the 500th person falls in the 30-39 band). Our Cusco is younger (about 30), with higher fertility and fewer old people. | INVENTED |
| Life expectancy at birth | 79 (black) | 79 years | Chile and Costa Rica level: universal clinics, staples by right and no cars, held back by altitude (heart and lung strain, cold winters). | INVENTED |
| Children per 10 women | 17 (cream) | 17 (a fertility rate of 1.7) | Below replacement like every capital, but above ours (about 1.4 in Lima today), because a home, staples and childcare credit come with the ayllu. | INVENTED |
| Households | 100, hunu tag (cream) | 1,000,000 households | Four people per household on average, the extended family round one sky kancha court (100 x 10,000). | INVENTED |

### E. Languages spoken at home (tile D; one bar of 1,000 cells)

Each language is shown as a block of cells with the sign of its home region: the four suyu cells for the languages of
Tawantinsuyu, and for the nations on the map a sign from the treaty cords (INVENTED, consultant check): the Southern
Nations a silver trapelakucha, the Amazon Nations a cushma robe, China a red lacquered gate, the Philippines an outrigger
hull, and the colonial states of the north (Mexico, New Granada) a two-column doorway.

| Language | Per 1,000 | Reader line | Justification |
|---|---|---|---|
| Runa Simi (southern Quechua) | 820 | 82.0 % | The language of the state, never displaced, and the home language of the capital and its puna hinterland. |
| Aymara | 55 | 5.5 % | Qullasuyu is the second-largest region; altiplano families from Chukiwitu and Putuqsi have come to the capital for five centuries. |
| Kichwa (northern Runa Simi) | 30 | 3.0 % | Kitu, the northern capital, sends students, officials and soldiers south; counted apart because the northern varieties differ. |
| Chinese | 25 | 2.5 % | A Chinese community settled in Rimaq since about 1570 on the Pacific route (silk at court by the 1650s; silver clearing with China; ruling 1 Nov 2026); Chinese is the second line on hub signs. |
| Amazonian languages (Asháninka, Matsigenka, Shipibo and others) | 22 | 2.2 % | Antisuyu and Amazon Nations migrants in Larapa and the eastern districts. |
| Muchik and other coastal languages | 15 | 1.5 % | Without the colonial collapse of the north coast, Muchik survives among Chimú-descended families (it died out in our world in the 20th century). |
| Spanish | 8 | 0.8 % | Decision: Qosqo is Spanish-free in public life. Spanish is never on signs or in schools; it is the home language only of residents from Mexico and New Granada, the colonial successor states to the north (world map). |
| Mapudungun | 8 | 0.8 % | Southern Nations students, envoys and treaty staff (canon treaty cord). |
| Tagalog and other Philippine languages | 5 | 0.5 % | The Philippines, at the far end of the Pacific route via Manila (world map). |
| Others | 12 | 1.2 % | Portuguese (Brazil), English (Alleghania), Japanese, Guarani, Puquina heritage speakers and others. |
| All | 1,000 | 100 % | |

Also on the tile: speak Runa Simi at all, 995 per 1,000 (99.5 %), because schooling and mit'a are in Runa Simi; read the
Chinese second line, 250 per 1,000 (25 %), because Chinese is taught from age 12 as the trade language of the Pacific.

### F. How people move (tile E; one bar of 1,000 cells)

| Mode | Per 1,000 trips | Reader line | Justification |
|---|---|---|---|
| Walking | 350 | 35.0 % | Mixed-use kancha districts put the depot, dining hall, school and clinic within ten minutes on foot; the old core is walk-only. |
| Valley trams | 260 | 26.0 % | A linear city 30 km long and 2-4 km wide is ideal for trams on the sightline avenues; they are the everyday backbone. |
| Valley rail line | 120 | 12.0 % | The express spine from Karmenqa to Rumiqolqa: a trip across the city takes 35 minutes instead of 90 by tram. |
| Gondola | 90 | 9.0 % | The terrace districts on the lesser hills are reached by cable, as La Paz and El Alto are in our world (ATTESTED precedent; their network carries several per cent of trips). |
| Bicycle and electric cycle | 70 | 7.0 % | The valley floor falls only about 1 % on average, but the slopes, the altitude and the cold keep cycling below Dutch levels. |
| State electric coaches | 50 | 5.0 % | Side valleys and late-night routes the trams do not serve; there are no private cars (canon). |
| Hired electric trikes and shared carriers | 30 | 3.0 % | The car-free city's taxis, used by elders, the sick and people with loads. |
| Rack railway and terrace inclines | 30 | 3.0 % | The Chinchaysuyu rack section on the rim and the short inclines that serve steep carved districts. |
| All | 1,000 | 100 % | |

| Figure | Knot numeral | Reader line | Justification | Tag |
|---|---|---|---|---|
| Trips per day | 800, hunu tag (wine) | 8,000,000 | 2.0 trips per person per day, a usual figure for a car-free city with short trips. | INVENTED |
| Valley rail line | 35 (wine) and 18 (wine) | 35 km, 18 stations | Karmenqa to Rumiqolqa along the valley floor, a station about every 2 km (32 km corrected 31 Oct 2026: the gate is 34 km from Karmenqa in a straight line). | INVENTED |
| Tram network | 140 (wine) | 140 km | Every sightline avenue on the valley floor plus spurs up the Huancaro and Ch'oqo side valleys. | INVENTED |
| Gondola network | 9 (wine) and 42 (wine) | 9 lines, 42 km | One line to each carved terrace district on the lesser hills; none crosses a ridgeline (canon). | INVENTED |
| Trunk lines at Wanchaq | 4 (wine) | 4 lines | One per suyu, in the four quarter colours (script board canon). | INVENTED |
| Freight carried by rail | 600 per 1,000 (wine) | 60 % of tonnes | Freight trams and trains from the ayllu farm floors and the trunk lines carry most goods; cable freight lifts 150 per 1,000 to the qollqa terraces, and road carriers the last 250 per 1,000. | INVENTED |

### G. Climate by moon (tile F)

Twelve columns, one per moon of 2035, each drawn with its moon-name sign and its Gregorian month on the reader line. The
canon calendar is twelve moons corrected at the ushnu (canon); for the chart each moon is matched to the Gregorian month it
mostly covers (an INVENTED simplification, stated on the board). Moon names follow Guaman Poma (1615), ATTESTED; the
chroniclers disagree on several (Molina, Betanzos), so they need a consultant check. Values: the mean daily high (sun disc,
ochre cord), the mean night low (frost star, ochre cord) and the rain total (raindrop column, navy cord).

**Basis:** our world's Cusco normals (SENAMHI stations at the airport and at Granja Kayra, rounded), ATTESTED. 2035
adjustments, INVENTED: highs +0.6 °C (regional warming); lows +1.0 °C (warming plus the heat island of a 4-million city in
a closed valley); rain unchanged, because climate models disagree for the southern Andes. The datum is about 90 m above the
airport, which cools it by about 0.6 °C; this is folded into the rounding.

| # | Moon | Month | High °C | Low °C | Rain mm | Knot numerals (high / low / rain) |
|---|---|---|---|---|---|---|
| 1 | Kamay | January | 20 | 8 | 160 | 20 / 8 / 160 |
| 2 | Hatun Puquy | February | 20 | 8 | 135 | 20 / 8 / 135 |
| 3 | Pacha Puquy | March | 20 | 8 | 110 | 20 / 8 / 110 |
| 4 | Ayriwa | April | 21 | 6 | 45 | 21 / 6 / 45 |
| 5 | Aymuray | May | 21 | 3 | 10 | 21 / 3 / 10 |
| 6 | Inti Raymi | June | 21 | 1 | 4 | 21 / 1 / 4 |
| 7 | Chakra Qunakuy | July | 20 | 1 | 4 | 20 / 1 / 4 |
| 8 | Chakra Yapuy | August | 21 | 2 | 8 | 21 / 2 / 8 |
| 9 | Quya Raymi (Situwa) | September | 22 | 5 | 22 | 22 / 5 / 22 |
| 10 | Uma Raymi | October | 22 | 6 | 45 | 22 / 6 / 45 |
| 11 | Aya Marq'ay | November | 22 | 7 | 75 | 22 / 7 / 75 |
| 12 | Qhapaq Raymi | December | 21 | 8 | 115 | 21 / 8 / 115 |

| Figure | Knot numeral | Reader line | Justification | Tag |
|---|---|---|---|---|
| Rain in the year | 733 (navy) | 733 mm | Sum of the columns: a tropical highland climate with one wet season. | INVENTED (basis ATTESTED) |
| Wet season | moons 11-3 (signs) | November to March | Five moons bring 595 of 733 mm (81 %), mostly as afternoon storms with hail. | ATTESTED pattern |
| Dry season | moons 5-8 (signs) | May to August | Four moons bring 26 mm (3.5 %): clear skies, cold nights, dusty afternoon winds (chapter 4). | ATTESTED pattern |
| Frost nights, core / valley edge | 20 / 60 (ochre) | about 20 a year in the core, 60 at the edge and on the terraces | Mean lows of 1-2 °C in June-August mean many nights near or below zero; the dense core holds its heat, the open edge and the slopes do not. | INVENTED |
| Midday UV index, dry season | 14 (ochre) | 14 ("extreme") | Thin air at 3,400 m and the tropical sun; the Andean altiplano records some of the highest UV on Earth. | ATTESTED |
| Hottest moon | 22 (ochre) | 22 °C, September to November | Before the rains, when skies are still clear and the sun is high; as in our Cusco. | ATTESTED pattern |

Note for the board: the coldest nights fall in Inti Raymi, the June solstice moon, which is why the solstice dawn of the
festival is famously frozen.

### H. Elevation section (tile G; NW to SE along the valley, apu above)

| Point | Knot numeral (brown) | Reader line | Justification | Tag |
|---|---|---|---|---|
| Salkantay (far north-west) | 6,271 | about 6,271 m | Glacier apu seen from the southern rim (chapter 1). | ATTESTED |
| Saqsaywaman, the puma's head | 3,701 | about 3,700 m | The terrace walls above the core. | ATTESTED |
| Terrace line (upper limit of building) | 3,750 | 3,750 m | Above this nothing is built; carved districts and gondola stations stay below it (canon guests of the mountain). | INVENTED |
| Haukaypata, the city datum | 3,399 | 3,400 m (3,399 m) | Canon 3,400 m. | canon / ATTESTED |
| Pumaqchupan, the puma's tail | 3,320 | about 3,320 m | Where the Saphy and Tullumayu meet below the Qorikancha. | ATTESTED (approx.) |
| Wanchaq interchange | 3,310 | about 3,310 m | The flat valley floor where our Cusco airport lies. | ATTESTED (approx.) |
| Rumiqolqa gate | 3,100 | about 3,100 m | The valley neck, 30 km from the plaza. | ATTESTED (approx.) |
| Huacarpay lake | 3,030 | about 3,030 m | The lowest point of the built valley. | ATTESTED (approx.) |
| Fall of the valley floor | 370 and 30 | 370 m in 30 km (about 1.2 %) | Gentle enough for trams and the valley line end to end. | INVENTED (from the points above) |
| Wanakawri | 3,900 | about 3,900 m | The huaca hill of the founding myth on the southern rim; protected. | ATTESTED (approx.) |
| Pachatusan | 4,842 | about 4,842 m | The apu above the down-valley districts. | ATTESTED |
| Ausangate (far south-east) | 6,384 | about 6,384 m | The great glacier apu on the dusk and night horizons (chapter 1). | ATTESTED |

## 4. QA watch list for the built board
- No Arabic digits or Latin letters inside the in-world layer; they appear only in the small grey reader lines.
- Knot numerals exactly as script_spec.json: places stacked top to bottom, figure-eight for 1 in the units, long knots
  2-9, open ring for zero, knots in fives. The hunu tag is drawn identically everywhere and shown in the key (tile H).
- Cord colours follow the canon colour key (cream people, brown land, wine transit, navy water, black time, ochre energy).
- Tocapu cells are separate squares, never a meander; no chakana other than T01; no cross or plus sign anywhere.
- The map shows ONE sacred zone (T21 INTI on the Qorikancha), the ceque rays and the protected ridgelines.
- Totals check: districts add up to 4,000,000 and 160 km²; land use to 900 km²; the language and mode bars each to
  1,000; the pyramid to 1,000 (490 men, 510 women); rain to 733 mm.
