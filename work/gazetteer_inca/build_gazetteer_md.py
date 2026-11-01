import json, os
ROOT = '/Users/laurentthevenet/Documents/four-suns'
HERE = os.path.dirname(os.path.abspath(__file__))
W = json.load(open(ROOT + '/canon/inca/world_states.json', encoding='utf-8'))
C = json.load(open(ROOT + '/canon/inca/city_plan.json', encoding='utf-8'))
why = json.load(open(HERE + '/why_inca.json', encoding='utf-8'))
S = {s['id']: s for s in W['states']}

out = []
P = out.append
P('# Tawantinsuyu universe: world gazetteer, 2035 (keeper of the Inca world, 31 Oct 2026)')
P('')
P('Machine data: `canon/inca/world_states.json` (states, alliances, trade routes, flashpoints, military) and '
  '`canon/inca/city_plan.json` (Qosqo). Spec: `docs/16-world-gazetteer-spec.md`. Validate with '
  '`python3 scripts/validate_gazetteer.py inca`. Canon wins over this file where they differ: `docs/canon/inca-timeline.md`, '
  '`docs/canon/inca.md` (Geopolitics), `canon/inca/geopolitics.md`, `canon/inca/factbook.md`. Tags: **A** attested (as in our world), '
  '**AD** adapted (a real state or plan changed by the divergence), **I** invented.')
P('')
P(f"**World population 2035: {W['world_population_m'] / 1000:.2f} billion** in {len(W['states'])} states and stateless regions. "
  'Our world\'s projection for 2035 is about 8.8 billion. The gap is almost all in North America: canon gives Mexico 140 M '
  'while it holds the old south-west from Texas to California (in our world those six states alone will hold over 90 M), '
  'and Alleghania, an Atlantic republic without a Pacific boom, is smaller than our United States. The Philippines are '
  'smaller too (105 M, fixed by the Compact\'s canon 380 M). Elsewhere populations follow our projections, because '
  'the demographic transition owes nothing to the Andes.')
P('')
P('## The butterfly logic')
P('')
P('One change: in November 1532 Atahualpa does not walk into the plaza at Cajamarca. Everything below follows from what that '
  'removes from the world: the Andean empire as a Spanish colony, and with it Potosí\'s silver as Spanish money. In our world '
  'Potosí and the Peruvian mines supplied most of the silver Spain shipped from 1570 to 1650. Here silver still leaves the '
  'Andes, but by weight, under bounded consent, westward from Rimaq to Manila and Canton (c. 1570 onward), and the Inca, not '
  'Spain, hold the account. Spain keeps what Cortés took in 1521 (Mexico, the isthmus, New Granada from 1537, the Caribbean it '
  'already held, and the Philippines, reached from Mexico in 1565), but is the poorer power of Europe from the 1550s.')
P('')
P('**The Americas.** Canon fixes the frame: Tawantinsuyu from the Angasmayo (the Mayo river, north of Pasto) to the Maule; the '
  'Southern Nations (Mapuche) beyond the Maule; the Amazon Nations in the lowlands beyond Antisuyu; the Spanish-descended '
  'successor states Mexico and New Granada to the north; Portuguese-descended Brazil beyond Chiquitania; English Alleghania, '
  'Rupert\'s Land and French Québec in the north, with the Arctic under its own peoples. What this gazetteer adds: Chile and '
  'Argentina never exist (Valdivia marched from Peru, and Buenos Aires grew as Potosí\'s back door), so the Mapuche frontier '
  'never closes and the Plata is split between a small Spanish river republic (the Plata Republic), a Guarani-first republic at '
  'Asunción, and a Brazil that kept the Banda Oriental. Brazil is large (canon 230 M, the strongest army south of the Rio Grande, '
  'Madeira dams, a border on the Madre de Dios through Pando), because Portugal was never joined to Spain. The Caribbean divides '
  'as our colonial powers divided it, then federates: a Spanish Antillean Confederation, Haiti, and an English West Indies '
  'Federation. Central America keeps our five republics.')
P('')
P('**Europe.** The power hurt most is Spain. Philip II paid the Army of Flanders, the Armada and the Mediterranean war with '
  'Peruvian silver; without it (1) the Dutch revolt wins all seventeen provinces in the 1580s: a United Netherlands of our '
  'Netherlands, Belgium and Luxembourg; (2) there is no 1580 Iberian union, so Portugal stays independent, keeps its sea empire '
  'and is never the Dutch target in Asia; (3) the Catalan revolt of 1640 succeeds: Catalonia with Valencia, the Balearics and '
  'Roussillon; (4) Spain\'s Mediterranean war (Tunis 1535, Lepanto 1571) is weaker, so the Ottoman sea frontier holds and the '
  'Maghreb regencies are never French. Further from Spain the national map is close to ours, because language revivals and '
  'old kingdoms (Poland, the Baltic, Scandinavia, Italy, Germany, Hungary) owe nothing to the Andes. Two later differences, '
  'both stated as this universe\'s own history: Elizabeth of Russia outlives 1762, so Königsberg stays Russian; and after the '
  '1917 revolution no union of republics rebuilds the Russian empire, so the borderlands that broke away in 1917-18 (Ukraine, '
  'Belarus, the Baltic, the Caucasus, Turkestan) stay apart, while the federations made in 1918 (Czechoslovakia, the South Slav '
  'Union) are never dissolved. Ireland is whole (Home Rule passed in 1886).')
P('')
P('**Africa.** The Atlantic slave trade and the 19th-century scramble still happen (they were driven by Brazil, the Caribbean, '
  'Britain and France), but with a different cast: no Belgium (the Congo goes to the United Netherlands), a strong Portugal (the '
  '1886 Rose-Coloured Map from Angola to Mozambique is realised: Zambezia), a Dutch Cape never seized by Britain, a Spain too weak '
  'to take Morocco\'s north or the Sahara, an Ottoman north (the regencies of Algiers, Tunis and Tripoli are independent '
  'successors, not colonies), Egypt keeping the Sudan, and Ethiopia receiving Massawa in 1885. Decolonisation by weaker Atlantic '
  'powers came as federations (West African, Equatorial, East African), the plans that failed in our 1960s.')
P('')
P('**Asia.** The Ming and Qing silver economy still runs on American silver, but it arrives under Inca terms through Manila, '
  'and China\'s 19th century has no treaty-port humiliation strong enough to take Hong Kong or Taiwan: China (about 1.41 B) is '
  'the largest economy and Tawantinsuyu\'s first partner, never its master. Japan builds no empire, so Korea is one state and '
  'Ryukyu stays a kingdom (a Compact member and neutral port). Portugal\'s longer hold on Malacca, Goa and Timor and the '
  'absence of the Cold War give a Malaya that never split, a single Union of India without the 1947 partition, and a '
  'Nusantara in the Dutch Indies frame. The Ottoman state survives as a federal Commonwealth from the Bosporus to Basra; '
  'the Gulf emirates form one union; Iran, Afghanistan, Arabia, Yemen and Oman keep their old cores.')
P('')
P('**Oceania and the poles.** The Pacific is the Compact\'s sea. The Hawaiian kingdom was never annexed and federates with '
  'Tahiti, Rapa Nui, Mangareva, the Marquesas, Samoa and Tonga as the Polynesian Union (canon). Aotearoa honours the 1840 treaty '
  'and passed the nuclear-free law of 1987 that the Compact adopted. The Dutch, never ruined by Spain\'s wars, settled the west '
  'coast of the continent as New Holland; Britain settled the east. Antarctica, the Galápagos and the Spratly shoals are '
  'stateless reserves.')
P('')
P('## Blocs and treaties')
P('')
for a in W['alliances']:
    if a['id'] == 'hatun_tinkuy':
        P(f"- **{a['name']}**: every state; seat {a.get('seat')}. {a['note']}")
        continue
    mem = ', '.join(S[m]['name'] for m in a['members'])
    extra = ''
    for k, lab in (('associates', 'associate'), ('dialogue_partners', 'dialogue partner'), ('observers', 'observer')):
        if a.get(k):
            extra += f"; {lab}: {', '.join(S[m]['name'] for m in a[k])}"
    P(f"- **{a['name']}** ({a['kind']}): {mem}{extra}. {a['note']}")
cp = [s for s in W['states'] if 'pacific_compact' in s['alliances'] and s['id'] in
      next(x for x in W['alliances'] if x['id'] == 'pacific_compact')['members']]
P(f"- Compact population check: {sum(s['population_m'] for s in cp):.0f} M (canon about 380 M). The eight smaller coast states "
  'named here for the first time: Aotearoa, Fiji, the Melanesian Federation, the Micronesian Federation, Ryukyu, El Salvador, '
  'Nicaragua and Costa Rica.')
P('')
P('## The four suyu (subdivisions of Tawantinsuyu)')
P('')
T = S['tawantinsuyu']
P(T['subdivisions_note'])
P('')
for d in T['subdivisions']:
    cities = (' Cities: ' + ', '.join(d['cities']) + '.') if d['cities'] else ''
    P(f"- **{d['name']}** ({d['seats']} seats, {d['population_m']} M): {d['note']}{cities}")
P('')
P('## Trade routes (Inca trade shares from the factbook)')
P('')
for r in W['trade_routes']:
    P(f"- **{r['name']}** ({r['volume']}): {S[r['from']]['name']} to {S[r['to']]['name']}; {', '.join(r['goods'])}. {r.get('note', '')}")
P('')
P('Partner shares of Inca trade (sum 100): ' + ', '.join(f"{s['name']} {s['trade_share_pct']}" for s in
                                                       sorted(W['states'], key=lambda s: -(s['trade_share_pct'] or 0)) if s['trade_share_pct']) +
  '. The factbook\'s "India/Gulf via Canton 12" is split India 7, Gulf Union 3, Arabia 1, Oman 1; "Alleghania and Rupert\'s Land 3" is split 2 and 1.')
P('')
P('## Flashpoints')
P('')
for f in W['flashpoints']:
    P(f"- **{f['name']}**: {f['note']}")
P('')
P('## Military postures')
P('')
for m in W['military']:
    P(f"- **{S[m['state']]['name']}**: {m['posture']} Bases: {', '.join(b['name'] for b in m['bases'])}.")
P('')
P('## States and regions')
order = ['South America', 'North America', 'Europe', 'Africa', 'Asia', 'Oceania', 'Antarctica']
for cont in order:
    P('')
    P(f'### {cont}')
    P('')
    for s in [x for x in W['states'] if x['continent'] == cont]:
        cap = s['capital']['name'] if s['capital'] else 'no capital'
        rel = '' if s['relation'] in ('self',) else f"; to Tawantinsuyu: {s['relation']}"
        local = f" ({s['name_local']})" if s.get('name_local') else ''
        P(f"**{s['name']}**{local} [{s['tag']}] — {s['kind']}; capital {cap}; {s['population_m']:g} M{rel}. "
          f"{s['note']} *Why:* {why[s['id']]}")
        P('')
P('## Qosqo city plan (summary of `city_plan.json`)')
P('')
P('Twelve districts on the real Huatanay valley, from the north-west rim above Karmenqa to the Rumiqolqa gate, tiling the '
  f"built footprint ({sum(d['drawn_km2'] for d in C['districts']):.0f} km2 drawn; with the 9.5 km2 of terrace gardens that three districts count as their land, the canon 160 km2 of city land) for 4,000,000 people. Heights: the "
  'puma core keeps its 1532 two storeys (7 m), Qolqampata 3-5 storeys, the tallest towers (18-20 storeys, about 66 m) in '
  'Wanchaq and Larapa; nothing above the 3,750 m line or on a ridgeline. One sacred zone: the Qorikancha precinct and its maize '
  'garden. Transit: the wine-coloured valley line (18 stations), four trunk lines in the suyu colours meeting at Wanchaq '
  '(the navy Chinchaysuyu line with its rack section over the north-west rim), six principal tram routes of the 140 km network, '
  'nine gondola lines and the qollqa freight ropeway. No overhead wires on any rail.')
P('')
P('## Everything invented here (new with this gazetteer, 31 Oct 2026)')
P('')
inv = [
    'States and names: Plata Republic, Guarani Republic, Guiana, Antillean Confederation (on Betances\' plan), West Indies Federation (surviving), '
    'Kalaallit Nunaat (independent), Aotearoa as a Compact member, Melanesian Federation, Micronesian Federation, Ryukyu (kingdom), '
    'New Holland (capital Zwanenburg), Galápagos Compact Reserve, Spratly Shoals Reserve, United Netherlands, Catalonia, '
    'Ottoman Commonwealth, Gulf Union, Union of India (unpartitioned), Nusantara, Malaya (with Singapore and Brunei), Korea (one state), '
    'Turkestan, Transcaucasian Federation, Czechoslovakia and South Slav Union (never dissolved), Ireland (whole), Romania with Bessarabia, '
    'Ukraine with Crimea, Russia holding Königsberg since 1762, Egypt and the Sudan, Ethiopia with Massawa, Somali Republic, '
    'East African, West African and Equatorial Federations, Cape Verde and Guinea, Congo (Dutch-ruled 1885-1960), Zambezia, Cape Union.',
    'The Polynesian Union\'s extent beyond the four places canon names (Tahiti, Rapa Nui, Mangareva, the Marquesas): Hawai\'i, Samoa, Tonga, the Cooks, Niue, Tuvalu, Wallis, Pitcairn and Tokelau.',
    'Seats: Southern Nations at Temuko; Amazon Nations\' council at Iquitos; Indigenous Nations of the North at Sǫmbak\'è (Yellowknife); '
    'Alleghania at Philadelphia; Rupert\'s Land at Winnipeg; Brazil at Rio de Janeiro; Russia at St Petersburg; Burma at Mandalay; '
    'Ryukyu at Shuri.',
    'Borders: the Atuel line in Mendoza and the Salado line in Buenos Aires province for the Southern Nations; Nariño inside '
    'Tawantinsuyu (the Angasmayo read as the Mayo river); Ecuador\'s Orellana and Pastaza and Peru\'s Loreto, Ucayali and Madre de Dios '
    'in the Amazon Nations; Pando in Brazil; Santa Cruz in the Guarani Republic; Rapa Nui in the Polynesian Union.',
    'Suyu boundaries (sector bearings from Haukaypata 245/315/100/170 degrees and the cut lines in Junín, Puno, La Paz and Cochabamba); the nuclear-free zone\'s non-Compact members; capital and city populations outside Tawantinsuyu.',
    'Blocs: the eight smaller Compact coast states (named above); the Monsoon Concord; the Atlantic Concert\'s member list; '
    'the Canton Trade Circle\'s member list.',
    'Routes and places: the Acapulco route, the sea road to Te Moana Nui, the Canton-Monsoon lane, the Maule road, the Chiquitania line, '
    'the northern rail, the Amazon river road, the New Granadan isthmus canal (1921).',
    'Military bases outside canon: Brazil\'s Madeira and Acre-Pando commands, New Granada\'s Popayán command, Mexico\'s Acapulco fleet, '
    'Alleghania\'s Puget Sound base.',
    'Qosqo plan: every district ring; station names (Ttio, Kachipampa for our San Sebastián, Sucsu and Aucaylli for the ayllus of our '
    'San Jerónimo, Saylla Bridge, Huasao, Kispikancha, Rim halt, the three trunk portals, Larapa North, Embassy quarter); the routes of '
    'the green, red and ochre trunk lines; the six tram routes and their colours; the nine gondola lines and their stations; '
    'the sites of the Kasana audience hall, the Council chamber at Hatunkancha, the Panaca Council house, the Great Quipu hall (Qayra '
    'hill), the Defence House spur, the epidemic memorial on Kusipata, the Larapa stadium and the airship mast on the Anta plain.',
]
for i in inv:
    P(f'- {i}')
P('')
P('## Keeper rulings made with this gazetteer')
P('')
P('1. **Area of Tawantinsuyu: 2.4 M km2, density 38 per km2** (was 4.2 M km2 and 21 per km2). The old figure cannot fit the canon '
  'borders: all of Peru, Ecuador and Bolivia plus the southern valleys to the Maule make only about 3.6 M km2. Measured from the '
  'units: Kitu to Putuqsi 1.4 M km2 (Ecuador 0.2, Peru 0.73, the Bolivian highlands 0.45, Nariño), the southern valleys to the '
  'Maule 1.0 (Chile 0.37, Cuyo and the north-west 0.61). The 90 M population stands.')
P('2. **Valley line 35 km, 18 stations** (was 32 km): Karmenqa to the Rumiqolqa gate is 34 km in a straight line on the real valley.')
P('3. **Brazil is drawn at its canon size** (230 M, Madeira, Madre de Dios border through Pando), not as the Atlantic coastal strip '
  'of the old map; the Amazon Nations shrink to the western Amazon lowlands (2.9 M km2 for 6 M people), and Paraguay and the '
  'Argentine north-east become the Guarani Republic.')
P('4. **No more grey "other states"**: every Natural Earth unit has one owner (validated).')
P('5. **The four suyu** are drawn as Council quarters with seat-proportional populations (Chinchaysuyu 40.05 M, Qullasuyu 25.05, '
  'Kuntisuyu 16.95, Antisuyu 7.95); Kuntisuyu holds the whole Pacific slope south of Nazca to the Maule valley, Antisuyu the whole '
  'montane eastern slope; Cusco, Junín, Puno, La Paz and Cochabamba are split by clips. Qosqo is not a fifth unit.')
P('6. **Pacific nuclear-free zone treaty** membership is wider than the Compact: the twelve Compact members plus the Southern Nations, '
  'Guatemala, Honduras, New Granada (1991), Australia and New Holland (1994).')
P('7. **Qosqo against the terrain** (30 m DEM): every district ring is clipped to land below the 3,750 m line and the protected '
  'sites (Saqsaywaman park, Q\'enqo, Tipón, Piquillaqta, Huacarpay lake); the built footprint is about 150 km2. The fact board\'s '
  'larger areas for the core, Qolqampata and Kayaukachi-Chakillchaka count their unbuilt terrace gardens above the line '
  '(terraces are allowed there, buildings are not); populations stand. The fact board\'s district areas are statistical areas: '
  'for those three districts city_plan.json records terrace_km2 (1.5, 5.2 and 2.8 km2), so that area_km2 = drawn_km2 + '
  'terrace_km2, and the board\'s "built-up area" of 160 km2 is the same statistical figure (ruling 1 Nov 2026). No exception is made for cable stops: every station stays '
  'below the line (highest 3,715 m). The Karmenqa terminus, Kayaukachi, Pumaqchupan (now on its landmark) and the Rumiqolqa gate '
  '(on the valley neck at about 3,070 m) were moved onto the real ground.')
open(ROOT + '/canon/inca/world_gazetteer.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(len('\n'.join(out).split()), 'words')
