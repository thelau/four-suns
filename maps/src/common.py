"""Shared geography and palette for the four maps."""
import os, sys
from shapely.geometry import box, Polygon
from shapely.ops import unary_union
from mapkit import Geo, poly

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
G = Geo(os.path.join(ROOT, 'cache', 'geo.pkl'))
OUT = os.path.join(ROOT, 'out')

CHINA_YELLOW = '#e3b93c'  # superseded: one China colour on all four maps
CHINA = '#c8452c'           # imperial vermilion, distinct from Tawantinsuyu ochre and Mexica jade
GOLD = '#c9a23a'
NEW_SPAIN = '#e2b48c'
SP_SOUTH = '#ecc9a4'
BRAZIL_PT = '#e8c3b0'
ENGLISH = '#b9cde3'
NEW_FRANCE = '#c3ccd6'
INDIG = '#cfe0c0'

US = lambda *n: G.st('USA', *n)
CA = lambda *n: G.st('CAN', *n)
MX = lambda *n: G.st('MEX', *n)

CENTRAL_AMERICA = ['GTM', 'BLZ', 'HND', 'SLV', 'NIC', 'CRI', 'PAN']
SOUTH_AMERICA = ['COL', 'VEN', 'GUY', 'SUR', 'ECU', 'PER', 'BOL', 'BRA', 'PRY', 'URY', 'ARG', 'CHL', 'FLK']
FR_GUIANA = G.c('FRA').intersection(box(-55, 1, -51, 6.5))
CARIB_COUNTRIES = ['CUB', 'HTI', 'DOM', 'JAM', 'PRI', 'BHS', 'TCA', 'CYM', 'ATG', 'BRB', 'DMA', 'GRD', 'KNA',
                   'LCA', 'VCT', 'TTO', 'AIA', 'MSR', 'VGB', 'VIR', 'BLM', 'MAF', 'SXM', 'ABW', 'CUW']
LESSER_ANTILLES_BOX = box(-65.4, 11.9, -59.3, 18.75)


def caribbean_all():
    gs = [G.c(c) for c in CARIB_COUNTRIES if _has(c)]
    gs.append(G.land.intersection(LESSER_ANTILLES_BOX))
    gs.append(G.land.intersection(box(-70.5, 11.9, -68.2, 12.7)))  # ABC islands (BES pieces)
    return unary_union(gs)


def _has(c):
    try:
        G.c(c)
        return True
    except KeyError:
        return False


def south_america_all():
    return unary_union([G.c(c) for c in SOUTH_AMERICA] + [FR_GUIANA])


def mexico_central_america():
    return unary_union([G.c('MEX')] + [G.c(c) for c in CENTRAL_AMERICA])


def china():
    return unary_union([G.c('CHN'), G.c('HKG'), G.c('MAC')])


def north_america_all():
    return unary_union([G.c('USA').intersection(box(-180, 15, -50, 75)), G.c('CAN'), G.c('SPM')])


# English colonies: thin coastal strip Massachusetts -> Virginia incl. Manhattan & Long Island
ENGLISH_STRIP = poly((-70.8, 42.95), (-71.5, 42.75), (-72.25, 42.45), (-72.6, 41.95), (-73.1, 41.55),
                     (-73.55, 41.25), (-73.9, 41.05), (-74.03, 40.88), (-74.12, 40.64), (-74.32, 40.42),
                     (-74.45, 40.0), (-74.65, 39.55), (-74.95, 39.05), (-75.35, 38.95), (-75.65, 38.75),
                     (-76.2, 38.95), (-76.65, 39.05), (-76.8, 38.7), (-77.2, 38.35), (-77.5, 37.55),
                     (-77.2, 37.1), (-76.9, 36.55), (-75.0, 36.4), (-73.0, 39.5), (-69.5, 41.0), (-69.8, 43.1))
# New France: St Lawrence valley Montreal -> Quebec City and the Gaspe
NEW_FRANCE_POLY = poly((-74.45, 45.25), (-74.0, 45.85), (-73.3, 46.25), (-72.3, 46.75), (-71.4, 47.15),
                       (-70.4, 47.65), (-69.6, 48.35), (-68.6, 48.95), (-67.0, 49.4), (-64.0, 49.4),
                       (-64.0, 48.0), (-65.9, 47.95), (-67.3, 48.0), (-68.6, 47.75), (-69.7, 47.25),
                       (-70.9, 46.6), (-72.0, 46.05), (-73.0, 45.55), (-73.9, 45.05))


def english_colonies():
    return north_america_all().intersection(ENGLISH_STRIP)


def new_france():
    return CA('Québec').intersection(NEW_FRANCE_POLY)


# broader coastal strip used at world/continental scale (maps 2 and 3)
ENGLISH_STRIP_WIDE = poly((-69.6, 44.6), (-70.6, 44.0), (-71.6, 43.1), (-72.6, 42.4), (-73.6, 41.7), (-74.4, 41.2),
                          (-75.1, 40.6), (-75.9, 40.0), (-76.9, 39.4), (-77.6, 38.6), (-77.9, 37.6), (-78.0, 36.6),
                          (-78.4, 35.5), (-79.2, 34.6), (-79.8, 33.6), (-78.0, 32.5), (-74.0, 35.0),
                          (-72.0, 40.0), (-68.5, 42.0), (-68.0, 44.6))


def english_colonies_wide():
    return north_america_all().intersection(ENGLISH_STRIP_WIDE)


BRAZIL_COAST = poly((-52.0, 0.8), (-49.5, -2.5), (-47.0, -5.5), (-43.5, -7.5), (-41.5, -10.5), (-42.5, -14.5),
                    (-44.5, -18.5), (-47.5, -21.5), (-50.0, -24.5), (-52.5, -28.0), (-55.0, -31.0), (-58.6, -33.6),
                    (-58.6, -36.0), (-30.0, -36.0), (-30.0, 6.0), (-52.0, 6.0))


# ---------------------------------------------------------------- rivers (Natural Earth 10m centerlines)
_RIV = {}


def _river_feats():
    if 'f' not in _RIV:
        import json
        from shapely.geometry import shape
        with open(os.path.join(ROOT, 'data', 'ne_10m_rivers_lake_centerlines.geojson'), encoding='utf-8') as f:
            feats = json.load(f)['features']
        out = []
        for ft in feats:
            n = ft['properties'].get('name') or ''
            g = shape(ft['geometry'])
            if g.bounds[0] > -30:
                continue
            for l in getattr(g, 'geoms', [g]):
                out.append((n, l))
        _RIV['f'] = out
    return _RIV['f']


def river_path(names, start, end, snap=0.05):
    """Ordered (lon, lat) list following the named rivers from the point nearest `start` to the point nearest
    `end` (shortest path through the river network, gaps up to `snap` degrees bridged)."""
    import heapq
    from shapely.geometry import LineString, Point
    from shapely.ops import substring
    lines = [l for n, l in _river_feats() if n in names and len(l.coords) > 1]
    nodes = []

    def nid(xy):
        for i, q in enumerate(nodes):
            if abs(q[0] - xy[0]) < snap and abs(q[1] - xy[1]) < snap:
                return i
        nodes.append(xy)
        return len(nodes) - 1

    # split lines at the points nearest start/end so these become graph nodes
    segs = []
    for l in lines:
        cuts = [0.0, l.length]
        for p in (start, end):
            d = l.distance(Point(p))
            if d < 0.3:
                cuts.append(l.project(Point(p)))
        cuts = sorted(set(cuts))
        for a, b in zip(cuts[:-1], cuts[1:]):
            if b - a > 1e-9:
                segs.append(substring(l, a, b))
    adj = {}
    for k, s in enumerate(segs):
        a, b = nid(s.coords[0]), nid(s.coords[-1])
        adj.setdefault(a, []).append((b, k, False))
        adj.setdefault(b, []).append((a, k, True))
    si = min(range(len(nodes)), key=lambda i: Point(nodes[i]).distance(Point(start)))
    ei = min(range(len(nodes)), key=lambda i: Point(nodes[i]).distance(Point(end)))
    dist = {si: 0.0}; prev = {}
    pq = [(0.0, si)]
    while pq:
        d, u = heapq.heappop(pq)
        if u == ei:
            break
        if d > dist.get(u, 1e18):
            continue
        for v, k, rev in adj.get(u, []):
            nd = d + segs[k].length
            if nd < dist.get(v, 1e18):
                dist[v] = nd; prev[v] = (u, k, rev); heapq.heappush(pq, (nd, v))
    if ei not in prev and ei != si:
        raise ValueError(f'no river path {names} {start}->{end}')
    path = []
    u = ei
    while u != si:
        p, k, rev = prev[u]
        c = list(segs[k].coords)
        if not rev:
            c = c  # p -> u along line
        else:
            c = c[::-1]
        path = c + path[1:] if path else c
        u = p
    return [(x, y) for x, y, *_ in path]


# ---------------------------------------------------------------- North America in 2035 (worlds where it was colonised)
SW_STATES = ('California', 'Nevada', 'Utah', 'Arizona', 'New Mexico', 'Texas')


def north_america_2035():
    """Successor states of a colonised North America (Inca and Maya worlds; band on the 60th parallel, Nunavik, Labrador and Alaska): Spanish-speaking Mexico holding the
    south-west, an English-speaking republic south of the Great Lakes, an English-speaking northern federation,
    French-speaking Quebec, and self-governing Indigenous nations across the Arctic and sub-Arctic north."""
    nl = CA('Newfoundland and Labrador')
    labrador = unary_union([q for q in getattr(nl, 'geoms', [nl])
                            if not (q.representative_point().y < 51.75 and q.representative_point().x > -59.6)])
    band = unary_union([
        G.st('USA', 'Alaska'), CA('Yukon', 'Northwest Territories', 'Nunavut'), labrador,
        CA('Québec').intersection(box(-80, 55.0, -55, 63.5)),   # Nunavik, north of the 55th parallel
    ])
    sw = US(*SW_STATES)
    quebec = CA('Québec').difference(band)
    north = unary_union([CA(), G.c('SPM')]).difference(band).difference(quebec)
    lower48 = G.c('USA').intersection(box(-126, 24, -66, 50))
    south = lower48.difference(sw)
    return dict(band=band, sw=sw, quebec=quebec, north=north, south=south)
