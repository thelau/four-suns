"""Validate a world's gazetteer data (docs/16-world-gazetteer-spec.md).

    python3 scripts/validate_gazetteer.py inca        # canon/inca/world_states.json + canon/inca/city_plan.json

Checks (world_states.json): every adm0 / adm1 / minus_adm1 / clip code exists in Natural Earth; every unit has exactly
one owner (adm0 owners, explicit adm1, minus lists claimed by exactly one other state); every inhabited Natural Earth
unit is covered; clips are closed rings that cut a real part of their `from` unit; capitals fall in their own territory;
populations add up to world_population_m; alliances, routes and military refer to real states; trade shares sum to 100.
Checks (city_plan.json): rings closed and valid; districts do not overlap; population and area totals against the plan's
own `canon_checks`; heights within caps; one sacred zone; station counts and line lengths per `canon_checks`.
Needs shapely (pip install shapely). Exit code 1 on any error."""
import json, math, os, sys
from collections import defaultdict

from shapely.geometry import shape, Point, Polygon, LineString
from shapely.ops import unary_union

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'maps', 'src'))
import wkgeo  # noqa: E402  (the map kit's shared territory resolver)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'maps', 'data')
ERR, WARN = [], []


def err(m):
    ERR.append(m)


def warn(m):
    WARN.append(m)


def sinus_area_km2(g):
    """Equal-area (sinusoidal) area of a lon/lat geometry, km2."""
    R = 6371.0088

    def ring_area(coords):
        pts = [(math.radians(x) * R * math.cos(math.radians(y)), math.radians(y) * R) for x, y in coords]
        return abs(sum(pts[i][0] * pts[i + 1][1] - pts[i + 1][0] * pts[i][1] for i in range(len(pts) - 1))) / 2

    polys = getattr(g, 'geoms', [g])
    tot = 0.0
    for p in polys:
        if p.is_empty or p.geom_type != 'Polygon':
            continue
        tot += ring_area(list(p.exterior.coords)) - sum(ring_area(list(i.coords)) for i in p.interiors)
    return tot


def ring_ok(ring, what):
    if not isinstance(ring, list) or len(ring) < 4:
        err(f'{what}: ring has fewer than 4 points'); return None
    if ring[0] != ring[-1]:
        err(f'{what}: ring not closed (first {ring[0]} != last {ring[-1]})'); return None
    for p in ring:
        if not (-180 <= p[0] <= 180 and -90 <= p[1] <= 90):
            err(f'{what}: bad coordinate {p}'); return None
    poly = Polygon(ring)
    if not poly.is_valid:
        err(f'{what}: ring self-intersects'); return None
    return poly


def load_ne():
    a0 = json.load(open(os.path.join(DATA, 'ne_50m_admin_0_countries.geojson'), encoding='utf-8'))
    a1 = json.load(open(os.path.join(DATA, 'ne_10m_admin_1_states_provinces.geojson'), encoding='utf-8'))
    g0 = {f['properties']['ADM0_A3']: shape(f['geometry']).buffer(0) for f in a0['features']}
    pop0 = {f['properties']['ADM0_A3']: f['properties'].get('POP_EST') or 0 for f in a0['features']}
    g1, c1 = {}, {}
    for f in a1['features']:
        p = f['properties']
        g1[p['adm1_code']] = shape(f['geometry']).buffer(0)
        c1[p['adm1_code']] = p['adm0_a3']
    return g0, pop0, g1, c1


def validate_world(path, g0, pop0, g1, c1):
    W = json.load(open(path, encoding='utf-8'))
    # member kingdoms (Maya) subdivide their parent; they are checked against it, not as world states
    kingdoms = [s for s in W['states'] if s.get('kind') == 'member kingdom']
    states = [s for s in W['states'] if s.get('kind') != 'member kingdom']
    ids = [s['id'] for s in states]
    if len(ids) != len(set(ids)):
        err('duplicate state ids')
    by_country = defaultdict(list)
    for code, c in c1.items():
        by_country[c].append(code)
    owner0, owner1 = {}, {}
    # pass 1: adm0 owners
    for s in states:
        u = s['units']
        for c in u.get('adm0', []):
            if c not in g0:
                err(f"{s['id']}: adm0 {c} not in Natural Earth 50m")
            elif c in owner0:
                err(f"adm0 {c} in two states: {owner0[c]} and {s['id']}")
            else:
                owner0[c] = s['id']
        for m in u.get('minus_adm1', []):
            if m not in c1:
                err(f"{s['id']}: minus_adm1 {m} not in Natural Earth 10m")
            elif c1[m] not in u.get('adm0', []):
                err(f"{s['id']}: minus_adm1 {m} belongs to {c1[m]}, which this state does not hold as adm0")
    # pass 2: adm1 default owners from adm0
    minus = {m: s['id'] for s in states for m in s['units'].get('minus_adm1', [])}
    for c, sid in owner0.items():
        for code in by_country.get(c, []):
            if code not in minus:
                owner1[code] = sid
    # pass 3: explicit adm1
    for s in states:
        for code in s['units'].get('adm1', []):
            if code not in c1:
                err(f"{s['id']}: adm1 {code} not in Natural Earth 10m"); continue
            if code in owner1:
                err(f"adm1 {code} in two states: {owner1[code]} and {s['id']}"); continue
            if code in minus and minus[code] == s['id']:
                err(f"{s['id']}: adm1 {code} both removed and added"); continue
            owner1[code] = s['id']
    split_codes = {pt['code'] for s in states for pt in (s['units'].get('adm1_parts') or [])}
    for m, sid in minus.items():
        if m not in owner1 and m not in split_codes:
            err(f'minus_adm1 {m} (removed by {sid}) is claimed by no state')
    # coverage
    part_codes = {pt['code'] for s in states for pt in (s['units'].get('adm1_parts') or [])}
    for pt_code in part_codes:
        if pt_code not in c1:
            err(f'adm1_parts unit {pt_code} not in Natural Earth 10m')
        else:
            owner1.setdefault(pt_code, '(split by adm1_parts)')
    within = {a3 for s in states for a3 in (s.get('clip_within') or [])}
    for code, a3 in c1.items():
        if a3 in within and code not in owner1:
            owner1[code] = '(clip_within)'
    for code, a3 in c1.items():
        if code not in owner1 and a3 not in g0:
            warn(f'adm1 {code} ({a3}) has no 50m country; the resolver gives it to the state it touches most')
            owner1[code] = '(orphan)'
    for c in g0:
        if c in owner0:
            continue
        units = by_country.get(c, [])
        if not units:
            err(f'adm0 {c} has no owner and no adm1 units')
            continue
        miss = [u for u in units if u not in owner1]
        if miss:
            err(f'adm0 {c} ({pop0.get(c)} people in our world) not covered: unowned adm1 {miss[:6]}')
    for code in c1:
        if code not in owner1:
            err(f'adm1 {code} ({c1[code]}) has no owner')
    # geometry per state: the shared resolver of the map kit (maps/src/wkgeo.py, every dialect)
    geoms, _own = wkgeo.resolve(W)
    for s in states:
        cl = s.get('clip') or []
        if cl and isinstance(cl, list) and isinstance(cl[0], dict):
            for k, c in enumerate(cl):
                what = f"{s['id']} clip {k} from {c.get('from')}"
                poly = ring_ok(c.get('ring'), what)
                src = c.get('from')
                if src not in owner1:
                    err(f'{what}: from-unit unknown or unowned'); continue
                if owner1[src] == s['id']:
                    err(f'{what}: from-unit is already this state\'s'); continue
                if poly is None:
                    continue
                piece = g1[src].intersection(poly)
                a_piece, a_unit = sinus_area_km2(piece), sinus_area_km2(g1[src])
                if a_piece <= 0 or a_piece >= a_unit * 0.999:
                    err(f'{what}: clip takes {a_piece:.0f} of {a_unit:.0f} km2 (must be a real part)')
                else:
                    print(f'  clip {what}: takes {a_piece:,.0f} km2 of {a_unit:,.0f} km2 ({100 * a_piece / a_unit:.0f} %)')
        elif cl and not s.get('clip_within'):
            err(f"{s['id']}: polygon clip without clip_within")
    overlaps, gaps = wkgeo.check_tiling(geoms, min_km2=100.0)
    for a_, k1, k2 in overlaps:
        err(f'states {k1} and {k2} overlap by {a_:,} km2')
    for a_, x_, y_ in gaps:
        err(f'{a_:,} km2 of land near {x_}, {y_} belongs to no state')
    print(f'  tiling: {len(overlaps)} overlaps and {len(gaps)} gaps over 100 km2 (shared resolver)')
    # member kingdoms tile their parent
    if kingdoms:
        subs = wkgeo._subdivision_geoms(W, wkgeo.load_admin1(), _own, geoms)
        for par, divs in subs.items():
            kg = [d for d in divs if d.get('kingdom')]
            if not kg:
                continue
            A = sinus_area_km2(geoms[par])
            tot = sum(sinus_area_km2(d['geom']) for d in kg)
            for i, d in enumerate(kg):
                for e in kg[i + 1:]:
                    ov = sinus_area_km2(d['geom'].intersection(e['geom']))
                    if ov > 100:
                        err(f"kingdoms {d['id']} and {e['id']} overlap by {ov:,.0f} km2")
            if abs(tot - A) / A > 0.01:
                err(f'{par}: member kingdoms cover {tot:,.0f} of {A:,.0f} km2')
            print(f'  {par}: {len(kg)} member kingdoms cover {100 * tot / A:.1f} % of its land')
    # capitals
    for s in states:
        cap = s.get('capital')
        if not cap:
            if s['kind'] != 'stateless region':
                err(f"{s['id']}: no capital")
            continue
        d = geoms[s['id']].distance(Point(cap['lon'], cap['lat']))
        if d > 0.5:
            err(f"{s['id']}: capital {cap['name']} lies {d:.2f} deg outside the territory (lon/lat swapped?)")
        for oc in s.get('other_cities', []):
            d = geoms[s['id']].distance(Point(oc['lon'], oc['lat']))
            if d > 0.5:
                err(f"{s['id']}: city {oc['name']} lies {d:.2f} deg outside the territory")
    # numbers
    tot = round(sum(s['population_m'] for s in states), 1)
    if abs(tot - W.get('world_population_m', -1)) > 0.05:
        err(f"world_population_m {W.get('world_population_m')} != sum {tot}")
    for s in states:
        if s['population_m'] < 0 or (s['population_m'] == 0 and s['kind'] != 'stateless region'):
            err(f"{s['id']}: population {s['population_m']}")
        if s.get('tag') not in ('A', 'AD', 'I'):
            err(f"{s['id']}: tag {s.get('tag')}")
        if s.get('relation') not in ('self', 'ally', 'partner', 'neutral', 'rival', 'hostile'):
            err(f"{s['id']}: relation {s.get('relation')}")
    ts = sum(s.get('trade_share_pct') or 0 for s in states)
    if ts and abs(ts - 100) > 0.5:
        err(f'trade shares sum to {ts}, not 100')
    al_ids = {a['id'] for a in W.get('alliances', [])}
    for a in W.get('alliances', []):
        for k in ('members', 'associates', 'observers', 'dialogue_partners'):
            for m in a.get(k, []):
                if m not in ids:
                    err(f"alliance {a['id']}: {k} {m} is not a state")
    for s in states:
        for a in s.get('alliances', []):
            if a not in al_ids:
                err(f"{s['id']}: alliance {a} not defined")
    for r in W.get('trade_routes', []):
        for k in ('from', 'to'):
            v = r[k]
            if isinstance(v, str) and v not in ids:
                err(f"route {r['id']}: {k} {v} is not a state")
        for p in r.get('via', []):
            if not (-180 <= p[0] <= 180 and -90 <= p[1] <= 90):
                err(f"route {r['id']}: bad via {p}")
    for f in W.get('flashpoints', []):
        if not (-180 <= f['lon'] <= 180 and -90 <= f['lat'] <= 90):
            err(f"flashpoint {f['name']}: bad coordinates")
    for m in W.get('military', []):
        if m['state'] not in ids:
            err(f"military: {m['state']} is not a state")
        for b in m.get('bases', []):
            host = b.get('host', m['state'])     # a base on another state's land names its host (1 Nov 2026)
            if host not in ids:
                err(f"military {m['state']}: base {b['name']} host {host} is not a state"); continue
            d = geoms.get(host, Polygon()).distance(Point(b['lon'], b['lat']))
            if d > 0.5:
                err(f"military {m['state']}: base {b['name']} {d:.2f} deg outside {host}")
    # subdivisions (e.g. the four suyu): units owned by the state, clips partition split units, pieces tile the state
    for s in states:
        subs = s.get('subdivisions') or []
        if not subs:
            continue
        sid = s['id']
        own_units = {c for c, o in owner1.items() if o == sid}
        listed, clipped = [], []
        sgeoms = []
        for d in subs:
            parts = []
            for c in d.get('adm1', []):
                if c not in g1:
                    err(f"{sid}/{d['id']}: adm1 {c} not in Natural Earth"); continue
                if owner1.get(c) != sid:
                    err(f"{sid}/{d['id']}: adm1 {c} belongs to {owner1.get(c)}, not {sid}")
                listed.append(c); parts.append(g1[c])
            for k, cl in enumerate(d.get('clip') or []):
                poly = ring_ok(cl.get('ring'), f"{sid}/{d['id']} clip {k}")
                src = cl.get('from')
                if owner1.get(src) != sid:
                    err(f"{sid}/{d['id']}: clip from {src}, which is not {sid}'s"); continue
                clipped.append(src)
                if poly is not None:
                    parts.append(g1[src].intersection(poly))
            g = unary_union(parts).intersection(geoms[sid]) if parts else Polygon()
            sgeoms.append((d['id'], g))
        dup = {c for c in listed if listed.count(c) > 1} | (set(listed) & set(clipped))
        if dup:
            err(f"{sid}: subdivision units listed twice or both listed and clipped: {sorted(dup)}")
        miss = own_units - set(listed) - set(clipped)
        if miss:
            err(f"{sid}: units in no subdivision: {sorted(miss)}")
        A = sinus_area_km2(geoms[sid])
        tot_a = 0
        for i, (ia, ga) in enumerate(sgeoms):
            a_ = sinus_area_km2(ga); tot_a += a_
            for ib, gb in sgeoms[i + 1:]:
                ov = sinus_area_km2(ga.intersection(gb))
                if ov > 0.002 * min(a_, sinus_area_km2(gb)) + 50:
                    err(f"{sid}: subdivisions {ia} and {ib} overlap by {ov:,.0f} km2")
        if abs(tot_a - A) / A > 0.01:
            err(f"{sid}: subdivisions cover {tot_a:,.0f} of {A:,.0f} km2")
        ps = round(sum(d.get('population_m', 0) for d in subs), 2)
        if abs(ps - s['population_m']) > 0.05:
            err(f"{sid}: subdivision populations sum to {ps}, state {s['population_m']}")
        for (i_, g_), d in zip(sgeoms, subs):
            print(f"  subdivision {sid}/{i_}: {sinus_area_km2(g_) / 1e6:.2f} M km2, {d.get('population_m')} M, seats {d.get('seats')}")
    for s in states:
        cap = s.get('capital')
        if cap and 'pop_m' not in cap:
            warn(f"{s['id']}: capital without pop_m")
        for oc in s.get('other_cities', []):
            if 'pop_m' not in oc:
                warn(f"{s['id']}: city {oc['name']} without pop_m")
    # report
    print(f"world_states: {len(states)} states, world population {tot:,.1f} M, trade shares {ts}")
    focus = [s for s in states if s['kind'] == 'focus']
    for s in focus:
        a = sinus_area_km2(geoms[s['id']])
        print(f"  focus {s['id']}: area {a / 1e6:.2f} M km2, population {s['population_m']} M, density {s['population_m'] * 1e6 / a:.0f} /km2")
    return geoms


def validate_city(path):
    C = json.load(open(path, encoding='utf-8'))
    chk = C.get('canon_checks', {})
    lat0 = C['centre']['lat']
    kx, ky = 111.32 * math.cos(math.radians(lat0)), 110.57

    def km2(poly):
        return poly.area * kx * ky

    def km(coords):
        return sum(math.hypot((b[0] - a[0]) * kx, (b[1] - a[1]) * ky) for a, b in zip(coords[:-1], coords[1:]))

    polys = {}
    for d in C['districts']:
        p = ring_ok(d['ring'], f"district {d['id']}")
        if p is not None:
            polys[d['id']] = p
    ids = list(polys)
    for i in range(len(ids)):
        for j in range(i + 1, len(ids)):
            ov = km2(polys[ids[i]].intersection(polys[ids[j]]))
            if ov > 0.01:
                err(f'districts {ids[i]} and {ids[j]} overlap by {ov:.2f} km2')
    tot_pop = sum(d['pop_k'] for d in C['districts'])
    tot_area = sum(km2(p) for p in polys.values())
    print(f"city_plan {C['city']}: {len(C['districts'])} districts, {tot_pop:,} k people, {tot_area:.1f} km2 built")
    for d in C['districts']:
        a = km2(polys[d['id']]) if d['id'] in polys else 0
        tgt = d.get('area_km2')
        if tgt and d.get('terrace_km2'):      # statistical area = built footprint + unbuilt terrace gardens (Inca, 1 Nov 2026)
            tgt = round(tgt - d['terrace_km2'], 1)
        flag = ''
        if tgt and abs(a - tgt) / tgt > 0.15:
            flag = '  <-- off canon area by more than 15 %'
            warn(f"district {d['id']} {d['name']}: drawn {a:.1f} km2 vs canon {tgt}")
        basis = f"canon {d.get('area_km2')} (built {tgt} + terraces {d['terrace_km2']})" if d.get('terrace_km2') else f'canon {tgt}'
        print(f"  {d['id']:>4} {d['name'][:38]:<38} pop {d['pop_k']:>4} k  drawn {a:5.1f} km2  {basis}  h {d['height_m']} m{flag}")
        cap = chk.get('max_height_m')
        if cap and d['height_m'] > cap:
            err(f"district {d['id']}: height {d['height_m']} m above cap {cap}")
    if 'total_pop_k' in chk and tot_pop != chk['total_pop_k']:
        err(f"districts sum to {tot_pop} k, canon {chk['total_pop_k']} k")
    if 'built_km2' in chk and abs(tot_area - chk['built_km2']) / chk['built_km2'] > 0.1:
        err(f"built-up area {tot_area:.1f} km2 vs canon {chk['built_km2']} (more than 10 % off)")
    for k, v in chk.get('district_height_caps', {}).items():
        d = next((x for x in C['districts'] if x['id'] == k), None)
        if d and d['height_m'] > v:
            err(f'district {k}: height {d["height_m"]} above its cap {v}')
    sz = C.get('sacred_zone')
    if not sz or isinstance(sz, list):
        err('exactly one sacred_zone object is required')
    else:
        szp = ring_ok(sz['ring'], 'sacred zone')
        if szp is not None:
            print(f"  sacred zone {sz['name']}: {km2(szp) * 100:.1f} ha")
    for w in C.get('water', []):
        if 'ring' in w:
            ring_ok(w['ring'], f"water {w['name']}")
    env = unary_union(list(polys.values())).buffer(0.03)
    for l in C.get('landmarks', []):
        if not env.contains(Point(l['lon'], l['lat'])) and not l.get('outside_plan'):
            warn(f"landmark {l['name']} lies outside the plan area (mark outside_plan if intended)")
    modes = defaultdict(int)
    for line in C['transit']['lines']:
        modes[line['mode']] += 1
        coords = [(s['lon'], s['lat']) for s in line['stations']]
        L = km(line.get('path') or coords)
        print(f"  line {line['id']:<10} {line['mode']:<6} {len(line['stations']):>2} stations {L:5.1f} km  {line['name']}")
        lc = chk.get('lines', {}).get(line['id'], {})
        if 'stations' in lc and len(line['stations']) != lc['stations']:
            err(f"line {line['id']}: {len(line['stations'])} stations, canon {lc['stations']}")
        if 'length_km' in lc and abs(L - lc['length_km']) / lc['length_km'] > 0.12:
            err(f"line {line['id']}: {L:.1f} km, canon {lc['length_km']} km")
        for s in line['stations']:
            if not (-180 <= s['lon'] <= 180 and -90 <= s['lat'] <= 90):
                err(f"line {line['id']}: bad station {s['name']}")
            lim = chk.get('max_station_elev_m')
            if lim and s.get('elev_m') and s['elev_m'] > lim and 'portal' not in s['name'].lower():
                err(f"line {line['id']}: station {s['name']} at {s['elev_m']} m, above the {lim} m line")
    for m, n in chk.get('mode_counts', {}).items():
        if modes.get(m, 0) != n:
            err(f'{modes.get(m, 0)} {m} lines, canon {n}')
    if 'cable_km' in chk:
        Lc = sum(km(l.get('path') or [(s['lon'], s['lat']) for s in l['stations']])
                 for l in C['transit']['lines'] if l['mode'] == 'cable' and not l.get('freight'))
        print(f'  passenger cable network {Lc:.1f} km')
        if abs(Lc - chk['cable_km']) / chk['cable_km'] > 0.12:
            err(f"cable network {Lc:.1f} km, canon {chk['cable_km']} km")
    for line in C['transit']['lines']:
        if line['mode'] in ('rail', 'tram') and line.get('overhead_wire', False):
            err(f"line {line['id']}: overhead wire")


if __name__ == '__main__':
    w = sys.argv[1] if len(sys.argv) > 1 else 'inca'
    base = os.path.join(ROOT, 'canon', w)
    g0, pop0, g1, c1 = load_ne()
    if os.path.exists(os.path.join(base, 'world_states.json')):
        validate_world(os.path.join(base, 'world_states.json'), g0, pop0, g1, c1)
    if os.path.exists(os.path.join(base, 'city_plan.json')):
        validate_city(os.path.join(base, 'city_plan.json'))
    for m in WARN:
        print('WARN', m)
    for m in ERR:
        print('ERROR', m)
    print('OK' if not ERR else f'{len(ERR)} error(s)')
    sys.exit(1 if ERR else 0)
