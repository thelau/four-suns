"""Build canon/haudenosaunee/city_plan.json: Onondaga, 2035, on the real Onondaga Lake site. Keeper build script, 31 Oct 2026.

Local frame: km east (x) and north (y) of the council fire at 43.050 N, 76.150 W (canon atlas point). The lake is drawn from
known shore points (south-east tip by the Onondaga Creek mouth, north-west tip at the outlet, Liverpool on the north-east shore):
7.6 x 1.6 km, about 11.9 km2, no islands. District rings are cut so they tile the built-up band without overlaps.
"""
import os, json, math
from shapely.geometry import Polygon, LineString, Point, box
from shapely.ops import unary_union

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
LAT0, LON0 = 43.050, -76.150
KY, KX = 111.2, 111.32 * math.cos(math.radians(LAT0))


def ll(x, y):
    return [round(LON0 + x / KX, 5), round(LAT0 + y / KY, 5)]


def ring(g):
    g = max(getattr(g, 'geoms', [g]), key=lambda p: p.area)
    return [ll(x, y) for x, y in g.exterior.coords]


# ------------------------------------------------------------------ lake
S, N = (-2.0, 1.7), (-7.2, 7.1)
L = math.hypot(N[0] - S[0], N[1] - S[1])
u = ((N[0] - S[0]) / L, (N[1] - S[1]) / L)
n = (u[1], -u[0]) if u[1] * 1 - u[0] * 0 < 0 else (-u[1], u[0])
n = (abs(u[1]), abs(u[0]))  # north-east normal
pts = []
for k in range(41):  # north-east shore, S -> N, a little fuller in the middle
    t = k / 40
    w = 0.95 * math.sin(math.pi * t) ** 0.3
    pts.append((S[0] + u[0] * L * t + n[0] * w, S[1] + u[1] * L * t + n[1] * w))
for k in range(41):  # south-west shore, N -> S
    t = 1 - k / 40
    w = 0.93 * math.sin(math.pi * t) ** 0.3
    pts.append((S[0] + u[0] * L * t - n[0] * w, S[1] + u[1] * L * t - n[1] * w))
LAKE = Polygon(pts).buffer(0)


def shore(t, side=1.0, off=0.0):
    """Point on the north-east (side=1) or south-west (side=-1) shore at fraction t of the axis, `off` km inland."""
    w = (0.95 if side > 0 else 0.93) * math.sin(math.pi * t) ** 0.3 + off
    return (S[0] + u[0] * L * t + side * n[0] * w, S[1] + u[1] * L * t + side * n[1] * w)


# ------------------------------------------------------------------ districts (precedence order: earlier wins overlaps)
D = [
    (1, 'council_fire', 'Council Fire', 60, 14, 'civic',
     'Council ground, Grand Council hall, record house, tally house and the white-pine grove (the one sacred zone); Onondaga Creek crosses its west side.',
     Polygon([(-1.0, -1.25), (1.5, -1.25), (1.5, 1.15), (-1.0, 1.15)])),
    (2, 'lake_end', 'Lake End', 110, 20, 'port',
     'Harbour, ferry piers and the main interchange (corridor rail, both trunk tram lines, ferries; about 400,000 people a weekday) at the south-east end of the lake.',
     Polygon([(-3.6, -0.3), (-1.0, -0.3), (-1.0, 1.15), (0.3, 1.15), (0.3, 2.0), shore(0.15, 1, 1.2), shore(0.15, 1, -0.5),
              shore(0.12, -1, -0.5), (-3.6, 2.2)])),
    (3, 'salt_springs', 'Salt Springs treaty quarter', 90, 22, 'mixed',
     'Business district on the east shore: cooperative head offices, the third exchange desk, envoy and contract households (about 6,000 foreign residents, the only foreigners resident in Onondaga), beside the salt springs where the Jesuit mission stood in 1656-58.',
     Polygon([shore(0.15, 1, -0.5), shore(0.15, 1, 1.2), (0.3, 2.0), shore(0.30, 1, 1.5), shore(0.74, 1, 1.5), shore(0.74, 1, -0.5)])),
    (4, 'long_market', 'Long Market', 140, 18, 'mixed',
     'The covered market street running east from the council fire, and the rows on either side.',
     Polygon([(1.5, -0.9), (5.0, -0.6), (5.0, 2.7), (1.5, 2.15)])),
    (5, 'south_hill', 'South Hill', 120, 16, 'civic',
     'The university hill south-east of the centre: the House of Learning (45,000 students), the general hospital, and the clan houses round the quads.',
     Polygon([(-0.4, -1.25), (1.5, -1.25), (1.5, -0.9), (5.0, -0.6), (4.4, -2.5), (3.4, -3.2), (-0.4, -3.2)])),
    (6, 'eastern_rows', 'Eastern Rows', 330, 18, 'housing',
     'The largest residential district, along the corridor toward the Eastern Door, ending at Limestone Creek.',
     Polygon([(5.0, -0.6), (8.5, 0.1), (12.0, 0.9), (15.6, 1.0), (16.2, 2.6), (16.4, 4.1), (12.0, 4.0), (8.5, 3.6), (5.0, 2.7)])),
    (7, 'creek_valley_rows', 'Creek Valley Rows', 220, 17, 'housing',
     'Rows on both banks of the free Onondaga Creek greenway, climbing south toward the old Onondaga town sites in the valley.',
     Polygon([(-4.4, -0.3), (-1.0, -0.3), (-1.0, -1.25), (-0.4, -1.25), (-0.4, -6.4), (-4.4, -6.4)])),
    (8, 'western_rows', 'Western Rows', 300, 18, 'housing',
     'Rows along the lake\'s south-west shore out to Nine Mile Creek, toward the Western Door; the corridor\'s type station.',
     Polygon([(-3.6, 2.2), (-3.6, -0.3), (-4.4, -0.3), (-4.4, -1.4), (-8.0, -1.3), (-11.0, -1.7), (-13.4, -2.7), (-14.6, -4.2),
              (-13.6, -2.6), (-12.5, -1.2), (-10.6, 0.6), (-8.6, 2.6), (-6.95, 4.2), shore(0.62, -1, -0.5), shore(0.12, -1, -0.5)])),
    (9, 'west_shore_works', 'West Shore Works', 80, 14, 'industry',
     'Mass-timber works, freight yards and the district-heat plant on the west shore toward the outlet; utility halls up to three storeys beside vaulted housing.',
     Polygon([(-6.95, 4.2), (-8.6, 2.6), (-10.6, 0.6), (-12.5, -1.2), (-12.2, 1.6), (-11.2, 4.6), (-9.6, 6.6),
              shore(0.86, -1, 1.2), shore(0.86, -1, -0.5), shore(0.62, -1, -0.5)])),
    (10, 'outlet_rows', 'Outlet Rows', 150, 16, 'housing',
     'The newest rows, at the lake outlet and the Seneca River (the water route north), with lake parks between them.',
     Polygon([shore(0.74, 1, -0.5), shore(0.74, 1, 1.5), (-4.8, 8.6), (-6.2, 10.1), (-8.8, 10.6), (-10.7, 9.4),
              (-10.6, 7.6), (-9.6, 6.6), shore(0.86, -1, 1.2), shore(0.86, -1, -0.5)])),
]

TAKEN = LAKE
DGEOM = {}
for num, did, name, popk, h, use, note, poly in D:
    g = poly.buffer(0).difference(TAKEN)
    DGEOM[did] = g
    TAKEN = unary_union([TAKEN, g])

CANON_KM2 = {'council_fire': 6, 'lake_end': 9, 'salt_springs': 7, 'long_market': 11, 'south_hill': 11, 'eastern_rows': 36,
             'creek_valley_rows': 24, 'western_rows': 34, 'west_shore_works': 20, 'outlet_rows': 22}

# ------------------------------------------------------------------ sacred zone, water, landmarks
GROVE = Point(0.95, -0.7).buffer(0.357, quad_segs=6)                         # 40 ha
CREEK = LineString([(0.9, -8.5), (0.6, -6.0), (-0.2, -3.5), (-0.6, -1.0), (-0.8, 0.6), (-1.6, 1.4), (-2.05, 1.72)])
NINE_MILE = LineString([(-15.6, -6.8), (-14.6, -4.6), (-13.6, -2.6), (-12.5, -1.2), (-10.6, 0.6), (-8.6, 2.6), shore(0.68, -1)])
LIMESTONE = LineString([(14.2, -5.5), (14.8, -2.0), (15.3, 0.0), (16.0, 2.4), (16.3, 5.5)])
SENECA = LineString([(-16.0, 12.2), (-12.5, 10.9), (-9.6, 9.6), (-8.3, 8.6), (-7.4, 9.4), (-6.6, 11.2), (-6.2, 14.0)])
OUTLET = LineString([shore(1.0, 1), (-8.3, 8.6)])

lake_c = LAKE.centroid


def onshore(t, side, off):
    return shore(t, side, off)


LANDMARKS = [
    ('Grand Council hall (the Council fire house)', (0.2, -0.2), 14, 'civic',
     'Long barrel-vaulted civic hall with rounded ends, outside the grove; the fifty titles meet here; state visits are received here.'),
    ('Council ground', (0.15, -0.75), 0, 'open ground', 'Mown ground edged by low stone kerbs; visitors keep to the kerb.'),
    ('White-pine grove', (0.95, -0.7), 48, 'sacred zone', 'The one sacred zone: 40 ha of old white pines (45-50 m); never entered by visitors.'),
    ('Ceremonial longhouse', (0.95, -0.7), 6, 'sacred zone', 'One-storey grey elm-bark longhouse in the grove clearing, rebuilt in the old form.'),
    ('Record house', (-0.35, 0.35), 12, 'civic', 'Laws and treaties woven as belts, kept flat in elm drawers; seen from outside only.'),
    ('Tally house', (-0.35, 0.75), 14, 'civic', 'Issues the tally; keepers named by clan mothers.'),
    ('Lake End interchange', (-2.35, 1.35), 22, 'transport hub', 'Long barrel-vaulted glulam hall: corridor platforms, tram lines 1 and 2, ferry piers.'),
    ('Lake End ferry piers', (-2.25, 1.95), 0, 'pier', 'Long timber piers; ferries to the north shore and the outlet in about 15 minutes.'),
    ('Timber lookout (2030)', (-2.75, 1.75), 70, 'lookout', 'The city\'s one tower: a slender, solid-clad square timber lookout on the Lake End quay, about 1.5 times the grove pines.'),
    ('Lake rescue station', (-1.85, 2.05), 8, 'civil defence', 'Crews in oxblood quilted jackets, on site only.'),
    ('Long Market', (3.2, 0.6), 14, 'market', 'Covered gallery street running about 3.5 km east from the council fire; women\'s cooperatives\' stalls.'),
    ('House of Learning (South Hill campus)', (1.6, -2.3), 16, 'university', 'Barrel-roofed halls round lawn quads, 45,000 students.'),
    ('South Hill general hospital', (2.6, -2.0), 20, 'hospital', 'Beside the university; a relative from the clan at every bed.'),
    ('South Hill top', (2.2, -3.4), 0, 'elevation', 'About 185 m; the council ground is at 125 m, the lake at 111 m.'),
    ('Salt springs and the site of Sainte-Marie de Gannentaha (1656-58)', onshore(0.52, 1, 0.25), 0, 'historic site',
     'The salt springs Le Moyne visited in 1654 and the Jesuit mission site, root of the treaty quarter.'),
    ('Third exchange desk', (-1.4, 3.5), 22, 'exchange', 'Where foreign money meets the tally; foreign money never leaves the desk.'),
    ('Envoy houses', (-2.6, 4.6), 22, 'diplomatic', 'Plain longhouse-block houses with a rigid plaque by the door; coloured door cloths, never flags.'),
    ('North shore ferry pier', onshore(0.80, 1, 0.05), 0, 'pier', 'Ferry from Lake End.'),
    ('Outlet ferry pier', onshore(0.97, -1, 0.05), 0, 'pier', 'Ferry from Lake End; barges turn north here to the Seneca River.'),
    ('Mass-timber works', (-9.2, 3.6), 18, 'industry', 'Long glulam sheds turning managed forest into ribs and panels.'),
    ('District-heat plant', (-10.2, 2.6), 20, 'utility', 'Wood-chip heat plant (utility hall, three storeys at most).'),
    ('Freight yards', (-11.3, 1.4), 0, 'rail yard', 'Corridor and north-line freight; no lorries in the Confederacy.'),
    ('Seneca River barge quay', (-8.7, 9.1), 0, 'quay', 'Family-run electric barges on the Oswego-Seneca route (seven locks); battery swaps at the locks.'),
    ('Greenway lacrosse fields', (-1.6, -3.8), 10, 'sport', 'Timber stands beside the Onondaga Creek greenway.'),
    ('Sugar bush at the corridor\'s east edge', (17.4, 3.4), 0, 'sugar bush', 'Where the last row stops: cooperative land allotted by the clan mothers is never built on.'),
]

# ------------------------------------------------------------------ transit
CORR = [(-12.9, -1.0), (-12.3, -0.8), (-9.0, -0.3), (-6.0, 0.4), (-3.6, 1.05), (-2.35, 1.35), (-0.6, 1.3), (1.5, 1.35),
        (4.0, 1.55), (6.5, 1.95), (9.0, 2.45), (12.0, 2.95), (14.5, 3.3), (16.0, 3.45)]
CL = LineString(CORR)
ST = [('Nine Mile Creek', 0.25), ('Split Rock', 2.6), ('Western Rows', 5.1), ('Harbour Brook', 7.3), ('Lakeshore', 9.0),
      ('Lake End', None), ('Council Fire', 12.65), ('Long Market', 14.75), ('Meadow Brook', 16.95), ('Butternut Creek', 19.2),
      ('Eastern Rows', 21.5), ('Orchard Rows', 23.8), ('Green Lakes', 26.1), ('Limestone Creek', 28.6)]
le = CL.project(Point(-2.35, 1.35))
stations = []
for name, d in ST:
    p = CL.interpolate(le if d is None else d)
    stations.append(dict(name=name, lon=ll(p.x, p.y)[0], lat=ll(p.x, p.y)[1]))
assert len(stations) == 14

T1 = [('Outlet', (-8.9, 9.3)), ('Seneca Quay', (-8.3, 8.4)), ('Works North', (-9.0, 6.3)), ('West Shore Works', (-8.4, 4.9)),
      ('Nine Mile Mouth', (-6.9, 3.7)), ('South Shore', (-4.5, 2.2)), ('Lake End', (-2.35, 1.4)), ('Salt Springs South', (-1.1, 2.9)),
      ('Salt Springs', (-1.9, 4.0)), ('Exchange', (-2.9, 5.0)), ('North Shore', onshore(0.80, 1, 0.35))]
T2 = [('Nine Mile Creek', (-12.6, -1.4)), ('Split Rock', (-10.4, -0.9)), ('Western Rows', (-7.8, -0.3)), ('Harbour Brook', (-5.6, 0.3)),
      ('Lakeshore', (-3.9, 0.7)), ('Lake End', (-2.35, 1.3)), ('Council Ground', (-0.2, 0.9)), ('Long Market West', (2.0, 0.9)),
      ('Long Market', (3.6, 1.0)), ('Meadow Brook', (5.4, 1.3)), ('Butternut Creek', (7.3, 1.6)), ('Eastern Rows', (9.6, 2.1)),
      ('Orchard Rows', (11.9, 2.5)), ('Green Lakes', (14.0, 2.85)), ('Limestone Creek', (15.8, 3.0))]
FERRY_N = [('Lake End piers', (-2.25, 1.95)), ('North Shore', onshore(0.80, 1, 0.05))]
FERRY_O = [('Lake End piers', (-2.25, 1.95)), ('Outlet', onshore(0.97, -1, 0.05))]
NORTH = [('Lake End', (-2.35, 1.35)), ('West Shore yards', (-11.3, 1.4)), ('Outlet', (-9.2, 8.9)), ('Three Rivers (city edge)', (-7.6, 13.5))]


def stops(lst):
    return [dict(name=a, lon=ll(*p)[0], lat=ll(*p)[1]) for a, p in lst]


def path(line):
    return [ll(x, y) for x, y in line.coords]


if __name__ == '__main__':
    districts = []
    tot = 0
    for num, did, name, popk, h, use, note, poly in D:
        g = DGEOM[did]
        a = g.area
        tot += a
        districts.append(dict(id=f'd{num}', key=did, name=name, ring=ring(g), area_km2=round(a, 1), canon_km2=CANON_KM2[did],
                              pop_k=popk, height_m=h, storeys=round(h / 4.4), use=use, note=note))
        print(f'{num:2d} {name:28s} {a:6.1f} km2 (canon {CANON_KM2[did]})  parts {len(getattr(g, "geoms", [g]))}')
    built = unary_union(list(DGEOM.values()))
    ext = built.bounds
    print(f'built-up {built.area:.1f} km2 (canon 180), lake {LAKE.area:.2f} km2 (11.9), extent x {ext[0]:.1f}..{ext[2]:.1f} '
          f'({ext[2]-ext[0]:.1f} km), corridor in city {CL.length:.1f} km, grove {GROVE.area*100:.0f} ha')
    far = max(((p1, p2) for p1 in built.exterior.coords for p2 in built.exterior.coords),
              key=lambda q: math.hypot(q[0][0] - q[1][0], q[0][1] - q[1][1])) if built.geom_type == 'Polygon' else None
    if far:
        print('longest extent', round(math.hypot(far[0][0] - far[1][0], far[0][1] - far[1][1]), 1), 'km')
    assert GROVE.within(DGEOM['council_fire'])
    plan = dict(
        city='Onondaga', world='haud', year=2035, version='2026-10-31 (keeper)',
        centre=dict(lon=LON0, lat=LAT0, note='the council fire (atlas point 43.05 N, 76.15 W)'),
        frame='Coordinates sit on the real Onondaga Lake site. The lake outline is drawn from known shore points '
              '(7.6 x 1.6 km, about 11.9 km2, no islands); a cartographer may swap in a surveyed outline without moving anything else.',
        figures=dict(population_city=1600000, population_council_district=1720000, built_up_km2=180, density_per_km2=8900,
                     band='about 32 km end to end (Nine Mile Creek valley to Limestone Creek), 4-7 km wide',
                     corridor_in_city_km=round(CL.length, 1), clan_houses=26000, blocks=6500, height_cap='3-5 storeys, ridge about 22 m',
                     tallest='the one timber lookout, about 70 m', trips_per_day=4200000),
        districts=districts,
        water=[dict(name='Onondaga Lake', kind='lake', ring=ring(LAKE)),
               dict(name='Onondaga Creek', kind='creek (runs free; the one north-south greenway)', ring=ring(CREEK.buffer(0.02))),
               dict(name='Nine Mile Creek', kind='creek', ring=ring(NINE_MILE.buffer(0.015))),
               dict(name='Limestone Creek', kind='creek', ring=ring(LIMESTONE.buffer(0.015))),
               dict(name='Seneca River', kind='river (water route north to Lake Ontario)', ring=ring(SENECA.buffer(0.05))),
               dict(name='Lake outlet', kind='channel', ring=ring(OUTLET.buffer(0.04)))],
        greenways=[dict(name='Onondaga Creek greenway', path=path(CREEK), width_m=300,
                        note='City park, footbridges, winter shuttle lane December-March'),
                   dict(name='Corridor greenway', path=path(CL.parallel_offset(0.25, 'right')), width_m=60,
                        note='Runs beside the corridor from door to door; winter shuttle lane')],
        sacred_zone=dict(name='White-pine grove and ceremonial longhouse', ring=ring(GROVE), area_ha=round(GROVE.area * 100),
                         note='The one sacred zone; the Grand Council hall stands outside it, on the council ground.'),
        landmarks=[dict(name=a, lon=ll(*p)[0], lat=ll(*p)[1], height_m=h, kind=k, note=nt) for a, p, h, k, nt in LANDMARKS],
        transit=dict(lines=[
            dict(id='corridor', name='Corridor line (Skahnéhtati - Ganondagan, about 330 km)', mode='rail', colour='#1E2A4A',
                 stations=stations, note='14 stations inside the city; through stations are glulam barrel vaults open at both ends '
                                         'over four tracks; trains every 4 minutes each way at the peak; overhead wire; free to citizens in the city band.',
                 continues=dict(west='Ganondagan, the Western Door', east='Skahnéhtati, the Eastern Door')),
            dict(id='tram1', name='Trunk tram line 1 (Outlet Rows - West Shore - Lake End - Salt Springs)', mode='tram', colour='#DEAA1E',
                 stations=stops(T1)),
            dict(id='tram2', name='Trunk tram line 2 (Western Rows - Lake End - Council Fire - Long Market - Eastern Rows)', mode='tram',
                 colour='#C82832', stations=stops(T2)),
            dict(id='ferry_north', name='Lake ferry to the north shore', mode='ferry', colour='#286EAA', stations=stops(FERRY_N),
                 note='About 15 minutes; forest-green and oxblood catamarans.'),
            dict(id='ferry_outlet', name='Lake ferry to the outlet', mode='ferry', colour='#286EAA', stations=stops(FERRY_O)),
            dict(id='north_line', name='North line (freight and regional, to the Oswego mouth on Lake Ontario)', mode='rail',
                 colour='#6E6468', stations=stops(NORTH))],
            other=dict(street_trams='A tram runs in every east-west street besides the two trunk lines (not drawn line by line).',
                       waterway=dict(name='Oswego-Seneca barge route (seven locks)', path=path(SENECA)),
                       winter_shuttles='Tracked electric shuttles on groomed greenway lanes, December to March, between heated shelters.')),
        invented=['district rings and the band shape (canon gives names, areas and populations, not outlines)',
                  'the 14 corridor station names except Lake End and Western Rows; tram stop names; line colours (from the transit plate)',
                  'the timber lookout on the Lake End quay; the grove placed east of the council ground; record and tally house sites',
                  'the north line\'s city stops; the ferry piers\' exact sites'],
    )
    out = os.path.join(ROOT, 'canon/haudenosaunee/city_plan.json')
    json.dump(plan, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('wrote', out)
