"""City fact board for Onondaga 2035 (Longhouse Confederacy). Code-drawn, 3840x2160.
Data: canon/haudenosaunee/atlas_factboard.md. Signs: wampum signs drawn from scripts/script_boards/haudenosaunee.py
(24 signs + the new signs flagged with a dagger here). Numerals: bead strings (decimal, thousands knots from 5 digits).
Output: canon/haudenosaunee/city_factboard.png/.jpg
Run: python scripts/script_boards/factboard_haud.py
No tree, pine or animal motif is used anywhere on this board (clan plaques and W01/W22 are left out on purpose).
"""
import math
import os
import shutil
import sys

import numpy as np
from PIL import Image, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from factboard_common import Canvas, W, H, K, panel, pyramid, stackbar, donut, mix  # noqa: E402
import haudenosaunee as HD  # noqa: E402

ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
OUT = os.path.join(ROOT, 'canon', 'haudenosaunee', 'city_factboard')

P = HD.P
PURPLE, WHITE, TAN, FOREST, OXBLOOD, NAVY = P['purple'], P['white'], P['tan'], P['forest'], P['oxblood'], P['navy']
BLUE, RED, YELLOW, GREEN, PINK, OLIVE = P['blue'], P['red'], P['yellow'], P['green'], P['pink'], P['olive']
INK = (24, 22, 26)
GREY = (92, 88, 90)
BG = (232, 228, 218)
PANEL = (250, 248, 243)
GRID = (210, 204, 192)
FROST = (222, 232, 245)
PAL = dict(panel=PANEL, ink=INK, head=PURPLE, headtxt=WHITE, headsub=(206, 190, 218))


def fmt(n):
    return f'{n:,}'


# ------------------------------------------------------------------ data (canon/haudenosaunee/atlas_factboard.md)
DISTRICTS = [  # n, name, population, km2, centre km (east, north of the council fire), rx, ry
    (1, 'Council Fire', 60000, 6, (1.6, -0.6), 1.4, 1.4), (2, 'Lake End', 110000, 9, (-1.5, -2.0), 1.7, 1.7),
    (3, 'Salt Springs', 90000, 7, (0.7, 2.2), 1.5, 1.5), (4, 'Long Market', 140000, 11, (5.0, 0.2), 1.9, 1.85),
    (5, 'South Hill', 120000, 11, (2.6, -4.4), 1.9, 1.85), (6, 'Eastern Rows', 330000, 36, (10.4, 0.0), 4.9, 2.4),
    (7, 'Creek Valley Rows', 220000, 24, (-3.0, -5.2), 3.2, 2.4), (8, 'Western Rows', 300000, 34, (-11.9, -0.8), 4.2, 2.6),
    (9, 'West Shore Works', 80000, 20, (-8.3, 0.2), 2.6, 2.4), (10, 'Outlet Rows', 150000, 22, (-8.3, 4.7), 2.8, 2.5)]
assert sum(d[2] for d in DISTRICTS) == 1600000 and sum(d[3] for d in DISTRICTS) == 180
for d in DISTRICTS:                                     # density per km2 as in the atlas table (rounded to 100)
    assert round(d[2] / d[3], -2) in (10000, 12200, 12900, 12700, 10900, 9200, 8800, 4000, 6800), d
assert round(1600000 / 180, -2) == 8900 and round(1720000 / 1250, -1) == 1380 and 26000 * 58 == 1508000
assert 6500 * 4 == 26000 and round(4200000 / 1600000, 1) == 2.6

BANDS = ['0-9', '10-19', '20-29', '30-39', '40-49', '50-59', '60-69', '70-79', '80+']
MEN = [65, 63, 80, 76, 65, 56, 44, 28, 12]
WOMEN = [62, 61, 82, 78, 67, 59, 48, 34, 20]
assert sum(MEN) == 489 and sum(WOMEN) == 511
BOTH = [a + b for a, b in zip(MEN, WOMEN)]
assert BOTH == [127, 124, 162, 154, 132, 115, 92, 62, 32] and sum(BOTH) == 1000
cum, med = 0, None
for i, v in enumerate(BOTH):
    if cum < 500 <= cum + v and med is None:
        med = i
    cum += v
assert BANDS[med] == '30-39'                              # the 500th person of 1,000: median age 36
assert round(489 / 511 * 100) == 96

LANGS = [('Onondaga', 430, PURPLE, 'fire'), ('Mohawk', 125, BLUE, 'east_door'), ('Seneca', 120, GREEN, 'west_door'),
         ('Oneida', 105, RED, 'stone'), ('Cayuga', 95, YELLOW, 'swamp'), ('English', 40, NAVY, None),
         ('French', 20, PINK, None), ('Other Indigenous languages', 55, TAN, None), ('Chinese and others', 10, (150, 146, 138), None)]
assert sum(v for _, v, _, _ in LANGS) == 1000
MODES = [('Walking', 310, TAN, 'path'), ('City trams', 280, PURPLE, 'tram'), ('Bicycle, cargo trike', 190, YELLOW, 'bike'),
         ('Corridor rail', 90, NAVY, 'rail'), ('On-call electric vans', 70, OXBLOOD, 'van'), ('Ferry', 30, BLUE, 'ferry'),
         ('Winter shuttle, skis', 30, (150, 146, 138), 'shuttle')]
assert sum(v for _, v, _, _ in MODES) == 1000

MONTHS = 'JFMAMJJASOND'
HIGH = [0, 2, 7, 15, 22, 26, 29, 28, 24, 17, 10, 3]
LOW = [-8, -7, -3, 3, 9, 15, 17, 17, 13, 6, 2, -4]
RAIN = [66, 56, 74, 86, 84, 97, 99, 86, 94, 94, 84, 74]
SNOW = [85, 68, 41, 9, 0, 0, 0, 0, 0, 2, 20, 67]
assert sum(RAIN) == 994 and sum(SNOW) == 292 and round((sum(HIGH) + sum(LOW)) / 24) == 10
LAND = [('Built-up city', 180, PURPLE), ('Lake', 12, BLUE), ('Cooperative fields', 420, YELLOW), ('Forest, sugar bush', 560, FOREST),
        ('Wetland', 60, OLIVE), ('Rail and yards', 18, OXBLOOD)]
assert sum(v for _, v, _ in LAND) == 1250


# ------------------------------------------------------------------ signs
def _grid(fn):
    g = HD.Grid()
    for cc in range(HD.N):
        for rr in range(HD.N):
            if fn(cc, rr):
                g.p(cc, rr)
    return g


def _ring(cx, cy, r0, r1):
    return lambda cc, rr: r0 <= math.hypot(cc - cx, rr - cy) <= r1


def _register_new_signs():
    """New signs (INVENTED, flagged with a dagger on the board), drawn in the same 13 x 13 bead grid."""
    new = {}
    g = _grid(lambda cc, rr: _ring(3, 8, 1.6, 2.7)(cc, rr) or _ring(9, 8, 1.6, 2.7)(cc, rr))      # BICYCLE
    for k in range(4):
        g.p(3 + k, 8 - k); g.p(6 + k, 5 + k)
    g.h(5, 5, 8); g.h(3, 4, 6); g.p(8, 4); g.h(3, 8, 10); g.p(5, 4); g.p(9, 7)
    new['bike'] = g
    g = HD.Grid()                                                                                    # VAN
    g.box(1, 3, 10, 8); g.box(10, 5, 12, 8)
    for cc in (3, 5, 7):
        for rr in (4, 5):
            g.off(cc, rr)
    g.off(10, 6); g.off(11, 6)
    for cx in (3, 9):
        for dx, dy in ((0, 0), (1, 0), (0, 1), (1, 1), (-1, 1), (2, 1)):
            g.p(cx + dx, 9 + dy)
    new['van'] = g
    g = HD.Grid()                                                                                    # WINTER SHUTTLE (tram over snow)
    g.box(2, 5, 10, 9)
    for cc in range(4, 9):
        g.off(cc, 6); g.off(cc, 7)
    g.h(10, 3, 9); g.box(3, 11, 4, 11); g.box(8, 11, 9, 11)
    for cx in (2, 6, 10):
        g.p(cx, 0); g.p(cx - 1, 1); g.p(cx + 1, 1); g.p(cx, 2); g.p(cx - 1, 3 - 1) if False else None
    new['shuttle'] = g
    g = HD.Grid()                                                                                    # CORRIDOR RAIL (tram on a long line)
    g.h(1, 3, 9)
    g.box(2, 3, 10, 8)
    for cc in range(4, 9):
        g.off(cc, 4); g.off(cc, 5)
    g.box(3, 9, 4, 9); g.box(8, 9, 9, 9)
    g.h(11, 0, 12); g.h(12, 0, 12)
    new['rail'] = g
    g = HD.Grid()                                                                                    # STANDING STONE (Oneida)
    g.box(5, 2, 7, 9); g.box(6, 1, 6, 1); g.h(10, 3, 9); g.h(11, 2, 10)
    new['stone'] = g
    g = HD.Grid()                                                                                    # GREAT SWAMP (Cayuga)
    for cx in (3, 6, 9):
        g.v(cx, 2, 7); g.p(cx - 1, 3); g.p(cx + 1, 3)
    for cc in range(HD.N):
        g.p(cc, 9 + [1, 0, 0, 1][cc % 4]); g.p(cc, 11 + [1, 0, 0, 1][cc % 4])
    new['swamp'] = g
    g = _grid(lambda cc, rr: math.hypot(cc - 6, rr - 6) <= 2.3 or (abs(math.hypot(cc - 6, rr - 6) - 5.0) < 0.5 and (cc in (6,) or rr in (6,) or abs(cc - 6) == abs(rr - 6))))   # SUN DISC
    new['sun'] = g
    g = _grid(lambda cc, rr: math.hypot(cc - 6, rr - 6) <= 5.0 and math.hypot(cc - 8.4, rr - 5.0) > 4.4)  # CRESCENT MOON
    new['moon'] = g
    g = HD.Grid()                                                                                    # RAIN (three strands)
    for cx, top in ((3, 1), (6, 4), (9, 2)):
        g.v(cx, top, top + 5)
    for cx, top in ((3, 8), (6, 9), (9, 8)):
        g.v(cx, top, top + 2)
    new['rain'] = g
    g = _grid(lambda cc, rr: abs(math.hypot(cc - 6, rr - 6) - 4.2) < 0.55 and (cc, rr) in {(6, 2), (6, 10), (2, 6), (10, 6), (3, 3), (9, 9), (3, 9), (9, 3), (2, 5), (10, 7)} or (cc, rr) == (6, 6))  # SNOW
    for pt in ((6, 2), (6, 10), (4, 4), (8, 8), (4, 8), (8, 4), (3, 6), (9, 6), (6, 4), (6, 8), (5, 6), (7, 6)):
        g.p(*pt)
    new['snow'] = g
    for k, gg in new.items():
        HD.GRIDS[k] = gg
        HD.POL[k] = 'purple'


_register_new_signs()


def sign(c, key, x, y, s, dot=False):
    """A bead sign cell at (x, y), side s (final px). dot = small nation dot (INVENTED, door signs on this board only)."""
    pen = HD.Pen(c.im, K)
    HD.sign_cell(pen, key, x, y, s)
    if dot:
        c.circle(x + s * 0.86, y + s * 0.14, s * 0.12, fill=YELLOW, outline=INK, w=max(1.5, s * 0.03))


# ------------------------------------------------------------------ bead numerals
def bead_w(n, h, knots=True):
    ds = [int(ch) for ch in str(n)]
    w = 0
    for i, d in enumerate(ds):
        if d == 0:
            w += h * 0.6
        else:
            w += (h * 0.62 if d >= 5 else 0) + (d % 5) * h * 0.3 - (h * 0.1 if d % 5 else 0)
            if d >= 5 and d % 5:
                w += h * 0.12
        if i < len(ds) - 1:
            w += h * 0.46 + (h * 0.26 if (knots and len(ds) >= 5 and (len(ds) - 1 - i) % 3 == 0) else 0)
    return w


def bead_num(c, x, y, n, h, col=PURPLE, knots=True, maxw=None):
    """Bead-string numeral with its left edge at x, top at y, height h. Returns the width."""
    if maxw and bead_w(n, h, knots) > maxw:
        h = h * maxw / bead_w(n, h, knots)
    ds = [int(ch) for ch in str(n)]
    w = bead_w(n, h, knots)
    th = tuple(int(v * 0.6) for v in col)
    cy = y + h / 2
    c.rect(x - h * 0.12, cy - h * 0.035, x + w + h * 0.12, cy + h * 0.035, fill=th)
    xx = x
    for i, d in enumerate(ds):
        if d == 0:
            r = h * 0.3
            c.circle(xx + r, cy, r * 0.82, outline=col, w=max(1.5, h * 0.09))
            xx += h * 0.6
        else:
            if d >= 5:
                c.poly([(xx, cy), (xx + h * 0.31, y + h * 0.1), (xx + h * 0.62, cy), (xx + h * 0.31, y + h * 0.9)], fill=col)
                xx += h * 0.62 + (h * 0.12 if d % 5 else 0)
            for _ in range(d % 5):
                c.rect(xx, y + h * 0.1, xx + h * 0.2, y + h * 0.9, fill=col, r=h * 0.08)
                xx += h * 0.3
            if d % 5:
                xx -= h * 0.1
        if i < len(ds) - 1:
            if knots and len(ds) >= 5 and (len(ds) - 1 - i) % 3 == 0:
                c.circle(xx + h * 0.23, cy, h * 0.12, fill=col)
                xx += h * 0.26
            xx += h * 0.46
    return w


def bead_tile(c, x, y, n, h, col=WHITE, w=None):
    """Numeral on a dark tile (the wayfinding polarity). Returns the tile width."""
    bw = bead_w(n, h)
    w = w or bw + h * 0.8
    c.rect(x, y, x + w, y + h * 1.6, fill=(40, 24, 52), outline=INK, w=2, r=8)
    bead_num(c, x + (w - bw) / 2, y + h * 0.3, n, h, col)
    return w


# ------------------------------------------------------------------ title
def bead_row(c, y, h, x0=0, x1=W):
    """Row of linked purple-and-white diamonds (bead-row border, never a Hiawatha or Two Row band)."""
    u = h
    n = int((x1 - x0) // u) + 1
    c.rect(x0, y, x1, y + h, fill=PURPLE)
    for i in range(n):
        cx = x0 + i * u + u / 2
        c.poly([(cx, y + h * 0.12), (cx + u * 0.38, y + h / 2), (cx, y + h * 0.88), (cx - u * 0.38, y + h / 2)], fill=WHITE)
        c.circle(cx + u / 2, y + h / 2, h * 0.13, fill=WHITE)


def title(c):
    bead_row(c, 0, 22)
    sign(c, 'fire', 56, 48, 136)
    c.text(224, 112, 'ONONDAGA', 96, True, PURPLE, anchor='lm')
    c.text(228, 176, 'City fact board, 2035  ·  capital of the Longhouse Confederacy  ·  the council fire', 34, False, GREY, anchor='lm')
    kx, ky = 1750, 36
    c.text(kx, ky, 'BEAD-STRING NUMERALS (decimal, left to right on one thread, ring = zero)', 28, True, GREY)
    xx = kx
    for d in range(10):
        wd = bead_tile(c, xx, ky + 40, d, 44, w=70)
        c.text(xx + 35, ky + 40 + 44 * 1.6 + 2, str(d), 28, False, GREY, anchor='ma')
        xx += 78
    xx += 22
    c.rect(xx, ky + 40, xx + 330, ky + 40 + 70, fill=(40, 24, 52), outline=INK, w=2, r=8)
    bw = bead_num(c, xx + 18, ky + 40 + 12, 1600000, 46, WHITE)
    c.text(xx + 350, ky + 52, '= 1,600,000', 30, True, INK)
    c.text(xx + 350, ky + 90, 'knot = thousands †', 28, False, GREY)
    c.text(kx, ky + 142, 'Shares are counted "of every thousand" †  ·  Arabic digits under each block are the reader line', 28, False, GREY)


# ------------------------------------------------------------------ panel A
def panel_a(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'PEOPLE AND LAND', PAL)
    c.text(x + 28, y0 + 12, 'Population of the city', 28, True, GREY)
    bead_num(c, x + 28, y0 + 48, 1600000, 64, PURPLE)
    c.text(x + 28, y0 + 124, '1,600,000', 60, True, INK)
    c.text(x + 28 + c.tw('1,600,000', 60, True) + 18, y0 + 146, 'people, 16 % of the Confederacy', 28, False, GREY)
    c.line([(x + 28, y0 + 194), (x + w - 28, y0 + 194)], GRID, 2, curve=False)
    items = [  # label, value, reader, unit
        ('Council district population', 1720000, '1,720,000', 'with hamlets'), ('Council district area', 1250, '1,250', 'km²'),
        ('Built-up area', 180, '180', 'km²'), ('Density, built-up', 8900, '8,900', 'per km²'),
        ('Density, whole district', 1380, '1,380', 'per km²'), ('Clan houses', 26000, '26,000', 'floors'),
        ('Longhouse blocks', 6500, '6,500', 'blocks'), ('Building cap', 5, '5', 'storeys, 22 m')]
    rowh = (h - 84 - 194 - 110) / 4
    cwid = (w - 56) / 2
    for i, (lab, val, rd, unit) in enumerate(items):
        r, cc = divmod(i, 2)
        cx = x + 28 + cc * cwid
        cy = y0 + 204 + r * rowh
        c.text(cx, cy, lab, 28, True, GREY)
        bead_num(c, cx, cy + 34, val, 28, PURPLE, maxw=cwid - 60)
        c.text(cx, cy + 66, rd, 46, True, INK)
        c.text(cx + c.tw(rd, 46, True) + 14, cy + 82, unit, 28, False, GREY)
        if r < 3:
            c.line([(cx, cy + rowh - 4), (cx + cwid - 30, cy + rowh - 4)], GRID, 2, curve=False)
    fy = y + h - 100
    c.line([(x + 28, fy - 6), (x + w - 28, fy - 6)], GRID, 2, curve=False)
    sign(c, 'fire', x + 30, fy + 10, 64)
    c.text(x + 118, fy + 26, 'One sacred zone: the council grove, 40 ha', 30, True, INK, anchor='lm')
    c.text(x + 118, fy + 64, 'one ceremonial longhouse  ·  tallest structure about 70 m', 28, False, GREY, anchor='lm')


# ------------------------------------------------------------------ panel B: schematic district map
def lake_poly(n=60):
    cx, cy, rx, ry, ang = -4.2, 1.8, 3.8, 0.9, math.radians(-35)
    pts = []
    for i in range(n):
        t = 2 * math.pi * i / n
        px, py = rx * math.cos(t), ry * math.sin(t) * (1 + 0.1 * math.sin(3 * t))
        pts.append((cx + px * math.cos(ang) - py * math.sin(ang), cy + px * math.sin(ang) + py * math.cos(ang)))
    return pts


def map_b(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'THE TEN DISTRICTS', PAL, sub='one long longhouse, west to east, not to scale')
    mw, mh = 820, 580
    sc = mw / 33.0
    X0, Y0 = -16.5, mh / sc / 2 - 1.2
    mx, my = x + 20, y0 + 14
    Wp, Hp = mw * K, mh * K
    s2 = sc * K
    jj, ii = np.meshgrid(np.arange(Wp), np.arange(Hp))
    kx = X0 + (jj + 0.5) / s2
    ky = Y0 - (ii + 0.5) / s2
    cen = np.array([d[4] for d in DISTRICTS], float)
    rx = np.array([d[5] for d in DISTRICTS], float)
    ry = np.array([d[6] for d in DISTRICTS], float)
    dn = np.hypot((kx[..., None] - cen[:, 0]) / rx, (ky[..., None] - cen[:, 1]) / ry)
    lab = dn.argmin(-1)
    dmin = dn.min(-1)
    inside = dmin < 1.5
    img = np.zeros((Hp, Wp, 3), np.uint8)
    img[:] = (236, 232, 214)                                       # cooperative fields and forest ground
    # forest and sugar bush tint to the south, wetland to the north and east of the lake
    img[ky < -7.0] = (214, 222, 196)
    wet = (np.hypot(kx + 1.0, ky - 4.2) < 2.8) | (np.hypot(kx + 6.5, ky - 6.5) < 2.4)
    img[wet & ~inside] = (200, 216, 196)
    lo, hi = 3000.0, 13500.0
    dens = np.array([d[2] / d[3] for d in DISTRICTS], float)
    ramp = np.array([mix((240, 232, 238), PURPLE, 0.1 + 0.8 * (v - lo) / (hi - lo)) for v in dens], np.uint8)
    img[inside] = ramp[lab[inside]]
    # lake
    from PIL import ImageDraw
    lk = Image.new('L', (Wp, Hp), 0)
    ImageDraw.Draw(lk).polygon([((px - X0) * s2, (Y0 - py) * s2) for px, py in lake_poly()], fill=255)
    lkm = np.array(lk) > 0
    edge = np.zeros_like(inside)
    edge[:-1, :] |= (lab[:-1, :] != lab[1:, :]) & inside[:-1, :] & inside[1:, :]
    edge[:, :-1] |= (lab[:, :-1] != lab[:, 1:]) & inside[:, :-1] & inside[:, 1:]
    edge = np.array(Image.fromarray((edge * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3))) > 0
    img[edge] = PANEL
    ring = np.zeros_like(inside)
    ring[:-1, :] |= inside[:-1, :] != inside[1:, :]
    ring[:, :-1] |= inside[:, :-1] != inside[:, 1:]
    ring = np.array(Image.fromarray((ring * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3))) > 0
    img[ring] = (130, 112, 140)
    img[lkm] = (150, 190, 226)
    lk_edge = np.array(Image.fromarray((lkm * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5))) > 0
    img[lk_edge & ~lkm] = (70, 110, 170)
    c.im.paste(Image.fromarray(img), (c.s(mx), c.s(my)))
    Pm = lambda kxx, kyy: (mx + (kxx - X0) * sc, my + (Y0 - kyy) * sc)
    # creeks: Onondaga Creek into Lake End, Nine Mile and Limestone creeks as thin greenways
    for pts in (((-3.5, -9.5), (-3.0, -6), (-2.2, -3.5), (-1.6, -1.2)), ((-16, -5.5), (-13, -3.6), (-10.5, -1.0), (-8.0, 0.8)),
                ((10, -9), (9, -5), (8.5, -2.5), (6.5, 0.1))):
        c.line([Pm(*p) for p in pts], (70, 110, 170), 5)
    # corridor rail, running out at both doors
    c.line([Pm(-16.0, -0.9), Pm(-8, -1.0), Pm(0.5, -0.7), Pm(8, -0.6), Pm(16.0, -0.4)], PANEL, 13)
    c.line([Pm(-16.0, -0.9), Pm(-8, -1.0), Pm(0.5, -0.7), Pm(8, -0.6), Pm(16.0, -0.4)], INK, 6)
    for kxx in (-14, -10.5, -7, -3, 1.2, 4.6, 8, 11.5, 14.5):
        px, py = Pm(kxx, -0.8)
        c.circle(px, py, 8, fill=PANEL, outline=INK, w=3)
    # doors
    p0, p1 = Pm(-16.0, -0.9), Pm(16.0, -0.4)
    sign(c, 'west_door', p0[0] + 6, p0[1] + 40, 54, dot=True)
    sign(c, 'east_door', p1[0] - 60, p1[1] + 40, 54, dot=True)
    # numbers of districts: bead strings on cream badges
    for n, nm, pop, ar, (cxk, cyk), _, _ in DISTRICTS:
        if n == 1:
            continue
        bx, by = Pm(cxk, cyk + (0.2 if n in (6, 8) else 0))
        bw_ = bead_w(n, 30)
        c.rect(bx - bw_ / 2 - 12, by - 25, bx + bw_ / 2 + 12, by + 25, fill=PANEL, outline=INK, w=2, r=8)
        bead_num(c, bx - bw_ / 2, by - 15, n, 30)
    # the sacred zone: the council fire sign, once
    fx, fy = Pm(*DISTRICTS[0][4])
    c.circle(fx, fy, 40, fill=PANEL, outline=YELLOW, w=6)
    sign(c, 'fire', fx - 29, fy - 29, 58)
    c.halo_text(Pm(-1.6, 4.2)[0], Pm(-1.6, 4.2)[1], 'Onondaga Lake', 28, True, (40, 70, 130), PANEL, 'lm', 4)
    c.rect(mx, my, mx + mw, my + mh, outline=INK, w=3)
    # table
    tx0 = mx + mw + 24
    tw = x + w - 24 - tx0
    yy = y0 + 14
    c.text(tx0, yy, 'No.', 28, True, GREY)
    c.text(tx0 + 112, yy, 'District', 28, True, GREY)
    c.text(tx0 + tw, yy, 'million', 28, True, GREY, anchor='ra')
    yy += 38
    for n, nm, pop, ar, _, _, _ in DISTRICTS:
        t = ((pop / ar) - lo) / (hi - lo)
        bw_ = bead_w(n, 28)
        c.rect(tx0, yy + 1, tx0 + 96, yy + 41, fill=(40, 24, 52), outline=INK, w=2, r=6)
        bead_num(c, tx0 + (96 - bw_) / 2, yy + 7, n, 28, WHITE)
        c.text(tx0 + 112, yy + 21, f'{n}  {nm}', 28, n == 1, INK, anchor='lm')
        c.text(tx0 + tw, yy + 21, f'{pop / 1e6:.2f}', 28, True, INK, anchor='rm')
        yy += 46
    c.line([(tx0, yy), (tx0 + tw, yy)], INK, 3, curve=False)
    c.text(tx0 + 112, yy + 24, 'All, 180 km²', 28, True, INK, anchor='lm')
    c.text(tx0 + tw, yy + 24, '1.60', 28, True, INK, anchor='rm')
    yy += 62
    sign(c, 'fire', tx0 + 2, yy, 36)
    c.text(tx0 + 52, yy + 18, 'Sacred zone (one)', 28, False, INK, anchor='lm')
    yy += 48
    c.line([(tx0, yy + 18), (tx0 + 36, yy + 18)], PANEL, 12)
    c.line([(tx0, yy + 18), (tx0 + 36, yy + 18)], INK, 6)
    c.text(tx0 + 52, yy + 18, 'Corridor rail', 28, False, INK, anchor='lm')
    yy += 46
    for i in range(5):
        c.rect(tx0 + i * 20, yy + 4, tx0 + 20 + i * 20, yy + 32, fill=mix((240, 232, 238), PURPLE, 0.1 + 0.8 * i / 4), outline=INK, w=1)
    c.text(tx0 + 116, yy + 18, 'people per km²', 28, False, INK, anchor='lm')
    # land use strip under the map
    ly = my + mh + 16
    c.text(mx, ly, 'LAND USE OF THE COUNCIL DISTRICT, 1,250 km²', 28, True, INK)
    ly += 38
    stackbar(c, mx, ly, mw, 40, [(v, col) for _, v, col in LAND], INK)
    ly += 52
    colw = mw / 2
    for i, (nm, v, col) in enumerate(LAND):
        cc, r = divmod(i, 3)
        px, py = mx + cc * colw, ly + r * 36
        c.rect(px, py + 4, px + 24, py + 28, fill=col, outline=INK, w=2)
        c.text(px + 34, py + 16, nm, 28, False, INK, anchor='lm')
        c.text(px + colw - 24, py + 16, fmt(v), 28, True, INK, anchor='rm')


# ------------------------------------------------------------------ panel C
def panel_c(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'AGE AND LIFE', PAL, sub='of every 1,000 †')
    c.rect(x + 28, y0 + 24, x + 62, y0 + 52, fill=NAVY, outline=INK, w=2)
    c.text(x + 74, y0 + 38, 'Men 489  (48.9 %)', 30, True, INK, anchor='lm')
    c.rect(x + w - 28 - 34, y0 + 24, x + w - 28, y0 + 52, fill=OXBLOOD, outline=INK, w=2)
    c.text(x + w - 74, y0 + 38, 'Women 511  (51.1 %)', 30, True, INK, anchor='rm')
    c.text(x + w / 2, y0 + 38, 'age', 28, False, GREY, anchor='mm')
    pyramid(c, x + 20, y0 + 70, w - 40, 9 * 50, BANDS, MEN, WOMEN, NAVY, OXBLOOD, INK, GREY, 1000)
    yy = y0 + 70 + 9 * 50 + 14
    c.line([(x + 28, yy), (x + w - 28, yy)], GRID, 2, curve=False)
    yy += 12
    figs = [('Median age', 36, '36', 'years'), ('Life expectancy', 82, '82', 'years'),
            ('Children', 18, '18', 'per 10 women'), ('Sex ratio', 96, '96', 'men per 100 women')]
    cwid = (w - 56) / 4
    for i, (lab, val, rd, unit) in enumerate(figs):
        fx = x + 28 + i * cwid
        c.text(fx, yy, lab, 28, True, GREY)
        bead_num(c, fx, yy + 40, val, 40, PURPLE)
        c.text(fx, yy + 88, rd, 56, True, INK)
        c.text(fx, yy + 156, unit, 28, False, GREY)


# ------------------------------------------------------------------ panel D
def panel_d(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'LANGUAGES', PAL, sub='at home, of every 1,000 †')
    yy = y0 + 26
    bw_, bh_ = w - 56, 100
    cells = []
    for nm, v, col, ic in LANGS:
        cells += [col] * v
    assert len(cells) == 1000
    cw_, ch_ = bw_ / 100, bh_ / 10
    c.rect(x + 28, yy, x + 28 + bw_, yy + bh_, fill=(226, 220, 208))
    for i, col in enumerate(cells):
        cx_, cy_ = divmod(i, 10)
        px, py = x + 28 + cx_ * cw_, yy + cy_ * ch_
        c.d.ellipse([c.s(px + 0.5), c.s(py + 0.6), c.s(px + cw_ - 0.5), c.s(py + ch_ - 0.6)], fill=col, outline=INK, width=1)
    c.rect(x + 28, yy, x + 28 + bw_, yy + bh_, outline=INK, w=3)
    yy += bh_ + 20
    for nm, v, col, ic in LANGS:
        c.rect(x + 28, yy + 5, x + 52, yy + 33, fill=col, outline=INK, w=2)
        if ic in ('fire', 'east_door', 'west_door', 'stone', 'swamp'):
            sign(c, ic, x + 62, yy, 38, dot=ic in ('east_door', 'west_door'))
        c.text(x + 112, yy + 19, nm, 30, False, INK, anchor='lm')
        c.text(x + w - 28, yy + 19, f'{v / 10:g} %', 30, True, INK, anchor='rm')
        c.text(x + w - 170, yy + 19, f'{v}', 28, False, GREY, anchor='rm')
        yy += 46
    c.line([(x + 28, yy + 4), (x + w - 28, yy + 4)], GRID, 2, curve=False)
    yy += 20
    c.text(x + 28, yy, 'Can speak, of every thousand', 28, True, GREY)
    yy += 42
    cwid = (w - 56) / 3
    for i, (nm, v) in enumerate((('Onondaga', 820), ('English', 610), ('Mohawk', 260))):
        fx = x + 28 + i * cwid
        c.text(fx, yy, nm, 28, True, INK)
        bead_num(c, fx, yy + 36, v, 38, PURPLE)
        c.text(fx, yy + 80, f'{v / 10:g} %', 48, True, INK)


# ------------------------------------------------------------------ panel E
def panel_e(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'HOW PEOPLE MOVE', PAL, sub='of every 1,000 †')
    cx, cy, ro, ri = x + 210, y0 + 215, 185, 104
    mids = donut(c, cx, cy, ro, ri, [(v, col) for _, v, col, _ in MODES], INK, PANEL)
    rm = (ro + ri) / 2
    for (nm, v, col, ic), a in zip(MODES, mids):
        if v >= 70:
            px, py = cx + rm * math.cos(a), cy + rm * math.sin(a)
            sign(c, ic, px - 25, py - 25, 50)
    c.text(cx, cy - 16, '0 cars', 38, True, INK, anchor='mm')
    c.text(cx, cy + 24, 'none private', 28, False, GREY, anchor='mm')
    lx = x + 430
    yy = y0 + 18
    for nm, v, col, ic in MODES:
        c.rect(lx, yy + 6, lx + 22, yy + 36, fill=col, outline=INK, w=2)
        sign(c, ic, lx + 32, yy + 1, 40)
        c.text(lx + 86, yy + 21, nm, 28, False, INK, anchor='lm')
        c.text(x + w - 28, yy + 21, f'{v / 10:g} %', 30, True, INK, anchor='rm')
        yy += 54
    c.text(lx, yy + 14, 'bicycle, van, shuttle, rail signs †', 28, False, GREY)
    base = y0 + 452
    c.line([(x + 28, base), (x + w - 28, base)], GRID, 2, curve=False)
    base += 14
    c.text(x + 28, base, 'Trips a day', 28, True, GREY)
    bead_num(c, x + 28, base + 38, 4200000, 44, PURPLE)
    c.text(x + 28, base + 96, '4,200,000', 56, True, INK)
    c.text(x + 28, base + 162, '2.6 per person', 28, False, GREY)
    c.text(x + 28, base + 204, 'Lake End hub, weekday', 28, True, GREY)
    bw2 = bead_num(c, x + 28, base + 242, 400000, 34, PURPLE)
    c.text(x + 28 + bw2 + 26, base + 260, '400,000', 44, True, INK, anchor='lm')
    fx = x + 500
    c.text(fx, base, 'Freight, per 1,000 tonnes', 28, True, GREY)
    segs = [('Rail', 700, NAVY), ('Water', 200, BLUE), ('Cargo trike, robot', 100, TAN)]
    stackbar(c, fx, base + 40, x + w - 28 - fx, 44, [(v, col) for _, v, col in segs], INK)
    for i, (nm, v, col) in enumerate(segs):
        py = base + 100 + i * 42
        c.rect(fx, py + 4, fx + 24, py + 28, fill=col, outline=INK, w=2)
        c.text(fx + 34, py + 16, nm, 28, False, INK, anchor='lm')
        c.text(x + w - 28, py + 16, f'{v / 10:g} %', 28, True, INK, anchor='rm')
    c.text(fx, base + 240, 'Trains every 4 min', 28, False, GREY)


# ------------------------------------------------------------------ panel F
def panel_f(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'CLIMATE OF 2035', PAL, sub='by month')
    yy = y0 + 16
    lx = x + 28
    sign(c, 'sun', lx, yy, 38)
    c.text(lx + 50, yy + 19, 'mean high °C', 28, False, INK, anchor='lm')
    lx += 270
    sign(c, 'moon', lx, yy, 38)
    c.text(lx + 50, yy + 19, 'mean low °C', 28, False, INK, anchor='lm')
    lx += 270
    sign(c, 'rain', lx, yy, 38)
    c.rect(lx + 48, yy + 4, lx + 66, yy + 36, fill=PURPLE)
    c.text(lx + 76, yy + 19, 'rain mm', 28, False, INK, anchor='lm')
    lx += 230
    sign(c, 'snow', lx, yy, 38)
    c.rect(lx + 48, yy + 4, lx + 66, yy + 36, fill=PANEL, outline=PURPLE, w=3)
    c.text(lx + 76, yy + 19, 'snow cm', 28, False, INK, anchor='lm')
    cy0 = yy + 56
    ax0, ax1 = x + 76, x + w - 28
    n = 12
    cw = (ax1 - ax0) / n
    # temperature chart with the freezing thread
    th = 250
    tmin, tmax = -12, 32
    Yt = lambda t: cy0 + th * (tmax - t) / (tmax - tmin)
    c.rect(ax0, Yt(0), ax1, Yt(tmin), fill=FROST)
    for t in (-10, 0, 10, 20, 30):
        c.line([(ax0, Yt(t)), (ax1, Yt(t))], GRID if t else PURPLE, 2 if t else 4, curve=False)
        c.text(ax0 - 12, Yt(t), str(t), 28, False, INK, anchor='rm')
    c.text(ax0 + 6.5 * cw, Yt(0) + 14, 'freezing thread', 28, False, PURPLE, anchor='ma')
    for series, col, shape in ((HIGH, YELLOW, 'c'), (LOW, NAVY, 'd')):
        pts = [(ax0 + (i + .5) * cw, Yt(series[i])) for i in range(n)]
        c.line(pts, col, 7)
        for px, py in pts:
            if shape == 'c':
                c.circle(px, py, 10, fill=col, outline=INK, w=2)
            else:
                c.poly([(px, py - 12), (px + 12, py), (px, py + 12), (px - 12, py)], fill=col, outline=INK, w=2)
    # precipitation bars
    py0 = cy0 + th + 34
    ph = 150
    rmax = 100
    Yp = lambda v: py0 + ph - ph * v / rmax
    for v in (0, 50, 100):
        c.line([(ax0, Yp(v)), (ax1, Yp(v))], GRID, 2, curve=False)
        c.text(ax0 - 12, Yp(v), str(v), 28, False, INK, anchor='rm')
    for i in range(n):
        gx = ax0 + i * cw
        c.rect(gx + cw * 0.1, Yp(RAIN[i]), gx + cw * 0.48, py0 + ph, fill=PURPLE)
        if SNOW[i]:
            c.rect(gx + cw * 0.52, Yp(SNOW[i]), gx + cw * 0.9, py0 + ph, fill=PANEL, outline=PURPLE, w=3)
    c.line([(ax0, py0 + ph), (ax1, py0 + ph)], INK, 3, curve=False)
    for i, m in enumerate(MONTHS):
        c.text(ax0 + (i + .5) * cw, py0 + ph + 8, m, 28, True, INK, anchor='ma')
    # ceremonial year strip
    sy = py0 + ph + 48
    cer = [(0, 1, 'Midwinter'), (2, 4, 'Maple'), (4, 5, 'Planting'), (5, 6, 'Strawberry'), (7, 9, 'Green Corn'), (9, 10, 'Harvest')]
    for k, (a, b, nm) in enumerate(cer):
        c.rect(ax0 + a * cw + 3, sy, ax0 + b * cw - 3, sy + 14, fill=[PURPLE, FOREST, YELLOW, OXBLOOD, GREEN, TAN][k])
        c.text(ax0 + a * cw + 3, sy + 20 + (k % 2) * 32, nm, 28, False, INK)
    yy = sy + 100
    c.line([(x + 28, yy - 8), (x + w - 28, yy - 8)], GRID, 2, curve=False)
    figs = [('Precipitation', 994, '994', 'mm'), ('Snowfall', 292, '292', 'cm'), ('Frost-free', 165, '165', 'days'),
            ('Year mean', 10, '10', '°C')]
    cwid = (w - 56) / 4
    for i, (lab, val, rd, unit) in enumerate(figs):
        fx = x + 28 + i * cwid
        c.text(fx, yy, lab, 28, True, GREY)
        bead_num(c, fx, yy + 34, val, 30, PURPLE)
        c.text(fx, yy + 70, rd, 48, True, INK)
        c.text(fx + c.tw(rd, 48, True) + 10, yy + 84, unit, 28, False, GREY)


# ------------------------------------------------------------------ panel G
def panel_g(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'ELEVATION', PAL, sub='south to north')
    c.text(x + 28, y0 + 14, 'City datum, Lake End quays', 28, True, GREY)
    c.text(x + 28, y0 + 48, '112 m', 72, True, INK)
    bead_num(c, x + w - 28 - bead_w(112, 60), y0 + 30, 112, 60, PURPLE)
    top, bot = y0 + 150, y0 + 460
    lo, hi = 60, 540
    ax0, aw = x + 28, w - 56
    Xk = lambda u: ax0 + aw * u
    Ym = lambda m: bot - (bot - top) * (m - lo) / (hi - lo)
    c.rect(ax0, top - 4, ax0 + aw, bot, fill=mix(PANEL, BLUE, 0.07))
    prof = [(0.0, 520), (0.06, 470), (0.14, 300), (0.22, 200), (0.30, 185), (0.38, 140), (0.46, 125), (0.54, 114), (0.58, 112),
            (0.62, 112), (0.80, 112), (1.0, 111)]
    c.poly([(Xk(u), Ym(m)) for u, m in prof] + [(Xk(1), bot), (Xk(0), bot)], fill=mix(PANEL, GREEN, 0.5), outline=INK, w=3)
    c.rect(Xk(0.62), Ym(111), Xk(0.92), Ym(92), fill=(150, 190, 226), outline=(70, 110, 170), w=2)
    c.rect(Xk(0.62), Ym(111) - 2, Xk(0.92), Ym(111) + 2, fill=(70, 110, 170))
    c.halo_text(ax0 + 70, Ym(520) + 14, 'hills 520', 28, True, INK, PANEL, 'lm', 4)
    c.halo_text(Xk(0.24), bot - 128, 'escarpment 200', 28, True, INK, PANEL, 'lm', 4)
    c.halo_text(Xk(0.40), bot - 80, 'council 125', 28, True, INK, PANEL, 'lm', 4)
    c.halo_text(Xk(0.80), bot - 80, 'lake 111', 28, True, INK, PANEL, 'mm', 4)
    c.halo_text(ax0 + aw - 8, bot - 18, 'S', 28, True, INK, PANEL, 'rm', 4) if False else None
    c.text(ax0 + 6, bot + 8, 'south', 28, False, GREY)
    c.text(ax0 + aw - 6, bot + 8, 'north', 28, False, GREY, anchor='ra')
    yy = bot + 52
    rows = [('South hill, university top', '185 m'), ('Council ground', '125 m'), ('Lake surface', '111 m'),
            ('Lake, deepest point', '19 m below'), ('Ridge of a block', '22 m above street'), ('Timber lookout, tallest', 'about 70 m')]
    for lab, val in rows:
        c.text(x + 28, yy, lab, 28, False, INK)
        c.text(x + w - 28, yy, val, 28, True, INK, anchor='ra')
        yy += 40


# ------------------------------------------------------------------ board
def build():
    c = Canvas(BG, 'dejavu')
    title(c)
    r1y, r1h = 214, 920
    r2y, r2h = 1156, 880
    panel_a(c, 40, r1y, 1090, r1h)
    map_b(c, 1150, r1y, 1420, r1h)
    panel_c(c, 2590, r1y, 1210, r1h)
    panel_d(c, 40, r2y, 800, r2h)
    panel_e(c, 860, r2y, 960, r2h)
    panel_f(c, 1840, r2y, 1200, r2h)
    panel_g(c, 3060, r2y, 740, r2h)
    c.text(60, 2088, 'Figures: the Four Suns canon of the Haudenosaunee (city atlas). Invented terms marked †: thousands knot, "of every 1,000" shares, door-sign nation dot, '
           'and the bicycle, van, shuttle, rail, stone, swamp, sun, moon, rain, snow signs.', 28, False, GREY)
    bead_row(c, H - 22, 22)
    c.save(OUT)
    dst = os.path.join(ROOT, 'renders', 'current', 'haudenosaunee')
    os.makedirs(dst, exist_ok=True)
    shutil.copy(OUT + '.jpg', os.path.join(dst, 'factboard.jpg'))
    print('saved', OUT)


if __name__ == '__main__':
    build()
