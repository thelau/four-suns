"""Build canon/maya/world_states.json (Maya League universe, 2035).

Keeper of the Maya League, 31 Oct 2026. Spec: docs/16-world-gazetteer-spec.md.
Run with a Python that has shapely (maps/src needs it too):
    python work/gazetteer_maya/build_world_states.py
Then validate:
    python work/gazetteer_maya/validate.py

Geometry convention (documented in the JSON under "conventions"):
  state geometry = (union(adm0) - union(minus_adm1)) + union(adm1) + union(unit ∩ ring for each adm1_parts item)
  adm0 = ADM0_A3 in maps/data/ne_50m_admin_0_countries.geojson
  adm1 = adm1_code in maps/data/ne_10m_admin_1_states_provinces.geojson
  adm1_parts = [{"code": adm1_code, "ring": [[lon, lat], ...]}]: only the part of the unit inside the ring.
  A unit split between states is listed in minus_adm1 of the adm0 owner and as adm1_parts in each receiving state;
  the rings are complementary over the unit (validator checks it).
  Member kingdoms (kind "member kingdom", parent "maya_league") partition the League; they are sub-units and are not
  counted in the world unit and population checks.
"""
import json, os, math, warnings
warnings.filterwarnings('ignore')
from shapely.geometry import shape, Polygon, box, mapping
from shapely.ops import unary_union

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
D = os.path.join(ROOT, 'maps', 'data')
OUT = os.path.join(ROOT, 'canon', 'maya', 'world_states.json')

adm0 = {f['properties']['ADM0_A3']: f['properties'] for f in
        json.load(open(os.path.join(D, 'ne_50m_admin_0_countries.geojson')))['features']}


def ring(poly, nd=4):
    """exterior ring of a (multi)polygon's largest part, closed, rounded"""
    if poly.geom_type == 'MultiPolygon':
        poly = max(poly.geoms, key=lambda g: g.area)
    cs = [[round(x, nd), round(y, nd)] for x, y in poly.exterior.coords]
    if cs[0] != cs[-1]:
        cs.append(cs[0])
    return cs


def closed(pts):
    pts = [[round(x, 4), round(y, 4)] for x, y in pts]
    if pts[0] != pts[-1]:
        pts.append(pts[0])
    return pts


# ------------------------------------------------------------------ split rings
# League western border = the canon map line (maps/src/map3_maya.py MAYA_WEST): up the Grijalva from its mouth to the
# Villahermosa bridge, then along the northern and eastern foot of the Chiapas highlands to Tacana and the Suchiate.
MAYA_WEST = [(-92.65, 18.62), (-92.72, 18.42), (-92.82, 18.2), (-92.93, 17.99), (-93.02, 17.8), (-92.98, 17.6),
             (-92.85, 17.45), (-92.68, 17.3), (-92.5, 17.17), (-92.3, 17.0), (-92.13, 16.8), (-92.02, 16.58),
             (-91.96, 16.38), (-91.98, 16.15), (-92.06, 15.9), (-92.14, 15.62), (-92.16, 15.35), (-92.1, 15.13),
             (-92.15, 14.95), (-92.18, 14.75), (-92.23, 14.53), (-92.3, 13.6)]
LEAGUE_SIDE = Polygon(MAYA_WEST + [(-85.0, 13.6), (-85.0, 23.5), (-92.65, 23.5)])
MEXICO_SIDE = Polygon(MAYA_WEST + [(-92.3, 10.0), (-120.0, 10.0), (-120.0, 35.0), (-92.65, 35.0)])
R_LEAGUE = closed(LEAGUE_SIDE.exterior.coords)
R_MEXICO = closed(MEXICO_SIDE.exterior.coords)
# League Chiapas split between Chontalpa (Ch'ol lowlands, Palenque) and Nojpeten (Lacandon, upper Usumacinta) at 17.0 N
R_CHIS_N = ring(LEAGUE_SIDE.intersection(box(-95, 17.0, -89, 19.5)))
R_CHIS_S = ring(LEAGUE_SIDE.intersection(box(-95, 10.0, -89, 17.0)))
# Yucatan state: Ichkaansiho' (west: Chakan, Ceh Pech, Hocaba, Ah Kin Chel, Tutul Xiu) | Chichen (east: Cupul, Sotuta,
# Tases, Chikinchel)
P_YC = [(-88.9, 23.0), (-88.92, 21.2), (-89.0, 20.85), (-89.1, 20.5), (-89.3, 20.0), (-89.35, 19.4), (-89.35, 19.0)]
R_YUC_W = closed(P_YC + [(-91.5, 19.0), (-91.5, 23.0)])
R_YUC_E = closed(P_YC + [(-87.0, 19.0), (-87.0, 23.0)])
# Quintana Roo: Kusamil (north: Ecab, Pole, Kob'a, Tulum, the island) | Chactemal (south: Cochuah, Uaymil, Chetumal)
P_QR = [(-89.8, 19.85), (-88.3, 19.78), (-88.0, 19.62), (-87.7, 19.55), (-87.2, 19.5), (-85.5, 19.5)]
R_QR_N = closed(P_QR + [(-85.5, 22.5), (-89.8, 22.5)])
R_QR_S = closed(P_QR + [(-85.5, 17.0), (-89.8, 17.0)])
# Campeche: Champoton (north and centre: Ah Canul, Can Pech, Champoton, the Chenes) | Nojpeten (Calakmul, Rio Bec) |
# Chontalpa (Acalan on the Candelaria, Terminos lagoon, Xicalango)
J = (-90.3, 18.75)
L1 = [(-93.0, 19.25), (-92.0, 19.25), (-91.15, 18.95), (-90.7, 18.8), J]
L2 = [J, (-90.0, 19.1), (-89.7, 19.45), (-89.4, 19.8), (-89.0, 20.3)]
L3 = [J, (-90.4, 18.3), (-90.45, 17.0)]
R_CAM_CHAMP = closed(L1 + L2[1:] + [(-89.0, 23.0), (-93.0, 23.0)])
R_CAM_NOJ = closed(L2 + [(-88.0, 20.3), (-88.0, 17.0)] + L3[::-1][:-1])
R_CAM_CHON = closed(L1 + L3[1:] + [(-93.0, 17.0)])
# Canada: Quebec south of 55 N stays Quebec; Nunavik (north of 55 N) and Labrador belong to the Northern Nations
R_QC_S = closed([(-81, 44), (-56, 44), (-56, 55), (-81, 55)])
R_QC_N = closed([(-81, 55), (-56, 55), (-56, 64), (-81, 64)])
P_BELLE_ISLE = [(-52.0, 52.0), (-55.2, 51.9), (-56.0, 51.7), (-56.6, 51.5), (-57.6, 51.2), (-60.0, 51.2)]
R_NL_ISLAND = closed([(-60.0, 46.0), (-52.0, 46.0)] + P_BELLE_ISLE)
R_NL_LABRADOR = closed(P_BELLE_ISLE[::-1] + [(-68.0, 51.2)][:0] + [(-52.0, 61.0), (-68.0, 61.0), (-68.0, 51.2)])

# ------------------------------------------------------------------ helpers
STATES = []


def st(id, name, kind, units, capital, pop, gov, relation, note, tag, **kw):
    d = dict(id=id, name=name)
    if 'name_local' in kw:
        d['name_local'] = kw.pop('name_local')
    d['kind'] = kind
    if 'parent' in kw:
        d['parent'] = kw.pop('parent')
    u = {k: v for k, v in units.items() if v}
    d['units'] = u
    d['clip'] = None
    d['capital'] = None if capital is None else dict(name=capital[0], lon=capital[1], lat=capital[2])
    d['other_cities'] = [dict(name=c[0], lon=c[1], lat=c[2], pop_m=c[3]) for c in kw.pop('cities', [])]
    d['population_m'] = pop
    d['government'] = gov
    d['relation'] = relation
    d['trade_share_pct'] = kw.pop('trade', None)
    d['alliances'] = []
    d['note'] = note
    d['tag'] = tag
    d.update(kw)
    STATES.append(d)
    return d


def U(adm0_=(), adm1=(), minus=(), parts=()):
    return {'adm0': list(adm0_), 'adm1': list(adm1), 'minus_adm1': list(minus),
            'adm1_parts': [dict(code=c, ring=r) for c, r in parts]}


# ------------------------------------------------------------------ Natural Earth codes used
YUC, CAM, QROO, TAB, CHIS = 'MEX-2737', 'MEX-2722', 'MEX-2736', 'MEX-2725', 'MEX-2735'
SW6 = ['USA-3521', 'USA-3523', 'USA-3526', 'USA-3520', 'USA-3524', 'USA-3536']  # CA NV UT AZ NM TX
ALASKA, HAWAII = 'USA-3563', 'USA-3517'
QC, YT, NT, NU, NL = 'CAN-683', 'CAN-636', 'CAN-635', 'CAN-634', 'CAN-686'

# ================================================================== THE MAYA LEAGUE
st('maya_league', 'The Maya League', 'focus',
   U(['BLZ', 'GTM'], [YUC, CAM, QROO], [], [(TAB, R_LEAGUE), (CHIS, R_LEAGUE)]),
   ("Ichkaansiho'", -89.6237, 20.9671), 38.0,
   'Federation of ten member kingdoms on one woven mat: council of the mat (~90 seats, consensus with a two-thirds '
   'fallback), a civilian speaker (holpop) from the k\'atun seat city (Chichén, 2032-2052), Aquifer Commission, water court',
   'self',
   'The League (Multepal, "joint rule"): the Yucatec revolt of 1546 held and the lords rebuilt the Mayapán council; '
   'the highland kingdoms joined in the 1550s. ~311,000 km2 on the canon map line (Grijalva and the Chiapas highland foot '
   'in the west, the Isthmian Union in the south). A middle power: first in hydrology and civil defence, last of the big '
   'four on land power; joins no bloc (the three-hands rule).', 'AD',
   name_local='Multepal (u multepalil Maya\'ob)',
   cities=[("Chichén", -88.57, 20.68, 0.42), ("Q'umarkaj", -91.17, 15.02, 0.26), ('Kusamil', -86.95, 20.51, 0.31),
           ("Nojpetén", -89.89, 16.93, 0.19), ('Maní (League library town)', -89.39, 20.39, 0.06),
           ('Potonchán', -92.60, 18.45, 0.38), ("Iximche'", -90.99, 14.74, 0.33), ('Xelajú', -91.52, 14.84, 0.45),
           ('Chactemal', -88.30, 18.50, 0.24), ("Kob'an", -90.37, 15.47, 0.21), ('Campeche', -90.53, 19.85, 0.25),
           ('Champotón', -90.72, 19.35, 0.15), ('Pole (hydrofoil port)', -87.12, 20.58, 0.05)],
   area_km2=311000, league_held=[dict(name='Maní', lon=-89.39, lat=20.39,
                                      note='League-held library and seed-house town inside Ichkaansiho\' kingdom; not a kingdom')],
   council_seats=90)

K = []  # kingdoms: id, name, units, seat, pop, seats, language, head, note, tag


def kingdom(id, name, units, seat, pop, seats, lang, head, note, tag='I'):
    d = st(id, name, 'member kingdom', units, seat, pop, f'Kingdom of the League: {head}; {seats} council seats', 'self',
           note, tag, parent='maya_league', council_seats=seats, language=lang, head=head)
    K.append(d)


kingdom('ichkaansiho', "Ichkaansiho'", U([], [], [], [(YUC, R_YUC_W)]), ("Ichkaansiho'", -89.6237, 20.9671), 8.6, 18,
        'Yucatec', "halach winik Aj Kib' Pech",
        "The capital kingdom: western Yucatán (old Chakan, Ceh Pech, Hocabá, Ah Kin Chel and the Xiu lands round Maní). "
        "6.0 M in the capital, 2.6 M in the Puuc towns, Izamal, Ticul and the henequen belt. Seats capped at 18 (a fifth "
        "of the mat), below its population share.")
kingdom('chichen', "Chichén", U([], [], [], [(YUC, R_YUC_E)]), ("Chichén", -88.57, 20.68), 1.7, 5, 'Yucatec',
        "halach winik Ix Sak Tz'unun Cupul; the holpop Ix Sak Nikte' Chel Kan is of Chichén",
        "Eastern Yucatán (Cupul, Sotuta of the Cocom, Tases, Chikinchel): the k'atun seat city for K'atun 13 Ajaw, "
        "pilgrims and hotels, the equinox; hotel wells are a 2035 flashpoint.")
kingdom('kusamil', 'Kusamil', U([], [], [], [(QROO, R_QR_N)]), ('Kusamil', -86.95, 20.51), 1.5, 5,
        'Yucatec; free-port trading houses', 'halach winik Ix Kisim Pole',
        "The island of Ix Chel and the north-east coast (old Ecab, Pole, Kob'a, Tulum): the free port, the hydrofoil, the "
        "Treaty of Kusamil (1971); lives on its own desalination and refuses the mainland levy. Kob'a's rival claim to "
        "the 13 Ajaw seat lies inside it.")
kingdom('chactemal', 'Chactemal', U([], ['BLZ-1323', 'BLZ-1324', 'BLZ-1325', 'BLZ-1326', 'BLZ-1355', 'BLZ-1356'], [], [(QROO, R_QR_S)]), ('Chactemal', -88.30, 18.50), 1.4, 5,
        "Yucatec; Mopan and Q'eqchi' in the south", 'not set',
        "Southern Quintana Roo and the whole Belize coast (old Cochuah, Uaymil, Chetumal and Dzuluinicob): the Chetumal "
        "bay post, logwood and mahogany reserves. Never English: the logwood coast stayed Maya.")
kingdom('nojpeten', "Nojpetén", U([], ['GTM-1944'], [], [(CAM, R_CAM_NOJ), (CHIS, R_CHIS_S)]),
        ("Nojpetén", -89.89, 16.93), 1.9, 5, "Itza'; Mopan, Lacandon", "Aj Chan Pat Kan Ek'",
        "The Petén lakes and forest, Calakmul and the Río Bec, and the Lacandon forest and upper Usumacinta: the Itza "
        "kingdom that never fell (our 1697). Island temples; the largest forest reserves of the Chaak share; the "
        "proposed 'sacbe of water' would start here.")
kingdom('qumarkaj', "Q'umarkaj", U([], ['GTM-3467', 'GTM-1955', 'GTM-1945', 'GTM-1943', 'GTM-1947', 'GTM-1946',
                                         'GTM-1952']), ("Q'umarkaj", -91.17, 15.02), 7.8, 17,
        "K'iche'; Mam, Q'anjob'al, Tz'utujil", "ajpop Kej B'alam",
        "The K'iche' highlands, the Mam west and the Pacific piedmont: rebuilt after the 1550s revolts; the largest "
        "highland kingdom, the main source of migrants to the capital, and the voice of highland autonomy. Xelajú "
        "(~450,000) is larger than the seat.")
kingdom('iximche', "Iximche'", U([], ['GTM-1949', 'GTM-1954', 'GTM-1953', 'GTM-1951', 'GTM-1950', 'GTM-1957',
                                       'GTM-1961', 'GTM-1962', 'GTM-1956', 'GTM-1963', 'GTM-1960']),
        ("Iximche'", -90.99, 14.74), 7.3, 16, "Kaqchikel; Tz'utujil, Poqomam, Ch'orti', Xinka", "ajpop Q'anil Sotz'il",
        "The Kaqchikel highlands, the valley of Kaminaljuyu, the Pacific coast port of Iztapa and the eastern lowlands "
        "down to the Ch'orti' country beside Copán (which is Isthmian). No Spanish capital was ever built in the valley.")
kingdom('verapaz', 'Verapaz', U([], ['GTM-1948', 'GTM-1942', 'GTM-1959']), ("Kob'an", -90.37, 15.47), 3.0, 7,
        "Q'eqchi'; Poqomchi', Achi", 'not set',
        "The Q'eqchi' cloud-forest kingdom that joined without war (the attested 1537-40 peaceful mission is its root), "
        "with Izabal and the Caribbean outlet: Chixoy hydro, cardamom and coffee, the rainiest kingdom.")
kingdom('chontalpa', 'Chontalpa', U([], [], [], [(TAB, R_LEAGUE), (CAM, R_CAM_CHON), (CHIS, R_CHIS_N)]),
        ('Potonchán', -92.60, 18.45), 3.4, 7, "Chontal; Ch'ol, Tseltal", 'halach winik Aj K\'ayab\' Canul',
        "The Chontal cacao coast: east-bank Tabasco to the Grijalva, the Términos lagoon and Xicalango, Acalan on the "
        "Candelaria, and the Ch'ol lowlands of Palenque. Pays the 12 % cacao levy (half in beans) and lands the Campeche "
        "Sound gas; the Grijalva bridge to Mexican Villahermosa is its gate.")
kingdom('champoton', 'Champotón', U([], [], [], [(CAM, R_CAM_CHAMP)]), ('Champotón', -90.72, 19.35), 1.4, 5,
        'Yucatec', 'not set',
        "The Campeche coast and the Chenes (old Ah Canul, Can Pech, Champotón): the 1517 victory site, the Holkan depot, "
        "the Campeche sea wall (now a coast guard station); part of the gas-and-cacao bloc.")

# ================================================================== THE AMERICAS
st('mexico', 'Mexico', 'state',
   U(['MEX'], SW6, [YUC, CAM, QROO, TAB, CHIS], [(TAB, R_MEXICO), (CHIS, R_MEXICO)]),
   ('Mexico City', -99.13, 19.43), 75.0, 'Federal republic, Spanish-speaking', 'rival',
   'Successor of New Spain (1821), the League\'s largest neighbour and a land power with its own agenda. It keeps the '
   'north (California to Texas): Spain, shut out of the Yucatán and harried from the League\'s free port, held the '
   'northern Gulf and the Pacific coast harder, so there was no Texas revolt and no 1846-48 war. Grijalva Accord '
   '(1853), 20 km demilitarised strips since the 1911 bridge clash, upper-river dams; the 2032 eleven-day holdback.', 'AD',
   trade=24, cities=[('Guadalajara', -103.35, 20.67, 3.4), ('Monterrey', -100.31, 25.67, 3.0),
                     ('Los Ángeles', -118.24, 34.05, 2.6), ('Puebla', -98.21, 19.04, 2.2),
                     ('San Antonio de Béxar', -98.49, 29.42, 0.8), ('Veracruz', -96.13, 19.17, 0.9),
                     ('Villahermosa (Grijalva bridge)', -92.93, 17.99, 0.55)])
st('columbia', 'Columbia', 'great power', U(['USA'], [], SW6 + [ALASKA, HAWAII]),
   ('Washington', -77.04, 38.91), 255.0, 'Federal republic, English-speaking', 'partner',
   'The English-speaking Atlantic republic of 1776, which took the name Columbia; from the Atlantic to the Rockies and '
   'the Oregon coast, without the Mexican north. The Atlantic naval and financial pole, nuclear-armed. Amity and Grain '
   'Treaty (1888): sells maize through Kusamil in the drought, buys Chontalpa cacao; navy visits at Kusamil capped at '
   'three ships for 14 days.', 'AD', trade=22,
   cities=[('New York', -74.00, 40.71, 18.5), ('Chicago', -87.63, 41.88, 9.0), ('Philadelphia', -75.17, 39.95, 6.0),
           ('New Orleans (grain port)', -90.07, 29.95, 1.4), ('Seattle', -122.33, 47.61, 3.0)])
st('upper_canada', 'Upper Canada', 'state',
   U(['CAN'], [], [QC, YT, NT, NU, NL], [(NL, R_NL_ISLAND)]), ('Toronto', -79.38, 43.65), 30.0,
   'Federal republic of loyalist origin, English-speaking', 'partner',
   'The English-speaking loyalist provinces from the Maritimes and Newfoundland to the Pacific coast, never confederated '
   'with Quebec and a republic since; buys cacao and honey.', 'AD', trade=1.2,
   cities=[('Vancouver', -123.12, 49.28, 3.2), ('Halifax', -63.57, 44.65, 0.5)])
st('quebec', 'Quebec', 'state', U(['SPM'], [], [], [(QC, R_QC_S)]), ('Québec', -71.21, 46.81), 9.5,
   'Republic, French-speaking', 'partner',
   'Lower Canada on the St Lawrence, a French-speaking republic that never joined the English provinces; its cacao '
   'importers boycotted the League for six weeks in 2034 over the levy. Holds Saint-Pierre.', 'AD', trade=0.8,
   cities=[('Montréal', -73.57, 45.50, 4.5)])
st('northern_nations', 'Indigenous Nations of the North', 'confederacy',
   U([], [ALASKA, YT, NT, NU], [], [(QC, R_QC_N), (NL, R_NL_LABRADOR)]), ('Sitka (council seat)', -135.33, 57.05), 0.35,
   'Treaty confederacy of self-governing nations (Inuit, Yupik, Iñupiat, Aleut, Tlingit, Haida, Dene, Innu)', 'neutral',
   'The Arctic and sub-Arctic north, never settled by a colonial state: Russia left Russian America in 1867 without a '
   'buyer (Columbia, with only the Oregon coast on the Pacific, did not want it), and England and Columbia recognised '
   'the northern nations by treaty. Distant from the League.', 'AD')
st('hawaii', "Hawaiʻi", 'state', U([], [HAWAII]), ('Honolulu', -157.86, 21.31), 1.1, 'Constitutional monarchy',
   'neutral', 'The Kingdom of Hawaiʻi was never annexed: Columbia, an Atlantic power without California, had no Pacific '
   'fleet base to want it; a mid-Pacific port on the routes to Canton.', 'I', trade=0.1)
st('cuba', 'Cuba', 'state', U(['CUB']), ('Havana', -82.37, 23.11), 11.5, 'Republic', 'partner',
   'Free island republic since the 1890s, armed partly through Kusamil; the League\'s largest Caribbean partner, '
   'Treaty of Kusamil signatory, Cuban Spanish on every Chicxulub quay, home of a League-born diaspora.', 'AD', trade=3.5,
   cities=[('Santiago de Cuba', -75.82, 20.02, 0.5)])
st('haiti', 'Haiti', 'state', U(['HTI']), ('Port-au-Prince', -72.34, 18.54), 13.0, 'Republic', 'partner',
   'Free since 1804 (attested); Haitian creole dock and hotel families in the capital; Treaty of Kusamil.', 'A', trade=0.5)
st('dominican_republic', 'Dominican Republic', 'state', U(['DOM']), ('Santo Domingo', -69.93, 18.49), 12.0, 'Republic',
   'partner', 'Spanish Hispaniola\'s successor; Treaty of Kusamil; sugar and cloth trade through Kusamil.', 'A',
   trade=1.5)
st('jamaica', 'Jamaica', 'state', U(['JAM', 'CYM']), ('Kingston', -76.79, 18.00), 3.0,
   'Parliamentary republic, English-speaking', 'partner',
   'English since 1655 (attested), free since 1962 with the Cayman Islands; the old hammock and marimba route; '
   'Jamaican crane crews at Chicxulub; Treaty of Kusamil.', 'AD', trade=1.5)
st('puerto_rico', 'Puerto Rico', 'state', U(['PRI']), ('San Juan', -66.11, 18.47), 3.3, 'Republic, Spanish-speaking',
   'partner', 'Free since 1898: Columbia fought no war with Spain, so the 1897 autonomy charter became independence; '
   'Treaty of Kusamil.', 'I', trade=1.0)
st('bahamas', 'Bahamas', 'state', U(['BHS', 'TCA']), ('Nassau', -77.35, 25.05), 0.47, 'Parliamentary monarchy',
   'partner', 'English-speaking islands with the Turks and Caicos; watch the Florida Strait; Treaty of Kusamil.', 'AD',
   trade=0.5)
st('eastern_caribbean_federation', 'Eastern Caribbean Federation', 'federation',
   U(['TTO', 'BRB', 'GRD', 'VCT', 'LCA', 'DMA', 'ATG', 'KNA', 'AIA', 'MSR', 'VGB', 'VIR']),
   ('Port of Spain', -61.52, 10.66), 2.5, 'Federal parliamentary republic', 'partner',
   'The English-speaking Lesser Antilles, Trinidad and the Virgin Islands (the Danish half never sold to Columbia), '
   'federated since 1962 where our "Little Eight" failed; the Treaty of Kusamil\'s basin cooperation held it together.',
   'I', trade=0.5)
st('isthmian_union', 'Isthmian Union', 'federation', U(['HND', 'SLV', 'NIC', 'CRI']),
   ('San Salvador', -89.19, 13.69), 29.0, 'Federal republic of four Spanish-speaking states', 'rival',
   'Honduras, El Salvador, Nicaragua and Costa Rica: the provinces of the old Captaincy General left over once '
   'Guatemala was Maya, federated since the 1820s. Quiet southern rivalry; Copán lies here; Mam, Ch\'orti\' and Ixil kin '
   'on both sides; highland coach border posts.', 'AD', trade=4.0,
   cities=[('Tegucigalpa', -87.21, 14.07, 1.6), ('Managua', -86.25, 12.13, 1.4), ('San José', -84.09, 9.93, 1.5)])
st('new_granada', 'New Granada', 'state', U(['COL', 'PAN']), ('Bogotá', -74.07, 4.71), 60.0, 'Republic', 'neutral',
   'Bolívar\'s republic kept its 1831 name, New Granada (the name Columbia already belonged to the northern republic), '
   'and the isthmus of Panama, which no northern power pried loose.', 'AD', trade=0.6)
for id_, nm, code, cap, pop, gov, note, tag, tr in [
    ('venezuela', 'Venezuela', 'VEN', ('Caracas', -66.90, 10.49), 31.0, 'Federal republic',
     'Spanish-speaking successor state as in our world; Caribbean neighbour across the basin.', 'A', 0.4),
    ('guyana', 'Guyana', 'GUY', ('Georgetown', -58.16, 6.80), 0.9, 'Republic, English-speaking',
     'The British Guiana of our world (the Guianas were English, Dutch and French).', 'A', None),
    ('suriname', 'Suriname', 'SUR', ('Paramaribo', -55.20, 5.85), 0.66, 'Republic, Dutch-speaking',
     'The Dutch Guiana of our world; Dutch Atlantic ties.', 'A', None),
    ('ecuador', 'Ecuador', 'ECU', ('Quito', -78.47, -0.18), 19.5, 'Republic', 'Spanish-speaking successor state.', 'A', None),
    ('peru', 'Peru', 'PER', ('Lima', -77.04, -12.05), 36.5, 'Republic',
     'Spanish-speaking successor of the Viceroyalty of Peru; Potosí silver flowed as in our world.', 'A', None),
    ('bolivia', 'Bolivia', 'BOL', ('Sucre', -65.26, -19.03), 13.5, 'Republic', 'Spanish-speaking successor state; in the '
     'Southern Compact.', 'A', None),
    ('chile', 'Chile', 'CHL', ('Santiago', -70.67, -33.45), 20.0, 'Republic', 'Spanish-speaking successor state.', 'A', None),
    ('argentina', 'Argentina', 'ARG', ('Buenos Aires', -58.38, -34.60), 48.5, 'Federal republic',
     'Spanish-speaking successor state; grain exporter and Brazil\'s partner in the Southern Compact.', 'A', None),
    ('paraguay', 'Paraguay', 'PRY', ('Asunción', -57.58, -25.26), 7.9, 'Republic', 'Spanish- and Guaraní-speaking.', 'A', None),
    ('uruguay', 'Uruguay', 'URY', ('Montevideo', -56.16, -34.90), 3.4, 'Republic', 'Buffer republic of 1828 as in our world.', 'A', None)]:
    st(id_, nm, 'state', U([code]), cap, pop, gov, 'neutral', note, tag, trade=tr)
st('brazil', 'Brazil', 'great power', U(['BRA']), ('Brasília', -47.88, -15.79), 225.0,
   'Federal republic, Portuguese-speaking', 'partner',
   'Portuguese since 1500, free in 1822 (attested): the rising South Atlantic pole of grain and space launch, without '
   'nuclear weapons. Sells the League radar and interceptor drones and satellite rides from Alcântara, mediated the '
   '2032 Grijalva standoff; consultation clause, no automatic defence; Brazilian holidaymakers.', 'A', trade=9,
   cities=[('São Paulo', -46.63, -23.55, 23.0), ('Rio de Janeiro', -43.17, -22.91, 13.5),
           ('Alcântara (launch site)', -44.42, -2.40, 0.03), ('Belém', -48.49, -1.46, 2.4)])

# ================================================================== OLD WORLD (drift from 1546; see world_gazetteer.md s.1)
# Spliced into build_world_states.py. Every entry carries its reason: changed borders follow one of the League-world
# chains (Kusamil and the Dutch Atlantic; Darien; no Belgium; a stronger Dutch Asia; an Atlantic-only Columbia in the
# Pacific war) or a named contingency; unchanged borders say why they held.
GROWTH = {'Eastern Africa': 1.47, 'Middle Africa': 1.52, 'Western Africa': 1.47, 'Southern Africa': 1.17,
          'Northern Africa': 1.24, 'Western Asia': 1.20, 'Central Asia': 1.20, 'Southern Asia': 1.13,
          'South-Eastern Asia': 1.09, 'Eastern Asia': 0.97, 'Northern Europe': 1.03, 'Western Europe': 1.01,
          'Southern Europe': 0.97, 'Eastern Europe': 0.93, 'Australia and New Zealand': 1.15, 'Melanesia': 1.30,
          'Micronesia': 1.10, 'Polynesia': 1.08, 'Seven seas (open ocean)': 1.05, 'Caribbean': 1.03,
          'Northern America': 1.0, 'Central America': 1.0, 'South America': 1.08, 'Antarctica': 1.0}
POP_OVERRIDE = {'china': 1380.0, 'india': 1450.0, 'bengal': 291.0, 'pakistan': 270.0, 'nigeria': 290.0, 'korea': 77.0,
                'japan': 117.0, 'russia': 147.0, 'philippines': 128.0, 'indonesia': 325.0, 'north_borneo': 7.6,
                'new_guinea': 17.6, 'ethiopia': 155.0, 'egypt': 125.0, 'england': 64.5, 'scotland': 5.6,
                'netherlands': 26.5, 'france': 73.0, 'kanaky': 0.3, 'germany': 83.0, 'persia': 93.0}

GBR_SCOT = [f['properties']['adm1_code'] for f in json.load(open(os.path.join(D, 'ne_10m_admin_1_states_provinces.geojson')))
            ['features'] if f['properties']['adm0_a3'] == 'GBR' and f['properties']['geonunit'] == 'Scotland']
WALLONIA = ['BEL-2', 'BEL-3476', 'BEL-3477', 'BEL-3481', 'BEL-3482']
NBORNEO = ['MYS-1186', 'MYS-1187', 'MYS-4833']
PAPUA = ['IDN-558', 'IDN-1933']
WBENGAL = 'IND-3257'

OW = []


def ow(codes, id, name, cap, lon, lat, gov, note, rel='neutral', trade=None, tag='A', kind='state', cities=(),
       adm1=(), minus=()):
    OW.append(dict(codes=codes if isinstance(codes, list) else [codes], id=id, name=name, cap=(cap, lon, lat), gov=gov,
                   note=note, rel=rel, trade=trade, tag=tag, kind=kind, cities=list(cities), adm1=list(adm1),
                   minus=list(minus)))


# reasons for borders that held (no blanket rule: each region says why)
EU_OLD = 'An old kingdom or nation on its own language line, which the Atlantic drift did not move'
EAST = ('Eastern Europe\'s 20th century ran close to ours (the empires fell in a great war fought, as ours, over '
        'Europe, with Columbia on the Atlantic side), so its national states stand on their language lines')
BALK = 'The Ottoman retreat from the Balkans ran as ours (nothing in it depended on the Americas); a national state'
MIDE = ('The Ottoman empire fell after the great war as in ours and its Arab provinces became mandates; this one kept '
        'our mandate-era frame')
CENT = 'Russian Central Asia, then a Soviet republic; independent in 1991 as ours'
AFR = ('African borders were drawn in a scramble whose players differ from ours only where noted (no Belgium, a Dutch '
       'Cape, a French Gambia); this one kept its colonial-era frame')
CACAO = ' Its cacao (brought from São Tomé and Fernando Pó in the 1800s, attested) is the League\'s Atlantic rival.'
SISAL = ' Its sisal competes with League henequen cordage.'

# --- Europe: Atlantic changes (Dutch, Darien), the rest close to ours with reasons
ow(['GBR', 'JEY', 'GGY', 'IMN', 'BMU', 'FLK', 'SGS', 'SHN', 'IOT', 'PCN'], 'england', 'England', 'London', -0.12, 51.51,
   'Parliamentary monarchy (England, Wales and Northern Ireland)',
   'No Act of Union in 1707: Scotland stayed a separate kingdom (see Scotland), so the state is England, with Wales, '
   'Ulster and the Atlantic islands. London is half of the League\'s "Atlantic Europe" (shipping insurance, wing-sail '
   'finance, the Atlantic route\'s end) and still inside that bloc. Never held British Honduras or the Cape; holds '
   'Bermuda, the Falklands and the South Atlantic islands.', 'partner', 3.0, 'AD', minus=GBR_SCOT)
ow([], 'scotland', 'Scotland', 'Edinburgh', -3.19, 55.95, 'Parliamentary monarchy',
   'The Company of Scotland\'s Darien colony (1698) survived on supplies bought at the Kusamil free port, so Scotland '
   'was never bankrupted into the 1707 union; it kept its own crown after 1714 and its own state. North Sea oil, '
   'Atlantic shipping, a member of Atlantic Europe.', 'neutral', None, 'I', adm1=GBR_SCOT)
ow('IRL', 'ireland', 'Ireland', 'Dublin', -6.26, 53.35, 'Republic',
   'Free in 1922 as ours, partitioned as ours (Ulster stayed with the English crown); member of Atlantic Europe.', tag='A')
ow(['NLD', 'BEL', 'ABW', 'CUW', 'SXM'], 'netherlands', 'Netherlands', 'Amsterdam', 4.90, 52.37, 'Parliamentary monarchy',
   'The Dutch revolt took all the Dutch-speaking provinces: Spain\'s treasure fleets were bled at the Yucatán Channel by '
   'Sea Beggars watering at Kusamil, and Parma\'s reconquest of the 1580s stalled, so Flanders, Brabant and Antwerp '
   'stayed with the Republic (no Belgium was ever made). Amsterdam and Antwerp, the first friends of Kusamil, are the '
   'other half of Atlantic Europe; keeps Aruba, Curaçao and Sint Maarten.', 'partner', 4.0, 'I', minus=WALLONIA)
ow(['FRA', 'LUX', 'MCO', 'MAF', 'BLM', 'PYF', 'WLF', 'ATF'], 'france', 'France', 'Paris', 2.35, 48.86, 'Republic',
   'The Walloon south and Luxembourg, left to Spain when the Dutch took Flanders, fell to Louis XIV\'s wars (1667-84) and '
   'stayed French. Keeps Guiana, Guadeloupe, Martinique and Polynesia; Monaco absorbed in 1861; tied to Quebec by '
   'language; nuclear-armed; member of Atlantic Europe.', 'neutral', 1.5, 'I', adm1=WALLONIA)
ow('DEU', 'germany', 'Germany', 'Berlin', 13.40, 52.52, 'Federal republic',
   'Unified in 1871 and reunified in 1990 as ours: the German question was settled in Europe\'s wars, which ran close '
   'to ours. Machinery for the League\'s solar works and desalination plant; member of Atlantic Europe.', 'neutral', 1.0)
ow(['DNK', 'GRL', 'FRO'], 'denmark', 'Denmark', 'Copenhagen', 12.57, 55.68, 'Parliamentary monarchy',
   'Kept the Danish West Indies until the 1960s and never sold them to Columbia (they joined the Eastern Caribbean '
   'Federation); Greenland and the Faroes self-governing under its crown as ours. Member of Atlantic Europe.', tag='AD')
ow('ESP', 'spain', 'Spain', 'Madrid', -3.70, 40.42, 'Parliamentary monarchy',
   'Lost the Yucatán war (1527-47) and, with it, the southern Netherlands; kept New Spain, Peru and the Caribbean into '
   'the 1800s. Its home borders are the old Castilian-Aragonese ones. The League\'s old enemy, now a modest partner in '
   'Atlantic Europe; the Roman arch it brought in the 1540s is the one form the League never adopted.', 'neutral', 1.0, 'AD')
ow('PRT', 'portugal', 'Portugal', 'Lisbon', -9.14, 38.72, 'Republic',
   'Restored in 1640 as ours; Brazil\'s mother country; member of Atlantic Europe.', 'neutral', 0.5)
ow('ITA', 'italy', 'Italy', 'Rome', 12.50, 41.90, 'Republic',
   'Unified in 1861-70 as ours: the Risorgimento was a European affair. Member of Atlantic Europe.')
ow('SMR', 'san_marino', 'San Marino', 'San Marino', 12.45, 43.94, 'Republic', EU_OLD + ' (the oldest republic).')
ow('VAT', 'vatican', 'Vatican City', 'Vatican City', 12.45, 41.90, 'Elective monarchy (the Holy See)',
   'As ours (1929); the Church never entered the League (no missions, no cross in Maya religion).')
ow('AND', 'andorra', 'Andorra', 'Andorra la Vella', 1.52, 42.51, 'Co-principality', EU_OLD + ' (since 1278).')
ow('CHE', 'switzerland', 'Switzerland', 'Bern', 7.45, 46.95, 'Federal republic',
   'The confederation as ours (1291-1848). Associated with Atlantic Europe.')
ow('LIE', 'liechtenstein', 'Liechtenstein', 'Vaduz', 9.52, 47.14, 'Principality', EU_OLD + ' (since 1719).')
ow('AUT', 'austria', 'Austria', 'Vienna', 16.37, 48.21, 'Federal republic', EAST + '.')
ow('NOR', 'norway', 'Norway', 'Oslo', 10.75, 59.91, 'Parliamentary monarchy',
   'Free of Sweden in 1905 as ours; wing-sail and hull yards that trade designs with the League\'s composite-hull works; '
   'holds Svalbard.')
ow('SWE', 'sweden', 'Sweden', 'Stockholm', 18.07, 59.33, 'Parliamentary monarchy', EU_OLD + '; member of Atlantic Europe.')
ow(['FIN', 'ALD'], 'finland', 'Finland', 'Helsinki', 24.94, 60.17, 'Republic', EAST + '; member of Atlantic Europe.')
ow('ISL', 'iceland', 'Iceland', 'Reykjavík', -21.94, 64.15, 'Republic', 'Free of Denmark in 1944 as ours.')
for c, i, n, cap, lo, la in [('EST', 'estonia', 'Estonia', 'Tallinn', 24.75, 59.44),
                             ('LVA', 'latvia', 'Latvia', 'Riga', 24.11, 56.95),
                             ('LTU', 'lithuania', 'Lithuania', 'Vilnius', 25.28, 54.69),
                             ('POL', 'poland', 'Poland', 'Warsaw', 21.01, 52.23),
                             ('SVK', 'slovakia', 'Slovakia', 'Bratislava', 17.11, 48.15),
                             ('HUN', 'hungary', 'Hungary', 'Budapest', 19.04, 47.50)]:
    ow(c, i, n, cap, lo, la, 'Republic', EAST + '; member of Atlantic Europe.')
ow('CZE', 'czech_republic', 'Czech Republic', 'Prague', 14.42, 50.08, 'Republic', EAST + '; member of Atlantic Europe.',
   tag='AD')
for c, i, n, cap, lo, la, g in [('SVN', 'slovenia', 'Slovenia', 'Ljubljana', 14.51, 46.06, 'Republic'),
                                ('HRV', 'croatia', 'Croatia', 'Zagreb', 15.98, 45.81, 'Republic'),
                                ('BIH', 'bosnia', 'Bosnia and Herzegovina', 'Sarajevo', 18.41, 43.86, 'Federal republic'),
                                ('SRB', 'serbia', 'Serbia', 'Belgrade', 20.46, 44.82, 'Republic'),
                                ('MNE', 'montenegro', 'Montenegro', 'Podgorica', 19.26, 42.44, 'Republic'),
                                ('KOS', 'kosovo', 'Kosovo', 'Pristina', 21.17, 42.66, 'Republic'),
                                ('ALB', 'albania', 'Albania', 'Tirana', 19.82, 41.33, 'Republic'),
                                ('GRC', 'greece', 'Greece', 'Athens', 23.73, 37.98, 'Republic'),
                                ('BGR', 'bulgaria', 'Bulgaria', 'Sofia', 23.32, 42.70, 'Republic'),
                                ('ROU', 'romania', 'Romania', 'Bucharest', 26.10, 44.43, 'Republic'),
                                ('MDA', 'moldova', 'Moldova', 'Chișinău', 28.86, 47.01, 'Republic')]:
    ow(c, i, n, cap, lo, la, g, BALK + ('; member of Atlantic Europe.' if c in ('SVN', 'HRV', 'GRC', 'BGR', 'ROU') else '.'))
ow('MKD', 'macedonia', 'Macedonia', 'Skopje', 21.43, 42.00, 'Republic',
   BALK + '; never renamed (our 2019 Prespa compromise had no cause here).', tag='AD')
ow('UKR', 'ukraine', 'Ukraine', 'Kyiv', 30.52, 50.45, 'Republic', 'Free in 1991 as ours. ' + EAST + '.')
ow(['RUS', 'BLR'], 'russia', 'Russia', 'Moscow', 37.62, 55.75, 'Federal republic',
   'Left Russian America in 1867 (part of the Northern Nations). The 1999 union with Belarus was completed in 2008, a '
   'contingency of a less Atlantic-facing Minsk. Nuclear-armed, not one of the three poles; no presence in the '
   'Gulf-Caribbean basin.', 'neutral', 0.2, 'I')
ow('MLT', 'malta', 'Malta', 'Valletta', 14.51, 35.90, 'Republic', 'Free in 1964 as ours; member of Atlantic Europe.')
ow(['CYP', 'CYN'], 'cyprus', 'Cyprus', 'Nicosia', 33.36, 35.17, 'Federal republic',
   'One island state: the 1974 partition was a Cold War contingency that did not recur. Member of Atlantic Europe.', tag='I')
# --- Middle East and Central Asia
ow('TUR', 'turkey', 'Turkey', 'Ankara', 32.85, 39.93, 'Republic', 'The Anatolian core of the Ottoman state, as ours (1923).')
ow('GEO', 'georgia', 'Georgia', 'Tbilisi', 44.79, 41.72, 'Republic', 'An old kingdom on its own language line; free in 1991.')
ow('ARM', 'armenia', 'Armenia', 'Yerevan', 44.51, 40.18, 'Republic', 'An old nation; free in 1991.')
ow('AZE', 'azerbaijan', 'Azerbaijan', 'Baku', 49.87, 40.41, 'Republic', CENT.replace('Russian Central Asia', 'Russian '
   'Transcaucasia') + '.')
ow(['SYR', 'LBN', 'JOR'], 'syria', 'Syria', 'Damascus', 36.29, 33.51, 'Republic',
   'The 1920 Arab Kingdom of Syria\'s frame held on both flanks. France, holding the Walloon south and stretched in '
   'Europe, took a smaller Levant mandate and never carved out a Lebanese state; England, stretched by the Dutch '
   'Atlantic, never paid for an emirate for Abdullah at the 1921 Cairo conference, so Transjordan, which Faisal\'s '
   'government had run from Damascus in 1918-20, stayed Syrian. Amman is its southern city.', tag='I',
   cities=[('Amman', 35.93, 31.95, 3.0), ('Beirut', 35.50, 33.89, 2.6)])
ow('ISR', 'israel', 'Israel', 'Jerusalem', 35.21, 31.77, 'Parliamentary republic',
   'The Palestine mandate went to England as ours, because it flanked the Suez road to an India that England ruled '
   'in this world too; its 1947-49 partition and wars ran as ours. Contested.')
ow('PSX', 'palestine', 'Palestine', 'Ramallah (seat of administration)', 35.20, 31.90, 'Republic',
   'The Arab part of the same English mandate (see Israel), the West Bank and Gaza as one entry. With Transjordan '
   'inside Syria the West Bank was held from Damascus in 1949-67 instead of from Amman. Contested.', tag='AD')
ow('IRQ', 'iraq', 'Iraq', 'Baghdad', 44.36, 33.31, 'Federal republic',
   'The English mandate over the three Ottoman vilayets of Baghdad, Basra and Mosul, as ours: Basra oil and the Gulf '
   'road to India were English interests here too, and the 1926 Mosul award held. Its lines are Ottoman provincial '
   'ones, not American ones.')
ow('IRN', 'persia', 'Persia', 'Tehran', 51.39, 35.69, 'Republic',
   'One of the great old states that persist; the 1935 request that foreigners say "Iran" was never made, so the world '
   'calls it Persia.', tag='AD')
ow('KWT', 'kuwait', 'Kuwait', 'Kuwait City', 47.98, 29.37, 'Emirate', 'Mubarak\'s 1899 bond with England, signed to keep the Baghdad railway\'s terminus out of the Gulf, held it '
   'apart from Basra as ours: England\'s India road ran through the Gulf in this world too.')
ow('SAU', 'saudi_arabia', 'Saudi Arabia', 'Riyadh', 46.72, 24.71, 'Absolute monarchy',
   'Unified by the Saudi house (1932) as ours. A desalination peer: the League\'s Chicxulub engineers trained on Gulf '
   'plants and now export the heat-recovery design.')
ow('BHR', 'bahrain', 'Bahrain', 'Manama', 50.59, 26.23, 'Monarchy', 'An island emirate under English protection, as ours.')
ow('QAT', 'qatar', 'Qatar', 'Doha', 51.53, 25.29, 'Emirate', 'Stayed apart from its neighbours in 1971 as ours.')
ow(['OMN', 'ARE'], 'trucial_oman', 'Trucial Oman', 'Muscat', 58.41, 23.59, 'Federal sultanate',
   'When England left the Gulf in 1971 the Trucial sheikhdoms federated with Muscat and Oman (an option discussed in '
   'our 1968-71 talks) instead of forming a separate union. Buyer of League hydrology kit.', tag='I')
ow('YEM', 'yemen', 'Yemen', "Sana'a", 44.21, 15.35, 'Republic',
   'Aden was England\'s India-road coaling port (1839-1967) as ours, which split the south from the imamate; the two '
   'Yemens unified in 1990 as ours.')
for c, i, n, cap, lo, la in [('KAZ', 'kazakhstan', 'Kazakhstan', 'Astana', 71.45, 51.17),
                             ('UZB', 'uzbekistan', 'Uzbekistan', 'Tashkent', 69.24, 41.30),
                             ('TKM', 'turkmenistan', 'Turkmenistan', 'Ashgabat', 58.38, 37.95),
                             ('KGZ', 'kyrgyzstan', 'Kyrgyzstan', 'Bishkek', 74.59, 42.87),
                             ('TJK', 'tajikistan', 'Tajikistan', 'Dushanbe', 68.78, 38.56)]:
    ow(c, i, n, cap, lo, la, 'Republic', CENT + '.')
ow('AFG', 'afghanistan', 'Afghanistan', 'Kabul', 69.17, 34.53, 'Republic',
   'The buffer between the Russian and English empires, drawn by them as ours (1893).')
# --- South Asia
ow(['IND', 'KAS'], 'india', 'India', 'New Delhi', 77.21, 28.61, 'Federal republic',
   'Free in 1947, but without Bengal (see Bengal); holds Kashmir and the Siachen line. Cotton and generic medicine '
   'supplier; nuclear-armed.', 'neutral', 0.4, 'AD', minus=[WBENGAL])
ow('BGD', 'bengal', 'Bengal', 'Calcutta', 88.36, 22.57, 'Federal republic',
   'The 1947 United Bengal plan (attested proposal) carried: the Pacific war was fought through Burma and Bengal by '
   'England and China, and the province\'s leaders came out of it with the leverage to refuse partition. One Bengali '
   'state from Darjeeling to Chittagong.', tag='I', adm1=[WBENGAL])
ow('PAK', 'pakistan', 'Pakistan', 'Islamabad', 73.05, 33.68, 'Federal republic',
   'The Muslim-majority west of the Raj, free in 1947; without East Bengal it was never a two-winged state.', tag='AD')
ow('NPL', 'nepal', 'Nepal', 'Kathmandu', 85.32, 27.72, 'Federal republic', 'A Himalayan kingdom never colonised.')
ow('BTN', 'bhutan', 'Bhutan', 'Thimphu', 89.64, 27.47, 'Constitutional monarchy', 'A Himalayan kingdom never colonised.')
ow('LKA', 'ceylon', 'Ceylon', 'Colombo', 79.86, 6.93, 'Republic',
   'Dutch until 1948: the stronger Dutch Asia of this universe kept the island through the Napoleonic wars (no 1796 '
   'English seizure), and the name Ceylon was never changed.', tag='I')
ow('MDV', 'maldives', 'Maldives', 'Malé', 73.51, 4.18, 'Republic', 'A sultanate under Ceylon\'s protection, free in 1965.',
   tag='AD')
# --- East and South-East Asia (the Pacific drift and the Dutch East)
ow(['CHN', 'HKG', 'MAC', 'TWN'], 'china', 'China', 'Beijing', 116.40, 39.90, 'One-party republic',
   'The Pacific and manufacturing pole, nuclear-armed. Holds Taiwan since 1950: no Columbian Pacific fleet stood in the '
   'strait. Canton\'s trading houses sit in the Kusamil free port; desalination membranes, capped at a quarter by the '
   'three-hands rule.', 'partner', 15, 'AD',
   cities=[('Canton', 113.26, 23.13, 19.0), ('Shanghai', 121.47, 31.23, 30.0), ('Taipei', 121.56, 25.03, 7.5)])
ow('MNG', 'mongolia', 'Mongolia', 'Ulaanbaatar', 106.91, 47.92, 'Republic', 'Outer Mongolia, free of China in 1921 as ours.')
ow(['KOR', 'PRK'], 'korea', 'Korea', 'Seoul', 126.98, 37.57, 'Republic',
   'One Korea since 1948: Japan\'s surrender on the mainland was taken by China and Russia and no Columbian army landed, '
   'so no partition line was drawn. Membrane and electronics supplier inside the three-hands cap.', 'neutral', 0.8, 'I',
   cities=[('Pyongyang', 125.75, 39.02, 3.4), ('Busan', 129.08, 35.18, 3.3)])
ow('JPN', 'japan', 'Japan', 'Tokyo', 139.69, 35.69, 'Parliamentary monarchy',
   'One of the great old states that persist: home islands and Okinawa, never occupied by Columbia. The second hand '
   'for desalination membranes.', 'neutral', 1.0, 'AD')
ow('PHL', 'philippines', 'Philippines', 'Manila', 120.98, 14.60, 'Republic',
   'The 1898 republic survived: no Columbian war with Spain, so no Columbian colony. Manila galleon kin of Mexico; on '
   'the Pacific route to Canton.', 'neutral', None, 'I')
ow('VNM', 'vietnam', 'Vietnam', 'Hanoi', 105.85, 21.03, 'One-party republic',
   'Unified in 1954 after the French war: no Columbian war followed, so no divided Vietnam.', tag='AD')
ow('LAO', 'laos', 'Laos', 'Vientiane', 102.63, 17.98, 'One-party republic', 'The Lao kingdom\'s frame, as ours.')
ow('KHM', 'cambodia', 'Cambodia', 'Phnom Penh', 104.92, 11.56, 'Constitutional monarchy', 'The Khmer kingdom\'s frame, as ours.')
ow('THA', 'thailand', 'Thailand', 'Bangkok', 100.50, 13.76, 'Constitutional monarchy', 'Never colonised, as ours.')
ow('MMR', 'burma', 'Burma', 'Rangoon', 96.16, 16.80, 'Republic',
   'The battlefield of the mainland Pacific war; free in 1948 and never renamed (our 1989 renaming had no cause here).',
   tag='AD')
ow(['IDN', 'MYS', 'SGP'], 'indonesia', 'Indonesia', 'Jakarta', 106.85, -6.21, 'Federal republic',
   'The Dutch kept Malacca and stopped Raffles at Singapore (1819) because no 1824 swap with a weaker England was needed; '
   'the Dutch East from Sumatra to the Malay peninsula became one federal republic in 1949 ("Indonesia Raya", an '
   'attested idea). Without western New Guinea (see New Guinea) and northern Borneo (see North Borneo).', tag='I',
   minus=NBORNEO + PAPUA, cities=[('Kuala Lumpur', 101.69, 3.14, 9.5), ('Singapore', 103.82, 1.35, 6.3)])
ow(['BRN'], 'north_borneo', 'North Borneo', 'Bandar Seri Begawan', 114.94, 4.89, 'Federal sultanate',
   'Sarawak, Sabah and Brunei, the English half of Borneo, federated under the Brunei sultan in 1963 (the attested '
   'North Kalimantan plan) instead of joining Malaysia, which never formed.', tag='I', adm1=NBORNEO)
ow('TLS', 'timor_leste', 'Timor-Leste', 'Dili', 125.57, -8.56, 'Republic', 'Portuguese Timor, free in 1975 and never '
   'occupied (Indonesia\'s federation did not claim it).', tag='AD')
# --- Oceania
ow(['AUS', 'IOA', 'HMD', 'NFK', 'ATC'], 'australia', 'Australia', 'Canberra', 149.13, -35.28, 'Federal parliamentary monarchy',
   'English convict colonies after 1788 (the American colonies were lost as ours); federated in 1901.')
ow(['NZL', 'COK', 'NIU'], 'new_zealand', 'New Zealand', 'Wellington', 174.78, -41.29, 'Parliamentary monarchy',
   'English since 1840, as ours.')
ow(['PNG'], 'new_guinea', 'New Guinea', 'Port Moresby', 147.18, -9.44, 'Federal republic',
   'The whole island: without Columbian pressure the Dutch kept western New Guinea in 1962 and decolonised it with '
   'Australian Papua in 1975 as one Papuan federation.', tag='I', adm1=PAPUA)
ow('SLB', 'solomon_islands', 'Solomon Islands', 'Honiara', 159.95, -9.43, 'Parliamentary monarchy', 'English, free in 1978.')
ow('VUT', 'vanuatu', 'Vanuatu', 'Port Vila', 168.32, -17.73, 'Republic', 'Anglo-French, free in 1980.')
ow('NCL', 'kanaky', 'Kanaky', 'Nouméa', 166.46, -22.27, 'Republic',
   'New Caledonia went free after the 1980s Kanak uprising (a contingency that ran the other way here).', tag='I')
ow('FJI', 'fiji', 'Fiji', 'Suva', 178.44, -18.14, 'Republic', 'English, free in 1970.')
ow(['FSM', 'GUM', 'MNP'], 'micronesia', 'Federated States of Micronesia', 'Palikir', 158.16, 6.92, 'Federal republic',
   'With Guam and the Marianas: Spain sold all its Micronesian islands to Germany in 1899 (no Columbian war took Guam), '
   'Japan took them in 1914, and they federated on independence.', tag='I')
ow('PLW', 'palau', 'Palau', 'Ngerulmud', 134.62, 7.50, 'Republic', 'A Japanese mandate, free on its own.')
ow('MHL', 'marshall_islands', 'Marshall Islands', 'Majuro', 171.38, 7.09, 'Republic', 'A Japanese mandate, free on its own.')
ow('NRU', 'nauru', 'Nauru', 'Yaren', 166.92, -0.55, 'Republic', 'As ours.')
ow('KIR', 'kiribati', 'Kiribati', 'South Tarawa', 172.98, 1.33, 'Republic', 'The English Gilberts, free in 1979.')
ow('TUV', 'tuvalu', 'Tuvalu', 'Funafuti', 179.19, -8.52, 'Parliamentary monarchy', 'The English Ellice Islands.')
ow(['WSM', 'ASM'], 'samoa', 'Samoa', 'Apia', -171.76, -13.83, 'Parliamentary republic',
   'All the Samoan islands: Columbia never claimed Tutuila.', tag='I')
ow('TON', 'tonga', 'Tonga', "Nukuʻalofa", -175.20, -21.14, 'Constitutional monarchy', 'A Polynesian kingdom never colonised.')
# --- Africa
AFRICA_IDS = []
# Upper Volta's 1932 partition stands (ruling 1 Nov 2026): provinces of our Burkina Faso by the cercles of 1932
UPPER_VOLTA = {
    'ivory_coast': ['BFA-2815', 'BFA-2816', 'BFA-2813', 'BFA-2814', 'BFA-2828', 'BFA-2812', 'BFA-2819', 'BFA-2820',
                    'BFA-2821', 'BFA-2825', 'BFA-2811', 'BFA-2824', 'BFA-2826', 'BFA-2829', 'BFA-2827', 'BFA-2799',
                    'BFA-2800', 'BFA-2834', 'BFA-2836', 'BFA-2835', 'BFA-2837', 'BFA-5989', 'BFA-2833', 'BFA-2832',
                    'BFA-2830', 'BFA-2831'],          # Ouagadougou, Koudougou, Kaya, Tenkodogo, Bobo-Dioulasso, Gaoua
    'mali': ['BFA-2823', 'BFA-2822', 'BFA-2818', 'BFA-2817', 'BFA-2804', 'BFA-2802', 'BFA-2801', 'BFA-2803',
             'BFA-2807', 'BFA-2808'],                 # Ouahigouya, Dedougou
    'niger': ['BFA-2184', 'BFA-2878', 'BFA-2183', 'BFA-2874', 'BFA-2875', 'BFA-2876', 'BFA-2877', 'BFA-2805',
              'BFA-2806'],                            # Fada N'Gourma, Dori
}
# entries whose note gives its own reason (West and Central Africa, 1 Nov 2026) instead of the AFR line
OWN_REASON = {'nigeria', 'benin', 'mali', 'niger', 'ivory_coast', 'sierra_leone', 'guinea', 'guinea_bissau', 'mauritania',
              'cameroon', 'car', 'chad', 'gabon'}
# our Burkina Faso's people by receiver (provincial census shares, 2019)
UPPER_VOLTA_SHARE = {'ivory_coast': 0.66, 'mali': 0.18, 'niger': 0.16}


def af(codes, i, n, cap, lo, la, g, note, tag='A', **kw):
    ow(codes, i, n, cap, lo, la, g, note, tag=tag, **kw)
    AFRICA_IDS.append(i)


af(['MAR', 'SAH'], 'morocco', 'Morocco', 'Rabat', -6.84, 34.02, 'Constitutional monarchy',
   'An old sultanate; holds the former Spanish Sahara, as ours de facto.')
for c, i, n, cap, lo, la in [('DZA', 'algeria', 'Algeria', 'Algiers', 3.06, 36.75),
                             ('TUN', 'tunisia', 'Tunisia', 'Tunis', 10.18, 36.81),
                             ('LBY', 'libya', 'Libya', 'Tripoli', 13.19, 32.89)]:
    af(c, i, n, cap, lo, la, 'Republic', AFR + '.')
af('EGY', 'egypt', 'Egypt', 'Cairo', 31.24, 30.04, 'Republic',
   'One of the great old states that persist. The Nile water diplomats are the League\'s closest peers in shared-water law.')
af(['SDN', 'SDS'], 'sudan', 'Sudan', 'Khartoum', 32.53, 15.50, 'Federal republic',
   'The Anglo-Egyptian Sudan, free in 1956 and still whole: the southern war ended in the 1972 federal settlement, which '
   'held (contingency).', tag='AD')
af('ETH', 'ethiopia', 'Ethiopia', 'Addis Ababa', 38.75, 9.03, 'Federal republic',
   'One of the great old states that persist: never colonised, like the League, and a sympathetic voice in the African '
   'Union.')
af('ERI', 'eritrea', 'Eritrea', 'Asmara', 38.93, 15.32, 'Republic', 'The Italian colony, free of Ethiopia in 1993 as ours.')
af('DJI', 'djibouti', 'Djibouti', 'Djibouti', 43.15, 11.59, 'Republic', 'French Somaliland, as ours.')
af(['SOM', 'SOL'], 'somalia', 'Somalia', 'Mogadishu', 45.32, 2.05, 'Federal republic',
   'English and Italian Somaliland joined in 1960 as ours and the union held.', tag='AD')
af('KEN', 'kenya', 'Kenya', 'Nairobi', 36.82, -1.29, 'Republic', 'English East Africa, as ours.' + SISAL)
af('UGA', 'uganda', 'Uganda', 'Kampala', 32.58, 0.35, 'Republic', 'The English protectorate built on Buganda.')
af(['TZA', 'RWA', 'BDI'], 'tanzania', 'Tanzania', 'Dodoma', 35.74, -6.16, 'Federal republic',
   'With no Belgium to take them in 1916-22, Ruanda and Urundi stayed with German East Africa under the English mandate '
   '(England wanted them for its Cape-to-Cairo line, attested) and became federal states of Tanzania.' + SISAL, tag='I')
for c, i, n, cap, lo, la, g, x in [
        ('MOZ', 'mozambique', 'Mozambique', 'Maputo', 32.57, -25.97, 'Republic', ' Portuguese until 1975.'),
        ('MWI', 'malawi', 'Malawi', 'Lilongwe', 33.79, -13.96, 'Republic', ''),
        ('ZMB', 'zambia', 'Zambia', 'Lusaka', 28.32, -15.39, 'Republic', ''),
        ('ZWE', 'zimbabwe', 'Zimbabwe', 'Harare', 31.05, -17.83, 'Republic', ''),
        ('MDG', 'madagascar', 'Madagascar', 'Antananarivo', 47.52, -18.88, 'Republic', ' An island kingdom, then French.'),
        ('COM', 'comoros', 'Comoros', 'Moroni', 43.26, -11.70, 'Federal republic', ''),
        ('MUS', 'mauritius', 'Mauritius', 'Port Louis', 57.50, -20.16, 'Republic', ''),
        ('SYC', 'seychelles', 'Seychelles', 'Victoria', 55.45, -4.62, 'Republic', ''),
        ('NAM', 'namibia', 'Namibia', 'Windhoek', 17.08, -22.56, 'Republic', ' German until 1915, then a League of '
         'Nations mandate held by England, free in 1966.'),
        ('BWA', 'botswana', 'Botswana', 'Gaborone', 25.91, -24.65, 'Republic', ' The English protectorate of 1885 '
         'against the Boer republics.'),
        ('AGO', 'angola', 'Angola', 'Luanda', 13.23, -8.84, 'Republic', ' Portuguese-speaking partner of Brazil.'),
        ('GAB', 'gabon', 'Gabon', 'Libreville', 9.45, 0.39, 'Republic', ' French Gabon (Libreville, 1849); it kept '
         'its frame in 1960 when French Equatorial Africa split.'),
        ('GNQ', 'equatorial_guinea', 'Equatorial Guinea', 'Malabo', 8.78, 3.75, 'Republic', CACAO),
        ('STP', 'sao_tome', 'São Tomé and Príncipe', 'São Tomé', 6.73, 0.34, 'Republic', CACAO),
        ('CMR', 'cameroon', 'Cameroon', 'Yaoundé', 11.50, 3.85, 'Republic', ' German Kamerun, French after the great '
         'war except an English strip whose south rejoined in 1961, as ours.' + CACAO),
        ('CAF', 'car', 'Central African Republic', 'Bangui', 18.56, 4.36, 'Republic', ' Ubangi-Shari; with the Congo '
         'French on both banks the Ubangi was an internal French line, and the colony kept its frame in 1960.'),
        ('TCD', 'chad', 'Chad', "N'Djamena", 15.04, 12.13, 'Republic', ' French Chad, where French West and '
         'Equatorial Africa met after Rabih\'s defeat (1900), as ours.'),
        ('NGA', 'nigeria', 'Nigeria', 'Abuja', 7.49, 9.06, 'Federal republic', ' England joined Lagos, the Niger '
         'delta and the conquered Sokoto caliphate in 1914 as ours; the 1898 line with France and the 1961 Cameroons '
         'plebiscites ran as ours.' + CACAO),
        ('NER', 'niger', 'Niger', 'Niamey', 2.11, 13.51, 'Republic', ' French Niger, with the Gourma (Fada '
         'N\'Gourma) and the Dori country of the old Upper Volta (see Ivory Coast); its desert lines are French internal '
         'ones.'),
        ('BEN', 'benin', 'Benin', 'Porto-Novo', 2.63, 6.50, 'Republic', ' Dahomey, conquered by France in 1892-94 as '
         'ours; its narrow strip was fixed between German Togo and English Lagos, and with all Togoland English (see '
         'Ghana) its western neighbour is Ghana.'),
        ('CIV', 'ivory_coast', 'Ivory Coast', 'Yamoussoukro', -5.28, 6.83, 'Republic', ' France, stretched in Europe '
         'by its Walloon provinces and saving on its African administration, dissolved Upper Volta in 1932 as ours but '
         'never restored it (our 1947 restoration answered the Mossi chiefs\' petition, which here failed): the Mossi '
         'plateau and the Bobo country stayed in the Ivory Coast, the Yatenga and the Mouhoun went to French Sudan (Mali), '
         'the Gourma and Dori to Niger. Ouagadougou is its second city, joined to Abidjan by the old railway.' + CACAO +
         ' The largest grower.'),
        ('MLI', 'mali', 'Mali', 'Bamako', -8.00, 12.64, 'Republic', ' French Sudan, with the Yatenga and the Mouhoun '
         'country of the old Upper Volta (see Ivory Coast); its 1959 federation with Senegambia broke in 1960 as ours.'),
        ('LBR', 'liberia', 'Liberia', 'Monrovia', -10.80, 6.30, 'Republic', ' Founded 1822 by freed people from '
         'Columbia, as ours.'),
        ('SLE', 'sierra_leone', 'Sierra Leone', 'Freetown', -13.23, 8.48, 'Republic', ' Freetown (1787), the English '
         'anti-slavery naval base, and its 1896 protectorate, as ours: England kept its West African station even when '
         'stretched elsewhere.'),
        ('GIN', 'guinea', 'Guinea', 'Conakry', -13.68, 9.51, 'Republic', ' French Guinea, drawn against Portuguese '
         'Guinea (1886) and Sierra Leone (1889-95) by conventions the Atlantic drift did not touch; it voted alone for '
         'independence in 1958 as ours.'),
        ('GNB', 'guinea_bissau', 'Guinea-Bissau', 'Bissau', -15.60, 11.86, 'Republic', ' Portuguese Guinea, the '
         'Cacheu and Bissau trading coast of the 1500s; Portugal, restored in 1640 as ours, kept it, and the 1886 '
         'convention with France fixed its lines.'),
        ('MRT', 'mauritania', 'Mauritania', 'Nouakchott', -15.98, 18.08, 'Republic', ' The Moorish emirates, joined '
         'to French West Africa from Saint-Louis in 1903-20 as ours; France drew its Saharan lines inside its own empire '
         'and they held in 1960.'),
        ('CPV', 'cape_verde', 'Cape Verde', 'Praia', -23.51, 14.93, 'Republic', ' Portuguese islands.')]:
    af(c, i, n, cap, lo, la, g, x.strip() if i in OWN_REASON else AFR + '.' + x, adm1=UPPER_VOLTA.get(i, []),
       tag='AD' if i in UPPER_VOLTA else 'A')
af(['ZAF', 'LSO', 'SWZ'], 'south_africa', 'South Africa (Zuid-Afrika)', 'Cape Town', 18.42, -33.92, 'Federal republic',
   'The Cape stayed Dutch through the Napoleonic wars (the Republic did not fall to France as our Batavian Republic '
   'did), so there was no English Cape, no protectorate over Basutoland or Swaziland, and the Dutch-speaking Cape and '
   'Boer republics absorbed both; a federal republic since 1934, with majority rule since 1990 as ours.', tag='I')
af(['COD', 'COG'], 'congo', 'Congo', 'Brazzaville', 15.24, -4.27, 'Republic',
   'With no Belgian king there was no Congo Free State: France took the basin on both banks after Brazza (1880s) and '
   'decolonised it whole in 1960, capital Brazzaville, Kinshasa the largest city.', tag='I',
   cities=[('Kinshasa', 15.27, -4.32, 22.0)])
af(['GHA', 'TGO'], 'ghana', 'Ghana', 'Accra', -0.19, 5.60, 'Republic',
   'The Dutch held the Gold Coast forts until 1872 as ours; after the great war all of German Togoland went with the '
   'Gold Coast, uniting the Ewe, and Ghana took Togo in 1957.' + CACAO, tag='AD')
af(['SEN', 'GMB'], 'senegambia', 'Senegambia', 'Dakar', -17.44, 14.69, 'Republic',
   'England, stretched by the stronger Dutch Atlantic, traded the Gambia to France in 1876 (an exchange discussed in '
   'our 1866-76 talks), so Senegal and the Gambia were decolonised as one state.', tag='I')
# the old Upper Volta's cities (ruling 1 Nov 2026)
for o in OW:
    if o['id'] == 'ivory_coast':
        o['cities'] = [('Abidjan', -4.03, 5.32, 8.0), ('Ouagadougou', -1.53, 12.37, 4.5), ('Bobo-Dioulasso', -4.29, 11.18, 1.5)]
# --- Antarctica
OW.append(dict(codes=['ATA'], id='antarctica', name='Antarctica (Antarctic Treaty Area)', cap=None, gov='Treaty area, no '
               'sovereign', note='Stateless region under a treaty (1959) as ours; research stations only.', rel='neutral',
               trade=None, tag='A', kind='stateless region', cities=[], adm1=[], minus=[]))

for o in OW:
    pop = 0.0
    for c in o['codes']:
        p = adm0[c]
        pop += float(p['POP_EST']) / 1e6 * GROWTH.get(p['SUBREGION'], 1.0)
    if o['id'] in UPPER_VOLTA_SHARE:
        p = adm0['BFA']
        pop += float(p['POP_EST']) / 1e6 * GROWTH.get(p['SUBREGION'], 1.0) * UPPER_VOLTA_SHARE[o['id']]
    if o['id'] in POP_OVERRIDE:
        pop = POP_OVERRIDE[o['id']]
    pop = round(pop, 4) if pop < 0.1 else round(pop, 2) if pop < 10 else round(pop, 1)
    st(o['id'], o['name'], o['kind'], U(o['codes'], o['adm1'], o['minus']), o['cap'] if o['cap'] else None, pop,
       o['gov'], o['rel'], o['note'], o['tag'], trade=o['trade'], cities=o['cities'])

# ------------------------------------------------------------------ alliances
ATL_EUROPE = ['england', 'scotland', 'ireland', 'netherlands', 'france', 'germany', 'denmark', 'spain', 'portugal',
              'italy', 'sweden', 'finland', 'estonia', 'latvia', 'lithuania', 'poland', 'czech_republic', 'slovakia',
              'hungary', 'slovenia', 'croatia', 'greece', 'bulgaria', 'romania', 'malta', 'cyprus']
ALLIANCES = [
    dict(id='treaty_of_kusamil', name='Treaty of Kusamil (1971)', kind='treaty',
         members=['maya_league', 'cuba', 'haiti', 'dominican_republic', 'jamaica', 'puerto_rico', 'bahamas',
                  'eastern_caribbean_federation'],
         note='Caribbean nuclear-free zone, coast guard mutual aid, search and rescue, free passage for hurricane relief; '
              'consultation within seven days of an attack, aid voluntary and civil first. Signed at Kusamil.', tag='I'),
    dict(id='grijalva_accord', name='Grijalva Accord (1853)', kind='treaty', members=['maya_league', 'mexico'],
         note='Fixes the Grijalva and the Chiapas highland foot as the border; 20 km demilitarised strips (since 1911); '
              'joint water commission; any dam-release cut over three days is a consultation event.', tag='I'),
    dict(id='amity_and_grain_treaty', name='Amity and Grain Treaty (1888)', kind='treaty',
         members=['maya_league', 'columbia'],
         note='Maize through Kusamil; freedom of the sea; Columbian navy visits capped at three ships for 14 days.', tag='I'),
    dict(id='league_brazil_consultation', name='League-Brazil consultation accord', kind='treaty',
         members=['maya_league', 'brazil'], note='Consultation clause, no automatic defence; launches, radar, drones.',
         tag='I'),
    dict(id='atlantic_europe', name='Atlantic Europe (the trading bloc of Amsterdam and London)', kind='trade',
         members=ATL_EUROPE, note='The League\'s name for the European union of this world: Amsterdam (with Antwerp) '
                                  'and London its old pair, England and Scotland both inside; Norway, Iceland and '
                                  'Switzerland associated. 11 % of League trade.', tag='AD'),
    dict(id='atlantic_pact', name='Atlantic Pact', kind='defence',
         members=['columbia', 'upper_canada', 'quebec', 'england', 'scotland', 'france', 'netherlands', 'germany',
                  'denmark', 'norway', 'iceland', 'portugal', 'spain', 'italy', 'poland', 'czech_republic', 'estonia',
                  'latvia', 'lithuania'],
         note='Columbia\'s North Atlantic defence pact (the pole is Atlantic, not Pacific). The League stays out.', tag='I'),
    dict(id='southern_compact', name='Southern Compact', kind='trade',
         members=['brazil', 'argentina', 'uruguay', 'paraguay', 'bolivia'],
         note='Brazil\'s South Atlantic grain and customs union (our Mercosur root).', tag='AD'),
    dict(id='asean', name='South-East Asian Association', kind='treaty',
         members=['philippines', 'vietnam', 'laos', 'cambodia', 'thailand', 'burma', 'indonesia', 'north_borneo',
                  'timor_leste'], note='Regional association (our ASEAN root) with this world\'s members.', tag='AD'),
    dict(id='african_union', name='African Union', kind='treaty', members=AFRICA_IDS,
         note='Continental union (our 2002 root) of this world\'s African states.', tag='AD'),
]

by_id = {s['id']: s for s in STATES}
for a in ALLIANCES:
    for m in a['members']:
        by_id[m]['alliances'].append(a['id'])

# ------------------------------------------------------------------ trade routes ([lon, lat])
ATL = [(-86.92, 20.42), (-86.55, 21.0), (-86.1, 21.8), (-85.3, 23.2), (-83.6, 24.1), (-81.5, 24.35), (-80.4, 24.6),
       (-79.75, 26.5), (-78.6, 30.5), (-73.5, 35.0), (-58.0, 41.0), (-38.0, 46.0), (-15.0, 49.0), (-6.8, 49.6),
       (-3.5, 50.1), (0.0, 50.6), (1.6, 51.1), (1.15, 51.45), (0.55, 51.5)]
AMS = [(1.6, 51.1), (2.8, 51.7), (4.2, 52.3), (4.58, 52.47)]
PAC = [(-92.5, 13.75), (-96, 13.6), (-110, 13.2), (-135, 13.0), (-160, 14.0), (170, 16.0), (145, 18.3), (126, 19.9),
       (121.4, 20.55), (117.0, 21.5), (114.1, 22.15), (113.65, 22.5)]
R = lambda pts: [[round(x, 3), round(y, 3)] for x, y in pts]
TRADE = [
    dict(id='atlantic_route', name='Caribbean and Atlantic trade (Kusamil - London)', from_name='Kusamil free port',
         **{'from': [-86.95, 20.51], 'to': [-0.12, 51.51]}, via=R(ATL[1:]),
         goods=['cacao', 'henequen cordage', 'Melipona honey', 'salt', 'machinery', 'medicine', 'shipping finance'],
         volume='medium', tag='AD (canon map route)'),
    dict(id='amsterdam_branch', name='Atlantic branch to Amsterdam', **{'from': [1.6, 51.1], 'to': [4.90, 52.37]},
         via=R(AMS[1:]), goods=['cacao', 'cordage', 'water engineering', 'wing-sail finance'], volume='medium',
         tag='AD (canon map route)'),
    dict(id='pacific_route', name='Pacific trade (Iztapa - Canton)', from_name="Iztapa, Pacific port of Iximche'",
         **{'from': [-90.82, 13.93], 'to': [113.26, 23.13]}, via=R(PAC),
         goods=['desalination membranes', 'electronics', 'cacao', 'honey', 'cotton cloth'], volume='medium',
         tag='AD (canon map route)'),
    dict(id='grain_route', name='Grain route (New Orleans - Kusamil)', **{'from': [-90.07, 29.95], 'to': [-86.95, 20.51]},
         via=R([(-89.4, 28.8), (-88.0, 26.5), (-86.8, 23.4), (-86.6, 21.6)]),
         goods=['maize (drought imports)', 'wheat', 'cacao (return)', 'salt (return)'], volume='high', tag='I'),
    dict(id='grijalva_overland', name="Sacbe trunk to the Grijalva bridge and Mexico",
         **{'from': [-89.6237, 20.9671], 'to': [-99.13, 19.43]},
         via=R([(-90.53, 19.85), (-90.72, 19.35), (-91.8, 18.62), (-92.6, 18.2), (-92.93, 17.99), (-94.43, 18.14),
                (-96.13, 19.17), (-98.21, 19.04)]),
         goods=['maize', 'machinery', 'cement', 'salt (return)', 'gas (return)', 'cordage (return)', 'cacao (return)'],
         volume='high', tag='AD (canon routes: sacbe trunk to the Grijalva)'),
    dict(id='gulf_coaster', name='Gulf coaster route (Veracruz - Campeche - Chicxulub)',
         **{'from': [-96.13, 19.17], 'to': [-89.60, 21.30]}, via=R([(-94.5, 19.6), (-92.5, 19.8), (-90.8, 20.2), (-90.4, 21.0)]),
         goods=['grain', 'steel', 'salt (return)', 'henequen cordage (return)'], volume='medium', tag='I'),
    dict(id='brazil_route', name='South Atlantic route (Kusamil - Alcântara - Santos)',
         **{'from': [-86.95, 20.51], 'to': [-46.33, -23.96]},
         via=R([(-84.5, 18.5), (-75.0, 16.0), (-63.0, 14.0), (-58.0, 10.0), (-50.0, 3.0), (-44.4, -2.0), (-35.0, -5.5),
                (-36.5, -12.5), (-39.0, -18.5), (-43.2, -23.2)]),
         goods=['radar', 'interceptor drones', 'satellite launches', 'soy and maize', 'cacao (return)',
                'civil-defence kit (return)', 'holidaymakers'], volume='medium', tag='I'),
    dict(id='caribbean_route', name='Caribbean island route (Kusamil - Havana - Kingston - Santo Domingo - San Juan)',
         **{'from': [-86.95, 20.51], 'to': [-66.11, 18.47]},
         via=R([(-84.97, 21.86), (-82.37, 23.11), (-80.0, 21.0), (-76.79, 18.0), (-72.34, 18.54), (-69.93, 18.49)]),
         goods=['salt', 'cloth', 'cordage', 'sugar', 'labour', 'hurricane relief'], volume='medium', tag='AD'),
    dict(id='isthmian_coach_road', name='Highland coach road to the Isthmian Union',
         **{'from': [-90.99, 14.74], 'to': [-87.21, 14.07]}, via=R([(-89.53, 14.80), (-89.15, 14.84), (-88.03, 14.45)]),
         goods=['coffee', 'cardamom', 'textiles', 'migrant labour'], volume='low', tag='I'),
    dict(id='st_lawrence_route', name='Northern route to Quebec and Upper Canada',
         **{'from': [-86.95, 20.51], 'to': [-73.57, 45.50]},
         via=R([(-83.6, 24.1), (-80.4, 24.6), (-79.75, 26.5), (-75.0, 35.5), (-66.0, 42.0), (-62.0, 45.0),
                (-60.0, 47.0), (-64.5, 49.2), (-69.5, 48.0), (-71.2, 46.8)]),
         goods=['cacao', 'honey', 'timber (return)', 'potash (return)'], volume='low', tag='I'),
]

FLASH = [
    dict(name='Grijalva bridge', lon=-92.92, lat=17.99,
         note='The border crossing hall between Mexican Villahermosa and the League bank; 1911 clash (31 dead); cacao '
              'smuggling and water-draw fraud in 2035.'),
    dict(name='Upper Grijalva dams', lon=-93.60, lat=17.20,
         note='Mexican dams hold the upper river; the eleven-day holdback of Sep 2032, mediated by Brazil.'),
    dict(name='Pole landings', lon=-87.12, lat=20.58, note='Hurricane boat arrivals from the Caribbean (2029 boat-lift: '
                                                          '40,000).'),
    dict(name='Kusamil free port', lon=-86.95, lat=20.51,
         note='Refuses the mainland desalination levy; may withhold its seal at the 23 Aug 2035 tun ending; three-ship rule.'),
    dict(name='Chicxulub desalination works', lon=-89.60, lat=21.29,
         note='Single plant for 42 % of the capital\'s water; September storms.'),
    dict(name='Tecoh wells and the lens red line', lon=-89.47, lat=20.75,
         note='Table 80 cm at the 2035 low, red line 60 cm; salt upconing first at Tecoh and Caucel.'),
    dict(name='Chichén hotel wells', lon=-88.57, lat=20.68, note='Grandfathered hotel wells against the ration.'),
    dict(name="Q'umarkaj autonomy", lon=-91.17, lat=15.02, note='Highland autonomy pressure; migrants; seats (40 of 90 '
                                                               'for 47 % of the people).'),
    dict(name='Yucatán Channel', lon=-86.0, lat=21.6, note='Columbian and Chinese traffic; the three-ship rule; '
                                                           'imported maize probed at Kusamil (the seed line).'),
    dict(name='Kashmir', lon=75.0, lat=34.5, note='India and Pakistan, as since 1947 (the Raj was partitioned in the west here too).'),
    dict(name='South China Sea', lon=114.0, lat=12.0, note='China, the Pacific pole, against the Philippines and its '
                                                           'neighbours.'),
]

MIL = [
    dict(state='maya_league', posture='Defensive and civil-first ("the lens is the shield", "the mat has no front"): '
         'Holkan ~120,000 active, kingdom levies, coast guard ~90 hulls, water guards ~12,000, reserve ~900,000; no '
         'nuclear weapons, no foreign bases, AI advisory only; 2.1 % of GDP.',
         bases=[dict(name='Champotón Holkan depot', lon=-90.72, lat=19.35),
                dict(name='Campeche sea wall (coast guard)', lon=-90.54, lat=19.85),
                dict(name='Pole cutter base', lon=-87.07, lat=20.63),
                dict(name='Frontera depot (Potonchán)', lon=-92.64, lat=18.53),
                dict(name='Grijalva bridge hall', lon=-92.92, lat=17.99),
                dict(name="Highland contingent above Q'umarkaj", lon=-91.10, lat=15.10),
                dict(name="Highland contingent above Iximche'", lon=-90.95, lat=14.80),
                dict(name='Chetumal bay post (Chactemal)', lon=-88.30, lat=18.50),
                dict(name='Tecoh data halls and satellite ground station (hardened)', lon=-89.47, lat=20.75),
                dict(name='Maní library and seed-house vault (hardened)', lon=-89.39, lat=20.39)]),
    dict(state='mexico', posture='Land power with the largest army of the basin; no nuclear weapons; the upper-Grijalva '
         'dams are its lever; respects the 20 km strip.',
         bases=[dict(name='Grijalva command (Cárdenas), outside the strip', lon=-93.37, lat=18.0),
                dict(name='Veracruz naval base', lon=-96.13, lat=19.20),
                dict(name='Malpaso dam', lon=-93.60, lat=17.20)]),
    dict(state='columbia', posture='Atlantic naval and financial pole, nuclear-armed; Gulf fleet; visits at Kusamil '
         'capped at three ships for 14 days.',
         bases=[dict(name='Norfolk', lon=-76.30, lat=36.95), dict(name='Pensacola (Gulf)', lon=-87.22, lat=30.40),
                dict(name='Key West', lon=-81.80, lat=24.55)]),
    dict(state='brazil', posture='Rising pole without nuclear weapons; space launch, radar and drone exporter; '
         'mediator.', bases=[dict(name='Alcântara launch centre', lon=-44.42, lat=-2.37),
                             dict(name='Rio de Janeiro naval base', lon=-43.17, lat=-22.90)]),
    dict(state='china', posture='Pacific and manufacturing pole, nuclear-armed, blue-water navy; civil presence only in '
         'the Caribbean (Kusamil trading houses).', bases=[dict(name='Sanya (Hainan)', lon=109.50, lat=18.25),
                                                            dict(name='Keelung (Taiwan)', lon=121.74, lat=25.13)]),
    dict(state='isthmian_union', posture='Small defence force; highland border posts facing the League.',
         bases=[dict(name='Copán border post', lon=-89.15, lat=14.84)]),
    dict(state='england', posture='Atlantic Pact naval power without nuclear weapons (the deterrent of our Britain '
         'needed a united island); no presence in the basin beyond Bermuda.', bases=[dict(name='Bermuda', lon=-64.78, lat=32.30)]),
    dict(state='france', posture='Nuclear-armed; Antilles garrison.',
         bases=[dict(name='Fort-de-France', lon=-61.07, lat=14.60)]),
    dict(state='russia', posture='Nuclear-armed; not a pole; no presence in the basin.', bases=[]),
    dict(state='india', posture='Nuclear-armed.', bases=[]),
]

from capital_pops import CAP_POP   # ruling 1 Nov 2026
for s_ in STATES:
    if s_.get('capital'):
        s_['capital']['pop_m'] = CAP_POP[s_['id']]
top = [s for s in STATES if s.get('parent') is None]
world_pop = round(sum(s['population_m'] for s in top), 1)
assigned_trade = round(sum(s['trade_share_pct'] or 0 for s in top), 1)
out = dict(
    universe='The Maya League', year=2035, keeper='world expert of the Maya League (keeper ruling 31 Oct 2026)',
    sources=['docs/canon/maya.md', 'docs/canon/maya-timeline.md', 'canon/maya/geopolitics.md', 'canon/maya/factbook.md',
             'canon/maya/story-engine.md', 'maps/src/map3_maya.py'],
    conventions=dict(
        geometry='state = (union(adm0) - union(minus_adm1)) + union(adm1) + union(unit ∩ ring for adm1_parts); '
                 'adm0 = ADM0_A3 in maps/data/ne_50m_admin_0_countries.geojson; adm1 = adm1_code in '
                 'maps/data/ne_10m_admin_1_states_provinces.geojson. A split unit sits in minus_adm1 of its adm0 owner '
                 'and as complementary adm1_parts in the receiving states. clip is unused (null).',
        kingdoms='kind "member kingdom" with parent "maya_league": the ten kingdoms partition the League and are '
                 'excluded from the world unit and population totals.',
        old_world='Old-World drift (keeper, 31 Oct 2026, replaces the convergence rule): the 1546 divergence reaches '
                  'the Old World along named chains (Kusamil and the stronger Dutch Atlantic; the Darien colony and no '
                  '1707 union; no Belgium and so no Belgian Congo; a Dutch Cape, Ceylon and Malacca; an Atlantic-only '
                  'Columbia in the Pacific war) plus named contingencies; every entry says why its border moved or held '
                  '(see world_gazetteer.md section 1).',
        upper_volta='Our Burkina Faso (BFA) belongs to no state as adm0: every one of its provinces is given whole as adm1 to the '
                    'Ivory Coast, Mali or Niger (the 1932 partition, ruling 1 Nov 2026), and its people are shared by '
                    'provincial census shares (0.66, 0.18, 0.16).',
        capital_pop='capital.pop_m and other_cities.pop_m: built-up population of the city in 2035, millions (capitals: '
                    'work/gazetteer_maya/capital_pops.py, ruling 1 Nov 2026).',
        populations='2035, millions. Americas set by the keeper (League, Mexico 75 M as canon); Old World = Natural '
                    'Earth POP_EST x a 2019-2035 growth factor per UN subregion, with overrides for the largest states.'),
    world_population_m=world_pop,
    world_population_note='Sum of all top-level states and regions; lower than our 2035 (~8.8 B) mainly because Mexico '
                          'with its north holds 75 M (canon) instead of our ~235 M for the same land.',
    trade_shares_note='Shares of League trade per canon (Mexico 24, Columbia 22, China 15, Atlantic Europe 11 split '
                      'among members, Caribbean 9 split among the island states, Brazil 9, Isthmian Union 4, others 6 of '
                      f'which {round(100 - assigned_trade, 1)} unassigned). Assigned total {assigned_trade}.',
    states=STATES, alliances=ALLIANCES, trade_routes=TRADE, flashpoints=FLASH, military=MIL)
with open(OUT, 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print('wrote', OUT, len(STATES), 'states;', 'world', world_pop, 'M; trade assigned', assigned_trade)
