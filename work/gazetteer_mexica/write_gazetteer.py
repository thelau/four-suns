# -*- coding: utf-8 -*-
"""Write canon/mexica/world_gazetteer.md from world_states.json + city_plan.json (Mexica keeper, 31 Oct 2026).
The state paragraphs are generated so the readable gazetteer never drifts from the data; the logic sections are
written here."""
import json, os
from collections import OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
W = json.load(open(os.path.join(ROOT, 'canon', 'mexica', 'world_states.json'), encoding='utf-8'))
C = json.load(open(os.path.join(ROOT, 'canon', 'mexica', 'city_plan.json'), encoding='utf-8'))
S = {s['id']: s for s in W['states']}
tot = W['world_population_m']

HEAD = f"""# Cemanahuac universe: world gazetteer, 2035 (Mexica keeper, 31 Oct 2026)

Machine data: `canon/mexica/world_states.json` (states, alliances, trade routes, flashpoints, military) and
`canon/mexica/city_plan.json` (Tenochtitlan). Builders: `work/gazetteer_mexica/` (`states_mexica.py` holds every
entry; `build_world.py` cuts the canon lines from `maps/src/map1_mexica.py`; `build_city.py`; this file is written by
`write_gazetteer.py`). Spec: `docs/16-world-gazetteer-spec.md`. Validate with
`python3 scripts/validate_gazetteer.py mexica` (0 errors, 31 Oct 2026). Canon wins over this file where they differ:
`docs/canon/mexica-timeline.md`, `docs/canon/mexica.md` (Geopolitics), `canon/mexica/geopolitics.md`,
`canon/mexica/factbook.md`. Tags: **A** attested (as in our world), **AD** adapted (a real state, line or plan changed
by the divergence), **I** invented.

**World population 2035: {tot / 1000:.2f} billion** in {len(W['states'])} states, Federation units and stateless
regions. Our world's projection for 2035 is about 8.8 billion. The gap is almost all in the Americas (about 0.87
billion against our 1.08): no European mass migration ever reached the interior of either continent, the Federation
holds 150 M on land that in our world carries well over 200 M (our Mexico plus Texas and the south-west), the Atlantic
Republic is 200 M on the seaboard instead of a continental 350 M, and Brasil is a coastal 85 M. Asia (4.86 billion) and
Africa (1.86 billion) are close to our projections, because the demographic transition owes little to the silver;
Europe (0.71 billion with Russia) is a little smaller (no Latin American or South Asian imperial migration back into it).
"""

LOGIC = """
## The butterfly logic

One change: on 7 July 1520 Cortes dies at Otumba, and the smallpox Narvaez carried burns out on the Totonac coast
(it reaches the Valley only in 1558). Everything below follows from what that removes from the world: New Spain, and
with it Mexican silver as Spanish money and Mexico as Spain's base for everything beyond it.

**What the change removes, in order.** (1) No New Spain: no Zacatecas silver for Spain, no galleon to Manila, no
Legazpi (1565, from New Spain), no Spanish Philippines, no expeditions to Florida, New Mexico or California. (2) No
base for Peru: Pizarro never reaches Cajamarca-scale power, so there is no Potosi silver either (canon). (3) Spain
keeps only the Caribbean islands and Panama, cannot pay for them and leaves by about 1640 (canon). (4) The silver of
the Americas still flows, but westward and by weight: Zacatecco silver goes to China from the 1540s-70s on the Silver
Route, Acapolco-Maynila-Canton, under the Federation (canon). Europe, which in our world received most of it and
re-exported much of it to Asia, receives almost none.

**The Americas (canon frame).** The Federation from the Pacific at 35 N to the lower Mississippi, with its five
members and four treaty provinces; the Maya League; the Allied Nations of the plains, the Great Basin and California
under the Federation guarantee; the Northern Confederacies of the Great Lakes and the north-west (Onondaga among them)
by the wampum-and-cord treaty; the Southeastern Nations; the Atlantic Republic stopped at the Appalachian front
(1776/1783) and British North on the St Lawrence; the Free Caribbean (Compact of Havana, 1840); Tawantinsuyu; and in the
south the Muisca Union, the Carib League, the Amazon Confederacies, the Guarani Confederation, Wallmapu and a coastal
Brasil, all as the canon map draws them. What this gazetteer adds: the canon's collective names are split into the
nations that make them up (six Allied Nations, nine northern confederacies and Arctic nations, four Southeastern
Nations), each with its own council seat, and Central America south of the League, which the old map had shaded as
Federation by mistake, becomes five states that were never conquered (Spain's isthmus faded with the islands):
Cuzcatlan (the Nahuat Pipil), the Lenca Union, the Nicarao Confederacy, the Miskito Kingdom and the Isthmus
Confederacy. Alaska, Russian America that nobody bought, is a republic since 1918; Hawai'i is still a kingdom.

**Europe.** Habsburg power is what the change hurts first, because American silver backed Habsburg credit from the
1540s. (1) The Dutch revolt wins all seventeen provinces in the 1580s (the Pacification of Ghent holds) and France
never takes Artois and Walloon Flanders: the United Provinces run from Groningen to Arras. (2) The Spanish relief of
Malta comes too late (1565): Ottoman until 1914. (3) Portugal is never joined to Spain; the Succession War (1701-14)
ends in a partition into Castile (still styled Spain) and the Crown of Aragon; Britain returns Gibraltar in 1783.
(4) In the Empire, Charles V's Spanish-paid army never wins the Schmalkaldic War (1547): the Protestant princes keep a
loose Empire, and the Bohemian estates win in 1620 because no Spanish money reaches the White Mountain: the **Crown of
Bohemia** keeps Silesia (Prussia never takes it in 1742). (5) Without silver-backed loans the Habsburgs lose Royal
Hungary to the Ottomans after 1540, and no Habsburg army reconquers it after 1683; the Transylvanian princes and the
Danube principalities free themselves as the Ottoman tide ebbs and federate on Kossuth's attested plan (1862): the
**Danubian Confederation** from Slovenia and Slovakia to Moldavia and Serbia. Bulgaria keeps its San Stefano Macedonia
(1878) and Albania its Kosovo, since no Congress of great powers cut them back. (6) A Habsburg house without Bohemia or
Hungary is one German house among many; Brandenburg never gains Ducal Prussia (a Polish fief until 1657 in our world)
nor Silesia, so there is no great Prussia. The 1848 Frankfurt parliament succeeds: **Germany** is a federation of the
German states with Austria, from the Rhine to the Oder. (7) No Prussia, a weak Austria and a Russia held at the Dnieper
mean no partitions of Poland (1772-95): the **Commonwealth of the Three Nations** (the Hadiach union of 1658, A, that
failed in our world) runs from Konigsberg and Gdansk to Kyiv. (8) Russia, shut out of the west, turns south and east:
the Black Sea steppe and Crimea (1783), the Caucasus and Turkestan (independent since 1991), Siberia, but never Alaska
(no buyer) and never the Amur and the Ussuri (no weakened Qing, below); its Baltic provinces (1721) left in 1918.
Scandinavia, Italy, Switzerland, Ireland and Britain keep borders like ours, each for its own stated reason (copper and
Baltic tolls, Italian and Irish questions); the 1945 border moves and expulsions never happened.

**Asia.** The Ming and the Qing still run on American silver (canon: China depends on it), but it arrives across the
Pacific under Mexica terms. Europe has little bullion to pay for Asian goods, so the East India companies stay
traders and never become armies. That single fact removes British India: no Company wars, no Plassey-scale conquest,
no Raj. The Mughal successor states of the 1700s become nations: Hindustan, the Maratha Union, Bengal (the whole
subah, never partitioned), Hyderabad, Mysore, Travancore, Rajputana, the Sikh Punjab with Kashmir, Sindh, Kalat, a
Nepal that keeps Kumaon and Sikkim, a Burma that keeps Assam, a Lanka under Kandy. With no Indian opium there is no
opium trade to reverse China's silver flow, no Opium Wars and no treaty ports: China keeps Taiwan, Hong Kong, Macao
and the Amur and Ussuri lands (Nerchinsk, 1689, still holds). With no Atlantic power on the Pacific there is no
Perry: Japan opens slowly and builds no empire, so Korea is one state. The Dutch, rich at home but short of silver in
Asia, hold the spice islands and Batavia for a century and lose them; the sultanates survive: Johor-Riau across the
Strait (never split in 1824), Mataram on Java, Aceh, the Sriwijaya Union of Sumatra, Gowa on Sulawesi, Brunei with
Sarawak, and the Sultanate of Maynila (canon) with Sulu's North Borneo. Siam keeps Laos, Angkor and the northern Malay
states; Vietnam and Cambodia were never French.

**The Middle East and the Indian Ocean.** With no India to protect, Britain stays out of the 1839-40 Oriental crisis:
Muhammad Ali's Egypt keeps Syria, the Hejaz and the Sudan and is a great power of the Nile and the Levant (Jerusalem one
province, never partitioned); the Ottoman State keeps Anatolia, Mesopotamia to Kuwait and Cyprus, its price revolution
milder without American silver. Without British treaties in the Gulf, the Omani sea state of Said bin Sultan is never
split (the 1861 Canning award did that): Oman and Zanzibar holds the Trucial coast, Zanzibar and the Swahili coast.
Persia keeps Herat (taken 1856, A) and Bahrain; Najd absorbs Qatar; Yemen keeps Aden and Asir.

**Africa.** The scramble had a starter: Leopold II's Congo and the Berlin Conference (1884-85). With the Seventeen
Provinces whole there is no Belgium, no Leopold and no conference. Colonies stay coastal and few: France in Algeria
(1830) and Senegal, Portugal in Angola and Mozambique, the Dutch Cape, British Sierra Leone, and Liberia from the
Atlantic Republic's freedmen. The rest of the continent modernised by trade and federated from its own states between
the 1880s and the 1960s, and its borders follow those states and their rivers, not colonial lines: Sokoto, Bornu,
Oyo, the Edo-Aro Federation, Asante, Dahomey, Kong, Moogo, Segou-Masina, Songhai, the Kel Tamasheq, Futa Jallon,
Kongo on both banks, the Lunda-Luba Union, Manyema (Tippu Tip's), the Nzadi river federation, Buganda, the Nyamwezi
federation, Kirinyaga, KwaZulu, the Transvaal, the Cape, Zimbabwe, Barotseland, Maravi, Merina Madagascar, an Ethiopia
with Massawa (1885, A) and a Somalia of the sultanates. Where an African border still matches ours, the entry says why
(an island, a kingdom's own frontier, a French Algeria that did happen).

**Oceania and the poles.** Britain still loses the thirteen colonies (1783) and still sends convicts to Botany Bay
(1788): Australia exists, smaller, and Western Australia left it in 1934 (the 1933 vote carried, A). No colonial power
reached the central Pacific: Hawai'i, Tahiti, Tonga, Samoa, Fiji and Kanaky are kingdoms or republics of their own;
the Marianas met the Silver Route as traders (Guahan is its 13 N waystation); New Guinea is one federation. Antarctica
and the sub-Antarctic islands are a treaty reserve.
"""

FED = """
## The Federation: core, members, provinces (ruling of 31 Oct 2026)

| Unit | Status | Capital | Population 2035 (M) | Territory |
|---|---|---|---|---|
""" + '\n'.join(
    f"| {S[i]['name']} | {S[i].get('status', 'federal core')} | {S[i]['capital']['name']} | {S[i]['population_m']} | "
    + {'excan_tlatoloyan': 'Mexico without the units below and the Maya lands; the US south-west to the canon frontier',
       'tlaxcallan': 'Tlaxcala', 'purepecha': 'Michoacan', 'cholollan': 'Puebla-Cholula valley (ring)',
       'metztitlan': 'Sierra Alta of Hidalgo (ring)', 'yopitzinco': 'Costa Chica east of Acapolco (ring)',
       'huaxyacac': 'Oaxaca', 'gulf_coast': 'Veracruz south of the Tuxpan, with Coatzacualco',
       'huasteca': 'Panuco to Soto la Marina (canon map ring)', 'xoconochco': 'Tonala to the Suchiate (canon map ring)'}[i]
    + ' |' for i in ['excan_tlatoloyan', 'tlaxcallan', 'purepecha', 'cholollan', 'metztitlan', 'yopitzinco', 'huaxyacac',
                      'gulf_coast', 'huasteca', 'xoconochco']) + """
| **Federation** | | Tenochtitlan | **150.0** | **2.75 M km2, 55 per km2** |

The capital district (30 M) and the big federal cities (Acapolco 4 M, Tonallan 3.4 M, Yaanga 3.2 M, Zacatecco 3 M) lie
in the core; Coatzacualco (3.5 M) is a federal treaty port inside the Gulf province; Cholollan city (2 M) is the
member's seat. **Area corrected:** the factbook's 3.8 M km2 cannot fit the canon frontier; measured from these units the
Federation is 2.75 M km2 (core 2.46, members 0.08, provinces 0.21), so the national density is 55 per km2, not 39.
"""


def table_alliances():
    out = ['\n## Blocs and treaties\n', '| Bloc | Kind | Seat | Members | Note |', '|---|---|---|---|---|']
    for a in W['alliances']:
        mem = ', '.join(S[m]['name'] for m in a['members'])
        if a.get('observers'):
            mem += '; observers: ' + ', '.join(S[m]['name'] for m in a['observers'])
        out.append(f"| {a['name']} | {a['kind']} | {a.get('seat', '')} | {mem} | {a['note']} |")
    return '\n'.join(out) + '\n'


def table_routes():
    out = ['\n## Trade routes and the Federation\'s partners\n',
           'Shares of Federation trade (factbook: China 31, Free Caribbean 12, Atlantic Republic and British North 11, '
           'Tawantinsuyu 9, Maynila 7, Maya League 6, others 24; the keeper splits the 24 among the states below).\n',
           '| Route | From | To | Goods | Volume | Note |', '|---|---|---|---|---|---|']
    for r in W['trade_routes']:
        out.append(f"| {r['name']} | {S[r['from']]['name']} | {S[r['to']]['name']} | {', '.join(r['goods'])} | "
                   f"{r['volume']} | {r.get('note', '')} |")
    shares = sorted([(s['trade_share_pct'], s['name']) for s in W['states'] if s.get('trade_share_pct')], reverse=True)
    out.append('\n**Trade shares (%):** ' + '; '.join(f'{n} {v:g}' for v, n in shares) + '.')
    return '\n'.join(out) + '\n'


def flash():
    out = ['\n## Flashpoints\n']
    for f in W['flashpoints']:
        out.append(f"- **{f['name']}** ({f['lon']:.2f}, {f['lat']:.2f}): {f['note']}")
    out.append('\n## Military postures\n')
    for m in W['military']:
        b = '; '.join(x['name'] for x in m['bases'])
        out.append(f"- **{S[m['state']]['name']}**: {m['posture']} Bases: {b}.")
    return '\n'.join(out) + '\n'


ORDER = OrderedDict([('North America', 'North America, Central America and the Caribbean'), ('South America', 'South America'),
                     ('Europe', 'Europe'), ('Asia', 'Asia'), ('Africa', 'Africa'), ('Oceania', 'Oceania'),
                     ('Antarctica', 'Antarctica and the southern islands')])


def states():
    out = ['\n## States and regions\n']
    for cont, title in ORDER.items():
        out.append(f'\n### {title}\n')
        for s in W['states']:
            if s['continent'] != cont:
                continue
            cap = s['capital']['name'] if s.get('capital') else 'no capital'
            extra = ''
            if s.get('parent'):
                extra = f"; {s.get('status')} of the Federation"
            elif s.get('bloc'):
                extra = '; ' + {'allied_nations': 'one of the Allied Nations',
                                'northern_confederacies': 'one of the Northern Confederacies',
                                'southeastern_nations': 'one of the Southeastern Nations'}[s['bloc']]
            tr = f"; {s['trade_share_pct']:g} % of Federation trade" if s.get('trade_share_pct') else ''
            out.append(f"**{s['name']}** [{s['tag']}] — {s['kind']}{extra}; capital {cap}; {s['population_m']:g} M; "
                       f"to the Federation: {s['relation']}{tr}. {s['note']} *Why:* {s['why']}\n")
    return '\n'.join(out)


def city():
    d = C['districts']
    lines = C['transit']['lines']
    return f"""
## Tenochtitlan city plan (summary of `city_plan.json`)

Twelve districts on the real Basin of Mexico, laid out in kilometres from the Templo Mayor (-99.1313, 19.4346) in
the city kit's frame, tile {sum(x['drawn_km2'] for x in d):,.0f} km2 of built-up land (canon 2,000) for 30,000,000
people. The saline Lake Texcoco ({C['water'][0]['area_km2']} km2, canon 850) lies east of the straight dike at x = +3 and
reaches north into the Xaltocan arm; the fresh Xochimilco-Chalco lake ({C['water'][1]['area_km2']} km2, canon 200) lies
south of the Iztapalapa peninsula; the Tepeyacac hills, the Santa Catarina range and Chapoltepec park are unbuilt. The
Island (85 km2, 2.1 M) is 3-5 storeys (13 m roofs, cap 17 m) round the one sacred zone, the walled 350 m precinct;
Tlatelolco's plain merchant towers reach about 110 m, the Tepeyacac-Ecatepec belt has the highest typical roofs (75 m,
20-30 storeys), Xochimilco-Chalco is capped at 4 storeys; nothing anywhere exceeds 40 storeys (132 m). Landmarks sit at
the city kit's positions (L1-L14), with the Tetzcoco high court and codex archive in old Tetzcoco, the Tepetzinco
memorial island in the lake and the Tlacopan silver vault. Transit: the four canon trunk lines (Coatl, Atl, Cuauhtli,
Acatl; {sum(len(l['stations']) for l in lines if l['mode'] == 'rail')} stations drawn), the Tetzcoco causeway maglev
(22 km, about eight minutes), the three 1519 causeway trams, the Xochitl water route and the lake ferry, and four of the
28 cable lines including the canon Ehecatl line from the Nonoalco roof. No overhead wires anywhere.
"""


INVENTED = """
## Everything invented here (new with this gazetteer, 31 Oct 2026)

- **States and names (Americas):** the split of the Allied Nations into Pacific Shore Nations (seat Yelamu), Numu and
  Newe Nations (Timpanogos), Dine Bikeyah and the Pueblos (Ogha Po'oge), Oceti Sakowin and the Plains Confederacy (Paha
  Sapa), Comancheria (Wichita) and the Osage and Caddo League (Kappa); of the Northern Confederacies into the
  Haudenosaunee (Onondaga, canon), Ohio Confederacy (Kekionga), Anishinaabe Three Fires (Michilimackinac), Prairie
  Confederacy (Bdote), Iron Confederacy (Winnipeg), Niitsitapi (Mohkinstsis), Coast Salish and Plateau Nations (Celilo),
  Innu, Eeyou and Inuit Nations (Uashat); of the Southeastern Nations into the Cherokee (Chota), Muscogee
  (Tuckabatchee), Choctaw and Chickasaw (Bulbancha) and Calusa-Timucua (Calos); the Dene and Inuit North (Iqaluit);
  Alaska as a republic (1918, seat Sheetka); the Kingdom of Hawai'i surviving; Cuzcatlan, the Lenca Union, the Nicarao
  Confederacy (Quauhcapolca), the Miskito Kingdom (Bilwi), the Isthmus Confederacy (Panama, no canal); British North's
  seat at Quebec; the Free Caribbean's seat at Havana; the Muisca seat at Bacata, the Carib League at Caracas, the
  Amazon Confederacies at Manao, the Guarani at Lambare, Wallmapu at Puren, Brasil at Salvador.
- **Federation detail:** the populations of the five members and four provinces (sum 38.6 M; core 111.4 M); the rings
  of Cholollan, Metztitlan and Yopitzinco; the Huasteca's Veracruz edge on the Tuxpan; federal city names Yaanga (our
  Los Angeles, the Tongva name), Tonallan (Guadalajara's valley), Yanaguana (San Antonio), Chuk Shon (Tucson),
  Guayangareo (Morelia), Cuetlaxcoapan (Puebla), Chalchiuhcueyecan (Veracruz port), Tecuantepec; the Federation area
  2.75 M km2.
- **Old World:** the United Provinces with Artois and French Flanders; the Crown of Aragon (1713 partition) and Castile
  with Gibraltar; Malta Ottoman 1565-1914; Liechtenstein inside Switzerland; the Crown of Bohemia with Silesia (1620
  victory); Germany as the 1849 Frankfurt federation with Austria and Pomerania to the Oder; the Commonwealth of the
  Three Nations (Poland, Lithuania, Ruthenia; Hadiach 1658 kept, no partitions) with Konigsberg and Kyiv; the Danubian
  Confederation (Kossuth's 1862 plan realised); Bulgaria with Macedonia; Albania with Kosovo; Russia with the Black Sea
  steppe but without the Amur, the Ussuri, Alaska or anything west of the Dnieper; the Ottoman State with Mesopotamia, Kuwait and Cyprus; Egypt with the Levant, the Hejaz and the Sudan; Najd
  with Qatar; Yemen with Asir; Oman and Zanzibar with the Swahili coast; Persia with Herat and Bahrain; Afghanistan
  with Peshawar; the Sikh Punjab, Sindh, Kalat, Hindustan, the Maratha Union, Rajputana, Bengal, Hyderabad, Mysore,
  Travancore, a Nepal with Kumaon and Sikkim, a Burma with Assam, Lanka under Kandy, the protected Andaman and Nicobar
  islands; China with the Amur and Ussuri (Haishenwai); one Korea; Japan without an empire (capital Edo); Siam with
  Laos, Angkor and the northern Malay states; Johor-Riau, Brunei with Sarawak, Maynila with Sabah; Mataram, Aceh,
  the Sriwijaya Union, Bali and the Sunda Isles, Gowa, Maluku, Banjar; Papua as all New Guinea; Western Australia
  separate (1934); Tahiti, Samoa (whole), Tonga with Niue and Uvea, Kanaky, Guahan and the Marianas, the Carolines;
  every African state listed above except Algeria, Tunisia, Libya, Rwanda, Burundi, Lesotho, Eswatini, Liberia, Sierra
  Leone, Cape Verde and Sao Tome as kept from ours.
- **Blocs:** Council of the Southeastern Nations, European Concert, Arabian Sea League, Delhi Council, Straits Council,
  Council of African States; the membership lists of the canon blocs; the Pacific Compact's seat at Acapolco.
- **Routes and places:** the northern return on the Kuroshio, the Tehuantepec land bridge as a route, the Two Suns route
  (Acapolco-Rimaq), the Gulf-Atlantic lane, the Xicalanco coast road, the Hawai'i lane, the northern rail; the
  flashpoints Allegheny front, Darien canal question, Spratly shoals, Haishenwai and the Ussuri, Indus waters; bases
  outside canon (Red River crossing posts, the Atlantic Republic's Norfolk, Charleston and Bermuda, China's Canton and
  Haishenwai, Tawantinsuyu, the Maya forest command, Maynila, Russia's Sovetskaya Gavan).
- **Tenochtitlan plan:** every district ring and the lake outlines (Texcoco with its Xaltocan arm); the unbuilt Santa
  Catarina range; the routes and station names of lines 1-4 (Nahuatl altepetl and barrio names of the Basin, A as
  places), the maglev's two stations, the tram stops, the Xochitl water route's piers, the lake ferry, the Chapoltepec,
  Ajusco foothills and Iztapalapa heights cables and the Ehecatl line's route; the count of 28 cable lines and about 60
  water-bus routes; the Huey Tecpan and Tlatocan hall, the Tlacopan silver vault, embassy row, the Canton quarter, the
  AI halls and the saltworks as plotted points; the Tetzcoco high court and codex archive in old Tetzcoco.
"""

RULINGS = """
## Keeper rulings made with this gazetteer

1. **Federation area 2.75 M km2, density 55 per km2** (was 3.8 M km2 and 39): the canon frontier cannot hold more.
   Population 150 M stands. Changed in `canon/mexica/factbook.md`.
2. **Central America south of the Maya League is not Federation.** The factbook puts the Federation's lowest latitude
   at Xoconochco (about 15 N); the old map shaded Honduras to Panama as Federation by default. They are five states
   that were never conquered (above). `maps/src/map1_mexica.py` must be redrawn from `world_states.json`.
3. **The collective canon names stay as blocs:** "Allied Nations", "Northern Confederacies" and "Southeastern Nations"
   are the blocs (field `bloc`); their nations are separate entries. The Concord lists every Allied and Northern nation.
4. **Coatzacualco** lies in the Gulf coast treaty province but is a federal treaty port (canon); Acapolco is in the core.
5. **The Tetzcoco causeway** runs due east on the kit's line (y = 0) to its terminus at x = +25 on the eastern shore
   (Coatlinchan); old Tetzcoco town, with the high court and the codex archive, lies 8.5 km north of it in the same
   district, reached by the lake ferry and the shore tram. Lake Texcoco's 850 km2 includes the Xaltocan arm north of
   Ecatepec.
6. **No Panama canal exists**; the Tehuantepec freight maglev is the interoceanic link (canon names it).
7. **In-world place names** for foreign and allied cities use the attested Indigenous or local name where one exists
   (Yaanga, Bulbancha, Shikaakwa, Tkaronto, Bdote, Bacata, Nshasa, Eko); Spanish colonial names survive only where Spain
   actually ruled (Havana, Santo Domingo, San Juan, Panama, Castile's own towns).
8. **Central and eastern Europe drift** (coordinator review, 31 Oct 2026): the first draft kept our borders east of the
   Rhine; replaced by the Habsburg-credit chain above (Schmalkaldic War, White Mountain, Royal Hungary, no Prussia, no
   partitions, Russia turned south and east). Only units with a stated reason keep our-world borders.
"""

md = HEAD + LOGIC + FED + table_alliances() + table_routes() + flash() + states() + city() + INVENTED + RULINGS
out = os.path.join(ROOT, 'canon', 'mexica', 'world_gazetteer.md')
open(out, 'w', encoding='utf-8').write(md)
print('wrote', out, len(md.split()), 'words')
