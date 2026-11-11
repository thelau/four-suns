# -*- coding: utf-8 -*-
"""Build canon/mexica/city_plan.json: Tenochtitlan 2035 on the real Basin of Mexico (Mexica keeper, 31 Oct 2026).

Everything is laid out in kilometres from the Templo Mayor (x east, y north), the frame of canon/mexica/city_kit.md
section 4, then converted to WGS84 (Templo Mayor -99.1313, 19.4346; 1 km east = 1/104.97 deg, 1 km north = 1/110.57
deg). District zones are clipped in priority order against the lakes and the unbuilt hills, so rings never overlap.
District populations, areas and height bands: canon/mexica/atlas_factboard.md and city_kit.md."""
import json, math, os
from shapely.geometry import Polygon, LineString, box
from shapely.ops import unary_union

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
LON0, LAT0 = -99.1313, 19.4346
KX, KY = 104.97, 110.57


def ll(x, y):
    return [round(LON0 + x / KX, 5), round(LAT0 + y / KY, 5)]


def ring_ll(poly):
    poly = poly.simplify(0.02)
    r = [ll(x, y) for x, y in poly.exterior.coords]
    r[-1] = r[0]
    return r


P = lambda *pts: Polygon(pts)

# ------------------------------------------------------------------ water and unbuilt land (km)
TEXCOCO = P((3, -8), (3, 8), (5, 10.5), (7.5, 13), (10.5, 15.5), (13, 18), (14, 22), (12.5, 27), (11, 32),
            (11.5, 36.5), (15, 39.5), (22, 40.5), (28.5, 37), (30.5, 30), (30, 24), (28.5, 18), (26.8, 12), (25.5, 9.5),
            (24, 6), (22, 2.5), (21.5, -1.5), (19.5, -5), (14.5, -6.8), (10, -7.6), (6, -8.3), (3, -8))
FRESH = P((1, -21.5), (4, -20.2), (9, -20.4), (14, -19.8), (19, -20.6), (23, -20.3), (27, -21), (30, -23.5),
          (29, -27.5), (22, -28.8), (14, -28.5), (7, -27.6), (2, -25.8), (0, -23.5), (1, -21.5))
TEPEYAC_HILLS = P((-0.5, 7.4), (2.0, 7.2), (2.8, 7.6), (3.0, 9.5), (3.8, 12.6), (3.2, 15.5), (1.5, 16.5), (-1.0, 15.0),
                  (-1.8, 12.0), (-1.5, 9.0), (-0.5, 7.4))
SANTA_CATARINA = P((9.0, -18.6), (17.0, -18.6), (15.5, -13.6), (12.5, -12.6), (10.5, -13.2), (9.0, -18.6))
CHAPOLTEPEC_PARK = P((-6.6, -3.2), (-4.4, -3.0), (-4.3, -0.4), (-5.2, 0.2), (-6.7, -0.6), (-6.6, -3.2))
UNBUILT = unary_union([TEXCOCO, FRESH, TEPEYAC_HILLS, CHAPOLTEPEC_PARK, SANTA_CATARINA])

# ------------------------------------------------------------------ district zones in priority order (km)
ZONES = [
    ('d1', P((-5.0, -9.0), (3.0, -9.0), (3.0, 1.5), (-2.5, 1.5), (-2.5, 3.2), (-4.6, 3.2), (-4.4, -3.2), (-5.0, -3.2),
             (-5.0, -9.0))),
    ('d2', P((-2.5, 1.5), (3.0, 1.5), (3.0, 6.2), (-2.5, 6.2), (-2.5, 1.5))),
    ('d3', P((-19.0, -1.6), (-4.4, -1.6), (-4.6, 3.2), (-2.5, 3.2), (-2.5, 4.8), (-19.0, 7.6), (-19.0, -1.6))),
    ('d4', P((-19.0, 7.6), (-2.5, 4.8), (-2.5, 6.2), (-1.8, 12.0), (-1.0, 15.0), (-2.0, 17.0), (-19.0, 18.0),
             (-19.0, 6.8))),
    ('d5', P((-2.5, 6.2), (3.0, 6.2), (5.0, 10.0), (7.5, 13.0), (10.5, 15.5), (13.0, 18.0), (14.0, 22.0), (12.5, 27.0),
             (11.0, 31.0), (11.2, 32.6), (2.0, 30.0), (-5.0, 22.0), (-2.0, 17.0), (-1.0, 15.0), (-1.8, 12.0),
             (-2.5, 6.2))),
    ('d6', P((-17.0, 18.0), (-2.0, 17.0), (-5.0, 22.0), (2.0, 30.0), (11.2, 32.6), (11.3, 36.6), (-17.0, 36.6),
             (-17.0, 18.0))),
    ('d7', P((-20.0, -11.0), (-5.0, -11.0), (-5.0, -3.2), (-4.4, -3.2), (-4.4, -1.6), (-19.0, -1.6), (-20.0, -11.0))),
    ('d8', P((-17.5, -18.3), (1.0, -18.3), (1.0, -9.0), (-5.0, -9.0), (-5.0, -11.0), (-17.5, -11.0), (-17.5, -18.3))),
    ('d9', P((1.0, -18.6), (21.0, -18.6), (21.0, -6.0), (3.0, -9.0), (1.0, -9.0), (1.0, -18.6))),
    ('d10', P((-1.2, -26.5), (-1.2, -21.0), (1.0, -18.3), (21.0, -18.6), (21.0, -14.0), (35.0, -14.0), (35.0, -26.5),
              (-1.2, -26.5))),
    ('d11', P((17.0, -14.0), (30.6, -14.0), (30.6, 16.0), (27.0, 16.0), (21.0, -6.0), (17.0, -14.0))),
    ('d12', P((-14.0, -26.0), (-1.2, -26.5), (-1.2, -21.0), (1.0, -18.3), (-14.0, -18.3), (-14.0, -26.0))),
]

DIST = {  # id: (name, pop_k, canon km2, typical roof m, cap m, storeys, use, note)
    'd1': ('The Island (Moyotlan, Teopan, Atzacualco, Cuepopan and the precinct)', 2100, 85, 13, 17,
           'T2 at 3-5 storeys; no towers', 'civic',
           'The 1519 island and the reclaimed western lagoon: every lot built with 3-5 storey courtyard houses on canals; '
           'the Templo Mayor (45 m) is the tallest thing on it (city kit). The four campan meet at the precinct.'),
    'd2': ('Tlatelolco', 700, 25, 30, 116, 'T2 6-12 round the low market; T3 merchant towers 25-35', 'mixed',
           'The twin city: the great-market hall, the exchange, 10-15 plain T3 merchant towers, the Canton quarter and '
           'the Nonoalco interchange on its west.'),
    'd3': ('Tlacopan', 2400, 120, 30, 116, 'T2 6-12, T1 clusters 20-35', 'mixed',
           'Alliance seat of the treasury, the tribute office and the silver vault; embassy row and the twin aqueduct '
           'along the Tlacopan causeway canal; T1 clusters every kilometre.'),
    'd4': ('Azcapotzalco', 3200, 190, 25, 40, 'T2 6-10, few towers; port halls', 'port',
           'The freight port of the old Tepanec capital: canal basins, low gantry cranes, sawtooth workshop halls, rail '
           'yards to the north.'),
    'd5': ('Tepeyacac-Ecatepec', 5200, 255, 75, 99, 'T1 20-30, close-set', 'housing',
           'The working tower belt on the northern shore, round the bare Tepeyacac hills: the 1950s-2000s migrants\' '
           'calpolli stacks in plainer stucco, laundry on every sky garden.'),
    'd6': ('Cuauhtitlan and the northern plain', 3500, 360, 45, 99, 'T1 clusters along rail, T2 between', 'housing',
           'The newest ring: tower clusters along the rail lines ending abruptly at maize and maguey; viaducts run on.'),
    'd7': ('Chapoltepec and the western hills', 1500, 140, 26, 33, 'T2 6-10 in deep garden courts; no towers', 'housing',
           'The wealthiest district: low blocks in deep gardens on the western hills; the ahuehuete groves and the '
           'springs of Chapoltepec (the park is outside the built-up area).'),
    'd8': ('Coyohuacan', 2600, 150, 25, 99, 'T4 halls 4-8 on the lava; T1 20-30 beyond', 'civic',
           'The federal university on the black Xitle lava field and dense housing round it.'),
    'd9': ('Iztapalapa-Huixachtlan', 3800, 180, 60, 83, 'T1 12-25 on the fresh-lake quays', 'housing',
           'Middle-income towers on the peninsula between the two lakes, round the bare protected Huixachtlan, the New '
           'Fire hill.'),
    'd10': ('Xochimilco-Chalco', 1600, 180, 12, 13.2, 'height cap 4 storeys', 'farm',
            'The chinampa lake towns of the fresh lake: Xochimilco, Cuitlahuac, Mixquic, Ayotzinco and Chalco; building '
            'capped at 4 storeys to protect the beds.'),
    'd11': ('Tetzcoco and the eastern shore', 2400, 210, 22, 33, 'T2 4-10; garden city', 'civic',
            'Alliance seat of the high court and the codex archive, a garden city since Nezahualcoyotl, from Chimalhuacan '
            'and Coatlinchan to old Tetzcoco; seen from the Island only as a low far shore.'),
    'd12': ('Tlalpan and the Ajusco foothills', 1000, 105, 20, 26, 'T2 4-8 on the foothills', 'housing',
            'The southern edge on the volcanic slopes, held down by the water-forest rule; nothing above it is built.'),
}


def build_districts():
    taken = UNBUILT
    out = []
    for did, z in ZONES:
        g = z.buffer(0).difference(taken).buffer(0)
        parts = sorted(getattr(g, 'geoms', [g]), key=lambda q: -q.area)
        main = parts[0]
        main = Polygon(main.exterior)          # rings carry no holes
        taken = unary_union([taken, main])
        out.append((did, main, [q.area for q in parts[1:]]))
    return out


def km_poly_area(p):
    return p.area


STATIONS = {}


def st(name, x, y):
    return dict(name=name, lon=ll(x, y)[0], lat=ll(x, y)[1])


LINES = [
    dict(id='L1', name='Coatl line (line 1)', mode='rail', colour='#8B2E22', day_sign='Coatl', overhead_wire=False,
         note='North-south trunk: Cuauhtitlan to the Ajusco foot through Nonoalco; four-track viaduct outside the '
              'Island, cut-and-cover under its western edge. Post-and-lintel paired piers, flush contact rail.',
         stations=[('Cuauhtitlan', -5.0, 28.0), ('Tultitlan', -3.6, 23.5), ('Cuauhtepec', -2.8, 18.5),
                   ('Tenayocan', -4.2, 12.0), ('Teocalhueyacan', -5.8, 9.5), ('Azcapotzalco', -5.8, 5.6),
                   ('Popotlan', -4.6, 3.6), ('Nonoalco', -1.5, 2.5), ('Cuepopan', -1.8, 0.8), ('Moyotlan', -1.6, -1.6),
                   ('Xoloc', -0.8, -5.0), ('Huitzilopochco', -1.6, -8.4), ('Coyohuacan', -3.2, -9.6),
                   ('Copilco', -4.8, -11.3), ('Xitle university', -6.0, -12.6), ('Tlalpan', -4.0, -16.2),
                   ('Ajusco foot', -6.0, -21.0)]),
    dict(id='L2', name='Atl line (line 2)', mode='rail', colour='#26A096', day_sign='Atl', overhead_wire=False,
         note='North-east to west trunk: Ecatepec down the lake shore corridor east of the Tepeyacac hills, through '
              'Nonoalco to Tlacopan and the Naucalpan heights.',
         stations=[('Ecatepec', 10.5, 18.6), ('Tulpetlac', 7.6, 15.6), ('Xalostoc', 5.4, 12.5), ('Tepeyacac', 1.8, 6.6),
                   ('Tlatelolco north', 0.4, 4.6), ('Nonoalco', -1.5, 2.5), ('Embassy row', -3.4, 1.9),
                   ('Tlacopan', -6.2, 2.7), ('Totoltepec', -9.2, 3.4), ('Naucalpan', -11.6, 3.8),
                   ('Huixquilucan heights', -14.6, 2.2)]),
    dict(id='L3', name='Cuauhtli line (line 3)', mode='rail', colour='#CD9634', day_sign='Cuauhtli', overhead_wire=False,
         note='Nonoalco to Chalco: under the Island (Great Temple station is the one signed with the verified Chinese '
              'line), then on viaduct over the Iztapalapa peninsula and along the fresh-lake towns.',
         stations=[('Nonoalco', -1.5, 2.5), ('Tlatelolco market', 0.0, 2.2), ('Great Temple', 0.3, 0.4),
                   ('Teopan', 1.4, -2.0), ('Iztacalco', 2.0, -4.6), ('Mexicaltzinco', 1.2, -8.0),
                   ('Iztapalapa', 4.0, -8.9), ('New Fire Hall', 4.6, -9.6), ('Culhuacan', 2.6, -12.4),
                   ('Tlaltenco', 8.5, -16.0), ('Cuitlahuac', 11.5, -19.0), ('Ayotzinco', 18.5, -19.0),
                   ('Chalco', 24.5, -18.6)]),
    dict(id='L4', name='Acatl line (line 4)', mode='rail', colour='#467D50', day_sign='Acatl', overhead_wire=False,
         note='The western horseshoe: Tepeyacac round the west of the Island to Iztapalapa; the lake and the dike close '
              'the east, so it is not a ring.',
         stations=[('Tepeyacac', 1.8, 6.6), ('Ticoman', -0.8, 8.4), ('Tenayocan', -4.2, 12.0),
                   ('Azcapotzalco', -5.8, 5.6), ('Tlacopan', -6.2, 2.7), ('Chapoltepec', -4.0, 0.3),
                   ('Atlacuihuayan', -6.0, -3.6), ('Mixcoac', -6.6, -6.6), ('Tizapan', -6.4, -9.6),
                   ('Coyohuacan', -3.2, -9.6), ('Huitzilopochco', -1.6, -8.4), ('Mexicaltzinco', 1.2, -8.0),
                   ('Iztapalapa', 4.0, -8.9)]),
    dict(id='M1', name='Tetzcoco causeway maglev', mode='maglev', colour='#EFE5CF', overhead_wire=False,
         note='Twin-track straddle beam on paired tezontle-clad piers in the lake beside the cycleway and ahuejote ditch '
              '(canon); about eight minutes from the Island end to the eastern shore; the state maglev car uses it.',
         stations=[('Island end (causeway gate)', 2.6, 0.0), ('Tetzcoco', 25.0, 0.0)]),
    dict(id='T1', name='Tlacopan causeway tram', mode='tram', colour='#8B2E22', overhead_wire=False,
         note='The 1519 causeway west, now a canal avenue; rails flush, recharged at each stop, no wires; runs all '
              'night (canon).',
         stations=[('Precinct west gate', -0.4, 0.1), ('Tlaxilpan', -1.1, 0.4), ('Cuepopan', -1.9, 0.8),
                   ('Embassy row', -2.8, 1.2), ('Aqueduct bridge', -3.6, 1.6), ('Popotlan', -4.6, 2.1),
                   ('Tlacopan', -6.2, 2.7)]),
    dict(id='T2', name='Tepeyacac causeway tram', mode='tram', colour='#26A096', overhead_wire=False,
         note='The 1519 causeway north from the precinct through Tlatelolco to the foot of the Tepeyacac hills.',
         stations=[('Precinct north gate', -0.1, 0.25), ('Cuepopan quay', -0.2, 1.1), ('Tlatelolco market', 0.0, 2.2),
                   ('Tlatelolco quay', 0.3, 3.2), ('Atzacualco', 0.8, 4.3), ('Tepeyacac', 1.6, 6.0)]),
    dict(id='T3', name='Iztapalapa causeway tram', mode='tram', colour='#CD9634', overhead_wire=False,
         note='The 1519 causeway south (the Cortes-Motecuhzoma meeting road) to Xoloc and on to Iztapalapa.',
         stations=[('Precinct south gate', -0.1, -0.3), ('Teopan', -0.2, -1.4), ('Tlaxcoaque', -0.3, -2.6),
                   ('Xoloc', -0.5, -5.0), ('Acachinanco', -0.3, -6.3), ('Mexicaltzinco', 1.2, -8.0),
                   ('Iztapalapa', 4.0, -8.9)]),
    dict(id='W5', name='Xochitl water route (route 5)', mode='ferry', colour='#70305C', day_sign='Xochitl',
         note='The main water-bus canal from the chinampas to Tlatelolco on the line of the old southern canal (our La Viga); piers every '
              'few hundred metres (only the main piers drawn); solar catamarans.',
         stations=[('Xochimilco', 2.8, -19.3), ('Cuemanco', 2.6, -17.6), ('Culhuacan quay', 2.4, -12.8),
                   ('Mexicaltzinco quay', 1.4, -8.1), ('Iztacalco quay', 2.0, -4.6), ('Zoquiapan market', 1.4, -2.6),
                   ('Teopan quay', 1.0, -1.0), ('Great Temple quay', 0.6, 0.2), ('Cuepopan quay', -0.2, 1.1),
                   ('Tlatelolco basin', -0.8, 2.6)]),
    dict(id='W6', name='Lake ferry to Tetzcoco', mode='ferry', colour='#70305C',
         note='Electric ferries from the dike landing across Lake Texcoco, calling at the Tepetzinco memorial island.',
         stations=[('Dike landing', 3.2, 1.2), ('Tepetzinco', 5.9, 0.6), ('Tetzcoco quay', 23.6, 8.8)]),
    dict(id='C1', name='Ehecatl cable line (route 6)', mode='cable', colour='#1B1A18', day_sign='Ehecatl',
         note='From the planted roof of the Nonoalco hall north to Cuautepec, round the west foot of the Tepeyacac hills '
              '(no pylon on the bare hills); one cable loop on slim square tezontle-clad columns; stations in sky-garden '
              'floors.',
         stations=[('Nonoalco roof', -1.5, 2.5), ('Atepehuacan', -2.6, 5.6), ('Ticoman', -2.2, 9.0), ('Zacatenco', -2.4, 11.8),
                   ('Cuautepec', -2.6, 15.2)]),
    dict(id='C2', name='Chapoltepec cable', mode='cable', colour='#1B1A18',
         note='From the Chapoltepec rail station up the western hills to the Naucalpan heights.',
         stations=[('Chapoltepec', -4.0, 0.3), ('Tecamachalco', -8.0, 0.9), ('Totoltepec heights', -10.8, 1.6),
                   ('Naucalpan heights', -13.6, 1.0)]),
    dict(id='C3', name='Ajusco foothills cable', mode='cable', colour='#1B1A18',
         note='From the Xitle university up the lava slopes to the Ajusco foothill towns; it stops below the water '
              'forest.',
         stations=[('Xitle university', -6.0, -12.6), ('Xitle slopes', -8.4, -15.4), ('Tepeximilpa', -9.6, -18.4),
                   ('Ajusco foot', -10.6, -21.6)]),
    dict(id='C4', name='Iztapalapa heights cable', mode='cable', colour='#1B1A18',
         note='Across the eastern Iztapalapa tower quays to the foot of the Xaltepec hills, skirting Huixachtlan.',
         stations=[('Iztapalapa', 4.0, -8.9), ('Tlacotepec', 7.5, -10.8), ('Xaltepec', 10.8, -12.6),
                   ('Teotongo', 13.8, -14.0)]),
]

LANDMARKS = [  # (name, x, y, height_m, kind, tag, outside_plan)
    ('Templo Mayor precinct (L1)', 0.0, 0.0, 45, 'the ONE sacred zone: one broad white stepped platform on the east side '
     'facing west, two parallel stairs, Tlaloc blue-white north, Huitzilopochtli red-white south; round Ehecatl temple '
     'in the plaza; serpent wall; calmecac colonnade', 'A', False),
    ('Huey Tecpan and the Tlatocan hall', 0.1, -0.45, 14, 'palace of the Huey Tlatoani on Motecuhzoma\'s palace site, '
     'T4 courts; the Tlatocan horseshoe hall', 'AD', False),
    ('Tlatelolco great market and merchant towers (L2)', 0.0, 2.5, 110, 'low great-market hall (T4) and 10-15 plain T3 '
     'towers of 25-35 storeys', 'AD', False),
    ('Canton quarter', -0.9, 2.7, 30, 'red-lacquered lintel gateways at lane mouths, wholly in the tezontle kit', 'I',
     False),
    ('Nonoalco interchange (L3)', -1.5, 2.5, 18, 'long low tezontle T4 hall, three trunk viaducts curving in, water-bus '
     'basin, cable terminus on the planted roof, no road forecourt', 'I', False),
    ('Texcoco dike (L4)', 3.0, 0.0, 6, 'straight N-S stone dike, x = +3 from y -8 to +8; crest 2,242 m, 6 m above the '
     'saline lake; locks, pump halls, AI halls with solar roofs, spirulina raceways', 'AD', True),
    ('Federal AI halls in the dike', 3.0, 3.0, 8, 'low straight-walled lake-cooled halls; the watch room', 'I', True),
    ('Tetzcoco causeway (L5)', 11.0, 0.0, 4, 'stone dike with cycleway, ahuejote ditch and the straddle maglev beam on '
     'paired piers', 'I', True),
    ('Tlacopan causeway and the twin aqueduct (L6, L7)', -3.6, 1.6, 4, 'canal avenue with causeway tram; twin '
     'aqueduct channels on a low solid tezontle wall, flat lintel bridges', 'A', False),
    ('Chapoltepec hill (L7)', -5.0, -1.5, 85, 'rocky wooded hill, ahuehuete groves, the springs', 'A', True),
    ('Tlacopan treasury and the silver vault', -6.0, 2.4, 20, 'T4 treasury and tribute halls; the Silver Weighing is '
     'held here', 'I', False),
    ('Embassy row', -3.0, 1.35, 20, 'missions on the Tlacopan causeway canal, each shown only by its gateway', 'I',
     False),
    ('Tepeyacac hills (L8)', 2.5, 9.5, 490, 'bare brown-green ridge, nothing built on top', 'A', True),
    ('Tepetzinco memorial island', 5.9, 0.6, 10, 'epidemic memorial terrace, a wall of plain clay discs, on the hot-'
     'spring island where the sick of 1558 were nursed', 'AD', True),
    ('Huixachtlan, the New Fire hill (L9)', 4.0, -10.0, 220, 'bare protected hill, a low stone hearth platform on the '
     'summit', 'A', False),
    ('New Fire Hall', 4.0, -9.2, 15, 'T4 hall at the foot of Huixachtlan (1975)', 'I', False),
    ('Lake Texcoco (L10)', 11.0, 8.0, 0, 'saline, milky grey-green, 850 km2; the only dark expanse at night', 'A', True),
    ('Xochimilco-Chalco lake and chinampas (L11)', 3.0, -19.0, 0, 'fresh lake, chinampa grid staked with ahuejotes',
     'A', False),
    ('Coyohuacan university (L14)', -6.0, -12.0, 25, 'T4 colonnaded halls on the black Xitle lava', 'I', False),
    ('Tetzcoco high court and codex archive', 25.8, 8.6, 18, 'the tecalli apex court and the amoxcalli, in Nezahualcoyotl\'s '
     'gardens', 'AD', False),
    ('Saltworks (tequixquitl pans)', 21.0, 22.0, 0, 'shallow evaporation pans on the north-east shore', 'A', True),
    ('Iztaccihuatl (L12)', 60.0 * math.sin(math.radians(119)), 60.0 * math.cos(math.radians(119)), 5230,
     'long snowy ridge; always left of (north of) Popocatepetl', 'A', True),
    ('Popocatepetl (L12)', 68.0 * math.sin(math.radians(131)), 68.0 * math.cos(math.radians(131)), 5426,
     'cone with a thin plume, watched by the warning AI', 'A', True),
    ('Ajusco and the water forest (L13)', -10.0, -30.0, 3930, 'dark fir and pine mountain, sacred oyamel forest, no '
     'buildings', 'A', True),
]


def main():
    ds = build_districts()
    districts = []
    for did, poly, rest in ds:
        n, pop, a, h, cap, storeys, use, note = DIST[did]
        districts.append(dict(id=did, name=n, ring=ring_ll(poly), pop_k=pop, area_km2=a, drawn_km2=round(poly.area, 1),
                              height_m=h, max_height_m=cap, storeys=storeys, use=use, note=note,
                              tag='AD' if did in ('d1', 'd2', 'd3', 'd11') else 'I'))
        print(f'{did} {n[:30]:30} drawn {poly.area:6.1f} canon {a:4}  dropped {sum(rest):.2f}')
    print('built', round(sum(p.area for _, p, _ in ds), 1))
    water = [
        dict(name='Lake Texcoco (saline)', kind='saline lake behind the stone dike; mean 2,236 m, 80 cm seasonal swing',
             area_km2=round(TEXCOCO.area), ring=ring_ll(TEXCOCO)),
        dict(name='Xochimilco-Chalco lake (fresh)', kind='fresh lake, 2,239 m; chinampas on its shores',
             area_km2=round(FRESH.area), ring=ring_ll(FRESH)),
    ]
    sacred = P((-0.30, -0.175), (0.05, -0.175), (0.05, 0.175), (-0.30, 0.175), (-0.30, -0.175))
    lines = []
    for L in LINES:
        L = dict(L)
        pts = L['stations']
        L['stations'] = [st(*s) for s in pts]
        L['length_km'] = round(sum(math.hypot(b[1] - a[1], b[2] - a[2]) for a, b in zip(pts[:-1], pts[1:])), 1)
        lines.append(L)
    structures = [
        dict(name='Texcoco dike', kind='stone dike, crest 2,242 m', path=[ll(3, -8), ll(3, 8)]),
        dict(name='Chapoltepec twin aqueduct', kind='two channels on a low solid wall along the Tlacopan causeway',
             path=[ll(-5.0, -0.6), ll(-4.6, 2.1), ll(-3.6, 1.6), ll(-1.9, 0.8), ll(-0.4, 0.1)]),
        dict(name='Tetzcoco causeway', kind='stone dike with cycleway, ahuejote ditch and maglev beam',
             path=[ll(3, 0), ll(19.2, 0)]),
        dict(name='Tlacopan causeway (1519)', kind='canal avenue', path=[ll(-0.4, 0.1), ll(-6.2, 2.7)]),
        dict(name='Tepeyacac causeway (1519)', kind='canal avenue', path=[ll(-0.1, 0.25), ll(1.6, 6.0)]),
        dict(name='Iztapalapa causeway (1519)', kind='canal avenue', path=[ll(-0.1, -0.3), ll(-0.5, -5.0),
                                                                             ll(-0.3, -6.3), ll(1.2, -8.0),
                                                                             ll(4.0, -8.9)]),
        dict(name='Old southern canal (water-bus trunk)', kind='stone-banked canal',
             path=[ll(2.8, -19.3), ll(2.4, -12.8), ll(1.4, -8.1), ll(2.0, -4.6), ll(1.0, -1.0), ll(0.6, 0.2)]),
    ]
    open_land = [
        dict(name='Chinampa belt (southern shore)', use='farm',
             note='canon 420 km2 in all: this southern band plus the chinampa blocks inside the Xochimilco-Chalco '
                  'district (d10, use farm) on the northern shore; anchored beds staked with ahuejotes',
             ring=ring_ll(P((0, -23.5), (2, -25.8), (7, -27.6), (14, -28.5), (22, -28.8), (29, -27.5), (30, -23.5),
                            (33, -26.5), (31, -33), (20, -35), (8, -34.5), (-1.2, -30.5), (-1.2, -26.5), (0, -23.5)))),
        dict(name='Tepeyacac hills (unbuilt)', use='park', ring=ring_ll(TEPEYAC_HILLS)),
        dict(name='Xaltepec hills (unbuilt)', use='park', note='bare volcanic hills east of Huixachtlan',
             ring=ring_ll(SANTA_CATARINA)),
        dict(name='Chapoltepec park and springs', use='park', ring=ring_ll(CHAPOLTEPEC_PARK)),
        dict(name='Water forest of Ajusco and the western sierra', use='forest',
             note='part of the 1,400 km2 calpolli water forest; recharge pits, no buildings',
             ring=ring_ll(P((-30, -26.5), (-1.2, -26.5), (-2, -40), (-30, -40), (-30, -26.5)))),
        dict(name='Northern milpa and maguey plain', use='farm', note='canon 280 km2',
             ring=ring_ll(P((-17, 36.6), (11.3, 36.6), (12, 44), (-17, 44), (-17, 36.6)))),
    ]
    C = dict(
        city='Tenochtitlan', world='mexica', year=2035,
        centre=dict(lon=LON0, lat=LAT0),
        datum='Templo Mayor plaza 2,240 m; Lake Texcoco 2,236 m; Xochimilco-Chalco 2,239 m; canals 2,238 m; dike crest 2,242 m',
        notes='Coordinates on the real Basin of Mexico (WGS84), laid out in km from the Templo Mayor as in the city kit '
              '(canon/mexica/city_kit.md section 4; 1 km east = 0.009527 deg, 1 km north = 0.009044 deg). District '
              'rings tile the 2,000 km2 built-up area without overlaps; the lakes, the Tepeyacac hills and Chapoltepec '
              'park lie outside it, as do the chinampa belt, the water forest and the northern farmland (open_land). '
              'height_m is the typical roof, max_height_m the district cap from the city kit (40 storeys = 132 m '
              'anywhere; the Island 5 storeys; Xochimilco-Chalco 4). Generator: work/gazetteer_mexica/build_city.py.',
        districts=districts, water=water,
        sacred_zone=dict(name='Templo Mayor precinct (walled square about 350 m; the one sacred zone)', ring=ring_ll(sacred)),
        landmarks=[dict(name=n, lon=ll(x, y)[0], lat=ll(x, y)[1], height_m=h, kind=k, tag=t,
                        **({'outside_plan': True} if o else {}), km_from_templo_mayor=[round(x, 1), round(y, 1)])
                   for n, x, y, h, k, t, o in LANDMARKS],
        transit=dict(lines=lines, note='Canon names: rail lines 1-4 (Coatl red, Atl turquoise, Cuauhtli ochre, Acatl '
                                       'jade), Xochitl water route (purple), Ehecatl cable line (black), the Tetzcoco '
                                       'causeway maglev and the three causeway trams. Routes, station names and the '
                                       'other cable and water lines are keeper inventions (listed in the gazetteer). '
                                       'Not drawn: the full water-bus net (about 60 routes), the other 24 of the 28 '
                                       'cable lines, the serpent inclines, and the lifts and ramp cars inside the towers.'),
        structures=structures, open_land=open_land,
        area_note='area_km2 is the fact-board area; drawn_km2 the ring as drawn (simplified, so within a few per cent).',
    )
    C['canon_checks'] = dict(
        total_pop_k=30000, built_km2=2000, max_height_m=132,
        district_height_caps={'d1': 17, 'd10': 13.2, 'd7': 33, 'd11': 33, 'd12': 26},
        lines={L['id']: dict(stations=len(L['stations']), length_km=L['length_km']) for L in lines},
        mode_counts={'rail': 4, 'maglev': 1, 'tram': 3, 'ferry': 2, 'cable': 4},
    )
    out = os.path.join(ROOT, 'canon', 'mexica', 'city_plan.json')
    with open(out, 'w', encoding='utf-8') as f:
        json.dump(C, f, ensure_ascii=False, indent=1)
    print('wrote', out)


if __name__ == '__main__':
    main()
