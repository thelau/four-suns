"""Render a map spec into the world view and the Americas close-up view."""
import math
import numpy as np
from shapely.geometry import box
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle
import matplotlib.patheffects as pe
from PIL import Image
from mapkit import *
from shapely.geometry import Point, LineString, Polygon, box
import shapely
from shapely.ops import unary_union
from matplotlib.collections import LineCollection

CLIP = box(-180, -60, 180, 90)
_BASE = {}


def base_pieces(G):
    if 'p' not in _BASE:
        _BASE['p'] = {a: g.intersection(CLIP) for a, g in G.pieces().items()}
    return _BASE['p']


VIEWS = {
    # name: (axes rect in px [x0,y0,w,h], lon0, lon1, lat0)
    'w': ((0, 0, W, H), -180, 180, -95.0),
    'a': ((1375, 0, W - 1375, H), -180, -25, -59.5),
}


def setup_ax(fig, rect_px, lon0, lon1, lat0, z=0):
    x0, y0, w, h = rect_px
    ax = fig.add_axes([x0 / W, y0 / H, w / W, h / H], zorder=z)
    ppd = w / (lon1 - lon0)
    ax.set_xlim(lon0, lon1)
    ax.set_ylim(lat0, lat0 + h / ppd)
    ax.set_axis_off()
    ax.add_patch(Rectangle((0, 0), 1, 1, transform=ax.transAxes, fc=SEA, ec='none', zorder=0))
    ax._ppd = ppd
    ax._lon0, ax._lon1 = lon0, lon1
    ax._wrap = lon0 < -180 - 1e-9 or lon1 > 180 + 1e-9
    return ax


def wlon(ax, lon):
    """Shift a canonical longitude into the axes' longitude window (for re-centred world views)."""
    if not getattr(ax, '_wrap', False):
        return lon
    while lon >= ax._lon1:
        lon -= 360
    while lon < ax._lon0:
        lon += 360
    return lon


def wrapg(ax, g):
    """Cut a canonical (-180..180) geometry into the axes window, shifting the pieces by 360 deg as needed."""
    if g is None or g.is_empty or not getattr(ax, '_wrap', False):
        return g
    from shapely.affinity import translate
    parts = []
    for k in (-360, 0, 360):
        q = g.intersection(box(ax._lon0 - k, -91, ax._lon1 - k, 91))
        if not q.is_empty:
            parts.append(translate(q, k, 0))
    return unary_union(parts) if parts else g.intersection(box(0, 0, 0, 0))


_COAST = {}


def coastbuf(G):
    if 'c' not in _COAST:
        _COAST['c'] = G.land.boundary.buffer(0.015, quad_segs=2)
        shapely.prepare(_COAST['c'])
    return _COAST['c']


def borders(G, g):
    return g.boundary.difference(coastbuf(G))


def draw_lines(ax, g, tol, **kw):
    if g is None or g.is_empty:
        return
    if tol:
        g = g.simplify(tol)
    segs = []
    for l in getattr(g, 'geoms', [g]):
        if hasattr(l, 'geoms'):
            segs += [np.asarray(x.coords) for x in l.geoms if x.length > 0]
        elif l.length > 0:
            segs.append(np.asarray(l.coords))
    ax.add_collection(LineCollection(segs, **kw))


def draw_layers(ax, G, spec, tol, detail=False, lw=0.45):
    bp = base_pieces(G)
    if 'b' not in _BASE:
        _BASE['b'] = unary_union([borders(G, g) for g in bp.values()])
    W_ = getattr(ax, '_wrap', False)
    for a, g in bp.items():
        draw_geom(ax, wrapg(ax, g) if W_ else g, tol, fc=OTHER, ec=OTHER, lw=0.25, zorder=1)
    draw_lines(ax, wrapg(ax, _BASE['b']) if W_ else _BASE['b'], tol, colors='white', linewidths=lw * 0.8,
               zorder=1.5, capstyle='round')
    for r in spec['regions']:
        if r.get('fc') is None:  # outline-only region (e.g. a treaty enclave drawn over striped pieces)
            continue
        g = wrapg(ax, r['geom'].intersection(CLIP))
        draw_geom(ax, g, tol, fc=r['fc'], ec=r['fc'], lw=0.25, zorder=2)
        if r.get('hatch'):
            draw_geom(ax, g, tol, fc='none', ec=r['hc'], lw=0, hatch=r['hatch'], zorder=3)
    for r in spec['regions']:
        if '_b' not in r:
            r['_b'] = borders(G, r['geom'].intersection(CLIP))
        if r.get('noborder'):
            continue
        if r.get('outline'):
            draw_lines(ax, wrapg(ax, r['_b']), tol, colors=r['outline'], linewidths=lw * r.get('olw', 2.2),
                       zorder=3.3, capstyle='round')
            continue
        draw_lines(ax, wrapg(ax, r['_b']), tol, colors='white', linewidths=lw, zorder=3.2, capstyle='round')
    lakes = G.lakes10 if detail else G.lakes50
    for lk in lakes:
        if lk.area > (0.004 if detail else 0.15):
            draw_geom(ax, wrapg(ax, lk), tol, fc=SEA, ec='none', lw=0, zorder=4)
    if detail:
        x0, x1 = ax.get_xlim(); y0, y1 = ax.get_ylim()
        vb = box(x0, y0, x1, y1)
        rv = [r.intersection(vb) for r in G.rivers10 if r.intersects(vb)]
        if rv:
            draw_lines(ax, unary_union(rv), tol, colors='#b4cad8', linewidths=0.9, zorder=4.5, capstyle='round')
    for d in spec.get('dashed_lines', []):  # internal division lines
        if d.get('detail_only') and not detail:
            continue
        xy = np.asarray(d['xy'], dtype=float)
        for _ in range(d.get('smooth', 0)):  # Chaikin corner cutting -> hand-drawn curve
            q = 0.75 * xy[:-1] + 0.25 * xy[1:]
            r = 0.25 * xy[:-1] + 0.75 * xy[1:]
            mid = np.empty((2 * len(q), 2)); mid[0::2] = q; mid[1::2] = r
            xy = np.vstack([xy[:1], mid, xy[-1:]])
        parts = [xy]
        if d.get('clip') is not None:
            g = LineString(xy).intersection(d['clip'])
            parts = [np.asarray(l.coords) for l in getattr(g, 'geoms', [g]) if l.geom_type == 'LineString' and l.length > 0]
        d['_drawn'] = parts
        for xy in parts:
            ax.plot(xy[:, 0], xy[:, 1], color=d.get('color', '#7a6420'), lw=d.get('lw', 0.8) * (1.3 if detail else 1),
                    ls=(0, d.get('dash', (3, 2))), zorder=5, solid_capstyle='butt', dash_capstyle='butt')


SPC = {'thin': '\u2009', 'hair': '\u200a', 'none': ''}


def txt(ax, s, lon, lat, size, rot=0, color=INK, weight='normal', halo=None, spacing='thin', ls=1.15, z=8):
    t = ax.text(lon, lat, spaced(s, SPC[spacing]) if spacing != 'none' else s, fontsize=size, rotation=rot, color=color,
                fontweight=weight, ha='center', va='center', rotation_mode='anchor',
                linespacing=ls, zorder=z, multialignment='center')
    if halo:
        t.set_path_effects([pe.withStroke(linewidth=halo[0], foreground=halo[1])])
    return t


STY = {
    'state': dict(color='#24302b', weight='bold'),
    'region': dict(color='#2e3338', weight='normal'),
    'grey': dict(color='#8f897f', weight='normal'),
    'sub': dict(color='#4d4a3c', weight='normal'),
}


FALLBACK = {'a': ['w'], 'x': ['d', 'w'], 'd': ['x', 'w']}


def getpos(pos, view, ppds=None):
    if view in pos:
        return pos[view]
    for src in FALLBACK.get(view, []):
        if src in pos and ppds and src in ppds:
            k = max(0.6, min(1.6, (ppds[view] / ppds[src]) ** 0.5))
            p = list(pos[src])
            if isinstance(p[0], (str, tuple)):  # city (side, size, ...)
                p[1] = round(p[1] * k, 2)
                if len(p) > 3:
                    p[3] = round(p[3] * k, 2)
            else:
                p[2] = round(p[2] * k, 2)
                if len(p) > 6:
                    p[6] = round(p[6] * k, 2)
            return tuple(p)
    return None


def inview(ax, lon, lat):
    x0, x1 = ax.get_xlim(); y0, y1 = ax.get_ylim()
    return x0 <= lon <= x1 and y0 <= lat <= y1


class Placer:
    """Fits labels on land/region without overlapping placed labels, dots or routes."""

    def __init__(self, fig, ax, G):
        self.fig, self.ax, self.G = fig, ax, G
        self.rend = fig.canvas.get_renderer()
        self.rects = []      # (polygon display, owner)
        self.dots = []       # (Point display buffered, owner)
        self.lines = []      # LineString display

    def add_line(self, xy):
        for sh in (-360, 0, 360):
            d = self.ax.transData.transform(np.column_stack([xy[:, 0] + sh, xy[:, 1]]))
            self.lines.append(LineString(d))

    def add_dot(self, lon, lat, owner, r=8):
        self.dots.append((Point(*self.ax.transData.transform((lon, lat))).buffer(r), owner))

    def wh(self, t):
        rot = t.get_rotation(); t.set_rotation(0)
        bb = t.get_window_extent(self.rend); t.set_rotation(rot)
        return bb.width, bb.height

    def rect(self, cx, cy, w, h, rot, pad=3):
        c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        w2, h2 = w / 2 + pad, h / 2 + pad
        return Polygon([(cx + dx * c - dy * s, cy + dx * s + dy * c)
                        for dx, dy in ((-w2, -h2), (w2, -h2), (w2, h2), (-w2, h2))])

    def frac(self, cx, cy, w, h, rot, target):
        c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        us = np.linspace(-0.49, 0.49, 17); vs = np.linspace(-0.4, 0.4, 4)
        U, V = np.meshgrid(us * w, vs * h)
        X = cx + U * c - V * s; Y = cy + U * s + V * c
        d = self.ax.transData.inverted().transform(np.column_stack([X.ravel(), Y.ravel()]))
        lon = (d[:, 0] + 180) % 360 - 180
        return shapely.contains_xy(target, lon, d[:, 1]).mean()

    def clash(self, pg, owner):
        bb = self.ax.get_window_extent()
        x0, y0, x1, y1 = pg.bounds
        if x0 < bb.x0 + 2 or y0 < bb.y0 + 2 or x1 > bb.x1 - 2 or y1 > bb.y1 - 2:
            return True
        if any(pg.intersects(r) for r, o in self.rects):
            return True
        if any(pg.intersects(d) for d, o in self.dots if o != owner):
            return True
        if any(pg.intersects(l) for l in self.lines):
            return True
        return False

    def fit(self, t, candidates, sizes, target, owner=None, need=0.985, invert=False):
        """candidates: list of functions (w,h) -> list of (cx,cy,rot); tried in order, each across all sizes."""
        if callable(candidates):
            candidates = [candidates]
        best = None
        done = False
        for cand in candidates:
            for sz in sizes:
                t.set_fontsize(sz)
                w, h = self.wh(t)
                for cx, cy, rot in cand(w, h):
                    pg = self.rect(cx, cy, w, h, rot)
                    if self.clash(pg, owner):
                        continue
                    f = self.frac(cx, cy, w, h, rot, target) if target is not None else 1.0
                    if invert:
                        f = 1.0 - f
                    if best is None or f > best[0] + 1e-9:
                        best = (f, sz, cx, cy, rot, pg)
                    if f >= need:
                        done = True
                        break
                if done:
                    break
            if done:
                break
        if best is None:
            print('   fit: no candidate for', repr(t.get_text()[:30]))
            return 0.0
        f, sz, cx, cy, rot, pg = best
        if f < need:
            lon, lat = self.ax.transData.inverted().transform((cx, cy))
            print(f'   fit: best {f:.2f} size {sz} at {lon:.2f},{lat:.2f} rot {rot} for {t.get_text()[:30]!r}')
        t.set_fontsize(sz); t.set_rotation(rot)
        t.set_position(self.ax.transData.inverted().transform((cx, cy)))
        self.rects.append((pg, owner))
        return f


def fit_gloss(P, t, t2, cand, sizes, target, owner, k=0.62, gap=1.5, need=0.97):
    """Place a label with a small gloss line directly beneath it, fitted as one block."""
    best = None
    for sz in sizes:
        t.set_fontsize(sz); t2.set_fontsize(round(sz * k, 2))
        w1, h1 = P.wh(t); w2, h2 = P.wh(t2)
        bw, bh = max(w1, w2), h1 + h2 + gap
        for cx, cy, rot in cand(bw, bh):
            pg = P.rect(cx, cy, bw, bh, 0)
            if P.clash(pg, owner):
                continue
            f = P.frac(cx, cy, bw, bh, 0, target)
            if best is None or f > best[0] + 1e-9:
                best = (f, sz, cx, cy, bw, bh, h1, h2, pg)
            if f >= need:
                break
        if best and best[0] >= need:
            break
    if best is None:
        print('   fit: no candidate for', repr(t.get_text()[:30]))
        return 0.0
    f, sz, cx, cy, bw, bh, h1, h2, pg = best
    t.set_fontsize(sz); t2.set_fontsize(round(sz * k, 2))
    inv = P.ax.transData.inverted()
    t.set_position(inv.transform((cx, cy + bh / 2 - h1 / 2)))
    t2.set_position(inv.transform((cx, cy - bh / 2 + h2 / 2)))
    P.rects.append((pg, owner))
    return f


def sizes_from(size, minsize):
    out = [size]
    while out[-1] - 0.2 >= minsize - 1e-9:
        out.append(round(out[-1] - 0.2, 2))
    return out


SIDES = ['t', 'r', 'l', 'b', 'tr', 'tl', 'br', 'bl']


def city_cands(ax, lon, lat, side, cap):
    def f(w, h):
        gap0 = 11 if cap else 7
        x, y = ax.transData.transform((lon, lat))
        out = []
        order = [side] + [s for s in SIDES if s != side]
        for extra in (0, 12, 24, 36, 50, 65, 80):
            gap = gap0 + extra
            for sd in order:
                dx = {'r': gap + w / 2, 'l': -gap - w / 2, 't': 0, 'b': 0, 'tr': gap * .5 + w / 2,
                      'tl': -gap * .5 - w / 2, 'br': gap * .5 + w / 2, 'bl': -gap * .5 - w / 2}[sd]
                dy = {'r': 0, 'l': 0, 't': gap + h / 2, 'b': -gap - h / 2, 'tr': gap * .5 + h / 2,
                      'tl': gap * .5 + h / 2, 'br': -gap * .5 - h / 2, 'bl': -gap * .5 - h / 2}[sd]
                out.append((x + dx, y + dy, 0))
                if sd in ('t', 'b'):
                    for k in (0.25, -0.25, 0.45, -0.45):
                        out.append((x + dx + k * w, y + dy, 0))
                if sd in ('r', 'l'):
                    for k in (4, -4, 8, -8, 14, -14):
                        out.append((x + dx, y + dy + k, 0))
        return out
    return f


def area_cands(ax, lon, lat, rot, radius_px, step=4):
    def f(w, h):
        x, y = ax.transData.transform((lon, lat))
        out = []
        n = int(radius_px / step)
        for i in range(-n, n + 1):
            for j in range(-n, n + 1):
                d = math.hypot(i, j) * step
                if d <= radius_px:
                    out.append((d, x + i * step, y + j * step))
        out.sort()
        rots = [rot] if not isinstance(rot, (list, tuple)) else list(rot)
        return [(px, py, r) for r in rots for d, px, py in out]
    return f


PORT_C = '#2b5276'


POST_C = '#7a4a24'


def draw_dot(ax, lon, lat, cap, port=False, post=False):
    ppd = ax._ppd
    if post:  # fur-trade post: brown diamond
        s = 8.5 / ppd
        ax.add_patch(plt.Polygon([(lon - s, lat), (lon, lat + s), (lon + s, lat), (lon, lat - s)], fc=POST_C, ec='white',
                             lw=0.7, zorder=9))
        return
    if port and not cap:  # port: navy square
        s = 4.2 / ppd
        ax.add_patch(Rectangle((lon - s, lat - s), 2 * s, 2 * s, fc=PORT_C, ec='white', lw=0.7, zorder=9))
        return
    if port and cap:
        ax.add_patch(Rectangle((lon - 8.5 / ppd, lat - 8.5 / ppd), 17 / ppd, 17 / ppd, fc='none', ec=PORT_C, lw=1.1,
                               zorder=9))
    if cap:
        ax.add_patch(Circle((lon, lat), 7.0 / ppd, fc='none', ec='#1f2326', lw=0.9, zorder=9))
        ax.add_patch(Circle((lon, lat), 3.6 / ppd, fc='#1f2326', ec='none', zorder=9))
    else:
        ax.add_patch(Circle((lon, lat), 3.0 / ppd, fc='#1f2326', ec='white', lw=0.5, zorder=9))


def draw_content(fig, ax, G, spec, view, qc, tol, detail=False, ppds=None, blocks=(), drawn=None):
    draw_layers(ax, G, spec, tol, detail=detail, lw=0.6 if detail else 0.45)
    regs = {r['key']: r['geom'].difference(G.lakes) for r in spec['regions']}
    P = Placer(fig, ax, G)
    for (x0, y0, x1, y1, name) in blocks:
        P.rects.append((box(x0, y0, x1, y1), name))
    for d in spec.get('dashed_lines', []):  # labels keep clear of internal boundaries flagged as obstacles
        ob = d.get('obstacle')
        if ob and (ob is True or view in ob) and (detail or not d.get('detail_only')):
            for xy in d.get('_drawn', []):
                P.lines.append(LineString(ax.transData.transform(xy)))
                qc.lines.append((ax, xy))
    drawn = drawn if drawn is not None else set()
    # routes
    rlabels = []
    RAIL_C = '#2b2f33'
    for Rl in spec.get('rails', []):  # 2035 rail corridors: dark core with a white casing
        if view not in Rl.get('views', ('x',)):
            continue
        xy = np.asarray(Rl['xy'], dtype=float)
        for _ in range(Rl.get('smooth', 2)):
            q = 0.75 * xy[:-1] + 0.25 * xy[1:]
            r = 0.25 * xy[:-1] + 0.75 * xy[1:]
            mid = np.empty((2 * len(q), 2)); mid[0::2] = q; mid[1::2] = r
            xy = np.vstack([xy[:1], mid, xy[-1:]])
        xy = np.column_stack([[wlon(ax, x) for x in xy[:, 0]], xy[:, 1]])
        ax.plot(xy[:, 0], xy[:, 1], color='white', lw=3.6, zorder=6.4, solid_capstyle='round', solid_joinstyle='round')
        ax.plot(xy[:, 0], xy[:, 1], color=RAIL_C, lw=1.7, zorder=6.5, solid_capstyle='round', solid_joinstyle='round')
        qc.lines.append((ax, xy))
        P.add_line(xy)
    for R in spec['routes']:
        if R.get('views') and view not in R['views']:
            continue
        xy = route_coords(R['wps'], smooth=R.get('smooth', 2))
        draw_route(ax, xy, R['color'], lw=2.2 if detail else 1.6)
        qc.lines.append((ax, xy))
        P.add_line(xy)
        p = getpos(R.get('lpos', {}), view, ppds)
        if p:
            p = (wlon(ax, p[0]),) + tuple(p[1:])
        if p and inview(ax, p[0], p[1]):
            rlabels.append((R, p))
    # dots
    cl = []
    for c in spec['cities']:
        c = dict(c, lon=wlon(ax, c['lon']))
        if not inview(ax, c['lon'], c['lat']):
            continue
        p = getpos(c['pos'], view, ppds)
        if p is None and view not in c.get('dot_only_views', ()):
            continue
        draw_dot(ax, c['lon'], c['lat'], c.get('cap'), port=c.get('port') and view in ('x',), post=c.get('post'))
        P.add_dot(c['lon'], c['lat'], c['label'], r=9 if c.get('cap') else 6)
        qc.dots.append((ax, c['lon'], c['lat'], c['label']))
        if p is not None:
            cl.append((c, p))
    # city labels
    for c, p in cl:
        side, size = p[:2]
        sp = p[2] if len(p) > 2 else 'hair'
        mins = p[3] if len(p) > 3 else size * 0.8
        t = txt(ax, c['label'], c['lon'], c['lat'], size, color='#1f2326', halo=(2.4, (1, 1, 1, 0.92)), z=10,
                spacing=sp, weight='bold' if c.get('cap') else 'normal')
        lead = c.get('leader', {}).get(view)
        if lead:  # fixed label position over water, joined to the dot by a short leader line
            t.set_position((lead[0], lead[1]))
            P.fit(t, [lambda w, h, _l=lead: [tuple(ax.transData.transform(_l)) + (0,)]], sizes_from(size, mins),
                  None, owner=c['label'], need=0.0)
            x0, y0 = ax.transData.transform((c['lon'], c['lat']))
            wpx, hpx = P.wh(t)
            lx, ly = ax.transData.transform(t.get_position())
            # end the leader at the label box edge nearest the dot
            ex = min(max(x0, lx - wpx / 2 - 4), lx + wpx / 2 + 4)
            ey = min(max(y0, ly - hpx / 2 - 3), ly + hpx / 2 + 3)
            r = (7 if c.get('cap') else 4.5)
            dx, dy = ex - x0, ey - y0
            n = math.hypot(dx, dy) or 1
            sx, sy = x0 + dx / n * r, y0 + dy / n * r
            (a0, b0), (a1, b1) = ax.transData.inverted().transform([(sx, sy), (ex, ey)])
            ax.plot([a0, a1], [b0, b1], color='#1f2326', lw=0.7, zorder=9.5, solid_capstyle='round')
            qc.add(t, ax, kind='leader', owner=c['label'])
            continue
        if isinstance(side, tuple):
            side = (wlon(ax, side[0]),) + tuple(side[1:])
            x, y = ax.transData.transform(side[:2])
            rr = side[2] if len(side) > 2 else 0
            rr = rr if isinstance(rr, (list, tuple)) else [rr]
            cands = [area_cands(ax, side[0], side[1], r, side[3] if len(side) > 3 else 10, 2) for r in rr]
        else:
            cands = city_cands(ax, c['lon'], c['lat'], side, c.get('cap'))
        if c.get('gloss') and view in c.get('gloss_views', ('x', 'd')):
            t2 = txt(ax, c['gloss'], c['lon'], c['lat'], size * 0.62, color='#30363b', halo=(2.0, (1, 1, 1, 0.92)),
                     z=10, spacing='hair')
            for cd in (cands if isinstance(cands, list) else [cands]):
                if fit_gloss(P, t, t2, cd, sizes_from(size, mins), G.land_nolakes, c['label']) >= 0.97:
                    break
            qc.add(t, ax, kind='land', owner=c['label'])
            qc.add(t2, ax, kind='land', owner=c['label'])
            continue
        P.fit(t, cands, sizes_from(size, mins), G.land_nolakes, owner=c['label'], need=0.97)
        qc.add(t, ax, kind='land', owner=c['label'])
        if c.get('sub') and view in c.get('sub_views', ('x', 'd')):
            ss = size * 0.78
            t2 = txt(ax, c['sub'], c['lon'], c['lat'], ss, color='#30363b', halo=(2.2, (1, 1, 1, 0.92)), z=10,
                     spacing='hair')
            P.fit(t2, city_cands(ax, c['lon'], c['lat'], c.get('sub_side', 'b'), c.get('cap')),
                  sizes_from(ss, ss * 0.8), G.land_nolakes, owner=c['label'], need=0.97)
            qc.add(t2, ax, kind='land', owner=c['label'])
    # region labels
    for L in spec['labels']:
        p = getpos(L['pos'], view, ppds)
        if not p:
            continue
        lon, lat, size = p[:3]
        lon = wlon(ax, lon)
        rot = p[3] if len(p) > 3 else 0
        if not inview(ax, lon, lat) or ('L', L['text']) in drawn:
            continue
        drawn.add(('L', L['text']))
        st = STY[L.get('style', 'region')]
        sp = p[4] if len(p) > 4 else L.get('sp', 'thin')
        rad = p[5] if len(p) > 5 else L.get('radius', 40)
        mins = p[6] if len(p) > 6 else size * 0.75
        t = txt(ax, L['text'], lon, lat, size, rot if not isinstance(rot, (list, tuple)) else rot[0],
                color=L.get('color', st['color']), weight=st['weight'],
                ls=L.get('ls', 1.1), spacing=sp, halo=L.get('halo'))
        rg = regs.get(L.get('region')) if L.get('region') else G.land_nolakes
        if L.get('hull'):
            rg = rg.intersection(box(*L['hull'])).convex_hull.buffer(L.get('hull_buf', 0.3))
        rots = rot if isinstance(rot, (list, tuple)) else [rot]
        sea = L.get('kind') == 'sea'
        P.fit(t, [area_cands(ax, lon, lat, r, rad) for r in rots], sizes_from(size, mins), rg, need=0.985,
              invert=sea)
        qc.add(t, ax, kind=L.get('kind', 'land'), region=rg)
    for R, p in rlabels:
        rot = p[3] if len(p) > 3 else 0
        t = txt(ax, R['label'], p[0], p[1], p[2], rot if not isinstance(rot, (list, tuple)) else rot[0],
                color=R['tcolor'], weight='bold', halo=(2.0, SEA))
        rots = rot if isinstance(rot, (list, tuple)) else [rot]
        P.fit(t, [area_cands(ax, p[0], p[1], r, 80) for r in rots], [p[2]], G.land_nolakes, need=1.0,
              invert=True)
        qc.add(t, ax, kind='sea')


def legend(oax, x, y, items, size=8.2, wid=820):
    """Legend box with bottom-left corner at (x, y) px."""
    rowh = 50
    pad = 30
    hdr = 46
    def stp(sw):  # rows with many swatches use narrow ones
        return 26 if len(sw) > 6 else 40
    off = max(172, max(sum(80 if q[0] in ('line', 'rail', 'dash') else stp(sw) for q in sw) for _, sw in items) + 26)
    wid = max(wid, off + pad * 2 + max(len(l) for l, _ in items) * 2.2 * size)
    hgt = pad * 2 + hdr + rowh * len(items) - 12
    oax.add_patch(FancyBboxPatch((x, y), wid, hgt, boxstyle='round,pad=0,rounding_size=22',
                                 fc='white', ec='#cdd3d8', lw=0.8, zorder=20))
    oax.text(x + pad, y + hgt - pad - 8, spaced('KEY'), fontsize=7.2, color='#8f897f', va='center', zorder=21)
    yy = y + hgt - pad - hdr - 14
    for label, sw in items:
        sx = x + pad
        for s in sw:
            if s[0] == 'fill':
                oax.add_patch(Rectangle((sx, yy - 13), stp(sw) - 6, 26, fc=s[1], ec='#bfc5ca', lw=0.5, zorder=21))
                sx += stp(sw)
            elif s[0] == 'hatch':
                oax.add_patch(Rectangle((sx, yy - 13), 34, 26, fc=s[1], ec='none', lw=0, zorder=21))
                oax.add_patch(Rectangle((sx, yy - 13), 34, 26, fc='none', ec=s[2], lw=0, hatch=s[3], zorder=21.5))
                oax.add_patch(Rectangle((sx, yy - 13), 34, 26, fc='none', ec='#bfc5ca', lw=0.5, zorder=21.6))
                sx += 40
            elif s[0] == 'stripes':  # diagonal multi-colour stripes clipped to the swatch
                clip = Rectangle((sx, yy - 13), 34, 26, transform=oax.transData)
                cols = s[1]
                for k in range(-6, 14):
                    q = Polygon([(sx + k * 6 - 26, yy - 13), (sx + k * 6 - 20, yy - 13), (sx + k * 6 + 6, yy + 13),
                                 (sx + k * 6, yy + 13)])
                    pp = oax.fill(*q.exterior.xy, fc=cols[k % len(cols)], ec='none', lw=0, zorder=21)[0]
                    pp.set_clip_path(clip)
                oax.add_patch(Rectangle((sx, yy - 13), 34, 26, fc='none', ec=s[2] if len(s) > 2 else '#bfc5ca',
                                        lw=1.0, zorder=21.6))
                sx += 40
            elif s[0] == 'line':
                oax.plot([sx, sx + 74], [yy, yy], color=s[1], lw=2.2, ls=(0, (5, 3.2)), zorder=21)
                sx += 80
            elif s[0] == 'rail':
                oax.plot([sx, sx + 74], [yy, yy], color='white', lw=3.6, zorder=21, solid_capstyle='round')
                oax.plot([sx, sx + 74], [yy, yy], color='#2b2f33', lw=1.7, zorder=21.1, solid_capstyle='round')
                sx += 80
            elif s[0] == 'dash':  # internal boundary
                oax.add_patch(Rectangle((sx, yy - 13), 74, 26, fc=s[2] if len(s) > 2 else 'none', ec='none', zorder=21))
                oax.plot([sx + 4, sx + 70], [yy, yy], color=s[1], lw=1.2, ls=(0, (4, 2.6)), zorder=21.1)
                sx += 80
            elif s[0] == 'cap':
                oax.add_patch(Circle((sx + 17, yy), 9.5, fc='none', ec='#1f2326', lw=0.9, zorder=21))
                oax.add_patch(Circle((sx + 17, yy), 4.8, fc='#1f2326', ec='none', zorder=21))
                sx += 40
            elif s[0] == 'dot':
                oax.add_patch(Circle((sx + 17, yy), 4.2, fc='#1f2326', ec='white', lw=0.5, zorder=21))
                sx += 40
            elif s[0] == 'port':
                oax.add_patch(Rectangle((sx + 11, yy - 6), 12, 12, fc=PORT_C, ec='white', lw=0.7, zorder=21))
                sx += 40
            elif s[0] == 'post':
                oax.add_patch(plt.Polygon([(sx + 9, yy), (sx + 17, yy + 9), (sx + 25, yy), (sx + 17, yy - 9)], fc=POST_C,
                                          ec='white', lw=0.7, zorder=21))
                sx += 40
        oax.text(x + pad + off, yy, spaced(label.upper()), fontsize=size, color='#2e3338', va='center', zorder=21)
        yy -= rowh
    return (x, y, x + wid, y + hgt)


PAPER = '#f3f5f6'
NORTH = ((40, 615, 1950, 1350), -130, -52, 6.0)
SOUTH = ((2050, 40, 1600, 1725), -94, -30, -57.0)


def frame(ax, color='#b9c0c6'):
    ax.add_patch(Rectangle((0, 0), 1, 1, transform=ax.transAxes, fc='none', ec=color, lw=0.9, zorder=30,
                           clip_on=False))


def render(G, spec, view, out):
    fig = plt.figure(figsize=(W / DPI, H / DPI), dpi=DPI)
    qc = QC(fig, G)
    oax = fig.add_axes([0, 0, 1, 1], zorder=5)
    oax.set_xlim(0, W); oax.set_ylim(0, H); oax.set_axis_off()
    oax.patch.set_visible(False)
    det = spec.get('detail')
    blocks = []
    ppds = {'w': W / 360, 'a': 25.0}
    if det:
        ppds['d'] = det['box_w'][2] / (det['lon1'] - det['lon0'])
        ppds['x'] = (W - 980) / (det['x_lon1'] - det['x_lon0'])
    drawn = set()
    if view == 'w':
        fig.patch.set_facecolor(SEA)
        if det:
            x0, y0, w, h = det['box_w']
            blocks.append((x0 - 18, y0 - 18, x0 + w + 18, y0 + h + 18 + 64, 'DETAIL'))
        lb = legend(oax, 50, 45, spec['legend'], wid=spec.get('legend_w', 820))
        blocks.append(lb + ('LEGEND',))
        lc = spec.get('lon_c', 0)
        rect, lon0, lon1, lat0 = (0, 0, W, H), lc - 180, lc + 180, -95.0
        ax = setup_ax(fig, rect, lon0, lon1, lat0, z=0)
        ax._is_main = True
        draw_content(fig, ax, G, spec, 'w', qc, 0.02, ppds=ppds, blocks=blocks, drawn=drawn)
        tx, ty = 60, H - 115
        oax.text(tx, ty, spaced(spec['title']), fontsize=21, fontweight='bold', color='#1f2326', zorder=21)
        oax.text(tx, ty - 72, spaced(spec['subtitle']), fontsize=7.6, color='#7d786f', zorder=21)
        proj = 'EQUIRECTANGULAR PROJECTION'
        if spec.get('lon_c'):
            lc = spec['lon_c']
            proj += f" CENTRED ON {abs(lc):g}°{'W' if lc < 0 else 'E'}"
        oax.text(W - 50, 50, spaced(proj + ' · BASE DATA: NATURAL EARTH'), fontsize=6,
                 color='#9a958c', ha='right', va='bottom', zorder=21)
        if det:
            x0, y0, w, h = det['box_w']
            cap = 64
            oax.add_patch(FancyBboxPatch((x0 - 18, y0 - 18), w + 36, h + 36 + cap,
                                         boxstyle='round,pad=0,rounding_size=22', fc='white', ec='#cdd3d8',
                                         lw=0.8, zorder=2))
            oax.text(x0 + 4, y0 + h + cap / 2 + 2, spaced(det['title']), fontsize=7.4, color='#5b5750',
                     va='center', zorder=3)
            dax = setup_ax(fig, (x0, y0, w, h), det['lon0'], det['lon1'], det['lat0'], z=6)
            draw_content(fig, dax, G, spec, 'd', qc, 0.002, detail=True, ppds=ppds)
            frame(dax)
            la1 = det['lat0'] + h / dax._ppd
            ax.add_patch(Rectangle((wlon(ax, det['lon0']), det['lat0']), det['lon1'] - det['lon0'], la1 - det['lat0'],
                                   fc='none', ec='#3a3f44', lw=0.8, ls=(0, (2, 1.5)), zorder=7))
    elif view == 'a':
        fig.patch.set_facecolor(PAPER)
        lb = legend(oax, 40, 40, spec['legend'], wid=spec.get('legend_w', 820))
        tx, ty = 50, H - 110
        oax.text(tx, ty, spaced(spec['title']), fontsize=19, fontweight='bold', color='#1f2326', zorder=21)
        oax.text(tx, ty - 66, spaced(spec['subtitle_a']), fontsize=7.6, color='#7d786f', zorder=21)
        oax.text(W - 40, 12, spaced('EQUIRECTANGULAR · SAME SCALE IN BOTH PANELS · BASE DATA: NATURAL EARTH'),
                 fontsize=5.6, color='#9a958c', ha='right', va='bottom', zorder=21)
        for i, (rect, lon0, lon1, lat0) in enumerate((NORTH, SOUTH)):
            ax = setup_ax(fig, rect, lon0, lon1, lat0, z=1 + i)
            draw_content(fig, ax, G, spec, 'a', qc, 0.01, ppds=ppds, drawn=drawn)
            frame(ax)
            if det:
                la1 = det['x_lat0'] + (H - 120) / ppds['x']
                ax.add_patch(Rectangle((det['x_lon0'], det['x_lat0']), det['x_lon1'] - det['x_lon0'],
                                       la1 - det['x_lat0'], fc='none', ec='#3a3f44', lw=0.8, ls=(0, (2, 1.5)),
                                       zorder=7))
    else:  # 'x' full-size detail
        fig.patch.set_facecolor(PAPER)
        tx, ty = 50, H - 110
        oax.text(tx, ty, spaced(spec['title']), fontsize=13, fontweight='bold', color='#1f2326', zorder=21)
        oax.text(tx, ty - 62, spaced(det.get('x_title', det['title'])), fontsize=7.6, color='#7d786f', zorder=21)
        lb = legend(oax, 40, 40, spec.get('legend_x', spec['legend']), size=7.4, wid=880)
        ax = setup_ax(fig, (960, 60, W - 980, H - 120), det['x_lon0'], det['x_lon1'], det['x_lat0'], z=1)
        draw_content(fig, ax, G, spec, 'x', qc, 0.001, detail=True, ppds=ppds)
        frame(ax)
        # scale bar (true at the map's central latitude), above the legend
        y1 = det['x_lat0'] + (H - 120) / ax._ppd
        latc = (det['x_lat0'] + y1) / 2
        kmpx = 111.32 * math.cos(math.radians(latc)) / ax._ppd
        nice = [25, 50, 100, 200, 250, 500, 1000]
        km = max(k for k in nice if k / kmpx <= 520)
        L = km / kmpx
        sx0, sy0 = 50, lb[3] + 70
        for i in range(4):
            oax.add_patch(Rectangle((sx0 + i * L / 4, sy0), L / 4, 10, fc='#3a3f44' if i % 2 == 0 else 'white',
                                    ec='#3a3f44', lw=0.6, zorder=21))
        for k, xk in ((0, sx0), (km // 2, sx0 + L / 2), (km, sx0 + L)):
            oax.text(xk, sy0 + 26, f'{k:g}', fontsize=5.8, color='#5b5750', ha='center', va='bottom', zorder=21)
        oax.text(sx0 + L + 22, sy0 + 5, spaced('KM'), fontsize=5.8, color='#5b5750', va='center', zorder=21)
        oax.text(sx0, sy0 - 22, spaced(f"SCALE TRUE AT {abs(latc):.0f}°{'N' if latc >= 0 else 'S'}"), fontsize=5.4,
                 color='#9a958c', va='top', zorder=21)
        oax.text(W - 40, 12, spaced('EQUIRECTANGULAR · BASE DATA: NATURAL EARTH'), fontsize=5.6, color='#9a958c',
                 ha='right', va='bottom', zorder=21)
    qc.blocks = blocks
    fig.canvas.draw()
    probs = qc.run(f"{out.split('/')[-1]}")
    fig.savefig(out, dpi=DPI, facecolor=fig.get_facecolor())
    plt.close(fig)
    im = Image.open(out)
    assert im.size == (W, H), im.size
    im.convert('RGB').resize((1600, round(1600 * H / W)), Image.LANCZOS).save(out[:-4] + '_preview.jpg', quality=88)
    return probs
