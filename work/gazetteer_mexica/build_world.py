"""Build canon/mexica/world_states.json (Mexica keeper, 31 Oct 2026).

    <venv python> work/gazetteer_mexica/build_world.py

Territory = Natural Earth units (adm0 / adm1). Canon lines that no unit follows (the Federation's northern frontier,
the Atlantic Republic's Appalachian front, British North's St Lawrence edge, the Missouri / 44 N line between the
Allied Nations and the Northern Confederacies, Xoconochco, the Maule, the Salado, Belem) are cut as clips whose rings
are taken from the existing map geometry in maps/src/map1_mexica.py, so the gazetteer and the map agree. Federation
member and province rings inside Mexican states (Cholollan, Metztitlan, Yopitzinco, the Huasteca) are drawn here.
State texts live in states_mexica.py."""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'maps', 'src'))
sys.path.insert(0, HERE)
from shapely.geometry import shape, Polygon, box
from shapely.ops import unary_union
import map1_mexica as M
from states_mexica import STATES, ALLIANCES, ROUTES, FLASHPOINTS, MILITARY, META
from capital_pops import CAP_POP

DATA = os.path.join(ROOT, 'maps', 'data')
A1 = json.load(open(os.path.join(DATA, 'ne_10m_admin_1_states_provinces.geojson'), encoding='utf-8'))
A0 = json.load(open(os.path.join(DATA, 'ne_50m_admin_0_countries.geojson'), encoding='utf-8'))
ADM0 = {f['properties']['ADM0_A3'] for f in A0['features']}
NAME = {}
GEOM = {}
CTRY = {}
for f in A1['features']:
    p = f['properties']
    NAME.setdefault((p['adm0_a3'], p['name']), []).append(p['adm1_code'])
    GEOM[p['adm1_code']] = shape(f['geometry']).buffer(0)
    CTRY[p['adm1_code']] = p['adm0_a3']


def code(c, n):
    """adm1 code from (country, name) or a literal code."""
    if re.match(r'^[A-Z]{3}[-+][0-9?]', n):
        if n not in GEOM:
            raise KeyError(n)
        return n
    hits = NAME.get((c, n))
    if not hits:
        raise KeyError(f'{c} {n}')
    if len(hits) > 1:
        raise KeyError(f'{c} {n} ambiguous {hits}')
    return hits[0]


def resolve(units):
    out = {'adm0': [], 'adm1': [], 'minus_adm1': []}
    for k in ('adm0',):
        for c in units.get(k, []):
            if c not in ADM0:
                raise KeyError(c)
            out[k].append(c)
    for k in ('adm1', 'minus_adm1'):
        for c, names in units.get(k, {}).items():
            for n in names:
                out[k].append(code(c, n))
    return out


# ------------------------------------------------------------------ region geometry for clips (lon/lat)
def km(x, y, lon0=-99.1313, lat0=19.4346):
    return (lon0 + x / 104.97, lat0 + y / 110.57)


CHOLOLLAN = Polygon([(-98.62, 19.10), (-98.47, 19.24), (-98.30, 19.22), (-98.12, 19.17), (-97.98, 19.05),
                     (-98.02, 18.86), (-98.30, 18.78), (-98.55, 18.88), (-98.62, 19.10)])
METZTITLAN = Polygon([(-99.02, 20.42), (-98.95, 20.80), (-98.78, 21.05), (-98.50, 21.12), (-98.30, 20.92),
                      (-98.30, 20.55), (-98.55, 20.38), (-98.80, 20.34), (-99.02, 20.42)])
YOPITZINCO = Polygon([(-99.75, 16.70), (-99.80, 17.05), (-99.55, 17.30), (-99.15, 17.35), (-98.80, 17.20),
                      (-98.55, 16.95), (-98.50, 16.40), (-99.75, 16.40), (-99.75, 16.70)])
HUASTECA = M.HUAS_POLY.difference(METZTITLAN)
HUASTECA_VER = HUASTECA.intersection(box(-99.5, 21.0, -95.0, 24.0))

CLIPS = [  # (receiving state, source unit (country, name), region)
    ('excan_tlatoloyan', ('USA', 'California'), M.mex_us),
    ('excan_tlatoloyan', ('USA', 'Arizona'), M.mex_us),
    ('excan_tlatoloyan', ('USA', 'New Mexico'), M.mex_us),
    ('comancheria', ('USA', 'Texas'), M.allied),
    ('osage_caddo', ('USA', 'Louisiana'), M.allied),
    ('choctaw_chickasaw', ('USA', 'Louisiana'), M.southeastern),
    ('pacific_shore', ('USA', 'Oregon'), M.allied),
    ('numu_newe', ('USA', 'Idaho'), M.allied),
    ('oceti_sakowin', ('USA', 'Montana'), M.allied),
    ('oceti_sakowin', ('USA', 'North Dakota'), M.allied),
    ('prairie_confederacy', ('USA', 'South Dakota'), M.northern),
    ('prairie_confederacy', ('USA', 'Missouri'), M.northern),
    ('atlantic_republic', ('USA', 'New York'), M.atlantic),
    ('british_north', ('USA', 'New York'), M.british),
    ('atlantic_republic', ('USA', 'Pennsylvania'), M.atlantic),
    ('haudenosaunee', ('USA', 'Maryland'), M.northern),
    ('haudenosaunee', ('USA', 'New Jersey'), M.northern),
    ('british_north', ('USA', 'Vermont'), M.british),
    ('atlantic_republic', ('USA', 'Maine'), M.atlantic),
    ('cherokee', ('USA', 'North Carolina'), M.southeastern),
    ('cherokee', ('USA', 'Virginia'), M.southeastern),
    ('british_north', ('CAN', 'Québec'), M.british),
    ('british_north', ('CAN', 'Ontario'), M.british),
    ('innu_eeyou', ('CAN', 'Newfoundland and Labrador'), None),   # Labrador = the unit minus British North
    ('cholollan', ('MEX', 'Puebla'), CHOLOLLAN),
    ('metztitlan', ('MEX', 'Hidalgo'), METZTITLAN),
    ('huasteca', ('MEX', 'Hidalgo'), HUASTECA),
    ('huasteca', ('MEX', 'San Luis Potosí'), HUASTECA),
    ('huasteca', ('MEX', 'Tamaulipas'), HUASTECA),
    ('huasteca', ('MEX', 'Querétaro'), HUASTECA),
    ('huasteca', ('MEX', 'Veracruz'), HUASTECA_VER),
    ('yopitzinco', ('MEX', 'Guerrero'), YOPITZINCO),
    ('xoconochco', ('MEX', 'Chiapas'), M.XOCO_POLY),
    ('wallmapu', ('CHL', 'Maule'), M.mapuche_s),
    ('wallmapu', ('ARG', 'Mendoza'), M.mapuche_s),
    ('guarani_confederation', ('ARG', 'Buenos Aires'), M.guarani),
    ('brasil', ('BRA', 'Pará'), M.brazil_s),
]


def rings_for(region, src_code, taken):
    unit = GEOM[src_code]
    if region is None:
        piece = unit.difference(M.british)
    else:
        piece = unit.intersection(region)
    piece = piece.difference(taken).buffer(0)
    merged = piece.buffer(0.03).buffer(-0.025)          # close small gaps so archipelagos give one ring
    parts = [p for p in getattr(merged, 'geoms', [merged]) if p.geom_type == 'Polygon' and p.area > 0.003]
    out = []
    for p in parts:
        p = p.intersection(piece.buffer(0.03)).buffer(0)   # do not grow beyond the closed piece
        p = max(getattr(p, 'geoms', [p]), key=lambda q: q.area)
        b, t = 0.006, 0.004
        while True:
            r = p.buffer(b).simplify(t)
            r = Polygon(r.exterior)
            if len(r.exterior.coords) <= 500 or t > 0.03:
                break
            b, t = b * 1.6, t * 1.6
        if not r.is_valid:
            r = r.buffer(0)
            r = Polygon(max(getattr(r, 'geoms', [r]), key=lambda q: q.area).exterior)
        ring = [[round(x, 4), round(y, 4)] for x, y in r.exterior.coords]
        ring[-1] = ring[0]
        out.append(ring)
    return out, piece


def unit_owners():
    """adm1_code -> state id, the same rule as maps/src/wkgeo.py (adm0 minus minus_adm1, then explicit adm1)."""
    res = {s['id']: resolve(s['units']) for s in STATES}
    minus = {m for u in res.values() for m in u['minus_adm1']}
    own = {}
    for sid, u in res.items():
        for c in u['adm0']:
            for k, a3 in CTRY.items():
                if a3 == c and k not in minus:
                    own[k] = sid
    for sid, u in res.items():
        for k in u['adm1']:
            own[k] = sid
    return own


def fence(rings, src, owner_land, prev):
    """Trim a clip's rings (fix of 1 Nov 2026): the resolver removes the whole ring from the unit's owner, so a ring
    that spills over the unit edge cut the owner's neighbouring land (gaps in Nebraska and San Marcos), and two
    receivers' buffered rings from one unit overlapped (Hidalgo, Louisiana). Each ring now stops at the owner's other
    units and at earlier rings from the same unit."""
    out = []
    for r in rings:
        poly = Polygon(r).buffer(0).difference(owner_land).difference(prev).buffer(0)
        for p in getattr(poly, 'geoms', [poly]):
            if p.geom_type != 'Polygon' or p.is_empty or p.intersection(GEOM[src]).area < 1e-5:
                continue
            ring = [[round(x, 4), round(y, 4)] for x, y in p.exterior.coords]
            ring[-1] = ring[0]
            out.append(ring)
    return out


def main():
    by_id = {s['id']: s for s in STATES}
    own = unit_owners()
    taken = {}
    prev = {}
    for sid, (c, n), region in CLIPS:
        src = code(c, n)
        rings, piece = rings_for(region, src, taken.get(src, Polygon()))
        taken[src] = unary_union([taken.get(src, Polygon()), piece])
        o = own.get(src)
        box_ = unary_union([Polygon(r) for r in rings]).buffer(0.05) if rings else Polygon()
        owner_land = unary_union([GEOM[k] for k, v in own.items() if v == o and k != src and GEOM[k].intersects(box_)])
        rings = fence(rings, src, owner_land, prev.get(src, Polygon()))
        prev[src] = unary_union([prev.get(src, Polygon())] + [Polygon(r).buffer(0) for r in rings])
        s = by_id[sid]
        s.setdefault('clip', [])
        for r in rings:
            s['clip'].append({'from': src, 'from_name': f'{n} ({c})', 'ring': r})
    states = []
    for s in STATES:
        s = dict(s)
        s['units'] = resolve(s['units'])
        s['clip'] = s.get('clip') or None
        if s.get('capital'):
            s['capital'] = dict(s['capital'], pop_m=CAP_POP[s['id']])   # ruling 1 Nov 2026 (capital_pops.py)
        if s['id'] == 'excan_tlatoloyan':   # core vs whole, read by the site (continuity editor, 1 Nov 2026)
            s.update(core_label='federal core', whole_label='whole Federation', population_whole_m=150.0,
                     area_whole_km2=2750000, area_core_km2=2460000,
                     whole_note='Whole Federation = federal core 111.4 M (2.46 M km2) + five member nations 13.8 M '
                                '(0.08 M km2) + four treaty provinces 24.8 M (0.21 M km2); the members and provinces are '
                                'their own states in this file, with parent excan_tlatoloyan (continuity ruling, 1 Nov 2026).')
        states.append(s)
    total = round(sum(s['population_m'] for s in states), 1)
    W = dict(META)
    W['world_population_m'] = total
    W['states'] = states
    for a in ALLIANCES:
        if 'members' not in a:
            a['members'] = [s['id'] for s in states if a['id'] in s.get('alliances', [])]
        a.setdefault('tag', 'I')
    W['alliances'] = ALLIANCES
    W['trade_routes'] = ROUTES
    W['flashpoints'] = FLASHPOINTS
    W['military'] = MILITARY
    out = os.path.join(ROOT, 'canon', 'mexica', 'world_states.json')
    with open(out, 'w', encoding='utf-8') as f:
        json.dump(W, f, ensure_ascii=False, indent=1)
    print('wrote', out, len(states), 'states', total, 'M')


if __name__ == '__main__':
    main()
