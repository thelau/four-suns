"""Builder for canon/inca/world_states.json and the state section of canon/inca/world_gazetteer.md.
Keeper of Tawantinsuyu, 31 Oct 2026. Run: python build_world_inca.py <repo root>"""
import json, sys, os

ROOT = sys.argv[1] if len(sys.argv) > 1 else '/Users/laurentthevenet/Documents/four-suns'

NI = ['GBR-2083', 'GBR-2135', 'GBR-2136', 'GBR-2089', 'GBR-2085', 'GBR-2086', 'GBR-2102', 'GBR-2100', 'GBR-2773',
      'GBR-2095', 'GBR-2096', 'GBR-2097', 'GBR-2082', 'GBR-2098', 'GBR-2137', 'GBR-2099', 'GBR-2093', 'GBR-2084',
      'GBR-2091', 'GBR-2088', 'GBR-2087', 'GBR-2092', 'GBR-2090', 'GBR-2101', 'GBR-2094', 'GBR-2103']
CATALAN = ['ESP-5809', 'ESP-5820', 'ESP-5831', 'ESP-5846', 'ESP-5814', 'ESP-5849', 'ESP-5803', 'ESP-5808']
CHL_SOUTH = ['CHL-20010', 'CHL-2702', 'CHL-2700', 'CHL-2701', 'CHL-2704', 'CHL-2691', 'CHL-2692']
USA_SW = ['USA-3521', 'USA-3523', 'USA-3526', 'USA-3520', 'USA-3524', 'USA-3536']   # CA NV UT AZ NM TX

# clip = this state takes the part of `from` (a unit owned by another state) that lies inside `ring`
MAULE_SOUTH = [[-73.6, -35.28], [-73.2, -35.28], [-72.42, -35.32], [-72.1, -35.42], [-71.75, -35.52], [-71.4, -35.62],
               [-71.1, -35.78], [-70.8, -35.93], [-70.45, -36.05], [-70.2, -36.6], [-70.2, -37.2], [-73.6, -37.2], [-73.6, -35.28]]
ATUEL_SOUTH = [[-70.45, -36.05], [-70.15, -35.7], [-69.9, -35.32], [-69.45, -35.08], [-68.8, -35.0], [-68.0, -35.05],
               [-66.3, -35.05], [-66.3, -38.2], [-71.2, -38.2], [-71.2, -36.05], [-70.45, -36.05]]
SALADO_SOUTH = [[-63.6, -35.05], [-63.2, -35.2], [-62.3, -35.3], [-61.4, -35.45], [-60.5, -35.6], [-59.6, -35.72],
                [-58.7, -35.82], [-57.9, -35.85], [-57.37, -35.76], [-56.0, -35.6], [-56.0, -41.5], [-63.6, -41.5], [-63.6, -35.05]]
RAPA_NUI = [[-110.0, -28.0], [-104.5, -28.0], [-104.5, -26.0], [-110.0, -26.0], [-110.0, -28.0]]
NUNAVIK = [[-80.0, 55.0], [-55.0, 55.0], [-55.0, 63.5], [-80.0, 63.5], [-80.0, 55.0]]
LABRADOR = [[-68.0, 51.0], [-57.2, 51.0], [-56.9, 51.45], [-55.6, 51.9], [-55.0, 52.5], [-55.0, 61.0], [-68.0, 61.0], [-68.0, 51.0]]


def S(id, name, kind, cont, units, cap, pop, gov, rel, note, tag, why, alliances=(), trade=None, cities=(), clip=None,
      name_local=None):
    u = {'adm0': [], 'adm1': [], 'minus_adm1': []}
    for k, v in units.items():
        u[k] = list(v)
    d = dict(id=id, name=name)
    if name_local:
        d['name_local'] = name_local
    d.update(kind=kind, continent=cont, units=u, clip=clip,
             capital=(None if cap is None else dict(name=cap[0], lon=cap[1], lat=cap[2])),
             other_cities=[dict(name=c[0], lon=c[1], lat=c[2], **({'pop_m': c[3]} if len(c) > 3 else {})) for c in cities],
             population_m=pop, government=gov, relation=rel, trade_share_pct=trade, alliances=list(alliances),
             note=note, tag=tag)
    d['_why'] = why
    return d


PC, AC, CC, MC = 'pacific_compact', 'atlantic_concert', 'canton_circle', 'monsoon_concord'
NFZ = 'pacific_nfz_1987'
st = []
A = st.append

# ------------------------------------------------------------------ THE AMERICAS
A(S('tawantinsuyu', 'Tawantinsuyu', 'focus', 'South America',
    {'adm0': ['PER', 'ECU', 'CHL'],
     'minus_adm1': ['PER-585', 'PER-583', 'PER-572', 'ECU-1270', 'ECU-1286', 'ECU-1288'] + CHL_SOUTH,
     'adm1': ['BOL-1936', 'BOL-1937', 'BOL-1939', 'BOL-1291', 'BOL-1292', 'BOL-1941', 'COL-1406',
              'ARG-1301', 'ARG-1303', 'ARG-1305', 'ARG-1300', 'ARG-1302', 'ARG-1273', 'ARG-1275']},
    ('Qosqo', -71.9787, -13.5167), 90.0,
    'Sapa Inca (sacred head of state for life, assent by the final knot); Council of the Four Quarters (600 delegates) makes law and elects the Inkap rantin, who governs',
    'self', 'The Inca state that Atahualpa kept by refusing Cajamarca in 1532: the four suyu from the Angasmayo (Mayo river) to the Maule, the keystone of the Pacific Compact, moneyless, defence-only.',
    'I', 'The single divergence. Borders are the 1532 limits (Angasmayo north, Maule south) plus the montane Antisuyu slope; the lowlands beyond belong to the Amazon Nations by the Amazon Cord.',
    alliances=[PC, 'maule_cord', 'amazon_cord', NFZ],
    cities=[('Rimaq', -77.03, -12.05, 7.2), ('Kitu', -78.47, -0.18, 3.1), ('Chukiwitu', -69.89, -15.89, 2.6),
            ('Tumi', -79.03, -8.11, 1.9), ('Arikipa', -71.54, -16.40, 1.6), ('Ayakuchu', -74.22, -13.16, 0.9),
            ('Putuqsi', -65.75, -19.58, 0.45), ('Tiwanaku-Wiñay', -68.67, -16.55, 0.4)]))
A(S('southern_nations', 'Southern Nations', 'confederacy', 'South America',
    {'adm1': CHL_SOUTH + ['ARG-1276', 'ARG-1297', 'ARG-1274', 'ARG-1271', 'ARG-1272', 'ARG-1296']},
    ('Temuko', -72.59, -38.74), 9.0,
    'Mapuche confederacy of lof and regional councils under a lonko of lonkos (Aylla Namku) and the great parliament; militia nation, no standing army',
    'ally', 'The Mapuche and their Pehuenche, Huilliche and Tehuelche neighbours, never conquered by Inca, Spain or a republic; bound to Tawantinsuyu by the Maule Cord (1810s, renewed 2021).',
    'AD', 'Attested: the Mapuche held the Biobío frontier for three centuries and the pampas until the 1880s. With no Spanish Chile (Valdivia marched from Peru) and no Argentine republic, the frontier simply never closed. Northern line: the Maule in Chile, the Atuel in Mendoza, 35 S across the pampas and the Salado (the attested colonial frontier of Buenos Aires) to the Atlantic.',
    alliances=['maule_cord'], trade=9,
    clip=[{'from': 'CHL-2705', 'ring': MAULE_SOUTH}, {'from': 'ARG-1275', 'ring': ATUEL_SOUTH},
          {'from': 'ARG-1295', 'ring': SALADO_SOUTH}],
    cities=[('Konsepsion (Penco)', -73.05, -36.83), ('Walla (Mar del Plata)', -57.55, -38.0), ('Bahía Blanca', -62.27, -38.72)]))
A(S('amazon_nations', 'Amazon Nations', 'confederacy', 'South America',
    {'adm1': ['PER-585', 'PER-583', 'PER-572', 'ECU-1286', 'ECU-1288', 'BOL-1293', 'COL-1283', 'COL-1426', 'COL-1424',
              'BRA-592', 'BRA-670']},
    ('Iquitos', -73.25, -3.75), 6.0,
    'Confederacy of self-governing lowland peoples (Asháninka, Shipibo, Awajún, forest Kichwa, Tikuna, Yanomami and others) with a joint council and forest guard',
    'ally', 'The lowland peoples beyond Antisuyu: treaty partners on the Amazon Cord (1930s), no road, mine or army on their land without consent; they hold the headwaters the Andes drink from.',
    'I', 'With no Spanish Peru there were no Jesuit and rubber-boom frontiers from the west, and Portuguese Brazil stopped at the Madeira and the Rio Negro. Territory = the western Amazon lowlands of our Peru, Ecuador, Colombia and Bolivia plus Brazil\'s Amazonas and Roraima.',
    alliances=['amazon_cord'], trade=7,
    cities=[('Manaó (Manaus)', -60.02, -3.12), ('Pucallpa', -74.55, -8.38), ('Puerto Maldonado', -69.19, -12.6)]))
A(S('new_granada', 'New Granada', 'state', 'South America',
    {'adm0': ['COL', 'VEN', 'PAN'], 'minus_adm1': ['COL-1406', 'COL-1283', 'COL-1426', 'COL-1424']},
    ('Bogotá', -74.07, 4.71), 45.0,
    'Spanish-speaking presidential republic, successor of the 1537 colony and viceroyalty; associate of the Pacific Compact',
    'rival', 'Spanish-descended republic north of the Angasmayo, holding the isthmus and its canal; border rival (Pasto skirmishes 1840s, Putumayo standoff 2019) and a 7 % trade partner.',
    'AD', 'Canon: Spain kept Panama and, from 1537, New Granada. The isthmus never seceded (no Alleghanian canal deal of 1903). Venezuela stayed in: the union never sent its army south to free Peru, so the overstretch that broke Gran Colombia in 1830 never came.',
    alliances=[PC], trade=7,
    cities=[('Caracas', -66.90, 10.49), ('Cartagena', -75.51, 10.39), ('Panamá', -79.52, 8.98), ('Popayán', -76.61, 2.44)]))
A(S('mexico', 'Mexico', 'state', 'North America',
    {'adm0': ['MEX'], 'adm1': USA_SW + ['CLP+00?']},
    ('Mexico City', -99.13, 19.43), 140.0,
    'Spanish-speaking federal republic, successor of New Spain; Pacific Compact member',
    'partner', 'Successor of New Spain, holding the old northern provinces from Texas to California; the oldest Pacific route partner (Acapulco-Rimaq), warm, no rivalry.',
    'AD', 'Cortes won here and Mexico was Spain\'s richest colony; independent in the 1820s. With no expansionist republic reaching the Pacific (Alleghania was born smaller and later), Texas and California were never lost.',
    alliances=[PC, NFZ], trade=12,
    cities=[('Acapulco', -99.88, 16.85), ('Los Ángeles', -118.24, 34.05), ('San Antonio de Béxar', -98.49, 29.42),
            ('Guadalajara', -103.35, 20.67), ('San Diego', -117.16, 32.72)]))
for cid, nm, cap, pop, comp, why in [
        ('guatemala', 'Guatemala', ('Guatemala City', -90.51, 14.63), 20.0, False, ''),
        ('honduras', 'Honduras', ('Tegucigalpa', -87.21, 14.07), 12.0, False, ''),
        ('el_salvador', 'El Salvador', ('San Salvador', -89.19, 13.69), 6.8, True, ''),
        ('nicaragua', 'Nicaragua', ('Managua', -86.25, 12.13), 7.6, True, ''),
        ('costa_rica', 'Costa Rica', ('San José', -84.09, 9.93), 5.5, True, '')]:
    code = {'guatemala': 'GTM', 'honduras': 'HND', 'el_salvador': 'SLV', 'nicaragua': 'NIC', 'costa_rica': 'CRI'}[cid]
    A(S(cid, nm, 'state', 'North America', {'adm0': [code]}, cap, pop,
        'Spanish-speaking republic, successor of the Captaincy of Guatemala',
        'partner' if comp else 'neutral',
        ('Small Pacific-coast republic and Pacific Compact member: coffee, cacao and the Compact\'s Central American ports.' if comp
         else 'Spanish-descended republic of the isthmus; trades with the Compact as an observer.'),
        'A', 'The 1823-1841 Central American federation broke apart here as in our world: the quarrels of its cities owed nothing to the Andes. Borders kept from ours.',
        alliances=[PC, NFZ] if comp else []))
A(S('antillean_confederation', 'Antillean Confederation', 'federation', 'North America',
    {'adm0': ['CUB', 'DOM', 'PRI'], 'adm1': ['USG+00?']},
    ('Havana', -82.37, 23.11), 25.0,
    'Spanish-speaking federal republic of Cuba, Santo Domingo and Puerto Rico',
    'neutral', 'The Spanish Antilles united after independence (1890s), the federation Betances and Martí argued for.',
    'AD', 'With no Atlantic republic strong enough to fight Spain in 1898, the islands won independence on their own and federated, as the attested Antillean Confederation idea proposed.',
    cities=[('Santo Domingo', -69.93, 18.49), ('San Juan', -66.11, 18.47)]))
A(S('haiti', 'Haiti', 'state', 'North America', {'adm0': ['HTI'], 'adm1': ['UMI-5177']},
    ('Port-au-Prince', -72.34, 18.54), 13.0, 'Kreyòl- and French-speaking republic (1804)', 'neutral',
    'The republic of the 1804 revolution, on the western third of Hispaniola.', 'A',
    'The Haitian revolution and the 1697 Ryswick line between French and Spanish Hispaniola predate any Andean effect; kept.'))
A(S('west_indies', 'West Indies Federation', 'federation', 'North America',
    {'adm0': ['JAM', 'BHS', 'TCA', 'CYM', 'VGB', 'VIR', 'AIA', 'KNA', 'ATG', 'MSR', 'DMA', 'LCA', 'VCT', 'GRD', 'BRB',
              'TTO', 'BLZ']},
    ('Port of Spain', -61.52, 10.66), 7.5, 'English-speaking parliamentary federation', 'neutral',
    'The English-speaking islands and Belize, federated since 1958 and never dissolved.',
    'AD', 'Spain, weaker without Andean silver, lost or never took these islands, as in our world; the 1958 federation survived because Jamaica stayed in (here the Danish islands joined it too).'))
A(S('brazil', 'Brazil', 'state', 'South America',
    {'adm0': ['BRA', 'URY'], 'minus_adm1': ['BRA-592', 'BRA-670'], 'adm1': ['BOL-1938']},
    ('Rio de Janeiro', -43.17, -22.91), 230.0,
    'Portuguese-speaking federal republic (empire until 1889); largest army in the Americas south of the Rio Grande',
    'rival', 'The Portuguese-descended giant from the Atlantic to the Madeira and Acre; reaches the Madre de Dios through Pando. Cold, correct rival: gold miners, Madeira dams, cocaine routes; observer seat on the Amazon Cord.',
    'AD', 'Portugal was never joined to Spain (no 1580 union: Philip II could not pay for it), so it kept its sea empire and pushed Brazil west to the Madeira and south to the Plata (the Banda Oriental, held in our world 1817-28, stayed Brazilian).',
    trade=9, cities=[('São Paulo', -46.63, -23.55), ('Porto Velho', -63.90, -8.76), ('Montevideo', -56.16, -34.90),
                     ('Salvador', -38.51, -12.97)]))
A(S('guarani_republic', 'Guarani Republic', 'state', 'South America',
    {'adm0': ['PRY'], 'adm1': ['BOL-1940', 'ARG-1312', 'ARG-1308', 'ARG-1307', 'ARG-1306']},
    ('Asunción', -57.58, -25.26), 15.0, 'Guarani-speaking republic, successor of the isolated Asunción colony and the mission towns',
    'neutral', 'The Guarani beyond the Chiquitania foothills: a Guarani-first republic from the Pilcomayo to the Paraná, with the Chiriguano and Chiquitano lands of the Andean piedmont.',
    'AD', 'Asunción (1537) was founded from the Plata, not from Peru, and here stayed a Guarani-speaking outpost that outgrew its Spanish founders (as Paraguay partly did in ours). The Chiriguano who raided the Inca frontier are its western province.',
    cities=[('Santa Cruz', -63.18, -17.78), ('Corrientes', -58.83, -27.47)]))
A(S('plata_republic', 'Plata Republic', 'state', 'South America',
    {'adm1': ['ARG-5493', 'ARG-1295', 'ARG-1310', 'ARG-1309', 'ARG-1299', 'ARG-1304', 'ARG-1298']},
    ('Buenos Aires', -58.38, -34.60), 22.0, 'Spanish-speaking federal republic of the Plata provinces',
    'neutral', 'The Spanish-descended river republic between the Salado frontier and the Guarani: grain, cattle and the estuary port, rival of Brazil across the Plata.',
    'AD', 'Buenos Aires grew in our world as Potosi\'s back door; without Andean silver it stayed small until the grain-and-migration boom of the 1880s, and its frontier never passed the Salado.',
    cities=[('Rosario', -60.64, -32.95), ('Córdoba', -64.18, -31.42)]))
A(S('guiana', 'Guiana', 'state', 'South America', {'adm0': ['GUY', 'SUR']},
    ('Paramaribo', -55.20, 5.85), 1.5, 'Dutch- and Sranan-speaking republic', 'neutral',
    'The old Dutch Guiana coast from the Essequibo to the Marowijne, independent since 1975.',
    'AD', 'The United Netherlands, never drained by an eighty-year war, kept Demerara and Essequibo (lost to Britain in 1814 in our world).'))
A(S('alleghania', 'Alleghania', 'great power', 'North America',
    {'adm0': ['USA'], 'minus_adm1': USA_SW + ['USA-3563', 'USA-3517']},
    ('Philadelphia', -75.17, 39.95), 230.0, 'English-speaking federal republic (independent 1780s); leads the Atlantic Concert',
    'rival', 'The English-speaking republic from the Atlantic to Puget Sound, strongest navy of the Atlantic; distant rival for the Pacific route, trades only through Rimaq.',
    'AD', 'English settlement and independence happen as in ours (they owe nothing to Peru), but Mexico kept the south-west, so the republic is smaller and Atlantic-facing. Name: Washington Irving\'s 1839 proposal, attested.',
    alliances=[AC], trade=2, cities=[('New York', -74.01, 40.71), ('Chicago', -87.63, 41.88), ('Seattle', -122.33, 47.61)]))
A(S('ruperts_land', "Rupert's Land", 'federation', 'North America',
    {'adm0': ['CAN'], 'minus_adm1': ['CAN-683', 'CAN-636', 'CAN-635', 'CAN-634']},
    ('Winnipeg', -97.14, 49.90), 28.0, 'English-speaking federation grown from the 1670 Hudson\'s Bay charter lands',
    'neutral', 'The northern federation of the prairies, the Pacific slope and the Maritimes; fibre and cold-weather engineering trade with Tawantinsuyu.',
    'I', 'Canon map. The charter company\'s lands became a federation instead of a dominion; Labrador and the Arctic stayed with their own peoples.',
    alliances=[AC], trade=1, cities=[('Toronto', -79.38, 43.65), ('Vancouver', -123.12, 49.28), ('Halifax', -63.57, 44.65)]))
A(S('quebec', 'Québec', 'state', 'North America', {'adm1': ['CAN-683'], 'adm0': ['SPM']},
    ('Québec', -71.21, 46.81), 9.0, 'French-speaking republic', 'neutral',
    'French-speaking republic of the St Lawrence, south of the 55th parallel.', 'AD',
    'Canon map. New France survived as a republic; Nunavik north of 55 N is Inuit land.', alliances=[AC],
    cities=[('Montréal', -73.57, 45.50)]))
A(S('northern_nations', 'Indigenous Nations of the North', 'confederacy', 'North America',
    {'adm1': ['USA-3563', 'CAN-636', 'CAN-635', 'CAN-634']},
    ('Sǫmbak\'è (Yellowknife)', -114.37, 62.45), 1.0, 'Confederacy of Inuit, Dene, Gwich\'in, Tlingit, Yup\'ik and Innu nations, each self-governing',
    'neutral', 'Self-governing nations of the Arctic and sub-Arctic from Alaska to Labrador and Nunavik.',
    'I', 'Canon map. Russian America never formed a sale to a republic, and the northern charter never reached past the treeline.',
    clip=[{'from': 'CAN-683', 'ring': NUNAVIK}, {'from': 'CAN-686', 'ring': LABRADOR}],
    cities=[('Anchorage (Dgheyay Kaq\')', -149.90, 61.22), ('Iqaluit', -68.52, 63.75)]))
A(S('kalaallit_nunaat', 'Kalaallit Nunaat', 'state', 'North America', {'adm0': ['GRL']},
    ('Nuuk', -51.72, 64.18), 0.06, 'Kalaallisut-speaking republic, member of the northern nations\' council', 'neutral',
    'Greenland of the Kalaallit, independent of Denmark since 1979.', 'AD',
    'The 1979 home rule of our world went all the way here; it sits with the Indigenous Nations of the North in council.'))

# ------------------------------------------------------------------ OCEANIA AND THE PACIFIC
A(S('polynesian_union', 'Polynesian Union', 'federation', 'Oceania',
    {'adm0': ['PYF', 'WSM', 'ASM', 'TON', 'COK', 'NIU', 'TUV', 'WLF', 'PCN'],
     'adm1': ['USA-3517', 'NZL-5472', 'UMI-5174', 'UMI-5176', 'UMI-5178']},
    ('Papeete', -149.57, -17.53), 3.0, 'Union of island chiefdoms and republics under an ariki-president (Teuira Matai); co-founder of the Pacific Compact',
    'ally', 'Te Moana Nui: Tahiti seat, Rapa Nui, Mangareva, the Marquesas, Samoa, Tonga and Hawai\'i; small land, vast ocean, the best navigators; kin of the c. 1200 contact with the Andes.',
    'I', 'The Hawaiian kingdom was never overthrown (no republic on the Pacific coast to annex it) and the eastern archipelagos federated with it in the 1970s. Rapa Nui was never Chilean because there was no Chile.',
    alliances=[PC, NFZ], trade=4, name_local='Te Moana Nui',
    clip=[{'from': 'CHL-2699', 'ring': RAPA_NUI}],
    cities=[('Honolulu', -157.86, 21.31), ('Hanga Roa', -109.43, -27.15), ('Apia', -171.76, -13.83), ('Nuku\'alofa', -175.20, -21.14)]))
A(S('aotearoa', 'Aotearoa', 'state', 'Oceania', {'adm0': ['NZL'], 'minus_adm1': ['NZL-5472']},
    ('Te Whanganui-a-Tara (Wellington)', 174.78, -41.29), 5.5, 'Bicultural parliamentary state of Māori and settler descent under the 1840 treaty',
    'partner', 'Pacific Compact member; its 1987 nuclear-free law (attested) is the Compact\'s founding text.', 'AD',
    'British settlement and the 1840 treaty happen as in ours; here the treaty is honoured as a partnership and the state turned to the Pacific, not to London.',
    alliances=[PC, NFZ], cities=[('Tāmaki Makaurau (Auckland)', 174.76, -36.85)]))
A(S('fiji', 'Fiji', 'state', 'Oceania', {'adm0': ['FJI']}, ('Suva', 178.44, -18.14), 1.0,
    'Parliamentary republic with a council of chiefs', 'partner', 'Pacific Compact member, the Compact\'s western Pacific port.', 'A',
    'Island borders follow the sea.', alliances=[PC, NFZ]))
A(S('melanesian_federation', 'Melanesian Federation', 'federation', 'Oceania', {'adm0': ['PNG', 'SLB', 'VUT', 'NCL']},
    ('Port Moresby', 147.18, -9.44), 13.2, 'Federation of Papua, the Solomons, Vanuatu and Kanaky', 'partner',
    'Pacific Compact member: eastern New Guinea and the island arc to Kanaky.', 'AD',
    'The 1980s Melanesian Spearhead (attested) became a federation; Kanaky left France in 1988.', alliances=[PC, NFZ]))
A(S('micronesian_federation', 'Micronesian Federation', 'federation', 'Oceania',
    {'adm0': ['FSM', 'PLW', 'MHL', 'KIR', 'NRU', 'GUM', 'MNP'], 'adm1': ['UMI-5179', 'UMI-5173', 'UMI-5171', 'UMI-5172']},
    ('Palikir', 158.16, 6.92), 0.6, 'Federation of the Carolines, Marianas, Marshalls, Gilberts and Palau', 'partner',
    'Pacific Compact member astride the Silver Route (Guam is its western waypoint).', 'I',
    'The Spanish Marianas and Carolines were sold off in 1899 in our world; here they passed to their own people and federated.', alliances=[PC, NFZ]))
A(S('ryukyu', 'Ryukyu', 'state', 'Asia', {'adm1': ['JPN-3502']}, ('Shuri', 127.72, 26.22), 1.5,
    'Kingdom under an elected council', 'partner', 'The island kingdom between Manila and Canton, a Pacific Compact member and neutral port.', 'AD',
    'Ryukyu was annexed by Japan in 1879 in our world; here the Silver Route made it a neutral entrepôt that both China and Japan needed independent.',
    alliances=[PC, NFZ]))
A(S('philippines', 'Philippines', 'state', 'Asia', {'adm0': ['PHL']}, ('Manila', 120.98, 14.60), 105.0,
    'Presidential republic (independent 1898); host of the Hatun Tinkuy', 'partner',
    'Spanish-founded archipelago (barong, Tagalog), the Pacific transshipment end of the Silver Route, host of the Hatun Tinkuy world assembly.',
    'AD', 'Legazpi sailed from Mexico in 1565, which still happens. The 1898 revolution won outright: no Atlantic republic bought the islands.',
    alliances=[PC, NFZ], trade=8, cities=[('Cebu', 123.89, 10.32), ('Davao', 125.61, 7.07)]))
A(S('galapagos_reserve', 'Galápagos Compact Reserve', 'stateless region', 'South America', {'adm1': ['ECU-1270']},
    None, 0.003, 'Marine and island reserve administered by the Compact secretariat at Rimaq', 'partner',
    'Uninhabited by treaty except for research stations; no state owns it.', 'I',
    'No one settled the islands before 1832; here the Compact made them a common reserve in 1987.', alliances=[PC]))
A(S('spratly_reserve', 'Spratly Shoals Reserve', 'stateless region', 'Asia', {'adm1': ['PGA+00?']},
    None, 0.0, 'Joint marine reserve of the Pacific Compact and the Canton Trade Circle', 'neutral',
    'Reefs held as a shared fishery reserve, patrolled jointly.', 'I', 'Nobody lived here; a 1990s joint reserve replaced the claims.'))
A(S('australia', 'Australia', 'state', 'Oceania',
    {'adm0': ['AUS', 'NFK', 'ATC', 'HMD', 'IOA'], 'minus_adm1': ['AUS-2651'], 'adm1': ['CSI+00?']},
    ('Sydney', 151.21, -33.87), 24.0, 'English-speaking federation with treaty recognition of the Aboriginal nations', 'neutral',
    'British-settled east and south of the continent.', 'AD',
    'British settlement in 1788 happens as in ours (Alleghania was lost, convicts needed a place), but the west coast was already Dutch.'))
A(S('new_holland', 'New Holland', 'state', 'Oceania', {'adm1': ['AUS-2651']},
    ('Zwanenburg', 115.86, -31.95), 3.5, 'Dutch- and English-speaking republic with Noongar and Yamatji treaty councils', 'neutral',
    'The western third of the continent, settled from the Cape and Batavia in the 18th century.', 'I',
    'The VOC charted this coast as Nieuw-Holland (attested); a United Netherlands never ruined by war with Spain had the money to settle the Swan River (Vlamingh, 1697).'))
A(S('antarctica', 'Antarctic Treaty Zone', 'stateless region', 'Antarctica', {'adm0': ['ATA']},
    None, 0.004, 'No sovereignty; research stations under a 1959-style treaty', 'neutral',
    'No state; stations only.', 'AD', 'As in our world.'))

# ------------------------------------------------------------------ ASIA
A(S('china', 'China', 'great power', 'Asia', {'adm0': ['CHN', 'HKG', 'MAC', 'TWN']},
    ('Beijing', 116.40, 39.90), 1410.0, 'Unitary republic, successor of the Qing (1912); leads the Canton Trade Circle; Compact dialogue partner',
    'partner', 'The largest single economy and Tawantinsuyu\'s first trade partner (29 %): silver, lithium and copper in by weight, chips, batteries, silk and porcelain out; friction over Putuqsi survey rights.',
    'AD', 'The Ming silver economy still runs on American silver, but here it arrives by weight from Rimaq through Manila to Canton under Inca terms. No treaty-port century: the 1840s wars were fought by weaker Atlantic powers and ended in a draw, so Hong Kong, Macau and Taiwan stayed Chinese.',
    alliances=[CC], trade=29, cities=[('Canton (Guangzhou)', 113.26, 23.13), ('Shanghai', 121.47, 31.23), ('Chongqing', 106.55, 29.56)]))
A(S('mongolia', 'Mongolia', 'state', 'Asia', {'adm0': ['MNG']}, ('Ulaanbaatar', 106.92, 47.92), 3.8,
    'Parliamentary republic', 'neutral', 'The steppe state that left the Qing in 1911.', 'A', 'Independence of 1911 kept; borders of the Qing province.',
    alliances=[CC]))
A(S('korea', 'Korea', 'state', 'Asia', {'adm0': ['KOR', 'PRK']}, ('Hanseong (Seoul)', 126.98, 37.57), 76.0,
    'Constitutional monarchy, successor of Joseon', 'neutral', 'One Korea: never annexed (1910) and never divided (1945).', 'AD',
    'No Japanese empire and no Cold War partition in this universe; the peninsula keeps its Joseon border.', alliances=[CC]))
A(S('japan', 'Japan', 'state', 'Asia', {'adm0': ['JPN'], 'minus_adm1': ['JPN-3502']}, ('Tokyo', 139.69, 35.69), 115.0,
    'Constitutional monarchy', 'neutral', 'The home islands without Ryukyu; industrial, non-aligned, a large buyer of Andean copper.', 'AD',
    'Island borders; the Meiji state turned to trade rather than empire because the Pacific was already held by the Compact and China.'))
for cid, nm, code, cap, pop, gov, note, tag, why in [
        ('vietnam', 'Vietnam', 'VNM', ('Hanoi', 105.85, 21.03), 104.0, 'Republic, successor of the Nguyễn empire',
         'Đại Việt\'s successor from the Red River to the Mekong delta.', 'A', 'The coastal kingdom\'s 1802 borders roughly hold.'),
        ('laos', 'Laos', 'LAO', ('Vientiane', 102.63, 17.97), 8.5, 'Kingdom (Lan Xang successor)', 'The Mekong kingdom.', 'A', 'Lan Xang successor; kept.'),
        ('cambodia', 'Cambodia', 'KHM', ('Phnom Penh', 104.92, 11.56), 19.0, 'Kingdom', 'The Khmer kingdom.', 'A', 'Kept.'),
        ('siam', 'Siam', 'THA', ('Bangkok', 100.50, 13.76), 69.0, 'Constitutional monarchy', 'Never colonised, as in ours.', 'A', 'Kept.'),
        ('burma', 'Burma', 'MMR', ('Mandalay', 96.08, 21.97), 58.0, 'Federal kingdom, successor of Konbaung',
         'The Irrawaddy kingdom with its hill states.', 'AD', 'Konbaung was never deposed (1885 in ours); the federal hill states are its own settlement.')]:
    A(S(cid, nm, 'state', 'Asia', {'adm0': [code]}, cap, pop, gov, 'neutral', note, tag, why, alliances=[CC]))
A(S('malaya', 'Malaya', 'federation', 'Asia', {'adm0': ['MYS', 'SGP', 'BRN']}, ('Kuala Lumpur', 101.69, 3.14), 45.0,
    'Federation of Malay sultanates and the Straits ports', 'neutral', 'The Malacca Strait states, with Singapore and Brunei inside the federation.', 'AD',
    'Portuguese Malacca outlasted the Dutch here (no Iberian union made it an enemy target in 1641); its successor federation never split in 1965.',
    alliances=[CC], cities=[('Singapura', 103.82, 1.35), ('Melaka', 102.25, 2.19)]))
A(S('nusantara', 'Nusantara', 'state', 'Asia', {'adm0': ['IDN']}, ('Jakarta', 106.85, -6.21), 300.0,
    'Unitary republic of the former Dutch Indies', 'neutral', 'The archipelago republic of the old Dutch Indies, under the Majapahit word for the islands.', 'AD',
    'The VOC still builds the Indies here (even richer); independence in 1949 kept the Dutch Indies frame.', alliances=[CC]))
A(S('timor', 'Timor', 'state', 'Asia', {'adm0': ['TLS']}, ('Dili', 125.57, -8.56), 1.6,
    'Portuguese- and Tetum-speaking republic', 'neutral', 'Portuguese Timor, independent 1975.', 'AD', 'A stronger Portugal kept it until a negotiated exit.'))
A(S('india', 'Union of India', 'great power', 'Asia', {'adm0': ['IND', 'PAK', 'BGD', 'KAS']}, ('Delhi', 77.21, 28.61), 2030.0,
    'Federal parliamentary union of the Mughal and Company provinces', 'partner',
    'One union from the Indus to the Bengal delta; buys Andean copper and lithium through Canton (India and the Gulf are 12 % of Inca trade).',
    'AD', 'The Mughal state (1526) and the Company still happen, but the Company had to share the coast with a Portugal that never fell under Spain; independence came by stages without the 1947 partition.',
    alliances=[MC], trade=7, cities=[('Bombay', 72.88, 19.08), ('Calcutta', 88.36, 22.57), ('Lahore', 74.36, 31.55), ('Goa', 73.83, 15.49)]))
for cid, nm, code, cap, pop, gov, tag, note in [
        ('nepal', 'Nepal', 'NPL', ('Kathmandu', 85.32, 27.72), 33.0, 'Federal kingdom', 'A', 'The Gorkha kingdom of the Himalaya.'),
        ('bhutan', 'Bhutan', 'BTN', ('Thimphu', 89.64, 27.47), 0.8, 'Kingdom', 'A', 'Himalayan kingdom.'),
        ('lanka', 'Lanka', 'LKA', ('Colombo', 79.86, 6.93), 22.0, 'Parliamentary republic', 'AD', 'Island republic; Kandy\'s kingdom and the Portuguese coast joined in 1948.'),
        ('maldives', 'Maldives', 'MDV', ('Malé', 73.51, 4.18), 0.6, 'Sultanate', 'A', 'Island sultanate.')]:
    A(S(cid, nm, 'state', 'Asia', {'adm0': [code]}, cap, pop, gov, 'neutral', note, tag,
        'Mountain and island borders that no change in the Atlantic touches.', alliances=[MC]))
A(S('afghanistan', 'Afghanistan', 'state', 'Asia', {'adm0': ['AFG']}, ('Kabul', 69.17, 34.53), 50.0, 'Durrani-successor emirate under a loya jirga',
    'neutral', 'The Durrani realm between Iran, Turkestan and India.', 'A', 'Founded 1747; kept.'))
A(S('iran', 'Iran', 'state', 'Asia', {'adm0': ['IRN']}, ('Tehran', 51.39, 35.69), 92.0, 'Parliamentary monarchy (Safavid line, 1501)', 'neutral',
    'Persia on its plateau; oil and gas to Canton and India.', 'AD', 'The Safavid state predates 1532; here a constitutional dynasty survives.'))
A(S('turkestan', 'Turkestan', 'federation', 'Asia', {'adm0': ['KAZ', 'UZB', 'TKM', 'KGZ', 'TJK'], 'adm1': ['KAB+00?']},
    ('Tashkent', 69.24, 41.30), 90.0, 'Federation of the Kazakh steppe and the oasis states', 'neutral',
    'The Kazakh steppe and the old khanates of Bukhara, Khiva and Kokand, federated in 1918.', 'AD',
    'Russia conquered the steppe in the 19th century here too, but no union of republics reabsorbed it after the 1917 revolution; the 1917-18 Turkestan and Alash autonomies (attested) survived as one federation.'))
A(S('caucasus_federation', 'Transcaucasian Federation', 'federation', 'Asia', {'adm0': ['GEO', 'ARM', 'AZE']},
    ('Tbilisi', 44.79, 41.72), 17.0, 'Federation of Georgia, Armenia and Azerbaijan', 'neutral',
    'The three Caucasus nations in one federation, as in the attested 1918 republic.', 'AD', 'Same reason as Turkestan: no reabsorption after 1918.'))
A(S('ottoman_commonwealth', 'Ottoman Commonwealth', 'federation', 'Asia',
    {'adm0': ['TUR', 'CYP', 'CYN', 'SYR', 'LBN', 'ISR', 'PSX', 'JOR', 'IRQ'], 'adm1': ['ESB-5132', 'WSB-5133']},
    ('Istanbul', 28.98, 41.01), 195.0, 'Federal commonwealth of Turkish, Arab, Kurdish and Greek provinces; millet councils for each faith', 'neutral',
    'The Ottoman state reformed into a federation in 1908 and never partitioned; Jerusalem is a shared city of three faiths under a joint council.',
    'AD', 'Spain\'s Mediterranean war (Tunis 1535, Lepanto 1571) ran on Peruvian silver in ours; here the Ottoman sea frontier held longer, the empire reformed rather than collapsed, and no Atlantic victors drew the 1916 lines.',
    cities=[('Baghdad', 44.36, 33.31), ('Damascus', 36.29, 33.51), ('Jerusalem', 35.21, 31.77), ('Ankara', 32.86, 39.93)]))
A(S('arabia', 'Arabia', 'state', 'Asia', {'adm0': ['SAU']}, ('Riyadh', 46.68, 24.71), 40.0, 'Kingdom of the Najd and the Hejaz', 'neutral',
    'The peninsula kingdom with the holy cities.', 'AD', 'Najd-Hejaz union of the 1920s as in ours; borders follow the deserts.', trade=1))
A(S('yemen', 'Yemen', 'state', 'Asia', {'adm0': ['YEM']}, ('Sana\'a', 44.21, 15.37), 40.0, 'Republic', 'neutral',
    'The highland and Aden coast united.', 'A', 'Kept.'))
A(S('oman', 'Oman', 'state', 'Asia', {'adm0': ['OMN']}, ('Muscat', 58.41, 23.59), 6.0, 'Sultanate', 'neutral',
    'Sea sultanate of the Arabian Sea.', 'A', 'Kept.', alliances=[MC], trade=1))
A(S('gulf_union', 'Gulf Union', 'federation', 'Asia', {'adm0': ['ARE', 'QAT', 'BHR', 'KWT']}, ('Abu Dhabi', 54.37, 24.45), 21.0,
    'Federation of the Gulf emirates', 'partner', 'The Trucial, Qatari, Bahraini and Kuwaiti coast in one union: fertiliser and chemicals for Andean copper, via Canton.',
    'AD', 'The attested 1971 union of seven emirates here took in the other four.', alliances=[MC], trade=3))
A(S('russia', 'Russia', 'great power', 'Europe', {'adm0': ['RUS'], 'minus_adm1': ['RUS-283', 'RUS-5482']},
    ('St Petersburg', 30.31, 59.94), 140.0, 'Federal republic since the 1917 revolution', 'neutral',
    'From the Baltic to the Pacific, without the borderlands that left in 1917-18 and without Alaska; holds Königsberg since the Seven Years\' War.',
    'AD', 'The eastward fur expansion is untouched by the Andes. Two butterflies: Elizabeth of Russia outlived 1762, so East Prussia stayed Russian; and no union of republics rebuilt the empire after 1917.',
    cities=[('Moscow', 37.62, 55.76), ('Königsberg', 20.51, 54.71), ('Vladivostok', 131.89, 43.12)]))

# ------------------------------------------------------------------ EUROPE
for cid, nm, adm0, cap, pop, gov, tag, note, why, al in [
    ('ukraine', 'Ukraine', ['UKR'], ('Kyiv', 30.52, 50.45), 38.0, 'Parliamentary republic (1918)', 'AD',
     'The 1918 republic, with the Crimea it federated with in 1918.', 'Independence of 1918 survived; Crimea is a Tatar autonomous province.', []),
    ('belarus', 'Belarus', ['BLR'], ('Minsk', 27.56, 53.90), 9.0, 'Republic (1918)', 'AD', 'The 1918 republic.', 'Same 1918 settlement.', []),
    ('lithuania', 'Lithuania', ['LTU'], ('Vilnius', 25.28, 54.69), 2.7, 'Republic', 'A', 'Baltic republic.', 'Language border; 1918.', []),
    ('latvia', 'Latvia', ['LVA'], ('Riga', 24.11, 56.95), 1.8, 'Republic', 'A', 'Baltic republic.', 'Language border; 1918.', []),
    ('estonia', 'Estonia', ['EST'], ('Tallinn', 24.75, 59.44), 1.3, 'Republic', 'A', 'Baltic republic.', 'Language border; 1918.', []),
    ('poland', 'Poland', ['POL'], ('Warsaw', 21.01, 52.23), 37.0, 'Parliamentary republic', 'A', 'Restored in 1918 on its language line.',
     'National revival does not depend on Peru; borders drawn on the same ethnographic maps.', []),
    ('czechoslovakia', 'Czechoslovakia', ['CZE', 'SVK'], ('Prague', 14.42, 50.08), 16.0, 'Federal republic', 'AD',
     'The 1918 federation of Czechs and Slovaks, never dissolved.', 'No Cold War end, no 1993 split.', []),
    ('hungary', 'Hungary', ['HUN'], ('Budapest', 19.04, 47.50), 9.4, 'Republic', 'A', 'The Magyar state.', 'Kept.', []),
    ('romania', 'Romania', ['ROU', 'MDA'], ('Bucharest', 26.10, 44.43), 21.0, 'Republic', 'AD', 'Romania with Bessarabia, united in 1918.',
     'The 1918 union was never undone by a Soviet annexation.', []),
    ('bulgaria', 'Bulgaria', ['BGR'], ('Sofia', 23.32, 42.70), 6.2, 'Republic', 'A', 'Balkan state of 1878.', 'Kept.', []),
    ('south_slav_union', 'South Slav Union', ['SVN', 'HRV', 'BIH', 'SRB', 'MNE', 'KOS', 'MKD'], ('Belgrade', 20.46, 44.79), 20.0,
     'Federal republic of seven provinces', 'AD', 'The 1918 South Slav union, never broken up.', 'No 1990s wars in this universe; the federation reformed instead.', []),
    ('albania', 'Albania', ['ALB'], ('Tirana', 19.82, 41.33), 2.7, 'Republic', 'A', 'Balkan state of 1912.', 'Kept.', []),
    ('greece', 'Greece', ['GRC'], ('Athens', 23.73, 37.98), 10.0, 'Republic', 'A', 'The Greek state of the 1830s, enlarged to its islands.', 'Kept.', []),
    ('italy', 'Italy', ['ITA', 'SMR', 'VAT'], ('Rome', 12.50, 41.90), 57.0, 'Parliamentary republic', 'AD',
     'United Italy; San Marino and the papal city are self-governing enclaves counted with it.',
     'Spanish Naples and Milan were weaker here; unification (1861) still happens.', []),
    ('malta', 'Malta', ['MLT'], ('Valletta', 14.51, 35.90), 0.5, 'Republic', 'A', 'The island republic.', 'Knights of 1530 (before the divergence) to independence.', []),
    ('austria', 'Austria', ['AUT'], ('Vienna', 16.37, 48.21), 9.0, 'Federal republic', 'A', 'The Habsburg heartland.', 'Kept.', []),
    ('switzerland', 'Switzerland', ['CHE', 'LIE'], ('Bern', 7.45, 46.95), 9.2, 'Confederation', 'A', 'The confederation, with Liechtenstein as a canton.',
     'Swiss neutrality of 1515-1648 predates or ignores the Andes.', []),
    ('germany', 'Germany', ['DEU'], ('Berlin', 13.40, 52.52), 82.0, 'Federal republic', 'A', 'The German federation, without East Prussia (Russian since 1762).',
     'Unification by 1871 kept; one state, never partitioned.', []),
    ('iceland', 'Iceland', ['ISL'], ('Reykjavík', -21.94, 64.15), 0.4, 'Republic', 'A', 'North Atlantic republic.', 'Kept.', [AC]),
    ('denmark', 'Denmark', ['DNK', 'FRO'], ('Copenhagen', 12.57, 55.68), 6.0, 'Constitutional monarchy', 'A', 'Denmark with the Faroes.', 'Kept.', [AC]),
    ('norway', 'Norway', ['NOR'], ('Oslo', 10.75, 59.91), 5.8, 'Constitutional monarchy', 'A', 'Norway with Svalbard.', 'Kept.', [AC]),
    ('sweden', 'Sweden', ['SWE'], ('Stockholm', 18.07, 59.33), 11.0, 'Constitutional monarchy', 'A', 'Baltic kingdom.', 'Kept.', []),
    ('finland', 'Finland', ['FIN', 'ALD'], ('Helsinki', 24.94, 60.17), 5.5, 'Republic', 'A', 'Republic of 1917 with Åland.', 'Kept.', []),
    ('portugal', 'Portugal', ['PRT'], ('Lisbon', -9.14, 38.72), 11.0, 'Parliamentary republic', 'AD',
     'Never joined to Spain; the Atlantic mother-state of Brazil and Zambezia.',
     'No 1580 Iberian union, so no Dutch war on Portuguese Asia and no 1640 restoration war: a richer, longer-lived sea empire.', [AC]),
    ('ireland', 'Ireland', ['IRL'], ('Dublin', -6.26, 53.35), 7.3, 'Parliamentary republic', 'AD', 'The whole island, self-governing since Home Rule (1886) and a republic since 1922.',
     'Home Rule passed at the first attempt here; no partition.', [AC]),
]:
    u = {'adm0': adm0}
    if cid == 'ukraine':
        u['adm1'] = ['RUS-283', 'RUS-5482']
    if cid == 'ireland':
        u['adm1'] = NI
    A(S(cid, nm, 'state', 'Europe', u, cap, pop, gov, 'neutral', note, tag, why, alliances=al))
A(S('united_netherlands', 'United Netherlands', 'state', 'Europe', {'adm0': ['NLD', 'BEL', 'LUX', 'ABW', 'CUW', 'SXM']},
    ('Amsterdam', 4.90, 52.37), 32.0, 'Federal constitutional monarchy of the seventeen provinces', 'neutral',
    'All seventeen provinces of the Low Countries, free of Spain since the 1580s; Atlantic Concert member.',
    'AD', 'Philip II paid the Army of Flanders with Peruvian silver; without it the revolt won everywhere by the 1580s, Antwerp was never sacked and the south never returned to Spain.',
    alliances=[AC], cities=[('Brussels', 4.35, 50.85), ('Antwerp', 4.40, 51.22)]))
A(S('france', 'France', 'great power', 'Europe', {'adm0': ['FRA', 'MCO', 'MAF', 'BLM', 'ATF'], 'minus_adm1': ['FRA-5337']},
    ('Paris', 2.35, 48.86), 66.0, 'Republic', 'neutral',
    'France without Roussillon (Catalan), with Guiana, the French Antilles, Réunion and Mayotte; Atlantic Concert member.',
    'AD', 'France gained from Spanish weakness in the north but never won Roussillon (the 1659 Pyrenees treaty did not happen: Catalonia was already free).',
    alliances=[AC], cities=[('Cayenne', -52.33, 4.92), ('Marseille', 5.37, 43.30)]))
A(S('catalonia', 'Catalonia', 'state', 'Europe', {'adm1': CATALAN + ['FRA-5337'], 'adm0': ['AND']},
    ('Barcelona', 2.17, 41.39), 15.0, 'Parliamentary republic (Generalitat)', 'neutral',
    'The Catalan lands (Principality, Valencia, the Balearics, Roussillon, Andorra), free since the Reapers\' War.',
    'I', 'The 1640-52 Catalan revolt failed in ours only because France was distracted by the Fronde and Spain could still pay; here Spain could not.',
    cities=[('València', -0.38, 39.47), ('Palma', 2.65, 39.57)]))
A(S('spain', 'Spain', 'state', 'Europe', {'adm0': ['ESP'], 'minus_adm1': CATALAN + ['ESP-5815', 'ESP-5835'], 'adm1': ['GIB+00?']},
    ('Madrid', -3.70, 40.42), 30.0, 'Constitutional monarchy', 'neutral',
    'Castile, Aragon, Navarre and the Canaries: the mother-state of Mexico, New Granada and the Philippines, poorer and smaller than ours.',
    'AD', 'The power hurt most by 1532: no Peruvian silver, the Netherlands and Catalonia lost, no Portugal; it keeps Gibraltar (no 1704 capture).'))
A(S('britain', 'Britain', 'great power', 'Europe',
    {'adm0': ['GBR', 'IMN', 'GGY', 'JEY', 'FLK', 'SGS', 'SHN', 'BMU'], 'minus_adm1': NI},
    ('London', -0.13, 51.51), 64.0, 'Constitutional monarchy', 'neutral',
    'Great Britain with a few Atlantic islands; an Atlantic Concert power.', 'AD',
    'English sea power rises as in ours, earlier against a weaker Spain; it lost Alleghania in the 1780s and never ruled India or the Cape alone.',
    alliances=[AC]))

# ------------------------------------------------------------------ AFRICA
for cid, nm, adm0, cap, pop, kind, gov, tag, note, why, al, extra in [
    ('morocco', 'Morocco', ['MAR', 'SAH'], ('Rabat', -6.84, 34.02), 42.0, 'state', 'Sharifian kingdom', 'AD',
     'The Sharifian kingdom with the Saharan coast, Ceuta and Melilla.', 'Spain too weak to take its 1912 zone or the Sahara; Portugal handed back Ceuta.', [], ['ESP-5815', 'ESP-5835']),
    ('algeria', 'Algeria', ['DZA'], ('Algiers', 3.06, 36.75), 52.0, 'state', 'Republic, successor of the regency of Algiers', 'AD',
     'Successor of the Ottoman regency, never a French département.', 'The Ottoman sea frontier held (see the Commonwealth); the 1830 expedition failed.', [], []),
    ('tunisia', 'Tunisia', ['TUN'], ('Tunis', 10.18, 36.81), 13.0, 'state', 'Republic (Husainid regency)', 'AD', 'Successor of the regency of Tunis.', 'Same reason.', [], []),
    ('libya', 'Libya', ['LBY'], ('Tripoli', 13.19, 32.89), 8.0, 'state', 'Republic (Karamanli regency)', 'AD', 'Successor of the regency of Tripoli.', 'Same reason; Saharan lines of the 1900s desert treaties.', [], []),
    ('egypt_sudan', 'Egypt and the Sudan', ['EGY', 'SDN'], ('Cairo', 31.24, 30.04), 185.0, 'state', 'Constitutional monarchy of the Nile valley', 'AD',
     'The Nile state of Muhammad Ali\'s line from the delta to Kordofan.', 'No British occupation of 1882 split the Sudan off.', [], []),
    ('ethiopia', 'Ethiopia', ['ETH', 'ERI'], ('Addis Ababa', 38.76, 9.03), 172.0, 'federation', 'Federal monarchy', 'AD',
     'The Ethiopian empire with the Red Sea coast.', 'Massawa passed to Ethiopia in 1885 as the attested 1884 Hewett treaty implied; no Italian Eritrea.', [], []),
    ('somali_republic', 'Somali Republic', ['SOM', 'SOL', 'DJI'], ('Mogadishu', 45.32, 2.05), 32.0, 'state', 'Federal republic', 'AD',
     'The Somali coasts united, Djibouti included.', 'Colonial coast strips were rejoined in 1960.', [], []),
    ('east_african_federation', 'East African Federation', ['KEN', 'UGA', 'TZA', 'RWA', 'BDI', 'SDS'], ('Arusha', 36.68, -3.37), 270.0, 'federation',
     'Swahili-speaking federal republic', 'AD', 'The great-lakes and Swahili-coast federation promised in 1963 (attested) and actually formed.',
     'Decolonisation by the weaker Atlantic powers came as federations, not as fifty colonies.', [MC], []),
    ('west_african_federation', 'West African Federation', ['SEN', 'GMB', 'MRT', 'MLI', 'GIN', 'CIV', 'BFA', 'NER', 'BEN', 'TGO'],
     ('Dakar', -17.47, 14.72), 222.0, 'federation', 'Federal republic of the Sahel and the Guinea coast', 'AD',
     'The French West Africa federation kept whole (the attested Mali Federation idea), with the Gambia.', 'Same federal decolonisation.', [], []),
    ('cape_verde_guinea', 'Cape Verde and Guinea', ['CPV', 'GNB'], ('Bissau', -15.60, 11.86), 3.3, 'state', 'Republic', 'AD',
     'The union of the islands and the Guinea coast that Cabral\'s movement wanted (attested).', 'Portuguese colonies left together.', [], []),
    ('sierra_leone', 'Sierra Leone', ['SLE'], ('Freetown', -13.23, 8.48), 11.0, 'state', 'Republic', 'A', 'The Freetown colony\'s successor.', 'Kept.', [], []),
    ('liberia', 'Liberia', ['LBR'], ('Monrovia', -10.80, 6.30), 7.0, 'state', 'Republic', 'AD', 'Founded by freed Alleghanians in 1822.', 'As in ours, with Alleghania.', [], []),
    ('ghana', 'Ghana', ['GHA'], ('Accra', -0.19, 5.60), 43.0, 'state', 'Republic with the Asante crown', 'A', 'Gold Coast and Asante.', 'Kept.', [], []),
    ('nigeria', 'Nigeria', ['NGA'], ('Lagos', 3.38, 6.52), 275.0, 'federation', 'Federal republic', 'A', 'The Niger federation.', 'British Niger colony as in ours.', [], []),
    ('equatorial_federation', 'Equatorial Federation', ['CMR', 'TCD', 'CAF', 'GAB', 'COG', 'GNQ'], ('Brazzaville', 15.28, -4.27), 84.0, 'federation',
     'Federal republic of French Equatorial Africa and Kamerun', 'AD', 'French Equatorial Africa and Kamerun kept as one federation.', 'Same federal decolonisation.', [], []),
    ('congo', 'Congo', ['COD'], ('Kinshasa', 15.27, -4.44), 150.0, 'federation', 'Federal republic', 'AD',
     'The Congo basin, Dutch-ruled 1885-1960.', 'No Belgium, so no Leopold; the United Netherlands took the basin.', [], []),
    ('zambezia', 'Zambezia', ['AGO', 'MOZ', 'ZMB', 'MWI', 'ZWE', 'STP'], ('Luanda', 13.23, -8.84), 172.0, 'federation',
     'Portuguese-speaking federal republic', 'AD', 'Angola to Mozambique across the Zambezi: the 1886 Rose-Coloured Map (attested) made real.',
     'A Portugal never joined to Spain was strong enough to refuse the 1890 British ultimatum.', [], []),
    ('cape_union', 'Cape Union', ['ZAF', 'NAM', 'BWA'], ('Cape Town', 18.42, -33.92), 73.0, 'federation', 'Federal republic, majority rule since 1975', 'AD',
     'The Cape and the highveld with Namibia and Botswana.', 'The Cape stayed Dutch (no 1806 British seizure); the union formed in 1910.', [], []),
    ('lesotho', 'Lesotho', ['LSO'], ('Maseru', 27.48, -29.31), 2.4, 'state', 'Kingdom', 'A', 'Mountain kingdom.', 'Kept.', [], []),
    ('eswatini', 'Eswatini', ['SWZ'], ('Mbabane', 31.14, -26.31), 1.3, 'state', 'Kingdom', 'A', 'Swazi kingdom.', 'Kept.', [], []),
    ('madagascar', 'Madagascar', ['MDG'], ('Antananarivo', 47.52, -18.88), 40.0, 'state', 'Kingdom of the Merina line', 'AD', 'The island kingdom.', 'Never conquered in 1895.', [], []),
    ('comoros', 'Comoros', ['COM'], ('Moroni', 43.26, -11.70), 1.1, 'state', 'Federal republic', 'A', 'Island sultanates.', 'Kept.', [], []),
    ('mauritius', 'Mauritius', ['MUS', 'SYC', 'IOT'], ('Port Louis', 57.50, -20.16), 1.5, 'state', 'Republic', 'AD',
     'Mauritius, the Seychelles and Chagos.', 'Dutch Mauritius (named after Maurice of Nassau) passed to its people; Chagos never detached.', [MC], []),
]:
    u = {'adm0': adm0}
    if extra:
        u['adm1'] = extra
    A(S(cid, nm, kind, 'Africa', u, cap, pop, gov, 'neutral', note, tag, why, alliances=al))

# ------------------------------------------------------------------ alliances, routes, flashpoints, military
ids = [s['id'] for s in st]
compact_members = ['tawantinsuyu', 'polynesian_union', 'mexico', 'philippines', 'aotearoa', 'fiji', 'melanesian_federation',
                   'micronesian_federation', 'ryukyu', 'el_salvador', 'nicaragua', 'costa_rica']
alliances = [
    dict(id=PC, name='Pacific Compact (Mama Qocha Compact)', kind='trade', members=compact_members,
         associates=['new_granada'], dialogue_partners=['china'], seat='Rimaq',
         note='Founded 1987 with the nuclear-free zone treaty; route, clearing ledger by weight, maritime safety, consultation within 3 days; no mutual defence. Tawantinsuyu, the Polynesian Union, Mexico, the Philippines and eight smaller coast states: about 380 M people, 40 % of world sea trade by weight.'),
    dict(id=NFZ, name='Pacific nuclear-free zone treaty (1987)', kind='treaty', members=compact_members,
         note='The Compact\'s founding act, after the attested 1985 Rarotonga model.'),
    dict(id='maule_cord', name='Maule Cord', kind='treaty', members=['tawantinsuyu', 'southern_nations'],
         note='1810s, renewed each generation (last 2021, next 2051); joint post on the Maule bridge; watch knot, not automatic war.'),
    dict(id='amazon_cord', name='Amazon Cord', kind='treaty', members=['tawantinsuyu', 'amazon_nations'], observers=['brazil'],
         note='1930s; no road, mine or army on Nation lands without consent; help on request.'),
    dict(id=AC, name='Atlantic Concert', kind='defence',
         members=['alleghania', 'ruperts_land', 'quebec', 'britain', 'ireland', 'france', 'united_netherlands', 'portugal',
                  'iceland', 'denmark', 'norway'],
         observers=['brazil'], note='The Atlantic bloc led by Alleghania; Brazil leans in.'),
    dict(id=CC, name='Canton Trade Circle', kind='trade',
         members=['china', 'korea', 'mongolia', 'vietnam', 'laos', 'cambodia', 'siam', 'burma', 'malaya', 'nusantara'],
         note='China and South-east Asia; Canton is its clearing house.'),
    dict(id=MC, name='Monsoon Concord', kind='trade',
         members=['india', 'lanka', 'maldives', 'nepal', 'bhutan', 'gulf_union', 'oman', 'east_african_federation', 'mauritius'],
         note='Indian Ocean trade concord; its Andean trade passes through Canton.'),
    dict(id='hatun_tinkuy', name='Hatun Tinkuy (world assembly)', kind='treaty',
         members=[i for i in ids if not any(s['id'] == i and s['kind'] == 'stateless region' for s in st)],
         seat='Manila', note='Delegations seated by drawing a coloured cord, no head chair; meets October to November.'),
]
for s in st:
    s['alliances'] = sorted(set(s['alliances']) | {a['id'] for a in alliances if s['id'] in a['members'] or s['id'] in a.get('associates', [])})

RIMAQ = [-77.15, -12.05]
trade_routes = [
    dict(id='silver_route', name='Silver Route (Pacific route)', **{'from': 'tawantinsuyu', 'to': 'china'},
         from_point=RIMAQ, to_point=[113.26, 23.13],
         via=[[-80.0, -12.6], [-95.0, -10.5], [-120.0, -5.0], [-145.0, 2.0], [-168.0, 8.0], [170.0, 12.0], [144.8, 13.4],
              [135.0, 12.9], [126.0, 12.6], [124.25, 12.55], [121.9, 12.95], [120.65, 13.8], [120.95, 14.58],
              [120.0, 14.6], [119.3, 16.0], [116.8, 19.5], [114.2, 21.6], [113.6, 22.75]],
         goods=['silver by weight', 'lithium', 'copper cathode', 'alpaca fibre', 'quinoa', 'chuño', 'chips', 'battery cells', 'silk', 'porcelain'],
         volume='high', note='Rimaq to Manila to Canton; c. 1570 onward; 29 % of Inca trade with China, 8 % through Manila.'),
    dict(id='acapulco_route', name='Acapulco route', **{'from': 'tawantinsuyu', 'to': 'mexico'}, from_point=RIMAQ, to_point=[-99.88, 16.85],
         via=[[-81.5, -6.0], [-81.3, -1.0], [-80.5, 3.5], [-85.0, 8.0], [-90.0, 12.0], [-95.0, 14.8]],
         goods=['silver', 'quinoa', 'copper', 'cacao', 'maize seed', 'machine parts'], volume='medium',
         note='The oldest Compact lane (Acapulco-Rimaq), 12 % of Inca trade.'),
    dict(id='galleon_lane', name='Acapulco-Manila lane', **{'from': 'mexico', 'to': 'philippines'}, from_point=[-99.88, 16.85], to_point=[120.95, 14.58],
         via=[[-110.0, 14.0], [-140.0, 13.0], [-170.0, 13.5], [160.0, 13.5], [144.8, 13.4], [130.0, 13.0], [124.25, 12.55]],
         goods=['Mexican and Andean goods', 'Philippine and Chinese goods'], volume='medium', note='The attested galleon line of 1565, still run.'),
    dict(id='te_ara_moana', name='Sea road to Te Moana Nui', **{'from': 'tawantinsuyu', 'to': 'polynesian_union'}, from_point=RIMAQ, to_point=[-149.57, -17.53],
         via=[[-85.0, -18.0], [-100.0, -25.0], [-109.43, -27.15], [-125.0, -24.0], [-134.95, -23.12], [-145.0, -18.5]],
         goods=['fishmeal', 'quinoa', 'chuño', 'reef and sea-level science', 'navigation'], volume='low',
         note='Rimaq, Rapa Nui, Mangareva, Tahiti; continues to Apia, Suva and Aotearoa.'),
    dict(id='compact_south', name='Compact southern lane', **{'from': 'polynesian_union', 'to': 'aotearoa'}, from_point=[-149.57, -17.53], to_point=[174.76, -36.85],
         via=[[-159.78, -21.23], [-171.76, -13.83], [-175.2, -21.14], [178.44, -18.14]], goods=['fish', 'fibre', 'tourism', 'science'], volume='low'),
    dict(id='canton_monsoon', name='Canton-Monsoon lane', **{'from': 'china', 'to': 'gulf_union'}, from_point=[113.26, 23.13], to_point=[55.27, 25.2],
         via=[[114.5, 21.0], [110.0, 12.0], [105.0, 3.0], [103.85, 1.26], [100.0, 3.5], [95.5, 6.0], [85.0, 5.5], [79.85, 6.93],
              [76.0, 8.0], [72.83, 18.95], [62.0, 23.5], [57.0, 25.8]],
         goods=['re-exported Andean copper and lithium', 'fertiliser', 'chemicals', 'medicines'], volume='medium',
         note='India and the Gulf take 12 % of Inca trade, all of it through Canton.'),
    dict(id='maule_road', name='Maule road and rail', **{'from': 'tawantinsuyu', 'to': 'southern_nations'}, from_point=[-70.65, -33.45], to_point=[-72.59, -38.74],
         via=[[-71.2, -34.6], [-71.65, -35.55], [-72.1, -36.6]], goods=['copper', 'quinoa', 'chuño', 'cloth', 'timber', 'wool', 'piñon'],
         volume='medium', note='Overland, across the Maule bridge; 9 % of Inca trade.'),
    dict(id='chiquitania_line', name='Chiquitania line', **{'from': 'tawantinsuyu', 'to': 'brazil'}, from_point=[-65.75, -19.58], to_point=[-46.63, -23.55],
         via=[[-63.18, -17.78], [-60.0, -18.0], [-57.65, -19.01], [-54.6, -20.45], [-50.0, -22.0]],
         goods=['copper', 'lithium', 'tin', 'machine tools', 'steel'], volume='medium',
         note='Rail through the Guarani Republic\'s Santa Cruz to Corumbá and São Paulo; 9 % of Inca trade.'),
    dict(id='northern_rail', name='Northern rail', **{'from': 'tawantinsuyu', 'to': 'new_granada'}, from_point=[-78.47, -0.18], to_point=[-74.07, 4.71],
         via=[[-77.64, 0.81], [-77.28, 1.21], [-77.05, 1.62], [-76.61, 2.44], [-75.5, 3.5]],
         goods=['copper', 'quinoa', 'fibre', 'coffee', 'emeralds'], volume='medium', note='Kitu to Bogotá through the Angasmayo checkpoints; coca seizures.'),
    dict(id='amazon_river', name='Amazon river road', **{'from': 'tawantinsuyu', 'to': 'amazon_nations'}, from_point=[-72.69, -12.86], to_point=[-60.02, -3.12],
         via=[[-74.55, -8.38], [-73.25, -3.75], [-70.0, -4.2], [-65.0, -3.5]], goods=['rail power', 'medicine', 'forest produce'], volume='low',
         note='From the Antisuyu railheads down the Ucayali to Iquitos and Manaó; 7 % of Inca trade.'),
    dict(id='north_atlantic', name='North Atlantic lane', **{'from': 'alleghania', 'to': 'britain'}, from_point=[-74.01, 40.6], to_point=[-0.1, 51.4],
         via=[[-65.0, 41.5], [-45.0, 46.0], [-25.0, 49.5], [-8.0, 50.0]], goods=['machines', 'grain', 'finance'], volume='high', note='Atlantic Concert core lane.'),
    dict(id='lusophone_atlantic', name='Lusophone Atlantic', **{'from': 'brazil', 'to': 'zambezia'}, from_point=[-43.17, -22.91], to_point=[13.23, -8.84],
         via=[[-35.0, -16.0], [-20.0, -12.0], [0.0, -9.5]], goods=['grain', 'oil', 'machines'], volume='medium', note='Brazil, Portugal and Zambezia.'),
    dict(id='isthmus_canal', name='Isthmus canal lane', **{'from': 'alleghania', 'to': 'new_granada'}, from_point=[-74.01, 40.6], to_point=[-79.52, 8.98],
         via=[[-74.0, 30.0], [-75.0, 20.0], [-79.9, 9.35], [-79.7, 9.1]], goods=['Atlantic Concert shipping to the Pacific'], volume='medium',
         note='New Granada\'s canal (1921); the Concert\'s door to the Pacific route.'),
]
flashpoints = [
    dict(name='Putuqsi: the negotiated mountain', lon=-65.75, lat=-19.62, note='2035 consent vote on counting the inside of the mountain; China and Brazil press for survey rights at Putuqsi and for lithium offtake from the salt flats.'),
    dict(name='The Maule line', lon=-71.65, lat=-35.55, note='Glacier meltwater and the joint basin authority; the 2034 water annex was left untied nine months.'),
    dict(name='Madre de Dios (Amazon Cord)', lon=-69.19, lat=-12.6, note='Brazilian gold miners; 2027 clash, border sealed on the Nations\' request.'),
    dict(name='Angasmayo rail checkpoints', lon=-77.05, lat=1.62, note='Coca leaf stays leaf in Inca law; cocaine seizures on the northern rail.'),
    dict(name='Putumayo river', lon=-75.2, lat=-0.1, note='2019 standoff with New Granada, 11 days, ended by a shared-cord survey.'),
    dict(name='The 200-nautical-mile line', lon=-81.8, lat=-13.5, note='Illegal fishing fleets and pirate foilers on the Humboldt fishery; Compact patrol incidents.'),
    dict(name='Ausangate airspace', lon=-71.23, lat=-13.79, note='Drone intrusions over the apus; 2031 survey-drone affair with China.'),
    dict(name='Isthmus canal', lon=-79.7, lat=9.1, note='The Atlantic Concert\'s Pacific door, under New Granadan control; Compact watches the tolls.'),
    dict(name='Plata estuary', lon=-57.84, lat=-34.47, note='Brazil and the Plata Republic across the river (Colonia); outside Inca interests but on the Chiquitania trade.'),
    dict(name='Spratly Shoals Reserve', lon=114.3, lat=10.0, note='Joint Compact-Canton reserve; fishing-fleet incursions test it.'),
]
military = [
    dict(state='tawantinsuyu', posture='Defence only ("guests of the mountain, keepers of the road"): terrain denial by reversible demolition, no troops abroad, no nuclear arms; 180,000 professionals, 130,000 conscripts, 3 M reserve.',
         bases=[dict(name='Defence House, Qosqo', lon=-71.958, lat=-13.546), dict(name='Maule line (joint post)', lon=-71.65, lat=-35.55),
                dict(name='Putuqsi consent garrison', lon=-65.75, lat=-19.58), dict(name='Angasmayo border posts', lon=-77.05, lat=1.62),
                dict(name='Rimaq Sea Guard base', lon=-77.15, lat=-12.05), dict(name='Titicaca flotilla, Chukiwitu', lon=-69.89, lat=-15.89),
                dict(name='Kitu northern command', lon=-78.47, lat=-0.18)]),
    dict(state='brazil', posture='Largest army in the Americas south of the Rio Grande; forward posture on the Madeira and Acre.',
         bases=[dict(name='Madeira command, Porto Velho', lon=-63.90, lat=-8.76), dict(name='Acre-Pando garrison, Cobija', lon=-68.77, lat=-11.03),
                dict(name='Fleet base, Rio de Janeiro', lon=-43.17, lat=-22.91)]),
    dict(state='new_granada', posture='Border army facing the Angasmayo; canal guard and Caribbean fleet.',
         bases=[dict(name='Popayán southern command', lon=-76.61, lat=2.44), dict(name='Cartagena fleet', lon=-75.51, lat=10.39),
                dict(name='Canal garrison, Panamá', lon=-79.52, lat=8.98)]),
    dict(state='southern_nations', posture='Militia nation, no standing army; every household armed for the frontier; shares the Maule watch.',
         bases=[dict(name='Maule bridge (joint post)', lon=-71.65, lat=-35.55), dict(name='Temuko muster ground', lon=-72.59, lat=-38.74)]),
    dict(state='amazon_nations', posture='Forest guard only; Inca drones and crews on request under the Amazon Cord.',
         bases=[dict(name='Iquitos forest guard', lon=-73.25, lat=-3.75)]),
    dict(state='mexico', posture='Regional navy on two oceans; Compact sea patrols from Acapulco.',
         bases=[dict(name='Acapulco Pacific fleet', lon=-99.88, lat=16.85), dict(name='San Diego', lon=-117.16, lat=32.72)]),
    dict(state='polynesian_union', posture='Sea guard and navigators; Compact rescue and anti-piracy patrols.',
         bases=[dict(name='Papeete', lon=-149.57, lat=-17.53), dict(name='Honolulu', lon=-157.86, lat=21.31)]),
    dict(state='alleghania', posture='Strongest Atlantic navy; contests the Pacific route through the isthmus canal and Puget Sound.',
         bases=[dict(name='Norfolk', lon=-76.30, lat=36.95), dict(name='Puget Sound', lon=-122.62, lat=47.56)]),
    dict(state='china', posture='Largest economy, large navy; depends on Andean metals and the Compact\'s ports.',
         bases=[dict(name='Canton', lon=113.26, lat=23.13), dict(name='Hainan', lon=110.35, lat=20.02)]),
]

world = dict(universe='Tawantinsuyu', year=2035, keeper='Inca world expert, 31 Oct 2026',
             conventions=dict(
                 units='adm0 = ADM0_A3 in maps/data/ne_50m_admin_0_countries.geojson; adm1 = adm1_code in maps/data/ne_10m_admin_1_states_provinces.geojson; minus_adm1 removes provinces from that state\'s adm0 (each removed unit is listed by exactly one other state).',
                 clip='List of {from, ring}: the state also takes the part of unit `from` (owned by another state) inside `ring`; the owner keeps the rest. Used only for canon lines no unit follows: the Maule, the Atuel, the Salado, Rapa Nui, Nunavik (55 N) and Labrador.',
                 population='millions, 2035', tags='A attested, AD adapted, I invented',
                 relation='to Tawantinsuyu', trade_share_pct='share of Tawantinsuyu trade (factbook partner shares, sums to 100)'),
             states=st, alliances=alliances, trade_routes=trade_routes, flashpoints=flashpoints, military=military)

from world_extra_inca import CAP_POP, CITY_POP, NFZ_EXTRA, NFZ_NOTE, suyu, SUYU_NOTE
for s in st:
    if s['capital']:
        s['capital']['pop_m'] = CAP_POP[s['id']]
    for c in s['other_cities']:
        if 'pop_m' not in c:
            c['pop_m'] = CITY_POP[c['name']]
    if s['id'] == 'tawantinsuyu':
        s['subdivisions'] = suyu()
        s['subdivisions_note'] = SUYU_NOTE
for a in alliances:
    if a['id'] == NFZ:
        a['members'] = compact_members + NFZ_EXTRA
        a['note'] = NFZ_NOTE
for s in st:
    s['alliances'] = sorted(set(s['alliances']) | {a['id'] for a in alliances if s['id'] in a['members'] or s['id'] in a.get('associates', [])})
    if s['id'] not in next(a for a in alliances if a['id'] == NFZ)['members'] and NFZ in s['alliances']:
        s['alliances'].remove(NFZ)

if __name__ == '__main__':
    out = json.loads(json.dumps(world))
    why = {s['id']: s.pop('_why') for s in out['states']}
    tot = round(sum(s['population_m'] for s in out['states']), 1)
    out['world_population_m'] = tot
    with open(os.path.join(ROOT, 'canon/inca/world_states.json'), 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'why_inca.json'), 'w', encoding='utf-8') as f:
        json.dump(why, f, ensure_ascii=False, indent=1)
    print('states', len(out['states']), 'world pop', tot)
    print('compact pop', round(sum(s['population_m'] for s in out['states'] if s['id'] in compact_members), 1))
    print('trade sum', sum(s['trade_share_pct'] or 0 for s in out['states']))
