"""Additions to world_states.json (31 Oct 2026, after the cartographer's run): suyu subdivisions, city populations,
Pacific nuclear-free zone membership. Imported by build_world_inca.py."""
import math

CAP_POP = dict(tawantinsuyu=4.0, southern_nations=0.6, amazon_nations=0.6, new_granada=9.0, mexico=20.0, guatemala=3.5,
    honduras=1.7, el_salvador=1.2, nicaragua=1.3, costa_rica=1.5, antillean_confederation=2.2, haiti=3.5, west_indies=0.6,
    brazil=12.5, guarani_republic=2.6, plata_republic=12.0, guiana=0.3, alleghania=6.5, ruperts_land=1.0, quebec=0.9,
    northern_nations=0.03, kalaallit_nunaat=0.02, polynesian_union=0.15, aotearoa=0.45, fiji=0.2, melanesian_federation=0.6,
    micronesian_federation=0.01, ryukyu=0.8, philippines=16.0, australia=5.6, new_holland=2.5, china=23.0, mongolia=1.8,
    korea=24.0, japan=36.0, vietnam=6.5, laos=1.0, cambodia=2.8, siam=12.0, burma=2.0, malaya=9.5, nusantara=35.0,
    timor=0.3, india=38.0, nepal=2.0, bhutan=0.15, lanka=2.5, maldives=0.25, afghanistan=5.5, iran=10.0, turkestan=3.5,
    caucasus_federation=1.2, ottoman_commonwealth=17.0, arabia=9.0, yemen=4.5, oman=2.0, gulf_union=2.0, russia=6.0,
    ukraine=3.2, belarus=2.0, lithuania=0.6, latvia=0.6, estonia=0.45, poland=3.2, czechoslovakia=1.4, hungary=1.8,
    romania=1.8, bulgaria=1.3, south_slav_union=1.7, albania=0.6, greece=3.1, italy=4.2, malta=0.2, austria=2.0,
    switzerland=0.45, germany=4.5, iceland=0.25, denmark=1.4, norway=1.1, sweden=1.7, finland=1.3, portugal=3.0,
    ireland=1.6, united_netherlands=2.6, france=11.5, catalonia=5.8, spain=5.5, britain=10.5, morocco=2.2, algeria=3.5,
    tunisia=2.6, libya=1.3, egypt_sudan=26.0, ethiopia=7.0, somali_republic=4.0, east_african_federation=0.8,
    west_african_federation=5.0, cape_verde_guinea=0.7, sierra_leone=1.6, liberia=2.0, ghana=4.5, nigeria=24.0,
    equatorial_federation=3.0, congo=22.0, zambezia=12.0, cape_union=5.5, lesotho=0.4, eswatini=0.1, madagascar=5.0,
    comoros=0.1, mauritius=0.15)
CITY_POP = {'Konsepsion (Penco)': 1.0, 'Walla (Mar del Plata)': 0.7, 'Bahía Blanca': 0.35, 'Manaó (Manaus)': 1.0,
    'Pucallpa': 0.4, 'Puerto Maldonado': 0.15, 'Caracas': 5.0, 'Cartagena': 1.3, 'Panamá': 2.0, 'Popayán': 0.4,
    'Acapulco': 1.2, 'Los Ángeles': 6.0, 'San Antonio de Béxar': 2.0, 'Guadalajara': 6.0, 'San Diego': 1.8,
    'Santo Domingo': 4.0, 'San Juan': 2.0, 'São Paulo': 23.0, 'Porto Velho': 0.6, 'Montevideo': 1.9, 'Salvador': 4.0,
    'Santa Cruz': 2.5, 'Corrientes': 0.45, 'Rosario': 1.5, 'Córdoba': 1.7, 'New York': 18.0, 'Chicago': 8.0,
    'Seattle': 3.5, 'Toronto': 6.5, 'Vancouver': 3.0, 'Halifax': 0.5, 'Montréal': 4.3, "Anchorage (Dgheyay Kaq')": 0.3,
    'Iqaluit': 0.01, 'Honolulu': 1.0, 'Hanga Roa': 0.01, 'Apia': 0.05, "Nuku'alofa": 0.03, 'Tāmaki Makaurau (Auckland)': 1.9,
    'Cebu': 3.5, 'Davao': 2.5, 'Canton (Guangzhou)': 20.0, 'Shanghai': 30.0, 'Chongqing': 18.0, 'Singapura': 6.5,
    'Melaka': 0.6, 'Bombay': 28.0, 'Calcutta': 18.0, 'Lahore': 16.0, 'Goa': 0.8, 'Baghdad': 9.0, 'Damascus': 3.0,
    'Jerusalem': 1.5, 'Ankara': 6.0, 'Moscow': 13.0, 'Königsberg': 0.6, 'Vladivostok': 0.6, 'Brussels': 2.2,
    'Antwerp': 1.2, 'Cayenne': 0.2, 'Marseille': 1.9, 'València': 1.7, 'Palma': 0.5}

NFZ_EXTRA = ['southern_nations', 'guatemala', 'honduras', 'new_granada', 'australia', 'new_holland']
NFZ_NOTE = ('Signed at Rimaq in 1987 by the founders of the Compact, on the attested 1985 Rarotonga model; the Southern Nations, '
            'Guatemala and Honduras joined at signature, New Granada with its Compact association (1991), Australia and New Holland '
            'in 1994. The zone covers its members\' land, sea and exclusive zones. Alleghania, Rupert\'s Land and China never signed; '
            'their ships enter members\' ports only after declaring no nuclear arms aboard. Membership is wider than the Compact.')


def _line_side(line, far, box):
    """Ring = the cut line closed on one side by box corners (list of [lon, lat]); `far` = corners in order."""
    pts = [list(p) for p in line] + [list(p) for p in far]
    pts.append(pts[0])
    return pts


def _sector(c, b0, b1, r=5.0, step=5):
    """Ring of a sector from bearing b0 to b1 (deg clockwise from north) around c = (lon, lat)."""
    if b1 < b0:
        b1 += 360
    pts = [list(c)]
    b = b0
    while True:
        bb = min(b, b1)
        pts.append([round(c[0] + r * math.sin(math.radians(bb)), 4), round(c[1] + r * math.cos(math.radians(bb)), 4)])
        if bb >= b1:
            break
        b += step
    pts.append(list(c))
    return pts


Q = (-71.9787, -13.5167)
JUNIN = [(-75.75, -10.2), (-75.45, -11.0), (-75.25, -11.6), (-74.95, -12.2), (-74.6, -12.9)]
PUNO = [(-71.4, -14.15), (-70.4, -14.35), (-69.6, -14.45), (-68.6, -14.6)]
LAPAZ = [(-69.9, -14.4), (-69.0, -15.4), (-68.5, -15.95), (-68.0, -16.35), (-67.6, -16.6), (-66.8, -17.1)]
COCHA = [(-67.3, -16.95), (-66.0, -17.15), (-65.2, -17.3), (-63.8, -17.45)]


def suyu():
    junin_e = _line_side(JUNIN, [(-73.0, -12.9), (-73.0, -10.2)], None)
    junin_w = _line_side(JUNIN, [(-77.2, -12.9), (-77.2, -10.2)], None)
    puno_n = _line_side(PUNO, [(-68.6, -12.8), (-71.4, -12.8)], None)
    puno_s = _line_side(PUNO, [(-68.6, -17.6), (-71.4, -17.6)], None)
    lapaz_n = _line_side(LAPAZ, [(-66.8, -17.4), (-65.9, -17.4), (-65.9, -12.0), (-69.9, -12.0)], None)
    lapaz_s = _line_side(LAPAZ, [(-66.8, -17.4), (-66.8, -18.5), (-69.9, -18.5)], None)
    cocha_n = _line_side(COCHA, [(-63.8, -15.5), (-67.3, -15.5)], None)
    cocha_s = _line_side(COCHA, [(-63.8, -18.8), (-67.3, -18.8)], None)
    S = lambda b0, b1: _sector(Q, b0, b1)
    return [
        dict(id='chinchaysuyu', name='Chinchaysuyu', colour='#1f3a6b', seats=267, population_m=40.05,
             adm1=['ECU-1335', 'ECU-1409', 'ECU-1268', 'ECU-1267', 'ECU-1280', 'ECU-5507', 'ECU-1282', 'ECU-1266', 'ECU-1278',
                   'ECU-1290', 'ECU-1284', 'ECU-1277', 'ECU-1410', 'ECU-1279', 'ECU-1281', 'ECU-1287', 'ECU-5508', 'COL-1406',
                   'PER-568', 'PER-567', 'PER-566', 'PER-578', 'PER-580', 'PER-577', 'PER-579', 'PER-581', 'PER-591',
                   'PER-587', 'PER-3505', 'PER-588'],
             clip=[dict(**{'from': 'PER-590'}, ring=junin_w), dict(**{'from': 'PER-571'}, ring=S(245, 315))],
             cities=['Rimaq', 'Kitu', 'Tumi'],
             note='The north-west quarter from Qosqo to the Angasmayo: the coast of Rimaq and Tumi, the Kitu highlands; 267 of the 600 Council seats.'),
        dict(id='antisuyu', name='Antisuyu', colour='#2f6b3a', seats=53, population_m=7.95,
             adm1=['ECU-1411', 'ECU-1289', 'ECU-1285', 'ECU-1269', 'PER-584', 'PER-582'],
             clip=[dict(**{'from': 'PER-590'}, ring=junin_e), dict(**{'from': 'PER-571'}, ring=S(315, 100)),
                   dict(**{'from': 'PER-573'}, ring=puno_n), dict(**{'from': 'BOL-1936'}, ring=lapaz_n),
                   dict(**{'from': 'BOL-1291'}, ring=cocha_n)],
             cities=[],
             note='The montane eastern slope inside the state, from the Ecuadorian cloud forest to the Bolivian Yungas and the Chapare (canon: Antisuyu is the slope, the lowlands are the Amazon Nations); 53 seats.'),
        dict(id='qullasuyu', name='Qullasuyu', colour='#a3322a', seats=167, population_m=25.05,
             adm1=['BOL-1937', 'BOL-1939', 'BOL-1292', 'BOL-1941', 'ARG-1301', 'ARG-1303', 'ARG-1305', 'ARG-1300', 'ARG-1302',
                   'ARG-1273', 'ARG-1275', 'CHL-2703', 'CHL-2705'],
             clip=[dict(**{'from': 'PER-571'}, ring=S(100, 170)), dict(**{'from': 'PER-573'}, ring=puno_s),
                   dict(**{'from': 'BOL-1936'}, ring=lapaz_s), dict(**{'from': 'BOL-1291'}, ring=cocha_s)],
             cities=['Chukiwitu', 'Putuqsi', 'Tiwanaku-Wiñay'],
             note='The south-east quarter: Titicaca and the altiplano, the silver and lithium country, the Andean valleys of the old north-west and Cuyo, and the Chilean valleys of O\'Higgins and the Maule; 167 seats.'),
        dict(id='kuntisuyu', name='Kuntisuyu', colour='#c08a1e', seats=113, population_m=16.95,
             adm1=['PER-589', 'PER-586', 'PER-569', 'PER-570', 'PER-574', 'PER-575', 'CHL-2694', 'CHL-2693', 'CHL-2695',
                   'CHL-2696', 'CHL-2697', 'CHL-2699', 'CHL-2698'],
             clip=[dict(**{'from': 'PER-571'}, ring=S(170, 245))],
             cities=['Arikipa', 'Ayakuchu'],
             note='The south-west quarter of the Pacific slope, from Nazca and Arikipa down the Atacama coast to the Mapocho valley; 113 seats.'),
    ]


SUYU_NOTE = ('The four suyu as 2035 Council quarters (keeper ruling 31 Oct 2026). Populations are seat-proportional (600 seats '
             'for 90 M). The 1899 Council kept the 1532 directions from Haukaypata but gave Kuntisuyu the whole Pacific slope '
             'south of Nazca to the Maule valley (in 1532 the Chilean valleys counted as Qullasuyu) so that the quarters weigh '
             'nearer to each other, and made Antisuyu the whole montane eastern slope. Qosqo itself is not a fifth unit: the four '
             'boundaries meet at Haukaypata and each Qosqo district belongs to a suyu (city_plan.json); the core counts as '
             '"centre" only inside the city. Split provinces (Cusco, Junín, Puno, La Paz, Cochabamba) are cut by clips.')
