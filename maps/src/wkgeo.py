"""worldkit geometry layer: gazetteer -> state geometries, projections, terrain (DEM) and Natural Earth extras.

Used by worldkit.py (static maps) and export_atlas.py (GeoJSON). Pure shapely + numpy (+ cv2 / PIL for rasters).
Everything is cached in maps/cache/ (admin-1 parse, per-world state geometries keyed on the gazetteer's hash,
terrain tiles)."""
import hashlib, io, json, math, os, pickle, urllib.request
import numpy as np
import shapely
from shapely.geometry import shape, Polygon, MultiPolygon, LineString, MultiLineString, Point, box, mapping
from shapely.ops import unary_union
from shapely.affinity import translate

SRC = os.path.dirname(os.path.abspath(__file__))
MAPS = os.path.dirname(SRC)
ROOT = os.path.dirname(MAPS)
DATA = os.path.join(MAPS, 'data')
CACHE = os.path.join(MAPS, 'cache')
os.makedirs(CACHE, exist_ok=True)


# ------------------------------------------------------------------ Natural Earth
def _polys(g):
    g = shapely.make_valid(g)
    if isinstance(g, Polygon):
        return [g] if not g.is_empty else []
    out = []
    for p in getattr(g, 'geoms', []):
        out += _polys(p)
    return out


def load_admin1():
    """{adm1_code: (adm0_a3, name, MultiPolygon)} from the 10 m admin-1 file (pickled)."""
    pk = os.path.join(CACHE, 'wk_admin1_10m.pkl')
    if os.path.exists(pk):
        with open(pk, 'rb') as f:
            return pickle.load(f)
    with open(os.path.join(DATA, 'ne_10m_admin_1_states_provinces.geojson'), encoding='utf-8') as f:
        feats = json.load(f)['features']
    out = {}
    for ft in feats:
        p = ft['properties']
        ps = _polys(shape(ft['geometry']))
        out[p['adm1_code']] = (p['adm0_a3'], p['name'], MultiPolygon(ps))
    with open(pk, 'wb') as f:
        pickle.dump(out, f, protocol=5)
    return out


def load_lakes(res='50m', min_area=0.0):
    pk = os.path.join(CACHE, f'wk_lakes_{res}.pkl')
    if os.path.exists(pk):
        with open(pk, 'rb') as f:
            L = pickle.load(f)
    else:
        with open(os.path.join(DATA, f'ne_{res}_lakes.geojson'), encoding='utf-8') as f:
            feats = json.load(f)['features']
        L = []
        for ft in feats:
            p = ft['properties']
            for pg in _polys(shape(ft['geometry'])):
                L.append((p.get('name') or '', p.get('scalerank', 9), pg))
        with open(pk, 'wb') as f:
            pickle.dump(L, f, protocol=5)
    return [x for x in L if x[2].area >= min_area]


def load_rivers(res='10m'):
    pk = os.path.join(CACHE, f'wk_rivers_{res}.pkl')
    if os.path.exists(pk):
        with open(pk, 'rb') as f:
            return pickle.load(f)
    fn = f'ne_{res}_rivers_lake_centerlines.geojson'
    with open(os.path.join(DATA, fn), encoding='utf-8') as f:
        feats = json.load(f)['features']
    R = []
    for ft in feats:
        p = ft['properties']
        if ft['geometry'] is None:
            continue
        g = shape(ft['geometry'])
        R.append((p.get('name') or '', p.get('scalerank', 9), p.get('featurecla', ''), g))
    with open(pk, 'wb') as f:
        pickle.dump(R, f, protocol=5)
    return R


# ------------------------------------------------------------------ gazetteer -> geometry
def world_paths(f):
    base = os.path.join(ROOT, 'canon', f)
    return os.path.join(base, 'world_states.json'), os.path.join(base, 'city_plan.json')


def load_world(f):
    ws, cp = world_paths(f)
    W = json.load(open(ws, encoding='utf-8'))
    C = json.load(open(cp, encoding='utf-8')) if os.path.exists(cp) else None
    return W, C


def _owners(W, A1):
    """adm1_code -> state id (same rules as scripts/validate_gazetteer.py)."""
    by_country = {}
    for code, (a3, n, g) in A1.items():
        by_country.setdefault(a3, []).append(code)
    minus = {m: s['id'] for s in W['states'] for m in s['units'].get('minus_adm1', [])}
    own = {}
    for s in W['states']:
        for c in s['units'].get('adm0', []):
            for code in by_country.get(c, []):
                if code not in minus:
                    own[code] = s['id']
    for s in W['states']:
        for code in s['units'].get('adm1', []):
            own[code] = s['id']
    return own


def state_geoms(f, extra_subdiv=None):
    """{state_id: MultiPolygon lon/lat}, plus {'_units': {code: owner}} and subdivision geoms if configured.
    Cached on the gazetteer hash."""
    ws, _ = world_paths(f)
    raw = open(ws, 'rb').read()
    key = hashlib.md5(raw + json.dumps(extra_subdiv or {}, sort_keys=True).encode()).hexdigest()[:12]
    pk = os.path.join(CACHE, f'wk_states_{f}_{key}.pkl')
    if os.path.exists(pk):
        with open(pk, 'rb') as fh:
            return pickle.load(fh)
    W = json.loads(raw)
    A1 = load_admin1()
    own = _owners(W, A1)
    parts = {s['id']: [] for s in W['states']}
    for code, sid in own.items():
        parts[sid].append(A1[code][2])
    geoms = {sid: unary_union(ps).buffer(0) if ps else Polygon() for sid, ps in parts.items()}
    unit_geom = {}
    for s in W['states']:
        for k, cl in enumerate(s.get('clip') or []):
            ring = Polygon(cl['ring'])
            src = cl['from']
            piece = A1[src][2].intersection(ring)
            geoms[s['id']] = unary_union([geoms[s['id']], piece]).buffer(0)
            o = own[src]
            geoms[o] = geoms[o].difference(ring).buffer(0)
            unit_geom[(src, s['id'])] = piece
    geoms = {k: _mp(v) for k, v in geoms.items()}
    subs = {}
    if extra_subdiv:
        for sid, divs in extra_subdiv.items():
            sg = geoms[sid]
            out = []
            for d in divs:
                g = unary_union([A1[c][2] for c in d.get('adm1', [])]) if d.get('adm1') else Polygon()
                if d.get('ring'):
                    g = unary_union([g, Polygon(d['ring'])])
                out.append(dict(d, geom=_mp(g.intersection(sg).buffer(0))))
            subs[sid] = out
    res = dict(states=geoms, owners=own, subdivisions=subs)
    for old in os.listdir(CACHE):
        if old.startswith(f'wk_states_{f}_') and old.endswith('.pkl'):
            os.remove(os.path.join(CACHE, old))
    with open(pk, 'wb') as fh:
        pickle.dump(res, fh, protocol=5)
    return res


def _mp(g):
    if g.is_empty:
        return MultiPolygon()
    if isinstance(g, Polygon):
        return MultiPolygon([g])
    if isinstance(g, MultiPolygon):
        return g
    return MultiPolygon([p for p in getattr(g, 'geoms', []) if isinstance(p, Polygon) and not p.is_empty])


def adjacency(geoms, tol=0.02):
    ids = [k for k, g in geoms.items() if not g.is_empty]
    gb = {k: geoms[k].buffer(tol) for k in ids}
    for g in gb.values():
        shapely.prepare(g)
    adj = {k: set() for k in ids}
    tree = shapely.STRtree([gb[k] for k in ids])
    for i, k in enumerate(ids):
        for j in tree.query(gb[k]):
            k2 = ids[j]
            if k2 != k and gb[k].intersects(geoms[k2]):
                adj[k].add(k2); adj[k2].add(k)
    return adj


# ------------------------------------------------------------------ projections
class EqualEarth:
    A1, A2, A3, A4 = 1.340264, -0.081106, 0.000893, 0.003796
    M = math.sqrt(3) / 2

    def __init__(self, lon0=0.0):
        self.lon0 = lon0
        self.name = f'Equal Earth projection, central meridian {abs(lon0):.0f}°{"E" if lon0 >= 0 else "W"}'

    def rel(self, lon):
        return (np.asarray(lon, float) - self.lon0 + 180.0) % 360.0 - 180.0

    def fwd_rel(self, lam_deg, lat):
        lam = np.radians(lam_deg); phi = np.radians(np.asarray(lat, float))
        th = np.arcsin(self.M * np.sin(phi))
        t2 = th * th; t6 = t2 ** 3
        x = lam * np.cos(th) / (self.M * (self.A1 + 3 * self.A2 * t2 + t6 * (7 * self.A3 + 9 * self.A4 * t2)))
        y = th * (self.A1 + self.A2 * t2 + t6 * (self.A3 + self.A4 * t2))
        return x, y

    def fwd(self, lon, lat):
        return self.fwd_rel(self.rel(lon), lat)

    def inv(self, x, y):
        x = np.asarray(x, float); y = np.asarray(y, float)
        th = y.copy()
        for _ in range(12):
            t2 = th * th; t6 = t2 ** 3
            f = th * (self.A1 + self.A2 * t2 + t6 * (self.A3 + self.A4 * t2)) - y
            fp = self.A1 + 3 * self.A2 * t2 + t6 * (7 * self.A3 + 9 * self.A4 * t2)
            th = th - f / fp
        t2 = th * th; t6 = t2 ** 3
        lam = self.M * x * (self.A1 + 3 * self.A2 * t2 + t6 * (7 * self.A3 + 9 * self.A4 * t2)) / np.cos(th)
        phi = np.arcsin(np.clip(np.sin(th) / self.M, -1, 1))
        lon = np.degrees(lam) + self.lon0
        ok = np.abs(np.degrees(lam)) <= 180.0
        return (lon + 180) % 360 - 180, np.degrees(phi), ok

    def km_per_unit(self):
        return 6371.0

    # -- geometry with the cut at lon0 +/- 180
    def wrap_geom(self, g, overhang=25.0):
        """Move each polygon / line into the rel-longitude window. A polygon narrower than 100 deg that crosses
        the cut is shifted whole (it may overhang the edge by up to `overhang` deg); larger ones are cut."""
        out = []
        for p in _parts(g):
            q = translate(p, -self.lon0, 0)
            minx, miny, maxx, maxy = q.bounds
            cx = (minx + maxx) / 2
            k = -360.0 * math.floor((cx + 180) / 360.0)
            q = translate(q, k, 0)
            minx, _, maxx, _ = q.bounds
            if minx >= -180 and maxx <= 180:
                out.append(q); continue
            if maxx - minx < 100 and minx >= -180 - overhang and maxx <= 180 + overhang:
                out.append(q); continue
            for s in (-360, 0, 360):
                r = q.intersection(box(-180 - s, -91, 180 - s, 91))
                if not r.is_empty:
                    out.append(translate(r, s, 0))
        return out

    def project(self, g, overhang=25.0):
        parts = self.wrap_geom(g, overhang)
        res = []
        for p in parts:
            res.append(shapely.transform(p, lambda a: np.column_stack(self.fwd_rel(a[:, 0], a[:, 1]))))
        if not res:
            return Polygon()
        polys = [r for r in res if r.geom_type in ('Polygon', 'MultiPolygon')]
        lines = [r for r in res if r.geom_type in ('LineString', 'MultiLineString')]
        if polys and not lines:
            ps = []
            for q in polys:
                q = q if q.is_valid else shapely.make_valid(q)
                ps += [r for r in _parts(q) if r.geom_type == 'Polygon' and not r.is_empty]
            return MultiPolygon(ps) if len(ps) != 1 else ps[0]
        return shapely.GeometryCollection(res)


class LAEA:
    """Lambert azimuthal equal-area (sphere, km)."""

    def __init__(self, lon0, lat0, R=6371.0):
        self.lon0, self.lat0, self.R = lon0, lat0, R
        self.p1 = math.radians(lat0)
        self.name = f'Lambert azimuthal equal-area projection centred on {abs(lat0):.0f}°{"S" if lat0 < 0 else "N"} {abs(lon0):.0f}°{"W" if lon0 < 0 else "E"}'

    def fwd(self, lon, lat):
        lam = np.radians(np.asarray(lon, float) - self.lon0); phi = np.radians(np.asarray(lat, float))
        k = np.sqrt(2.0 / (1 + math.sin(self.p1) * np.sin(phi) + math.cos(self.p1) * np.cos(phi) * np.cos(lam)))
        x = self.R * k * np.cos(phi) * np.sin(lam)
        y = self.R * k * (math.cos(self.p1) * np.sin(phi) - math.sin(self.p1) * np.cos(phi) * np.cos(lam))
        return x, y

    def inv(self, x, y):
        x = np.asarray(x, float) / self.R; y = np.asarray(y, float) / self.R
        rho = np.hypot(x, y); rho = np.where(rho == 0, 1e-12, rho)
        c = 2 * np.arcsin(np.clip(rho / 2, -1, 1))
        phi = np.arcsin(np.cos(c) * math.sin(self.p1) + y * np.sin(c) * math.cos(self.p1) / rho)
        lam = np.arctan2(x * np.sin(c), rho * math.cos(self.p1) * np.cos(c) - y * math.sin(self.p1) * np.sin(c))
        return np.degrees(lam) + self.lon0, np.degrees(phi), np.ones_like(x, bool)

    def project(self, g, overhang=None):
        return shapely.transform(g, lambda a: np.column_stack(self.fwd(a[:, 0], a[:, 1])))


class LocalTM:
    """Transverse Mercator (sphere, km) about a local meridian: exact enough for a city sheet."""

    def __init__(self, lon0, lat0, R=6371.0):
        self.lon0, self.lat0, self.R = lon0, lat0, R
        self.name = f'Transverse Mercator, central meridian {abs(lon0):.2f}°{"W" if lon0 < 0 else "E"}'

    def fwd(self, lon, lat):
        lam = np.radians(np.asarray(lon, float) - self.lon0); phi = np.radians(np.asarray(lat, float))
        B = np.cos(phi) * np.sin(lam)
        x = self.R * 0.5 * np.log((1 + B) / (1 - B))
        y = self.R * (np.arctan2(np.tan(phi), np.cos(lam)) - math.radians(self.lat0))
        return x, y

    def inv(self, x, y):
        x = np.asarray(x, float) / self.R; y = np.asarray(y, float) / self.R + math.radians(self.lat0)
        phi = np.arcsin(np.sin(y) / np.cosh(x))
        lam = np.arctan2(np.sinh(x), np.cos(y))
        return np.degrees(lam) + self.lon0, np.degrees(phi), np.ones_like(x, bool)

    def project(self, g, overhang=None):
        return shapely.transform(g, lambda a: np.column_stack(self.fwd(a[:, 0], a[:, 1])))


def _parts(g):
    if g is None or g.is_empty:
        return []
    if g.geom_type in ('Polygon', 'LineString', 'Point'):
        return [g]
    out = []
    for p in g.geoms:
        out += _parts(p)
    return out


# ------------------------------------------------------------------ view: projection + affine to canvas pixels
class View:
    """proj -> pixel (y up) affine for a rectangular frame on the canvas. frame = (x0, y0, w, h) px.
    bounds = (xmin, ymin, xmax, ymax) in projected units; fitted inside the frame (centred), or `scale` px/unit."""

    def __init__(self, proj, frame, bounds, scale=None, align='center'):
        self.proj = proj
        self.frame = frame
        x0, y0, w, h = frame
        bx0, by0, bx1, by1 = bounds
        if scale is None:
            scale = min(w / (bx1 - bx0), h / (by1 - by0))
        self.s = scale
        cx, cy = (bx0 + bx1) / 2, (by0 + by1) / 2
        self.tx = x0 + w / 2 - cx * scale
        self.ty = y0 + h / 2 - cy * scale
        self.clip = box(x0, y0, x0 + w, y0 + h)
        self.clip_ll = None      # optional lon/lat pre-clip (azimuthal views: keep the far side of the globe out)

    def px(self, X, Y):
        return np.asarray(X) * self.s + self.tx, np.asarray(Y) * self.s + self.ty

    def unpx(self, x, y):
        return (np.asarray(x) - self.tx) / self.s, (np.asarray(y) - self.ty) / self.s

    def ll(self, lon, lat):
        X, Y = self.proj.fwd(lon, lat)
        return self.px(X, Y)

    def xy(self, lon, lat):
        """single point -> (x, y) floats"""
        x, y = self.ll(np.array([lon]), np.array([lat]))
        return float(x[0]), float(y[0])

    def geom(self, g, simplify_px=0.0, overhang=25.0, clip=True):
        """lon/lat geometry -> pixel geometry (wrapped, projected, simplified, clipped to frame)."""
        if g is None or g.is_empty:
            return Polygon()
        if self.clip_ll is not None:
            g = g.intersection(self.clip_ll)
            if g.is_empty:
                return Polygon()
        pg = self.proj.project(g, overhang)
        pg = shapely.transform(pg, lambda a: np.column_stack(self.px(a[:, 0], a[:, 1])))
        if simplify_px:
            pg = pg.simplify(simplify_px, preserve_topology=True)
        if not pg.is_valid:
            pg = shapely.make_valid(pg)
            ps = [r for r in _parts(pg) if r.geom_type == 'Polygon']
            if ps:
                pg = MultiPolygon(ps) if len(ps) > 1 else ps[0]
        if clip:
            pg = pg.intersection(self.clip.buffer(2))
        return pg

    def km_per_px(self, lat=None):
        return 1.0 / self.s if not isinstance(self.proj, EqualEarth) else 6371.0 / self.s


def densify_ll(coords, step=1.0):
    """great-circle densify a lon/lat polyline (deg step)"""
    out = []
    for (lo1, la1), (lo2, la2) in zip(coords[:-1], coords[1:]):
        p1 = np.radians([la1, lo1]); p2 = np.radians([la2, lo2])
        v1 = np.array([math.cos(p1[0]) * math.cos(p1[1]), math.cos(p1[0]) * math.sin(p1[1]), math.sin(p1[0])])
        v2 = np.array([math.cos(p2[0]) * math.cos(p2[1]), math.cos(p2[0]) * math.sin(p2[1]), math.sin(p2[0])])
        om = math.acos(max(-1, min(1, float(v1 @ v2))))
        n = max(2, int(math.degrees(om) / step) + 1)
        if om < 1e-9:
            seg = [(lo1, la1), (lo2, la2)]
        else:
            t = np.linspace(0, 1, n)
            v = (np.sin((1 - t) * om)[:, None] * v1 + np.sin(t * om)[:, None] * v2) / math.sin(om)
            lat = np.degrees(np.arcsin(v[:, 2])); lon = np.degrees(np.arctan2(v[:, 1], v[:, 0]))
            seg = list(zip(lon, lat))
        out.extend(seg if not out else seg[1:])
    lon = np.degrees(np.unwrap(np.radians([p[0] for p in out])))
    return list(zip(lon, [p[1] for p in out]))


def chaikin(xy, n=2):
    xy = np.asarray(xy, float)
    for _ in range(n):
        if len(xy) < 3:
            break
        q = 0.75 * xy[:-1] + 0.25 * xy[1:]
        r = 0.25 * xy[:-1] + 0.75 * xy[1:]
        mid = np.empty((2 * len(q), 2)); mid[0::2] = q; mid[1::2] = r
        xy = np.vstack([xy[:1], mid, xy[-1:]])
    return xy


def line_px(view, lonlat, step=1.0, smooth=2):
    """lon/lat polyline -> list of pixel polylines (split where it crosses the projection cut)."""
    d = densify_ll(lonlat, step)
    lon = np.array([p[0] for p in d]); lat = np.array([p[1] for p in d])
    if isinstance(view.proj, EqualEarth):
        rel = view.proj.rel(lon)
        segs, cur = [], [0]
        for i in range(1, len(rel)):
            if abs(rel[i] - rel[i - 1]) > 180:
                segs.append(cur); cur = [i]
            else:
                cur.append(i)
        segs.append(cur)
        out = []
        for s in segs:
            if len(s) < 2:
                continue
            X, Y = view.proj.fwd_rel(rel[s], lat[s])
            x, y = view.px(X, Y)
            out.append(chaikin(np.column_stack([x, y]), smooth))
        return out
    X, Y = view.proj.fwd(lon, lat)
    x, y = view.px(X, Y)
    return [chaikin(np.column_stack([x, y]), smooth)]


# ------------------------------------------------------------------ terrain (Mapzen/AWS terrarium tiles, cached)
TILE_URL = 'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png'


def _tile(z, x, y):
    d = os.path.join(CACHE, 'dem', str(z), str(x))
    os.makedirs(d, exist_ok=True)
    fn = os.path.join(d, f'{y}.png')
    if not os.path.exists(fn):
        for attempt in range(3):
            try:
                with urllib.request.urlopen(TILE_URL.format(z=z, x=x, y=y), timeout=30) as r:
                    data = r.read()
                with open(fn, 'wb') as f:
                    f.write(data)
                break
            except Exception:
                if attempt == 2:
                    return np.zeros((256, 256), np.float32)
    from PIL import Image
    a = np.asarray(Image.open(fn).convert('RGB'), np.float32)
    return a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768


def _merc_xy(lon, lat, z):
    n = 2 ** z
    x = (np.asarray(lon) + 180) / 360 * n
    lr = np.radians(np.clip(lat, -85.05, 85.05))
    y = (1 - np.log(np.tan(lr) + 1 / np.cos(lr)) / math.pi) / 2 * n
    return x, y


def dem_sample(lon, lat, z, cache={}):
    """Bilinear elevation (m) at lon/lat arrays from terrarium tiles at zoom z."""
    import cv2
    lon = np.asarray(lon, float); lat = np.asarray(lat, float)
    fx, fy = _merc_xy(lon, lat, z)
    n = 2 ** z
    tx0, tx1 = int(np.floor(np.nanmin(fx))), int(np.floor(np.nanmax(fx)))
    ty0, ty1 = int(max(0, np.floor(np.nanmin(fy)))), int(min(n - 1, np.floor(np.nanmax(fy))))
    if tx1 - tx0 + 1 > n:
        tx0, tx1 = 0, n - 1
    nx, ny = tx1 - tx0 + 1, ty1 - ty0 + 1
    key = (z, tx0, tx1, ty0, ty1)
    if key not in cache:
        mos = np.zeros((ny * 256, nx * 256), np.float32)
        for i in range(nx):
            for j in range(ny):
                mos[j * 256:(j + 1) * 256, i * 256:(i + 1) * 256] = _tile(z, (tx0 + i) % n, ty0 + j)
        cache.clear()
        cache[key] = mos
    mos = cache[key]
    mx = ((fx - tx0) * 256 - 0.5).astype(np.float32)
    my = ((fy - ty0) * 256 - 0.5).astype(np.float32)
    shp = mx.shape
    out = cv2.remap(mos, mx.reshape(-1, 1) if mx.ndim == 1 else mx, my.reshape(-1, 1) if my.ndim == 1 else my,
                    cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return out.reshape(shp)


def dem_grid(view, z, step=2, frame=None):
    """Elevation grid over the view's frame (or `frame`), one sample every `step` px. Returns (elev, valid, extent)."""
    x0, y0, w, h = frame or view.frame
    xs = np.arange(x0 + step / 2, x0 + w, step); ys = np.arange(y0 + step / 2, y0 + h, step)
    X, Y = np.meshgrid(xs, ys)
    PX, PY = view.unpx(X, Y)
    lon, lat, ok = view.proj.inv(PX, PY)
    lon = np.where(ok, lon, 0); lat = np.where(ok, np.clip(lat, -85, 85), 0)
    el = np.zeros_like(lon, np.float32)
    # sample in horizontal bands to bound the tile mosaic size
    nb = max(1, int(len(ys) // 64))
    for rows in np.array_split(np.arange(len(ys)), nb):
        el[rows] = dem_sample(lon[rows], lat[rows], z)
    return el, ok, (x0, x0 + w, y0, y0 + h)


def hillshade(el, px_m, exag=1.0, az=315, alt=45):
    """Multi-directional hillshade. Rows run northward (row 0 = south, as drawn with origin='lower'),
    columns eastward. Returns 0..1 with flat ground = sin(alt)."""
    gy, gx = np.gradient(el.astype(np.float64) * exag, px_m)
    nrm = np.sqrt(gx * gx + gy * gy + 1)
    nx, ny, nz = -gx / nrm, -gy / nrm, 1 / nrm
    out = 0
    for a, wgt in [(az, 0.55), (az - 50, 0.225), (az + 50, 0.225)]:
        ar, al = math.radians(a), math.radians(alt)
        L = (math.cos(al) * math.sin(ar), math.cos(al) * math.cos(ar), math.sin(al))
        out = out + wgt * (nx * L[0] + ny * L[1] + nz * L[2])
    return np.clip(out, 0, 1)
