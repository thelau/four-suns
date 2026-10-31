"""Moon-calendar plate for Tawantinsuyu (Inca world): the twelve moons, counted from the June solstice and corrected at
both solstices, with festivals and state days, farm and herd work, the sky at the ushnu and rain by moon.
Code-drawn, 3840x2160 (text allowed: this is code, not a render). In-world numerals are knots; Gregorian months appear
only on the small reader-key row (timeline ruling 9).

Data: docs/canon/inca.md (calendar, seasons, rural, defence, geopolitics summit calendar), canon/inca/atlas_ch5-7.md
(seasons), canon/inca/atlas_factboard.md (moon names after Guaman Poma, rain by moon), canon/inca/factbook.md
(national days), canon/inca/leftovers.md (Aya Marcay, herd work), canon/inca/religion_governance.md (Qhapaq Raymi).
Output: renders/current/inca/calendar.jpg (q92)
Run: <venv>/bin/python scripts/script_boards/calendar_inca.py
"""
import math
import os
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from factboard_common import Canvas, W, H, K, mix  # noqa: E402
import inca as I  # noqa: E402

ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
GL = os.path.join(ROOT, 'canon', 'inca', 'glyphs')
OUT = os.path.join(ROOT, 'renders', 'current', 'inca', 'calendar.jpg')

P = I.P
RED, WINE, OCHRE, TAN, INK = P['red'], P['wine'], P['ochre'], P['tan'], P['black']
CREAM, NAVY, GREEN, PURPLE, BROWN = P['cream'], P['navy'], P['green'], P['purple'], P['brown']
BG = (234, 224, 200)
PANEL = (244, 238, 221)
GREY = (92, 88, 82)
LGREY = (150, 144, 134)
GRID = (210, 198, 170)
DRY = mix(PANEL, OCHRE, 0.24)
WET = mix(PANEL, (70, 110, 170), 0.30)
TURN = PANEL
STONE = (150, 140, 124)

# ------------------------------------------------------------------ the year, from Inti Raymi (canon: Inti Raymi opens the year)
# moon name (atlas_factboard table, Guaman Poma), reader month, season, rain mm (fact board)
MOONS = [
    ('Inti Raymi', 'June', 'dry', 4),
    ('Chakra Qunakuy', 'July', 'dry', 4),
    ('Chakra Yapuy', 'August', 'dry', 8),
    ('Quya Raymi (Situwa)', 'September', 'dry', 22),
    ('Uma Raymi', 'October', 'turn', 45),
    ("Aya Marq'ay", 'November', 'wet', 75),
    ('Qhapaq Raymi', 'December', 'wet', 115),
    ('Kamay', 'January', 'wet', 160),
    ('Hatun Puquy', 'February', 'wet', 135),
    ('Pacha Puquy', 'March', 'wet', 110),
    ('Ayriwa', 'April', 'turn', 45),
    ('Aymuray', 'May', 'dry', 10),
]
assert sum(m[3] for m in MOONS) == 733
FROST = {0, 1, 2}          # mean lows of 1-2 degrees C, June to August (fact board)

# festivals and state days: (kind, title, text); kind 'f' = festival or rite, 's' = state day
FEST = {
    0: [('f', "Qoyllur Rit'i", 'pilgrims at the glacier under Apu Ausangate'),
        ('f', 'Inti Raymi', 'the year opens: the Sapa Inca pours chicha into the ushnu at dawn')],
    2: [('f', "Pachamama's moon", 'offerings to the earth'),
        ('s', 'Amazon Gathering', 'at Quillabamba; the Putuqsi consent audit')],
    3: [('f', 'Situa', 'city clean-up and public-health day, white-and-red cords')],
    4: [('f', 'Uma Raymi', 'prayers for rain as the first storms come')],
    5: [('f', 'Aya Marcay', "moon of the dead; veterans' day by the ushnu")],
    6: [('f', 'Qhapaq Raymi', "the youths' coming of age"),
        ('s', 'Council day', 'treaty signings')],
    8: [('f', 'Pukllay', 'the rain play at the full moon: water and petals')],
    10: [('s', 'Compact Assembly', 'the Pacific Compact meets at Rimaq')],
    11: [('f', 'Aymoray', 'harvest carried to the storehouses with song'),
         ('s', 'Allotment table', 'approved by the Council')],
}
CHUSAQ = ('s', 'Chusaq Plaza', 'the day Atahualpa did not come down: cleaned plazas, an unattended seat')

FARM = {
    0: 'Fields rest; the coldest frosts of the year',
    1: 'Terraces fallow; llamas and alpacas graze the maize stubble',
    2: 'The ploughing of the fields: maize sowing in the Willkamayu with the chakitaqlla',
    3: 'Potato sowing begins on the high slopes, timed by the June Pleiades',
    4: 'Potato sowing; alpaca shearing before the rains',
    5: 'The rains begin; the maize grows',
    6: 'Glacier melt peaks; water keepers read the bronze gauges',
    7: 'Height of the rains and hail; maize tall at Tipón',
    8: 'The great ripening; channels run full',
    9: 'Last moon of the rains; the maize ripens',
    10: 'The harvest begins',
    11: 'Maize cut, bundled and carried to the qollqa',
}

SKY = {
    0: ('pleiades', 'The Pleiades, the qollqa stars, return before dawn'),
    2: ('mayu', 'Clear nights: the Mayu and the dark llama Yacana'),
    8: ('fullmoon', 'Full moon of Pukllay'),
    11: ('pleiades_off', 'The Pleiades are out of sight'),
}


# ------------------------------------------------------------------ helpers
def lines_of(c, text, size, maxw, bold=False):
    words, lines, cur = text.split(), [], ''
    for w_ in words:
        t = (cur + ' ' + w_).strip()
        if c.tw(t, size, bold) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    for ln in lines:
        if c.tw(ln, size, bold) > maxw + 0.5:
            print('WORD TOO WIDE', ln)
    return lines


def wrap(c, x, y, text, size, maxw, bold=False, fill=INK, lh=1.22, anchor='la'):
    ls = lines_of(c, text, size, maxw, bold)
    for i, ln in enumerate(ls):
        c.text(x, y + i * size * lh, ln, size, bold, fill, anchor=anchor)
    return y + len(ls) * size * lh


def pleiades(c, cx, cy, s=1.0, col=CREAM, hollow=False):
    pts = [(-14, -6), (-4, -12), (6, -8), (12, 2), (0, 2), (-10, 8), (4, 12)]
    for (dx, dy), r in zip(pts, (5, 6, 5, 4, 6, 4, 4)):
        if hollow:
            c.circle(cx + dx * s, cy + dy * s, r * s, outline=col, w=2)
        else:
            c.circle(cx + dx * s, cy + dy * s, r * s, fill=col)


def sun(c, cx, cy, r, col=OCHRE):
    for k in range(12):
        a = k * math.pi / 6
        c.line([(cx + math.cos(a) * r * 1.25, cy + math.sin(a) * r * 1.25),
                (cx + math.cos(a) * r * 1.65, cy + math.sin(a) * r * 1.65)], col, max(2, r * 0.18), curve=False)
    c.circle(cx, cy, r, fill=col, outline=INK, w=2)


def pillars(c, cx, base, h=64):
    """A pair of sukanka pillars on a lesser hill, the sun rising between them."""
    c.poly([(cx - 70, base), (cx - 40, base - 16), (cx + 40, base - 16), (cx + 70, base)], fill=mix(PANEL, BROWN, 0.35))
    for dx in (-26, 26):
        c.rect(cx + dx - 7, base - 16 - h, cx + dx + 7, base - 16, fill=STONE, outline=INK, w=2)


def frost(c, cx, cy, r=16, col=NAVY):
    for k in range(3):
        a = k * math.pi / 3
        c.line([(cx - math.cos(a) * r, cy - math.sin(a) * r), (cx + math.cos(a) * r, cy + math.sin(a) * r)], col, 3.5,
               curve=False)
    c.circle(cx, cy, 3.5, fill=col)


def drop(c, cx, cy, r=10, col=NAVY):
    c.poly([(cx, cy - r * 1.8), (cx + r * 0.85, cy - r * 0.2), (cx - r * 0.85, cy - r * 0.2)], fill=col)
    c.circle(cx, cy, r, fill=col)


def knot_tile(c, x, y, value, w=46, size=20, cord=CREAM, h=None):
    nh = I.numeral_height(value, size)
    h = h or nh + 20
    c.rect(x, y, x + w, y + h, fill=(46, 40, 34), outline=INK, w=2, r=7)
    pen = I.Pen(c.im, K)
    I.numeral(pen, x + w / 2, y + (h - nh) / 2, value, col=cord, size=size)
    return h


# ------------------------------------------------------------------ board
def build():
    c = Canvas(BG, 'arial')
    # ---------- title
    c.rect(0, 0, W, 22, fill=INK)
    c.put(os.path.join(GL, 'T21_inti.png'), 56, 50, 136, 136)
    c.text(222, 96, 'THE TWELVE MOONS', 88, True, INK, anchor='lm')
    c.text(226, 162, "Qosqo's year as reckoned at the ushnu: from Inti Raymi to Aymoray, corrected at both solstices",
           34, False, GREY, anchor='lm')
    kx, ky = 2120, 34
    c.text(kx, ky, 'KEY', 28, True, GREY)
    c.rect(kx, ky + 40, kx + 40, ky + 72, fill=DRY, outline=INK, w=2)
    c.text(kx + 54, ky + 56, "ch'irau, the dry season", 30, False, INK, anchor='lm')
    c.rect(kx, ky + 86, kx + 40, ky + 118, fill=WET, outline=INK, w=2)
    c.text(kx + 54, ky + 102, 'puquy, the rains', 30, False, INK, anchor='lm')
    c.rect(kx, ky + 132, kx + 40, ky + 164, fill=TURN, outline=INK, w=2)
    c.text(kx + 54, ky + 148, 'a turning moon', 30, False, INK, anchor='lm')
    k2 = 2560
    c.rect(k2, ky + 44, k2 + 26, ky + 70, fill=RED)
    c.text(k2 + 40, ky + 56, 'festival or rite', 30, False, INK, anchor='lm')
    c.rect(k2, ky + 90, k2 + 26, ky + 116, fill=INK)
    c.text(k2 + 40, ky + 102, 'state day', 30, False, INK, anchor='lm')
    pleiades(c, k2 + 14, ky + 148, 0.95, NAVY)
    c.text(k2 + 40, ky + 148, 'the Pleiades', 30, False, INK, anchor='lm')
    k3 = 2900
    sun(c, k3 + 14, ky + 56, 10)
    c.text(k3 + 40, ky + 56, 'sunrise point', 30, False, INK, anchor='lm')
    frost(c, k3 + 14, ky + 102, 14)
    c.text(k3 + 40, ky + 102, 'frost nights', 30, False, INK, anchor='lm')
    drop(c, k3 + 14, ky + 154, 9)
    c.text(k3 + 40, ky + 148, 'rain, in knots', 30, False, INK, anchor='lm')
    k4 = 3250
    knot_tile(c, k4, ky + 34, 12, w=44, size=18, cord=CREAM, h=72)
    c.text(k4 + 58, ky + 50, 'moon count', 30, False, INK, anchor='lm')
    c.text(k4 + 58, ky + 88, 'in knots', 30, False, INK, anchor='lm')
    c.text(k4, ky + 148, 'Grey type: reader key', 30, False, LGREY, anchor='lm')

    # ---------- grid
    X0, X1 = 40, 3800
    LW = 290
    GX0 = X0 + LW
    n = 12
    cw = (X1 - GX0) / n
    rows = {'moon': (214, 352), 'sky': (352, 672), 'fest': (672, 1236), 'farm': (1236, 1570), 'rain': (1570, 1906),
            'reader': (1906, 1972)}
    top, bot = rows['moon'][0], rows['reader'][1]
    c.rect(X0, top, X1, bot, fill=PANEL, outline=INK, w=3, r=14)
    for i, m in enumerate(MOONS):
        col = {'dry': DRY, 'wet': WET, 'turn': TURN}[m[2]]
        c.rect(GX0 + i * cw, top + 3, GX0 + (i + 1) * cw, rows['rain'][1], fill=col)
    # lane labels
    c.rect(X0, top, X0 + LW, bot, fill=INK, r=14)
    c.rect(X0 + LW - 20, top, X0 + LW, bot, fill=INK)
    labels = {'moon': ('MOON', None), 'sky': ('SKY AT THE USHNU', 'sunrise between the sukanka pillars'),
              'fest': ('FESTIVALS AND STATE DAYS', None), 'farm': ('FARM AND HERD', None),
              'rain': ('RAIN AND FROST', 'rain tied in knots, per moon'), 'reader': ('READER KEY', None)}
    for k_, (y0, y1) in rows.items():
        t_, s_ = labels[k_]
        yy = y0 + 22 if k_ != 'reader' else y0 + 16
        for ln in lines_of(c, t_, 34 if k_ != 'reader' else 30, LW - 50, True):
            c.text(X0 + 24, yy, ln, 34 if k_ != 'reader' else 30, True, BG if k_ != 'reader' else (200, 190, 165))
            yy += 42
        if s_:
            yy += 8
            for ln in lines_of(c, s_, 30, LW - 50):
                c.text(X0 + 24, yy, ln, 30, False, (200, 190, 165))
                yy += 37
        if k_ != 'moon':
            c.line([(X0 + 3, y0), (X1 - 3, y0)], INK if k_ != 'reader' else GRID, 3 if k_ != 'reader' else 2, curve=False)
    for i in range(1, n):
        c.line([(GX0 + i * cw, top + 3), (GX0 + i * cw, rows['rain'][1])], GRID, 2, curve=False)

    # ---------- moon headers
    y0, y1 = rows['moon']
    for i, (nm, mon, season, rain) in enumerate(MOONS):
        x = GX0 + i * cw
        knot_tile(c, x + 14, y0 + 16, i + 1, w=48, size=26, h=104)
        ls = lines_of(c, nm, 34, cw - 88, True)
        yy = y0 + 20 + (2 - len(ls)) * 21
        for ln in ls:
            c.text(x + 74, yy, ln, 34, True, INK)
            yy += 42

    # ---------- sky: the sunrise point swings between the sukanka pillars
    y0, y1 = rows['sky']
    north, south = y0 + 40, y0 + 128
    mid, amp = (north + south) / 2, (south - north) / 2
    xs = [GX0 + (i + 0.5) * cw for i in range(n)]
    curve = []
    steps = 240
    for k in range(steps + 1):
        u = k / steps * (n - 0.06) - 0.47
        x = GX0 + (u + 0.5) * cw
        curve.append((x, mid - amp * math.cos(2 * math.pi * u / 12)))
    c.line(curve, mix(OCHRE, INK, 0.25), 4)
    for i, x in enumerate(xs):
        yy = mid - amp * math.cos(2 * math.pi * i / 12)
        if i in (0, 6):
            continue
        sun(c, x, yy, 9)
    c.text(X1 - 14, north - 26, 'north', 28, False, LGREY, anchor='rm')
    c.text(X1 - 14, south, 'south', 28, False, LGREY, anchor='rm')
    for i, lab in ((0, 'June solstice'), (6, 'December solstice')):
        x = xs[i]
        yy = mid - amp * math.cos(2 * math.pi * i / 12)
        for dx in (-40, 40):                       # the sukanka pair the sun rises between
            c.rect(x + dx - 7, yy - 18, x + dx + 7, yy + 46, fill=STONE, outline=INK, w=2)
        c.rect(x - 56, yy + 44, x + 56, yy + 52, fill=mix(PANEL, BROWN, 0.5))
        sun(c, x, yy, 18)
        c.text(x, yy + 62, lab, 30, True, RED, anchor='ma')
    for i, (kind, txt) in SKY.items():
        x = GX0 + i * cw + 16
        ty = y0 + 150
        if kind == 'pleiades':
            pleiades(c, x + 18, ty + 14, 1.1, NAVY)
        elif kind == 'pleiades_off':
            pleiades(c, x + 18, ty + 14, 1.1, LGREY, hollow=True)
        elif kind == 'fullmoon':
            c.circle(x + 18, ty + 14, 16, fill=CREAM, outline=INK, w=2.5)
        elif kind == 'mayu':
            for k in range(11):
                c.circle(x + 2 + k * 4, ty + k * 3, 2.2, fill=NAVY)
            c.circle(x + 26, ty + 14, 8, fill=INK)
        yy = wrap(c, x, ty + 40, txt, 30, cw - 28, False, INK, lh=1.2)
        if yy > y1 - 4:
            print('SKY overflow col', i, yy)

    # ---------- festivals and state days
    y0, y1 = rows['fest']
    for i, items in FEST.items():
        x = GX0 + i * cw + 16
        yy = y0 + 20
        for kind, ttl, txt in items:
            colr = RED if kind == 'f' else INK
            c.rect(x, yy + 8, x + 18, yy + 26, fill=colr)
            yy = wrap(c, x + 28, yy, ttl, 34, cw - 48, True, colr)
            yy = wrap(c, x, yy + 4, txt, 34, cw - 28, False, INK) + 22
        if yy > y1 - 150 and i in (5, 6):
            print('FEST overflow into Chusaq box, col', i, yy)
        if yy > y1:
            print('FEST overflow col', i, yy)
    # Chusaq Plaza straddles the Aya Marq'ay / Qhapaq Raymi boundary (canon: "the November-December moon")
    bx0, bx1 = GX0 + 5 * cw + 14, GX0 + 7 * cw - 14
    by1 = y1 - 16
    ls = lines_of(c, CHUSAQ[2], 34, bx1 - bx0 - 36)
    by0 = by1 - (24 + 42 + 8 + len(ls) * 41.5 + 20)
    c.rect(bx0, by0, bx1, by1, fill=PANEL, outline=INK, w=3, r=10)
    c.rect(bx0 + 18, by0 + 30, bx0 + 36, by0 + 48, fill=INK)
    c.text(bx0 + 46, by0 + 22, CHUSAQ[1], 34, True, INK)
    wrap(c, bx0 + 18, by0 + 74, CHUSAQ[2], 34, bx1 - bx0 - 36, False, INK)
    print('Chusaq box top', by0)

    # ---------- farm and herd
    y0, y1 = rows['farm']
    for i, txt in FARM.items():
        x = GX0 + i * cw + 16
        yy = wrap(c, x, y0 + 20, txt, 34, cw - 30, False, INK)
        if i == 3:
            pleiades(c, x + cw - 50, yy + 26, 0.9, NAVY)
        if yy > y1 - 10:
            print('FARM overflow col', i, yy)

    # ---------- rain and frost
    y0, y1 = rows['rain']
    # season strip
    spans = [(0, 4, DRY, "CH'IRAU, dry"), (4, 5, TURN, 'turning'), (5, 10, WET, 'PUQUY, the rains'), (10, 11, TURN, 'turning'),
             (11, 12, DRY, "CH'IRAU")]
    for a_, b_, colr, nm in spans:
        c.rect(GX0 + a_ * cw + 6, y0 + 10, GX0 + b_ * cw - 6, y0 + 50, fill=mix(colr, INK, 0.08), outline=GREY, w=2, r=8)
        c.text(GX0 + (a_ + b_) / 2 * cw, y0 + 30, nm, 30, True, INK if colr != WET else NAVY, anchor='mm')
    base = y1 - 26
    maxh = 196
    for i, (nm, mon, season, rain) in enumerate(MOONS):
        x = GX0 + i * cw
        bh = maxh * rain / 160
        bx = x + 26
        c.rect(bx, base - bh, bx + 56, base, fill=NAVY)
        c.line([(x + 10, base), (x + cw - 10, base)], INK, 2, curve=False)
        th = I.numeral_height(rain, 28) + 24
        knot_tile(c, x + 100, base - th, rain, w=58, size=28, cord=CREAM, h=th)
        c.text(x + 170, base - 8, f'{rain} mm', 28, False, LGREY, anchor='lb')
        if i in FROST:
            frost(c, x + cw - 40, y0 + 92, 18)
        else:
            drop(c, x + cw - 40, y0 + 96, 10)

    # ---------- reader key
    y0, y1 = rows['reader']
    for i, (nm, mon, season, rain) in enumerate(MOONS):
        c.text(GX0 + (i + 0.5) * cw, (y0 + y1) / 2, '≈ ' + mon, 30, False, LGREY, anchor='mm')

    # ---------- notes
    ny = 1990
    notes = ('Reader key: in Tawantinsuyu the year is counted in moons from the June solstice, corrected at the ushnu and '
             'the sukanka pillars; the Gregorian count is kept only for foreign exchange, and each moon is matched here to '
             'the month it mostly covers. Moon names in normalised Runa Simi after Guaman Poma (1615), festival names in the '
             "chroniclers' spelling (Aymoray, Aya Marcay, Situa); both await a Quechua consultant. Rain: Qosqo fact board, "
             '733 mm a year.')
    wrap(c, X0 + 4, ny, notes, 30, X1 - X0 - 8, False, GREY, lh=1.2)

    c.rect(0, H - 16, W, H, fill=INK)
    out = c.im.resize((W, H), Image.LANCZOS)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    out.convert('RGB').save(OUT, quality=92)
    print('saved', OUT)


if __name__ == '__main__':
    build()
