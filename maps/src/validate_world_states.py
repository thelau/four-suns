"""Validate canon/<folder>/world_states.json against docs/16-world-gazetteer-spec.md and Natural Earth.

Usage: python maps/src/validate_world_states.py canon/haudenosaunee/world_states.json [--geom]
Checks: schema values; every adm0/adm1 code exists; each unit claimed once; every adm0 of the world accounted for;
clip rings closed and valid; ids referenced by alliances, routes, military and groupings exist; populations sum.
--geom adds geometry checks: overlaps between states, uncovered land, capitals inside their own state.
Exit code 1 on any error.
"""
import os, sys, json, math
from collections import defaultdict, Counter

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, 'maps', 'data')
KINDS = {'focus', 'great power', 'state', 'federation', 'colony', 'protectorate', 'confederacy', 'stateless region'}
RELS = {'self', 'ally', 'partner', 'neutral', 'rival', 'hostile'}
TAGS = {'A', 'AD', 'I'}
VOL = {'high', 'medium', 'low'}
AKIND = {'trade', 'defence', 'treaty'}

err, warn = [], []
E = err.append
W = warn.append


def km2(g):
    t = 0.0
    for p in getattr(g, 'geoms', [g]):
        if not p.is_empty and p.geom_type == 'Polygon':
            t += p.area * 111.32 ** 2 * math.cos(math.radians(p.centroid.y))
    return t


def main(path, geom):
    doc = json.load(open(path, encoding='utf-8'))
    a0f = json.load(open(os.path.join(DATA, 'ne_50m_admin_0_countries.geojson')))['features']
    a1f = json.load(open(os.path.join(DATA, 'ne_10m_admin_1_states_provinces.geojson')))['features']
    A0 = {f['properties']['ADM0_A3']: f for f in a0f}
    A1 = {f['properties']['adm1_code']: f for f in a1f}
    A1_OF = {k: f['properties']['adm0_a3'] for k, f in A1.items()}
    states = doc['states']
    ids = [s['id'] for s in states]
    for k, n in Counter(ids).items():
        if n > 1:
            E(f'duplicate state id {k}')
    idset = set(ids)
    split = set(doc.get('split_units', {}))
    for u in split:
        if u not in A0:
            E(f'split unit {u} not in adm0')

    # ---------------------------------------------------------------- schema and codes
    adm0_owner, adm1_owner, minus_of = {}, {}, defaultdict(set)
    for s in states:
        sid = s['id']
        for key in ('name', 'kind', 'units', 'capital', 'population_m', 'government', 'relation', 'alliances', 'note', 'tag'):
            if key not in s:
                E(f'{sid}: missing {key}')
        if s.get('kind') not in KINDS:
            E(f'{sid}: kind {s.get("kind")!r}')
        if s.get('relation') not in RELS:
            E(f'{sid}: relation {s.get("relation")!r}')
        if s.get('tag') not in TAGS:
            E(f'{sid}: tag {s.get("tag")!r}')
        if not isinstance(s.get('population_m'), (int, float)) or s['population_m'] < 0:
            E(f'{sid}: population_m')
        cap = s.get('capital')
        if cap is not None and not (-180 <= cap['lon'] <= 180 and -90 <= cap['lat'] <= 90):
            E(f'{sid}: capital coordinates')
        u = s['units']
        for c in u.get('adm0', []):
            if c not in A0:
                E(f'{sid}: adm0 {c} not found')
            elif c in adm0_owner:
                E(f'adm0 {c} in both {adm0_owner[c]} and {sid}')
            else:
                adm0_owner[c] = sid
        for c in u.get('adm1', []):
            if c not in A1:
                E(f'{sid}: adm1 {c} not found')
            elif c in adm1_owner:
                E(f'adm1 {c} in both {adm1_owner[c]} and {sid}')
            else:
                adm1_owner[c] = sid
        for c in u.get('minus_adm1', []):
            if c not in A1:
                E(f'{sid}: minus_adm1 {c} not found')
            elif A1_OF[c] not in u.get('adm0', []):
                E(f'{sid}: minus_adm1 {c} belongs to {A1_OF[c]}, which {sid} does not list')
            minus_of[sid].add(c)
        clip = s.get('clip')
        if clip is not None:
            if not s.get('clip_within'):
                W(f'{sid}: clip without clip_within')
            for poly in clip:
                for ring in poly:
                    if len(ring) < 4 or ring[0] != ring[-1]:
                        E(f'{sid}: clip ring not closed ({len(ring)} pts)')
            for c in s.get('clip_within', []):
                if c not in split:
                    E(f'{sid}: clip_within {c} not declared in split_units')
        for a in s.get('alliances', []):
            if a not in {x['id'] for x in doc.get('alliances', [])}:
                E(f'{sid}: alliance {a} undefined')
    # every adm1 claimed: its adm0 must be split, or listed by another state that subtracts it
    for c, sid in adm1_owner.items():
        a = A1_OF[c]
        owner = adm0_owner.get(a)
        if a in split:
            continue
        if owner is None:
            continue  # whole country built from adm1 pieces; checked below
        if owner == sid:
            E(f'{sid}: lists adm1 {c} and its own adm0 {a}')
        elif c not in minus_of[owner]:
            E(f'adm1 {c} claimed by {sid} but {owner} holds {a} without minus_adm1 {c}')
    # every subtracted adm1 must go somewhere
    for sid, cs in minus_of.items():
        for c in cs:
            if c not in adm1_owner:
                E(f'{sid}: minus_adm1 {c} not claimed by any state (land would be lost)')
    # every adm0 accounted for
    for c in A0:
        if c in adm0_owner or c in split:
            continue
        pieces = [k for k, a in A1_OF.items() if a == c]
        if pieces and all(k in adm1_owner for k in pieces):
            continue
        missing = [k for k in pieces if k not in adm1_owner]
        E(f'adm0 {c} ({A0[c]["properties"]["NAME"]}) not assigned' + (f'; {len(missing)} adm1 pieces unclaimed' if pieces else ''))

    # ---------------------------------------------------------------- references and numbers
    for a in doc.get('alliances', []):
        if a.get('kind') not in AKIND:
            E(f'alliance {a["id"]}: kind {a.get("kind")!r}')
        for m in a.get('members', []) + a.get('associates', []):
            if m not in idset:
                E(f'alliance {a["id"]}: member {m} unknown')
    for r in doc.get('trade_routes', []):
        for end in ('from', 'to'):
            v = r.get(end)
            if isinstance(v, str) and v not in idset:
                E(f'route {r["id"]}: {end} {v} unknown')
            if isinstance(v, list) and len(v) != 2:
                E(f'route {r["id"]}: {end} not [lon, lat]')
        if r.get('volume') not in VOL:
            E(f'route {r["id"]}: volume')
        for p in r.get('via', []):
            if not (-180 <= p[0] <= 180 and -90 <= p[1] <= 90):
                E(f'route {r["id"]}: via point {p} out of range (must be [lon, lat])')
    for m in doc.get('military', []):
        if m['state'] not in idset:
            E(f'military: state {m["state"]} unknown')
    tot = round(sum(s['population_m'] for s in states), 1)
    if abs(tot - doc.get('world_population_m', -1)) > 0.05:
        E(f'population sum {tot} != world_population_m {doc.get("world_population_m")}')
    for gname, g in doc.get('groupings', {}).items():
        sm = round(sum(s['population_m'] for s in states if s['id'] in g['members']), 2)
        if abs(sm - g['population_m']) > 0.01:
            E(f'grouping {gname}: members sum {sm} != {g["population_m"]}')
    share = sum(s['trade_share_pct'] or 0 for s in states)
    if share > 100:
        E(f'trade shares sum {share} > 100')

    print(f'{len(states)} states; world population {tot} M; adm0 assigned {len(adm0_owner)} + split {len(split)}; '
          f'adm1 claimed {len(adm1_owner)}')
    if geom:
        geometry_checks(doc, A0, A1, A1_OF, adm0_owner, adm1_owner)


def resolve(doc, A0=None, A1=None):
    """Resolve every state's land as shapely geometry (dict id -> geometry), following doc['territory_rule']."""
    if A0 is None:
        A0 = {f['properties']['ADM0_A3']: f for f in json.load(open(os.path.join(DATA, 'ne_50m_admin_0_countries.geojson')))['features']}
        A1 = {f['properties']['adm1_code']: f for f in json.load(open(os.path.join(DATA, 'ne_10m_admin_1_states_provinces.geojson')))['features']}
    A1_OF = {k: f['properties']['adm0_a3'] for k, f in A1.items()}
    from shapely.geometry import shape, Point, MultiPolygon, Polygon
    from shapely.ops import unary_union
    from shapely import make_valid
    from shapely.strtree import STRtree
    states = doc['states']
    split = set(doc.get('split_units', {}))
    lakes = json.load(open(os.path.join(DATA, 'ne_50m_lakes.geojson')))['features']
    big_lakes = unary_union([make_valid(shape(f['geometry'])) for f in lakes if shape(f['geometry']).area > 0.3])
    cache = {}

    # resolution rule: every country uses its 50m outline; an adm1 piece is its 10m shape clipped to that outline
    def a0(c):
        k = ('0', c)
        if k not in cache:
            cache[k] = make_valid(shape(A0[c]['geometry'])).buffer(0)
        return cache[k]

    def a1(c):
        if c not in cache:
            g = make_valid(shape(A1[c]['geometry'])).buffer(0)
            par = A1_OF[c]
            cache[c] = g.intersection(a0(par)) if par in A0 else g
        return cache[c]

    geoms = {}
    taken = None
    for s in states:
        u = s['units']
        parts = [a0(c) for c in u.get('adm0', [])] + [a1(c) for c in u.get('adm1', [])]
        g = unary_union(parts) if parts else None
        if g is not None and u.get('minus_adm1'):
            g = g.difference(unary_union([a1(c) for c in u['minus_adm1']]))
        if s.get('clip'):
            clip = MultiPolygon([Polygon(p[0], p[1:]) for p in s['clip']]).buffer(0)
            base = unary_union([a0(c) for c in s.get('clip_within', [])]).difference(big_lakes)
            cg = base.intersection(clip)
            if taken is not None:
                cg = cg.difference(taken)
            taken = cg if taken is None else unary_union([taken, cg])
            g = cg if g is None else unary_union([g, cg])
        geoms[s['id']] = g if g is not None else Polygon()
    return geoms, big_lakes, a0


def geometry_checks(doc, A0, A1, A1_OF, adm0_owner, adm1_owner):
    from shapely.geometry import Point
    from shapely.ops import unary_union
    from shapely.strtree import STRtree
    states = doc['states']
    split = set(doc.get('split_units', {}))
    geoms, big_lakes, a0 = resolve(doc, A0, A1)
    # overlaps
    keys = list(geoms)
    arr = [geoms[k] for k in keys]
    tree = STRtree(arr)
    big = []
    for i, k in enumerate(keys):
        for j in tree.query(arr[i]):
            if j <= i:
                continue
            ov = arr[i].intersection(arr[j])
            a = km2(ov)
            if a <= 20:
                continue
            # mean width of the overlap: thin bands along a border are 10m/50m resolution slivers, not design errors
            per = ov.length * 111.32 * math.cos(math.radians(ov.centroid.y)) if not ov.is_empty else 1
            width = 2 * a / max(per, 1e-9)
            if width > 4 and a > 300:
                big.append((round(a), k, keys[j]))
            elif width > 4:
                W(f'overlap {k} / {keys[j]} {a:.0f} km2, {width:.1f} km wide')
    for a, k1, k2 in sorted(big, reverse=True):
        E(f'overlap {k1} / {k2} {a} km2')
    # coverage per adm0
    allg = unary_union(arr)
    for c in A0:
        land = a0(c)
        if c in split:
            land = land.difference(big_lakes)
        miss = km2(land.difference(allg))
        tot = km2(land)
        if miss > 300 and miss > 0.002 * tot:
            E(f'{c}: {miss:.0f} km2 of {tot:.0f} not covered by any state')
    # capitals
    for s in states:
        cap = s.get('capital')
        if not cap or geoms[s['id']].is_empty:
            continue
        p = Point(cap['lon'], cap['lat'])
        d = geoms[s['id']].distance(p)
        if d > 0.05:
            W(f'{s["id"]}: capital {cap["name"]} lies {d:.2f} deg outside its state')
    areas = sorted(((km2(g), k) for k, g in geoms.items()), reverse=True)
    print('largest:', ', '.join(f'{k} {a/1e6:.2f} M km2' for a, k in areas[:6]))
    print('land assigned:', round(sum(a for a, _ in areas) / 1e6, 2), 'M km2')


def validate_city(path, max_height=None, stations=None, pop_k=None):
    """city_plan.json: rings closed and valid, districts do not overlap, totals, height cap, station count."""
    from shapely.geometry import Polygon
    d = json.load(open(path, encoding='utf-8'))
    polys = {}
    for x in d['districts'] + d['water'] + [d['sacred_zone']]:
        r = x['ring']
        if len(r) < 4 or r[0] != r[-1]:
            E(f'city: ring of {x["name"]} not closed')
        g = Polygon(r)
        if not g.is_valid:
            E(f'city: ring of {x["name"]} invalid')
        if x in d['districts']:
            polys[x['name']] = g
    names = list(polys)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            ov = polys[a].intersection(polys[b]).area * 111.2 * 81.37
            if ov > 0.01:
                E(f'city: districts {a} and {b} overlap {ov:.2f} km2')
    tot = sum(x['pop_k'] for x in d['districts'])
    if pop_k and tot != pop_k:
        E(f'city: district population {tot}k != {pop_k}k')
    for x in d['districts']:
        if max_height and x['height_m'] > max_height:
            E(f'city: {x["name"]} height {x["height_m"]} m over cap {max_height}')
    lake = [w for w in d['water'] if w['kind'] == 'lake']
    sz = Polygon(d['sacred_zone']['ring'])
    if any(Polygon(w['ring']).intersects(sz) for w in lake):
        E('city: sacred zone touches the lake')
    if stations:
        for ln in d['transit']['lines']:
            if ln['id'] == stations[0] and len(ln['stations']) != stations[1]:
                E(f'city: line {ln["id"]} has {len(ln["stations"])} stations, canon {stations[1]}')
    print(f'city: {len(d["districts"])} districts, population {tot}k, {len(d["landmarks"])} landmarks, '
          f'{len(d["transit"]["lines"])} lines')


if __name__ == '__main__':
    if '--city' in sys.argv:  # e.g. --city canon/haudenosaunee/city_plan.json 22 corridor:14 1600
        i = sys.argv.index('--city')
        line, n = sys.argv[i + 3].split(':')
        validate_city(sys.argv[i + 1], float(sys.argv[i + 2]), (line, int(n)), int(sys.argv[i + 4]))
    main(sys.argv[1], '--geom' in sys.argv)
    for w in warn:
        print('WARN', w)
    for e in err:
        print('ERROR', e)
    print(f'{len(err)} errors, {len(warn)} warnings')
    sys.exit(1 if err else 0)
