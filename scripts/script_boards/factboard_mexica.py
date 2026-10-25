"""City fact board for Tenochtitlan 2035 (Mexica). Code-drawn, 3840x2160.
Data: canon/mexica/atlas_factboard.md. Signs: canon/mexica/glyphs/. Output: canon/mexica/city_factboard.png/.jpg
Run: python scripts/script_boards/factboard_mexica.py
"""
import math
import os
import shutil
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from factboard_common import Canvas, W, H, K, panel, pyramid, stackbar, donut, climate, mix  # noqa: E402

ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
GL = os.path.join(ROOT, 'canon', 'mexica', 'glyphs')
OUT = os.path.join(ROOT, 'canon', 'mexica', 'city_factboard')

RED, TURQ, CREAM, INK = (139, 46, 34), (38, 160, 150), (239, 229, 207), (27, 26, 24)
OCHRE, JADE, BROWN, STONE, PURPLE = (205, 150, 52), (70, 125, 80), (122, 78, 44), (178, 152, 120), (112, 48, 92)
GREY = (92, 86, 80)
PANEL = (248, 242, 227)
GRID = (214, 202, 176)
PAL = dict(panel=PANEL, ink=INK, head=INK, headtxt=CREAM, headsub=(200, 190, 165))


def g(name):
    return os.path.join(GL, name + '.png')


# ------------------------------------------------------------------ data (canon/mexica/atlas_factboard.md)
DISTRICTS = [  # n, short name, population, km2
    (1, 'The Island', 2100000, 85), (2, 'Tlatelolco', 700000, 25), (3, 'Tlacopan', 2400000, 120),
    (4, 'Azcapotzalco', 3200000, 190), (5, 'Tepeyacac', 5200000, 255), (6, 'Cuauhtitlan', 3500000, 360),
    (7, 'Chapoltepec', 1500000, 140), (8, 'Coyohuacan', 2600000, 150), (9, 'Iztapalapa', 3800000, 180),
    (10, 'Xochimilco', 1600000, 180), (11, 'Tetzcoco', 2400000, 210), (12, 'Tlalpan', 1000000, 105)]
assert sum(d[2] for d in DISTRICTS) == 30000000 and sum(d[3] for d in DISTRICTS) == 2000

BANDS = ['0-9', '10-19', '20-29', '30-39', '40-49', '50-59', '60-69', '70-79', '80+']
MEN = [22, 24, 32, 33, 27, 23, 19, 12, 4]
WOMEN = [20, 22, 32, 33, 29, 25, 21, 14, 8]
assert sum(MEN) == 196 and sum(WOMEN) == 204

LANGS = [  # name, of 400, colour
    ('Nahuatl', 268, RED), ('Otomi and Mazahua', 24, TURQ), ('Chinese', 22, OCHRE),
    ('Mixtec, Zapotec, Oaxacan', 20, JADE), ('Purepecha', 14, PURPLE), ('Totonac, Huastec, Gulf', 10, BROWN),
    ('Maya languages', 10, (52, 84, 140)), ('Quechua and Aymara', 8, STONE), ('Tagalog and Malay', 6, (200, 110, 100)),
    ('English', 6, (44, 96, 100)), ('Others', 12, (150, 146, 138))]
assert sum(v for _, v, _ in LANGS) == 400

MODES = [  # name, of 400, colour, icon
    ('Walking', 120, BROWN, 'way_footprints'), ('Rail', 104, RED, 'mode_rail'), ('Bicycle, cargo trike', 64, JADE, 'mode_bicycle'),
    ('Water-bus', 52, TURQ, 'mode_waterbus'), ('Hired trike, water-taxi', 24, PURPLE, None),
    ('Cable car', 20, OCHRE, 'mode_cable'), ('Ferries, inclines', 16, STONE, None)]
assert sum(v for _, v, _, _ in MODES) == 400

VEIN = [  # start-month initial, high, low, rain
    ('O', 23, 10, 30), ('N', 22, 9, 9), ('N', 22, 8, 4), ('D', 22, 7, 5), ('J', 22, 7, 5), ('J', 23, 8, 5),
    ('F', 25, 9, 6), ('M', 26, 10, 8), ('M', 27, 11, 17), ('A', 27, 12, 26), ('M', 27, 13, 36), ('M', 26, 13, 87),
    ('J', 25, 13, 102), ('J', 24, 13, 114), ('J', 24, 13, 112), ('A', 24, 13, 108), ('S', 23, 13, 94),
    ('S', 23, 12, 59), ('O', 23, 11, 12)]
RAIN_TOTAL = sum(v[3] for v in VEIN)           # 839 (the atlas text says 837; see report)
RAIN_WET = sum(v[3] for v in VEIN[11:18])      # veintenas 12-18 = 676


# ------------------------------------------------------------------ in-world numerals (additive vigesimal)
UNITS = [('fp', 3200000), ('fl', 160000), ('po', 8000), ('fe', 400), ('fg', 20), ('do', 1)]
_CACHE = {}


def compound(kind, px):
    """flag-pouch / feather-pouch (INVENTED compound signs): a pouch with a small flag or plume on its tie."""
    key = (kind, px)
    if key in _CACHE:
        return _CACHE[key]
    def trim(p):
        im = Image.open(p).convert('RGBA')
        return im.crop(im.getchannel('A').point(lambda a: 255 if a > 20 else 0).getbbox())
    pouch = trim(g('num_8000_pouch'))
    small = trim(g('num_20_flag' if kind == 'fl' else 'num_400_feather'))
    ph = px
    pw = int(pouch.width * ph / pouch.height)
    pouch = pouch.resize((pw, ph), Image.LANCZOS)
    sh = int(ph * 0.62)
    small = small.resize((max(1, int(small.width * sh / small.height)), sh), Image.LANCZOS)
    canvas = Image.new('RGBA', (pw + small.width // 2, ph), (0, 0, 0, 0))
    canvas.paste(pouch, (0, 0), pouch)
    canvas.paste(small, (pw - small.width // 2, 0), small)
    _CACHE[key] = canvas
    return canvas


def decompose(v):
    out = []
    for k, u in UNITS:
        n, v = divmod(v, u)
        if n:
            out.append((k, n))
    return out


def numeral_size(groups, s):
    wd, ht = 0, 0
    for k, n in groups:
        cols = min(n, 5)
        cw = s * (0.62 if k == 'do' else (1.02 if k in ('fp', 'fl') else 0.8))
        wd += cols * cw + s * 0.45
        ht = max(ht, math.ceil(n / 5) * s * 1.06)
    return wd - s * 0.45, ht


def nahua(c, x, y, value, s):
    """Draw value in glyphs, largest first, rows of five. Returns (w, h)."""
    groups = decompose(value)
    xx = x
    for k, n in groups:
        cw = s * (0.62 if k == 'do' else (1.02 if k in ('fp', 'fl') else 0.8))
        for i in range(n):
            r, col = divmod(i, 5)
            gx, gy = xx + col * cw, y + r * s * 1.06
            if k == 'do':
                c.put(g('num_1_dot'), gx + cw * 0.12, gy + s * 0.18, cw * 0.76, s * 0.7)
            elif k in ('fp', 'fl'):
                im = compound(k, c.s(s * 0.98))
                c.paste_img(im, gx + (cw - im.width / K) / 2, gy + (s * 1.0 - im.height / K) / 2)
            else:
                c.put(g({'po': 'num_8000_pouch', 'fe': 'num_400_feather', 'fg': 'num_20_flag'}[k]), gx, gy, cw * 0.96, s * 1.0)
        xx += min(n, 5) * cw + s * 0.45
    return numeral_size(groups, s)


def fmt(n):
    return f'{n:,}'


# ------------------------------------------------------------------ title strip
def fret_strip(c, y, h, band):
    src = Image.open(os.path.join(ROOT, 'canon', 'mexica', 'ornament_ref.png')).convert('RGB')
    sw, sh = src.size
    box = {'fret': (0, int(40 / 1080 * sh), sw, int(270 / 1080 * sh)),
           'eye': (0, int(716 / 1080 * sh), sw, int(790 / 1080 * sh))}[band]
    strip = src.crop(box)
    hh = c.s(h)
    ww = int(strip.width * hh / strip.height)
    strip = strip.resize((ww, hh), Image.LANCZOS)
    x = 0
    while x < W * K:
        c.im.paste(strip, (x, c.s(y)))
        x += ww


def title(c):
    fret_strip(c, 0, 46, 'fret')
    c.put(g('place_tenochtitlan'), 56, 62, 130, 130)
    c.text(214, 104, 'TENOCHTITLAN', 96, True, INK, anchor='lm')
    c.text(218, 168, 'City fact board, 2035 (year 10 Acatl)  ·  capital of the Mexica Federation  ·  Cemanahuac', 34, False, GREY, anchor='lm')
    # key to the numerals
    kx, ky = 1960, 52
    c.text(kx, ky + 8, 'NUMERALS (vigesimal, no zero)', 28, True, GREY)
    items = [('do', '1'), ('fg', '20'), ('fe', '400'), ('po', '8,000'), ('fl', '160,000 †'), ('fp', '3,200,000 †')]
    xx = kx
    for k, lab in items:
        if k == 'do':
            c.put(g('num_1_dot'), xx, ky + 48, 40, 48)
            w0 = 48
        elif k in ('fl', 'fp'):
            im = compound(k, c.s(70))
            c.paste_img(im, xx, ky + 40)
            w0 = im.width / K + 10
        else:
            c.put(g({'po': 'num_8000_pouch', 'fe': 'num_400_feather', 'fg': 'num_20_flag'}[k]), xx, ky + 40, 52, 70)
            w0 = 62
        c.text(xx + w0, ky + 76, lab, 30, True, INK, anchor='lm')
        xx += w0 + c.tw(lab, 30, True) + 34
    c.text(kx, ky + 116, 'Shares are counted "of every 400" †  ·  Arabic digits below each block are the reader line', 28, False, GREY)


# ------------------------------------------------------------------ panel A: people, area, density
def panel_a(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'PEOPLE AND LAND', PAL)
    rows = [  # label, value, reader, unit
        ('Population, capital district', 30000000, '30,000,000', ''),
        ('Capital district area', 5200, '5,200', 'km²'),
        ('Built-up area', 2000, '2,000', 'km²'),
        ('Density, built-up land', 15000, '15,000', 'per km²'),
        ('Density, whole district', 5770, '5,770', 'per km²'),
        ('Calpolli (neighbourhoods)', 3000, '3,000', '')]
    s = 34
    yy = y0 + 24
    avail = y + h - 24 - yy
    heights = [max(numeral_size(decompose(r[1]), s)[1], 100) for r in rows]
    gap = (avail - sum(heights)) / (len(rows) - 1)
    for i, ((label, val, reader, unit), hh) in enumerate(zip(rows, heights)):
        nahua(c, x + 28, yy + (hh - numeral_size(decompose(val), s)[1]) / 2, val, s)
        c.text(x + 600, yy + 2, label, 28, True, GREY)
        c.text(x + 600, yy + 36, reader, 56, True, INK)
        if unit:
            c.text(x + 600 + c.tw(reader, 56, True) + 12, yy + 76, unit, 28, False, GREY)
        yy += hh + gap
        if i < len(rows) - 1:
            c.line([(x + 28, yy - gap / 2), (x + w - 28, yy - gap / 2)], GRID, 2, curve=False)


# ------------------------------------------------------------------ panel B: district map
def lake_masks(u2p, size):
    """Return (water, fresh, land_blob_island, land_blob_tlat, basin) as bool arrays at raster size."""
    def poly(pts):
        im = Image.new('L', size, 0)
        ImageDraw.Draw(im).polygon([u2p(*p) for p in pts], fill=255)
        return np.array(im) > 0
    texc = poly([(400, 300), (480, 230), (620, 205), (760, 230), (850, 320), (870, 440), (830, 560), (740, 610),
                 (640, 600), (560, 570), (470, 525), (405, 450)])
    fresh = poly([(380, 690), (500, 665), (650, 675), (740, 715), (680, 775), (520, 790), (410, 760)])
    def blob(cx, cy, rx, ry):
        im = Image.new('L', size, 0)
        x0, y0 = u2p(cx - rx, cy - ry)
        x1, y1 = u2p(cx + rx, cy + ry)
        ImageDraw.Draw(im).ellipse([x0, y0, x1, y1], fill=255)
        return np.array(im) > 0
    isl = blob(470, 395, 92, 70)
    tl = blob(470, 313, 36, 30)
    th = np.linspace(0, 2 * math.pi, 240)
    rr = 1 + 0.045 * np.sin(3 * th + 1) + 0.03 * np.sin(7 * th)
    basin = poly([(495 + 465 * r * math.cos(t), 430 + 400 * r * math.sin(t)) for t, r in zip(th, rr)])
    return texc, fresh, isl, tl, basin


def map_b(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'THE TWELVE DISTRICTS', PAL, sub='map not to scale')
    mx, my, mw, mh = x + 20, y0 + 14, 960, h - 84 - 28
    sc = min(mw / 1000.0, mh / 860.0)
    mw, mh = int(1000 * sc), int(860 * sc)
    RW, RH = mw * K, mh * K
    u2p = lambda ux, uy: (ux * sc * K, uy * sc * K)
    texc, fresh, isl, tl, basin = lake_masks(u2p, (RW, RH))
    seeds = {3: (290, 395), 4: (300, 255), 5: (540, 185), 6: (380, 70), 7: (265, 500), 8: (390, 595), 9: (585, 645),
             10: (470, 740), 11: (905, 420), 12: (240, 700)}
    ys, xs = np.mgrid[0:RH, 0:RW]
    ux, uy = xs / (sc * K), ys / (sc * K)
    best = np.full((RH, RW), 1e18)
    lab = np.zeros((RH, RW), dtype=np.int16)
    for n, (sx, sy) in seeds.items():
        d = (ux - sx) ** 2 + (uy - sy) ** 2
        m = d < best
        best[m] = d[m]
        lab[m] = n
    lab[tl] = 2
    lab[isl & ~tl] = 1
    water = (texc | fresh) & ~isl & ~tl
    tint = {1: RED, 2: OCHRE, 3: JADE, 4: STONE, 5: OCHRE, 6: JADE, 7: PURPLE, 8: STONE, 9: OCHRE, 10: JADE, 11: RED, 12: OCHRE}
    img = np.zeros((RH, RW, 3), dtype=np.uint8)
    mount = (193, 176, 146)
    img[:] = mount
    for n, col in tint.items():
        img[(lab == n) & basin] = mix(CREAM, col, 0.38)
    # borders between districts
    bd = np.zeros((RH, RW), bool)
    bd[:, 1:] |= lab[:, 1:] != lab[:, :-1]
    bd[1:, :] |= lab[1:, :] != lab[:-1, :]
    bd = np.array(Image.fromarray((bd * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5))) > 0
    img[bd & basin & ~water] = CREAM
    # water
    img[texc & ~isl & ~tl] = (150, 205, 200)
    img[fresh] = (172, 220, 208)
    # basin rim line
    edge = basin ^ (np.array(Image.fromarray((basin * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(7))) > 0)
    img[edge] = INK
    mp = Image.fromarray(img, 'RGB')
    # chinampa strips in the fresh lake
    dd = ImageDraw.Draw(mp)
    for i in range(14):
        for j in range(4):
            ux0 = 440 + i * 24 + (j % 2) * 10
            uy0 = 690 + j * 22
            px, py = u2p(ux0, uy0)
            q = u2p(ux0 + 18, uy0 + 9)
            cx, cy = (px + q[0]) / 2, (py + q[1]) / 2
            if fresh[int(min(RH - 1, cy)), int(min(RW - 1, cx))] and fresh[int(min(RH - 1, q[1])), int(min(RW - 1, q[0]))]:
                dd.rectangle([px, py, q[0], q[1]], fill=mix((70, 125, 80), CREAM, 0.15))
    c.im.paste(mp, (c.s(mx), c.s(my)))
    P = lambda ux, uy: (mx + ux * sc, my + uy * sc)
    # mountain chevrons on the rim
    for i in range(46):
        t = i / 46 * 2 * math.pi
        r = 1 + 0.045 * math.sin(3 * t + 1) + 0.03 * math.sin(7 * t)
        px, py = P(495 + 492 * r * math.cos(t), 430 + 428 * r * math.sin(t))
        if mx + 14 < px < mx + mw - 14 and my + 14 < py < my + mh - 14:
            c.poly([(px - 14, py + 10), (px, py - 12), (px + 14, py + 10)], fill=(150, 130, 100), outline=INK, w=2)
    # dike and causeways (stone strips)
    def cause(pts, wd=12):
        pp = [P(*p) for p in pts]
        c.line(pp, INK, wd + 6)
        c.line(pp, (214, 196, 160), wd)
    cause([(398, 395), (325, 395)])
    cause([(470, 283), (500, 230), (520, 195)])
    cause([(520, 448), (550, 540), (590, 640)])
    cause([(552, 395), (626, 395), (760, 385), (835, 400)])
    dike = [P(*p) for p in [(642, 215), (632, 330), (626, 450), (634, 560), (652, 602)]]
    c.line(dike, INK, 22)
    c.line(dike, (118, 108, 98), 12)
    for t in (0.12, 0.3, 0.52, 0.72, 0.9):
        i = min(len(dike) - 2, int(t * (len(dike) - 1)))
        c.circle(dike[i][0], dike[i][1], 12, fill=OCHRE, outline=INK, w=2)       # locks
    # sacred zone: Templo Mayor
    px, py = P(470, 392)
    c.circle(px, py, 40, fill=CREAM, outline=OCHRE, w=6)
    c.put(g('place_templomayor'), px - 31, py - 33, 62, 66)
    # labels
    names = {1: (440, 486), 2: (368, 292), 3: (240, 348), 4: (250, 205), 5: (610, 150), 6: (400, 95), 7: (225, 500),
             8: (385, 590), 9: (710, 640), 10: (320, 765), 11: (895, 520), 12: (205, 660)}
    for n, nm, pop, km in DISTRICTS:
        ux_, uy_ = names[n]
        px, py = P(ux_, uy_)
        lab1 = nm
        c.halo_text(px, py, lab1, 28, True, INK, mix(CREAM, tint[n], 0.15), 'mm', 4)
        c.halo_text(px, py + 30, f'{pop / 1e6:.1f} M', 28, False, INK, mix(CREAM, tint[n], 0.15), 'mm', 4)
        # number in dots (district number, vigesimal) above the name
    # dike label
    dx, dy = P(700, 470)
    c.halo_text(dx, dy, 'Dike and locks', 28, True, INK, (150, 205, 200), 'mm', 4)
    lx, ly = P(750, 300)
    c.halo_text(lx, ly, 'Lake Texcoco (salt)', 28, False, INK, (150, 205, 200), 'mm', 4)
    c.halo_text(*P(600, 745), 'Chinampa lakes', 28, False, INK, (172, 220, 208), 'mm', 4)
    # right strip: land use + key
    rx = x + 20 + mw + 20
    rw = x + w - 24 - rx
    yy = y0 + 22
    c.text(rx, yy, 'LAND USE, 5,200 km²', 28, True, INK)
    yy += 44
    use = [('Built-up city', 2000, RED), ('Forest, protected hills', 1400, JADE), ('Open lake', 1050, TURQ),
           ('Chinampa belt', 420, OCHRE), ('Milpa, maguey fields', 280, STONE), ('Dike, salt, spirulina', 50, INK)]
    assert sum(v for _, v, _ in use) == 5200
    stackbar(c, rx, yy, rw, 50, [(v, col) for _, v, col in use], INK)
    yy += 74
    for nm, v, col in use:
        c.rect(rx, yy + 4, rx + 26, yy + 30, fill=col, outline=INK, w=2)
        c.text(rx + 40, yy + 17, nm, 28, False, INK, anchor='lm')
        c.text(rx + rw, yy + 17, fmt(v), 28, True, INK, anchor='rm')
        yy += 46
    yy += 20
    c.line([(rx, yy), (rx + rw, yy)], GRID, 2, curve=False)
    yy += 26
    c.text(rx, yy, 'KEY', 28, True, INK)
    yy += 46
    c.line([(rx, yy + 12), (rx + 60, yy + 12)], INK, 18)
    c.line([(rx, yy + 12), (rx + 60, yy + 12)], (214, 196, 160), 10)
    c.text(rx + 80, yy + 12, 'Causeway', 28, False, INK, anchor='lm')
    yy += 46
    c.line([(rx, yy + 12), (rx + 60, yy + 12)], INK, 22)
    c.line([(rx, yy + 12), (rx + 60, yy + 12)], (118, 108, 98), 12)
    c.circle(rx + 30, yy + 12, 10, fill=OCHRE, outline=INK, w=2)
    c.text(rx + 80, yy + 12, 'Dike with locks', 28, False, INK, anchor='lm')
    yy += 46
    c.circle(rx + 30, yy + 14, 20, fill=CREAM, outline=OCHRE, w=5)
    c.put(g('place_templomayor'), rx + 17, yy + 2, 26, 26)
    c.text(rx + 80, yy + 14, 'Sacred zone', 28, False, INK, anchor='lm')
    yy += 46
    c.poly([(rx + 4, yy + 26), (rx + 30, yy + 2), (rx + 56, yy + 26)], fill=(150, 130, 100), outline=INK, w=2)
    c.text(rx + 80, yy + 14, 'Mountain rim', 28, False, INK, anchor='lm')
    yy += 56
    c.text(rx, yy, 'North is up. 12 districts add up', 28, False, GREY)
    c.text(rx, yy + 34, 'to 30,000,000 people and', 28, False, GREY)
    c.text(rx, yy + 68, '2,000 km² built-up.', 28, False, GREY)


# ------------------------------------------------------------------ panel C: age pyramid
def panel_c(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'AGE AND LIFE', PAL, sub='people of every 400 †')
    c.rect(x + 28, y0 + 24, x + 62, y0 + 52, fill=TURQ, outline=INK, w=2)
    c.text(x + 74, y0 + 38, 'Men 196  (49 %)', 30, True, INK, anchor='lm')
    c.rect(x + w - 28 - 34, y0 + 24, x + w - 28, y0 + 52, fill=RED, outline=INK, w=2)
    c.text(x + w - 74, y0 + 38, 'Women 204  (51 %)', 30, True, INK, anchor='rm')
    c.text(x + w / 2, y0 + 38, 'age', 28, False, GREY, anchor='mm')
    pyramid(c, x + 20, y0 + 70, w - 40, 9 * 52, BANDS, MEN, WOMEN, TURQ, RED, INK, GREY, 400)
    yy = y0 + 70 + 9 * 52 + 22
    c.line([(x + 28, yy), (x + w - 28, yy)], GRID, 2, curve=False)
    yy += 14
    cw = (w - 56) / 3
    figs = [('Median age', 37, '37', 'years'), ('Life expectancy', 80, '80', 'years'),
            ('Children per 20 women', 32, '32', 'rate 1.6')]
    for i, (lab, val, rd, unit) in enumerate(figs):
        fx = x + 28 + i * cw
        c.text(fx, yy, lab, 28, True, GREY)
        c.text(fx, yy + 38, rd, 60, True, INK)
        c.text(fx, yy + 108, unit, 28, False, GREY)
        nahua(c, fx + 112, yy + 44, val, 30)


# ------------------------------------------------------------------ panel D: languages
def panel_d(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'LANGUAGES AT HOME', PAL, sub='of every 400 †')
    yy = y0 + 28
    stackbar(c, x + 28, yy, w - 56, 64, [(v, col) for _, v, col in LANGS], INK, cells=None)
    yy += 94
    for nm, v, col in LANGS:
        c.rect(x + 28, yy + 3, x + 56, yy + 31, fill=col, outline=INK, w=2)
        c.text(x + 72, yy + 17, nm, 30, False, INK, anchor='lm')
        pct = v / 4
        c.text(x + w - 28, yy + 17, (f'{pct:g} %'), 30, True, INK, anchor='rm')
        c.text(x + w - 150, yy + 17, f'{v}', 28, False, GREY, anchor='rm')
        yy += 48
    c.line([(x + 28, yy + 4), (x + w - 28, yy + 4)], GRID, 2, curve=False)
    yy += 26
    c.text(x + 28, yy, 'Speak Nahuatl', 28, True, GREY)
    c.text(x + w - 28, yy - 8, '97 %', 56, True, INK, anchor='ra')
    yy += 66
    c.text(x + 28, yy, 'Read the Chinese second line', 28, True, GREY)
    c.text(x + w - 28, yy - 8, '25 %', 56, True, INK, anchor='ra')


# ------------------------------------------------------------------ panel E: transport
def panel_e(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'HOW PEOPLE MOVE', PAL, sub='trips, of every 400 †')
    cx, cy, ro, ri = x + 240, y0 + 280, 200, 112
    mids = donut(c, cx, cy, ro, ri, [(v, col) for _, v, col, _ in MODES], INK, PANEL)
    rm = (ro + ri) / 2
    for (nm, v, col, icon), a in zip(MODES, mids):
        if icon and v >= 40:
            px, py = cx + rm * math.cos(a), cy + rm * math.sin(a)
            c.circle(px, py, 33, fill=CREAM, outline=INK, w=2)
            c.put(g(icon), px - 22, py - 22, 44, 44)
    c.text(cx, cy - 14, '0 cars', 36, True, INK, anchor='mm')
    c.text(cx, cy + 24, 'no private', 28, False, GREY, anchor='mm')
    lx = x + 470
    yy = y0 + 40
    for nm, v, col, icon in MODES:
        c.rect(lx, yy + 6, lx + 24, yy + 34, fill=col, outline=INK, w=2)
        if icon:
            c.put(g(icon), lx + 36, yy, 42, 42)
        c.text(lx + 90, yy + 20, nm, 28, False, INK, anchor='lm')
        c.text(x + w - 28, yy + 20, f'{v / 4:g} %', 30, True, INK, anchor='rm')
        yy += 56
    yy = y0 + 500
    c.line([(x + 28, yy), (x + w - 28, yy)], GRID, 2, curve=False)
    yy += 18
    c.text(x + 28, yy, 'Trips per day', 28, True, GREY)
    c.text(x + 28, yy + 30, '57,000,000', 60, True, INK)
    c.text(x + 420, yy + 70, '1.9 per person', 28, False, GREY)
    yy += 130
    c.text(x + 28, yy, 'Freight carried by water', 28, True, GREY)
    c.text(x + 28, yy + 30, '70 %', 60, True, INK)
    c.put(g('mode_waterbus'), x + 220, yy + 36, 64, 64)
    c.text(x + 300, yy + 70, 'of tonnes: barges, no trucks', 28, False, GREY)


# ------------------------------------------------------------------ panel F: climate
def panel_f(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'CLIMATE, YEAR 10 ACATL', PAL)
    yy = y0 + 22
    # legend
    lx = x + 28
    c.circle(lx + 14, yy + 18, 9, fill=OCHRE, outline=INK, w=2)
    c.line([(lx, yy + 18), (lx + 28, yy + 18)], OCHRE, 6)
    c.text(lx + 40, yy + 18, 'daily high °C', 28, False, INK, anchor='lm')
    lx += 270
    c.poly([(lx + 14, yy + 7), (lx + 25, yy + 18), (lx + 14, yy + 29), (lx + 3, yy + 18)], fill=PURPLE, outline=INK, w=2)
    c.text(lx + 40, yy + 18, 'night low °C', 28, False, INK, anchor='lm')
    lx += 250
    c.rect(lx, yy + 4, lx + 22, yy + 34, fill=TURQ)
    c.put(g('day19_quiahuitl'), lx + 28, yy - 2, 44, 44)
    c.text(lx + 80, yy + 18, 'rain mm', 28, False, INK, anchor='lm')
    cy0 = yy + 70
    labels = [v[0] for v in VEIN]
    ax0, ax1, cw = climate(c, x + 14, cy0, w - 28, 370, labels, [v[1] for v in VEIN], [v[2] for v in VEIN],
                           [v[3] for v in VEIN], 30, 120, [0, 10, 20, 30], [0, 40, 80, 120], OCHRE, PURPLE, TURQ,
                           INK, GREY, GRID, shade=(11, 17), shade_col=mix(PANEL, TURQ, 0.14))
    by = cy0 + 370
    c.text(ax0 + 0.5 * cw, by + 50, '18 veintenas + 5 nemontemi; letter = start month; shaded = rains', 28, False, GREY, anchor='la')
    yy = by + 110
    c.line([(x + 28, yy), (x + w - 28, yy)], GRID, 2, curve=False)
    yy += 14
    cwid = (w - 56) / 3
    xs = [0, 420, 720]
    stats = [('Rain in the year', f'{RAIN_TOTAL}', 'mm'), ('Hottest veintena', '27', '°C, Apr-May'),
             ('Rain in the wet season', f'{round(100 * RAIN_WET / RAIN_TOTAL)}', '% May-Oct')]
    for i, (lab, val, unit) in enumerate(stats):
        sx = x + 28 + xs[i]
        c.text(sx, yy, lab, 28, True, GREY)
        c.text(sx, yy + 34, val, 60, True, INK)
        c.text(sx + c.tw(val, 60, True) + 10, yy + 74, unit, 28, False, GREY)
    # in-world rain total
    nahua(c, x + 28 + c.tw(str(RAIN_TOTAL), 60, True) + 110, yy + 34, RAIN_TOTAL, 26)


# ------------------------------------------------------------------ panel G: elevation
def panel_g(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'ELEVATION', PAL, sub='west to east')
    # headline datum
    c.text(x + 28, y0 + 22, 'City datum, Templo Mayor plaza', 28, True, GREY)
    c.text(x + 28, y0 + 52, '2,240 m', 72, True, INK)
    nahua(c, x + 330, y0 + 56, 2240, 30)
    # silhouette
    top, bot = y0 + 225, y0 + 415
    lo, hi = 2000, 5800
    ypx = lambda m: bot - (bot - top) * (m - lo) / (hi - lo)
    pts = [(0, 2300), (0.05, 2600), (0.11, 3930), (0.19, 2800), (0.30, 2300), (0.40, 2300), (0.45, 2460), (0.50, 2300),
           (0.64, 2300), (0.72, 2500), (0.82, 5230), (0.89, 4100), (0.95, 5426), (1.0, 3000)]
    ax0, aw = x + 28, w - 56
    poly = [(ax0 + aw * u, ypx(m)) for u, m in pts] + [(ax0 + aw, bot), (ax0, bot)]
    c.poly(poly, fill=mix(CREAM, STONE, 0.7), outline=INK, w=3)
    # lake
    c.rect(ax0 + aw * 0.52, ypx(2300) - 3, ax0 + aw * 0.64, ypx(2300) + 5, fill=(150, 205, 200))
    for u, m, lab, dx in ((0.11, 3930, 'Ajusco 3,930', 0), (0.82, 5230, 'Iztaccihuatl 5,230', -20), (0.95, 5426, 'Popocatepetl 5,426', 0)):
        px = ax0 + aw * u
        c.circle(px, ypx(m), 7, fill=RED, outline=INK, w=2)
    c.halo_text(ax0 + aw * 0.11, ypx(3930) - 62, 'Ajusco', 28, True, INK, PANEL, 'ma', 4)
    c.halo_text(ax0 + aw * 0.11, ypx(3930) - 30, '3,930 m', 28, False, GREY, PANEL, 'ma', 4)
    c.halo_text(ax0 + aw * 0.82 - 16, ypx(5230) + 4, 'Iztaccihuatl', 28, True, INK, PANEL, 'ra', 4)
    c.halo_text(ax0 + aw * 0.82 - 16, ypx(5230) + 36, '5,230 m', 28, False, GREY, PANEL, 'ra', 4)
    c.halo_text(ax0 + aw, ypx(5426) - 62, 'Popocatepetl', 28, True, INK, PANEL, 'ra', 4)
    c.halo_text(ax0 + aw, ypx(5426) - 30, '5,426 m', 28, False, GREY, PANEL, 'ra', 4)
    # level ladder
    ly0 = bot + 40
    c.text(x + 28, ly0 - 8, 'Water levels, metres (stretched)', 28, True, GREY, anchor='la')
    levels = [('Dike crest', 2242, RED), ('City datum', 2240, INK), ('Chalco lake', 2239, JADE), ('City canals', 2238, TURQ),
              ('Lake Texcoco', 2236, (60, 130, 160))]
    ppm = 40
    base = ly0 + 54
    for nm, m, col in levels:
        yy = base + (2242 - m) * ppm
        c.line([(x + 28, yy), (x + 300, yy)], col, 8, curve=False)
        c.text(x + 316, yy, f'{m:,}  {nm}', 28, False, INK, anchor='lm')


# ------------------------------------------------------------------ board
def build():
    c = Canvas(CREAM, 'arial')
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
    c.text(60, 2088, 'Figures are canon estimates (see docs/canon/mexica.md and canon/mexica/atlas_factboard.md); invented terms marked †: '
           'flag-pouch and feather-pouch signs, the "of every 400" share count, the veintena climate year.', 28, False, GREY)
    fret_strip(c, H - 30, 30, 'eye')
    c.save(OUT)
    dst = os.path.join(ROOT, 'renders', 'current', 'mexica')
    os.makedirs(dst, exist_ok=True)
    shutil.copy(OUT + '.jpg', os.path.join(dst, 'factboard.jpg'))
    print('saved', OUT)


if __name__ == '__main__':
    build()
