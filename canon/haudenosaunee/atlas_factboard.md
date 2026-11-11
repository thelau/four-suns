# Haudenosaunee: city fact board for Onondaga, 2035 (atlas chapter 3, code-drawn)

Expert panel, 25 Oct 2026: historian of the Haudenosaunee and the Onondaga council fire; demographer; urban planner;
transport engineer; climatologist; wampum and script historian (numerals); production designer; cartographer. This file
is the data for a CODE-DRAWN board, like `canon/haudenosaunee/script_board.png`. It is never rendered by an image model.
Proposed builder: `scripts/script_boards/haudenosaunee_factboard.py`, reusing `glyphkit.py` and the sign library in
`canon/haudenosaunee/glyphs/` (bead numerals `bead_numeral_<n>_<light|dark>.png`, signs W01-W24, clan plaques C1-C9).
Output: `canon/haudenosaunee/factboard.png`, 3840x2160, white-shell ground. Place labels are white on purple and data
are purple on white, following the polarity of script_spec.json as the script board does.

Tags: **ATTESTED** means a real figure or a real historical fact (sources named). **INVENTED** means a 2035 figure the
panel reasoned out; its one-line justification follows it. Every figure is consistent with docs/canon/haudenosaunee.md:
a ten-million confederacy, a 3-5 storey cap, one clan house per floor, clan land never sold, no private cars, the small
lake with no islands, and four seasons.

## 1. How numbers are written on the board

- **In-world line (large): bead-string numerals** (canon, script_spec.json): decimal, most significant digit first,
  left to right on one thread. 1-4 are upright tube beads, 5 is a diamond bead, 6-9 are a diamond followed by 1-4 tubes,
  and 0 is an open ring.
- **Thousands knot (INVENTED, from the canon clock knot):** in numbers of five digits or more, a small knot on the thread
  separates each group of three digits from the right, the way the clock knot separates hours from minutes. So
  1,600,000 is written: one tube · knot · diamond-and-one-tube, ring, ring · knot · ring, ring, ring.
- **Below freezing (INVENTED):** the climate tile has a horizontal "freezing thread". Counts above freezing hang above
  it, and counts below freezing hang beneath it, written in purple on a pale frost-blue ground. There is no minus sign.
- **Shares are counted "of every thousand" (INVENTED).** Bead numerals have no decimal point, so every share is a whole
  number out of 1,000, marked with a small closed ring of ten beads (the PEOPLE sign, below) placed before the count. The
  reader line gives the percentage.
- **Reader line (small, out-of-world):** under every block, a plain English label and Arabic digits in DejaVu Sans, in
  caption grey, at most 40 % of the bead height. As with the English line in canon, it never stands alone and is a
  reader's aid, not part of the fiction.
- **Builder rule:** every in-world bead string is generated mechanically from the Arabic figure in the "Reader line"
  column, so the tables below give the Arabic figure only. Worked examples: 180 = tube · diamond-and-three-tubes · ring;
  8,900 = diamond-and-three-tubes, diamond-and-four-tubes, ring, ring; 36 = three tubes · diamond-and-one-tube.
- **Unit and label signs.** Existing signs: W02 COUNCIL FIRE (Onondaga), W03 EASTERN DOOR, W04 WESTERN DOOR, W05 LAKE,
  W07 PATH (walking), W08 TRAM, W09 FERRY, W13 FOOD (fields), W16 HOME (clan houses), W17 LEARNING, W18 EXCHANGE, W22 GROVE.
  New signs to add (INVENTED, for consultant check): PEOPLE (two hand-in-hand figures from the belt figure, ATTESTED
  motif, inside a ring of ten beads), FIELD SQUARE (a square of nine bead hills, for km²), SUN DISC (the day's high),
  CRESCENT MOON (the night's low), RAIN (three short purple strands), SNOW (six white beads in a ring), HEIGHT (a vertical
  strand with a cross bead at the top), BICYCLE, VAN, WINTER SHUTTLE (TRAM over a SNOW mark), and two nation signs: a
  STANDING STONE (Oneida, "People of the Standing Stone") and a GREAT SWAMP of three reed strokes over water (Cayuga,
  "People of the Great Swamp"). Both names are ATTESTED self-descriptions.
- **Nations on the board.** The Hiawatha belt is reserved as ornament (canon), so it is never a label. Onondaga is
  labelled with COUNCIL FIRE (the firekeepers), Mohawk with EASTERN DOOR and Seneca with WESTERN DOOR (the ATTESTED
  Keepers of the Eastern and Western Doors), and Oneida and Cayuga with the two new signs. On this board only, the door
  signs carry a small nation dot so that they do not read as directions.

## 2. Board layout (3840x2160, eight tiles)

| Tile | Position | Content |
|---|---|---|
| A | top left | Headline: COUNCIL FIRE, population, areas, density, clan houses, blocks, the one sacred zone |
| B | top centre, double width | District map: one long longhouse outline laid along the corridor, the lake drawn from Natural Earth or OSM outline, 10 numbered districts, the grove as a W22 mark, the corridor rail line running out at both doors. District table beside it |
| C | top right | Age pyramid by sex, nine ten-year bands, of every thousand, plus three life figures |
| D | bottom left | Who lives here (nation of the mother, adoptees, foreign residents), and the clan shares as nine clan plaques |
| E | bottom centre left | Languages: home language as one bar of 1,000 beads, and who can speak each language |
| F | bottom centre right | How people move: trips by mode as one bar of 1,000 beads, plus freight |
| G | bottom right, double height | Climate of 2035 by month (high, low, rain, snow) with the ceremonial year along the bottom |
| H | bottom strip | Elevation section, south to north: southern hills, university hill, council ground, the lake and its depth, Lake Ontario; key to the numerals |

District numbers on the map are bead strings 1-10. The map uses only the corridor line, the lake and the district
outlines. No Hiawatha or Two Row band is used, and there is no Greek key or skyline.

## 3. The figures

### A. Headline

| Figure | Reader line | Justification | Tag |
|---|---|---|---|
| Population, city | 1,600,000 | The largest Haudenosaunee city, but only 16 % of a ten-million confederacy. A consensus confederacy keeps its nations' cities strong. Bern, Ottawa and Canberra hold 1-4 % of their countries; an older capital that is also the main rail and treaty-contract node, like Vienna or Copenhagen, holds 20-25 %. Onondaga falls between. Other cities, for production: Tkaronto about 1.3 M, Skahnéhtati 0.7 M, Onguiaahra 0.5 M, Ganondagan 0.45 M. | INVENTED |
| Population, council district | 1,720,000 | The city plus 120,000 people in farm hamlets, sugar-bush camps and lakeside settlements inside the district. | INVENTED |
| Council district area | 1,250 km² | The Onondaga council district: the lake lowland, the southern hills and the creek valleys, about the size of our Onondaga County's northern half. | INVENTED |
| Built-up area | 180 km² | 32 km along the corridor by 4-7 km across. The city is a linear band, not a disc. | INVENTED |
| Density, built-up | 8,900 per km² | A 4-storey average block about 20 m deep, with rows about 50 m apart (tram street, greenway, plots), gives a residential floor-area ratio of about 1.2. At about 40 m² per person (a clan-house floor of about 2,400 m² holds about 60 people) that is about 30,000 per km² of residential land. Residential land is 30 % of the built area once greenways, plots, works, rail and schools are counted. This is about the gross density of our inner Copenhagen or Vienna. | INVENTED |
| Density, whole district | 1,380 per km² | 1,720,000 over 1,250 km², fields, forest and lake included. | INVENTED |
| Clan houses | 26,000 | One clan house = one matrilineage on one floor, or on half a floor of a long block (two end to end), at about 58 people each, for the 1.5 million who live in clan houses. The rest live in university halls, guest houses and the treaty quarter. | INVENTED |
| Longhouse blocks | 6,500 | About four clan houses per block. The ground floor is the civic hearth hall and does not count as a house; a short block holds one clan house on each upper floor, a long block is two longhouses end to end under one roof, so each of its floors holds two. | INVENTED |
| Sacred zones | 1 | The white-pine grove and its one-storey ceremonial longhouse (canon). | canon |
| Grove area | 40 ha | Old white pines, some over 45 m. Nothing is built in the grove except the ceremonial longhouse. | INVENTED |
| Tallest structure | about 70 m | The one timber lookout (2030), held at about 1.5 times the pines (canon). | canon |
| Building cap | 5 storeys, ridge about 22 m | Canon. | canon |

### B. Land use of the council district (1,250 km²)

| Use | Reader line | Justification | Tag |
|---|---|---|---|
| Built-up city | 180 km² | As above. | INVENTED |
| Onondaga Lake | 12 km² | 7.6 km by 1.6 km. Our lake is 11.9 km² (ATTESTED). It has no islands (canon). | ATTESTED |
| Cooperative fields (Three Sisters, orchards of native plum and nut) | 420 km² | Allotted each spring by the clan mothers as use rights (canon), and never built on. | INVENTED |
| Managed forest and sugar bush | 560 km² | Seventh-generation forestry for mass timber, maple and woods-grown ginseng. | INVENTED |
| Wetland | 60 km² | The swamps north and east of the lake are kept unbuilt, as flood storage and for wild rice and fish. | INVENTED |
| Corridor rail, yards and lines | 18 km² | The corridor right of way outside the built-up area. | INVENTED |
| All | 1,250 km² | | |

### C. The ten districts (map tile B)

All ten rows add up to 1,600,000 people and 180 km². The district names are production English. Names in Onondaga
are left to consultants.

| # | District | Population | km² | Density /km² | Justification |
|---|---|---|---|---|---|
| 1 | Council Fire (council ground, Grand Council hall, record house, tally house, the grove) | 60,000 | 6 | 10,000 | The civic centre of the Confederacy. The open ground and the grove take land, so it is not the densest district. |
| 2 | Lake End (harbour, ferry piers, the main interchange) | 110,000 | 9 | 12,200 | The transport heart of the city, at the south-east end of the lake: waterfront rows over the piers and the interchange. |
| 3 | Salt Springs treaty quarter (east shore; business district) | 90,000 | 7 | 12,900 | Cooperative head offices, the third exchange desk, nation envoy houses and about 6,000 foreign residents. The densest district, because offices and lodgings stack on every floor. Site ATTESTED: the salt springs and Sainte-Marie de Gannentaha (1656-1658). |
| 4 | Long Market | 140,000 | 11 | 12,700 | The covered market street and the rows on either side, east of the council fire. |
| 5 | South Hill (university) | 120,000 | 11 | 10,900 | 45,000 students and the staff and clan houses around the quads. |
| 6 | Eastern Rows (to Limestone Creek, toward the Eastern Door) | 330,000 | 36 | 9,200 | The largest residential district, along the corridor rail to the east. |
| 7 | Creek Valley Rows (Onondaga Creek, south) | 220,000 | 24 | 9,200 | Rows on both sides of the creek greenway, climbing toward the old Onondaga town sites in the valley (ATTESTED). |
| 8 | Western Rows (south-west shore to Nine Mile Creek, toward the Western Door) | 300,000 | 34 | 8,800 | Residential rows along the lake's south-west shore and the corridor west. |
| 9 | West Shore Works (mass-timber works, freight yards, heat plant) | 80,000 | 20 | 4,000 | Industry and yards take most of the land, so this is the least dense district. |
| 10 | Outlet Rows (north-west, the Seneca River outlet) | 150,000 | 22 | 6,800 | The newest rows, at the lake outlet and the water route north, with lake parks between them. |
| | All | 1,600,000 | 180 | 8,900 | |

| Figure | Reader line | Justification | Tag |
|---|---|---|---|
| Lake End interchange, weekday passengers | 400,000 | About 1 in 10 of the city's 4.2 million daily trips passes the main hub. | INVENTED |
| Corridor trains at the evening peak | every 4 minutes each way | A regional and intercity trunk line like an S-Bahn trunk; it is the panel 6 rush in chapter 4. | INVENTED |
| University students | 45,000 | About 17 % of the city's own 20-29 band (about 259,000) and about 2.8 % of the Confederacy's 20-29 group (about 1.6 M) study at South Hill. | INVENTED |

### D. Age and life (tile C)

The pyramid uses nine ten-year bands, of every thousand people, with men on the left and women on the right. One person
in a thousand is 1,600 people.

| Band | Men (of 1,000) | Women (of 1,000) | Band total | Reader line | Justification |
|---|---|---|---|---|---|
| 0-9 | 65 | 62 | 127 (12.7 %) | 203,000 | About 20,000 births a year. Housing is a clan right and a whole house raises each child, so fertility is held near 1.8. Slightly more boys are born (ATTESTED biology). |
| 10-19 | 63 | 61 | 124 (12.4 %) | 198,000 | Born 2016-2025, at much the same fertility. |
| 20-29 | 80 | 82 | 162 (16.2 %) | 259,000 | The largest band: students and young workers from all five nations. |
| 30-39 | 76 | 78 | 154 (15.4 %) | 246,000 | Young families who stayed after study, often by marrying into an Onondaga clan house (matrilocal residence, ATTESTED custom). |
| 40-49 | 65 | 67 | 132 (13.2 %) | 211,000 | Born 1986-1995. |
| 50-59 | 56 | 59 | 115 (11.5 %) | 184,000 | Women outlive men from middle age (ATTESTED pattern). |
| 60-69 | 44 | 48 | 92 (9.2 %) | 147,000 | Many clan mothers are in this band. |
| 70-79 | 28 | 34 | 62 (6.2 %) | 99,000 | Elders live in their clan houses and are not sent to institutions. |
| 80+ | 12 | 20 | 32 (3.2 %) | 51,000 | Nearly twice as many women as men at the top. |
| All | 489 | 511 | 1,000 | 782,000 / 818,000 | 96 men to 100 women. |

| Life figure | Reader line | Justification | Tag |
|---|---|---|---|
| Median age | 36 years | Read from the pyramid. Our-world capitals of rich states sit at 37-42. | INVENTED |
| Life expectancy at birth | 82 years | A rich-world level. There are no car deaths, and the population never suffered the virgin-soil epidemics (the turning point). | INVENTED |
| Children per 10 women | 18 (a fertility rate of 1.8) | Higher than our rich-world capitals (1.1-1.5) because there is no housing cost and childcare is shared in the clan house, but below replacement because of universal schooling and women's control of land and work. | INVENTED |

### E. Who lives here (tile D)

**Nation of the mother (citizenship follows the mother's clan; canon), of every thousand residents:**

| Group | Of 1,000 | Reader line | Justification |
|---|---|---|---|
| Onondaga | 450 | 45 % | The host nation, but under half of its own capital, because the city is the Confederacy's. |
| Mohawk | 125 | 12.5 % | The most populous eastern nation, a short ride from the Eastern Door; ironwork cooperatives. |
| Seneca | 125 | 12.5 % | The most populous nation historically (ATTESTED), a short ride from the Western Door. |
| Oneida | 110 | 11 % | Next-door neighbours to the east. |
| Cayuga | 100 | 10 % | Next-door neighbours to the west. |
| Adopted citizens from neighbouring nations (Wendat, Anishinaabe, Lenape, Susquehannock, Erie, Neutral, Mahican, Abenaki, others) | 60 | 6 % | Adoption by a clan mother is how outsiders become citizens. It is an ATTESTED core custom: captives, families and whole groups were adopted in the 1600s-1700s. In this world adoption follows marriage, study and work rather than war. |
| Adopted citizens born in the coastal states (Québec, New England) | 26 | 2.6 % | Mostly through marriage into clan houses. |
| Foreign residents (treaty quarter only: envoys and contract households) | 4 | 0.4 % (about 6,000) | Envoy and contract households of the neighbouring nations, of Québec and New England, and Chinese ginseng buyers. They hold guest slabs and are not citizens. |
| All | 1,000 | 100 % | |

The Tuscarora (sixth nation, provisional, joined 1722 under Oneida sponsorship) are counted within the Oneida share until the map decides (docs/canon/haudenosaunee-timeline.md).

**Clans (of every thousand residents, shown as the nine clan plaques C1-C9):**

| Clan | Of 1,000 | Justification |
|---|---|---|
| Turtle | 210 | Turtle, Wolf and Bear are found in all five nations (ATTESTED), so they are the largest clans in a city of all five. |
| Wolf | 200 | As above. |
| Bear | 190 | As above. |
| Snipe | 80 | Onondaga, Seneca and Cayuga (best-attested lists; consultant check). |
| Beaver | 80 | Onondaga, Seneca and Cayuga. |
| Deer | 70 | Onondaga, Seneca and Cayuga. |
| Eel | 70 | Onondaga and Cayuga. |
| Heron | 50 | Seneca and Cayuga. |
| Hawk | 50 | Seneca, Onondaga and Cayuga. |
| All | 1,000 | Adoptees are counted in the clan that adopted them. The per-nation clan lists are those on the script board and are to be confirmed with Haudenosaunee advisers. |

### F. Languages (tile E; one bar of 1,000 beads)

**Language spoken at home:**

| Language | Sign | Of 1,000 | Reader line | Justification |
|---|---|---|---|---|
| Onondaga | COUNCIL FIRE | 430 | 43 % | Close to the share of Onondaga mothers. The house language is the mother's, because husbands move into their wives' clan houses (matrilocal, ATTESTED). |
| Mohawk | EASTERN DOOR + nation dot | 125 | 12.5 % | As for nation of the mother. |
| Seneca | WESTERN DOOR + nation dot | 120 | 12 % | A little under the Seneca share: some mixed houses use Onondaga. |
| Oneida | STANDING STONE | 105 | 10.5 % | As above. |
| Cayuga | GREAT SWAMP | 95 | 9.5 % | As above. |
| English | undyed cell, one sea-wave line | 40 | 4 % | Adoptees from New England and their children, and foreign households. |
| French | undyed cell, one river line | 20 | 2 % | Adoptees from Québec and Québec households. French traders and Jesuits have been on Onondaga Lake since 1654-1656 (ATTESTED). |
| Other Indigenous languages (Wendat, Anishinaabemowin, Lenape, Susquehannock, Mahican, Abenaki, Erie, others) | PEOPLE sign | 55 | 5.5 % | Kept at home by adopted families for one or two generations. |
| Chinese and others | undyed cell, EXCHANGE | 10 | 1 % | Ginseng and contract households. |
| All | | 1,000 | 100 % | |

**Can speak (of every thousand residents; people speak several):**

| Language | Of 1,000 | Reader line | Justification |
|---|---|---|---|
| Onondaga | 820 | 82 % | The city's schools teach in Onondaga. Each nation's language is taught as well, and the Mohawk, Oneida, Onondaga, Cayuga and Seneca languages are related (ATTESTED Northern Iroquoian family). |
| English | 610 | 61 % | The second language of trade, the treaty ports and every hub (canon English line). |
| Mohawk | 260 | 26 % | Home speakers plus Eastern Door trade and marriage. |
| Seneca | 230 | 23 % | Home speakers plus Western Door trade and marriage. |
| Oneida | 210 | 21 % | Close to Mohawk (ATTESTED), so it is widely understood. |
| Cayuga | 200 | 20 % | |
| French | 150 | 15 % | The Québec trade, Onguiaahra hydro exports and the St Lawrence posts. |

### G. How people move (tile F; one bar of 1,000 beads)

| Mode | Sign | Of 1,000 trips | Reader line | Justification |
|---|---|---|---|---|
| Walking | PATH | 310 | 31 % | Each block has its hearth hall, shops and school within a few rows. Walking cities like Vienna and Tokyo reach 25-35 %. |
| Tram (city lines) | TRAM | 280 | 28 % | A tram in every east-west street (canon), free to citizens (canon). Vienna's public transport share is about 30 %. |
| Bicycle and cargo trike | BICYCLE | 190 | 19 % | A flat lake plain and greenways. Winter cuts the share, but winter-cycling cities like Oulu still reach about 20 % (ATTESTED). |
| Corridor rail (regional and intercity) | TRAM, long-line mark | 90 | 9 % | Commuters along the 32 km band and to the neighbouring nations. |
| On-call electric vans (elders, clinics, goods) | VAN | 70 | 7 % | The no-car city's shared vans, dispatched by the clan houses and clinics. |
| Ferry | FERRY | 30 | 3 % | Cross-lake and outlet services. |
| Winter tracked shuttles and skis | WINTER SHUTTLE | 30 | 3 % | Only from December to March. The annual average is low, but in January it is about 10 %. |
| All | | 1,000 | 100 % | No private cars (canon). |

| Figure | Reader line | Justification | Tag |
|---|---|---|---|
| Trips per day | 4,200,000 | 2.6 trips per person, a little above European cities (about 2.5-3), with no car trips. | INVENTED |
| Freight by rail | 700 of 1,000 tonnes (70 %) | The corridor and the north line to Lake Ontario; no trucks. | INVENTED |
| Freight by water | 200 of 1,000 (20 %) | Barges on the Seneca and Oswego route to Lake Ontario (the route is ATTESTED). | INVENTED |
| Freight by cargo trike and robot | 100 of 1,000 (10 %) | The last kilometre. | INVENTED |

### H. Climate of 2035 by month (tile G)

**Basis:** our-world normals for Syracuse (NOAA 1991-2020, rounded, ATTESTED within a degree), with every temperature
raised 0.6 °C for 2035 warming and snowfall cut 10 %, all INVENTED adjustments. There is no urban heat-island correction
up or down: the city has no asphalt, but it does have district heat. Rain is unchanged. Each month is a column with a
SUN DISC bar for the high, a CRESCENT MOON bar for the low (below the freezing thread when below zero), RAIN strands and
SNOW rings. Along the bottom runs the ceremonial year from the canon calendar (computed new moons).

| Month | High °C | Low °C | Rain and melted snow, mm | Snow, cm | Ceremonial year (canon) |
|---|---|---|---|---|---|
| Jan | 0 | -8 | 66 | 85 | Midwinter, about 14 Jan (or the February moon); lake ice |
| Feb | 2 | -7 | 56 | 68 | |
| Mar | 7 | -3 | 74 | 41 | Maple (sap run) |
| Apr | 15 | 3 | 86 | 9 | 8 Apr new moon: end of the sap run |
| May | 22 | 9 | 84 | 0 | Planting (new moon 7 May; chapter 4 is 8 May) |
| Jun | 26 | 15 | 97 | 0 | Strawberry |
| Jul | 29 | 17 | 99 | 0 | |
| Aug | 28 | 17 | 86 | 0 | Green Corn from late August |
| Sep | 24 | 13 | 94 | 0 | Green Corn |
| Oct | 17 | 6 | 94 | 2 | Harvest |
| Nov | 10 | 2 | 84 | 20 | |
| Dec | 3 | -4 | 74 | 67 | |

| Figure | Reader line | Justification | Tag |
|---|---|---|---|
| Precipitation in the year | 994 mm | Sum of the months, spread evenly across the year, which is typical of the Great Lakes climate. | ATTESTED basis |
| Snowfall in the year | 292 cm | Lake-effect snow off Lake Ontario. Our Syracuse averages about 320 cm, the most of any large city in our United States (ATTESTED). | INVENTED (adjusted) |
| Frost-free season | about 165 days, early May to mid-October | Planting follows the last frost, and Harvest comes before the first. This is why the ceremonial year sits where it does. | ATTESTED pattern |
| Lake ice | about 6 weeks in most winters | The shallow lake freezes in a cold January and February. | INVENTED |
| Mean temperature of the year | 10 °C | From the table. | INVENTED (adjusted) |
| Sunrise and sunset, 8 May 2035 (standard time) | 4:49 and 19:13 | Computed for 43.05 N, 76.15 W. The Confederacy keeps standard time all year. | INVENTED (rule), computed |

### I. Elevation (tile H, a south-to-north section through the council fire)

| Figure | Reader line | Justification | Tag |
|---|---|---|---|
| Southern hills, highest point in the district | about 520 m | The Pompey hills on the edge of the Allegheny plateau. | ATTESTED (approx.) |
| Onondaga escarpment | about 200 m | The limestone ridge that bounds the lowland to the south. | ATTESTED (approx.) |
| University on the south hill, top | 185 m | | ATTESTED (approx.) |
| Council ground | 125 m | Just above the old shoreline, south-east of the lake. | INVENTED (siting) |
| Lake End quays (city datum) | 112 m | 1.5 m above the mean lake. | INVENTED |
| Onondaga Lake, surface | 111 m | Our lake: about 110.6 m (363 ft). | ATTESTED |
| Onondaga Lake, deepest point | 19 m below the surface (92 m) | Our lake: about 19.5 m. | ATTESTED |
| Oneida Lake, surface (for comparison) | 112 m | | ATTESTED |
| Lake Ontario, surface (the water route's end) | 75 m | | ATTESTED |
| Block ridges | about 22 m above the street | 5-storey cap. | canon |
| Old white pines in the grove | 45-50 m | Eastern white pine reaches 50 m and more in old growth (ATTESTED). | ATTESTED species |
| Timber lookout | about 70 m | Canon (at most about 1.5 times the pines). | canon |

## 4. QA watch list for the built board
- There are no Arabic digits or Latin letters inside the in-world layer. They appear only in the small grey reader
  lines, and the reader line never stands alone.
- Bead numerals follow script_spec.json exactly. Thousands knots appear only in numbers of five digits or more. There is
  no minus sign: below-freezing values hang under the freezing thread.
- No Hiawatha or Two Row band is used as a label or a frame. Borders use only purple-and-white bead rows and linked
  diamonds. There is no Greek key, no skyline motif, and no white pine, which is reserved for liveries and rigid plaques.
- Clan plaques are smooth silhouettes, and the turtle is plain. There are no antlers, masks or condolence strings.
- The map shows ONE sacred zone (the W22 grove mark beside the council fire), the lake with no islands, and the corridor
  line running out at both doors.
- The totals check: the districts add up to 1,600,000 and 180 km²; the land use adds up to 1,250 km²; the pyramid, the
  nations, the clans, the home languages and the modes each add up to 1,000.
