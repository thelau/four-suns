"""City fact board for Qosqo 2035 (Tawantinsuyu). Code-drawn, 3840x2160.
Data: canon/inca/atlas_factboard.md. Signs: canon/inca/glyphs/ (tocapu cells T01-T24). Numerals: knot numerals from
scripts/script_boards/inca.py (numeral()). Output: canon/inca/city_factboard.png/.jpg
Run: python scripts/script_boards/factboard_inca.py
"""
import math
import os
import shutil
import sys

import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from factboard_common import Canvas, W, H, K, panel, pyramid, stackbar, donut, climate, mix  # noqa: E402
import inca as I  # noqa: E402

ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
GL = os.path.join(ROOT, 'canon', 'inca', 'glyphs')
OUT = os.path.join(ROOT, 'canon', 'inca', 'city_factboard')

P = I.P
RED, WINE, OCHRE, TAN, INK = P['red'], P['wine'], P['ochre'], P['tan'], P['black']
CREAMK, NAVY, GREEN, PURPLE, BROWN = P['cream'], P['navy'], P['green'], P['purple'], P['brown']
BG = (234, 224, 200)
PANEL = (244, 238, 221)
GREY = (92, 88, 82)
GRID = (210, 198, 170)
PAL = dict(panel=PANEL, ink=INK, head=INK, headtxt=BG, headsub=(200, 190, 165))


def t(n):
    return os.path.join(GL, n + '.png')


# ------------------------------------------------------------------ data (canon/inca/atlas_factboard.md)
SUYU = {'centre': INK, 'chin': NAVY, 'anti': GREEN, 'qulla': RED, 'kunti': OCHRE}
DISTRICTS = [  # n, short name, suyu, population, km2
    (1, 'Qosqo core', 'centre', 90000, 6), (2, 'Saqsaywaman', 'chin', 110000, 9), (3, 'Toqokachi', 'anti', 220000, 10),
    (4, 'Karmenqa', 'chin', 300000, 12), (5, 'Kayaukachi', 'kunti', 330000, 12), (6, 'Wanchaq', 'qulla', 260000, 10),
    (7, 'Rimaqpampa', 'qulla', 330000, 11), (8, 'Larapa', 'anti', 620000, 16), (9, 'Qayra', 'qulla', 330000, 18),
    (10, "Huancaro, Ch'oqo", 'kunti', 400000, 14), (11, 'Tipon, Saylla', 'qulla', 480000, 16),
    (12, 'Huacarpay', 'qulla', 530000, 26)]
assert sum(d[3] for d in DISTRICTS) == 4000000 and sum(d[4] for d in DISTRICTS) == 160

BANDS = ['0-9', '10-19', '20-29', '30-39', '40-49', '50-59', '60-69', '70-79', '80+']
MEN = [63, 60, 80, 77, 70, 57, 42, 25, 16]
WOMEN = [60, 57, 80, 77, 72, 60, 47, 31, 26]
assert sum(MEN) == 490 and sum(WOMEN) == 510

LANGS = [('Runa Simi (Quechua)', 820, GREEN), ('Aymara', 55, RED), ('Kichwa', 30, OCHRE), ('Chinese', 25, NAVY),
         ('Amazonian languages', 22, PURPLE), ('Muchik, coastal', 15, TAN), ('Spanish', 8, WINE),
         ('Mapudungun', 8, BROWN), ('Tagalog, Philippine', 5, (200, 110, 100)), ('Others', 12, (150, 146, 138))]
assert sum(v for _, v, _ in LANGS) == 1000

MODES = [('Walking', 350, TAN, 'T07_nan'), ('Valley trams', 260, GREEN, 'T08_anta_nan'), ('Valley rail line', 120, RED, 'T08_anta_nan'),
         ('Gondola', 90, OCHRE, 'T09_waska'), ('Bicycle, e-cycle', 70, NAVY, None), ('State e-coaches', 50, PURPLE, None),
         ('Hired trikes', 30, BROWN, None), ('Rack, inclines', 30, (150, 146, 138), None)]
assert sum(v for _, v, _, _ in MODES) == 1000

MONTHS = 'JFMAMJJASOND'
HIGH = [20, 20, 20, 21, 21, 21, 20, 21, 22, 22, 22, 21]
LOW = [8, 8, 8, 6, 3, 1, 1, 2, 5, 6, 7, 8]
RAIN = [160, 135, 110, 45, 10, 4, 4, 8, 22, 45, 75, 115]
assert sum(RAIN) == 733


def fmt(n):
    return f'{n:,}'


# ------------------------------------------------------------------ knot numerals on tiles
def knot_tile(c, x, y, value, col, hunu=False, size=30, pad=14, w=84, height=None):
    """Knot numeral on a tile (dark tile for light cords, cream tile for dark cords). Returns (w, h)."""
    nh = I.numeral_height(value, size) + (size * 0.7 if hunu else 0)
    h = height or nh + 2 * pad
    light = sum(col) > 330
    bgc = (46, 40, 34) if light else (230, 220, 196)
    c.rect(x, y, x + w, y + h, fill=bgc, outline=INK, w=2, r=8)
    pen = I.Pen(c.im, K)
    top = y + (h - nh) / 2 + (size * 0.7 if hunu else 0)
    I.numeral(pen, x + w / 2, top, value, col=col, size=size)
    if hunu:                       # the hunu tag (INVENTED): a short black cord with one knot, tied at the top
        tx, ty0 = x + w / 2 + size * 0.42, top - size * 0.55
        c.line([(tx, ty0), (tx, ty0 + size * 0.95)], BG if light else (240, 232, 214), size * 0.2, curve=False)
        c.line([(tx, ty0), (tx, ty0 + size * 0.95)], INK, size * 0.12, curve=False)
        c.circle(tx, ty0 + size * 0.28, size * 0.14, fill=INK, outline=BG if light else (240, 232, 214), w=1.5)
    return w, h


def tile_h(value, size=30, pad=14, hunu=False):
    return I.numeral_height(value, size) + 2 * pad + (size * 0.7 if hunu else 0)


# ------------------------------------------------------------------ title
def title(c):
    c.rect(0, 0, W, 22, fill=INK)
    c.put(t('T02_qosqo'), 56, 52, 140, 140)
    c.text(224, 108, 'QOSQO', 96, True, INK, anchor='lm')
    c.text(228, 172, 'City fact board, 2035  ·  capital of Tawantinsuyu  ·  guests of the mountain', 34, False, GREY, anchor='lm')
    # 8-cell ornament band (all different, separate cells in a black frame)
    cells = ['T13_qollqa', 'T14_qhatu', 'T15_mikhuy', 'T16_unu', 'T17_hampi', 'T18_tampu', 'T20_yachay', 'T21_inti']
    bx, by, cs = 3800 - (8 * 44 + 20), 40, 44
    c.rect(bx - 8, by - 8, bx + 8 * cs + 8, by + cs + 8, fill=INK)
    for i, n in enumerate(cells):
        c.put(t(n), bx + i * cs + 1, by, cs - 3, cs - 3, trim=False)
    # key to the knot numerals
    kx, ky = 1780, 34
    c.text(kx, ky, 'KNOT NUMERALS (decimal, places stacked, ring = zero)', 28, True, GREY)
    xx = kx
    for d in range(10):
        c.rect(xx, ky + 36, xx + 54, ky + 36 + 100, fill=(46, 40, 34), outline=INK, w=2, r=6)
        pen = I.Pen(c.im, K)
        sz = 24
        hh = I.numeral_height(d, sz)
        I.numeral(pen, xx + 27, ky + 36 + (100 - hh) / 2, d, col=BG, size=sz)
        c.text(xx + 27, ky + 36 + 100 + 2, str(d), 28, False, GREY, anchor='ma')
        xx += 62
    # hunu tag demo
    xx += 22
    knot_tile(c, xx, ky + 36, 400, CREAMK, hunu=True, size=26, w=62, height=100)
    c.text(xx + 74, ky + 70, '= 4,000,000', 28, True, INK)
    c.text(xx + 74, ky + 104, 'hunu tag †', 28, False, GREY)
    c.text(xx + 74, ky + 138, 'per 1,000 †', 28, False, GREY)
    # cord colours
    cx0 = xx + 74 + 220
    items = [('people', CREAMK), ('land', BROWN), ('transit', WINE), ('water', NAVY), ('time', INK), ('energy', OCHRE)]
    c.text(cx0, ky, 'CORD COLOUR', 28, True, GREY)
    for i, (nm, col) in enumerate(items):
        px, py = cx0 + (i % 2) * 190, ky + 40 + (i // 2) * 44
        c.rect(px, py, px + 30, py + 30, fill=col, outline=INK, w=2)
        c.text(px + 42, py + 16, nm, 28, False, INK, anchor='lm')


# ------------------------------------------------------------------ panel A
def panel_a(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'PEOPLE AND LAND', PAL)
    items = [  # label, value, cord, hunu, reader, unit
        ('Population', 400, CREAMK, True, '4,000,000', 'people'),
        ('Built-up area', 160, BROWN, False, '160', 'km²'),
        ('Density, built-up land', 25000, CREAMK, False, '25,000', 'per km²'),
        ('Capital district area', 900, BROWN, False, '900', 'km²'),
        ('Density, whole district', 4444, CREAMK, False, '4,444', 'per km²'),
        ('Ayllu (urban)', 1600, CREAMK, False, '1,600', 'of about 2,500'),
        ('Districts', 12, CREAMK, False, '12', 'by suyu'),
        ('Datum, Haukaypata', 3399, BROWN, False, '3,400', 'm (3,399)')]
    size = 27
    rowh = (h - 84 - 24) / 4
    for i, (lab, val, col, hunu, rd, unit) in enumerate(items):
        r, cc = divmod(i, 2)
        cx = x + 28 + cc * (w - 56) / 2
        cy = y0 + 12 + r * rowh
        th = tile_h(val, size, 10, hunu)
        knot_tile(c, cx, cy + (rowh - th) / 2, val, col, hunu, size=size, pad=10, w=72)
        c.text(cx + 92, cy + rowh / 2 - 44, lab, 28, True, GREY)
        c.text(cx + 92, cy + rowh / 2 - 6, rd, 56, True, INK)
        c.text(cx + 92, cy + rowh / 2 + 62, unit, 28, False, GREY)
        if r < 3:
            c.line([(cx, cy + rowh - 4), (cx + (w - 56) / 2 - 20, cy + rowh - 4)], GRID, 2, curve=False)


# ------------------------------------------------------------------ panel B: valley map
def catmull(pts, n=30):
    P_ = [pts[0]] + list(pts) + [pts[-1]]
    out = []
    for i in range(1, len(P_) - 2):
        p0, p1, p2, p3 = [np.array(q, float) for q in P_[i - 1:i + 3]]
        for k in range(n):
            u = k / n
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * u + (2 * p0 - 5 * p1 + 4 * p2 - p3) * u * u + (-p0 + 3 * p1 - 3 * p2 + p3) * u ** 3))
    out.append(np.array(P_[-2], float))
    return np.array(out)


AXIS_PTS = [(-140, 150), (40, 235), (220, 300), (400, 355), (580, 440), (760, 540), (960, 645), (1140, 720)]
_ax = catmull(AXIS_PTS)
_seg = np.r_[0, np.cumsum(np.hypot(*np.diff(_ax, axis=0).T))]
_A0 = float(np.interp(40, _ax[:, 0], _seg))
_A1 = float(np.interp(960, _ax[:, 0], _seg))


def _pos(tt):
    """tt in 0..1 spans the valley between map x = 40 and x = 960 (arc length)."""
    d = _A0 + (_A1 - _A0) * tt
    d = min(max(d, 6), _seg[-1] - 6)
    x = np.interp(d, _seg, _ax[:, 0])
    y = np.interp(d, _seg, _ax[:, 1])
    x2 = np.interp(d + 4, _seg, _ax[:, 0])
    y2 = np.interp(d + 4, _seg, _ax[:, 1])
    tx, ty = x2 - x, y2 - y
    m = math.hypot(tx, ty)
    return x, y, tx / m, ty / m


def hw(tt, side):
    base = 104 + 8 * math.sin(tt * 9)
    if 0.09 < tt < 0.25:
        base += 18
    if side > 0 and 0.30 < tt < 0.60:
        base *= 1.75      # side valleys of Huancaro and Ch'oqo
    if tt > 0.9:
        base *= 0.85
    return base


def sp(tt, s):
    """(t, s) -> map units. s<0 = north-east side, s>0 = south-west side."""
    x, y, tx, ty = _pos(tt)
    nx, ny = ty, -tx          # left normal (north-east)
    side = 1 if s > 0 else -1
    k = -s * hw(tt, side)
    return x + nx * k, y + ny * k


def rect_poly(t0, t1, s0, s1, n=14):
    pts = [sp(t0 + (t1 - t0) * i / n, s0) for i in range(n + 1)]
    pts += [sp(t1, s0 + (s1 - s0) * j / 3) for j in range(1, 3)]
    pts += [sp(t1 - (t1 - t0) * i / n, s1) for i in range(n + 1)]
    pts += [sp(t0, s1 - (s1 - s0) * j / 3) for j in range(1, 3)]
    return pts


LANES = {  # n: (t0, t1, s0, s1)  s<0 north-east, s>0 south-west
    4: (0.0, 0.10, -1, 1), 2: (0.10, 0.20, -1, -0.33), 3: (0.20, 0.34, -1, -0.33), 8: (0.34, 0.60, -1, -0.33),
    1: (0.10, 0.20, -0.33, 0.33), 7: (0.20, 0.34, -0.33, 0.33), 6: (0.34, 0.46, -0.33, 0.33), 9: (0.46, 0.60, -0.33, 0.33),
    5: (0.10, 0.30, 0.33, 1), 10: (0.30, 0.60, 0.33, 1), 11: (0.60, 0.80, -1, 1), 12: (0.80, 1.0, -1, 1)}

PUMA = [(0, 64), (10, 52), (24, 46), (30, 26), (44, 40), (64, 42), (110, 38), (170, 36), (230, 40), (262, 38), (290, 16), (300, 32),
        (286, 70), (270, 100), (242, 116), (248, 150), (214, 150), (206, 118), (160, 112), (132, 118), (138, 150), (104, 150),
        (98, 114), (70, 104), (56, 96), (36, 92), (14, 84), (4, 74)]


def map_b(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'THE TWELVE DISTRICTS', PAL, sub='the Huatanay valley, not to scale')
    mx, my, mw, mh = x + 20, y0 + 14, 960, h - 84 - 28
    sc = min(mw / 1000.0, mh / 860.0)
    mw, mh = int(1000 * sc), int(860 * sc)
    mp = Image.new('RGB', (mw * K, mh * K), (205, 190, 158))
    md = ImageDraw.Draw(mp)
    U = lambda p: (p[0] * sc * K, p[1] * sc * K)
    Wd = lambda v: max(1, int(v * sc * K))
    # terrain: slopes in bands, protected ridgelines above the terrace line
    def band(smax, col):
        n = 60
        pts = [sp(i / n * 1.4 - 0.2, -smax) for i in range(n + 1)] + [sp((n - i) / n * 1.4 - 0.2, smax) for i in range(n + 1)]
        md.polygon([U(p) for p in pts], fill=col)
    band(3.4, (196, 178, 144))
    band(2.6, (208, 192, 160))
    band(1.9, (220, 206, 176))
    for sm in (1.35, 1.9, 2.6, 3.4):
        for sd in (-1, 1):
            md.line([U(sp(i / 60 * 1.4 - 0.2, sd * sm)) for i in range(61)], fill=(170, 150, 118), width=Wd(2))
    # districts
    tint = lambda n: mix(PANEL, SUYU[DISTRICTS[n - 1][2]], 0.30 if DISTRICTS[n - 1][2] != 'centre' else 0.18)
    for n, (t0, t1, s0, s1) in LANES.items():
        pts = rect_poly(t0, t1, s0, s1)
        md.polygon([U(p) for p in pts], fill=tint(n))
    for n, (t0, t1, s0, s1) in LANES.items():
        pts = rect_poly(t0, t1, s0, s1)
        md.line([U(p) for p in pts + [pts[0]]], fill=PANEL, width=Wd(3))
    # side-valley fingers (Huancaro and Ch'oqo) are the widened south-west lane; Huatanay channel
    ch = [sp(i / 80, 0.05 + 0.08 * math.sin(i / 80 * 14)) for i in range(81)]
    md.line([U(p) for p in ch], fill=(50, 90, 150), width=Wd(7), joint='curve')
    for tt0, ss in ((0.12, -0.95), (0.13, 0.75)):               # Saphy and Tullumayu, the two rivers of the puma
        md.line([U(sp(tt0 - 0.05, ss * 1.3)), U(sp(tt0 + 0.07, 0.04))], fill=(50, 90, 150), width=Wd(5))
    # ceque rays: 41 thin lines from the Qorikancha
    qx, qy = sp(0.205, 0.0)
    for i in range(41):
        a = 2 * math.pi * i / 41
        md.line([U((qx + 38 * math.cos(a), qy + 38 * math.sin(a))), U((qx + 200 * math.cos(a), qy + 200 * math.sin(a)))],
                fill=(200, 164, 96), width=Wd(1.4))
    # valley rail line
    rl = [sp(0.02 + 0.95 * i / 70, 0.2) for i in range(71)]
    md.line([U(p) for p in rl], fill=INK, width=Wd(9))
    md.line([U(p) for p in rl], fill=RED, width=Wd(4))
    for i in range(18):
        px, py = U(sp(0.02 + 0.95 * i / 17, 0.2))
        r = Wd(7)
        md.ellipse([px - r, py - r, px + r, py + r], fill=PANEL, outline=INK, width=Wd(3))
    # puma plan outline (head at Saqsaywaman, tail at the river confluence)
    ox, oy, tx, ty = _pos(0.045)
    ex, ey, _, _ = _pos(0.30)
    L = math.hypot(ex - ox, ey - oy)
    ang = math.atan2(ey - oy, ex - ox)
    pk = L / 300 * 1.2
    cs, sn = math.cos(ang), math.sin(ang)
    ppts = []
    for (px_, py_) in PUMA:
        lx, ly = (px_ - 150) * pk, (py_ - 75) * pk
        ppts.append((ox + (ex - ox) * 0.5 + lx * cs - ly * sn, oy + (ey - oy) * 0.5 + lx * sn + ly * cs))
    md.line([U(p) for p in ppts + [ppts[0]]], fill=INK, width=Wd(4), joint='curve')
    c.im.paste(mp, (c.s(mx), c.s(my)))
    Pm = lambda p: (mx + p[0] * sc, my + p[1] * sc)
    # apu markers on protected peaks
    for ux_, uy_ in ((440, 130), (600, 270), (430, 735), (560, 800), (60, 80)):
        px, py = Pm((ux_, uy_))
        if mx + 30 < px < mx + mw - 30 and my + 30 < py < my + mh - 30:
            c.put(t('T22_apu'), px - 24, py - 24, 48, 48, trim=False)
    # sacred zone: Qorikancha, T21 INTI
    qx_, qy_ = Pm(sp(0.205, 0.0))
    c.circle(qx_, qy_, 36, fill=PANEL, outline=OCHRE, w=6)
    c.put(t('T21_inti'), qx_ - 27, qy_ - 27, 54, 54, trim=False)
    # labels: two columns (north-east top right, south-west bottom left) with leader lines, slots assigned
    # by brute force so that leaders are short and never cross
    import itertools
    cen = {}
    for n, (t0, t1, s0, s1) in LANES.items():
        cen[n] = sp((t0 + t1) / 2, (s0 + s1) / 2 if n not in (4, 11, 12) else 0.0)
    colspec = {'ne': ([4, 2, 3, 7, 8, 11], [(832, 50 + i * 86) for i in range(6)]),
               'sw': ([1, 5, 6, 10, 9], [(182, 458 + i * 92) for i in range(5)]),
               'se': ([12], [(790, 795)])}
    def segs_cross(p1, p2, p3, p4):
        def ccw(a, b, c_):
            return (c_[1] - a[1]) * (b[0] - a[0]) > (b[1] - a[1]) * (c_[0] - a[0])
        return ccw(p1, p3, p4) != ccw(p2, p3, p4) and ccw(p1, p2, p3) != ccw(p1, p2, p4)
    for side, (ids, slots) in colspec.items():
        bw = 300 if side == "sw" else 252
        def anchor(slot, n):
            sx, sy = slot
            cx_, cy_ = cen[n]
            ax = min(max(cx_, sx - bw / 2 * 0.0 - bw / 2), sx + bw / 2)
            ay = sy + (39 if cy_ > sy + 39 else (-39 if cy_ < sy - 39 else 0))
            if ay == sy:
                ax = sx - bw / 2 if cx_ < sx else sx + bw / 2
            return (ax, ay)
        best = None
        for perm in itertools.permutations(range(len(slots)), len(ids)) if len(ids) <= 7 else []:
            segs = [(anchor(slots[perm[i]], ids[i]), cen[ids[i]]) for i in range(len(ids))]
            length = sum(math.dist(a_, b_) for a_, b_ in segs)
            cross = sum(segs_cross(*segs[i], *segs[j]) for i in range(len(segs)) for j in range(i + 1, len(segs)))
            cost = length + 4000 * cross
            if best is None or cost < best[0]:
                best = (cost, perm)
        for i, n in enumerate(ids):
            slot = slots[best[1][i]]
            nm, suyu, pop = DISTRICTS[n - 1][1], DISTRICTS[n - 1][2], DISTRICTS[n - 1][3]
            a_ = anchor(slot, n)
            gx, gy = Pm(cen[n])
            ax_, ay_ = Pm(a_)
            c.line([(ax_, ay_), (gx, gy)], INK, 3)
            c.circle(gx, gy, 7, fill=SUYU[suyu] if suyu != 'centre' else INK, outline=INK, w=2)
            lx_, ly_ = Pm(slot)
            hwid = bw * sc / 2
            c.rect(lx_ - hwid, ly_ - 39 * sc, lx_ + hwid, ly_ + 39 * sc, fill=mix(PANEL, SUYU[suyu], 0.16), outline=SUYU[suyu], w=3, r=8)
            c.text(lx_, ly_ - 16 * sc, nm, 28, True, INK, anchor='mm')
            c.text(lx_, ly_ + 18 * sc, f'{pop / 1e6:.2f} M', 28, False, INK, anchor='mm')
    # right strip
    rx = x + 20 + mw + 20
    rw = x + w - 24 - rx
    yy = y0 + 22
    c.text(rx, yy, 'LAND USE, 900 km²', 28, True, INK)
    yy += 44
    use = [('Protected apu slopes', 440, TAN), ('Terraced farmland', 230, GREEN), ('Built-up city', 160, BROWN),
           ('Parks, wetland', 40, NAVY), ('Qollqa, rail, water', 30, WINE)]
    assert sum(v for _, v, _ in use) == 900
    stackbar(c, rx, yy, rw, 50, [(v, col) for _, v, col in use], INK)
    yy += 74
    for nm, v, col in use:
        c.rect(rx, yy + 4, rx + 26, yy + 30, fill=col, outline=INK, w=2)
        c.text(rx + 40, yy + 17, nm, 28, False, INK, anchor='lm')
        c.text(rx + rw, yy + 17, fmt(v), 28, True, INK, anchor='rm')
        yy += 41
    yy += 8
    c.line([(rx, yy), (rx + rw, yy)], GRID, 2, curve=False)
    yy += 18
    c.text(rx, yy, 'QUARTERS (suyu)', 28, True, INK)
    yy += 44
    # the Qosqo core (navel, 0.09 M) belongs to no quarter: listed so the five rows sum to 4.00 M (Opus nit, 31 Oct)
    quarters = (('Chinchaysuyu', NAVY, 'T03_chinchaysuyu', 0.41), ('Antisuyu', GREEN, 'T04_antisuyu', 0.84),
                ('Kuntisuyu', OCHRE, 'T06_kuntisuyu', 0.73), ('Qullasuyu', RED, 'T05_qollasuyu', 1.93),
                ('Qosqo core', INK, 'T02_qosqo', 0.09))
    assert abs(sum(q[3] for q in quarters) - 4.00) < 1e-9
    for nm, col, tcell, pop in quarters:
        c.put(t(tcell), rx, yy - 2, 36, 36, trim=False)
        c.text(rx + 50, yy + 16, nm, 28, False, INK, anchor='lm')
        c.text(rx + rw, yy + 16, f'{pop:.2f} M', 28, True, INK, anchor='rm')
        yy += 41
    yy += 4
    c.line([(rx, yy), (rx + rw, yy)], GRID, 2, curve=False)
    yy += 18
    c.circle(rx + 18, yy + 18, 17, fill=PANEL, outline=OCHRE, w=4)
    c.put(t('T21_inti'), rx + 6, yy + 6, 24, 24, trim=False)
    c.text(rx + 50, yy + 18, 'Sacred zone, 41 ceques', 28, False, INK, anchor='lm')
    yy += 44
    c.put(t('T22_apu'), rx + 2, yy, 34, 34, trim=False)
    c.text(rx + 50, yy + 17, 'Protected peak', 28, False, INK, anchor='lm')
    yy += 44
    c.line([(rx, yy + 17), (rx + 36, yy + 17)], INK, 10)
    c.line([(rx, yy + 17), (rx + 36, yy + 17)], RED, 5)
    c.text(rx + 50, yy + 17, 'Valley rail, 18 stations', 28, False, INK, anchor='lm')
    yy += 44
    c.line([(rx, yy + 17), (rx + 36, yy + 17)], (50, 90, 150), 7)
    c.text(rx + 50, yy + 17, 'Huatanay channel', 28, False, INK, anchor='lm')
    yy += 54
    return (mx, my, sc)


# ------------------------------------------------------------------ panel C
def panel_c(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'AGE AND LIFE', PAL, sub='people per 1,000 †')
    c.rect(x + 28, y0 + 24, x + 62, y0 + 52, fill=NAVY, outline=INK, w=2)
    c.text(x + 74, y0 + 38, 'Men 490  (49 %)', 30, True, INK, anchor='lm')
    c.rect(x + w - 28 - 34, y0 + 24, x + w - 28, y0 + 52, fill=OCHRE, outline=INK, w=2)
    c.text(x + w - 74, y0 + 38, 'Women 510  (51 %)', 30, True, INK, anchor='rm')
    c.text(x + w / 2, y0 + 38, 'age', 28, False, GREY, anchor='mm')
    pyramid(c, x + 20, y0 + 70, w - 40, 9 * 50, BANDS, MEN, WOMEN, NAVY, OCHRE, INK, GREY, 1000)
    yy = y0 + 70 + 9 * 50 + 18
    c.line([(x + 28, yy), (x + w - 28, yy)], GRID, 2, curve=False)
    yy += 12
    figs = [('Median age', 36, INK, False, '36', 'years', 28), ('Life expectancy', 79, INK, False, '79', 'years', 28),
            ('Fertility', 17, CREAMK, False, '17', 'per 10 women', 28), ('Households', 100, CREAMK, True, '1.0 M', 'households', 28)]
    cw = (w - 56) / 4
    for i, (lab, val, col, hunu, rd, unit, _) in enumerate(figs):
        fx = x + 28 + i * cw
        c.text(fx, yy, lab, 28, True, GREY)
        th = tile_h(val, 22, 8, hunu)
        knot_tile(c, fx, yy + 42, val, col, hunu, size=22, pad=8, w=58)
        c.text(fx + 70, yy + 52, rd, 56, True, INK)
        c.text(fx + 70, yy + 120, unit, 28, False, GREY)


# ------------------------------------------------------------------ panel D
def panel_d(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'LANGUAGES', PAL, sub='at home, per 1,000 †')
    yy = y0 + 28
    stackbar(c, x + 28, yy, w - 56, 64, [(v, col) for _, v, col in LANGS], INK)
    yy += 98
    for nm, v, col in LANGS:
        c.rect(x + 28, yy + 3, x + 56, yy + 31, fill=col, outline=INK, w=2)
        c.text(x + 72, yy + 17, nm, 30, False, INK, anchor='lm')
        c.text(x + w - 28, yy + 17, f'{v / 10:.1f} %', 30, True, INK, anchor='rm')
        c.text(x + w - 170, yy + 17, f'{v}', 28, False, GREY, anchor='rm')
        yy += 52
    c.line([(x + 28, yy + 4), (x + w - 28, yy + 4)], GRID, 2, curve=False)
    yy += 28
    c.text(x + 28, yy, 'Speak Runa Simi', 28, True, GREY)
    c.text(x + w - 28, yy - 8, '99.5 %', 56, True, INK, anchor='ra')
    yy += 70
    c.text(x + 28, yy, 'Read the Chinese second line', 28, True, GREY)
    c.text(x + w - 28, yy - 8, '25 %', 56, True, INK, anchor='ra')


# ------------------------------------------------------------------ panel E
def panel_e(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'HOW PEOPLE MOVE', PAL, sub='share of trips')
    cx, cy, ro, ri = x + 240, y0 + 270, 200, 112
    mids = donut(c, cx, cy, ro, ri, [(v, col) for _, v, col, _ in MODES], INK, PANEL)
    rm = (ro + ri) / 2
    for (nm, v, col, icon), a in zip(MODES, mids):
        if icon and v >= 90:
            px, py = cx + rm * math.cos(a), cy + rm * math.sin(a)
            c.rect(px - 27, py - 27, px + 27, py + 27, fill=PANEL, outline=INK, w=2)
            c.put(t(icon), px - 23, py - 23, 46, 46, trim=False)
    c.text(cx, cy - 14, '0 cars', 36, True, INK, anchor='mm')
    c.text(cx, cy + 24, 'no private', 28, False, GREY, anchor='mm')
    lx = x + 470
    yy = y0 + 28
    for nm, v, col, icon in MODES:
        c.rect(lx, yy + 6, lx + 24, yy + 34, fill=col, outline=INK, w=2)
        if icon:
            c.put(t(icon), lx + 34, yy + 2, 36, 36, trim=False)
        c.text(lx + 82, yy + 20, nm, 28, False, INK, anchor='lm')
        c.text(x + w - 28, yy + 20, f'{v / 10:g} %', 30, True, INK, anchor='rm')
        yy += 54
    yy = y0 + 500
    c.line([(x + 28, yy), (x + w - 28, yy)], GRID, 2, curve=False)
    yy += 16
    knot_tile(c, x + 28, yy, 800, WINE, hunu=True, size=22, pad=8, w=58)
    c.text(x + 106, yy, 'Trips per day', 28, True, GREY)
    c.text(x + 106, yy + 30, '8,000,000', 56, True, INK)
    c.text(x + 106, yy + 98, '2.0 per person', 28, False, GREY)
    c.text(x + 470, yy, 'Freight carried by rail', 28, True, GREY)
    c.text(x + 470, yy + 30, '60 %', 56, True, INK)
    c.text(x + 470, yy + 98, 'of tonnes (cable 15 %)', 28, False, GREY)
    yy += 142
    c.text(x + 28, yy, 'Tram 140 km  ·  rail 35 km, 18 stations  ·  9 gondola lines, 42 km', 28, False, GREY)


# ------------------------------------------------------------------ panel F
def panel_f(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'CLIMATE BY MOON', PAL)
    yy = y0 + 22
    lx = x + 28
    c.circle(lx + 14, yy + 18, 9, fill=OCHRE, outline=INK, w=2)
    c.line([(lx, yy + 18), (lx + 28, yy + 18)], OCHRE, 6)
    c.text(lx + 40, yy + 18, 'daily high °C', 28, False, INK, anchor='lm')
    lx += 270
    c.poly([(lx + 14, yy + 7), (lx + 25, yy + 18), (lx + 14, yy + 29), (lx + 3, yy + 18)], fill=PURPLE, outline=INK, w=2)
    c.text(lx + 40, yy + 18, 'night low °C', 28, False, INK, anchor='lm')
    lx += 250
    c.rect(lx, yy + 4, lx + 22, yy + 34, fill=NAVY)
    c.put(t('T16_unu'), lx + 30, yy, 36, 36, trim=False)
    c.text(lx + 76, yy + 18, 'rain mm', 28, False, INK, anchor='lm')
    cy0 = yy + 70
    ax0, ax1, cw = climate(c, x + 14, cy0, w - 28, 430, list(MONTHS), HIGH, LOW, RAIN, 28, 180, [0, 10, 20], [0, 80, 160],
                           OCHRE, PURPLE, NAVY, INK, GREY, GRID, shade=[(0, 2), (10, 11)], shade_col=mix(PANEL, NAVY, 0.12))
    by = cy0 + 430
    c.text(ax0, by + 50, '12 moons shown as Gregorian months; shaded = wet season', 28, False, GREY)
    yy = by + 110
    c.line([(x + 28, yy), (x + w - 28, yy)], GRID, 2, curve=False)
    yy += 14
    xs = [0, 390, 700]
    knot_tile(c, x + 28, yy + 6, 733, NAVY, size=20, pad=7, w=54)
    c.text(x + 96, yy, 'Rain in the year', 28, True, GREY)
    c.text(x + 96, yy + 34, '733', 60, True, INK)
    c.text(x + 96 + c.tw('733', 60, True) + 10, yy + 74, 'mm', 28, False, GREY)
    c.text(x + 28 + xs[1], yy, 'Wet season', 28, True, GREY)
    c.text(x + 28 + xs[1], yy + 34, '81', 60, True, INK)
    c.text(x + 28 + xs[1] + c.tw('81', 60, True) + 10, yy + 74, '% of rain', 28, False, GREY)
    c.text(x + 28 + xs[1], yy + 100, 'November to March', 28, False, GREY)
    c.text(x + 28 + xs[2], yy, 'Frost nights', 28, True, GREY)
    c.text(x + 28 + xs[2], yy + 34, '20 / 60', 60, True, INK)
    c.text(x + 28 + xs[2], yy + 100, 'per year, core / edge', 28, False, GREY)


# ------------------------------------------------------------------ panel G
def panel_g(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'ELEVATION', PAL, sub='NW to SE')
    c.text(x + 28, y0 + 20, 'City datum, Haukaypata', 28, True, GREY)
    c.text(x + 28, y0 + 54, '3,400 m', 72, True, INK)
    knot_tile(c, x + w - 28 - 70, y0 + 16, 3399, BROWN, size=18, pad=7, w=70)
    top, bot = y0 + 190, y0 + 520
    lo, hi = 2900, 7200
    ypx = lambda m: bot - (bot - top) * (m - lo) / (hi - lo)
    ax0, aw = x + 28, w - 56
    X = lambda u: ax0 + aw * u
    back = [(0.0, 3500), (0.12, 6271), (0.28, 3900), (0.40, 3800), (0.52, 3900), (0.62, 3750), (0.72, 4842), (0.80, 4100),
            (0.90, 6384), (1.0, 4300)]
    c.poly([(X(u), ypx(m)) for u, m in back] + [(X(1), bot), (X(0), bot)], fill=mix(PANEL, TAN, 0.55), outline=INK, w=3)
    floor = [(0.0, 3399), (0.06, 3399), (0.12, 3320), (0.20, 3310), (0.30, 3280), (0.60, 3170), (0.82, 3100), (0.92, 3040), (1.0, 3030)]
    c.poly([(X(u), ypx(m)) for u, m in floor] + [(X(1), bot), (X(0), bot)], fill=mix(PANEL, GREEN, 0.45), outline=INK, w=3)
    sq = [(0.0, 3480), (0.07, 3701), (0.15, 3500), (0.22, 3400)]
    c.poly([(X(u), ypx(m)) for u, m in sq] + [(X(0.22), ypx(3399)), (X(0), ypx(3399))], fill=mix(PANEL, BROWN, 0.5), outline=INK, w=3)
    c.dashed((ax0, ypx(3750)), (ax0 + aw, ypx(3750)), RED, 4)
    for u, m, nm, val, al in ((0.12, 6271, 'Salkantay', '6,271', 'l'), (0.90, 6384, 'Ausangate', '6,384', 'r'), (0.72, 4842, 'Pachatusan', '4,842', 'm')):
        px, py = X(u), ypx(m)
        c.circle(px, py, 7, fill=RED, outline=INK, w=2)
        if al == 'l':
            c.halo_text(px, py - 62, nm, 28, True, INK, PANEL, 'ma', 4); c.halo_text(px, py - 30, val + ' m', 28, False, GREY, PANEL, 'ma', 4)
        elif al == 'r':
            c.halo_text(px, py - 62, nm, 28, True, INK, PANEL, 'ma', 4); c.halo_text(px, py - 30, val + ' m', 28, False, GREY, PANEL, 'ma', 4)
        else:
            c.halo_text(px, py - 62, nm, 28, True, INK, PANEL, 'ma', 4); c.halo_text(px, py - 30, val + ' m', 28, False, GREY, PANEL, 'ma', 4)
    yy = bot + 18
    c.line([(x + 28, yy + 14), (x + 90, yy + 14)], RED, 4)
    c.text(x + 104, yy + 14, 'no building above 3,750 m', 28, False, INK, anchor='lm')
    yy += 46
    c.text(x + 28, yy, 'Saqsaywaman 3,701  ·  datum 3,399 m', 28, False, INK)
    c.text(x + 28, yy + 36, 'Rumiqolqa 3,100  ·  Huacarpay 3,030 m', 28, False, INK)
    c.text(x + 28, yy + 84, 'Floor falls 370 m in 30 km (1.2 %)', 28, True, INK)


# ------------------------------------------------------------------ board
def build():
    c = Canvas(BG, 'dejavu')
    title(c)
    r1y, r1h = 214, 920
    r2y, r2h = 1156, 880
    panel_a(c, 40, r1y, 1010, r1h)
    map_b(c, 1070, r1y, 1420, r1h)
    panel_c(c, 2510, r1y, 1290, r1h)
    panel_d(c, 40, r2y, 860, r2h)
    panel_e(c, 920, r2y, 1010, r2h)
    panel_f(c, 1950, r2y, 1080, r2h)
    panel_g(c, 3050, r2y, 750, r2h)
    c.text(60, 2088, 'Figures are canon estimates (see docs/canon/inca.md and canon/inca/atlas_factboard.md); invented terms marked †: '
           'the hunu tag, the "per 1,000" share count, the moon-to-month match.', 28, False, GREY)
    c.rect(0, H - 22, W, H, fill=INK)
    c.save(OUT)
    dst = os.path.join(ROOT, 'renders', 'current', 'inca')
    os.makedirs(dst, exist_ok=True)
    shutil.copy(OUT + '.jpg', os.path.join(dst, 'factboard.jpg'))
    print('saved', OUT)


if __name__ == '__main__':
    build()
