"""worldkit typography and label placement.

All drawing happens on one full-canvas axes whose data units are canvas pixels (y up). Text is drawn as glyph
paths (TextPath) so we control tracking, rotation, text along curves, halos and the exact collision footprint.
`Placer` keeps every placed label, symbol and panel as an obstacle and refuses overlaps."""
import math
from functools import lru_cache
import numpy as np
import shapely
import shapely.ops
from shapely.geometry import Polygon, Point, LineString, box, MultiPolygon
from shapely.ops import unary_union
from shapely.affinity import rotate as srotate, translate as stranslate
import logging
logging.getLogger('matplotlib.font_manager').setLevel(logging.ERROR)
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.textpath import TextPath, text_to_path
from matplotlib.path import Path
from matplotlib.patches import PathPatch, Rectangle, Circle, FancyBboxPatch, Polygon as MPoly
import matplotlib.patheffects as pe
from matplotlib.transforms import Affine2D

W, H, DPI = 3840, 2160, 200
import os as _os
_DBG = _os.environ.get('WK_PDBG')
PT = 72.0 / DPI          # px -> pt for line widths

# ------------------------------------------------------------------ fonts
# The site and the EPUB use Alegreya (serif), Alegreya Sans and IBM Plex Mono (all SIL OFL); the TTFs live in
# maps/fonts so every machine renders the same maps. Alegreya ships as a variable font; static weights were
# instantiated from it with fontTools (400, 500, 700, 800, roman and italic).
import glob as _glob
_FONT_DIR = _os.path.join(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))), 'fonts')
for _f in sorted(_glob.glob(_os.path.join(_FONT_DIR, '*.ttf'))):
    try:
        fm.fontManager.addfont(_f)
    except Exception:
        pass
SANS = 'Alegreya Sans'
SANS_C = 'Alegreya Sans'
SERIF = 'Alegreya'
MONO = 'IBM Plex Mono'
FALLBACK = 'DejaVu Sans'
MIN_PX = 28          # smallest label at 3840 px wide (about 10 px at 1,400 wide)
plt.rcParams['font.family'] = [SANS, FALLBACK]


@lru_cache(maxsize=None)
def fprop(family=SANS, weight=500, style='normal'):
    return fm.FontProperties(family=[family, FALLBACK], weight=weight, style=style)


# ------------------------------------------------------------------ glyph runs
_GLYPH = {}
REF = 100.0  # glyph paths are cached at 100 px em and scaled


def _glyph(ch, fp):
    k = (ch, fp.get_family()[0], fp.get_weight(), fp.get_style())
    if k not in _GLYPH:
        if ch == ' ':
            _GLYPH[k] = None
        else:
            tp = TextPath((0, 0), ch, size=REF, prop=fp)
            _GLYPH[k] = (tp.vertices.copy(), tp.codes.copy() if tp.codes is not None else None)
    return _GLYPH[k]


@lru_cache(maxsize=200000)
def _adv(s, fam, weight, style):
    fp = fprop(fam, weight, style)
    w, h, d = text_to_path.get_text_width_height_descent(s, fp, ismath=False)
    return w  # at fp size (default 10 pt -> in font units of 'size'); we normalise below


def advances(text, fp):
    """x offset of each glyph start for a 1 px em (kerning included), and total advance."""
    fam, wt, st = fp.get_family()[0], fp.get_weight(), fp.get_style()
    base = fp.get_size_in_points()
    xs = [_adv(text[:i], fam, wt, st) / base if i else 0.0 for i in range(len(text) + 1)]
    return xs[:-1], xs[-1]


class Run:
    """One line of text laid out at size `px` (em in canvas px) with tracking (em)."""

    def __init__(self, text, fp, px, track=0.0):
        self.text, self.fp, self.px, self.track = text, fp, px, track
        xs, total = advances(text, fp)
        n = len(text)
        self.x = [x * px + i * track * px for i, x in enumerate(xs)]
        self.w = total * px + max(0, n - 1) * track * px
        self.caps = text.upper() == text
        self.asc = (0.72 if self.caps else 0.74) * px   # cap / ascender height used for boxes
        self.desc = (0.0 if self.caps and not any(c in text for c in 'QJ,;') else 0.22) * px

    def glyph_paths(self):
        out = []
        for ch, x in zip(self.text, self.x):
            g = _glyph(ch, self.fp)
            if g is None:
                continue
            v, c = g
            # glyph advance for centring along curves
            out.append((x, v * (self.px / REF), c, ch))
        return out


def char_w(ch, fp, px):
    xs, total = advances(ch, fp)
    return total * px


class Label:
    """A laid-out (multi-line) label. Anchor = centre of the block. Footprint = rotated line boxes."""

    def __init__(self, lines, fp, px, track=0.0, leading=1.18, align='center'):
        self.runs = [Run(t, fp, px, track) for t in lines]
        self.px, self.leading, self.align = px, leading, align
        self.w = max(r.w for r in self.runs)
        n = len(self.runs)
        self.line_h = leading * px
        a0 = self.runs[0].asc
        dl = self.runs[-1].desc
        self.h = a0 + (n - 1) * self.line_h + dl

    def boxes(self, cx, cy, ang=0.0, pad=0.0, halign=None):
        """per-line rectangles (shapely) at centre (cx, cy), rotated by ang degrees."""
        polys = []
        top = self.h / 2
        al = halign or self.align
        for i, r in enumerate(self.runs):
            base = top - self.runs[0].asc - i * self.line_h
            if al == 'center':
                x0 = -r.w / 2
            elif al == 'left':
                x0 = -self.w / 2
            else:
                x0 = self.w / 2 - r.w
            b = box(x0 - pad, base - r.desc - pad, x0 + r.w + pad, base + r.asc + pad)
            polys.append(b)
        g = unary_union(polys) if len(polys) > 1 else polys[0]
        if ang:
            g = srotate(g, ang, origin=(0, 0))
        return stranslate(g, cx, cy)

    def path(self, cx, cy, ang=0.0, halign=None):
        verts, codes = [], []
        top = self.h / 2
        al = halign or self.align
        for i, r in enumerate(self.runs):
            base = top - self.runs[0].asc - i * self.line_h
            if al == 'center':
                x0 = -r.w / 2
            elif al == 'left':
                x0 = -self.w / 2
            else:
                x0 = self.w / 2 - r.w
            for x, v, c, ch in r.glyph_paths():
                vv = v + np.array([x0 + x, base])
                verts.append(vv)
                codes.append(c if c is not None else np.full(len(vv), Path.LINETO))
        if not verts:
            return None
        V = np.vstack(verts); C = np.concatenate(codes)
        if ang:
            t = math.radians(ang)
            R = np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])
            V = V @ R.T
        V = V + np.array([cx, cy])
        return Path(V, C)


def draw_path_text(ax, path, color, halo=None, halo_w=0.0, z=50, alpha=1.0):
    if path is None:
        return None
    pa = PathPatch(path, fc=color, ec='none', lw=0, zorder=z, alpha=alpha)
    if halo and halo_w:
        pa.set_path_effects([pe.withStroke(linewidth=halo_w * PT * 2, foreground=halo, alpha=0.92), pe.Normal()])
    ax.add_patch(pa)
    return pa


# ------------------------------------------------------------------ text styles
class Style:
    def __init__(self, family=SANS, weight=500, style='normal', px=30, color='#33302b', track=0.0, caps=False,
                 halo='#ffffff', halo_w=3.0, leading=1.15, min_px=None, floor=MIN_PX):
        self.family, self.weight, self.style = family, weight, style
        self.px, self.color, self.track, self.caps = px, color, track, caps
        self.halo, self.halo_w, self.leading = halo, halo_w, leading
        self.min_px = min_px or px
        self.floor = floor

    @property
    def fp(self):
        return fprop(self.family, self.weight, self.style)

    def __call__(self, **kw):
        s = Style(self.family, self.weight, self.style, self.px, self.color, self.track, self.caps, self.halo,
                  self.halo_w, self.leading, self.min_px, self.floor)
        for k, v in kw.items():
            setattr(s, k, v)
        return s

    def label(self, text, px=None, lines=None):
        t = text.upper() if self.caps else text
        ls = lines or t.split('\n')
        if self.caps:
            ls = [l.upper() for l in ls]
        return Label(ls, self.fp, max(px or self.px, self.floor), self.track, self.leading)


def splits(text, max_lines=3):
    """Line-break variants: as given, then balanced 2- and 3-line splits at spaces."""
    if '\n' in text:
        return [text.split('\n')]
    words = text.split(' ')
    out = [[text]]
    if len(words) >= 2 and max_lines >= 2:
        best = sorted(range(1, len(words)), key=lambda i: abs(len(' '.join(words[:i])) - len(' '.join(words[i:]))))
        for i in best[:2]:
            out.append([' '.join(words[:i]), ' '.join(words[i:])])
    if len(words) >= 3 and max_lines >= 3:
        n = len(text) / 3
        best, bd = None, 1e9
        for i in range(1, len(words) - 1):
            for j in range(i + 1, len(words)):
                ls = [' '.join(words[:i]), ' '.join(words[i:j]), ' '.join(words[j:])]
                d = max(abs(len(l) - n) for l in ls)
                if d < bd:
                    bd, best = d, ls
        if best:
            out.append(best)
    return out


# ------------------------------------------------------------------ placement
class Placer:
    def __init__(self, ax, frame=None, zoff=0.0):
        self.ax = ax
        self.zoff = zoff
        self.obs = []        # (geom, tag)
        self.tree = None
        self.dirty = True
        self.log = []        # placed label records for QC
        self.unplaced = []
        self.frame = frame or box(0, 0, W, H)

    # obstacles
    def add(self, g, tag='obs'):
        if g is None or g.is_empty:
            return
        self.obs.append((g, tag)); self.dirty = True

    def add_rect(self, x0, y0, x1, y1, tag='panel'):
        self.add(box(x0, y0, x1, y1), tag)

    def _tree(self):
        if self.dirty:
            self.tree = shapely.STRtree([g for g, t in self.obs]) if self.obs else None
            self.dirty = False
        return self.tree

    def free(self, g, ignore=()):
        if not self.frame.contains(g):
            return False
        t = self._tree()
        if t is None:
            return True
        for i in t.query(g, predicate='intersects'):
            if self.obs[i][1] not in ignore:
                return False
        return True

    def hits(self, g, ignore=()):
        t = self._tree()
        if t is None:
            return []
        return [self.obs[i][1] for i in t.query(g, predicate='intersects') if self.obs[i][1] not in ignore]

    # drawing a placed label
    def put(self, lab, cx, cy, ang, style, tag, z=60, halign=None, record=True, kind='label', pad=None):
        p = lab.path(cx, cy, ang, halign)
        draw_path_text(self.ax, p, style.color, style.halo, style.halo_w, z=z + self.zoff)
        pad = style.px * 0.18 if pad is None else pad
        fp = lab.boxes(cx, cy, ang, pad=pad, halign=halign)
        self.add(fp, tag)
        if record:
            self.log.append(dict(tag=tag, kind=kind, text=' / '.join(r.text for r in lab.runs), x=cx, y=cy,
                                 px=lab.px, geom=lab.boxes(cx, cy, ang, pad=0, halign=halign)))
        return fp

    # ---- area label inside a polygon (pixel geometry)
    def area(self, poly, text, style, tag, sizes=None, max_lines=2, rotate=True, need=0.985, z=60, ignore=(),
             commit=True, prefer=None, max_angle=70, max_off=None, centre=None, forbid=None):
        if poly is None or poly.is_empty:
            return None
        poly = poly.buffer(0)
        sizes = sizes or _size_steps(style.px, style.min_px)
        polys = sorted(_polyparts(poly), key=lambda p: -p.area)
        main = polys[0]
        cands_pts = _interior_points(main, prefer)
        try:
            vc = shapely.ops.polylabel(main, tolerance=max(1.0, math.sqrt(main.area) / 60))
            vc = (vc.x, vc.y)
        except Exception:
            vc = (main.centroid.x, main.centroid.y)
        if prefer is not None:
            vc = prefer
        angs = [0.0]
        if rotate:
            a = _long_axis_angle(main)
            if a is not None and abs(a) > 4:
                angs = [0.0, max(-max_angle, min(max_angle, a))]
        best = None
        for px in sizes:
            for ls in splits(text if not style.caps else text.upper(), max_lines):
                lab = style.label(text, px=px, lines=ls)
                if lab.w > main.bounds[2] - main.bounds[0] + 2 * lab.h and lab.w > main.bounds[3] - main.bounds[1] + 2 * lab.h:
                    continue
                for ang in angs:
                    for (x, y, d) in cands_pts:
                        if max_off is not None and math.hypot(x - (centre or vc)[0], y - (centre or vc)[1]) > max_off:
                            continue
                        fpg = lab.boxes(x, y, ang, pad=0)
                        if fpg.area <= 0:
                            continue
                        inside = fpg.intersection(poly).area / fpg.area
                        if inside < need:
                            continue
                        if forbid is not None and fpg.intersects(forbid):
                            continue
                        if not self.free(lab.boxes(x, y, ang, pad=px * 0.18), ignore):
                            continue
                        score = (min(d, 1.6 * lab.h) - 0.12 * math.hypot(x - vc[0], y - vc[1])
                                 - 0.15 * abs(ang) - 6 * (len(ls) - 1))
                        if best is None or score > best[0]:
                            best = (score, lab, x, y, ang)
                    if best:
                        break
                if best:
                    break
            if best:
                break
        if best is None:
            return None
        _, lab, x, y, ang = best
        if commit:
            self.put(lab, x, y, ang, style, tag, z=z, kind='area')
        return dict(lab=lab, x=x, y=y, ang=ang)

    # ---- label next to a point (8 positions), optionally further out with a leader
    def point(self, x, y, text, style, tag, r=6.0, order=None, z=62, ignore=(), lines=None, max_lines=2,
              leader=False, dists=None, sizes=None, avoid_tags=None, commit=True, prefer_sea=None,
              penalty=None, leader_min=28, anchor_dot=False, first_fit=True, leader_ignore=(), dist_w=1.0,
              pen_w=650, forbid=None):
        """Try the 8 classic positions (order = preference), then further out (dists) with a leader line.
        penalty: geometry the label should avoid covering (e.g. other states' land): cost per covered fraction."""
        order = order or ['r', 'l', 'tr', 'br', 'tl', 'bl', 't', 'b']
        variants = [lines] if lines else splits(text if not style.caps else text.upper(), max_lines)
        dists = dists or [0]
        sizes = sizes or [style.px]
        for px in sizes:
            best = None
            for di, dd in enumerate(dists):
                for vi, ls in enumerate(variants):
                    lab = style.label(text, px=px, lines=ls)
                    for pi, pos in enumerate(order):
                        cx, cy, hal = _offset(pos, x, y, r + dd + px * 0.22, lab)
                        fpg = lab.boxes(cx, cy, 0, pad=px * 0.16, halign=hal)
                        if forbid is not None and fpg.intersects(forbid):
                            continue
                        if not self.free(fpg, ignore):
                            if _DBG and _DBG in tag:
                                print('   PDBG box', tag, dd, pos, self.hits(fpg, ignore)[:4], self.frame.contains(fpg))
                            continue
                        if prefer_sea is not None and prefer_sea.intersects(lab.boxes(cx, cy, 0, halign=hal)):
                            continue
                        lead = None
                        if dd >= leader_min:
                            bb = lab.boxes(cx, cy, 0, pad=px * 0.12, halign=hal)
                            q = shapely.ops.nearest_points(bb.boundary, Point(x, y))[0]
                            lead = LineString([(x, y), (q.x, q.y)])
                            if lead.length > r + 2:
                                lead = shapely.ops.substring(lead, r + 1.5, lead.length)
                            if self.hits(lead.buffer(1.2), ignore=ignore + (tag,) + tuple(leader_ignore)):
                                if _DBG and _DBG in tag:
                                    print('   PDBG lead', tag, dd, pos, self.hits(lead.buffer(1.2), ignore=ignore + (tag,) + tuple(leader_ignore))[:4])
                                continue
                        cost = dd * dist_w + pi * 4 + vi * 10
                        if penalty is not None:
                            bx = lab.boxes(cx, cy, 0, halign=hal)
                            cost += pen_w * bx.intersection(penalty).area / max(1, bx.area)
                        if best is None or cost < best[0]:
                            best = (cost, lab, cx, cy, hal, lead, pos)
                if best is not None and first_fit and penalty is None:
                    break
                if best is not None and di + 1 < len(dists) and best[0] < dists[di + 1] * dist_w:
                    break
            if best is None:
                continue
            cost, lab, cx, cy, hal, lead, pos = best
            if commit:
                self.put(lab, cx, cy, 0, style, tag, z=z, halign=hal, kind='point')
                if lead is not None:
                    xs, ys = lead.xy
                    self.ax.plot(xs, ys, color=style.color, lw=1.5 * PT, zorder=z - 1 + self.zoff, alpha=0.85,
                                 solid_capstyle='round')
                    self.add(lead.buffer(1.5), tag + ':leader')
                    if anchor_dot:
                        self.ax.add_patch(Circle((x, y), 3.2, fc=style.color, ec='none', zorder=z - 1 + self.zoff))
            return dict(lab=lab, x=cx, y=cy, pos=pos, lead=lead)
        return None

    # ---- a two-part label (e.g. STATE over Capital) next to a point, left-aligned or right-aligned as a block
    def point_pair(self, x, y, text1, st1, text2, st2, tag, r=8.0, dists=(0, 10, 24, 40, 60), z=62, ignore=(),
                   penalty=None, pen_w=420, dist_w=2.0, leader_ignore=(), tag2=None, forbid=None):
        best = None
        variants = splits(text1.upper() if st1.caps else text1, 2)
        for dd in dists:
            for vi, ls in enumerate(variants):
                l1 = st1.label(text1, lines=ls)
                l2 = st2.label(text2)
                gap = 0.12 * st1.px
                bw, bh = max(l1.w, l2.w), l1.h + gap + l2.h
                for pi, pos in enumerate(['r', 'l', 'tr', 'br', 'tl', 'bl', 't', 'b']):
                    d = r + dd + st1.px * 0.22
                    dx = {'r': 1, 'l': -1, 't': 0, 'b': 0, 'tr': 0.72, 'br': 0.72, 'tl': -0.72, 'bl': -0.72}[pos]
                    dy = {'r': 0, 'l': 0, 't': 1, 'b': -1, 'tr': 0.72, 'br': -0.72, 'tl': 0.72, 'bl': -0.72}[pos]
                    cx = x + dx * d + (bw / 2 if dx > 0 else -bw / 2 if dx < 0 else 0)
                    cy = y + dy * d + (bh / 2 if dy > 0 else -bh / 2 if dy < 0 else 0)
                    hal = 'left' if dx > 0 else 'right' if dx < 0 else 'center'
                    # line centres inside the block
                    if hal == 'left':
                        c1x, c2x = cx - bw / 2 + l1.w / 2, cx - bw / 2 + l2.w / 2
                    elif hal == 'right':
                        c1x, c2x = cx + bw / 2 - l1.w / 2, cx + bw / 2 - l2.w / 2
                    else:
                        c1x = c2x = cx
                    c1y = cy + bh / 2 - l1.h / 2
                    c2y = cy - bh / 2 + l2.h / 2
                    g = unary_union([l1.boxes(c1x, c1y, 0, pad=st1.px * 0.15),
                                     l2.boxes(c2x, c2y, 0, pad=st2.px * 0.15)])
                    if forbid is not None and g.intersects(forbid):
                        continue
                    if not self.free(g, ignore):
                        continue
                    lead = None
                    if dd >= 28:
                        q = shapely.ops.nearest_points(g.boundary, Point(x, y))[0]
                        lead = LineString([(x, y), (q.x, q.y)])
                        if lead.length > r + 2:
                            lead = shapely.ops.substring(lead, r + 1.5, lead.length)
                        if self.hits(lead.buffer(1.2), ignore=tuple(ignore) + (tag,) + tuple(leader_ignore)):
                            continue
                    cost = dd * dist_w + pi * 4 + vi * 10
                    if penalty is not None:
                        cost += pen_w * g.intersection(penalty).area / max(1, g.area)
                    if best is None or cost < best[0]:
                        best = (cost, l1, l2, c1x, c1y, c2x, c2y, lead)
            if best is not None and best[0] < (dd + 1) * dist_w + 40:
                break
        if best is None:
            return None
        _, l1, l2, c1x, c1y, c2x, c2y, lead = best
        self.put(l1, c1x, c1y, 0, st1, tag, z=z, kind='point')
        self.put(l2, c2x, c2y, 0, st2, tag2 or (tag + ':cap'), z=z, kind='point')
        if lead is not None:
            xs, ys = lead.xy
            self.ax.plot(xs, ys, color=st1.color, lw=1.5 * PT, zorder=z - 1 + self.zoff, alpha=0.85)
            self.add(lead.buffer(1.5), tag + ':leader')
        return True

    # ---- rotated label parallel to an elongated shape, on it or just beside it
    def beside(self, poly, text, style, tag, sizes=None, z=60, ignore=(), offsets=None, penalty=None,
               max_angle=90, min_aspect=3.0, max_len_frac=1.15, pen_w=200):
        main = max(_polyparts(poly.buffer(0)), key=lambda p: p.area)
        a = _long_axis_angle(main, min_aspect)
        if a is None:
            return None
        mrr = main.minimum_rotated_rectangle
        cc = list(mrr.exterior.coords)
        long_len = max(math.hypot(cc[1][0] - cc[0][0], cc[1][1] - cc[0][1]),
                       math.hypot(cc[2][0] - cc[1][0], cc[2][1] - cc[1][1]))
        a = max(-max_angle, min(max_angle, a))
        if a <= -89.5:
            a = 90
        c = shapely.ops.polylabel(main, tolerance=1.0)
        t = math.radians(a)
        nx, ny = -math.sin(t), math.cos(t)
        sizes = sizes or _size_steps(style.px, style.min_px)
        offsets = offsets or [0, 30, -30, 50, -50, 70, -70]
        for px in sizes:
            lab = style.label(text, px=px)
            if lab.w > long_len * max_len_frac:
                continue
            best = None
            for off in offsets:
                for slide in (0, 25, -25, 50, -50):
                    cx = c.x + nx * off + math.cos(t) * slide
                    cy = c.y + ny * off + math.sin(t) * slide
                    fpg = lab.boxes(cx, cy, a, pad=px * 0.18)
                    if not self.free(fpg, ignore):
                        continue
                    if off == 0 and fpg.difference(main.buffer(2)).area / fpg.area > 0.02:
                        continue
                    cost = abs(off) + abs(slide) * 2
                    if penalty is not None:
                        cost += pen_w * fpg.intersection(penalty).area / fpg.area
                    if best is None or cost < best[0]:
                        best = (cost, cx, cy)
            if best:
                self.put(lab, best[1], best[2], a, style, tag, z=z, kind='area')
                return dict(lab=lab, x=best[1], y=best[2], ang=a)
        return None

    # ---- text along a pixel polyline (curved)
    def along(self, xy, text, style, tag, offset=0.0, z=61, ignore=(), starts=None, commit=True, min_len_frac=1.0,
              max_turn=28, keep_dir=False):
        xy = np.asarray(xy, float)
        if len(xy) < 2:
            return None
        lab = style.label(text)
        run = lab.runs[0]
        L = _cumlen(xy)
        total = L[-1]
        if total < run.w * min_len_frac + 10:
            return None
        cands = starts if starts is not None else list(np.linspace(0.05, 0.95, 19))
        best = None
        for frac in cands:
            mid = frac * total
            s0 = mid - run.w / 2
            if s0 < 0 or s0 + run.w > total:
                continue
            res = _glyphs_along(xy, L, run, s0, offset, keep_dir)
            if res is None:
                continue
            boxes, turn = res
            if turn > max_turn:
                continue
            fpg = unary_union([b for b, *_ in boxes]).buffer(style.px * 0.12)
            if not self.free(fpg, ignore):
                continue
            score = -abs(frac - 0.5) - turn / 60
            if best is None or score > best[0]:
                best = (score, s0, boxes, fpg)
        if best is None:
            return None
        _, s0, boxes, fpg = best
        if commit:
            verts, codes = [], []
            for b, gx, gy, ang, (x, v, c, ch), w in boxes:
                t = math.radians(ang)
                R = np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])
                vv = (v - np.array([w / 2, 0])) @ R.T + np.array([gx, gy])
                verts.append(vv); codes.append(c if c is not None else np.full(len(vv), Path.LINETO))
            if verts:
                draw_path_text(self.ax, Path(np.vstack(verts), np.concatenate(codes)), style.color, style.halo,
                               style.halo_w, z=z + self.zoff)
            self.add(fpg, tag)
            self.log.append(dict(tag=tag, kind='along', text=text, x=float(fpg.centroid.x), y=float(fpg.centroid.y),
                                 px=style.px, geom=unary_union([b for b, *_ in boxes])))
        return dict(s0=s0)


def _size_steps(px, min_px):
    out, p = [], px
    while p >= min_px - 1e-6:
        out.append(p); p *= 0.9
    if not out or out[-1] > min_px:
        out.append(min_px)
    return out


def _polyparts(g):
    if g.geom_type == 'Polygon':
        return [g]
    return [p for p in getattr(g, 'geoms', []) if p.geom_type == 'Polygon']


def _interior_points(poly, prefer=None, n=140):
    """candidate centres inside a polygon, scored by distance to the edge (bigger first)."""
    pts = []
    try:
        c = shapely.ops.polylabel(poly, tolerance=max(1.0, math.sqrt(poly.area) / 60))
        pts.append((c.x, c.y))
    except Exception:
        pass
    minx, miny, maxx, maxy = poly.bounds
    step = max(4.0, math.sqrt(poly.area / n))
    xs = np.arange(minx + step / 2, maxx, step); ys = np.arange(miny + step / 2, maxy, step)
    if len(xs) and len(ys):
        X, Y = np.meshgrid(xs, ys)
        X, Y = X.ravel(), Y.ravel()
        ins = shapely.contains_xy(poly, X, Y)
        pts += list(zip(X[ins], Y[ins]))
    if prefer is not None:
        pts.append(prefer)
    bnd = poly.boundary
    out = []
    for x, y in pts:
        d = bnd.distance(Point(x, y))
        if prefer is not None:
            d -= 0.25 * math.hypot(x - prefer[0], y - prefer[1])
        out.append((x, y, d))
    out.sort(key=lambda t: -t[2])
    return out[:220]


def _long_axis_angle(poly, min_aspect=1.8):
    try:
        mrr = poly.minimum_rotated_rectangle
    except Exception:
        return None
    c = list(mrr.exterior.coords)
    if len(c) < 4:
        return None
    e1 = (c[1][0] - c[0][0], c[1][1] - c[0][1]); e2 = (c[2][0] - c[1][0], c[2][1] - c[1][1])
    l1, l2 = math.hypot(*e1), math.hypot(*e2)
    e, lo, sh = (e1, l1, l2) if l1 >= l2 else (e2, l2, l1)
    if sh <= 0 or lo / sh < min_aspect:
        return None
    a = math.degrees(math.atan2(e[1], e[0]))
    if a > 90:
        a -= 180
    if a < -90:
        a += 180
    return a


def _offset(pos, x, y, d, lab):
    """centre of a label block for a position code around (x, y); returns (cx, cy, halign)."""
    w, h = lab.w, lab.h
    dd = d * 0.72
    if pos == 'r':
        return x + d + w / 2, y, 'left'
    if pos == 'l':
        return x - d - w / 2, y, 'right'
    if pos == 't':
        return x, y + d + h / 2, 'center'
    if pos == 'b':
        return x, y - d - h / 2, 'center'
    if pos == 'tr':
        return x + dd + w / 2, y + dd + h / 2, 'left'
    if pos == 'br':
        return x + dd + w / 2, y - dd - h / 2, 'left'
    if pos == 'tl':
        return x - dd - w / 2, y + dd + h / 2, 'right'
    if pos == 'bl':
        return x - dd - w / 2, y - dd - h / 2, 'right'
    raise ValueError(pos)


def _cumlen(xy):
    d = np.hypot(*np.diff(xy, axis=0).T)
    return np.concatenate([[0], np.cumsum(d)])


def _at(xy, L, s):
    i = int(np.clip(np.searchsorted(L, s) - 1, 0, len(L) - 2))
    seg = L[i + 1] - L[i]
    t = 0 if seg == 0 else (s - L[i]) / seg
    p = xy[i] + t * (xy[i + 1] - xy[i])
    return p


def _tangent(xy, L, s, h=6.0):
    a = _at(xy, L, max(0, s - h)); b = _at(xy, L, min(L[-1], s + h))
    return math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))


def _glyphs_along(xy, L, run, s0, offset, keep_dir=False):
    # read left to right: if the path runs leftwards here, reverse it
    a = _at(xy, L, s0); b = _at(xy, L, s0 + run.w)
    if b[0] < a[0] and not keep_dir:
        xy = xy[::-1]; L = _cumlen(xy); s0 = L[-1] - s0 - run.w
    gl = run.glyph_paths()
    out, angs = [], []
    for k, (x, v, c, ch) in enumerate(gl):
        nxt = run.x[run.text.index(ch, 0)] if False else None
        w = char_w(ch, run.fp, run.px)
        s = s0 + x + w / 2
        p = _at(xy, L, s)
        ang = _tangent(xy, L, s, h=max(4, run.px * 0.6))
        t = math.radians(ang)
        nx, ny = -math.sin(t), math.cos(t)
        gx, gy = p[0] + nx * offset, p[1] + ny * offset
        bb = box(-w / 2 - 1, -run.desc - 1, w / 2 + 1, run.asc + 1)
        bb = stranslate(srotate(bb, ang, origin=(0, 0)), gx, gy)
        out.append((bb, gx, gy, ang, (x, v, c, ch), w))
        angs.append(ang)
    if not out:
        return None
    a = np.unwrap(np.radians(angs))
    turn = math.degrees(a.max() - a.min()) if len(a) > 1 else 0
    if abs(math.degrees(np.mean(a))) > 95 and not keep_dir:
        return None
    return out, turn


# ------------------------------------------------------------------ geometry drawing helpers (pixel coords)
def geom_path(g):
    verts, codes = [], []

    def ring(r):
        xy = np.asarray(r.coords)
        if len(xy) < 3:
            return
        verts.extend(xy[:, :2].tolist())
        codes.extend([Path.MOVETO] + [Path.LINETO] * (len(xy) - 2) + [Path.CLOSEPOLY])

    for p in _polyparts(g) if g.geom_type != 'GeometryCollection' else [q for q in g.geoms if q.geom_type == 'Polygon']:
        if p.is_empty:
            continue
        ring(p.exterior)
        for i in p.interiors:
            ring(i)
    if g.geom_type == 'GeometryCollection':
        for q in g.geoms:
            if q.geom_type == 'MultiPolygon':
                for p in q.geoms:
                    ring(p.exterior)
                    for i in p.interiors:
                        ring(i)
    if not verts:
        return None
    return Path(np.array(verts), codes)


def fill(ax, g, fc, ec='none', lw=0.0, z=2, alpha=1.0, hatch=None, hatch_color=None, clip=None, **kw):
    if g is None or g.is_empty:
        return None
    p = geom_path(g)
    if p is None:
        return None
    pa = PathPatch(p, fc=fc, ec=ec if not hatch else (hatch_color or ec), lw=lw * PT, zorder=z, alpha=alpha,
                   hatch=hatch, joinstyle='round', **kw)
    if clip is not None:
        pa.set_clip_path(clip)
    ax.add_patch(pa)
    return pa


def lines(ax, g, color, lw, z=3, alpha=1.0, ls='-', cap='round', clip=None, dashes=None):
    if g is None or g.is_empty:
        return
    segs = []

    def add(l):
        if l.geom_type == 'LineString':
            segs.append(np.asarray(l.coords)[:, :2])
        elif l.geom_type in ('MultiLineString', 'GeometryCollection'):
            for q in l.geoms:
                add(q)
        elif l.geom_type in ('Polygon',):
            add(l.exterior)
            for i in l.interiors:
                add(LineString(i.coords))
        elif l.geom_type == 'MultiPolygon':
            for q in l.geoms:
                add(q)
        elif l.geom_type == 'LinearRing':
            segs.append(np.asarray(l.coords)[:, :2])

    add(g)
    from matplotlib.collections import LineCollection
    lc = LineCollection(segs, colors=color, linewidths=lw * PT, zorder=z, alpha=alpha, capstyle=cap, joinstyle='round')
    if dashes:
        lc.set_linestyle((0, dashes))
    elif ls != '-':
        lc.set_linestyle(ls)
    if clip is not None:
        lc.set_clip_path(clip)
    ax.add_collection(lc)
    return lc


def polyline(ax, xy, color, lw, z=5, alpha=1.0, dashes=None, cap='round', clip=None):
    xy = np.asarray(xy)
    l, = ax.plot(xy[:, 0], xy[:, 1], color=color, lw=lw * PT, zorder=z, alpha=alpha, solid_capstyle=cap,
                 dash_capstyle=cap, solid_joinstyle='round')
    if dashes:
        l.set_dashes(dashes)
    if clip is not None:
        l.set_clip_path(clip)
    return l


def text(ax, x, y, s, style, ha='left', va='baseline', z=70, ang=0.0, record=None):
    """Plain text drawn as glyph paths; (x, y) = baseline start for ha='left'."""
    lab = style.label(s)
    if ha == 'left':
        cx = x + lab.w / 2
    elif ha == 'right':
        cx = x - lab.w / 2
    else:
        cx = x
    if va == 'baseline':
        cy = y + lab.runs[0].asc - lab.h / 2
    elif va == 'top':
        cy = y - lab.h / 2
    elif va == 'center':
        cy = y
    else:
        cy = y + lab.h / 2
    p = lab.path(cx, cy, ang, halign={'left': 'left', 'right': 'right', 'center': 'center'}[ha])
    draw_path_text(ax, p, style.color, style.halo if style.halo_w else None, style.halo_w, z=z)
    g = lab.boxes(cx, cy, ang, halign={'left': 'left', 'right': 'right', 'center': 'center'}[ha])
    if record is not None:
        record.add(g.buffer(2), 'text')
    return lab, g


def new_canvas(bg):
    fig = plt.figure(figsize=(W / DPI, H / DPI), dpi=DPI)
    fig.patch.set_facecolor(bg)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W); ax.set_ylim(0, H)
    ax.set_axis_off()
    ax.add_patch(Rectangle((0, 0), W, H, fc=bg, ec='none', zorder=0))
    return fig, ax


def save(fig, path, quality=92):
    import io
    from PIL import Image
    buf = io.BytesIO()
    fig.savefig(buf, format='png', dpi=DPI, facecolor=fig.get_facecolor())
    plt.close(fig)
    buf.seek(0)
    im = Image.open(buf).convert('RGB')
    if im.size != (W, H):
        im = im.resize((W, H), Image.LANCZOS)
    im.save(path, quality=quality, subsampling=0, optimize=True)
    return path
