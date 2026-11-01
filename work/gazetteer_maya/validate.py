"""Validate canon/maya/world_states.json and canon/maya/city_plan.json.

Checks: every Natural Earth code exists; every adm0 unit in exactly one top-level state; adm1 assignments and splits
consistent (a unit given away is in the owner's minus_adm1; split rings complementary); no overlaps between states;
the ten kingdoms tile the League; populations sum; references valid; trade shares match canon; rings closed;
city districts tile without overlaps and sum to canon figures.
Run: python work/gazetteer_maya/validate.py   (needs shapely)
"""
import json, os, sys, math, warnings
warnings.filterwarnings('ignore')
from shapely.geometry import shape, Polygon, LineString, Point
from shapely.ops import unary_union
from shapely import STRtree

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
D = os.path.join(ROOT, 'maps', 'data')
ERR, WARN = [], []


def err(m): ERR.append(m)


def warn(m): WARN.append(m)


def km2(g):
    """approximate equal-area (sinusoidal) area in km2"""
    from shapely import transform
    import numpy as np

    def f(c):
        c = np.array(c, dtype=float)
        return np.column_stack([c[:, 0] * 111.32 * np.cos(np.radians(c[:, 1])), c[:, 1] * 110.57])
    return transform(g, f).area


A0 = {f['properties']['ADM0_A3']: shape(f['geometry']) for f in
      json.load(open(os.path.join(D, 'ne_50m_admin_0_countries.geojson')))['features']}
A1, A1_ADM0 = {}, {}
for f in json.load(open(os.path.join(D, 'ne_10m_admin_1_states_provinces.geojson')))['features']:
    p = f['properties']
    A1[p['adm1_code']] = shape(f['geometry']).buffer(0)
    A1_ADM0[p['adm1_code']] = p['adm0_a3']

W = json.load(open(os.path.join(ROOT, 'canon', 'maya', 'world_states.json')))
S = {s['id']: s for s in W['states']}
if len(S) != len(W['states']):
    err('duplicate state ids')
top = [s for s in W['states'] if not s.get('parent')]
kings = [s for s in W['states'] if s.get('parent')]


def closed_ring(r, where):
    if len(r) < 4 or r[0] != r[-1]:
        err(f'ring not closed: {where}')
    return Polygon(r).buffer(0)


def geom(s):
    """(union(adm0) - union(minus_adm1)) + union(adm1) + union(unit ∩ ring for adm1_parts)"""
    u = s['units']
    base = []
    for c in u.get('adm0', []):
        if c not in A0:
            err(f"{s['id']}: adm0 {c} missing"); continue
        base.append(A0[c])
    g = unary_union(base).buffer(0) if base else Polygon()
    for c in u.get('minus_adm1', []):
        if c not in A1:
            err(f"{s['id']}: minus_adm1 {c} missing")
    minus = [A1[c] for c in u.get('minus_adm1', []) if c in A1]
    if minus and not g.is_empty:
        g = g.difference(unary_union(minus).buffer(1e-9))
    parts = [g]
    for c in u.get('adm1', []):
        if c not in A1:
            err(f"{s['id']}: adm1 {c} missing"); continue
        parts.append(A1[c])
    for p in u.get('adm1_parts', []):
        if p['code'] not in A1:
            err(f"{s['id']}: adm1 part {p['code']} missing"); continue
        parts.append(A1[p['code']].intersection(closed_ring(p['ring'], f"{s['id']} {p['code']}")))
    return unary_union(parts).buffer(0)


# ---------------------------------------------------------------- 1. adm0 ownership (top level)
owner = {}
for s in top:
    for c in s['units'].get('adm0', []):
        if c in owner:
            err(f'adm0 {c} in two states: {owner[c]} and {s["id"]}')
        owner[c] = s['id']
_adm1_all = {c for s in top for c in s['units'].get('adm1', [])}
# an adm0 held by no state is fine when every one of its adm1 units is given out whole (Upper Volta, 1 Nov 2026)
missing = sorted(c for c in set(A0) - set(owner)
                 if not (any(A1_ADM0.get(k) == c for k in A1_ADM0) and
                         all(k in _adm1_all for k, a in A1_ADM0.items() if a == c)))
if missing:
    err(f'adm0 units in no state: {missing}')

# ---------------------------------------------------------------- 2. adm1 assignments and splits (top level)
whole, partial = {}, {}
for s in top:
    for c in s['units'].get('adm1', []):
        if c in whole:
            err(f'adm1 {c} wholly in two states')
        whole[c] = s['id']
    for p in s['units'].get('adm1_parts', []):
        partial.setdefault(p['code'], []).append((s['id'], p['ring']))
minus_by = {}
for s in top:
    for c in s['units'].get('minus_adm1', []):
        minus_by.setdefault(c, []).append(s['id'])
for c in set(whole) | set(partial):
    o = owner.get(A1_ADM0.get(c))
    receivers = ([whole[c]] if c in whole else []) + [x for x, _ in partial.get(c, [])]
    if c in whole and c in partial:
        err(f'adm1 {c} both whole and split')
    if o is not None and any(r != o for r in receivers) and o not in minus_by.get(c, []):   # o None: adm0 owned by nobody (Upper Volta)
        err(f'adm1 {c} given away by {o} but not in its minus_adm1')
for c, lst in partial.items():
    unit = A1[c]
    ua = km2(unit)
    pieces = [unit.intersection(Polygon(r).buffer(0)) for _, r in lst]
    tot = sum(km2(p) for p in pieces)
    ov = 0
    for i in range(len(pieces)):
        for j in range(i + 1, len(pieces)):
            ov += km2(pieces[i].intersection(pieces[j]))
    if abs(tot - ua) / ua > 0.002 or ov / ua > 0.002:
        err(f'split {c}: parts {tot:.0f} vs unit {ua:.0f} km2, overlap {ov:.0f}')
for c, ids in minus_by.items():
    if c not in whole and c not in partial:
        warn(f'adm1 {c} removed by {ids} but given to no state (sea/void)')

# ---------------------------------------------------------------- 3. geometry: overlaps and coverage
G = {s['id']: geom(s) for s in W['states']}
ids = [s['id'] for s in top]
geoms = [G[i] for i in ids]
tree = STRtree(geoms)
worst = []
for a, g in enumerate(geoms):
    for b in tree.query(g):
        if b <= a:
            continue
        inter = g.intersection(geoms[b])
        if inter.is_empty:
            continue
        ar = km2(inter)
        if ar > 1:
            worst.append((ar, ids[a], ids[b]))
worst.sort(reverse=True)
for ar, x, y in worst:
    (err if ar > 300 else warn)(f'overlap {x} / {y}: {ar:.0f} km2 (50m vs 10m coastline slivers below 300 km2 are warnings)')
world = unary_union(list(A0.values()))
cover = unary_union(geoms)
gap = km2(world.difference(cover))
if gap > 2000:
    err(f'uncovered land {gap:.0f} km2')
else:
    print(f'coverage: uncovered land {gap:.0f} km2 (resolution slivers)')

# ---------------------------------------------------------------- 4. kingdoms tile the League
L = G['maya_league']
ku = unary_union([G[k['id']] for k in kings])
la, kua = km2(L), km2(ku)
diff = km2(L.symmetric_difference(ku))
print(f'League {la:.0f} km2; kingdoms {kua:.0f} km2; symmetric difference {diff:.0f} km2')
if diff / la > 0.01:
    err('kingdoms do not tile the League')
for i, a in enumerate(kings):
    if a['parent'] not in S:
        err(f"{a['id']}: parent missing")
    for b in kings[i + 1:]:
        ov = km2(G[a['id']].intersection(G[b['id']]))
        if ov > 1:
            err(f"kingdom overlap {a['id']} / {b['id']}: {ov:.0f} km2")
for k in kings:
    print(f"  {k['name']:<14} {km2(G[k['id']]):>8.0f} km2  {k['population_m']:>5} M  seats {k.get('council_seats')}")
    if k['capital'] and not G[k['id']].buffer(0.05).contains(Point(k['capital']['lon'], k['capital']['lat'])):
        err(f"{k['id']}: seat city outside its kingdom")

# ---------------------------------------------------------------- 5. populations, references, trade
ksum = round(sum(k['population_m'] for k in kings), 2)
if abs(ksum - S['maya_league']['population_m']) > 0.01:
    err(f'kingdom populations {ksum} != League {S["maya_league"]["population_m"]}')
seats = sum(k.get('council_seats', 0) for k in kings)
if seats != S['maya_league'].get('council_seats'):
    err(f'council seats {seats} != {S["maya_league"].get("council_seats")}')
wsum = round(sum(s['population_m'] for s in top), 0)
if abs(wsum - W['world_population_m']) > 1:
    err(f'world population {wsum} != stated {W["world_population_m"]}')
for s in W['states']:
    for f in ('id', 'name', 'kind', 'units', 'population_m', 'government', 'relation', 'note', 'tag'):
        if f not in s:
            err(f'{s.get("id")}: missing {f}')
    if s['tag'] not in ('A', 'AD', 'I'):
        err(f'{s["id"]}: bad tag')
    if s['relation'] not in ('self', 'ally', 'partner', 'neutral', 'rival', 'hostile'):
        err(f'{s["id"]}: bad relation')
    for a in s['alliances']:
        if a not in {x['id'] for x in W['alliances']}:
            err(f'{s["id"]}: unknown alliance {a}')
    c = s.get('capital')
    if c and s.get('kind') != 'stateless region' and not G[s['id']].buffer(0.3).contains(Point(c['lon'], c['lat'])):
        warn(f"{s['id']}: capital {c['name']} not inside its territory (check)")
for a in W['alliances']:
    for m in a['members']:
        if m not in S:
            err(f'alliance {a["id"]}: unknown member {m}')
for t in W['trade_routes']:
    for e in ('from', 'to'):
        v = t[e]
        if isinstance(v, str) and v not in S:
            err(f'route {t["id"]}: unknown {e} {v}')
for m in W['military']:
    if m['state'] not in S:
        err(f'military: unknown state {m["state"]}')
tr = {s['id']: s['trade_share_pct'] or 0 for s in top}
canon = {'mexico': 24, 'columbia': 22, 'china': 15, 'brazil': 9, 'isthmian_union': 4}
for k, v in canon.items():
    if tr[k] != v:
        err(f'trade share {k} {tr[k]} != canon {v}')
ae = [m for a in W['alliances'] if a['id'] == 'atlantic_europe' for m in a['members']]
if abs(sum(tr[m] for m in ae) - 11) > 0.01:
    err(f'Atlantic Europe trade {sum(tr[m] for m in ae)} != 11')
carib = ['cuba', 'haiti', 'dominican_republic', 'jamaica', 'puerto_rico', 'bahamas', 'eastern_caribbean_federation']
if abs(sum(tr[m] for m in carib) - 9) > 0.01:
    err('Caribbean trade != 9')
if sum(tr.values()) > 100.001 or max(tr.values()) > 25:
    err('trade shares exceed 100 or the 25 % three-hands cap')
print(f'world population {wsum:.0f} M; League {S["maya_league"]["population_m"]} M = kingdoms {ksum}; seats {seats}; '
      f'trade assigned {sum(tr.values()):.1f} %')

# ---------------------------------------------------------------- 6. city plan
CP = os.path.join(ROOT, 'canon', 'maya', 'city_plan.json')
if os.path.exists(CP):
    C = json.load(open(CP))
    canon_d = {"T'Hó": (300, 25), "K'iwik": (240, 15), 'Chuburná': (420, 45), 'Itzimná': (600, 60),
               'Cholul': (450, 70), 'Temozón': (300, 90), 'Caucel': (900, 110), 'Kanasín': (1050, 85),
               'Umán': (620, 110), 'Tecoh': (380, 150), 'Komchén-Dzibilchaltún': (400, 120), 'Chicxulub': (340, 120)}
    dg = {}
    for d in C['districts']:
        dg[d['name']] = closed_ring(d['ring'], 'district ' + d['name'])
        a = km2(dg[d['name']])
        cp, ca = canon_d.get(d['name'], (None, None))
        if cp is None:
            err(f'district {d["name"]} not in canon')
            continue
        if d['pop_k'] != cp:
            err(f'district {d["name"]} pop {d["pop_k"]} != canon {cp}')
        if abs(a - ca) / ca > 0.03:
            err(f'district {d["name"]} area {a:.1f} vs canon {ca}')
        if d['height_m'] > 100:
            err(f'district {d["name"]} height over the 25-storey cap')
    if sum(d['pop_k'] for d in C['districts']) != 6000:
        err('district populations do not sum to 6,000k')
    names = list(dg)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            ov = km2(dg[a].intersection(dg[b]))
            if ov > 0.05:
                err(f'district overlap {a} / {b}: {ov:.2f} km2')
    foot = unary_union(list(dg.values()))
    print(f'city footprint {km2(foot):.0f} km2 in {len(dg)} districts; '
          f'{sum(d["pop_k"] for d in C["districts"])}k people')
    sz = closed_ring(C['sacred_zone']['ring'], 'sacred zone')
    if not dg["T'Hó"].contains(sz):
        err('sacred zone not inside T\'Hó')
    for w in C['water']:
        closed_ring(w['ring'], 'water ' + w['name'])
    for lm in C['landmarks']:
        if not foot.buffer(0.01).contains(Point(lm['lon'], lm['lat'])):
            warn(f'landmark outside footprint: {lm["name"]}')
        if lm.get('height_m', 0) > 100:
            err(f'landmark over cap: {lm["name"]}')
    metro = [l for l in C['transit']['lines'] if l.get('service') == 'metro']
    if len(metro) != 7:
        err(f'{len(metro)} metro lines, canon 7')

    def llen(l):
        pts = [(s['lon'], s['lat']) for s in l['stations']]
        return sum(math.hypot((b[0] - a[0]) * 111.32 * math.cos(math.radians(a[1])), (b[1] - a[1]) * 110.57)
                   for a, b in zip(pts, pts[1:])) + (math.hypot(
            (pts[0][0] - pts[-1][0]) * 103.9, (pts[0][1] - pts[-1][1]) * 110.57) if l.get('loop') else 0)
    tot = sum(llen(l) for l in metro)
    print(f'metro: {len(metro)} lines, {tot:.0f} km (station to station), '
          f'{len({s["name"] for l in metro for s in l["stations"]})} stations')
    if abs(tot - 240) > 20:
        err(f'metro length {tot:.0f} km vs canon ~240')
    for l in C['transit']['lines']:
        for s in l['stations']:
            if not foot.buffer(0.02).contains(Point(s['lon'], s['lat'])) and l.get('service') == 'metro':
                err(f'station outside footprint: {l["id"]} {s["name"]}')
    iz = [l['id'] for l in metro if any(s['name'] == 'Itzimná interchange' for s in l['stations'])]
    if len(iz) != 4:
        err(f'Itzimná serves {len(iz)} metro lines, canon 4')

print('\nWARNINGS:', len(WARN))
for w in WARN[:40]:
    print('  -', w)
print('ERRORS:', len(ERR))
for e in ERR:
    print('  -', e)
sys.exit(1 if ERR else 0)
