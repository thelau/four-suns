import sys, datetime as D, calendar
OUT = sys.argv[1]


def vig(n):
    if n == 0:
        return [0]
    d = []
    while n:
        d.append(n % 20); n //= 20
    return d[::-1]


def bd1(x):
    if x == 0:
        return "sh"
    b, d = divmod(x, 5)
    return (f"{b}b" if b else "") + (f"{d}d" if d else "")


def bd(n):
    return " / ".join(bd1(x) for x in vig(n))


def f(n):
    return f"{n:,}"


L = []
w = L.append
w("# Maya: city fact board for Ichkaansiho', 2035 (atlas chapter 3, code-drawn)")
w("")
w("Expert panel, 25 Oct 2026: Maya archaeologist and epigrapher (numerals, T'Hó), demographer, urban planner, transport")
w("engineer, karst hydrologist, climatologist, production designer, cartographer. This file is the data for a CODE-DRAWN")
w("board, like `canon/maya/script_board.png`. It is never rendered by an image model. Proposed builder:")
w("`scripts/script_boards/maya_factboard.py`, reusing `scripts/script_boards/maya.py` and the signs in `canon/maya/glyphs/`")
w("(num_00 to num_19, emblem_ichkaansiho, the Haab' month signs, day_akbal, day_kawak, day_kaban, KIN, HA, CHEN, BIH,")
w("pic_metro, pic_sakbe, pic_water, pic_cenote, pic_heat). Output: `canon/maya/factboard.png`, 3840x2160, lime-cream ground")
w("#EDE3CF, palette and colour rules from `canon/maya/script_spec.json`.")
w("")
w("Tags: **ATTESTED** = a real figure, a real place or a real fact of our world (approximate where marked). **INVENTED** = a")
w("2035 figure the panel reasoned out; the one-line justification is the reasoning. Everything agrees with docs/canon/maya.md")
w("(6 million; garden towers of 10-25 storeys in clusters with grey forest between; no private cars; the 50-litre ha'")
w("ration; heat hours 11:00-16:00; a drought year; one sacred zone) and with the atlas prose in canon/maya/atlas_ch1-4.md.")
w("")
w("## 1. How numbers are written on the board")
w("")
w("- **In-world line (large): bar-and-dot, shell zero, pure base 20, places stacked bottom-up** (script_spec.json). A dot is")
w("  1, a bar is 5, the shell is 0; each place holds 0-19; the lowest place is at the bottom. Counts use pure base 20")
w("  (1, 20, 400, 8,000, 160,000, 3,200,000), as in the Yucatec number words *hun, k'aal, bak', pik, kalab, k'inchil*")
w("  (ATTESTED in the colonial dictionaries); the 18 in the third place belongs to the Long Count only and is never used here.")
w("  Numerals standing alone or above a sign use horizontal bars; at least half a numeral of space between places.")
w("- **Code used in this file (for the builder, never drawn):** places are listed TOP place first, separated by `/`;")
w("  `3b2d` = three bars and two dots (17), `2b` = 10, `4d` = 4, `sh` = shell (0). Example: 6,000,000 = `" + bd(6000000) + "`.")
w("- **Shares are counted \"of every bak'\" (400), INVENTED convention on an ATTESTED number word.** 400 is the natural")
w("  whole of a base-20 count (two places, 1/sh/sh). 1 in 400 = 0.25 %, so every share below converts exactly to a")
w("  percentage on the reader line. All share bars on the board are 400 cells (20 x 20).")
w("- **No fractions:** a smaller unit instead (centimetres, \"children per 10 women\").")
w("- **Reader line (small, out-of-world): plain Arabic digits** with a short English label in DejaVu Sans, caption grey,")
w("  at most 40 % of the numeral height, under every block. Like the Bible captions it is a reader's aid, not in-world text;")
w("  the in-world Spanish line of the signage rules is not used on this board (it is a League statistics plate, not a sign).")
w("- **Unit signs.** Existing: K'IN (day, daytime high), day_akbal (night: Ak'b'al = darkness, ATTESTED; night low),")
w("  day_kawak (storm: rain), day_kaban (earth: land area), HA (water, the water table), CHEN (well: cenote, lens),")
w("  pic_metro / pic_sakbe / pic_water, the Haab' month signs (climate columns; Wayeb' in its red frame).")
w("  New signs to add (INVENTED type designs, epigrapher to check): WINIK person (the attested logogram for \"person\" and")
w("  \"twenty\"), WITZ hill (height above the sea; attested logogram), a speech scroll (language; attested iconography),")
w("  footprints (walking; attested in the codices), and three pictograms in the existing pictogram style: bicycle, bus,")
w("  tricycle taxi.")
w("")
w("## 2. Board layout (3840x2160, eight tiles)")
w("")
w("| Tile | Position | Content |")
w("|---|---|---|")
w("| A | top left | Emblem glyph of Ichkaansiho' (K'UH + AJAW + five hills), population, areas, densities, towers |")
w("| B | top centre, double width | District map (code-drawn schematic: north coast, the 12 districts as numbered cells, sacbe radials, the sacred zone as one jade dot in T'Hó, the arc of the Ring of Cenotes across the south) + district table |")
w("| C | top right | Age pyramid by sex, nine ten-year bands, of every 400 people, plus four life figures |")
w("| D | bottom left | Languages spoken at home, one bar of 400 cells, plus three \"also speak\" figures |")
w("| E | bottom centre left | How people move: trips by mode, one bar of 400 cells, plus the three daily peaks |")
w("| F | bottom centre right | Climate of the year 11 Eb' by Haab' month: high, low, rain against the normal rain (ghost bars) |")
w("| G | bottom right | North-south section from the sea to the Puuc: ground, towers, water table, freshwater lens, halocline |")
w("| H | bottom strip | Key to the numerals (dot, bar, shell, place stacking, \"of every bak'\") |")
w("")
w("District numbers on the map are bar-and-dot 1-12. Only Ichkaansiho' has a place sign in the inventory; the eleven")
w("district names appear on the reader line only until the epigrapher adds their signs (signs not in the inventory do not")
w("exist yet, script_spec.json).")
w("")
w("## 3. The figures")
w("")
w("### A. Headline (tile A)")
w("")
w("| Figure | Bar-and-dot | Reader line | Justification | Tag |")
w("|---|---|---|---|---|")
rows = [
    ("Population", 6000000, "6,000,000", "Canon. 5.72 million at the k'atun-ending census of 13.1.0.0.0 (7 Sep 2032), grown 1.6 % a year by highland and rural migration in the drought.", "canon / INVENTED (census)"),
    ("Urban footprint", 1000, "1,000 km²", "The continuous city including the forest corridors and cenote parks inside it; roughly a 36 km circle, from the Tecoh edge to the Komchén corridor, plus the 30 km coast strip to Chicxulub.", "INVENTED"),
    ("Built land", 640, "640 km²", "Footprint minus 360 km² of forest corridors and cenote parks (36 %): the garden-city rule keeps grey forest between clusters (canon scale rule).", "INVENTED"),
    ("Capital district (city-state core)", 2600, "2,600 km²", "Footprint 1,000 + milpa and henequen 700 + forest reserve held as the Chaak share 600 + coast, lagoon, mangrove and salt pans 300.", "INVENTED"),
    ("Density on the footprint", 6000, "6,000 per km²", "6,000,000 / 1,000. A mid-density city: towers in clusters, low blocks and forest, not a continuous tower field.", "INVENTED"),
    ("Density on built land", 9375, "9,375 per km²", "6,000,000 / 640; the figure a visitor feels in the streets.", "INVENTED"),
    ("Density in tower clusters", 27900, "about 27,900 per km²", "2.9 million tower residents on 104 km² of cluster land, the level of a dense public-housing estate.", "INVENTED"),
    ("Garden towers (10-25 storeys)", 6400, "about 6,400", "2.9 million tower residents / about 450 per tower (17 storeys average, about 8 flats a floor on stepped plates, 3.4 people a flat).", "INVENTED"),
    ("Tower clusters", 820, "about 820", "About 8 towers per cluster; on a 1,000 km² footprint that is one cluster per 1.2 km² (a cluster every 500-700 m along each sacbe line, matching \"every few hundred metres\" in the scale rule).", "INVENTED"),
    ("Households", 1765000, "1,765,000", "6,000,000 / 3.4 people per household (written 34 people per 10 households); our Yucatán today is about 3.5.", "INVENTED (basis ATTESTED approx.)"),
]
for a, n, r, j, t in rows:
    w(f"| {a} | `{bd(n)}` | {r} | {j} | {t} |")
w("")
w("Housing split (INVENTED, consistent with the above): 2.9 million in garden towers (104 km²), 2.6 million in 3-6 storey")
w("colonnaded blocks (300 km², 8,670 per km²), 0.5 million in courtyard houses of the old core and absorbed villages")
w("(116 km²); 120 km² of built land is non-residential (harbour, industry, water works, data halls, interchange, markets,")
w("university). 104 + 300 + 116 + 120 = 640 km².")
w("")
w("### B. The twelve districts (tile B; map numbers 1-12)")
w("")
w("Names are real toponyms of the Mérida area of our world (ATTESTED), used here for the 2035 districts; their extents,")
w("roles and figures are INVENTED. Totals check: 6,000,000 people, 1,000 km².")
w("")
w("| No. | District | Role | Population | Bar-and-dot | Area km² | Density per km² | Justification |")
w("|---|---|---|---|---|---|---|---|")
D12 = [
    ("T'Hó", "old core, the one sacred zone, the civic district (League hall, water court, draw-rights exchange)", 300000, 25, "The pre-1542 city; courtyard houses and low blocks keep the height down round the platform, so the core holds fewer people than its fame suggests."),
    ("K'iwik", "market district (k'íiwik = market, plaza)", 240000, 15, "Dense 4-6 storey blocks over the dawn and dusk market halls east of the core."),
    ("Chuburná", "business district: trading houses in the tallest towers", 420000, 45, "Trading houses fill the lower floors and flats the upper terraces; most towers here reach the 25-storey cap, the tallest cluster in the city."),
    ("Itzimná", "main interchange; middle income", 600000, 60, "Three sacbe trunk lines and four metro lines meet here; towers cluster on the stations."),
    ("Cholul", "university quarter", 450000, 70, "Low colonnaded halls and student blocks; many short-stay residents."),
    ("Temozón", "high income: garden courts, 10-14 storey towers", 300000, 90, "Wealth shows as courts, shade and private cisterns, not as height; the lowest density inside the ring."),
    ("Caucel", "middle income: tower clusters round cenote parks", 900000, 110, "The largest middle-income district; every cluster faces a cenote park or a forest strip."),
    ("Kanasín", "low income: the densest tower district", 1050000, 85, "Close-set 20-25 storey towers and shared water points; the drought cooperatives are strongest here."),
    ("Umán", "industry: cordage, composite hulls, solar works", 620000, 110, "The south-west rail and road freight gate; workshops below, housing clusters around."),
    ("Tecoh", "the dry edge: data halls, monitoring wells", 380000, 150, "Where towers meet failed milpa; data halls ring a deep cenote (canon); lowest built share."),
    ("Komchén-Dzibilchaltún", "north corridor between city and sea", 400000, 120, "Clusters strung along the north sacbe to the coast."),
    ("Chicxulub", "harbour, desalination and wastewater works, salt pans", 340000, 120, "The city's sea gate and water works on the coast, 35 km north of T'Hó."),
]
tp = ta = 0
for i, (n, r, p, a, j) in enumerate(D12, 1):
    tp += p; ta += a
    w(f"| {i} (`{bd(i)}`) | {n} | {r} | {f(p)} | `{bd(p)}` | {a} | {f(round(p / a))} | {j} |")
assert tp == 6000000 and ta == 1000, (tp, ta)
w(f"| | **Total** | | **{f(tp)}** | `{bd(tp)}` | **{ta}** | **{f(tp // ta)}** | |")
w("")
w("### C. Age and life (tile C; of every 400 people)")
w("")
w("| Age band | Women | Men | Both | Bar-and-dot (both) | Reader line |")
w("|---|---|---|---|---|---|")
AG = [("0-9", 27, 29), ("10-19", 28, 30), ("20-29", 32, 32), ("30-39", 31, 31), ("40-49", 27, 27), ("50-59", 23, 21),
      ("60-69", 17, 15), ("70-79", 11, 9), ("80+", 7, 3)]
sf = sm = 0
for b, fe, m in AG:
    sf += fe; sm += m
    w(f"| {b} | {fe} (`{bd(fe)}`) | {m} (`{bd(m)}`) | {fe + m} | `{bd(fe + m)}` | {(fe + m) / 4:g} % |")
assert sf + sm == 400
w(f"| total | {sf} | {sm} | 400 | `{bd(400)}` | women {sf / 4:g} %, men {sm / 4:g} % |")
w("")
w("Justification (INVENTED): a League past its demographic transition but younger than our Europe; the 20-39 bulge is")
w("migration into the capital (highland families and rural drought cooperatives); men outnumber women among children")
w("(sex ratio at birth, ATTESTED biology) and women outnumber men from 50 (longer female life).")
w("")
w("| Figure | Bar-and-dot | Reader line | Justification | Tag |")
w("|---|---|---|---|---|")
for a, n, r, j, t in [
    ("Median age", 33, "33 years", "Read off the pyramid: the 200th person of 400 falls in the 30-39 band.", "INVENTED"),
    ("Life expectancy at birth", 78, "78 years (women 81, men 75)", "Universal clinics, no car crashes; held below 80 by heat illness in drought years (the heat clinic, interiors grid).", "INVENTED"),
    ("Children per 10 women", 19, "fertility 1.9", "Just below replacement, as in most of our Latin America by 2035; written per 10 women because the board has no fractions.", "INVENTED"),
    ("People aged 60 and over, of 400", 62, "15.5 %", "32 + 20 + 10 from the pyramid; the elders on the hammock terraces of chapter 3.", "INVENTED"),
]:
    w(f"| {a} | `{bd(n)}` | {r} | {j} | {t} |")
w("")
w("### D. Languages spoken at home (tile D; one bar of 400 cells)")
w("")
w("| Language | Of 400 | Bar-and-dot | Reader line | Justification |")
w("|---|---|---|---|---|")
LG = [
    ("Yucatec Maya", 200, "The capital's own language and the League's lingua franca; half the city speaks it at home even after a century of migration."),
    ("Spanish", 56, "Mexican residents and mixed families, Cubans, Spanish-speaking traders; also the second line of every sign (canon)."),
    ("K'iche'", 52, "Q'umarkaj is a member kingdom; the highland migration (drought plus jobs) makes K'iche' the third language; with the next two rows it matches \"one woman in five in highland dress\" (canon)."),
    ("Kaqchikel", 12, "Iximche', the other highland member on the map."),
    ("Other highland Mayan (Mam, Q'eqchi', Tz'utujil, Poqomam)", 16, "Smaller highland communities."),
    ("Ch'ol, Tseltal, Tsotsil (Chiapas)", 20, "The western lowland and Chiapas members of the League."),
    ("Chontal, Itza', Mopan", 12, "The cacao coast (Chontalpa) and the Petén around Nojpetén."),
    ("Caribbean English and French creoles", 12, "Jamaican and Haitian dock and hotel families of the Caribbean trade (map: Caribbean and Atlantic trade route)."),
    ("Cantonese", 8, "Traders of the Pacific route from Canton (map); a small trading-house community, not a default."),
    ("Others (English of Columbia and Upper Canada, Portuguese, Dutch, French)", 12, "Treaty-port traders, grain buyers, diplomats and students."),
]
s = 0
for n, k, j in LG:
    s += k
    w(f"| {n} | {k} | `{bd(k)}` | {k / 4:g} % | {j} |")
assert s == 400, s
w(f"| total | 400 | `{bd(400)}` | 100 % | |")
w("")
w("| Also speak (any level) | Of 400 | Bar-and-dot | Reader line | Justification |")
w("|---|---|---|---|---|")
for n, k, j in [("Yucatec", 376, "School language and the language of the ledgers and courts; most migrants learn it within a generation."),
                ("Spanish", 244, "Taught from age 8 as the neighbour language (Mexico is the League's largest neighbour) and the sign second line."),
                ("K'iche'", 60, "Home speakers plus a small number of second-language speakers through marriage and trade.")]:
    w(f"| {n} | {k} | `{bd(k)}` | {k / 4:g} % | {j} |")
w("")
w("All shares INVENTED. Real anchor (ATTESTED): Yucatec Maya has about 800,000 speakers in our world and K'iche' about a")
w("million; in a never-conquered League both would be majority languages in their own regions.")
w("")
w("### E. How people move (tile E; one bar of 400 cells, all trips on a working day)")
w("")
w("| Mode | Of 400 | Bar-and-dot | Reader line | Justification |")
w("|---|---|---|---|---|")
MD = [
    ("Walking", 100, "Shaded colonnades on every street and the dawn-and-dusk day make short walks the norm."),
    ("Bicycle and e-bike", 56, "A dead-flat city (ATTESTED topography); limited by heat, so mostly in the two cool shifts."),
    ("Tricycle taxi", 36, "The last-kilometre mode of the garden city (canon vehicle)."),
    ("Sacbe metro (elevated)", 120, "The backbone: 7 lines, about 240 km, all on white viaducts. No tunnels: the aquifer is 8 m below the street and the karst is the city's water supply (ATTESTED hydrology)."),
    ("Regional sacbe trains", 16, "Commuters from Maní, Motul and the coast; same viaducts, longer trains."),
    ("Electric bus", 56, "Ground-level feeders between clusters on the white roads."),
    ("Other (shared vans, freight rides, ferries at the coast)", 16, "Small remainder."),
]
s = 0
for n, k, j in MD:
    s += k
    w(f"| {n} | {k} | `{bd(k)}` | {k / 4:g} % | {j} |")
assert s == 400
w("| Private car | (empty cell) | none | 0 % | Canon: no private cars. The board shows an empty cell, never a shell, because nothing is counted. |")
w("")
w("| Figure | Bar-and-dot | Reader line | Justification | Tag |")
w("|---|---|---|---|---|")
for a, n, r, j, t in [
    ("Trips a working day", 15600000, "15,600,000", "6 million x 2.6 trips; fewer than a car city because the day is split by the heat hours.", "INVENTED"),
    ("Dawn peak, 05:00-06:30, of 400 daily trips", 76, "19 %", "Dawn shift starts at 05:00 and schools at 06:30 (canon heat hours).", "INVENTED"),
    ("Heat-hours rush, 10:15-11:00, of 400", 60, "15 %", "The new rush: everyone outdoors goes in or home before 11:00 (chapter 4, panel 4).", "INVENTED"),
    ("Second morning, 16:00-17:30, of 400", 84, "21 %", "Heat hours end; evening shift starts at 17:00; markets reopen. The largest peak.", "INVENTED"),
    ("Water convoy tanker runs a day", 2400, "about 2,400", "Desalinated water from Chicxulub to district tanks without mains pressure in the drought rota.", "INVENTED"),
]:
    w(f"| {a} | `{bd(n)}` | {r} | {j} | {t} |")
w("")
w("### F. Climate of the year 11 Eb' (28 Mar 2035 to 26 Mar 2036), by Haab' month (tile F)")
w("")
w("Columns follow the Haab' months of the year that begins on 0 Pop = 28 Mar 2035 (canon), 18 months of 20 days and the")
w("five Wayeb' days in a red frame. Because the Haab' has no leap day, the Gregorian dates shift a day after 29 Feb 2036.")
w("Normals (ATTESTED approx., Mérida, 1981-2010 type values): highs 29 °C in January to 36 °C in May, lows 18-24 °C, about")
w("950 mm of rain, 80 % of it from June to October. The drought year (INVENTED): rain at 53 % of normal, which is the")
w("reduction reconstructed for the Terminal Classic droughts from Lake Chichancanab sediments (about 41-54 %, ATTESTED")
w("research figure) — the League's AI and day-keepers are reading exactly this match; highs +1.3 °C in the dry season and")
w("+1.8 °C in the failed rains (less cloud), lows +0.8 °C.")
w("")
w("| No. | Haab' month | Dates | Mean high °C | Mean low °C | Rain mm | Normal rain mm | Bar-and-dot (high / low / rain) |")
w("|---|---|---|---|---|---|---|---|")
N = {1: (28.9, 17.6, 37), 2: (30.3, 17.9, 26), 3: (32.9, 19.6, 22), 4: (35.0, 21.4, 22), 5: (36.1, 22.9, 72), 6: (35.0, 23.6, 147),
     7: (34.3, 23.3, 140), 8: (34.2, 23.2, 141), 9: (33.3, 23.2, 168), 10: (31.6, 21.9, 105), 11: (30.0, 19.8, 41), 12: (28.9, 18.2, 33)}
RF = {1: .7, 2: .7, 3: .7, 4: .3, 5: .25, 6: .35, 7: .45, 8: .5, 9: .75, 10: .6, 11: .6, 12: .7}
DH = {m: (1.3 if m in (11, 12, 1, 2, 3, 4, 5) else 1.8) for m in N}
MON = ['Pop', "Wo'", 'Sip', "Sotz'", 'Sek', 'Xul', "Yaxk'in", 'Mol', "Ch'en", 'Yax', "Sak'", 'Keh', 'Mak', "K'ank'in", 'Muwan', 'Pax', "K'ayab'", "Kumk'u", "Wayeb'"]
b = D.date(2035, 3, 28)
TR = TN = 0
for i in range(19):
    n = 20 if i < 18 else 5
    hi = lo = r = rn = 0
    for k in range(n):
        d = b + D.timedelta(20 * i + k); dm = calendar.monthrange(d.year, d.month)[1]
        h, l, R = N[d.month]; hi += h + DH[d.month]; lo += l + 0.8; r += R / dm * RF[d.month]; rn += R / dm
    s0 = b + D.timedelta(20 * i); e0 = s0 + D.timedelta(n - 1)
    H, Lo, Rr, Rn = round(hi / n), round(lo / n), round(r), round(rn)
    TR += Rr; TN += Rn
    dates = f"{s0.day} {s0.strftime('%b')}-{e0.day} {e0.strftime('%b')}" + (" 2036" if s0.year == 2036 else "")
    w(f"| {i + 1 if i < 18 else '-'} | {MON[i]} | {dates} | {H} | {Lo} | {Rr} | {Rn} | `{bd(H)}` ; `{bd(Lo)}` ; `{bd(Rr)}` |")
w("")
w("| Figure | Bar-and-dot | Reader line | Justification | Tag |")
w("|---|---|---|---|---|")
for a, n, r, j, t in [
    ("Rain in the year 11 Eb'", TR, f"{TR} mm", f"Sum of the columns; the normal sum is {TN} mm, so the year has {round(100 * TR / TN)} % of normal rain.", "INVENTED (normals ATTESTED approx.)"),
    ("Normal rain", TN, f"{TN} mm", "Shown as ghost bars behind each month.", "ATTESTED approx."),
    ("Hottest day", 44, "44 °C, 23 May 2035 (2 Lamat 16 Sip)", "Late May, before the rains, is the hottest time in our Mérida too; 44 °C is a few degrees above the usual May peak.", "INVENTED (season ATTESTED)"),
    ("Days with the maize heat leaf (heat hours)", 118, "118 days", "Heat index above about 40 °C (canon threshold) on 118 of the 160 days from 0 Wo' to 19 Ch'en (17 Apr to 23 Sep).", "INVENTED"),
    ("First soaking rain", None, "1 Jul 2035 (2 Manik' 15 Sek)", "Five weeks late: in a normal year the rains start in late May or early June. Written as a date, not a count.", "INVENTED"),
]:
    code = f"`{bd(n)}`" if n is not None else "13.1.2.15.7 as a Long Count, Tzolk'in and Haab' date (date format, script_spec.json)"
    w(f"| {a} | {code} | {r} | {j} | {t} |")
w("")
w("### G. Elevation, the water table and the lens (tile G; a north-south section from the sea to the Puuc)")
w("")
w("| Figure | Bar-and-dot | Reader line | Justification | Tag |")
w("|---|---|---|---|---|")
EL = [
    ("Sea, lagoon and salt pans at Chicxulub", 0, "0 m", "The north coast: a sand bar, a mangrove lagoon (ciénaga) and salt pans.", "ATTESTED"),
    ("Distance T'Hó to the sea", 35, "about 35 km", "Mérida to Progreso and Chicxulub Puerto.", "ATTESTED approx."),
    ("Pier length at Chicxulub", 6, "about 6 km", "The Yucatán shelf is so shallow that our Progreso pier runs about 6.5 km out to reach ship depth; the League built the same kind of pier.", "ATTESTED basis / INVENTED pier"),
    ("City datum, the plaza of T'Hó", 9, "9 m", "Central Mérida stands about 9-10 m above sea level; the plain rises about 1 m every 4 km inland.", "ATTESTED approx."),
    ("Top of the sacred platform", 17, "17 m", "An 8 m platform, the scale of the great T'Hó mounds the Spanish quarried in our world.", "INVENTED (mounds ATTESTED)"),
    ("Summit temple roof", 30, "30 m", "One small temple on a 9 m stepped base on the platform; nothing in the core may stand taller within 500 m.", "INVENTED"),
    ("Sacbe viaduct deck", 12, "12 m above the street", "Clears the 3-6 storey blocks' lower floors and the bus roads below.", "INVENTED"),
    ("Tallest tower top", 86, "about 86 m above the plain", "25 storeys (the canon cap) at 3.3 m (83 m) plus the one-storey pierced roof screen, as in the city kit; the tallest stand in Chuburná.", "canon / INVENTED (height)"),
    ("Ground at the Tecoh edge", 20, "about 20 m", "30 km south of T'Hó on the rising plain.", "ATTESTED approx."),
    ("Ring of Cenotes, radius", 85, "about 85 km from Chicxulub", "The arc of sinkholes over the buried rim of the Chicxulub crater (about 180 km wide); it passes about 40 km south-east of T'Hó at Homún and Cuzamá.", "ATTESTED approx."),
    ("Puuc ridge (Sierrita de Ticul), crest", 150, "about 150 m", "The only hills of the north, about 90 km south; the dry-plain views never show them.", "ATTESTED approx."),
    ("Water table at T'Hó, long-term mean", 140, "140 cm above sea level", "The freshwater lens stands only a metre or two above the sea this far inland (ATTESTED order of magnitude); the mean is the League ledger's.", "INVENTED (value)"),
    ("Water table at T'Hó, 2035 low", 80, "80 cm above sea level (in Sotz', before the rains)", "Drought plus the pumping cone of 6 million: 60 cm lost. In the cenotes this is the pale band of bare rock above the water.", "INVENTED"),
    ("Depth to water below the plaza, 2035 low", 820, "820 cm", "9 m datum minus 0.8 m: why every cenote shows water far down.", "INVENTED (basis ATTESTED)"),
    ("Freshwater lens below sea level, mean", 56, "about 56 m", "Ghyben-Herzberg rule (ATTESTED physics): about 40 m of fresh water below sea level for every metre of head; 1.4 m x 40.", "INVENTED (value)"),
    ("Freshwater lens below sea level, 2035 low", 32, "about 32 m (steady-state estimate)", "0.8 m x 40: the lens has lost almost half its depth, so salt rises toward the wells (upconing, canon). The real response lags; the ledger shows the steady state.", "INVENTED"),
]
for a, n, r, j, t in EL:
    w(f"| {a} | `{bd(n)}` | {r} | {j} | {t} |")
w("")
w("| Water figure | Bar-and-dot | Reader line | Justification | Tag |")
w("|---|---|---|---|---|")
for a, n, r, j, t in [
    ("Household ration, all residents", 300000, "300,000 m³ a day", "50 l (canon) x 6,000,000.", "canon / INVENTED"),
    ("City draw cap set by the Aquifer Commission", 780000, "780,000 m³ a day (130 l a person, all uses)", "Ration, billed use above it, services and industry; about a third of what a car-and-lawn city of 6 million draws in our world.", "INVENTED"),
    ("From the lens", 450000, "450,000 m³ a day (58 %)", "The capital's share of the lens after the Chaak share is set aside.", "INVENTED"),
    ("Desalinated at Chicxulub", 330000, "330,000 m³ a day (42 %)", "Coastal works first (canon allocation rule); piped 35 km south and topped up by tanker convoys.", "INVENTED"),
]:
    w(f"| {a} | `{bd(n)}` | {r} | {j} | {t} |")
w("")
w("## 4. QA watch list for the built board")
w("- No Arabic digits or Latin letters inside the in-world layer; they appear only on the small grey reader lines.")
w("- Bars horizontal for stand-alone numerals; places stacked bottom-up with half a numeral of space; shell only for an")
w("  empty place inside a number, an empty cell (no shell) for \"none\" (private cars).")
w("- Pure base 20 everywhere (no 18 in the third place): 400 = 1/sh/sh, 8,000 = 1/sh/sh/sh.")
w("- Borders use only solid stepped triangles from ornament_ref.png, never a Greek key; Maya blue is turquoise #4FA9BC,")
w("  never cobalt; the Wayeb' column is in a red frame.")
w("- The map shows ONE sacred zone (a jade dot in T'Hó), the flat coast to the north and the Ring of Cenotes arc to the")
w("  south; no hills except the Puuc at the very south edge of the section (tile G), never on the map.")
w("- Totals check: districts add up to 6,000,000 and 1,000 km²; the pyramid, language and mode bars each add up to 400;")
w(f"  the climate column sums to {TR} mm.")
open(OUT, 'w').write("\n".join(L) + "\n")
print("ok", TR, TN)
