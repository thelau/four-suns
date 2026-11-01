"""Mexica (Cemanahuac) 2035 script and signage board, built entirely in code.

Outputs
  canon/mexica/script_board.png   3840x2160 reference board (also reference image for renders)
  canon/mexica/script_spec.json   sign inventory + usage rules + rules for code-added captions
  canon/mexica/glyphs/<id>.png    colour glyph, transparent, 512 px
  canon/mexica/glyphs/<id>_mono.png  one-colour pictogram (black, knock-outs transparent), 512 px

Run:  <venv>/bin/python scripts/script_boards/mexica.py
Glyph drawings live in mexica_glyphs.py; the drawing kit in glyphkit.py (reusable for the other worlds).
"""
import json
import math
import os
import sys

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from glyphkit import Pen, font, text_w, wrap, TRANSPARENT, arcpts  # noqa: E402
import mexica_glyphs as M  # noqa: E402
from mexica_glyphs import RED, TURQ, CREAM, INK, GREY, OCHRE, JADE, BROWN, PURPLE, FIG  # noqa: E402

ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
OUT = os.path.join(ROOT, 'canon', 'mexica')
GLYPH_DIR = os.path.join(OUT, 'glyphs')

W, H = 3840, 2160
K = 2                                   # supersample factor for the whole board
BG = (226, 224, 216)
PANEL = (240, 238, 232)
MUTED = (92, 86, 80)

F_SANS = '/System/Library/Fonts/Supplemental/Arial.ttf'
F_BOLD = '/System/Library/Fonts/Supplemental/Arial Bold.ttf'
F_ZH = '/System/Library/Fonts/Hiragino Sans GB.ttc'
F_UNI = '/Library/Fonts/Arial Unicode.ttf'   # mixed Latin + CJK lines


def has_cjk(t):
    return any('\u2e80' <= ch <= '\u9fff' for ch in t)

LINES = [  # transit lines: day-sign name, colour, mode
    dict(n=1, sign='day05_coatl', col=RED, mode='rail', name='Coatl line'),
    dict(n=2, sign='day09_atl', col=TURQ, mode='rail', name='Atl line'),
    dict(n=3, sign='day15_cuauhtli', col=OCHRE, mode='rail', name='Cuauhtli line'),
    dict(n=4, sign='day13_acatl', col=JADE, mode='rail', name='Acatl line'),
    dict(n=5, sign='day20_xochitl', col=PURPLE, mode='water', name='Xochitl water route'),
    dict(n=6, sign='day02_ehecatl', col=INK, mode='cable', name='Ehecatl cable line'),
]


# ------------------------------------------------------------------ canvas helpers
class Board:
    def __init__(self):
        self.im = Image.new('RGB', (W * K, H * K), BG)
        self.d = ImageDraw.Draw(self.im)
        self._f = {}
        self._g = {}

    def f(self, size, bold=False, zh=False, uni=False):
        key = (size, bold, zh, uni)
        if key not in self._f:
            path = F_ZH if zh else (F_UNI if uni else (F_BOLD if bold else F_SANS))
            self._f[key] = font(path, size * K)
        return self._f[key]

    def s(self, v):
        return int(round(v * K))

    def rect(self, x0, y0, x1, y1, fill=None, outline=None, w=0, r=0):
        box = [self.s(x0), self.s(y0), self.s(x1), self.s(y1)]
        if r:
            self.d.rounded_rectangle(box, radius=self.s(r), fill=fill, outline=outline, width=self.s(w) if outline else 0)
        else:
            self.d.rectangle(box, fill=fill, outline=outline, width=self.s(w) if outline else 0)

    def poly(self, pts, fill=None, outline=None, w=0):
        P = [(self.s(x), self.s(y)) for x, y in pts]
        self.d.polygon(P, fill=fill)
        if outline:
            self.d.line(P + [P[0], P[1]], fill=outline, width=self.s(w), joint='curve')

    def circle(self, cx, cy, r, fill=None, outline=None, w=0):
        self.d.ellipse([self.s(cx - r), self.s(cy - r), self.s(cx + r), self.s(cy + r)], fill=fill, outline=outline,
                       width=self.s(w) if outline else 0)

    def line(self, pts, fill, w):
        self.d.line([(self.s(x), self.s(y)) for x, y in pts], fill=fill, width=self.s(w), joint='curve')

    def text(self, x, y, t, size=24, bold=False, fill=INK, anchor='la', zh=False):
        uni = (not zh) and has_cjk(t)
        self.d.text((self.s(x), self.s(y)), t, font=self.f(size, bold, zh, uni), fill=fill, anchor=anchor)

    def tw(self, t, size, bold=False, zh=False):
        return text_w(self.d, t, self.f(size, bold, zh))[0] / K

    def para(self, x, y, t, width, size=20, bold=False, fill=MUTED, lh=1.25, anchor='la'):
        lines = wrap(self.d, t, self.f(size, bold), width * K)
        for i, ln in enumerate(lines):
            ax = x if anchor == 'la' else x
            self.text(ax, y + i * size * lh, ln, size, bold, fill, anchor='ma' if anchor == 'ma' else 'la')
        return y + len(lines) * size * lh

    def glyph(self, gid, x, y, size, mono=None, bg=TRANSPARENT):
        key = (gid, size, mono, bg)
        if key not in self._g:
            p = Pen(self.s(size), 3, mono=mono, bg=bg, light=M.LIGHT)
            M.GLYPHS[gid]['fn'](p)
            self._g[key] = p.image()
        g = self._g[key]
        self.im.paste(g, (self.s(x), self.s(y)), g)

    def pastes(self, img, x, y):
        self.im.paste(img, (self.s(x), self.s(y)), img if img.mode == 'RGBA' else None)

    def heading(self, x, y, num, title, sub=''):
        self.circle(x + 22, y + 22, 22, fill=RED)
        self.text(x + 22, y + 23, str(num), 26, True, CREAM, anchor='mm')
        self.text(x + 56, y + 4, title.upper(), 34, True, INK)
        if sub:
            self.text(x + 62 + self.tw(title.upper(), 34, True), y + 12, sub, 22, False, MUTED)

    def save(self, path):
        self.im.resize((W, H), Image.LANCZOS).save(path, optimize=True)


def dots_row(b, x, y, n, r, col=RED, gap=None, per=5):
    """Dots 1-19 in rows of five; returns width used."""
    gap = gap or r * 2.7
    for i in range(n):
        row, k = divmod(i, per)
        b.circle(x + r + k * gap, y + r + row * gap, r, fill=col, outline=INK, w=max(1, r * 0.18))
    return min(n, per) * gap


def step_triangle(cx, by, w, h, n=4):
    pts = []
    sw = w / (2 * n)
    sh = h / n
    for i in range(n):
        x = cx - w / 2 + i * sw
        pts += [(x, by - i * sh), (x, by - (i + 1) * sh)]
    pts += [(cx - w / 2 + n * sw, by - n * sh)]
    right = [(2 * cx - x, y) for x, y in pts[::-1]]
    return pts + right


def fret_strip(b, y, h, band='fret'):
    src = Image.open(os.path.join(OUT, 'ornament_ref.png')).convert('RGB')
    sw, sh = src.size
    box = {'fret': (0, int(40 / 1080 * sh), sw, int(270 / 1080 * sh)),
           'eye': (0, int(716 / 1080 * sh), sw, int(790 / 1080 * sh))}[band]
    strip = src.crop(box)
    hh = b.s(h)
    ww = int(strip.width * hh / strip.height)
    strip = strip.resize((ww, hh), Image.LANCZOS)
    x = 0
    while x < W * K:
        b.im.paste(strip, (x, b.s(y)))
        x += ww


def roundel(b, x, y, size, line, sign_size=None):
    """Line mark: frame shape by mode (rail disc, water rounded square, cable diamond), cream day sign, dot count."""
    c = tuple(line['col'])
    cx, cy = x + size / 2, y + size / 2
    if line['mode'] == 'rail':
        b.circle(cx, cy, size / 2, fill=c, outline=INK, w=3)
    elif line['mode'] == 'water':
        b.rect(x, y, x + size, y + size, fill=c, outline=INK, w=3, r=size * 0.18)
        b.line([(x + size * 0.15 + i * size * 0.035, y + size * 0.86 + math.sin(i * 0.9) * size * 0.025) for i in range(21)], CREAM, size * 0.03)
    else:
        b.poly([(cx, y), (x + size, cy), (cx, y + size), (x, cy)], fill=c, outline=INK, w=3)
    ss = sign_size or size * 0.64
    b.glyph(line['sign'], cx - ss / 2, cy - ss / 2 - size * 0.09, ss, mono=CREAM)
    # dot count = line number, under the sign
    r = size * 0.045
    n = line['n']
    total = n * r * 2.6
    for i in range(n):
        b.circle(cx - total / 2 + r * 1.3 + i * r * 2.6, cy + size * 0.31, r, fill=CREAM)


# ------------------------------------------------------------------ sections
def header(b):
    fret_strip(b, 0, 46, 'fret')
    b.text(60, 70, 'MEXICA 2035  ·  SCRIPT AND SIGNAGE SYSTEM', 60, True, INK)
    b.text(62, 142, 'tlahcuilolli, "painted writing": logographic signs + phonetic rebus signs + vigesimal dot numerals, '
           'set as one block per word. Built in code: the only place where glyphs exist. Renders show plain panels; signs are added in code from canon/mexica/glyphs/.',
           22, False, MUTED)
    tx = W - 60
    b.text(tx, 78, 'Cemanahuac universe  ·  board v1.1  ·  31 Oct 2026', 24, True, RED, anchor='ra')
    b.text(tx, 110, 'palette: canon/mexica/ornament_ref.png + codex pigments', 20, False, MUTED, anchor='ra')
    fret_strip(b, H - 30, 30, 'eye')


def sec_places(b, x0, y0, w):
    b.heading(x0, y0, 1, 'Place glyphs', 'toponyms: station names, maps, addresses, home ports')
    places = [g for g in M.ORDER if g.startswith('place_')]
    cw = w / len(places)
    gs = 150
    yg = y0 + 60
    for i, gid in enumerate(places):
        G = M.GLYPHS[gid]
        cx = x0 + cw * i + cw / 2
        b.glyph(gid, cx - gs / 2, yg, gs)
        nm = G['name'].replace(' (Templo Mayor)', '')
        b.text(cx, yg + gs + 8, nm, 21, True, INK, anchor='ma')
        b.text(cx, yg + gs + 34, G['nahuatl'] if gid != 'place_templomayor' else 'Templo Mayor', 18, False, RED, anchor='ma')
    # phonetic signs row
    yp = yg + gs + 72
    b.rect(x0, yp, x0 + w, yp + 196, fill=PANEL, r=10)
    b.text(x0 + 20, yp + 14, 'PHONETIC SIGNS (rebus)', 22, True, INK)
    b.para(x0 + 20, yp + 44, 'Read for sound, as in the 1500s (a, e, o, te, pan, tlan were already syllabic). They complement a main sign and spell new names: foreign places, people, brands.', 330, 18)
    phon = [g for g in M.ORDER if g.startswith('phon_')]
    px = x0 + 380
    pg = 92
    for i, gid in enumerate(phon):
        cx = px + i * 112 + pg / 2
        b.glyph(gid, cx - pg / 2, yp + 18, pg)
        b.text(cx, yp + 118, M.GLYPHS[gid]['name'].split(' (')[0], 22, True, INK, anchor='ma')
        b.text(cx, yp + 146, M.GLYPHS[gid]['nahuatl'], 17, False, MUTED, anchor='ma')
    # rebus equation
    ex = px + 8 * 112 + 20
    b.text(ex, yp + 16, 'HOW A NAME IS BUILT', 20, True, INK)
    eg = 70
    b.glyph('phon_te', ex, yp + 46, eg)
    b.text(ex + eg + 14, yp + 78, '+', 34, True, INK, anchor='mm')
    p = Pen(b.s(eg), 3, light=M.LIGHT)
    M.nopal(p, 50, 98, 1.25)
    b.pastes(p.image(), ex + eg + 28, yp + 46)
    b.text(ex + 2 * eg + 46, yp + 78, '=', 34, True, INK, anchor='mm')
    b.glyph('place_tenochtitlan', ex + 2 * eg + 64, yp + 40, 84)
    b.para(ex, yp + 128, 'te (stone) + nochtli (cactus) = Te-noch-titlan; -tlan is understood.', 380, 17)


def sec_numerals(b, x0, y0, w):
    b.heading(x0, y0, 2, 'Numerals', 'vigesimal, additive, no zero')
    y = y0 + 64
    units = [('num_1_dot', '1', 'dot'), (None, '5', 'row of five'), ('num_20_flag', '20', 'flag  pantli'),
             ('num_400_feather', '400', 'feather  tzontli'), ('num_8000_pouch', '8000', 'pouch  xiquipilli')]
    cw = w / 5
    for i, (gid, val, lab) in enumerate(units):
        cx = x0 + cw * i + cw / 2
        if gid == 'num_1_dot':
            b.circle(cx, y + 55, 17, fill=RED, outline=INK, w=3)
        elif gid is None:
            dots_row(b, cx - 5 * 16 * 2.6 / 2 + 5, y + 40, 5, 15)
        else:
            b.glyph(gid, cx - 55, y, 110)
        b.text(cx, y + 120, val, 34, True, INK, anchor='ma')
        b.text(cx, y + 160, lab, 19, False, MUTED, anchor='ma')
    # worked example 2035
    ye = y + 200
    b.rect(x0, ye, x0 + w, ye + 266, fill=PANEL, r=10)
    b.text(x0 + 20, ye + 14, 'GREGORIAN 2035 (for foreign trade)  =  5 x 400  +  1 x 20  +  15', 22, True, INK)
    gx = x0 + 22
    for i in range(5):
        b.glyph('num_400_feather', gx + i * 64, ye + 52, 76)
    b.glyph('num_20_flag', gx + 5 * 64 + 22, ye + 52, 76)
    dots_row(b, gx + 6 * 64 + 60, ye + 60, 15, 10, gap=26)
    b.para(x0 + 20, ye + 140, 'Largest unit first. Dots are set in rows of five with a half-dot gap so they can be counted at a glance; never bars '
           '(bar-and-dot is Maya/Zapotec, not Mexica: the roadmap wording is corrected).', 700, 18)
    # calendar names
    cx0 = x0 + 760
    b.line([(cx0 - 20, ye + 20), (cx0 - 20, ye + 246)], (190, 186, 178), 2)
    b.text(cx0, ye + 14, 'HOW YEARS AND DAYS ARE NAMED', 20, True, INK)
    items = [('day13_acatl', 10, 'year 10 Acatl', '= 2035 (year bearer)', True),
             ('day13_acatl', 2, 'year 2 Acatl', '= 2027, New Fire', True),
             ('day07_mazatl', 4, 'day 4 Mazatl', '= 19 Sep 2035, drill day', False)]
    for i, (gid, n, a, bb, year) in enumerate(items):
        ix = cx0 + i * 262
        if year:   # turquoise year cartouche (xiuhitl)
            b.rect(ix, ye + 50, ix + 104, ye + 154, fill=CREAM, outline=TURQ, w=8, r=4)
        b.glyph(gid, ix + 10, ye + 56, 84)
        for k in range(n):
            row, c = divmod(k, 5)
            b.circle(ix + 120 + c * 22, ye + 66 + row * 24, 8.5, fill=RED, outline=INK, w=1.6)
        b.text(ix, ye + 172, a, 20, True, INK)
        b.text(ix, ye + 198, bb, 17, False, MUTED)
    b.para(cx0, ye + 226, 'Turquoise frame = year. Days count 1-13 against the 20 signs (260-day tonalpohualli, Caso correlation).', 770, 16)


def sec_days(b, x0, y0, w):
    b.heading(x0, y0, 3, 'The 20 day signs', 'tonalpohualli; heads face left; also transit line names and device dates')
    cw = w / 20
    gs = 132
    for i, gid in enumerate(M.DAY_ORDER):
        G = M.GLYPHS[gid]
        cx = x0 + cw * i + cw / 2
        b.glyph(gid, cx - gs / 2, y0 + 58, gs)
        b.text(cx, y0 + 58 + gs + 8, f'{i + 1}  {G["nahuatl"]}', 20, True, INK, anchor='ma')
        b.text(cx, y0 + 58 + gs + 34, G['name'], 18, False, MUTED, anchor='ma')


def picto_tile(b, gid, x, y, s, bg=INK, fg=CREAM):
    b.rect(x, y, x + s, y + s, fill=bg, r=s * 0.1)
    b.glyph(gid, x + s * 0.12, y + s * 0.12, s * 0.76, mono=fg)


def sec_wayfinding(b, x0, y0, w):
    b.heading(x0, y0, 4, 'Wayfinding', 'footprints, never arrows')
    items = [('way_footprints', 'go this way'), ('way_exit', 'exit'), ('way_info', 'information'), ('way_stairs', 'stairs'),
             ('way_lift', 'lift'), ('way_washroom', 'washroom'), ('way_clinic', 'clinic'), ('way_water', 'drinking water'),
             ('way_assembly', 'quake assembly')]
    s = 112
    gap = (w - 9 * s) / 8
    y = y0 + 62
    for i, (gid, lab) in enumerate(items):
        x = x0 + i * (s + gap)
        bg = JADE if gid in ('way_exit', 'way_assembly') else (TURQ if gid in ('way_info', 'way_clinic') else INK)
        picto_tile(b, gid, x, y, s, bg=bg)
        b.text(x + s / 2, y + s + 8, lab, 17, False, INK, anchor='ma')
    # modes
    y2 = y + s + 44
    modes = [('mode_waterbus', 'water-bus'), ('mode_rail', 'elevated rail'), ('mode_cable', 'cable car'), ('mode_bicycle', 'bicycle')]
    for i, (gid, lab) in enumerate(modes):
        x = x0 + i * (s + gap)
        picto_tile(b, gid, x, y2, s, bg=CREAM, fg=FIG)
        b.rect(x, y2, x + s, y2 + s, outline=INK, w=3, r=s * 0.1)
        b.text(x + s / 2, y2 + s + 8, lab, 17, False, INK, anchor='ma')
    # directional panel example
    px = x0 + 4 * (s + gap)
    pw = x0 + w - px
    ph = s
    b.rect(px, y2, px + pw, y2 + ph, fill=INK, r=10)
    b.rect(px + 12, y2 + 12, px + 96, y2 + ph - 12, fill=CREAM, r=6)
    b.glyph('place_chapoltepec', px + 16, y2 + 18, 76)
    p = Pen(b.s(92), 3, mono=CREAM, light=M.LIGHT)
    M.footprint(p, 30, 62, 0.9, 90, fill=FIG, mirror=True)
    M.footprint(p, 70, 40, 0.9, 90, fill=FIG)
    b.pastes(p.image(), px + 108, y2 + 10)
    roundel(b, px + 214, y2 + 18, 76, LINES[1])
    roundel(b, px + 300, y2 + 18, 76, LINES[3])
    b.rect(px + pw - 128, y2 + 12, px + pw - 12, y2 + ph - 12, fill=JADE, r=6)
    b.glyph('way_exit', px + pw - 112, y2 + 16, 84, mono=CREAM)
    b.para(px, y2 + ph + 8, 'Panel: destination glyph, footprint trail, line marks; exit in jade.', pw, 16, fill=INK)
    # direction by rotating the trail
    y3 = y2 + s + 58
    b.text(x0, y3 + 4, 'DIRECTION = ROTATE THE TRAIL', 18, True, INK)
    dirs = [(0, 'ahead'), (90, 'right'), (-90, 'left'), (45, 'ahead right'), (-45, 'ahead left'), (180, 'back / down')]
    ts = 74
    for i, (ang, lab) in enumerate(dirs):
        x = x0 + 330 + i * (ts + 44)
        b.rect(x, y3 - 14, x + ts, y3 - 14 + ts, fill=INK, r=8)
        p = Pen(b.s(ts), 3, mono=CREAM, light=M.LIGHT)
        for k, (fx, fy) in enumerate(((36, 78), (62, 50), (36, 22))):
            cx_, cy_ = M.rot([(fx, fy)], 50, 50, ang)[0]
            M.footprint(p, cx_, cy_, 0.8, ang, fill=FIG, mirror=(k == 1))
        b.pastes(p.image(), x, y3 - 14)
        b.text(x + ts / 2, y3 - 14 + ts + 6, lab, 15, False, INK, anchor='ma')


def sec_transit(b, x0, y0, w):
    b.heading(x0, y0, 5, 'Transit line marks', 'colour + day sign + dot count')
    s = 108
    gap = (w - 6 * s) / 5
    y = y0 + 64
    for i, ln in enumerate(LINES):
        x = x0 + i * (s + gap)
        roundel(b, x, y, s, ln)
        nm = ln['name'].split(' ')[0]
        b.text(x + s / 2, y + s + 8, f'{nm}', 18, True, INK, anchor='ma')
        b.text(x + s / 2, y + s + 32, {'rail': 'rail', 'water': 'water-bus', 'cable': 'cable car'}[ln['mode']], 16, False, MUTED, anchor='ma')
    # line strip diagram
    yd = y + s + 80
    b.rect(x0, yd, x0 + w, yd + 168, fill=PANEL, r=10)
    stops = ['place_chapoltepec', 'place_templomayor', 'place_tlatelolco', 'place_coyohuacan', 'place_xochimilco']
    lx0, lx1, ly = x0 + 150, x0 + w - 70, yd + 128
    b.line([(lx0, ly), (lx1, ly)], RED, 16)
    for i, gid in enumerate(stops):
        sx = lx0 + (lx1 - lx0) * i / (len(stops) - 1)
        b.glyph(gid, sx - 40, yd + 18, 80)
        b.circle(sx, ly, 15, fill=CREAM, outline=INK, w=4)
        if gid == 'place_templomayor':
            b.circle(sx, ly, 15, fill=CREAM, outline=INK, w=4)
            roundel(b, sx + 22, ly - 44, 40, LINES[1], sign_size=22)
    roundel(b, x0 + 30, ly - 46, 92, LINES[0])
    b.line([(x0 + 122, ly), (lx0, ly)], RED, 16)
    b.para(x0, yd + 176, 'Shape = mode (disc rail, square water-bus, diamond cable car). Colour is never the only cue: the day sign and dots carry the line for colour-blind riders. Line strips use station place glyphs.', w, 16, fill=INK)


def warn_sign(b, gid, cx, by, s):
    pts = step_triangle(cx, by, s, s * 0.86, 4)
    b.poly(pts, fill=CREAM, outline=RED, w=s * 0.075)
    gs = s * 0.5
    b.glyph(gid, cx - gs / 2, by - s * 0.53, gs, mono=FIG)


def prohib_sign(b, gid, cx, cy, r):
    b.circle(cx, cy, r, fill=CREAM, outline=RED, w=r * 0.16)
    gs = r * 1.15
    b.glyph(gid, cx - gs / 2, cy - gs / 2, gs, mono=FIG)
    # obsidian blade as the slash
    a = math.radians(-45)
    L = r * 0.86
    dx, dy = math.cos(a) * L, math.sin(a) * L
    b.poly([(cx - dx, cy - dy), (cx + dy * 0.12, cy - dx * 0.12), (cx + dx, cy + dy), (cx - dy * 0.12, cy + dx * 0.12)], fill=RED)


def sec_warnings(b, x0, y0, w):
    b.heading(x0, y0, 6, 'Warnings and rules', 'stepped-triangle frame, blade-slash prohibition')
    items = [('day17_ollin', 'EARTHQUAKE (Ollin)'), ('warn_volcano', 'volcanic ash'), ('warn_flood', 'flood'),
             ('warn_voltage', 'high voltage'), ('warn_fire', 'fire'), ('warn_deep', 'canal edge')]
    s = 166
    pad = 24
    gap = (w - 2 * pad - 6 * s) / 5
    x0 += pad
    by = y0 + 70 + s * 0.86
    for i, (gid, lab) in enumerate(items):
        cx = x0 + i * (s + gap) + s / 2
        warn_sign(b, gid, cx, by, s)
        b.text(cx, by + 10, lab, 17, i == 0, RED if i == 0 else INK, anchor='ma')
    y2 = by + 66
    r = 62
    xs = x0 + r
    prohib_sign(b, 'way_footprints', xs, y2 + r, r)
    b.text(xs, y2 + 2 * r + 10, 'no entry', 17, False, INK, anchor='ma')
    prohib_sign(b, 'warn_fire', xs + 165, y2 + r, r)
    b.text(xs + 165, y2 + 2 * r + 10, 'no open flame', 17, False, INK, anchor='ma')
    b.rect(xs + 262, y2, xs + 262 + 2 * r, y2 + 2 * r, fill=TURQ, r=12)
    b.glyph('way_info', xs + 272, y2 + 10, 2 * r - 20, mono=CREAM)
    b.text(xs + 262 + r, y2 + 2 * r + 10, 'instruction', 17, False, INK, anchor='ma')
    b.rect(xs + 412, y2, xs + 412 + 2 * r, y2 + 2 * r, fill=JADE, r=12)
    b.glyph('way_assembly', xs + 422, y2 + 10, 2 * r - 20, mono=CREAM)
    b.text(xs + 412 + r, y2 + 2 * r + 10, 'safe / assembly', 17, False, INK, anchor='ma')
    b.para(xs + 556, y2 - 2, 'Ollin, the day sign of the Fifth Sun that ends in an earthquake, is the one earthquake symbol: on alerts, sirens, phones and every assembly-route plan. '
           'Frames are native (stepped talud triangle; obsidian-blade slash) but keep the ISO logic (warning / prohibition / instruction / safe) for visitors.', w - 2 * pad - 556 - r + 20, 17, fill=INK)


def shop_plaque(b, gid, cx, cy, r):
    b.circle(cx, cy, r, fill=CREAM, outline=INK, w=4)
    b.circle(cx, cy, r - 9, outline=RED, w=3)
    gs = r * 1.32
    b.glyph(gid, cx - gs / 2, cy - gs / 2, gs)


def sec_shops(b, x0, y0, w):
    b.heading(x0, y0, 7, 'Shop and trade marks', 'round plaques, colour glyph on cream')
    items = [('shop_tortilla', 'food, tortillas'), ('shop_cacao', 'chocolate house'), ('shop_pharmacy', 'herbal pharmacy'),
             ('shop_books', 'books, archive'), ('shop_textiles', 'cloth, clothing'), ('shop_devices', 'devices ("mirrors")'),
             ('shop_pulque', 'pulque (elders)'), ('shop_money', 'bank, exchange'), ('shop_feather', 'featherwork'), ('shop_amaranth', 'amaranth grain')]
    cols = 5
    r = 70
    cw = w / cols
    for i, (gid, lab) in enumerate(items):
        row, c = divmod(i, cols)
        cx = x0 + cw * c + cw / 2
        cy = y0 + 64 + r + row * (2 * r + 54)
        shop_plaque(b, gid, cx, cy, r)
        b.text(cx, cy + r + 8, lab, 17, False, INK, anchor='ma')
    b.para(x0, y0 + 64 + 2 * (2 * r + 54) - 6, 'Merchants (pochteca houses) add their own mark beside the trade mark: a place glyph or a day sign, never letters or a logo wordmark.', w, 16, fill=INK)


def palm_mirror(b, cx, cy, R):
    """Palm mirror (canon 26 Oct 2026): a thick round disc of black glass in a cream ceramic rim with a carved
    hook band, a turquoise bead as the button, worn on a woven cord. Never a slab, never an app grid."""
    # woven cord rising from the top of the rim
    for dx in (-0.16, 0.16):
        b.line([(cx + dx * R, cy - R * 0.96), (cx + dx * R * 0.55, cy - R * 1.22), (cx, cy - R * 1.32)], BROWN, R * 0.05)
    b.circle(cx, cy - R * 1.32, R * 0.05, fill=BROWN)
    # cream ceramic rim with a carved band of step-and-hook marks
    b.circle(cx, cy, R, fill=CREAM, outline=INK, w=3)
    n = 28
    for i in range(n):
        a = 2 * math.pi * i / n
        r0, r1 = R * 0.86, R * 0.96
        a2 = a + 2 * math.pi / n * 0.55
        col = RED if i % 2 == 0 else INK
        b.poly([(cx + r0 * math.cos(a), cy + r0 * math.sin(a)), (cx + r1 * math.cos(a), cy + r1 * math.sin(a)),
                (cx + r1 * math.cos(a2), cy + r1 * math.sin(a2))], fill=col)
    # black glass
    gr = R * 0.82
    b.circle(cx, cy, gr, fill=(24, 23, 22), outline=INK, w=2)
    # turquoise bead = the button, low right on the rim
    a = math.radians(40)
    b.circle(cx + R * 0.91 * math.cos(a), cy + R * 0.91 * math.sin(a), R * 0.075, fill=TURQ, outline=INK, w=2)
    return gr


def sec_device(b, x0, y0, w):
    b.heading(x0, y0, 8, 'Device UI', 'screens are "mirrors" (tezcatl)')
    R = 138
    y = y0 + 60
    # mirror 1: home face
    cx, cy = x0 + R + 4, y + 40 + R
    gr = palm_mirror(b, cx, cy, R)
    for i in range(3):   # signal: three rising dots
        b.circle(cx - 46 + i * 14, cy - gr * 0.62 - i * 3, 4 + i, fill=CREAM)
    for i in range(4):   # charge: turquoise dots
        b.circle(cx + 16 + i * 12, cy - gr * 0.62, 4, fill=TURQ)
    b.glyph('day07_mazatl', cx - 50, cy - 66, 100)
    for k in range(4):
        b.circle(cx - 33 + k * 22, cy + 44, 8, fill=RED)
    b.rect(cx - 50, cy + 62, cx - 6, cy + 92, outline=TURQ, w=3, r=3)
    b.glyph('day13_acatl', cx - 41, cy + 63, 28, mono=CREAM)
    for k in range(10):   # year number: 10 dots in two rows of five
        b.circle(cx + 6 + (k % 5) * 11, cy + 70 + (k // 5) * 13, 4, fill=CREAM)
    b.text(cx, cy + R + 14, 'home: day 4 Mazatl, year 10 Acatl', 16, False, INK, anchor='ma')
    # mirror 2: quake alert, two-fold red and turquoise
    cx2 = cx + 2 * R + 40
    gr = palm_mirror(b, cx2, cy, R)
    b.d.pieslice([b.s(cx2 - gr), b.s(cy - gr), b.s(cx2 + gr), b.s(cy + gr)], 90, 270, fill=RED)
    b.d.pieslice([b.s(cx2 - gr), b.s(cy - gr), b.s(cx2 + gr), b.s(cy + gr)], 270, 90, fill=TURQ)
    warn_sign(b, 'day17_ollin', cx2, cy - 6, 96)
    # countdown: seconds to shaking, 1 flag + 5 dots = 25 s
    b.glyph('num_20_flag', cx2 - 70, cy - 2, 34, mono=CREAM)
    for k in range(5):
        b.circle(cx2 - 26 + k * 17, cy + 16, 6, fill=CREAM)
    b.rect(cx2 - 56, cy + 34, cx2 + 56, cy + 74, fill=JADE, r=9)
    b.glyph('way_footprints', cx2 - 50, cy + 37, 34, mono=CREAM)
    b.glyph('way_assembly', cx2 + 14, cy + 37, 34, mono=CREAM)
    b.text(cx2, cy + 79, '地震预警', 15, False, CREAM, anchor='ma', zh=True)
    b.text(cx2, cy + R + 14, 'quake alert: 25 s, walk to plaza', 16, False, INK, anchor='ma')
    # rules
    rx = cx2 + R + 30
    rw = x0 + w - rx
    rules = ['Phone = palm mirror: a round black-glass disc, about 8 cm, in a cream ceramic rim with a carved hook band; '
             'the turquoise bead is the button; worn on a woven cord. Never a slab, never an app grid.',
             'Date = day sign + 1-13 dots; year in the turquoise cartouche. Status: rising dots = signal, turquoise dots = charge.',
             'Voice first: the AI speaks as a slow smoke-grey shimmer in the glass; pictures and glyphs, never letters.',
             'Quake alert (this world\'s SASMEX): every mirror turns red and turquoise, two-fold, never four-fold; '
             'Ollin in the stepped triangle, seconds as flag + dots, route to the assembly plaza.',
             'Chinese line (here 地震预警, "earthquake early warning") only under glyphs, smaller.',
             'On screen in renders: plain glowing glass only; UI is composited in code.']
    yy = y + 4
    for t in rules:
        b.circle(rx + 6, yy + 10, 5, fill=RED)
        yy = b.para(rx + 20, yy, t, rw - 20, 16, fill=INK) + 8
    # ticket gate screen: line mark, fare in cacao + dots, footprints = go
    gy = yy + 8
    b.rect(rx, gy, rx + rw, gy + 104, fill=(30, 28, 26), r=12)
    roundel(b, rx + 14, gy + 12, 80, LINES[3])
    b.rect(rx + 110, gy + 18, rx + 214, gy + 88, fill=CREAM, r=8)
    b.glyph('shop_money', rx + 116, gy + 22, 62)
    for k in range(2):
        b.circle(rx + 190, gy + 38 + k * 24, 7.5, fill=RED)
    b.rect(rx + rw - 110, gy + 12, rx + rw - 14, gy + 92, fill=JADE, r=8)
    b.glyph('way_footprints', rx + rw - 102, gy + 18, 72, mono=CREAM)
    b.para(rx, gy + 112, 'ticket gate: Acatl line; fare = money mark + 2 dots; footprints = walk on', rw, 16, fill=INK)


def sec_packaging(b, x0, y0, w):
    b.heading(x0, y0, 9, 'Packaging and the second language', '')
    y = y0 + 60
    # amaranth pack
    px, pw, ph = x0, 196, 250
    b.rect(px, y, px + pw, y + ph, fill=CREAM, outline=INK, w=3, r=8)
    b.rect(px, y, px + pw, y + 34, fill=RED, r=8)
    b.rect(px, y + 22, px + pw, y + 34, fill=RED)
    b.glyph('shop_amaranth', px + 38, y + 44, 120)
    b.glyph('place_xochimilco', px + 10, y + ph - 76, 66)
    for k in range(6):   # weight 6 x 20 = 120 units? keep simple: dots = portions
        b.circle(px + 98 + (k % 3) * 26, y + ph - 56 + (k // 3) * 26, 9, fill=INK)
    b.text(px, y + ph + 10, 'amaranth: maker glyph,', 16, False, INK)
    b.text(px, y + ph + 30, '6 portions (dots)', 16, False, INK)
    # chocolate bar
    cx_ = px + pw + 26
    cw_, ch_ = 240, 118
    b.rect(cx_, y, cx_ + cw_, y + ch_, fill=BROWN, outline=INK, w=3, r=6)
    src = Image.open(os.path.join(OUT, 'ornament_ref.png')).convert('RGB')
    band = src.crop((0, int(300 / 1080 * src.height), int(src.width * 0.5), int(470 / 1080 * src.height)))
    bh = b.s(30)
    band = band.resize((int(band.width * bh / band.height), bh), Image.LANCZOS)
    tile = Image.new('RGB', (b.s(cw_ - 6), bh))
    for tx0 in range(0, tile.width, band.width):
        tile.paste(band, (tx0, 0))
    b.pastes(tile, cx_ + 3, y + ch_ - 34)
    b.circle(cx_ + 60, y + 42, 32, fill=CREAM, outline=INK, w=2)
    b.glyph('shop_cacao', cx_ + 32, y + 14, 56)
    # price tag in cacao beans: bean + flag + dots
    tx = cx_ + 120
    b.rect(tx, y + 14, tx + 108, y + 72, fill=CREAM, outline=INK, w=2, r=6)
    b.glyph('shop_money', tx + 4, y + 18, 50)
    for k in range(3):
        b.circle(tx + 66 + k * 14, y + 44, 5, fill=RED)
    b.text(cx_ + cw_ / 2, y + ch_ + 8, 'chocolate: price = bean mark + 3 dots', 16, False, INK, anchor='ma')
    # station sign with Chinese second line
    sy = y + 168
    sx, sw, sh = cx_, x0 + w - cx_, 150
    b.rect(sx, sy, sx + sw, sy + sh, fill=INK, r=10)
    b.rect(sx + 12, sy + 12, sx + 112, sy + 104, fill=CREAM, r=6)
    b.glyph('place_templomayor', sx + 16, sy + 14, 92)
    b.text(sx + 62, sy + 112, '大神庙站', 20, False, CREAM, anchor='ma', zh=True)
    roundel(b, sx + 128, sy + 24, 84, LINES[0])
    roundel(b, sx + 222, sy + 24, 84, LINES[1])
    b.line([(sx + 330, sy + 20), (sx + 330, sy + sh - 20)], (90, 86, 80), 2)
    p = Pen(b.s(140), 3, mono=CREAM, light=M.LIGHT)
    for i, (fx, fy) in enumerate(((20, 62), (50, 38), (80, 62))):
        M.footprint(p, fx, fy, 1.15, 90, fill=FIG, mirror=(i % 2 == 0))
    b.pastes(p.image(), sx + 346, sy + 6)
    b.rect(sx + 494, sy + 12, sx + 594, sy + 104, fill=CREAM, r=6)
    b.glyph('place_tlatelolco', sx + 498, sy + 16, 92)
    b.rect(sx + sw - 196, sy + 12, sx + sw - 12, sy + sh - 12, fill=JADE, r=8)
    b.glyph('way_exit', sx + sw - 190, sy + 24, 92, mono=CREAM)
    b.text(sx + sw - 54, sy + 56, '出口', 30, False, CREAM, anchor='ma', zh=True)
    b.text(sx, sy + sh + 8, 'Station panel: here Templo Mayor (大神庙站, "Great Temple station"); walk to Tlatelolco; exit (出口, "exit").', 16, True, INK)
    # second example: Chinese is never alone
    ey = y + ph + 60
    b.rect(px, ey, px + 196, ey + 80, fill=PANEL, outline=RED, w=3, r=8)
    b.text(px + 98, ey + 10, '出口', 30, False, MUTED, anchor='ma', zh=True)
    b.line([(px + 20, ey + 70), (px + 176, ey + 10)], RED, 5)
    b.text(px + 98, ey + 86, 'wrong: Chinese alone', 16, True, RED, anchor='ma')
    # rules block
    ry = sy + sh + 42
    rules = ['SECOND LANGUAGE = Chinese (Silver Route partner), simplified characters, plain sans.',
             'Always under or beside a glyph block, at most 40% of the glyph height; never alone, never larger, never on shop marks.',
             'Only verified phrases from script_spec.json (no machine-made Chinese).']
    yy = ry
    for i, t in enumerate(rules):
        yy = b.para(sx, yy, t, sw, 16, bold=(i == 0), fill=INK) + 6


# ------------------------------------------------------------------ outputs
def export_glyphs():
    os.makedirs(GLYPH_DIR, exist_ok=True)
    for gid in M.ORDER:
        p = Pen(512, 4, light=M.LIGHT)
        M.GLYPHS[gid]['fn'](p)
        p.image().save(os.path.join(GLYPH_DIR, f'{gid}.png'), optimize=True)
        q = Pen(512, 4, mono=INK, light=M.LIGHT)
        M.GLYPHS[gid]['fn'](q)
        q.image().save(os.path.join(GLYPH_DIR, f'{gid}_mono.png'), optimize=True)


def hexc(c):
    return '#%02X%02X%02X' % tuple(c[:3])


def write_spec():
    signs = []
    for gid in M.ORDER:
        G = M.GLYPHS[gid]
        signs.append({k: G[k] for k in ('id', 'family', 'name', 'nahuatl', 'meaning', 'construction', 'usage', 'colours')}
                     | {'files': {'colour': f'canon/mexica/glyphs/{gid}.png', 'mono': f'canon/mexica/glyphs/{gid}_mono.png'}})
    spec = {
        'world': 'mexica',
        'title': 'Mexica 2035 script and signage system (tlahcuilolli)',
        'version': 'v1.1, 31 Oct 2026 (device UI redrawn as palm mirrors)',
        'board': 'canon/mexica/script_board.png',
        'builder': 'scripts/script_boards/mexica.py (glyphs in mexica_glyphs.py, kit in glyphkit.py)',
        'system': {
            'basis': ('Evolution of the real Nahua (Aztec) script: logograms plus phonetic rebus signs (a, e, o, te, pan, tlan were already '
                      'syllabic before 1520, as in the Codex Mendoza place names), the 20 tonalpohualli day signs and vigesimal dot numerals. '
                      'With no conquest the script was never replaced by the Latin alphabet; it was standardised for print in the 1700s-1800s '
                      'and for screens in the 1980s: one contour weight, flat pigment fills, heads facing left, one block per word.'),
            'block': 'A word is one square-ish block: main sign, phonetic complements inside or under it, on a short ground line for places. Blocks run left to right, top to bottom.',
            'numerals': 'Additive vigesimal, no zero: dot = 1 (rows of five, half-dot gap), flag (pantli) = 20, feather/hair (tzontli) = 400, pouch (xiquipilli) = 8000. NO bars: bar-and-dot is Maya/Zapotec.',
            'calendar': 'Years by year bearer in a turquoise cartouche (2035 = 10 Acatl; 2027 New Fire = 2 Acatl). Days = 1-13 dots + day sign (19 Sep 2035, the quake drill day = 4 Mazatl, Caso correlation: 13 Aug 1521 Julian = 1 Coatl). Gregorian numbers only for foreign trade, written in dots.',
            'direction': 'Footprint trails (otli) show direction; no arrows.',
            'earthquake': 'Ollin (movement) is the one earthquake sign.',
            'frames': {'warning': 'stepped talud triangle, red border, cream field, black figure',
                       'prohibition': 'red ring with a red obsidian-blade slash',
                       'instruction': 'turquoise rounded square, cream figure', 'safe/exit': 'jade rounded square, cream figure',
                       'shop': 'cream disc, black rim, red inner ring, colour glyph',
                       'directional panel': 'black panel, cream glyphs; destination place glyph on a cream inset; exit in jade'},
            'transit_lines': [{'n': l['n'], 'name': l['name'], 'day_sign': l['sign'], 'colour': hexc(l['col']), 'mode': l['mode'],
                               'frame': {'rail': 'disc', 'water': 'rounded square with wave', 'cable': 'diamond'}[l['mode']]} for l in LINES],
            'second_language': {
                'language': 'Chinese (simplified, plain sans), the Silver Route partner',
                'rule': 'Always under or beside a glyph block, at most 40% of the glyph height, never alone, never larger, never on shop marks; only verified phrases.',
                'verified_phrases': {'大神庙站': 'Great Temple (Templo Mayor) station', '出口': 'exit', '地震预警': 'earthquake early warning'}},
        },
        'palette': {'tezontle red': hexc(RED), 'turquoise': hexc(TURQ), 'cream': hexc(CREAM), 'black': hexc(INK),
                    'codex ochre (glyph figures, line 3)': hexc(OCHRE), 'jade (glyph figures, safe/exit, line 4)': hexc(JADE),
                    'brown (glyph figures)': hexc(BROWN), 'stone (glyph figures)': hexc(M.STONE), 'cochineal purple (transit line 5 only)': hexc(PURPLE)},
        'rules_for_code_added_signs_and_captions': [
            'Renders never contain glyphs or text (NO TEXT RULE). Signs, screens and labels are plain glowing panels in the render; glyphs are composited in code from canon/mexica/glyphs/ only when a frame needs a legible sign.',
            'Composite only signs listed here; never invent a glyph in post, never use Latin letters, digits, logos or flags inside the fiction.',
            'Use the _mono files tinted cream on black/jade/turquoise panels for signage; use colour files on cream for shop marks, packaging and codex-style art.',
            'Respect perspective and lighting: warp the glyph to the panel plane, match blur/grain, keep it at most as sharp as the surrounding plate.',
            'Direction is always a footprint trail rotated to the direction of travel; never an arrow.',
            'Numbers: dots in rows of five, flags, feathers, pouches. Never bars.',
            'Chinese second line only from verified_phrases, under the glyph block at <=40% glyph height, never alone.',
            'Bible captions (scripts/caption.py, English, DejaVu Sans Bold) are out-of-world labels: they sit in the dark caption box at the bottom-left of a cell and never on an in-world sign.',
            'Four-fold rotationally symmetric light patterns are banned (they read as swastikas); Ollin is two-fold, two colours.',
            'Ornament around signs only from canon/mexica/ornament_ref.png; never a Greek-key meander.',
        ],
        'render_prompt_sentence': ('Reference image 3 is the script and signage board: signs are plain glowing panels; if a sign shape is shown, '
                                   'it is a simple pictogram silhouette in this style, never letters, numbers or pseudo-script.'),
        'signs': signs,
    }
    with open(os.path.join(OUT, 'script_spec.json'), 'w') as fh:
        json.dump(spec, fh, ensure_ascii=False, indent=1)


def build():
    b = Board()
    header(b)
    m = 60
    gx = 40
    # row 1
    y1 = 190
    sec_places(b, m, y1, 2140)
    sec_numerals(b, m + 2140 + gx + 30, y1, W - 2 * m - 2140 - gx - 30)
    # row 2
    y2 = 735
    sec_days(b, m, y2, W - 2 * m)
    # rows 3-4: three columns
    cw = (W - 2 * m - 2 * gx) / 3
    xs = [m, m + cw + gx, m + 2 * (cw + gx)]
    y3 = 1030
    sec_wayfinding(b, xs[0], y3, cw)
    sec_transit(b, xs[1], y3, cw)
    sec_warnings(b, xs[2], y3, cw)
    y4 = 1560
    sec_shops(b, xs[0], y4, cw)
    sec_device(b, xs[1], y4, cw)
    sec_packaging(b, xs[2], y4, cw)
    # column rules
    for x in (xs[1] - gx / 2, xs[2] - gx / 2):
        b.line([(x, y3), (x, H - 50)], (196, 192, 184), 2)
    b.line([(m, y2 - 18), (W - m, y2 - 18)], (196, 192, 184), 2)
    b.line([(m, y3 - 18), (W - m, y3 - 18)], (196, 192, 184), 2)
    b.line([(m, y4 - 22), (W - m, y4 - 22)], (196, 192, 184), 2)
    b.line([(m + 2140 + gx / 2 + 15, y1), (m + 2140 + gx / 2 + 15, y2 - 30)], (196, 192, 184), 2)
    b.save(os.path.join(OUT, 'script_board.png'))


if __name__ == '__main__':
    build()
    if '--board-only' not in sys.argv:
        export_glyphs()
        write_spec()
    print('ok')
