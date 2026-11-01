"""Write canon/maya/world_gazetteer.md from world_states.json + city_plan.json plus the keeper's prose below.
Run after build_world_states.py and build_city_plan.py (needs shapely for kingdom areas)."""
import json, os, warnings
warnings.filterwarnings('ignore')
from shapely.geometry import shape, Polygon
from shapely.ops import unary_union
from shapely import transform
import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
W = json.load(open(os.path.join(ROOT, 'canon', 'maya', 'world_states.json')))
C = json.load(open(os.path.join(ROOT, 'canon', 'maya', 'city_plan.json')))
S = {s['id']: s for s in W['states']}
A1 = {f['properties']['adm1_code']: shape(f['geometry']).buffer(0) for f in
      json.load(open(os.path.join(ROOT, 'maps', 'data', 'ne_10m_admin_1_states_provinces.geojson')))['features']
      if f['properties']['adm0_a3'] in ('MEX', 'GTM', 'BLZ')}


def km2(g):
    return transform(g, lambda c: np.column_stack([c[:, 0] * 111.32 * np.cos(np.radians(c[:, 1])),
                                                   c[:, 1] * 110.57])).area


def karea(s):
    u = s['units']
    parts = [A1[c] for c in u.get('adm1', [])]
    parts += [A1[p['code']].intersection(Polygon(p['ring']).buffer(0)) for p in u.get('adm1_parts', [])]
    return round(km2(unary_union(parts)), -2)


def fmt_pop(p):
    return f'{p:,.0f} M' if p >= 100 else (f'{p:.1f} M' if p >= 1 else f'{p * 1000:,.0f},000'.replace(',000,000', ' M'))


def pop_s(p):
    if p >= 1:
        return f'{p:,.1f} M'.replace('.0 M', ' M') if p < 100 else f'{p:,.0f} M'
    return f'{round(p * 1000):,}k'


ALL = {a['id']: a['name'] for a in W['alliances']}


def para(s):
    bits = ([s['name_local']] if s.get('name_local') else []) + [s['kind']]
    if s.get('capital'):
        bits.append('capital ' + s['capital']['name'])
    bits.append(pop_s(s['population_m']))
    bits.append(s['government'][0].lower() + s['government'][1:])
    if s['relation'] != 'self':
        bits.append('relation to the League: ' + s['relation'])
    if s.get('trade_share_pct'):
        bits.append(f"{s['trade_share_pct']:g} % of League trade")
    al = [ALL[a] for a in s['alliances'] if a not in ('african_union', 'asean', 'atlantic_europe')]
    if al:
        bits.append('; '.join(al))
    name = s['name']
    return f"**{name}** ({'; '.join(bits)}). {s['note']} [{s['tag']}]"


CONT = [
    ('North America', ['columbia', 'upper_canada', 'quebec', 'northern_nations', 'mexico']),
    ('The Caribbean', ['cuba', 'haiti', 'dominican_republic', 'jamaica', 'puerto_rico', 'bahamas',
                       'eastern_caribbean_federation']),
    ('The isthmus and South America', ['isthmian_union', 'new_granada', 'venezuela', 'guyana', 'suriname', 'ecuador',
                                       'peru', 'bolivia', 'chile', 'argentina', 'paraguay', 'uruguay', 'brazil']),
]
used = {x for _, l in CONT for x in l} | {'maya_league'} | {s['id'] for s in W['states'] if s.get('parent')}
EUROPE = ['england', 'scotland', 'ireland', 'netherlands', 'france', 'germany', 'denmark', 'spain', 'portugal', 'italy',
          'san_marino', 'vatican', 'andorra', 'switzerland', 'liechtenstein', 'austria', 'norway', 'sweden', 'finland',
          'iceland', 'estonia', 'latvia', 'lithuania', 'poland', 'czech_republic', 'slovakia', 'hungary', 'slovenia',
          'croatia', 'bosnia', 'serbia', 'montenegro', 'kosovo', 'macedonia', 'albania', 'greece', 'bulgaria', 'romania',
          'moldova', 'ukraine', 'russia', 'malta', 'cyprus']
WASIA = ['turkey', 'georgia', 'armenia', 'azerbaijan', 'syria', 'israel', 'palestine', 'iraq', 'persia',
         'kuwait', 'saudi_arabia', 'bahrain', 'qatar', 'trucial_oman', 'yemen', 'kazakhstan', 'uzbekistan',
         'turkmenistan', 'kyrgyzstan', 'tajikistan', 'afghanistan']
SASIA = ['india', 'bengal', 'pakistan', 'nepal', 'bhutan', 'ceylon', 'maldives']
EASIA = ['china', 'mongolia', 'korea', 'japan', 'philippines', 'vietnam', 'laos', 'cambodia', 'thailand', 'burma',
         'indonesia', 'north_borneo', 'timor_leste']
OCEANIA = ['hawaii', 'australia', 'new_zealand', 'new_guinea', 'solomon_islands', 'vanuatu', 'kanaky', 'fiji', 'micronesia',
           'palau', 'marshall_islands', 'nauru', 'kiribati', 'tuvalu', 'samoa', 'tonga', 'antarctica']
CONT += [('Europe', EUROPE), ('Western and Central Asia', WASIA), ('South Asia', SASIA),
         ('East and South-East Asia', EASIA), ('The Pacific, Oceania and Antarctica', OCEANIA)]
used |= set(EUROPE + WASIA + SASIA + EASIA + OCEANIA)
AFRICA = [s['id'] for s in W['states'] if not s.get('parent') and s['id'] not in used]
CONT.append(('Africa', AFRICA))

L = S['maya_league']
kings = [s for s in W['states'] if s.get('parent') == 'maya_league']
top = [s for s in W['states'] if not s.get('parent')]

out = []
w = out.append
w("# The Maya League universe: world gazetteer, 2035")
w('')
w("Keeper of the Maya League (world expert), ruling of 31 Oct 2026. Spec: `docs/16-world-gazetteer-spec.md`. Machine "
  "files: `canon/maya/world_states.json` (states, kingdoms, alliances, trade routes, flashpoints, military) and "
  "`canon/maya/city_plan.json` (Ichkaansiho'). Builders and validator: `work/gazetteer_maya/` (`build_world_states.py`, "
  "`build_city_plan.py`, `build_gazetteer_md.py`, `validate.py`; run with a Python that has shapely). Canon sources: "
  "`docs/canon/maya-timeline.md` (rulings win), `docs/canon/maya.md`, `canon/maya/geopolitics.md`, "
  "`canon/maya/factbook.md`, `canon/maya/story-engine.md`, the atlas files and `maps/src/map3_maya.py`.")
w('')
w(f"Tags: **A** attested (exists so in our world), **AD** adapted (real root, form of this universe), **I** invented "
  f"(this universe only). Every land area belongs to one of {len(top)} states or regions; the League is further "
  f"divided into its ten member kingdoms. **World population 2035: {W['world_population_m'] / 1000:.2f} billion** "
  f"(sum of the entries; our world's 2035 is about 8.8 billion, the gap is mostly Mexico, which holds the land of our "
  f"Mexico and our US south-west with 75 M people instead of about 235 M).")
w('')
w("## 1. Butterfly logic")
w('')
w("**The one divergence.** In 1546 the Xiu and the Pech, who had come to terms with Montejo in 1542 as in our history, "
  "change side and the eastern revolt holds; Spain, short of men, water and gold, falls back to Campeche, then to "
  "Tabasco, and the lords seat the multepal at Ichkaansiho'. Everything else follows from that. What the divergence "
  "does **not** touch matters as much: the peninsula had no gold, Potosí (1545) and Zacatecas (1546) are found on "
  "schedule, Cortés's Mexico and Pizarro's Peru are already Spanish, the Manila galleon sails from 1565. The silver "
  "that paid for the Habsburg wars and filled Ming China's treasury still flows, but less of it arrives: from the 1550s "
  "the treasure fleets pass a hostile shore and a free port of interlopers at the Yucatán Channel, the frontier war "
  "costs men and credit, and Spain's bankers price in the risk. Then 490 years of contingency do the rest. The changes "
  "travel along named chains; where a border held, the entry says why (great natural and cultural units such as Japan, "
  "Ethiopia, Persia or Egypt persist).")
w('')
w("**1. The Gulf gate (1550s-1700s).** The western shore of the Yucatán Channel and the island of Kusamil are Maya. "
  "Kusamil becomes a neutral port where Dutch, English and French interlopers water and trade (the hammock and the "
  "marimba arrive that way); Spain's Caribbean is costlier but Spain keeps Cuba, Puerto Rico and eastern Hispaniola, "
  "and England still takes Jamaica (1655). The slave trade and the Caribbean plantation world happen as in ours, which "
  "is why Haiti, Jamaica and the Afro-Caribbean dock families exist.")
w('')
w("**2. New Spain's north (1600s-1840s).** Barred from the peninsula and harried from Kusamil, Spain fortifies the "
  "northern Gulf and the Pacific coast earlier and more densely (presidios, missions and settlers in Texas and "
  "California). Independent Mexico (1821) inherits a defended north: no Anglo colony in Texas, no 1836 revolt, no "
  "1846-48 war. Mexico keeps California to Texas, but it stays a dry ranch, mining and mission country without our "
  "world's sun-belt boom, so the whole of Mexico has about 75 M people (canon). New Spain also keeps the west bank of "
  "the Grijalva (Villahermosa) after Tabasco's east bank is lost, which is why the border is a river and a bridge.")
w('')
w("**3. North America without a Pacific south-west (1776-1900).** The English colonies rebel in 1776 as in ours and "
  "the republic takes the name Columbia. It buys Louisiana (1803) and reaches the Pacific only on the Oregon coast. "
  "Without a Mexican war and the race to the Pacific, the British North American provinces never feel the pressure that "
  "made our 1867 Confederation: the English loyalist provinces federate as Upper Canada, French Lower Canada goes its "
  "own way as Quebec, and both later become republics. Russia leaves Russian America in 1867 with no buyer (Columbia "
  "has nothing on the Pacific to join it to), and England and Columbia recognise the northern Indigenous nations by "
  "treaty; the Arctic and sub-Arctic north is theirs (canon map).")
w('')
w("**4. The Pacific twentieth century.** Columbia is an Atlantic power with no California shipyards and no Hawaiian "
  "base. It fights no war with Spain in 1898, so Puerto Rico and the Philippines go free and Spain sells Guam with the "
  "rest of its Micronesian islands to Germany (1899); Hawaiʻi is never annexed. The Pacific war against Japan is won "
  "on the mainland by China and Russia and at sea largely by England; no Columbian army lands, so Korea is never "
  "partitioned, and no Columbian fleet stands in the Taiwan strait in 1950, so Taiwan stays Chinese. China becomes the "
  "Pacific and manufacturing pole (canon), Columbia the Atlantic naval and financial pole (canon), and Brazil, "
  "unhindered in the South Atlantic, the rising third (canon).")
w('')
w("**The isthmus and South America.** Guatemala is Maya, so the rest of the old Captaincy General (Honduras, El "
  "Salvador, Nicaragua, Costa Rica) is spared the Guatemalan dominance that broke our Federal Republic of Central "
  "America; it holds together as the Isthmian Union (canon name). Bolívar's republic keeps its 1831 name, New Granada, "
  "because Columbia is taken, and keeps Panama, because no northern power wanted a canal badly enough to pry it loose. "
  "The rest of Spanish South America, the Guianas and Brazil keep our borders: nothing in the League's story reaches "
  "them.")
w('')
w("**5. The Dutch Atlantic and the Low Countries (1560s-1680s).** Sea Beggars and Zeeland privateers water and sell "
  "at Kusamil and bleed the treasure fleets in the Channel; Parma's reconquest of the 1580s runs out of money, so the "
  "Dutch revolt keeps Flanders, Brabant and Antwerp. No Spanish (later Belgian) Netherlands survives: the Dutch "
  "Republic runs to the language line, and the Walloon south and Luxembourg, left to a bankrupt Spain, fall to Louis "
  "XIV and stay French. With no Belgium there is no Belgian king, no Congo Free State and no Belgian mandate in "
  "Ruanda-Urundi (chain 8). Amsterdam and Antwerp, with London, are the pair the League calls Atlantic Europe.")
w('')
w("**6. Darien and the two kingdoms of Britain (1698-1707).** The Company of Scotland's colony at Darien survives on "
  "supplies bought at Kusamil instead of starving; Scotland is not bankrupted, refuses the 1707 union and keeps its own "
  "crown after 1714. In 2035 there is an England (with Wales and Ulster) and a Scotland; the English state, without "
  "Scottish bases or the 1950s united deterrent, never builds nuclear weapons. Ireland goes free in 1922 and is "
  "partitioned as ours.")
w('')
w("**7. A stronger Dutch Asia (1650s-1820s).** The richer Republic is not overrun by France in 1795 as our Batavian "
  "Republic was, so England never seizes the Cape (1806) or Ceylon (1796), and with no need for the 1824 swap the "
  "Dutch keep Malacca and stop Raffles at Singapore. Results in 2035: a Dutch-speaking Cape that absorbed Basutoland "
  "and Swaziland (no English protectorates) and federated with the Boer republics as South Africa (Zuid-Afrika, capital "
  "Cape Town); Ceylon (Dutch until 1948, never renamed); Indonesia as one federal republic from Sumatra to the Malay "
  "peninsula and Singapore; northern Borneo under the Brunei sultan as North Borneo; and the Dutch keeping western New "
  "Guinea in 1962 (no Columbian pressure), then decolonising it with Australian Papua as one New Guinea.")
w('')
w("**8. Africa's scramble with different players (1870s-1960s).** With no Belgium, France takes the Congo basin on "
  "both banks after Brazza and decolonises it whole (Congo, capital Brazzaville); Ruanda and Urundi stay with German "
  "East Africa and pass with it to an English mandate, so they are federal states of Tanzania. England, stretched by "
  "the Dutch Atlantic, trades the Gambia to France in 1876 (an exchange our 1866-76 talks discussed): Senegambia. All of "
  "German Togoland goes with the Gold Coast after the great war: Ghana takes Togo. The Sudan's 1972 federal settlement "
  "holds, so there is no South Sudan. France, stretched in Europe by its Walloon provinces, saves on its African "
  "administration: it dissolves Upper Volta in 1932 as ours but never restores it (our 1947 restoration answered the "
  "Mossi chiefs' petition, which here fails), so the Mossi plateau and Bobo-Dioulasso stay in the Ivory Coast, the "
  "Yatenga and the Mouhoun in Mali, the Gourma and Dori in Niger; there is no Burkina Faso (ruling 1 Nov 2026). West "
  "African cacao (Ivory Coast, Ghana, Nigeria, Cameroon) is Chontalpa's rival and East African sisal competes with "
  "henequen. Elsewhere in West Africa the lines are the Anglo-French and Franco-Portuguese conventions of 1886-1898 and "
  "France's own internal lines, which nothing in the League's story touched; each entry gives its reason.")
w('')
w("**9. The Middle East and South Asia (1918-1971).** The Ottoman empire falls in the great war as ours (it was a "
  "European war, with Columbia on the Atlantic side), but the settlements differ where the players do: France, holding "
  "Wallonia and stretched in Europe, takes a smaller Levant mandate and never carves out Lebanon (Syria keeps Mount "
  "Lebanon), and England, stretched by the Dutch Atlantic, never pays for an emirate for Abdullah at the 1921 Cairo "
  "conference, so Transjordan, which Faisal's government ran from Damascus in 1918-20, stays Syrian (ruling 1 Nov 2026). "
  "England keeps the mandates that guard its India road, Palestine and Iraq (the Ottoman vilayets of Baghdad, Basra "
  "and Mosul), and Kuwait's 1899 bond and Aden as ours; when England leaves the Gulf in 1971 the Trucial sheikhdoms join Muscat and Oman as Trucial Oman; Persia "
  "never asks the world to say Iran. The Pacific war is fought through Burma and Bengal by England and China, and in "
  "1947 the United Bengal plan carries: the Raj leaves India, Pakistan (the west only) and Bengal, which reaches from "
  "Darjeeling to Chittagong. Cyprus is one federal state (no 1974 partition). Israel and Palestine stand on the "
  "1947-49 lines and are contested, as ours.")
w('')
w("**10. Eurasia and the rest of Europe.** Germany unifies in 1871 and again in 1990; Central and Eastern Europe's "
  "nation-states, the Soviet breakup of 1991 and the Balkan states follow their language lines as ours, because those "
  "were made in Europe's own wars. Two contingencies run differently: Russia and Belarus complete their 1999 union in "
  "2008, and Macedonia was never renamed. Nuclear weapons: Columbia and China (canon), Russia, France and India; "
  "England, Pakistan, Mexico, Brazil and the League have none, and the Treaty of Kusamil keeps the Caribbean basin "
  "nuclear-free.")
w('')
w("## 2. The Maya League and its ten member kingdoms")
w('')
w(para(L))
w('')
w(f"Area {L['area_km2']:,} km² on the canon map line (validator: 311,100): Yucatán peninsula ~139,000, Tabasco east of "
  "the Grijalva ~14,900, lowland Chiapas ~26,500, Belize ~22,300 (22,966 real), Guatemala ~108,700. Population 38.0 M "
  "(canon), 122 per km². Council of the mat: 90 seats, degressive: each kingdom at least 5, none above 18 (a fifth of the "
  "mat), the rest by population; the highland kingdoms hold 40 seats for 47 % of the people, which feeds the autonomy "
  "flashpoint. Maní is a League-held town, not a kingdom; the five founding houses are lineages. Kingdom borders follow "
  "the old provinces (kuchkabalo'ob) where they are known and Guatemalan department lines in the highlands; the dashed "
  "city-state lines in `maps/src/map3_maya.py` are superseded by these.")
w('')
w('| Kingdom | Seat (2035) | Main language | People | Seats | Area km² | Head |')
w('|---|---|---|---|---|---|---|')
cities = {c['name'].split(' (')[0]: c['pop_m'] for c in L['other_cities']}
cities["Ichkaansiho'"] = 6.0
for k in kings:
    seat = k['capital']['name']
    sp = cities.get(seat)
    seat_s = f"{seat} ({pop_s(sp)})" if sp else seat
    w(f"| {k['name']} | {seat_s} | {k['language']} | {pop_s(k['population_m'])} | {k['council_seats']} | "
      f"{karea(k):,.0f} | {k['head']} |")
w(f"| **League** | Ichkaansiho' | | **38.0 M** | **90** | ~311,000 | holpop Ix Sak Nikte' Chel Kan (of Chichén) |")
w('')
for k in kings:
    w(f"**{k['name']}.** {k['note']} [{k['tag']}]")
    w('')
w("## 3. States and regions, by continent")
w('')
for title, ids in CONT:
    w(f"### {title}")
    w('')
    for i in ids:
        w(para(S[i]))
        w('')
w("## 4. Alliances and treaties")
w('')
for a in W['alliances']:
    mem = ', '.join(S[m]['name'] for m in a['members'])
    w(f"- **{a['name']}** ({a['kind']}; {a['tag']}): {a['note']} Members: {mem}.")
w('')
w("The League joins no bloc (the three-hands rule: no partner above a quarter of any strategic good). " + W['trade_shares_note'])
w('')
w("## 5. Trade routes")
w('')
for t in W['trade_routes']:
    w(f"- **{t['name']}** ({t['volume']}; {t['tag']}): {', '.join(t['goods'])}.")
w('')
w("## 6. Flashpoints, 2035")
w('')
for f in W['flashpoints']:
    w(f"- **{f['name']}**: {f['note']}")
w('')
w("## 7. Military posture")
w('')
for m in W['military']:
    b = '; bases: ' + ', '.join(x['name'] for x in m['bases']) if m['bases'] else ''
    w(f"- **{S[m['state']]['name']}**: {m['posture'].rstrip('.')}{b}.")
w('')
w("## 8. The capital: Ichkaansiho' city plan (`canon/maya/city_plan.json`)")
w('')
w("On the real site of Mérida: the T'Hó platform on the Plaza Grande (plaza datum 9 m above sea), the coast 35 km north "
  "at Chicxulub, Tecoh 30 km south-south-east. Twelve census districts with the canon figures exactly (6,000,000 people "
  "on 1,000 km²), drawn as idealised sectors round the old core plus two corridors along the north and south sacbe; the "
  "36 % of forest and cenote parks lies inside them and the gaps between the fingers are the milpa, henequen and "
  "Chaak-share forest of the 2,600 km² capital district. Heights are typical roofs within the canon caps (25 storeys, "
  "roof screens about 86 m; nothing overtops the summit temple within 500 m of the platform).")
w('')
w('| District | People | km² | Typical roof | Form |')
w('|---|---|---|---|---|')
for d in C['districts']:
    w(f"| {d['name']} | {d['pop_k']:,}k | {d['area_km2']:g} | {d['height_m']} m | {d['storeys']} |")
w('')
w("**Water (2035 low).** Ten cenotes drawn as small rings, each with ground height, water table (80 cm at T'Hó, falling "
  "to 0 at the coast) and depth to water: about 8 m below the rim in the core, 14 m at Tecoh, under a metre at the coast. The "
  "Xlakah cenote at Dzibilchaltún is real; the others are placed by the keeper. The Umán aguada (cracked floor in May), "
  "the north-coast lagoon and the salt pans complete the water layer. **Sacred zone:** the one T'Hó platform, 600 by "
  "440 m, with the colonnaded hall, the summit temple and the rain-match ballcourt; the civic plaza, League hall, water "
  "court, draw-rights exchange, Commission house with the crisis room and the bean house stand just north of it, "
  "outside its paving line.")
w('')
w("**Transit.** Seven sacbe metro lines, 241 km station to station (canon ~240), all on viaducts with the deck 12 m "
  "up, wireless, no tunnels:")
for l in C['transit']['lines']:
    if l['service'] == 'metro':
        w(f"- **{l['id']} {l['name']}** ({l['colour']}): {' - '.join(s['name'] for s in l['stations'])}"
          f"{' (loop)' if l.get('loop') else ''}. {l.get('note', '')}")
w("- Regional trains on the same decks: " + '; '.join(
    f"{l['name'].replace('Regional: ', '')} ({' - '.join(s['name'] for s in l['stations'])})"
    for l in C['transit']['lines'] if l['service'] == 'regional') + '.')
w("Itzimná interchange takes three viaducts and four metro lines (L1-L4) plus the regional trains to Chichén, Maní and "
  "the coast, as canon says; the Yax ring crosses the radials at shared stations.")
w('')
w("**Landmarks.** " + '; '.join(f"{m['name']} ({m['height_m']} m)" for m in C['landmarks']) + '.')
w('')
w("## 9. Everything invented here (beyond earlier canon)")
w('')
INV = [
    "The Old-World drift (section 1, chains 5-10): the Dutch Netherlands to the language line, French Wallonia and "
    "Luxembourg; Scotland separate (Darien) and a non-nuclear England; a Dutch Cape (South Africa with Lesotho and "
    "Eswatini, capital Cape Town), Ceylon, Indonesia with Malaya and Singapore, North Borneo, New Guinea whole; Congo "
    "(both banks, capital Brazzaville), Tanzania with Rwanda and Burundi, Senegambia, Ghana with Togo, Sudan whole; "
    "Syria with Lebanon, Trucial Oman, Persia, Bengal, one Cyprus; Russia with Belarus; Kanaky; the names Burma and "
    "Macedonia; nuclear powers Columbia, China, Russia, France, India.",
    "The causal chain for Mexico keeping California to Texas (Spain fortifies the northern Gulf after losing Yucatán), "
    "and Mexico's west-bank Villahermosa as the Grijalva bridge city.",
    "Columbia as the official name from 1776; no Alaska purchase; the northern nations recognised by treaty, council "
    "seat at Sitka; Labrador and Nunavik (north of 55° N) in the Northern Nations.",
    "Upper Canada and Quebec never confederated and later republics; capital Toronto; Saint-Pierre to Quebec.",
    "The Kingdom of Hawaiʻi; Puerto Rico free in 1898; the Philippines free in 1898; Spain's 1899 sale of Guam with "
    "the rest of its Micronesian islands to Germany, so Guam and the Marianas are part of the Federated States of "
    "Micronesia; Samoa whole (with Tutuila).",
    "Korea unified since 1948; Taiwan part of China since 1950.",
    "The Eastern Caribbean Federation (Trinidad, Barbados, the Windwards and Leewards, the British and ex-Danish Virgin "
    "Islands, Anguilla, Montserrat), capital Port of Spain; the Bahamas with the Turks and Caicos; Jamaica with the "
    "Caymans.",
    "The Isthmian Union as a federation since the 1820s, capital San Salvador; New Granada (Colombia and Panama).",
    "Atlantic Europe with England and Scotland; the Atlantic Pact; the Southern Compact; the South-East Asian "
    "Association and the African Union with this world's members.",
    "Populations of every state except the League (38.0 M) and Mexico (75 M); world total 8.51 billion.",
    "The ten kingdoms' borders, populations (sum 38.0 M), council seats (sum 90, degressive with a floor of 5 and a "
    "cap of 18) and areas; seat cities Potonchán (Chontalpa, the attested Chontal port at the Grijalva mouth) and "
    "Kob'an (Verapaz); populations of Chactemal (240,000), Iximche' (330,000), Kob'an (210,000), Potonchán (380,000), "
    "Champotón (150,000), Campeche (250,000), Xelajú (450,000), Pole (50,000); Iztapa as the League's Pacific port; "
    "Chactemal includes all of Belize, Nojpetén includes Calakmul and the Lacandon forest, Chontalpa includes Acalan, "
    "the Términos lagoon and the Palenque lowlands, Verapaz includes Izabal.",
    "Trade splits among partners (Atlantic Europe 11 % and the Caribbean 9 % divided among members; 5.5 of the 6 % "
    "'others'); the grain, Gulf coaster, South Atlantic, Caribbean island, highland coach and St Lawrence routes and "
    "their goods; foreign bases; the Kashmir and South China Sea flashpoints.",
    "City plan: every district outline, the typical roof heights, cenote sites (except Xlakah), the Umán aguada, salt "
    "pans east of the harbour, the positions of the civic buildings (bean house and Commission house in the civic "
    "district), the seven metro line names, colours, routes and 46 stations, the four regional lines and their stops.",
]
for i in INV:
    w(f"- {i}")
w('')
w("## 10. Canon corrections made with this gazetteer")
w('')
w("- League area: the factbook's ~345,000 km² assumed all of Tabasco and ~45,000 km² of Chiapas; the canon map line "
  "gives ~311,000 km² (Tabasco east of the Grijalva ~14,900, lowland Chiapas ~26,500). The map wins; density becomes "
  "122 per km². Corrected in `canon/maya/factbook.md`.")
w("- Factbook section 4a: kingdom populations, seats, seat cities and languages now set (the table's 'not set' cells), "
  "summing to 38.0 M and 90 seats. Heads of Chactemal, Verapaz and Champotón stay not set.")
w("- The map's dashed city-state lines (seven areas) are superseded by the ten kingdoms in world_states.json; the "
  "cartographer redraws them from the JSON.")
w('')
w("For advisers (consultant check): all invented place and line names (Potonchán as a 2035 seat, Kob'an, Iztapa, "
  "Chen Ha', the Sak-K'an, Ek'-Chak and Yax line names), the kingdom borders against the colonial-era province maps, "
  "and the Isthmian Union's capital.")
open(os.path.join(ROOT, 'canon', 'maya', 'world_gazetteer.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('wrote world_gazetteer.md', len(out), 'lines')
