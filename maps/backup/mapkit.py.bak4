"""Shared toolkit: geometry access, rendering, labels, routes, legend, QC."""
import math, pickle
import numpy as np
import shapely
from shapely.geometry import Polygon, MultiPolygon, box, LineString, Point
from shapely.ops import unary_union
from shapely.affinity import translate
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.path import Path
from matplotlib.patches import PathPatch, FancyBboxPatch, Rectangle, Circle
import matplotlib.patheffects as pe

W, H, DPI = 3840, 2160, 200
SEA = '#dfe7ec'
LAND = '#e7e2d9'
OTHER = '#cfc9bf'
INK = '#3a3f44'
GREYTXT = '#8a857c'
FONT = 'DejaVu Sans'
plt.rcParams['font.family'] = FONT
plt.rcParams['hatch.linewidth'] = 0.9


# ---------------------------------------------------------------- geometry
class Geo:
    def __init__(self, path):
        with open(path, 'rb') as f:
            d = pickle.load(f)
        self.a1 = d['a1']
        self.a0 = d['a0']
        self.lakes50 = [p for n, r, p in d['lakes50']]
        # detail lakes: bigger 10m lakes only
        self.lakes10 = [p for n, r, p in d['lakes10'] if p.area > 0.004]
        self._c = {}
        self.rivers10 = [g for n, r, g in d.get('rivers10', [])]
        allp = [p for *_, p in self.a1] + [p for _, p in self.a0]
        self.land = unary_union(allp)
        self.lakes = unary_union([p for p in self.lakes50 if p.area > 0.3])  # big lakes only (for label tests)
        self.land_nolakes = self.land.difference(self.lakes)
        shapely.prepare(self.land_nolakes)

    def st(self, adm0, *names):
        """Union of admin-1 units (western hemisphere) by name; no names = all."""
        ps = [p for a, code, n, p in self.a1 if a == adm0 and (not names or n in names)]
        found = {n for a, code, n, p in self.a1 if a == adm0}
        for n in names:
            if n not in found:
                raise KeyError(f'{adm0}: {n} not found')
        return unary_union(ps)

    def c(self, *adm0s):
        out = []
        for a in adm0s:
            if a not in self._c:
                ps = [p for x, code, n, p in self.a1 if x == a] + [p for x, p in self.a0 if x == a]
                if not ps:
                    raise KeyError(a)
                self._c[a] = unary_union(ps)
            out.append(self._c[a])
        return unary_union(out)

    def countries_in(self, bbox):
        """adm0 codes whose pieces intersect a lon/lat bbox."""
        b = box(*bbox)
        s = {a for a, code, n, p in self.a1 if p.intersects(b)}
        s |= {a for a, p in self.a0 if p.intersects(b)}
        return s

    def pieces(self):
        """(adm0, polygon) for every land piece, for drawing base borders."""
        out = {}
        for a, code, n, p in self.a1:
            out.setdefault(a, []).append(p)
        for a, p in self.a0:
            out.setdefault(a, []).append(p)
        return {a: unary_union(v) for a, v in out.items()}


def poly(*lonlat):
    return Polygon(lonlat)


def lonlat_box(lon0, lat0, lon1, lat1):
    return box(lon0, lat0, lon1, lat1)


# ---------------------------------------------------------------- drawing
def geom_path(g):
    verts, codes = [], []

    def ring(r):
        xy = np.asarray(r.coords)
        if len(xy) < 3:
            return
        verts.extend(xy.tolist())
        codes.extend([Path.MOVETO] + [Path.LINETO] * (len(xy) - 2) + [Path.CLOSEPOLY])

    def one(p):
        if p.is_empty:
            return
        ring(p.exterior)
        for i in p.interiors:
            ring(i)

    if isinstance(g, Polygon):
        one(g)
    else:
        for p in getattr(g, 'geoms', []):
            if isinstance(p, (Polygon, MultiPolygon)):
                if isinstance(p, Polygon):
                    one(p)
                else:
                    for q in p.geoms:
                        one(q)
    if not verts:
        return None
    return Path(np.array(verts), codes)


def draw_geom(ax, g, tol=0.0, **kw):
    if g is None or g.is_empty:
        return None
    if tol:
        g = g.simplify(tol, preserve_topology=True)
    p = geom_path(g)
    if p is None:
        return None
    patch = PathPatch(p, **kw)
    ax.add_patch(patch)
    return patch


def spaced(s, sp=' '):
    """Letter-spaced uppercase string (thin spaces between glyphs)."""
    lines = []
    for line in s.split('\n'):
        words = line.split(' ')
        lines.append((' ' + sp).join(sp.join(w) for w in words))
    return '\n'.join(lines)


# ---------------------------------------------------------------- routes
def _gc(a, b, n=None):
    (la1, lo1), (la2, lo2) = a, b
    p1 = np.radians([la1, lo1]); p2 = np.radians([la2, lo2])
    v1 = np.array([math.cos(p1[0]) * math.cos(p1[1]), math.cos(p1[0]) * math.sin(p1[1]), math.sin(p1[0])])
    v2 = np.array([math.cos(p2[0]) * math.cos(p2[1]), math.cos(p2[0]) * math.sin(p2[1]), math.sin(p2[0])])
    om = math.acos(max(-1, min(1, float(v1 @ v2))))
    if n is None:
        n = max(8, int(math.degrees(om) * 2))
    if om < 1e-9:
        return np.array([[la1, lo1]])
    t = np.linspace(0, 1, n)
    v = (np.sin((1 - t) * om)[:, None] * v1 + np.sin(t * om)[:, None] * v2) / math.sin(om)
    lat = np.degrees(np.arcsin(v[:, 2]))
    lon = np.degrees(np.arctan2(v[:, 1], v[:, 0]))
    return np.column_stack([lat, lon])


def route_coords(waypoints, smooth=2):
    """waypoints: list of (lat, lon).  Returns Nx2 (lon_unwrapped, lat)."""
    pts = []
    for a, b in zip(waypoints[:-1], waypoints[1:]):
        seg = _gc(a, b)
        pts.extend(seg.tolist() if not pts else seg[1:].tolist())
    pts = np.array(pts)
    lon = np.degrees(np.unwrap(np.radians(pts[:, 1])))
    xy = np.column_stack([lon, pts[:, 0]])
    for _ in range(smooth):  # Chaikin corner cutting
        q = 0.75 * xy[:-1] + 0.25 * xy[1:]
        r = 0.25 * xy[:-1] + 0.75 * xy[1:]
        mid = np.empty((2 * len(q), 2)); mid[0::2] = q; mid[1::2] = r
        xy = np.vstack([xy[:1], mid, xy[-1:]])
    return xy


def draw_route(ax, xy, color, lw=1.6, dash=(5, 3.2), z=6):
    arts = []
    for sh in (-360, 0, 360):
        l, = ax.plot(xy[:, 0] + sh, xy[:, 1], color=color, lw=lw, ls=(0, dash),
                     solid_capstyle='round', dash_capstyle='round', zorder=z)
        arts.append(l)
    return arts


# ---------------------------------------------------------------- QC
class QC:
    def __init__(self, fig, geo):
        self.fig = fig
        self.geo = geo
        self.items = []      # labels
        self.dots = []       # (ax, lon, lat, owner)
        self.lines = []      # (ax, xy)
        self.blocks = []     # display-space rectangles (x0,y0,x1,y1, name)

    def add(self, t, ax, kind='land', region=None, owner=None):
        self.items.append(dict(t=t, ax=ax, kind=kind, region=region, owner=owner))

    def rect(self, r, it):
        t = it['t']
        rot = t.get_rotation()
        t.set_rotation(0)
        bb = t.get_window_extent(r)
        t.set_rotation(rot)
        w, h = bb.width, bb.height
        cx, cy = it['ax'].transData.transform(t.get_position())
        c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        pts = []
        for dx, dy in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)):
            pts.append((cx + dx * c - dy * s, cy + dx * s + dy * c))
        return Polygon(pts), (cx, cy, w, h, rot)

    def run(self, tag=''):
        r = self.fig.canvas.get_renderer()
        probs = []
        rects = []
        for it in self.items:
            pg, (cx, cy, w, h, rot) = self.rect(r, it)
            rects.append(pg)
            if it['kind'] in ('land', 'sea'):
                # sample a grid in text-local coords (inset slightly)
                us = np.linspace(-0.49, 0.49, 17); vs = np.linspace(-0.4, 0.4, 4)
                c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
                pts = []
                for u in us:
                    for v in vs:
                        dx, dy = u * w, v * h
                        pts.append((cx + dx * c - dy * s, cy + dx * s + dy * c))
                dpts = it['ax'].transData.inverted().transform(np.array(pts))
                lon = (dpts[:, 0] + 180) % 360 - 180
                tgt = it['region'] if it['region'] is not None else self.geo.land_nolakes
                inside = shapely.contains_xy(tgt, lon, dpts[:, 1])
                frac = inside.mean()
                if it['kind'] == 'land' and frac < 0.97:
                    probs.append(f"OFF-LAND {frac:.2f}: {it['t'].get_text()!r}")
                if it['kind'] == 'sea' and frac > 0.05:
                    probs.append(f"ON-LAND {frac:.2f}: {it['t'].get_text()!r}")
        # overlaps between labels
        for i in range(len(rects)):
            for j in range(i + 1, len(rects)):
                if rects[i].intersects(rects[j]):
                    probs.append(f"OVERLAP: {self.items[i]['t'].get_text()!r} x {self.items[j]['t'].get_text()!r}")
        # labels vs dots
        for (ax, lon, lat, owner) in self.dots:
            p = Point(*ax.transData.transform((lon, lat))).buffer(5)
            for it, pg in zip(self.items, rects):
                if it['owner'] != owner and pg.intersects(p):
                    probs.append(f"DOT-HIT: {owner} under {it['t'].get_text()!r}")
        # labels vs route lines
        for (ax, xy) in self.lines:
            for sh in (-360, 0, 360):
                d = ax.transData.transform(np.column_stack([xy[:, 0] + sh, xy[:, 1]]))
                ls = LineString(d)
                for it, pg in zip(self.items, rects):
                    if it['ax'] is ax and it['kind'] != 'route' and ls.intersects(pg):
                        probs.append(f"ROUTE-HIT: {it['t'].get_text()!r}")
        # labels vs blocks (legend, insets)
        for (x0, y0, x1, y1, name) in self.blocks:
            b = box(x0, y0, x1, y1)
            for it, pg in zip(self.items, rects):
                if it.get('ax') is not None and getattr(it['ax'], '_is_main', False) and pg.intersects(b):
                    probs.append(f"UNDER-{name}: {it['t'].get_text()!r}")
        print(f'--- QC {tag}: {len(probs)} problems')
        for p in sorted(set(probs)):
            print('   ', p)
        return probs
