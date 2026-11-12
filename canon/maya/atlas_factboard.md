# Maya: city fact board for Ichkaansiho', 2035 (atlas chapter 3, code-drawn)

Expert panel, 25 Oct 2026: Maya archaeologist and epigrapher (numerals, T'Hó), demographer, urban planner, transport
engineer, karst hydrologist, climatologist, production designer, cartographer. This file is the data for a CODE-DRAWN
board, like `canon/maya/script_board.png`. It is never rendered by an image model. Proposed builder:
`scripts/script_boards/maya_factboard.py`, reusing `scripts/script_boards/maya.py` and the signs in `canon/maya/glyphs/`
(num_00 to num_19, emblem_ichkaansiho, the Haab' month signs, day_akbal, day_kawak, day_kaban, KIN, HA, CHEN, BIH,
pic_metro, pic_sakbe, pic_water, pic_cenote, pic_heat). Output: `canon/maya/factboard.png`, 3840x2160, lime-cream ground
#EDE3CF, palette and colour rules from `canon/maya/script_spec.json`.

Tags: **ATTESTED** = a real figure, a real place or a real fact of our world (approximate where marked). **INVENTED** = a
2035 figure the panel reasoned out; the one-line justification is the reasoning. Everything agrees with docs/canon/maya.md
(6 million; garden towers of 10-25 storeys in clusters with grey forest between; no private cars; the 50-litre ja'
ration; heat hours 11:00-16:00; a drought year; one sacred zone) and with the atlas prose in canon/maya/atlas_ch1-4.md.

## 1. How numbers are written on the board

- **In-world line (large): bar-and-dot, shell zero, pure base 20, places stacked bottom-up** (script_spec.json). A dot is
  1, a bar is 5, the shell is 0; each place holds 0-19; the lowest place is at the bottom. Counts use pure base 20
  (1, 20, 400, 8,000, 160,000, 3,200,000), as in the Yucatec number words *hun, k'aal, bak', pik, kalab, k'inchil*
  (ATTESTED in the colonial dictionaries); the 18 in the third place belongs to the Long Count only and is never used here.
  Numerals standing alone or above a sign use horizontal bars; at least half a numeral of space between places.
- **Code used in this file (for the builder, never drawn):** places are listed TOP place first, separated by `/`;
  `3b2d` = three bars and two dots (17), `2b` = 10, `4d` = 4, `sh` = shell (0). Example: 6,000,000 = `1d / 3b2d / 2b / sh / sh / sh`.
- **Shares are counted "of every bak'" (400), INVENTED convention on an ATTESTED number word.** 400 is the natural
  whole of a base-20 count (two places, 1/sh/sh). 1 in 400 = 0.25 %, so every share below converts exactly to a
  percentage on the reader line. All share bars on the board are 400 cells (20 x 20).
- **No fractions:** a smaller unit instead (centimetres, "children per 10 women").
- **Reader line (small, out-of-world): plain Arabic digits** with a short English label in DejaVu Sans, caption grey,
  at most 40 % of the numeral height, under every block. Like the Bible captions it is a reader's aid, not in-world text;
  the in-world Spanish line of the signage rules is not used on this board (it is a League statistics plate, not a sign).
- **Unit signs.** Existing: K'IN (day, daytime high), day_akbal (night: Ak'b'al = darkness, ATTESTED; night low),
  day_kawak (storm: rain), day_kaban (earth: land area), HA (water, the water table), CHEN (well: cenote, lens),
  pic_metro / pic_sakbe / pic_water, the Haab' month signs (climate columns; Wayeb' in its red frame).
  New signs to add (INVENTED type designs, epigrapher to check): WINIK person (the attested logogram for "person" and
  "twenty"), WITZ hill (height above the sea; attested logogram), a speech scroll (language; attested iconography),
  footprints (walking; attested in the codices), and three pictograms in the existing pictogram style: bicycle, bus,
  tricycle taxi.

## 2. Board layout (3840x2160, eight tiles)

| Tile | Position | Content |
|---|---|---|
| A | top left | Emblem glyph of Ichkaansiho' (K'UH + AJAW + five hills), population, areas, densities, towers |
| B | top centre, double width | District map (code-drawn schematic: north coast, the 12 districts as numbered cells, sakbej radials, the sacred zone as one jade dot in T'Hó, the arc of the Ring of Cenotes across the south) + district table |
| C | top right | Age pyramid by sex, nine ten-year bands, of every 400 people, plus four life figures |
| D | bottom left | Languages spoken at home, one bar of 400 cells, plus three "also speak" figures |
| E | bottom centre left | How people move: trips by mode, one bar of 400 cells, plus the three daily peaks |
| F | bottom centre right | Climate of the year 11 Eb' by Haab' month: high, low, rain against the normal rain (ghost bars) |
| G | bottom right | North-south section from the sea to the Puuc: ground, towers, water table, freshwater lens, halocline |
| H | bottom strip | Key to the numerals (dot, bar, shell, place stacking, "of every bak'") |

District numbers on the map are bar-and-dot 1-12. Only Ichkaansiho' has a place sign in the inventory; the eleven
district names appear on the reader line only until the epigrapher adds their signs (signs not in the inventory do not
exist yet, script_spec.json).

## 3. The figures

### A. Headline (tile A)

| Figure | Bar-and-dot | Reader line | Justification | Tag |
|---|---|---|---|---|
| Population | `1d / 3b2d / 2b / sh / sh / sh` | 6,000,000 | Canon. 5.72 million at the k'atun-ending census of 13.1.0.0.0 (7 Sep 2032), grown 1.6 % a year by highland and rural migration in the drought. | canon / INVENTED (census) |
| Urban footprint | `2d / 2b / sh` | 1,000 km² | The continuous city including the forest corridors and cenote parks inside it; roughly a 36 km circle, from the Tecoh edge to the Komchén corridor, plus the 30 km coast strip to Chicxulub. | INVENTED |
| Built land | `1d / 2b2d / sh` | 640 km² | Footprint minus 360 km² of forest corridors and cenote parks (36 %): the garden-city rule keeps grey forest between clusters (canon scale rule). | INVENTED |
| Capital district (city-state core) | `1b1d / 2b / sh` | 2,600 km² | Footprint 1,000 + milpa and henequen 700 + forest reserve held as the Chaak share 600 + coast, lagoon, mangrove and salt pans 300. | INVENTED |
| Density on the footprint | `3b / sh / sh` | 6,000 per km² | 6,000,000 / 1,000. A mid-density city: towers in clusters, low blocks and forest, not a continuous tower field. | INVENTED |
| Density on built land | `1d / 3d / 1b3d / 3b` | 9,375 per km² | 6,000,000 / 640; the figure a visitor feels in the streets. | INVENTED |
| Density in tower clusters | `3d / 1b4d / 3b / sh` | about 27,900 per km² | 2.9 million tower residents on 104 km² of cluster land, the level of a dense public-housing estate. | INVENTED |
| Garden towers (10-25 storeys) | `3b1d / sh / sh` | about 6,400 | 2.9 million tower residents / about 450 per tower (17 storeys average, about 8 flats a floor on stepped plates, 3.4 people a flat). | INVENTED |
| Tower clusters | `2d / 1d / sh` | about 820 | About 8 towers per cluster; on a 1,000 km² footprint that is one cluster per 1.2 km² (a cluster every 500-700 m along each sakbej line, matching "every few hundred metres" in the scale rule). | INVENTED |
| Households | `2b1d / sh / 2b2d / 2b / sh` | 1,765,000 | 6,000,000 / 3.4 people per household (written 34 people per 10 households); our Yucatán today is about 3.5. | INVENTED (basis ATTESTED approx.) |

Housing split (INVENTED, consistent with the above): 2.9 million in garden towers (104 km²), 2.6 million in 3-6 storey
colonnaded blocks (300 km², 8,670 per km²), 0.5 million in courtyard houses of the old core and absorbed villages
(116 km²); 120 km² of built land is non-residential (harbour, industry, water works, data halls, interchange, markets,
university). 104 + 300 + 116 + 120 = 640 km².

### B. The twelve districts (tile B; map numbers 1-12)

Names are real toponyms of the Mérida area of our world (ATTESTED), used here for the 2035 districts; their extents,
roles and figures are INVENTED. Totals check: 6,000,000 people, 1,000 km².

| No. | District | Role | Population | Bar-and-dot | Area km² | Density per km² | Justification |
|---|---|---|---|---|---|---|---|
| 1 (`1d`) | T'Hó | old core, the one sacred zone, the civic district (League hall, water court, draw-rights exchange) | 300,000 | `1d / 3b2d / 2b / sh / sh` | 25 | 12,000 | The pre-1542 city; courtyard houses and low blocks keep the height down round the platform, so the core holds fewer people than its fame suggests. |
| 2 (`2d`) | K'iwik | market district (k'íiwik = market, plaza) | 240,000 | `1d / 2b / sh / sh / sh` | 15 | 16,000 | Dense 4-6 storey blocks over the dawn and dusk market halls east of the core. |
| 3 (`3d`) | Chuburná | business district: trading houses in the tallest towers | 420,000 | `2d / 2b2d / 2b / sh / sh` | 45 | 9,333 | Trading houses fill the lower floors and flats the upper terraces; most towers here reach the 25-storey cap, the tallest cluster in the city. |
| 4 (`4d`) | Itzimná | main interchange; middle income | 600,000 | `3d / 3b / sh / sh / sh` | 60 | 10,000 | Three sakbej trunk lines and four metro lines meet here; towers cluster on the stations. |
| 5 (`1b`) | Cholul | university quarter | 450,000 | `2d / 3b1d / 1b / sh / sh` | 70 | 6,429 | Low colonnaded halls and student blocks; many short-stay residents. |
| 6 (`1b1d`) | Temozón | high income: garden courts, 10-14 storey towers | 300,000 | `1d / 3b2d / 2b / sh / sh` | 90 | 3,333 | Wealth shows as courts, shade and private cisterns, not as height; the lowest density inside the ring. |
| 7 (`1b2d`) | Caucel | middle income: tower clusters round cenote parks | 900,000 | `1b / 2b2d / 2b / sh / sh` | 110 | 8,182 | The largest middle-income district; every cluster faces a cenote park or a forest strip. |
| 8 (`1b3d`) | Kanasín | low income: the densest tower district | 1,050,000 | `1b1d / 2b1d / 1b / sh / sh` | 85 | 12,353 | Close-set 20-25 storey towers and shared water points; the drought cooperatives are strongest here. |
| 9 (`1b4d`) | Umán | industry: cordage, composite hulls, solar works | 620,000 | `3d / 3b2d / 2b / sh / sh` | 110 | 5,636 | The south-west rail and road freight gate; workshops below, housing clusters around. |
| 10 (`2b`) | Tecoh | the dry edge: data halls, monitoring wells | 380,000 | `2d / 1b2d / 2b / sh / sh` | 150 | 2,533 | Where towers meet failed milpa; data halls ring a deep cenote (canon); lowest built share. |
| 11 (`2b1d`) | Komchén-Dzibilchaltún | north corridor between city and sea | 400,000 | `2d / 2b / sh / sh / sh` | 120 | 3,333 | Clusters strung along the north sakbej to the coast. |
| 12 (`2b2d`) | Chicxulub | harbour, desalination and wastewater works, salt pans | 340,000 | `2d / 2d / 2b / sh / sh` | 120 | 2,833 | The city's sea gate and water works on the coast, 35 km north of T'Hó. |
| | **Total** | | **6,000,000** | `1d / 3b2d / 2b / sh / sh / sh` | **1000** | **6,000** | |

### C. Age and life (tile C; of every 400 people)

| Age band | Women | Men | Both | Bar-and-dot (both) | Reader line |
|---|---|---|---|---|---|
| 0-9 | 27 (`1d / 1b2d`) | 29 (`1d / 1b4d`) | 56 | `2d / 3b1d` | 14 % |
| 10-19 | 28 (`1d / 1b3d`) | 30 (`1d / 2b`) | 58 | `2d / 3b3d` | 14.5 % |
| 20-29 | 32 (`1d / 2b2d`) | 32 (`1d / 2b2d`) | 64 | `3d / 4d` | 16 % |
| 30-39 | 31 (`1d / 2b1d`) | 31 (`1d / 2b1d`) | 62 | `3d / 2d` | 15.5 % |
| 40-49 | 27 (`1d / 1b2d`) | 27 (`1d / 1b2d`) | 54 | `2d / 2b4d` | 13.5 % |
| 50-59 | 23 (`1d / 3d`) | 21 (`1d / 1d`) | 44 | `2d / 4d` | 11 % |
| 60-69 | 17 (`3b2d`) | 15 (`3b`) | 32 | `1d / 2b2d` | 8 % |
| 70-79 | 11 (`2b1d`) | 9 (`1b4d`) | 20 | `1d / sh` | 5 % |
| 80+ | 7 (`1b2d`) | 3 (`3d`) | 10 | `2b` | 2.5 % |
| total | 203 | 197 | 400 | `1d / sh / sh` | women 50.75 %, men 49.25 % |

Justification (INVENTED): a League past its demographic transition but younger than our Europe; the 20-39 bulge is
migration into the capital (highland families and rural drought cooperatives); men outnumber women among children
(sex ratio at birth, ATTESTED biology) and women outnumber men from 50 (longer female life).

| Figure | Bar-and-dot | Reader line | Justification | Tag |
|---|---|---|---|---|
| Median age | `1d / 2b3d` | 33 years | Read off the pyramid: the 200th person of 400 falls in the 30-39 band. | INVENTED |
| Life expectancy at birth | `3d / 3b3d` | 78 years (women 81, men 75) | Universal clinics, no car crashes; held below 80 by heat illness in drought years (the heat clinic, interiors grid). | INVENTED |
| Children per 10 women | `3b4d` | fertility 1.9 | Just below replacement, as in most of our Latin America by 2035; written per 10 women because the board has no fractions. | INVENTED |
| People aged 60 and over, of 400 | `3d / 2d` | 15.5 % | 32 + 20 + 10 from the pyramid; the elders on the hammock terraces of chapter 3. | INVENTED |

### D. Languages spoken at home (tile D; one bar of 400 cells)

| Language | Of 400 | Bar-and-dot | Reader line | Justification |
|---|---|---|---|---|
| Yucatec Maya | 200 | `2b / sh` | 50 % | The capital's own language and the League's lingua franca; half the city speaks it at home even after a century of migration. |
| Spanish | 56 | `2d / 3b1d` | 14 % | Mexican residents and mixed families, Cubans, Spanish-speaking traders; also the second line of every sign (canon). |
| K'iche' | 52 | `2d / 2b2d` | 13 % | Q'umarkaj is a member kingdom; the highland migration (drought plus jobs) makes K'iche' the third language; with the next two rows it matches "one woman in five in highland dress" (canon). |
| Kaqchikel | 12 | `2b2d` | 3 % | Iximche', the other highland member on the map. |
| Other highland Mayan (Mam, Q'eqchi', Tz'utujil, Poqomam) | 16 | `3b1d` | 4 % | Smaller highland communities. |
| Ch'ol, Tseltal, Tsotsil (Chiapas) | 20 | `1d / sh` | 5 % | The western lowland and Chiapas members of the League. |
| Chontal, Itza', Mopan | 12 | `2b2d` | 3 % | The cacao coast (Chontalpa) and the Petén around Nojpetén. |
| Caribbean English and French creoles | 12 | `2b2d` | 3 % | Jamaican and Haitian dock and hotel families of the Caribbean trade (map: Caribbean and Atlantic trade route). |
| Cantonese | 8 | `1b3d` | 2 % | Traders of the Pacific route from Canton (map); a small trading-house community, not a default. |
| Others (English of Columbia and Upper Canada, Portuguese, Dutch, French) | 12 | `2b2d` | 3 % | Treaty-port traders, grain buyers, diplomats and students. |
| total | 400 | `1d / sh / sh` | 100 % | |

| Also speak (any level) | Of 400 | Bar-and-dot | Reader line | Justification |
|---|---|---|---|---|
| Yucatec | 376 | `3b3d / 3b1d` | 94 % | School language and the language of the ledgers and courts; most migrants learn it within a generation. |
| Spanish | 244 | `2b2d / 4d` | 61 % | Taught from age 8 as the neighbour language (Mexico is the League's largest neighbour) and the sign second line. |
| K'iche' | 60 | `3d / sh` | 15 % | Home speakers plus a small number of second-language speakers through marriage and trade. |

All shares INVENTED. Real anchor (ATTESTED): Yucatec Maya has about 800,000 speakers in our world and K'iche' about a
million; in a never-conquered League both would be majority languages in their own regions.

### E. How people move (tile E; one bar of 400 cells, all trips on a working day)

| Mode | Of 400 | Bar-and-dot | Reader line | Justification |
|---|---|---|---|---|
| Walking | 100 | `1b / sh` | 25 % | Shaded colonnades on every street and the dawn-and-dusk day make short walks the norm. |
| Bicycle and e-bike | 56 | `2d / 3b1d` | 14 % | A dead-flat city (ATTESTED topography); limited by heat, so mostly in the two cool shifts. |
| Tricycle taxi | 36 | `1d / 3b1d` | 9 % | The last-kilometre mode of the garden city (canon vehicle). |
| Sakbej metro (elevated) | 120 | `1b1d / sh` | 30 % | The backbone: 7 lines, about 240 km, all on white viaducts. No tunnels: the aquifer is 8 m below the street and the karst is the city's water supply (ATTESTED hydrology). |
| Regional sakbej trains | 16 | `3b1d` | 4 % | Commuters from Maní, Motul and the coast; same viaducts, longer trains. |
| Electric bus | 56 | `2d / 3b1d` | 14 % | Ground-level feeders between clusters on the white roads. |
| Other (shared vans, freight rides, ferries at the coast) | 16 | `3b1d` | 4 % | Small remainder. |
| Private car | (empty cell) | none | 0 % | Canon: no private cars. The board shows an empty cell, never a shell, because nothing is counted. |

| Figure | Bar-and-dot | Reader line | Justification | Tag |
|---|---|---|---|---|
| Trips a working day | `4d / 3b2d / 2b / sh / sh / sh` | 15,600,000 | 6 million x 2.6 trips; fewer than a car city because the day is split by the heat hours. | INVENTED |
| Dawn peak, 05:00-06:30, of 400 daily trips | `3d / 3b1d` | 19 % | Dawn shift starts at 05:00 and schools at 06:30 (canon heat hours). | INVENTED |
| Heat-hours rush, 10:15-11:00, of 400 | `3d / sh` | 15 % | The new rush: everyone outdoors goes in or home before 11:00 (chapter 4, panel 4). | INVENTED |
| Second morning, 16:00-17:30, of 400 | `4d / 4d` | 21 % | Heat hours end; evening shift starts at 17:00; markets reopen. The largest peak. | INVENTED |
| Water convoy tanker runs a day | `1b1d / sh / sh` | about 2,400 | Desalinated water from Chicxulub to district tanks without mains pressure in the drought rota. | INVENTED |

### F. Climate of the year 11 Eb' (28 Mar 2035 to 26 Mar 2036), by Haab' month (tile F)

Columns follow the Haab' months of the year that begins on 0 Pop = 28 Mar 2035 (canon), 18 months of 20 days and the
five Wayeb' days in a red frame. Because the Haab' has no leap day, the Gregorian dates shift a day after 29 Feb 2036.
Normals (ATTESTED approx., Mérida, 1981-2010 type values): highs 29 °C in January to 36 °C in May, lows 18-24 °C, about
950 mm of rain, 80 % of it from June to October. The drought year (INVENTED): rain at 53 % of normal, which is the
reduction reconstructed for the Terminal Classic droughts from Lake Chichancanab sediments (about 41-54 %, ATTESTED
research figure) — the League's AI and day-keepers are reading exactly this match; highs +1.3 °C in the dry season and
+1.8 °C in the failed rains (less cloud), lows +0.8 °C.

| No. | Haab' month | Dates | Mean high °C | Mean low °C | Rain mm | Normal rain mm | Bar-and-dot (high / low / rain) |
|---|---|---|---|---|---|---|---|
| 1 | Pop | 28 Mar-16 Apr | 36 | 22 | 6 | 15 | `1d / 3b1d` ; `1d / 2d` ; `1b1d` |
| 2 | Wo' | 17 Apr-6 May | 37 | 23 | 7 | 24 | `1d / 3b2d` ; `1d / 3d` ; `1b2d` |
| 3 | Sip | 7 May-26 May | 37 | 24 | 12 | 46 | `1d / 3b2d` ; `1d / 4d` ; `2b2d` |
| 4 | Sotz' | 27 May-15 Jun | 37 | 24 | 29 | 85 | `1d / 3b2d` ; `1d / 4d` ; `1d / 1b4d` |
| 5 | Sek | 16 Jun-5 Jul | 37 | 24 | 36 | 96 | `1d / 3b2d` ; `1d / 4d` ; `1d / 3b1d` |
| 6 | Xul | 6 Jul-25 Jul | 36 | 24 | 41 | 90 | `1d / 3b1d` ; `1d / 4d` ; `2d / 1d` |
| 7 | Yaxk'in | 26 Jul-14 Aug | 36 | 24 | 44 | 91 | `1d / 3b1d` ; `1d / 4d` ; `2d / 4d` |
| 8 | Mol | 15 Aug-3 Sep | 36 | 24 | 51 | 94 | `1d / 3b1d` ; `1d / 4d` ; `2d / 2b1d` |
| 9 | Ch'en | 4 Sep-23 Sep | 35 | 24 | 84 | 112 | `1d / 3b` ; `1d / 4d` ; `4d / 4d` |
| 10 | Yax | 24 Sep-13 Oct | 34 | 23 | 56 | 83 | `1d / 2b4d` ; `1d / 3d` ; `2d / 3b1d` |
| 11 | Sak | 14 Oct-2 Nov | 33 | 22 | 38 | 64 | `1d / 2b3d` ; `1d / 2d` ; `1d / 3b3d` |
| 12 | Keh | 3 Nov-22 Nov | 31 | 21 | 16 | 27 | `1d / 2b1d` ; `1d / 1d` ; `3b1d` |
| 13 | Mak | 23 Nov-12 Dec | 31 | 20 | 16 | 24 | `1d / 2b1d` ; `1d / sh` ; `3b1d` |
| 14 | K'ank'in | 13 Dec-1 Jan | 30 | 19 | 15 | 21 | `1d / 2b` ; `3b4d` ; `3b` |
| 15 | Muwan | 2 Jan-21 Jan 2036 | 30 | 18 | 17 | 24 | `1d / 2b` ; `3b3d` ; `3b2d` |
| 16 | Pax | 22 Jan-10 Feb 2036 | 31 | 19 | 15 | 21 | `1d / 2b1d` ; `3b4d` ; `3b` |
| 17 | K'ayab' | 11 Feb-1 Mar 2036 | 32 | 19 | 12 | 18 | `1d / 2b2d` ; `3b4d` ; `2b2d` |
| 18 | Kumk'u | 2 Mar-21 Mar 2036 | 34 | 20 | 10 | 14 | `1d / 2b4d` ; `1d / sh` ; `2b` |
| - | Wayeb' | 22 Mar-26 Mar 2036 | 34 | 20 | 2 | 4 | `1d / 2b4d` ; `1d / sh` ; `2d` |

| Figure | Bar-and-dot | Reader line | Justification | Tag |
|---|---|---|---|---|
| Rain in the year 11 Eb' | `1d / 1b / 1b2d` | 507 mm | Sum of the columns; the normal sum is 953 mm, so the year has 53 % of normal rain. | INVENTED (normals ATTESTED approx.) |
| Normal rain | `2d / 1b2d / 2b3d` | 953 mm | Shown as ghost bars behind each month. | ATTESTED approx. |
| Hottest day | `2d / 4d` | 44 °C, 23 May 2035 (2 Lamat 16 Sip) | Late May, before the rains, is the hottest time in our Mérida too; 44 °C is a few degrees above the usual May peak. | INVENTED (season ATTESTED) |
| Days with the maize heat leaf (heat hours) | `1b / 3b3d` | 118 days | Heat index above about 40 °C (canon threshold) on 118 of the 160 days from 0 Wo' to 19 Ch'en (17 Apr to 23 Sep). | INVENTED |
| First soaking rain | 13.1.2.15.7 as a Long Count, Tzolk'in and Haab' date (date format, script_spec.json) | 1 Jul 2035 (2 Manik' 15 Sek) | Five weeks late: in a normal year the rains start in late May or early June. Written as a date, not a count. | INVENTED |

### G. Elevation, the water table and the lens (tile G; a north-south section from the sea to the Puuc)

| Figure | Bar-and-dot | Reader line | Justification | Tag |
|---|---|---|---|---|
| Sea, lagoon and salt pans at Chicxulub | `sh` | 0 m | The north coast: a sand bar, a mangrove lagoon (ciénaga) and salt pans. | ATTESTED |
| Distance T'Hó to the sea | `1d / 3b` | about 35 km | Mérida to Progreso and Chicxulub Puerto. | ATTESTED approx. |
| Pier length at Chicxulub | `1b1d` | about 6 km | The Yucatán shelf is so shallow that our Progreso pier runs about 6.5 km out to reach ship depth; the League built the same kind of pier. | ATTESTED basis / INVENTED pier |
| City datum, the plaza of T'Hó | `1b4d` | 9 m | Central Mérida stands about 9-10 m above sea level; the plain rises about 1 m every 4 km inland. | ATTESTED approx. |
| Top of the sacred platform | `3b2d` | 17 m | An 8 m platform, the scale of the great T'Hó mounds the Spanish quarried in our world. | INVENTED (mounds ATTESTED) |
| Summit temple roof | `1d / 2b` | 30 m | One small temple on a 9 m stepped base on the platform; nothing in the core may stand taller within 500 m. | INVENTED |
| Sakbej viaduct deck | `2b2d` | 12 m above the street | Clears the 3-6 storey blocks' lower floors and the bus roads below. | INVENTED |
| Tallest tower top | `4d / 1b1d` | about 86 m above the plain | 25 storeys (the canon cap) at 3.3 m (83 m) plus the one-storey pierced roof screen, as in the city kit; the tallest stand in Chuburná. (Was about 100 m: 3.7 m storeys and a 7 m lattice crest, superseded by the city kit of 31 Oct 2026; continuity ruling 1 Nov 2026. The drawn fact board was redrawn with 86 m on 10 Nov 2026.) | canon / INVENTED (height) |
| Ground at the Tecoh edge | `1d / sh` | about 16.5 m | 30 km south of T'Hó on the rising plain (1 m per 4 km above T'Hó's 9 m). | ATTESTED approx. |
| Ring of Cenotes, radius | `4d / 1b` | about 85 km from Chicxulub | The arc of sinkholes over the buried rim of the Chicxulub crater (about 180 km wide); it passes about 40 km south-east of T'Hó at Homún and Cuzamá. | ATTESTED approx. |
| Puuc ridge (Sierrita de Ticul), crest | `1b2d / 2b` | about 150 m | The only hills of the north, about 90 km south; the dry-plain views never show them. | ATTESTED approx. |
| Water table at T'Hó, long-term mean | `1b2d / sh` | 140 cm above sea level | The freshwater lens stands only a metre or two above the sea this far inland (ATTESTED order of magnitude); the mean is the League ledger's. | INVENTED (value) |
| Water table at T'Hó, 2035 low | `4d / sh` | 80 cm above sea level (in Sotz', before the rains) | Drought plus the pumping cone of 6 million: 60 cm lost. In the cenotes this is the pale band of bare rock above the water. | INVENTED |
| Depth to water below the plaza, 2035 low | `2d / 1d / sh` | 820 cm | 9 m datum minus 0.8 m: why every cenote shows water far down. | INVENTED (basis ATTESTED) |
| Freshwater lens below sea level, mean | `2d / 3b1d` | about 56 m | Ghyben-Herzberg rule (ATTESTED physics): about 40 m of fresh water below sea level for every metre of head; 1.4 m x 40. | INVENTED (value) |
| Freshwater lens below sea level, 2035 low | `1d / 2b2d` | about 32 m (steady-state estimate) | 0.8 m x 40: the lens has lost almost half its depth, so salt rises toward the wells (upconing, canon). The real response lags; the ledger shows the steady state. | INVENTED |

| Water figure | Bar-and-dot | Reader line | Justification | Tag |
|---|---|---|---|---|
| Household ration, all residents | `1d / 3b2d / 2b / sh / sh` | 300,000 m³ a day | 50 l (canon) x 6,000,000. | canon / INVENTED |
| City draw cap set by the Aquifer Commission | `4d / 3b2d / 2b / sh / sh` | 780,000 m³ a day (130 l a person, all uses) | Ration, billed use above it, services and industry; about a third of what a car-and-lawn city of 6 million draws in our world. | INVENTED |
| From the lens | `2d / 3b1d / 1b / sh / sh` | 450,000 m³ a day (58 %) | The capital's share of the lens after the Chaak share is set aside. | INVENTED |
| Desalinated at Chicxulub | `2d / 1d / 1b / sh / sh` | 330,000 m³ a day (42 %) | Coastal works first (canon allocation rule); piped 35 km south and topped up by tanker convoys. | INVENTED |

## 4. QA watch list for the built board
- No Arabic digits or Latin letters inside the in-world layer; they appear only on the small grey reader lines.
- Bars horizontal for stand-alone numerals; places stacked bottom-up with half a numeral of space; shell only for an
  empty place inside a number, an empty cell (no shell) for "none" (private cars).
- Pure base 20 everywhere (no 18 in the third place): 400 = 1/sh/sh, 8,000 = 1/sh/sh/sh.
- Borders use only solid stepped triangles from ornament_ref.png, never a Greek key; Maya blue is turquoise #4FA9BC,
  never cobalt; the Wayeb' column is in a red frame.
- The map shows ONE sacred zone (a jade dot in T'Hó), the flat coast to the north and the Ring of Cenotes arc to the
  south; no hills except the Puuc at the very south edge of the section (tile G), never on the map.
- Totals check: districts add up to 6,000,000 and 1,000 km²; the pyramid, language and mode bars each add up to 400;
  the climate column sums to 507 mm.
