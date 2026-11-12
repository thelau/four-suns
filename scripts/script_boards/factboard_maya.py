"""City fact board for Ichkaansiho' 2035 (Maya League). Code-drawn, 3840x2160.
Data: canon/maya/atlas_factboard.md. Signs: canon/maya/glyphs/ (alpha masks, recoloured here). Numerals: bar-and-dot,
shell zero, pure base 20, places stacked bottom-up (script_spec.json). Output: canon/maya/city_factboard.png/.jpg
Run: python scripts/script_boards/factboard_maya.py
"""
import math
import os
import shutil
import sys

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from factboard_common import Canvas, W, H, K, panel, pyramid, stackbar, donut, mix  # noqa: E402

ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
GL = os.path.join(ROOT, 'canon', 'maya', 'glyphs')
OUT = os.path.join(ROOT, 'canon', 'maya', 'city_factboard')

TURQ, RED, INDIGO, CREAM = (79, 169, 188), (178, 70, 46), (43, 58, 103), (237, 227, 207)
MAIZE, JADE, INK = (222, 174, 60), (62, 142, 104), (31, 31, 31)
GREY = (92, 86, 78)
BG = CREAM
PANEL = (247, 241, 227)
GRID = (214, 202, 176)
PAL = dict(panel=PANEL, ink=INK, head=INDIGO, headtxt=CREAM, headsub=(190, 200, 225))


def g(name):
    return os.path.join(GL, name + '.png')


def fmt(n):
    return f'{n:,}'


# ------------------------------------------------------------------ data (canon/maya/atlas_factboard.md)
DISTRICTS = [  # n, name, population, km2, centre (km east, km north of T'Hó)
    (1, "T'Hó", 300000, 25, (0, 0)), (2, "K'iwik", 240000, 15, (5.5, -0.5)), (3, 'Chuburná', 420000, 45, (-8, 11)),
    (4, 'Itzimná', 600000, 60, (6, 9)), (5, 'Cholul', 450000, 70, (16, 15)), (6, 'Temozón', 300000, 90, (-3, 22)),
    (7, 'Caucel', 900000, 110, (-17, 1)), (8, 'Kanasín', 1050000, 85, (14, -5)), (9, 'Umán', 620000, 110, (-14, -13)),
    (10, 'Tecoh', 380000, 150, (4, -19)), (11, 'Komchén-Dzibilchaltún', 400000, 120, (12, 30)),
    (12, 'Chicxulub', 340000, 120, (-6, 35))]
assert sum(d[2] for d in DISTRICTS) == 6000000 and sum(d[3] for d in DISTRICTS) == 1000
for d in DISTRICTS:    # density per km2 as in the atlas table
    assert round(d[2] / d[3]) in (12000, 16000, 9333, 10000, 6429, 3333, 8182, 12353, 5636, 2533, 3333, 2833)

BANDS = ['0-9', '10-19', '20-29', '30-39', '40-49', '50-59', '60-69', '70-79', '80+']
WOMEN = [27, 28, 32, 31, 27, 23, 17, 11, 7]
MEN = [29, 30, 32, 31, 27, 21, 15, 9, 3]
assert sum(WOMEN) == 203 and sum(MEN) == 197 and sum(WOMEN) + sum(MEN) == 400
BOTH = [a + b for a, b in zip(WOMEN, MEN)]
assert BOTH == [56, 58, 64, 62, 54, 44, 32, 20, 10]
cum, MEDIAN_BAND = 0, None
for i, v in enumerate(BOTH):
    if cum < 200 <= cum + v and MEDIAN_BAND is None:
        MEDIAN_BAND = i
    cum += v
assert BANDS[MEDIAN_BAND] == '30-39'              # the 200th person of 400 falls in 30-39 (median 33)
assert sum(BOTH[6:]) == 62                        # 60 and over: 15.5 %

LANGS = [('Yucatec Maya', 200, JADE), ('Spanish', 56, RED), ("K'iche'", 52, INDIGO), ('Kaqchikel', 12, TURQ),
         ('Other highland Mayan', 16, (125, 140, 175)), ("Ch'ol, Tseltal, Tsotsil", 20, MAIZE),
         ('Chontal, Itza\', Mopan', 12, (176, 128, 74)), ('Caribbean creoles', 12, (205, 150, 140)),
         ('Cantonese', 8, (120, 120, 110)), ('English, Dutch, others', 12, (60, 60, 72))]
assert sum(v for _, v, _ in LANGS) == 400

MODES = [('Walking', 100, (176, 128, 74), 'walk'), ('Bicycle, e-bike', 56, MAIZE, 'bike'), ('Tricycle taxi', 36, RED, 'trike'),
         ('Sakbej metro', 120, TURQ, 'metro'), ('Regional sakbej trains', 16, INDIGO, 'sakbe'),
         ('Electric bus', 56, JADE, 'bus'), ('Vans, freight, ferries', 16, (140, 140, 130), None)]
assert sum(v for _, v, _, _ in MODES) == 400       # private car: an empty cell, 0

# Haab' columns: 18 months + Wayeb'. high C, low C, rain mm, normal rain mm
HAAB = [('pop', 36, 22, 6, 15), ('wo', 37, 23, 7, 24), ('sip', 37, 24, 12, 46), ('sotz', 37, 24, 29, 85), ('sek', 37, 24, 36, 96),
        ('xul', 36, 24, 41, 90), ('yaxkin', 36, 24, 44, 91), ('mol', 36, 24, 51, 94), ('chen', 35, 24, 84, 112),
        ('yax', 34, 23, 56, 83), ('sak', 33, 22, 38, 64), ('keh', 31, 21, 16, 27), ('mak', 31, 20, 16, 24),
        ('kankin', 30, 19, 15, 21), ('muwan', 30, 18, 17, 24), ('pax', 31, 19, 15, 21), ('kayab', 32, 19, 12, 18),
        ('kumku', 34, 20, 10, 14), ('wayeb', 34, 20, 2, 4)]
RAIN = [h[3] for h in HAAB]
NORMAL = [h[4] for h in HAAB]
assert sum(RAIN) == 507 and sum(NORMAL) == 953 and round(507 / 953 * 100) == 53
MONTH_FILE = ['month_01_pop', 'month_02_wo', 'month_03_sip', 'month_04_sotz', 'month_05_sek', 'month_06_xul',
              'month_07_yaxkin', 'month_08_mol', 'month_09_chen', 'month_10_yax', 'month_11_sak', 'month_12_keh',
              'month_13_mak', 'month_14_kankin', 'month_15_muwan', 'month_16_pax', 'month_17_kayab', 'month_18_kumku',
              'month_19_wayeb']
LAND = [('Built land', 640, (110, 100, 92)), ('Forest, cenote parks', 360, JADE),
        ('Milpa, henequen', 700, MAIZE), ('Chaak forest reserve', 600, (70, 110, 80)),
        ('Coast, lagoon, salt', 300, TURQ)]
assert sum(v for _, v, _ in LAND) == 2600 and LAND[0][1] + LAND[1][1] == 1000
assert 104 + 300 + 116 + 120 == 640 and round(6000000 / 3.4, -3) == 1765000


# ------------------------------------------------------------------ base-20 numerals
def digits20(n):
    out = []
    while True:
        out.append(n % 20)
        n //= 20
        if n == 0:
            break
    return out[::-1]                                  # top place first


def from20(ds):
    v = 0
    for d in ds:
        v = v * 20 + d
    return v


assert digits20(6000000) == [1, 17, 10, 0, 0, 0] and digits20(400) == [1, 0, 0] and digits20(8000) == [1, 0, 0, 0]
assert from20(digits20(1765000)) == 1765000 and digits20(1765000) == [11, 0, 12, 10, 0]
assert digits20(15600000) == [4, 17, 10, 0, 0, 0] and digits20(9375) == [1, 3, 8, 15]

_TINT = {}


def tinted(path, col, bw, bh):
    """Alpha-mask glyph recoloured (ink pixels only), trimmed, fitted in the box."""
    key = (path, col, round(bw), round(bh))
    if key not in _TINT:
        im = Image.open(path).convert('RGBA')
        bb = im.getchannel('A').point(lambda a: 255 if a > 20 else 0).getbbox()
        im = im.crop(bb)
        if col is not None:
            a = np.array(im)
            dark = (a[..., 0] < 70) & (a[..., 1] < 70) & (a[..., 2] < 70)
            a[dark, 0], a[dark, 1], a[dark, 2] = col
            im = Image.fromarray(a)
        sc = min(bw * K / im.width, bh * K / im.height)
        _TINT[key] = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.LANCZOS)
    return _TINT[key]


def sign(c, name, x, y, bw, bh=None, col=None, anchor='c'):
    """Paste a recoloured glyph into the box whose top-left is (x, y); returns (w, h) in px."""
    bh = bh or bw
    im = tinted(g(name), col, bw, bh)
    px = c.s(x) + (c.s(bw) - im.width) // 2
    py = c.s(y) + (c.s(bh) - im.height) // 2
    c.im.paste(im, (px, py), im)
    return im.width / K, im.height / K


def place_h(d, wn):
    bars, dots = divmod(d, 5)
    if d == 0:
        return wn * 0.606
    bh, dd, gp = wn * 0.17, wn * 0.17, wn * 0.06
    h = 0
    if dots:
        h += dd
    if bars:
        h += bars * bh + (bars - 1) * gp
    if dots and bars:
        h += gp
    return h


def num_h(ds, wn, pgap=0.30):
    return sum(place_h(d, wn) for d in ds) + (len(ds) - 1) * wn * pgap


def maya_num(c, x, y, n, wn, maxh=None, col=INK, pgap=0.30):
    """Bar-and-dot numeral, places stacked bottom-up, drawn with its box top-left at (x, y), box width wn.
    Shrinks to fit maxh. Returns (box width, height)."""
    ds = digits20(n)
    w0 = wn
    if maxh and num_h(ds, wn, pgap) > maxh:
        wn = wn * maxh / num_h(ds, wn, pgap)
    x += (w0 - wn) / 2
    yy = y
    for d in ds:
        bars, dots = divmod(d, 5)
        if d == 0:
            sign(c, 'num_00', x, yy, wn, wn * 0.606, col)
            yy += wn * 0.606
        else:
            bh, dd, gp = wn * 0.17, wn * 0.17, wn * 0.06
            if dots:
                for k in range(dots):
                    cx = x + wn / 2 + (k - (dots - 1) / 2) * wn * 0.25
                    c.circle(cx, yy + dd / 2, dd / 2, fill=col)
                yy += dd + (gp if bars else 0)
            for b in range(bars):
                c.rect(x, yy, x + wn, yy + bh, fill=col, r=bh * 0.3)
                yy += bh + (gp if b < bars - 1 else 0)
        yy += wn * pgap
    return w0, num_h(ds, wn, pgap)


def numtile(c, x, y, n, wn, h, col=INK, bgc=PANEL):
    """Numeral centred vertically in a column of height h (no frame). Returns width."""
    nh = min(num_h(digits20(n), wn), h)
    maya_num(c, x, y + (h - nh) / 2, n, wn, maxh=h, col=col)
    return wn


# ------------------------------------------------------------------ pictograms drawn here (flagged with a dagger)
def pic_bike(c, x, y, s, col=INK):
    r = s * 0.2
    c.circle(x + s * 0.22, y + s * 0.68, r, outline=col, w=s * 0.07)
    c.circle(x + s * 0.78, y + s * 0.68, r, outline=col, w=s * 0.07)
    c.line([(x + s * 0.22, y + s * 0.68), (x + s * 0.45, y + s * 0.38), (x + s * 0.78, y + s * 0.68)], col, s * 0.07)
    c.line([(x + s * 0.45, y + s * 0.38), (x + s * 0.64, y + s * 0.38), (x + s * 0.78, y + s * 0.68)], col, s * 0.07)
    c.line([(x + s * 0.64, y + s * 0.38), (x + s * 0.6, y + s * 0.24), (x + s * 0.72, y + s * 0.24)], col, s * 0.07)


def pic_trike(c, x, y, s, col=INK):
    c.rect(x + s * 0.18, y + s * 0.18, x + s * 0.74, y + s * 0.3, fill=col, r=s * 0.04)
    c.rect(x + s * 0.2, y + s * 0.3, x + s * 0.26, y + s * 0.58, fill=col)
    c.rect(x + s * 0.66, y + s * 0.3, x + s * 0.72, y + s * 0.58, fill=col)
    c.rect(x + s * 0.2, y + s * 0.5, x + s * 0.72, y + s * 0.62, fill=col, r=s * 0.04)
    c.circle(x + s * 0.28, y + s * 0.76, s * 0.14, outline=col, w=s * 0.07)
    c.circle(x + s * 0.64, y + s * 0.76, s * 0.14, outline=col, w=s * 0.07)
    c.circle(x + s * 0.9, y + s * 0.76, s * 0.1, outline=col, w=s * 0.06)
    c.line([(x + s * 0.72, y + s * 0.62), (x + s * 0.9, y + s * 0.74)], col, s * 0.06)


def pic_bus(c, x, y, s, col=INK, bgc=PANEL):
    c.rect(x + s * 0.08, y + s * 0.22, x + s * 0.92, y + s * 0.74, fill=col, r=s * 0.1)
    for k in range(4):
        c.rect(x + s * (0.16 + k * 0.19), y + s * 0.3, x + s * (0.28 + k * 0.19), y + s * 0.46, fill=bgc)
    c.circle(x + s * 0.28, y + s * 0.78, s * 0.1, fill=col, outline=bgc, w=s * 0.03)
    c.circle(x + s * 0.72, y + s * 0.78, s * 0.1, fill=col, outline=bgc, w=s * 0.03)


def icon(c, key, x, y, s, col=INK, bgc=PANEL):
    if key == 'walk':
        sign(c, 'bih', x, y, s, s, col)
    elif key == 'metro':
        sign(c, 'pic_metro', x, y, s, s, col)
    elif key == 'sakbe':
        sign(c, 'pic_sakbe', x, y, s, s, col)
    elif key == 'bike':
        pic_bike(c, x, y, s, col)
    elif key == 'trike':
        pic_trike(c, x, y, s, col)
    elif key == 'bus':
        pic_bus(c, x, y, s, col, bgc)


# ------------------------------------------------------------------ title
def stepped_row(c, y, h, cols, x0=0, x1=W):
    """Row of solid stepped triangles (the ornament_ref motif, three steps each)."""
    u = h * 1.2
    n = int((x1 - x0) // u) + 1
    for i in range(n):
        xb = x0 + i * u
        col = cols[i % len(cols)]
        for st in range(3):
            wst = u * (1 - st / 3.0) * 0.92
            c.rect(xb + (u - wst) / 2, y + h - (st + 1) * h / 3, xb + (u + wst) / 2, y + h - st * h / 3, fill=col)


def title(c):
    stepped_row(c, 0, 22, [TURQ, RED])
    sign(c, 'emblem_ichkaansiho', 52, 44, 150, 150, INDIGO)
    c.text(236, 112, "ICHKAANSIHO'", 96, True, INDIGO, anchor='lm')
    c.text(240, 176, "City fact board, 2035  ·  capital of the Maya League  ·  garden city in forest  ·  year 11 Eb', a drought year", 34, False, GREY, anchor='lm')
    # key to the numerals
    kx, ky = 2060, 40
    c.text(kx, ky, 'BAR-AND-DOT NUMERALS (base 20, places stacked bottom-up, shell = zero)', 28, True, GREY)
    xx = kx
    for n, lab in ((1, '1'), (5, '5'), (19, '19')):
        c.rect(xx, ky + 34, xx + 80, ky + 124, fill=PANEL, outline=INK, w=2, r=8)
        maya_num(c, xx + 12, ky + 34 + (90 - num_h(digits20(n), 56)) / 2, n, 56, maxh=84)
        c.text(xx + 40, ky + 128, lab, 28, False, GREY, anchor='ma')
        xx += 98
    c.rect(xx, ky + 34, xx + 80, ky + 124, fill=PANEL, outline=INK, w=2, r=8)
    sign(c, 'num_00', xx + 12, ky + 62, 56, 34, INK)
    c.text(xx + 40, ky + 128, '0', 28, False, GREY, anchor='ma')
    xx += 98
    c.rect(xx, ky + 34, xx + 80, ky + 124, fill=PANEL, outline=INK, w=2, r=8)
    maya_num(c, xx + 18, ky + 34 + (90 - num_h(digits20(400), 44, 0.3)) / 2, 400, 44, maxh=84)
    c.text(xx + 40, ky + 128, '400', 28, False, GREY, anchor='ma')
    xx += 108
    c.text(xx, ky + 44, 'upper place = 20 x the place below', 28, False, INK)
    c.text(xx, ky + 84, 'shares are counted "of every bak\'" (400) †', 28, False, INK)
    c.text(xx, ky + 124, 'Arabic digits under each block are the reader line', 28, False, GREY)


# ------------------------------------------------------------------ panel A
def panel_a(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'PEOPLE AND LAND', PAL)
    hw_ = 340
    # hero: the population
    c.text(x + 28, y0 + 22, 'Population', 28, True, GREY)
    nh = 500
    maya_num(c, x + 28 + (hw_ - 28 - 112) / 2, y0 + 60, 6000000, 112, maxh=nh)
    c.text(x + 28, y0 + 60 + nh + 18, '6,000,000', 56, True, INK)
    c.text(x + 28, y0 + 60 + nh + 84, 'people', 28, False, GREY)
    c.line([(x + hw_ + 4, y0 + 20), (x + hw_ + 4, y0 + h - 84 - 100)], GRID, 2, curve=False)
    items = [  # label, value, reader, unit
        ('Urban footprint', 1000, '1,000', 'km²'), ('Built land', 640, '640', 'km², footprint less 360'),
        ('Capital district', 2600, '2,600', 'km² of city-state'), ('Households', 1765000, '1,765,000', '3.4 people each'),
        ('Density, footprint', 6000, '6,000', 'per km²'), ('Density, built land', 9375, '9,375', 'per km²'),
        ('Garden towers', 6400, '6,400', '10-25 storeys, about'), ('Tower clusters', 820, '820', 'about 8 towers each')]
    cx0 = x + hw_ + 28
    cwid = (w - hw_ - 28 - 28) / 2
    rowh = (h - 84 - 110) / 4
    for i, (lab, val, rd, unit) in enumerate(items):
        r, cc = divmod(i, 2)
        cx = cx0 + cc * cwid
        cy = y0 + 10 + r * rowh
        numtile(c, cx, cy + 6, val, 58, rowh - 14)
        c.text(cx + 80, cy + rowh / 2 - 66, lab, 28, True, GREY)
        c.text(cx + 80, cy + rowh / 2 - 30, rd, 48, True, INK)
        c.text(cx + 80, cy + rowh / 2 + 34, unit, 28, False, GREY)
        if r < 3:
            c.line([(cx, cy + rowh - 2), (cx + cwid - 24, cy + rowh - 2)], GRID, 2, curve=False)
    # sacred zone footer
    fy = y + h - 92
    c.line([(x + 28, fy - 8), (x + w - 28, fy - 8)], GRID, 2, curve=False)
    c.circle(x + 54, fy + 40, 22, fill=JADE, outline=INK, w=3)
    c.text(x + 94, fy + 40, "One sacred zone: the platform of T'Hó", 32, False, INK, anchor='lm')


# ------------------------------------------------------------------ panel B: schematic district map
def coast_y(xk):
    return 40.5 + 1.1 * np.sin(xk / 6.0) + 0.6 * np.sin(xk / 2.3)


def map_b(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'THE TWELVE DISTRICTS', PAL, sub='schematic, north up, not to scale')
    # map box: km x in [-42, 42], y in [-46, 46]
    mh = 590
    km_x, km_y = 84.0, 92.0
    sc = (mh - 0) / km_y
    mw = int(km_x * sc)
    mx, my = x + 20, y0 + 14
    s2 = sc * K
    Wp, Hp = mw * K, mh * K
    X0, Y0 = -km_x / 2, km_y / 2
    jj, ii = np.meshgrid(np.arange(Wp), np.arange(Hp))
    kx = X0 + (jj + 0.5) / s2
    ky = Y0 - (ii + 0.5) / s2
    cen = np.array([d[4] for d in DISTRICTS], float)
    rad = np.sqrt(np.array([d[3] for d in DISTRICTS], float) / math.pi)
    d2 = (kx[..., None] - cen[:, 0]) ** 2 + (ky[..., None] - cen[:, 1]) ** 2 - rad ** 2 * 0.9
    lab = d2.argmin(-1)
    dmin = np.sqrt(np.maximum(((kx[..., None] - cen[:, 0]) ** 2 + (ky[..., None] - cen[:, 1]) ** 2)[np.arange(Hp)[:, None], np.arange(Wp)[None, :], lab], 0))
    inside = dmin < rad[lab] * 2.2
    sea = ky > coast_y(kx)
    img = np.zeros((Hp, Wp, 3), np.uint8)
    img[:] = (225, 222, 190)                                  # milpa and forest ground
    # forest tone toward the south
    ground = np.array(mix((226, 224, 190), (196, 214, 176), 0.0))
    img[:] = ground
    dens = np.array([d[2] / d[3] for d in DISTRICTS], float)
    lo, hi = 2000.0, 16000.0
    ramp = []
    for dv in dens:
        t = (dv - lo) / (hi - lo)
        ramp.append(mix((236, 224, 190), INDIGO, 0.12 + 0.78 * t))
    ramp = np.array(ramp, np.uint8)
    img[inside] = ramp[lab[inside]]
    img[sea] = (176, 216, 224)
    # lagoon strip just behind the coast
    lag = (~sea) & (ky > coast_y(kx) - 1.6)
    img[lag] = (196, 224, 218)
    # district boundaries
    edge = np.zeros_like(inside)
    edge[:-1, :] |= (lab[:-1, :] != lab[1:, :]) & inside[:-1, :] & inside[1:, :]
    edge[:, :-1] |= (lab[:, :-1] != lab[:, 1:]) & inside[:, :-1] & inside[:, 1:]
    from PIL import ImageFilter
    em = Image.fromarray((edge * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3))
    edge = np.array(em) > 0
    img[edge] = PANEL
    # edge of the built city
    ring = np.zeros_like(inside)
    ring[:-1, :] |= inside[:-1, :] != inside[1:, :]
    ring[:, :-1] |= inside[:, :-1] != inside[:, 1:]
    ring = np.array(Image.fromarray((ring * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3))) > 0
    img[ring] = (120, 130, 100)
    mp = Image.fromarray(img)
    c.im.paste(mp, (c.s(mx), c.s(my)))
    P = lambda kxx, kyy: (mx + (kxx - X0) * sc, my + (Y0 - kyy) * sc)
    # Ring of Cenotes: arc of radius 82 km around the crater centre at Chicxulub
    ccx, ccy = 0.0, 37.0
    pts = []
    for a in np.linspace(-170, -10, 80):
        px_, py_ = ccx + 82 * math.cos(math.radians(a)), ccy + 82 * math.sin(math.radians(a))
        if -km_x / 2 + 1 < px_ < km_x / 2 - 1 and -km_y / 2 + 1 < py_ < km_y / 2:
            pts.append(P(px_, py_))
    # cut the arc into dashes
    for i in range(0, len(pts) - 1, 3):
        c.line(pts[i:i + 2], INDIGO, 5, curve=False)
    for i in range(2, len(pts), 9):
        c.circle(pts[i][0], pts[i][1], 9, fill=TURQ, outline=INDIGO, w=3)
    # sacbe metro: seven radial viaduct lines (turquoise on white casing)
    tx, ty = P(0, 0)
    ends = [(0, 38), (-16, 30), (21, 18), (30, -4), (14, -26), (-12, -22), (-28, 4)]
    for ex, ey in ends:
        e = P(ex, ey)
        c.line([(tx, ty), e], PANEL, 11)
        c.line([(tx, ty), e], TURQ, 6)
    # coast works
    # districts: numerals on cream badges
    for n, nm, pop, ar, (cxk, cyk) in DISTRICTS:
        bx, by = P(cxk, cyk)
        if n == 1:
            continue
        c.rect(bx - 25, by - 25, bx + 25, by + 25, fill=PANEL, outline=INK, w=2, r=7)
        maya_num(c, bx - 18, by - 22, n, 36, maxh=44)
    # sacred zone: ONE jade dot in T'Hó
    c.circle(tx, ty, 36, fill=JADE, outline=INK, w=4)
    maya_num(c, tx - 15, ty - 22, 1, 30, col=PANEL, maxh=44)
    # north / sea labels
    sx, sy = P(4, 43.4)
    c.text(sx, sy, 'Gulf of Mexico', 28, False, INDIGO, anchor='lm')
    c.rect(mx, my, mx + mw, my + mh, outline=INK, w=3)
    # table of districts
    tx0 = mx + mw + 28
    tw = x + w - 28 - tx0
    yy = y0 + 14
    c.text(tx0, yy, 'No.', 28, True, GREY)
    c.text(tx0 + 92, yy, 'District', 28, True, GREY)
    c.text(tx0 + tw, yy, 'million (all 6.00)', 28, True, GREY, anchor='ra')
    yy += 38
    for n, nm, pop, ar, _ in DISTRICTS:
        t = (pop / ar - 2000) / 14000
        c.rect(tx0, yy + 1, tx0 + 72, yy + 37, fill=mix(PANEL, INDIGO, 0.12 + 0.6 * t) if n != 1 else JADE, outline=INK, w=2, r=6)
        maya_num(c, tx0 + 12, yy + 2, n, 40, maxh=34, col=PANEL if (t > 0.45 or n == 1) else INK)
        c.text(tx0 + 92, yy + 19, f'{n}  {nm}', 28, n == 1, INK, anchor='lm')
        c.text(tx0 + tw, yy + 19, f'{pop / 1e6:.2f}', 28, True, INK, anchor='rm')
        yy += 40
    yy += 6
    c.circle(tx0 + 24, yy + 18, 14, fill=JADE, outline=INK, w=3)
    c.text(tx0 + 52, yy + 18, 'Sacred zone (one)', 28, False, INK, anchor='lm')
    c.line([(tx0 + 330, yy + 18), (tx0 + 370, yy + 18)], PANEL, 11)
    c.line([(tx0 + 330, yy + 18), (tx0 + 370, yy + 18)], TURQ, 6)
    c.text(tx0 + 384, yy + 18, 'Sakbej metro, 7', 28, False, INK, anchor='lm')
    yy += 38
    c.line([(tx0 + 10, yy + 18), (tx0 + 40, yy + 18)], INDIGO, 5)
    c.circle(tx0 + 25, yy + 18, 9, fill=TURQ, outline=INDIGO, w=3)
    c.text(tx0 + 52, yy + 18, 'Ring of Cenotes', 28, False, INK, anchor='lm')
    for i in range(5):                                     # density ramp
        c.rect(tx0 + 330 + i * 18, yy + 4, tx0 + 348 + i * 18, yy + 32, fill=mix(PANEL, INDIGO, 0.12 + 0.78 * i / 4), outline=INK, w=1)
    c.text(tx0 + 434, yy + 18, 'density', 28, False, INK, anchor='lm')
    # land use strip under the map
    ly = my + mh + 16
    c.text(mx, ly, "LAND USE OF THE CAPITAL DISTRICT, 2,600 km²", 28, True, INK)
    ly += 38
    spans = stackbar(c, mx, ly, w - 40, 40, [(v, col) for _, v, col in LAND], INK)
    ly += 54
    colw = (w - 40) / 3
    for i, (nm, v, col) in enumerate(LAND):
        r, cc = divmod(i, 3)
        px, py = mx + cc * colw, ly + r * 38
        c.rect(px, py + 4, px + 24, py + 28, fill=col, outline=INK, w=2)
        c.text(px + 34, py + 16, nm, 28, False, INK, anchor='lm')
        c.text(px + colw - 24, py + 16, fmt(v), 28, True, INK, anchor='rm')


# ------------------------------------------------------------------ panel C
def panel_c(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'AGE AND LIFE', PAL, sub="people of every bak' (400) †")
    c.rect(x + 28, y0 + 24, x + 62, y0 + 52, fill=INDIGO, outline=INK, w=2)
    c.text(x + 74, y0 + 38, 'Men 197  (49.25 %)', 30, True, INK, anchor='lm')
    c.rect(x + w - 28 - 34, y0 + 24, x + w - 28, y0 + 52, fill=RED, outline=INK, w=2)
    c.text(x + w - 74, y0 + 38, 'Women 203  (50.75 %)', 30, True, INK, anchor='rm')
    c.text(x + w / 2, y0 + 38, 'age', 28, False, GREY, anchor='mm')
    pyramid(c, x + 20, y0 + 70, w - 40, 9 * 50, BANDS, MEN, WOMEN, INDIGO, RED, INK, GREY, 400)
    yy = y0 + 70 + 9 * 50 + 14
    c.line([(x + 28, yy), (x + w - 28, yy)], GRID, 2, curve=False)
    yy += 12
    figs = [('Median age', 33, '33', 'years'), ('Life expectancy', 78, '78', 'years, women 81'),
            ('Children', 19, '1.9', 'per woman'), ('Aged 60 and over', 62, '15.5 %', 'of every 400: 62')]
    cw = (w - 56) / 4
    for i, (lab, val, rd, unit) in enumerate(figs):
        fx = x + 28 + i * cw
        c.text(fx, yy, lab, 28, True, GREY)
        numtile(c, fx, yy + 38, val, 56, 100)
        c.text(fx + 74, yy + 50, rd, 52, True, INK)
        c.text(fx + 74, yy + 112, unit, 28, False, GREY)


# ------------------------------------------------------------------ panel D
def panel_d(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'LANGUAGES', PAL, sub="at home, of every bak' †")
    yy = y0 + 26
    bw_, bh_ = w - 56, 110
    # 400 cells = 40 columns x 10 rows, filled column by column
    cells = []
    for nm, v, col in LANGS:
        cells += [col] * v
    assert len(cells) == 400
    cw_, ch_ = bw_ / 40, bh_ / 10
    for i, col in enumerate(cells):
        cx_, cy_ = divmod(i, 10)
        c.rect(x + 28 + cx_ * cw_, yy + cy_ * ch_, x + 28 + (cx_ + 1) * cw_, yy + (cy_ + 1) * ch_, fill=col)
    for i in range(1, 40):
        c.line([(x + 28 + i * cw_, yy), (x + 28 + i * cw_, yy + bh_)], PANEL, 1.5, curve=False)
    for j in range(1, 10):
        c.line([(x + 28, yy + j * ch_), (x + 28 + bw_, yy + j * ch_)], PANEL, 1.5, curve=False)
    c.rect(x + 28, yy, x + 28 + bw_, yy + bh_, outline=INK, w=3)
    yy += bh_ + 24
    for nm, v, col in LANGS:
        c.rect(x + 28, yy + 3, x + 56, yy + 31, fill=col, outline=INK, w=2)
        c.text(x + 72, yy + 17, nm, 30, False, INK, anchor='lm')
        c.text(x + w - 28, yy + 17, f'{v / 4:g} %', 30, True, INK, anchor='rm')
        c.text(x + w - 170, yy + 17, f'{v}', 28, False, GREY, anchor='rm')
        yy += 42
    c.line([(x + 28, yy + 6), (x + w - 28, yy + 6)], GRID, 2, curve=False)
    yy += 22
    c.text(x + 28, yy, 'Speak at any level', 28, True, GREY)
    yy += 44
    cwid = (w - 56) / 3
    for i, (nm, v, pct) in enumerate((('Yucatec', 376, '94 %'), ('Spanish', 244, '61 %'), ("K'iche'", 60, '15 %'))):
        fx = x + 28 + i * cwid
        numtile(c, fx, yy, v, 50, 130)
        c.text(fx + 70, yy + 8, nm, 28, False, GREY)
        c.text(fx + 70, yy + 46, pct, 52, True, INK)
        c.text(fx + 70, yy + 106, f'{v} of 400', 28, False, GREY)


# ------------------------------------------------------------------ panel E
def panel_e(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'HOW PEOPLE MOVE', PAL, sub="of every bak' †")
    cx, cy, ro, ri = x + 210, y0 + 215, 185, 104
    mids = donut(c, cx, cy, ro, ri, [(v, col) for _, v, col, _ in MODES], INK, PANEL)
    rm = (ro + ri) / 2
    for (nm, v, col, ic), a in zip(MODES, mids):
        if ic and v >= 36:
            px, py = cx + rm * math.cos(a), cy + rm * math.sin(a)
            c.rect(px - 26, py - 26, px + 26, py + 26, fill=PANEL, outline=INK, w=2, r=6)
            icon(c, ic, px - 22, py - 22, 44)
    c.text(cx, cy - 16, '0 cars', 38, True, INK, anchor='mm')
    c.text(cx, cy + 24, 'none private', 28, False, GREY, anchor='mm')
    lx = x + 430
    yy = y0 + 14
    for nm, v, col, ic in MODES:
        c.rect(lx, yy + 6, lx + 24, yy + 34, fill=col, outline=INK, w=2)
        if ic:
            icon(c, ic, lx + 34, yy + 2, 36)
        c.text(lx + 80, yy + 20, nm, 28, False, INK, anchor='lm')
        c.text(x + w - 28, yy + 20, f'{v / 4:g} %', 30, True, INK, anchor='rm')
        yy += 50
    c.rect(lx, yy + 6, lx + 24, yy + 34, fill=PANEL, outline=INK, w=2)
    c.text(lx + 80, yy + 20, 'Private car (empty)', 28, False, INK, anchor='lm')
    c.text(x + w - 28, yy + 20, '0 %', 30, True, INK, anchor='rm')
    c.text(lx, yy + 54, 'bicycle, tricycle, bus signs †', 28, False, GREY)
    yy = y0 + 452
    c.line([(x + 28, yy), (x + w - 28, yy)], GRID, 2, curve=False)
    yy += 14
    numtile(c, x + 28, yy, 15600000, 44, 232)
    c.text(x + 100, yy, 'Trips a working day', 28, True, GREY)
    c.text(x + 100, yy + 34, '15,600,000', 56, True, INK)
    c.text(x + 100, yy + 102, '2.6 per person', 28, False, GREY)
    px0 = x + 470
    peaks = [('Dawn 05:00-06:30', 76, '19 %'), ('Heat rush 10:15-11:00', 60, '15 %'), ('After heat 16:00-17:30', 84, '21 %')]
    c.text(px0, yy, 'Daily peaks, of 400', 28, True, GREY)
    for i, (nm, v, pct) in enumerate(peaks):
        py = yy + 40 + i * 50
        c.text(px0, py + 14, nm, 28, False, INK, anchor='lm')
        c.text(x + w - 28, py + 14, pct, 30, True, INK, anchor='rm')
    py = yy + 40 + 3 * 50
    sign(c, 'pic_water', px0, py - 4, 40, 40, INDIGO)
    c.text(px0 + 54, py + 14, 'Water tanker runs', 28, False, INK, anchor='lm')
    c.text(x + w - 28, py + 14, '2,400', 30, True, INK, anchor='rm')
    c.text(x + 28, y0 + h - 84 - 42, 'Metro: 7 lines, 240 km, all on viaducts, no tunnels', 28, False, GREY)


# ------------------------------------------------------------------ panel F
def panel_f(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, "CLIMATE OF THE YEAR 11 EB'", PAL, sub="Haab' months")
    yy = y0 + 18
    lx = x + 28
    sign(c, 'kin', lx, yy, 38, 38, RED)
    c.text(lx + 48, yy + 19, 'mean high °C', 28, False, INK, anchor='lm')
    lx += 260
    sign(c, 'day_03_akbal', lx, yy, 40, 40)
    c.text(lx + 52, yy + 19, 'mean low °C', 28, False, INK, anchor='lm')
    lx += 260
    sign(c, 'day_19_kawak', lx, yy, 40, 40)
    c.rect(lx + 52, yy + 4, lx + 72, yy + 36, fill=TURQ)
    c.text(lx + 82, yy + 19, 'rain mm', 28, False, INK, anchor='lm')
    lx += 215
    c.rect(lx, yy + 4, lx + 26, yy + 36, fill=mix(PANEL, TURQ, 0.3), outline=TURQ, w=2)
    c.text(lx + 36, yy + 19, 'normal rain', 28, False, INK, anchor='lm')
    cy0 = yy + 64
    chh = 360
    ax0, ax1 = x + 80, x + w - 90
    n = len(HAAB)
    cw = (ax1 - ax0) / n
    tmax, rmax = 48, 120
    ay0, ay1 = cy0, cy0 + chh
    # heat-hours window: 0 Wo' to 19 Ch'en (columns 2-9)
    c.rect(ax0 + 1 * cw, ay0, ax0 + 9 * cw, ay1, fill=mix(PANEL, MAIZE, 0.28))
    for t in (0, 10, 20, 30, 40):
        yy_ = ay1 - chh * t / tmax
        c.line([(ax0, yy_), (ax1, yy_)], GRID, 2, curve=False)
        c.text(ax0 - 12, yy_, str(t), 28, False, INK, anchor='rm')
    for r in (0, 40, 80, 120):
        yy_ = ay1 - chh * r / rmax
        c.text(ax1 + 12, yy_, str(r), 28, False, INDIGO, anchor='lm')
    for i in range(n):
        gx = ax0 + i * cw
        nh_ = chh * NORMAL[i] / rmax
        c.rect(gx + cw * 0.08, ay1 - nh_, gx + cw * 0.92, ay1, fill=mix(PANEL, TURQ, 0.3), outline=TURQ, w=2)
        rh_ = chh * RAIN[i] / rmax
        c.rect(gx + cw * 0.28, ay1 - rh_, gx + cw * 0.72, ay1, fill=TURQ)
    c.line([(ax0, ay1), (ax1, ay1)], INK, 3, curve=False)
    for k, (col, shape) in enumerate(((RED, 'c'), (INDIGO, 'd'))):
        ser = [h_[1 + k] for h_ in HAAB]
        pts = [(ax0 + (i + .5) * cw, ay1 - chh * ser[i] / tmax) for i in range(n)]
        c.line(pts, col, 7)
        for px, py in pts:
            if shape == 'c':
                c.circle(px, py, 9, fill=col, outline=INK, w=2)
            else:
                c.poly([(px, py - 11), (px + 11, py), (px, py + 11), (px - 11, py)], fill=col, outline=INK, w=2)
    sx = 46
    for i in range(n):
        sign(c, MONTH_FILE[i], ax0 + i * cw + (cw - sx) / 2, ay1 + 8, sx, sx)
        c.text(ax0 + (i + .5) * cw, ay1 + 8 + sx + 4, str(i + 1) if i < 18 else 'W', 28, True, INK, anchor='ma')
    by = ay1 + 8 + sx + 42
    c.text(ax0, by, "Shaded: heat-hours season, 17 Apr to 23 Sep  ·  W = Wayeb'", 28, False, GREY)
    yy = by + 52
    c.line([(x + 28, yy - 8), (x + w - 28, yy - 8)], GRID, 2, curve=False)
    figs = [('Rain in the year', 507, '507', 'mm (53 %)'), ('Normal rain', 953, '953', 'mm'),
            ('Hottest day', 44, '44', '°C, 23 May'), ('Heat leaf days', 118, '118', 'of 160')]
    cwid = (w - 56) / 4
    for i, (lab, val, rd, unit) in enumerate(figs):
        fx = x + 28 + i * cwid
        c.text(fx, yy, lab, 28, True, GREY)
        numtile(c, fx, yy + 38, val, 50, 112)
        c.text(fx + 66, yy + 44, rd, 56, True, INK)
        c.text(fx + 66, yy + 108, unit, 28, False, GREY)
    yy += 158
    c.text(x + 28, yy, "First soaking rain 1 Jul 2035, five weeks late (2 Manik' 15 Sek)", 28, False, INK)


# ------------------------------------------------------------------ panel G
def panel_g(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'ELEVATION', PAL, sub='coast to the Puuc')
    c.text(x + 28, y0 + 14, "City datum, plaza of T'Hó", 28, True, GREY)
    c.text(x + 28, y0 + 48, '9 m', 72, True, INK)
    numtile(c, x + w - 28 - 70, y0 + 18, 9, 64, 90)
    # north-south profile, coast at the left (north), Puuc at the right (south)
    top, bot = y0 + 138, y0 + 350
    ax0, aw = x + 28, w - 56
    X = lambda km: ax0 + aw * (km + 4) / 134.0
    Yp = lambda m: bot - (bot - top) * m / 160.0
    c.rect(ax0, top - 6, ax0 + aw, bot, fill=mix(PANEL, TURQ, 0.12))
    c.poly([(X(-4), Yp(0)), (X(0), Yp(0)), (X(0), bot), (X(-4), bot)], fill=mix(PANEL, TURQ, 0.55))
    gp = [(0, 0), (3, 3), (35, 9), (65, 16.5), (95, 34), (110, 62), (122, 118), (130, 150)]
    ground = [(X(a_), Yp(b_)) for a_, b_ in gp]
    c.poly(ground + [(X(130), bot), (X(0), bot)], fill=mix(PANEL, (110, 150, 90), 0.55), outline=INK, w=3)
    # tallest towers: 25 storeys, 83 m to the roof plus the low roof screen, about 86 m above the plain (city kit, 1 Nov 2026)
    for km, m in ((20, 90), (23, 93), (26, 80), (29, 87)):
        c.rect(X(km) - 6, Yp(m), X(km) + 6, Yp(9), fill=INDIGO, outline=INK, w=2)
    c.poly([(X(33.5), Yp(9)), (X(34.5), Yp(17)), (X(36.5), Yp(17)), (X(37.5), Yp(9))], fill=JADE, outline=INK, w=2)
    c.rect(X(34.9), Yp(30), X(36.1), Yp(17), fill=JADE, outline=INK, w=2)
    # the profile is drawn above the sea; the tower figure is above the ground (canon: 'about 86 m above the plain')
    c.halo_text(X(32), Yp(132), 'tallest tower', 28, True, INK, PANEL, 'lm', 4)
    c.halo_text(X(32), Yp(106), '86 m above ground', 28, True, INK, PANEL, 'lm', 4)
    c.halo_text(ax0 + aw - 8, Yp(150) - 8, 'Puuc 150 m', 28, True, INK, PANEL, 'rm', 4)
    c.halo_text(ax0 + 6, Yp(0) - 34, 'sea', 28, False, INDIGO, PANEL, 'lm', 4)
    yy = bot + 14
    c.text(x + 28, yy, 'Coast 35 km north of the plaza, Puuc 90 km south', 28, False, INK)
    c.text(x + 28, yy + 38, 'Temple roof 30 m  ·  Tecoh edge about 16.5 m', 28, False, INK)
    yy += 92
    c.line([(x + 28, yy - 12), (x + w - 28, yy - 12)], GRID, 2, curve=False)
    c.text(x + 28, yy, 'THE LENS BELOW THE PLAZA (not to scale)', 28, True, INK)
    yy += 44
    dx0, dw, dh = x + 28, 230, 232
    gy = yy
    c.rect(dx0, gy, dx0 + dw, gy + dh, fill=(206, 196, 170))
    c.rect(dx0, gy, dx0 + dw, gy + 30, fill=mix(PANEL, (110, 150, 90), 0.55))
    wt = gy + 100
    c.rect(dx0, wt, dx0 + dw, gy + 146, fill=(170, 214, 224))
    c.rect(dx0, gy + 146, dx0 + dw, gy + dh, fill=mix(INDIGO, PANEL, 0.35))
    c.line([(dx0, gy + 146), (dx0 + dw, gy + 146)], INK, 3, curve=False)
    c.line([(dx0, wt), (dx0 + dw, wt)], INDIGO, 4, curve=False)
    c.text(dx0 + dw / 2, gy + 15, 'plaza', 28, False, INK, anchor='mm')
    c.text(dx0 + dw / 2 - 22, gy + 62, 'dry rock', 28, False, INK, anchor='mm')
    c.text(dx0 + dw / 2, gy + 125, 'fresh', 28, False, INK, anchor='mm')
    c.text(dx0 + dw / 2, gy + 190, 'salt', 28, False, PANEL, anchor='mm')
    sign(c, 'chen', dx0 + dw - 56, gy + 36, 46, 46, INK)
    rx = dx0 + dw + 24
    rows = [('Depth to water, 2035 low', 820, '820 cm'), ('Water table above sea', 80, '80 cm'),
            ('Fresh lens (mean 56 m)', 32, '32 m')]
    for i, (lab, val, rd) in enumerate(rows):
        ry = yy + i * 78
        c.text(rx, ry, lab, 28, True, GREY)
        numtile(c, rx, ry + 34, val, 34, 38)
        c.text(rx + 60, ry + 34, rd, 40, True, INK)


# ------------------------------------------------------------------ board
def build():
    c = Canvas(BG, 'dejavu')
    title(c)
    r1y, r1h = 214, 920
    r2y, r2h = 1156, 880
    panel_a(c, 40, r1y, 1160, r1h)
    map_b(c, 1220, r1y, 1340, r1h)
    panel_c(c, 2580, r1y, 1220, r1h)
    panel_d(c, 40, r2y, 800, r2h)
    panel_e(c, 860, r2y, 960, r2h)
    panel_f(c, 1840, r2y, 1200, r2h)
    panel_g(c, 3060, r2y, 740, r2h)
    c.text(60, 2088, 'Figures are estimates from the Four Suns canon of the Maya (city atlas); invented terms marked †: '
           'the "of every bak\'" (400) share count, the bicycle, tricycle and bus pictograms.', 28, False, GREY)
    stepped_row(c, H - 22, 22, [RED, TURQ])
    c.save(OUT)
    dst = os.path.join(ROOT, 'renders', 'current', 'maya')
    os.makedirs(dst, exist_ok=True)
    shutil.copy(OUT + '.jpg', os.path.join(dst, 'factboard.jpg'))
    print('saved', OUT)


if __name__ == '__main__':
    build()
