"""Build canon/maya/city_plan.json: Ichkaansiho' (Merida site), 2035.

Keeper of the Maya League, 31 Oct 2026. Canon figures: docs/canon/maya.md (City atlas ch. 1-4 and 5-7),
canon/maya/atlas_factboard.md (12 districts, populations, areas, heights, water), canon/maya/atlas_ch1-4.md.
Districts are drawn in a local km frame centred on the T'Ho platform (real Plaza Grande of Merida), radii solved so each
district has exactly its canon area; then converted to lon/lat. Coast from the 10m Yucatan polygon.
Run: python work/gazetteer_maya/build_city_plan.py   (needs shapely)
"""
import json, os, math, warnings
warnings.filterwarnings('ignore')
from shapely.geometry import shape, Polygon, Point, LineString, box
from shapely.ops import unary_union
from shapely import transform
import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.join(ROOT, 'canon', 'maya', 'city_plan.json')
LON0, LAT0 = -89.6237, 20.9671
KX, KY = 111.32 * math.cos(math.radians(LAT0)), 110.57


def to_ll(x, y):
    return round(LON0 + x / KX, 5), round(LAT0 + y / KY, 5)


def g_ll(g):
    return transform(g, lambda c: np.column_stack([LON0 + c[:, 0] / KX, LAT0 + c[:, 1] / KY]))


def g_km(g):
    return transform(g, lambda c: np.column_stack([(c[:, 0] - LON0) * KX, (c[:, 1] - LAT0) * KY]))


def ring_ll(g):
    if g.geom_type != 'Polygon':
        g = max(g.geoms, key=lambda q: q.area)
    g = g.simplify(0.002)
    cs = [list(to_ll(x, y)) for x, y in g.exterior.coords]
    if cs[0] != cs[-1]:
        cs.append(cs[0])
    return cs


def sector(b0, b1, r0, r1, n=4):
    """annular sector between bearings b0->b1 (clockwise from north, degrees) and radii r0..r1 (km)"""
    if b1 < b0:
        b1 += 360
    steps = max(4, int((b1 - b0) / n))
    bs = [b0 + (b1 - b0) * i / steps for i in range(steps + 1)]
    outer = [(r1 * math.sin(math.radians(b)), r1 * math.cos(math.radians(b))) for b in bs]
    inner = [(r0 * math.sin(math.radians(b)), r0 * math.cos(math.radians(b))) for b in bs[::-1]] if r0 > 0 else [(0, 0)]
    return Polygon(outer + inner).buffer(0)


def solve(fn, target, lo, hi):
    for _ in range(60):
        mid = (lo + hi) / 2
        if fn(mid) < target:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def P(b, r=7.5):
    return (r * math.sin(math.radians(b)), r * math.cos(math.radians(b)))


# ------------------------------------------------------------------ districts (canon: name, pop_k, area_km2)
R0 = math.sqrt(25 / math.pi)
core = Point(0, 0).buffer(R0, 128)
RC = solve(lambda r: sector(295, 350, R0, r, 1).area, 45, R0, 20)
RI = solve(lambda r: sector(350, 80, R0, r, 1).area, 60, R0, 20)
RK = solve(lambda r: sector(80, 125, R0, r, 1).area, 15, R0, 20)
chub, itz, kiw = sector(295, 350, R0, RC, 1), sector(350, 80, R0, RI, 1), sector(80, 125, R0, RK, 1)
inner = unary_union([core, chub, itz, kiw])
NOTCH_R = 12.5


def temozon(r):
    g = unary_union([sector(295, 350, RC, r, 1), sector(350, 35, RI, r, 1)]).buffer(1e-6).buffer(-1e-6)
    return g.difference(sector(340, 20, NOTCH_R, 40, 1))


RT = solve(lambda r: temozon(r).area, 90, 10, 30)
tem = temozon(RT)


def cholul(r):
    return unary_union([sector(35, 80, RI, r, 1), sector(80, 95, RK, r, 1)]).buffer(1e-6).buffer(-1e-6)


RCH = solve(lambda r: cholul(r).area, 70, 9, 30)
cho = cholul(RCH)


def kanasin(r):
    return unary_union([sector(95, 125, RK, r, 1), sector(125, 145, R0, r, 1)]).buffer(1e-6).buffer(-1e-6)


RKA = solve(lambda r: kanasin(r).area, 85, 7, 30)
kan = kanasin(RKA)
RU = solve(lambda r: sector(195, 240, R0, r, 1).area, 110, 5, 30)
uma = sector(195, 240, R0, RU, 1)
RCA = solve(lambda r: sector(240, 295, R0, r, 1).area, 110, 5, 30)
cau = sector(240, 295, R0, RCA, 1)

# metro nodes (km)
IZ, TC, TS, TW, KW = (0.9, 4.3), (0.6, 1.2), (0.9, -1.9), (-1.8, 0.7), (4.4, -0.3)
XC, SO, KN, KA, TG, UN, OP, XO = P(6), P(45), P(97), P(120), P(158), P(235), P(258), P(293)
L1_SOUTH = [TG, (5.4, -11.2), (9.6, -17.3), (14.8, -24.0), (15.9, -25.5)]
L1_NORTH = [(-0.9, 16.4), (-0.5, 20.0), (0.6, 24.5), (1.6, 31.0), (2.2, 36.2)]

# Chicxulub: coast strip on real land (10m Yucatan polygon)
yuc = [shape(f['geometry']) for f in json.load(open(os.path.join(ROOT, 'maps', 'data',
                                                                   'ne_10m_admin_1_states_provinces.geojson')))['features']
       if f['properties']['adm1_code'] == 'MEX-2737'][0]
land = g_km(yuc).buffer(0)
X0, X1 = -10.8, 9.0
YS = solve(lambda y: -land.intersection(box(X0, y, X1, 45)).area, -120, 20, 37)
chx = land.intersection(box(X0, YS, X1, 45))
if chx.geom_type != 'Polygon':
    chx = max(chx.geoms, key=lambda q: q.area)


def tecoh(w):
    corr = LineString([(0, 0)] + L1_SOUTH).buffer(w / 2, cap_style=2)
    corr = corr.difference(Point(0, 0).buffer(11.0))
    g = unary_union([sector(145, 195, R0, 12.0, 1), corr]).difference(unary_union([kan, inner, uma]))
    return g


WT = solve(lambda w: tecoh(w).area, 150, 0.5, 12)
tec = tecoh(WT)


def kd(w):
    corr = LineString([(0.4, 13.4)] + L1_NORTH[:-1] + [(1.7, YS + 0.5)]).buffer(w / 2, cap_style=2)
    g = unary_union([sector(340, 20, NOTCH_R, 17.0, 1), corr]).difference(unary_union([tem, inner, chx, cho, chub]))
    return g


WKD = solve(lambda w: kd(w).area, 120, 0.5, 15)
kdz = kd(WKD)

D = [  # id, name, geom, pop_k, height_m, storeys, use, note
    ('d01', "T'Hó", core, 300, 12, '2-4 storey courtyard houses, 3-6 storey blocks', 'civic',
     'Old core: the one sacred zone (T\'Hó platform), the civic district (League hall, water court, draw-rights exchange, '
     'civic plaza for state visits); nothing overtops the summit temple within 500 m.'),
    ('d02', "K'iwik", kiw, 240, 18, '4-6 storey blocks over market halls', 'mixed',
     'Market district east of the core: Mayapán pillar halls, dawn and dusk markets, bean change.'),
    ('d03', 'Chuburná', chub, 420, 85, 'garden towers mostly at the 25-storey cap', 'mixed',
     'Business district: trading houses in the tallest towers of the city (roof screens about 86 m: 25 storeys of 3.3 m plus the one-storey screen).'),
    ('d04', 'Itzimná', itz, 600, 60, 'garden towers, 17 storeys on average, clustered on stations', 'mixed',
     'Main interchange north of the core; middle income.'),
    ('d05', 'Cholul', cho, 450, 20, 'low colonnaded halls, 4-6 storey student blocks', 'mixed',
     'University quarter: hydrology, codex studies, epigraphy; the ceiba court.'),
    ('d06', 'Temozón', tem, 300, 45, '10-14 storey garden-court towers', 'housing',
     'High income: walled courts, shade, private cisterns, the envoy courts (embassy quarter).'),
    ('d07', 'Caucel', cau, 900, 55, '12-18 storey tower clusters', 'housing',
     'Middle income: tower clusters round cenote parks; the largest middle-income district.'),
    ('d08', 'Kanasín', kan, 1050, 80, 'close-set 20-25 storey towers', 'housing',
     'Low income and the densest: shared tap walls in the drought rota; drought cooperatives strongest here.'),
    ('d09', 'Umán', uma, 620, 50, 'workshops below 10-18 storey housing clusters', 'industry',
     'Industry: cordage, composite hulls, solar works; the south-west rail and road freight gate; the aguada.'),
    ('d10', 'Tecoh', tec, 380, 40, 'the last towers, 10-14 storeys, then milpa', 'mixed',
     'The dry edge along the south sacbe: data halls round a deep cenote, monitoring wells, failed milpa.'),
    ('d11', 'Komchén-Dzibilchaltún', kdz, 400, 50, '10-18 storey clusters strung along the north sacbe', 'housing',
     'North corridor between city and sea; the Xlakah cenote; the old Dzibilchaltún mounds kept as forest park, '
     'never a second temple.'),
    ('d12', 'Chicxulub', chx, 340, 25, 'low harbour blocks and 6-8 storey clusters', 'port',
     'Harbour (pier ~6 km), desalination halls (42 % of the city\'s water), wastewater works, salt pans; 35 km north.'),
]

# ------------------------------------------------------------------ water (2035 low)


def ground(y):  # plaza datum 9 m; ~1 m per 4 km inland; coast 0 m at y ~ 37
    return max(0.0, 9 - y * 9 / 37.0) if y > 0 else 9 + (-y) / 4.0


def table(y):  # 2035 low: 0.80 m at T'Ho, 0 at the coast, rising ~2.2 cm/km inland
    return max(0.0, 0.8 * (37.0 - y) / 37.0)


def cenote(name, x, y, r_m, tag, note=''):
    g = Point(x, y).buffer(r_m / 1000.0, 24)
    depth = round(ground(y) - table(y), 1)
    return dict(name=name, kind='cenote', ring=ring_ll(g), lon=to_ll(x, y)[0], lat=to_ll(x, y)[1], radius_m=r_m,
                ground_m=round(ground(y), 1), water_table_m_2035_low=round(table(y), 2),
                water_below_rim_m=depth,
                state_2035='low: dark water about %s m below the rim inside a wide pale limestone ring; no swimming, '
                           'offerings on the rim only' % depth, note=note, tag=tag)


WATER = [
    cenote("T'Hó pump-gallery cenote", -0.9, 0.5, 25, 'I',
           'Dry corbel-vaulted pump gallery ~6 m under the street beside the shaft; water 820 cm down at the 2035 low.'),
    cenote('Caucel cenote park (great cenote)', -10.3, 2.6, 60, 'I', 'Public rim terrace for families in the evening.'),
    cenote('Caucel cenote park (north)', -12.2, 5.0, 40, 'I'),
    cenote('Caucel cenote park (south)', -8.6, 0.3, 45, 'I'),
    cenote('Chuburná cenote park', -4.8, 7.2, 35, 'I'),
    cenote('Kanasín cenote park', 9.0, -5.6, 40, 'I', 'Pumps closed first in a bad sample (rim lab).'),
    cenote('Umán cenote', -11.0, -6.6, 35, 'I'),
    cenote('Temozón cenote court', -3.5, 11.5, 30, 'I'),
    cenote('Xlakah cenote (Dzibilchaltún)', 2.8, 13.7, 50, 'A', 'Real cenote of the Dzibilchaltún site.'),
    cenote('Tecoh deep cenote (data halls)', 15.2, -24.5, 30, 'I',
           'Ringed by the data halls; closed saline loop drawn below the halocline (~30 m down in the lens), never '
           'the fresh lens.'),
    dict(name='Umán aguada (city reservoir)', kind='aguada', ring=ring_ll(box(-8.75, -6.1, -8.45, -5.9)),
         lon=to_ll(-8.6, -6.0)[0], lat=to_ll(-8.6, -6.0)[1],
         state_2035='May low: cracked clay floor, one small dark pool, banded gauge column dry to its foot',
         note='Lime-plaster lined basin fed by roof and street runoff, held for the Chaak share and fire crews, never '
              'for drinking.', tag='I'),
    dict(name='Ciénaga (coastal lagoon)', kind='lagoon',
         ring=ring_ll(land.intersection(Polygon([(-10.8, 33.6), (9.0, 34.3), (9.0, 35.2), (-10.8, 34.6)]))),
         lon=to_ll(-1.0, 34.4)[0], lat=to_ll(-1.0, 34.4)[1],
         state_2035='shallow brackish lagoon behind the sand bar, low and salt-crusted at the edges',
         note='Real mangrove lagoon of the north coast; drawn schematically.', tag='A'),
    dict(name='Salt pans', kind='salt pans', ring=ring_ll(land.intersection(box(6.2, 34.3, 8.8, 35.1))),
         lon=to_ll(7.5, 34.7)[0], lat=to_ll(7.5, 34.7)[1], state_2035='working pans, a drought winner',
         note='Beyond the desalination and wastewater works (atlas ch. 2).', tag='I'),
]

SACRED = dict(name="T'Hó sacred zone (the one sacred zone of the city)", ring=ring_ll(box(-0.30, -0.22, 0.30, 0.22)),
              note='A broad stucco platform (8 m, top 17 m above sea level) with a long colonnaded hall of banded square '
                   'pillars along its front, one small summit temple on a 9 m stepped base (roof 30 m above sea level, '
                   'about 21 m above the plaza), and the ballcourt of the rain match. Its edge is a pale paving line '
                   'where awnings, posts and leaves stop. No diplomacy, no commerce, no leaf walls inside.',
              tag='I (T\'Hó mounds A)')


def lm(name, x, y, h, kind, tag='I', note=''):
    lo, la = to_ll(x, y)
    return dict(name=name, lon=lo, lat=la, height_m=h, kind=kind, tag=tag, note=note)


LANDMARKS = [
    lm("T'Hó platform and summit temple", 0.05, 0.05, 21, 'sacred', 'I (mounds A)',
       'Roof 30 m above sea level; nothing within 500 m stands taller.'),
    lm('Colonnaded hall of the platform', 0.0, -0.18, 14, 'sacred', 'I (Mayapán type A)'),
    lm('Ballcourt of the rain match', 0.2, -0.1, 7, 'sacred', 'I (ballcourt A)',
       'Ritual ballgame when the rains fail: black hip yokes, dark solid rubber ball, two stone rings.'),
    lm('Civic plaza (state receptions)', 0.0, 0.55, 0, 'civic', note='Mats of equal height under a cloth awning; '
       'never in the sacred zone.'),
    lm('League council hall', -0.25, 0.78, 15, 'civic',
       note='Open colonnaded hall round a sunken square; the speaker on a raised mat.'),
    lm('Water court', 0.3, 0.78, 12, 'civic', note='Three judges on a raised stone bench; jar-sitters on its steps.'),
    lm('Draw-rights exchange', 0.32, 0.98, 10, 'civic', note='Pillar hall round a sunken square; open cry only.'),
    lm('Aquifer Commission house and crisis room', -0.32, 1.0, 12, 'civic',
       note='Mayapán pillar hall round the waist-high limestone water table.'),
    lm('Bean house (treasury reserve)', 0.55, 0.5, 10, 'civic', note='Cacao and white mantles; the cut test.'),
    lm('Itzimná interchange', IZ[0], IZ[1], 14, 'transit',
       note='Long low limestone hall with lattice clerestories and a solar roof; three viaducts pass through, four metro '
            'lines and the regional trains to Chichén, Maní and the coast; open at both ends.'),
    lm("K'iwik market halls", 4.0, -0.7, 9, 'market', note='Dawn and dusk markets; closed in the heat hours.'),
    lm('Chuburná trading-house towers', -3.6, 5.3, 86, 'business', note='25 storeys of 3.3 m (83 m) plus the one-storey pierced roof screen (city kit).'),
    lm('Cholul university and ceiba court', 7.0, 8.8, 14, 'education'),
    lm('Temozón envoy courts (embassy quarter)', -0.6, 10.0, 45, 'diplomatic',
       note='Leased courtyard houses behind plain stone gates; no foreign flags or architecture.'),
    lm('Kanasín tap walls (drought rota)', 8.0, -4.5, 4, 'water', note='Pre-dawn queues; wristband readers.'),
    lm('Umán works (cordage, composite hulls, solar)', -10.4, -8.4, 18, 'industry'),
    lm('Umán freight gate', -13.6, -10.2, 12, 'transit', note='South-west rail and road freight gate.'),
    lm('Tecoh data halls (memory system)', 15.3, -24.3, 10, 'data',
       note='Low limestone halls with solar roofs and lattice crests round a deep cenote; saline loop; open to '
            'water-court auditors.'),
    lm('Tecoh satellite ground station', 15.7, -23.8, 12, 'data', note='Six small Earth-observation satellites.'),
    lm('Tecoh monitoring wells', 13.2, -22.0, 3, 'water', note='Measure how far the lens has fallen.'),
    lm('Chicxulub desalination halls', 5.0, 35.9, 18, 'water',
       note='42 % of the capital\'s water; 3.5 kWh/m3, ~48 MW continuous; piped 35 km south and topped up by tankers.'),
    lm('Chicxulub wastewater works', 6.9, 35.7, 12, 'water', note='Keeps sewage out of the aquifer.'),
    lm('Chicxulub pier root', 2.2, 36.7, 6, 'port'),
    lm('Chicxulub pier head (ship berths)', 2.2, 43.0, 10, 'port',
       note='~6 km out over the shallow shelf (our Progreso pier is ~6.5 km); wing-sail coasters and cargo ships.'),
]

# ------------------------------------------------------------------ transit


def stn(name, xy):
    lo, la = to_ll(*xy)
    return dict(name=name, lon=lo, lat=la)


S = dict(IZ=('Itzimná interchange', IZ), TC=("T'Hó civic", TC), TS=("T'Hó south", TS), TW=("T'Hó west gate", TW),
         KW=("K'iwik markets", KW), XC=('Xcumpich', XC), SO=('Sodzil', SO), KN=('Kanasín north', KN),
         KA=('Kanasín', KA), TG=('Tecoh gate', TG), UN=('Umán north', UN), OP=('Opichén', OP), XO=('Xoclán', XO),
         KO=('Komchén', (-0.9, 16.4)), DZ=('Dzibilchaltún', (0.4, 13.4)), TE=('Temozón', (0.6, 10.4)),
         TY=('Teya', (10.2, -2.6)), CH=('Chicxulub', (1.6, 32.0)), HB=('Chicxulub harbour', (2.2, 36.2)),
         TH=('Tecoh cenote halls', (14.8, -24.0)))
s = lambda k: stn(*S[k])
LINES = [
    dict(id='L1', name="Sak-K'an line (north-south trunk)", service='metro', mode='rail', colour='#D9A82B',
         stations=[s('HB'), s('CH'), stn("Chen Ha'", (0.6, 24.5)), stn('Tamanché', (-0.5, 20.0)), s('KO'), s('DZ'),
                   s('TE'), s('XC'), s('IZ'), s('TC'), s('TS'), s('TG'), stn('Tahdzibichén', (5.4, -11.2)),
                   stn('Tecoh north', (9.6, -17.3)), s('TH')],
         note='White (north) and yellow (south) are the attested direction colours. Shares viaduct V1 with the regional '
              'trains to the coast and Maní.'),
    dict(id='L2', name="Ek'-Chak line (west-east)", service='metro', mode='rail', colour='#B5432F',
         stations=[stn('Caucel west', (-14.0, 2.4)), stn('Caucel cenote parks', (-10.3, 3.5)), s('XO'),
                   stn('Chuburná trading houses', (-3.2, 4.6)), s('IZ'), s('KW'), s('KA'), s('TY')],
         note='Black (west) and red (east). Viaduct V2 through Itzimná, with the regional trains to Chichén.'),
    dict(id='L3', name='Cholul-Umán line', service='metro', mode='rail', colour='#34407A',
         stations=[stn('Sitpach', (9.0, 8.0)), stn('Cholul university', (7.1, 8.4)), s('SO'), s('IZ'), s('TW'),
                   stn('Susulá', (-3.8, -2.3)), s('UN'), stn('Umán works', (-10.2, -7.5)), stn('Umán', (-12.9, -9.2))],
         note='Viaduct V3 through Itzimná; the Campeche spine regional trains leave by it.'),
    dict(id='L4', name='Komchén-Kanasín line', service='metro', mode='rail', colour='#2F7D5B',
         stations=[s('KO'), s('DZ'), s('TE'), s('XC'), s('IZ'), s('KW'), s('KA'), stn('Petcanché', (9.2, -8.6))],
         note='Runs on V1 north of Itzimná and V2 south-east of it.'),
    dict(id='L5', name='Yax ring', service='metro', mode='rail', colour='#4FA9BC', loop=True,
         stations=[s('XC'), stn('Chablekal road', P(25)), s('SO'), stn('Tixkuncheil', P(70)), s('KN'), s('KA'),
                   s('TG'), stn('Xmatkuil', P(180)), stn('Dzununcán', P(205)), s('UN'), s('OP'), s('XO'),
                   stn('Chenkú', P(318)), stn('Dzityá', P(340))],
         note='Yax, the blue-green of the centre. A loop at 7.5 km on its own viaduct, crossing the radials at shared '
              'stations; does not enter Itzimná.'),
    dict(id='L6', name="K'iwik crosstown", service='metro', mode='rail', colour='#7A3F6E',
         stations=[stn('Chalmuch', (-13.5, -2.5)), s('OP'), stn('Tixcacal', (-3.9, -1.2)), s('TS'), s('KW'), s('KN'),
                   s('TY')],
         note='South of the sacred zone, never across it (the platform is not overtopped within 500 m).'),
    dict(id='L7', name='Coast line', service='metro', mode='rail', colour='#A68A5B',
         stations=[stn('Chelem', (-10.0, 35.4)), stn('Yucalpetén', (-7.0, 35.6)), stn('Chicxulub west', (-2.5, 35.9)),
                   s('HB'), stn('Desalination works', (5.2, 35.6)), stn('Uaymitún', (8.2, 35.9))],
         note='Along the sand bar between the sea and the lagoon.'),
    dict(id='R1', name='Regional: Chichén and the Kusamil ferry', service='regional', mode='rail', colour='#3A3A3A',
         stations=[s('IZ'), s('KW'), s('TY'), dict(name='Tixkokob', lon=-89.394, lat=21.002),
                   dict(name='Izamal', lon=-89.018, lat=20.931),
                   dict(name='Chichén arrival hall', lon=-88.585, lat=20.672),
                   dict(name='Pole (hydrofoil to Kusamil)', lon=-87.12, lat=20.58)],
         note='Regional trains on the metro viaducts in the city; Chichén ~120 km east.'),
    dict(id='R2', name='Regional: Maní', service='regional', mode='rail', colour='#3A3A3A',
         stations=[s('IZ'), s('TC'), s('TG'), s('TH'), dict(name='Maní (library and seed house)', lon=-89.392, lat=20.387)],
         note='League library town, ~100 km by rail.'),
    dict(id='R3', name='Regional: the coast', service='regional', mode='rail', colour='#3A3A3A',
         stations=[s('IZ'), s('TE'), s('CH'), s('HB')]),
    dict(id='R4', name='Regional: Campeche spine (to Nojpetén and the highlands)', service='regional', mode='rail',
         colour='#3A3A3A',
         stations=[s('IZ'), s('TW'), s('UN'), stn('Umán', (-12.9, -9.2)), dict(name='Maxcanú', lon=-90.0, lat=20.583),
                   dict(name='Campeche', lon=-90.534, lat=19.845)],
         note='The spine continues by Champotón and Nojpetén; the viaducts end at the highland foot, where electric '
              'coaches take over.'),
]

districts = []
for id_, name, g, pop, h, storeys, use, note in D:
    districts.append(dict(id=id_, name=name, ring=ring_ll(g), pop_k=pop, area_km2=round(g.area, 1), height_m=h,
                          storeys=storeys, use=use, density_per_km2=round(pop * 1000 / g.area), note=note,
                          tag='name A (real Mérida-area toponym); extent and figures I'))

plan = dict(
    city="Ichkaansiho'", universe='The Maya League', year=2035,
    centre=dict(lon=LON0, lat=LAT0, note="T'Hó platform on the real Plaza Grande of Mérida; plaza datum 9 m above sea"),
    site='Flat limestone plain of northern Yucatán, 35 km from the coast; no rivers; the freshwater lens 8 m below the '
         'street (820 cm at the 2035 low); Ring of Cenotes ~40 km south-east; Puuc hills ~90 km south (never in view).',
    totals=dict(population=6000000, footprint_km2=1000, built_km2=640, forest_and_park_share=0.36,
                capital_district_km2=2600, towers=6400, clusters=820),
    caps=dict(tower_storeys_max=25, tower_crest_m_max=86, sacred_rule='nothing within 500 m of the platform overtops '
              'the summit temple (roof 30 m above sea level)', viaduct_deck_m=12),
    layout_note='Districts are idealised sectors round the core with canon areas exactly (validator); the forest '
                'corridors and cenote parks (36 %) lie inside them; the gaps between district fingers are milpa, '
                'henequen and the Chaak-share forest of the capital district.',
    districts=districts, water=WATER, sacred_zone=SACRED, landmarks=LANDMARKS,
    transit=dict(note='Sacbe metro: 7 elevated lines, all on white viaducts with the deck 12 m above the street, no '
                      'tunnels (the lens is 8 m down); wireless trains (flush contact rail inside the parapet, or '
                      'batteries; no masts, wires or pantographs); two steel rails always visible. Regional trains '
                      'share the decks. Ground level: electric buses and tanker convoys on white sacbe roads, '
                      'tricycle taxis; no private cars. Line names, colours and station sites are INVENTED (keeper, '
                      '31 Oct 2026); station names are Maya toponyms of the Mérida area placed in the right direction, '
                      'not at their exact real sites.',
                 lines=LINES),
)
with open(OUT, 'w', encoding='utf-8') as f:
    json.dump(plan, f, ensure_ascii=False, indent=1)
print('radii km: core %.2f Chub %.2f Itz %.2f Kiw %.2f Tem %.2f Cho %.2f Kan %.2f Uma %.2f Cau %.2f; Tecoh w %.2f, '
      'KD w %.2f, Chicxulub south edge y=%.1f' % (R0, RC, RI, RK, RT, RCH, RKA, RU, RCA, WT, WKD, YS))
for d in districts:
    print(f"  {d['name']:<24} {d['area_km2']:>6} km2 {d['pop_k']:>5}k  {d['height_m']} m")
print('wrote', OUT)
