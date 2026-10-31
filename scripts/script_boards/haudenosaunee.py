#!/usr/bin/env python3
"""Haudenosaunee (Longhouse Confederacy) script and signage board, built in code.

24 wampum signs on a 13x13 bead grid + 9 clan symbols + bead-string numerals + five 2035 mockups.

Outputs (paths relative to the repo root):
  canon/haudenosaunee/script_board.png   3840x2160 reference board (also an optional reference image for renders)
  canon/haudenosaunee/script_spec.json   sign inventory, grammar, clan key, numerals, usage and caption rules
  canon/haudenosaunee/glyphs/*.png       transparent PNGs: 24 wampum signs, 9 clan plaques (+ silhouettes),
                                         bead-string numerals 0-9 (light/dark), the white-pine livery emblem

Run with any Python that has Pillow (the project uses a scratch venv):
  <venv>/bin/python scripts/script_boards/haudenosaunee.py
Palette and motifs follow canon/haudenosaunee/ornament_ref.png. Self-contained.
"""
import json
import math
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT_BOARD = os.path.join(ROOT, 'canon', 'haudenosaunee', 'script_board.png')
OUT_SPEC = os.path.join(ROOT, 'canon', 'haudenosaunee', 'script_spec.json')
OUT_GLYPHS = os.path.join(ROOT, 'canon', 'haudenosaunee', 'glyphs')
REL_GLYPHS = 'canon/haudenosaunee/glyphs/'

# ---------------------------------------------------------------- palette (sampled from ornament_ref.png)
P = {
    'purple': (62, 38, 78), 'white': (238, 234, 224), 'cream': (237, 230, 214), 'charcoal': (58, 58, 60),
    'black': (21, 21, 21), 'navy': (31, 42, 68), 'olive': (79, 86, 52), 'oxblood': (107, 31, 36),
    'tan': (176, 139, 94), 'forest': (31, 74, 53), 'red': (200, 40, 50), 'blue': (60, 110, 190),
    'yellow': (230, 190, 60), 'green': (70, 140, 80), 'pink': (225, 120, 150),
}
BG = (214, 212, 208)          # ornament_ref board grey
INK = (24, 22, 26)
GREY = (92, 88, 90)
LEATHER = (66, 48, 38)        # belt edge / band frame
FRAME = (120, 100, 80)        # ornament_ref belt outline
TIMBER = (150, 112, 74)       # glulam sign frames
SCREEN = (18, 17, 22)
HEX = {k: '#%02X%02X%02X' % v for k, v in P.items()}
GAP = {'purple': (40, 24, 52), 'white': (196, 190, 180), 'red': (130, 24, 32)}   # thread colour between beads

# ---------------------------------------------------------------- fonts
def _font_paths():
    paths = []
    try:
        import matplotlib
        d = os.path.join(matplotlib.get_data_path(), 'fonts', 'ttf')
        paths.append((os.path.join(d, 'DejaVuSans.ttf'), os.path.join(d, 'DejaVuSans-Bold.ttf')))
    except Exception:
        pass
    paths += [('/Library/Fonts/DejaVuSans.ttf', '/Library/Fonts/DejaVuSans-Bold.ttf'),
              ('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'),
              ('/System/Library/Fonts/Supplemental/Arial.ttf', '/System/Library/Fonts/Supplemental/Arial Bold.ttf')]
    for reg, bold in paths:
        if os.path.exists(reg) and os.path.exists(bold):
            return reg, bold
    return None, None


FONT_REG, FONT_BOLD = _font_paths()
_FC = {}


def font(size, bold=False):
    key = (size, bold)
    if key not in _FC:
        path = FONT_BOLD if bold else FONT_REG
        _FC[key] = ImageFont.truetype(path, size) if path else ImageFont.load_default()
    return _FC[key]


# ---------------------------------------------------------------- geometry helpers
def bz(p0, p1, p2, p3, n=24):
    out = []
    for i in range(n + 1):
        t = i / n
        u = 1 - t
        out.append((u ** 3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t ** 3 * p3[0],
                    u ** 3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t ** 3 * p3[1]))
    return out


def tube(center, w0, w1=None):
    if w1 is None:
        w1 = w0
    L, R = [], []
    n = len(center)
    for i, (x, y) in enumerate(center):
        if i == 0:
            dx, dy = center[1][0] - x, center[1][1] - y
        elif i == n - 1:
            dx, dy = x - center[i - 1][0], y - center[i - 1][1]
        else:
            dx, dy = center[i + 1][0] - center[i - 1][0], center[i + 1][1] - center[i - 1][1]
        m = math.hypot(dx, dy) or 1
        nx, ny = -dy / m, dx / m
        w = (w0 + (w1 - w0) * i / max(1, n - 1)) / 2
        L.append((x + nx * w, y + ny * w))
        R.append((x - nx * w, y - ny * w))
    return L + R[::-1]


def ell(cx, cy, rx, ry, deg=0, n=48):
    a = math.radians(deg)
    ca, sa = math.cos(a), math.sin(a)
    pts = []
    for i in range(n):
        t = 2 * math.pi * i / n
        x, y = rx * math.cos(t), ry * math.sin(t)
        pts.append((cx + x * ca - y * sa, cy + x * sa + y * ca))
    return pts


# ---------------------------------------------------------------- canvas wrapper (supersampled)
class Pen:
    """Draws in final-pixel coordinates on a supersampled image."""

    def __init__(self, img, scale):
        self.img, self.S = img, scale
        self.d = ImageDraw.Draw(img)

    def _s(self, v):
        return v * self.S

    def rect(self, x0, y0, x1, y1, fill=None, outline=None, width=1, radius=0):
        b = [self._s(x0), self._s(y0), self._s(x1) - 1, self._s(y1) - 1]
        if radius:
            self.d.rounded_rectangle(b, radius=self._s(radius), fill=fill, outline=outline,
                                     width=int(self._s(width)) if outline else 0)
        else:
            self.d.rectangle(b, fill=fill, outline=outline, width=int(self._s(width)) if outline else 0)

    def poly(self, pts, fill=None, outline=None, width=1):
        self.d.polygon([(self._s(x), self._s(y)) for x, y in pts], fill=fill, outline=outline,
                       width=int(self._s(width)) if outline else 1)

    def line(self, pts, fill, width):
        self.d.line([(self._s(x), self._s(y)) for x, y in pts], fill=fill, width=max(1, int(round(self._s(width)))),
                    joint='curve')

    def circle(self, cx, cy, r, fill=None, outline=None, width=1):
        self.d.ellipse([self._s(cx - r), self._s(cy - r), self._s(cx + r), self._s(cy + r)], fill=fill, outline=outline,
                       width=int(self._s(width)) if outline else 0)

    def text(self, x, y, s, size, bold=False, fill=INK, anchor='la'):
        self.d.text((self._s(x), self._s(y)), s, font=font(int(size * self.S), bold), fill=fill, anchor=anchor)

    def tw(self, s, size, bold=False):
        b = self.d.textbbox((0, 0), s, font=font(int(size * self.S), bold))
        return (b[2] - b[0]) / self.S

    def wrap(self, x, y, s, size, maxw, bold=False, fill=INK, lh=1.25, anchor='la'):
        words, lines, cur = s.split(), [], ''
        for w in words:
            t = (cur + ' ' + w).strip()
            if self.tw(t, size, bold) <= maxw:
                cur = t
            else:
                lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
        for i, ln in enumerate(lines):
            self.text(x, y + i * size * lh, ln, size, bold, fill, anchor)
        return y + len(lines) * size * lh


# ---------------------------------------------------------------- the 24 wampum signs (13x13 bead grid)
N = 13


class Grid:
    def __init__(self):
        self.on = set()

    def p(self, c, r):
        if 0 <= c < N and 0 <= r < N:
            self.on.add((c, r))

    def off(self, c, r):
        self.on.discard((c, r))

    def h(self, r, c0, c1):
        for c in range(c0, c1 + 1):
            self.p(c, r)

    def v(self, c, r0, r1):
        for r in range(r0, r1 + 1):
            self.p(c, r)

    def box(self, c0, r0, c1, r1):
        for r in range(r0, r1 + 1):
            self.h(r, c0, c1)

    def mirror(self):
        g = Grid()
        g.on = {(N - 1 - c, r) for c, r in self.on}
        return g


def _figure(g, cx, arms=True, legs_apart=True, top=1):
    """Wampum human figure (as the hand-in-hand band of ornament_ref): head, block body, arms out, legs."""
    g.box(cx - 1, top, cx + 1, top + 1)            # head
    g.p(cx, top + 2)                               # neck
    g.box(cx - 1, top + 3, cx + 1, top + 6)        # body
    if arms:
        g.h(top + 3, cx - 3, cx + 3)
    if legs_apart:
        g.v(cx - 1, top + 7, top + 9); g.v(cx + 1, top + 7, top + 9)


def _wave(g, base, period=4):
    for c in range(N):
        g.p(c, base + [1, 0, 0, 1][c % period])


def _longhouse_plan(g, c0, c1, r0=3, r1=9, open_left=False, open_right=False):
    g.h(r0, c0 + 1, c1 - 1); g.h(r1, c0 + 1, c1 - 1)
    for r in range(r0 + 1, r1):
        if not (open_left and r0 + 2 <= r <= r1 - 2):
            g.p(c0, r)
        if not (open_right and r0 + 2 <= r <= r1 - 2):
            g.p(c1, r)


def build_grid(key):
    g = Grid()

    def rows(d):
        for r, (a, b) in d.items():
            g.h(r, a, b)

    if key == 'pine':
        rows({1: (6, 6), 2: (5, 7), 3: (4, 8), 4: (5, 7), 5: (3, 9), 6: (2, 10), 7: (4, 8), 8: (2, 10), 9: (1, 11)})
        g.v(6, 10, 10); g.h(11, 1, 11)
    elif key == 'fire':
        for c in range(N):
            for r in range(N):
                d = abs(c - 6) + abs(r - 6)
                if d in (5, 6) or d <= 2:
                    g.p(c, r)
    elif key in ('east_door', 'west_door'):
        rows({3: (1, 7), 4: (0, 8), 5: (0, 8), 6: (0, 8), 7: (0, 8), 8: (0, 8), 9: (1, 7)})
        for c in range(2, 9):
            g.off(c, 6)                    # central aisle, open at the east end = the door
        g.p(9, 6)
        g.v(10, 4, 8); g.v(11, 5, 7); g.p(12, 6)
        if key == 'west_door':
            g = g.mirror()
    elif key == 'lake':
        for base in (1, 5, 9):
            for c in range(N):
                r = base + [1, 0, 0, 1][c % 4]
                g.p(c, r); g.p(c, r + 1)
    elif key == 'here':
        for c in range(N):
            for r in range(N):
                d = math.hypot(c - 6, r - 6)
                if 4.4 <= d <= 6.1:
                    g.p(c, r)
        g.box(5, 5, 7, 7)
    elif key == 'path':
        _figure(g, 6, top=0)
        g.off(5, 9); g.off(7, 9)
        g.p(4, 9); g.p(8, 9)
        g.h(11, 0, 12)
    elif key == 'tram':
        g.h(0, 4, 8); g.p(6, 1)
        rows({2: (3, 9), 3: (2, 10), 4: (2, 10), 5: (2, 10), 6: (2, 10), 7: (2, 10), 8: (2, 10), 9: (2, 10)})
        g.box(2, 10, 10, 10)
        for c in range(4, 9):
            for r in range(4, 7):
                g.off(c, r)                # windscreen
        g.off(4, 9); g.off(8, 9)           # headlights
        g.box(3, 11, 4, 11); g.box(8, 11, 9, 11)
        g.h(12, 0, 12)
    elif key == 'ferry':
        rows({3: (5, 9), 4: (4, 9), 5: (4, 9)})
        g.off(5, 4); g.off(7, 4)
        rows({6: (0, 12), 7: (1, 11), 8: (2, 10)})
        for c in range(N):
            g.p(c, 10 + [1, 0, 0, 1][c % 4])
    elif key == 'meeting':
        for cx in (3, 9):
            g.box(cx - 1, 1, cx + 1, 2); g.p(cx, 3)
            g.box(cx - 1, 4, cx + 1, 7)
            g.v(cx - 1, 8, 10); g.v(cx + 1, 8, 10)
        g.h(4, 0, 12)
    elif key == 'door':
        for c in range(N):
            for r in range(N):
                inside = ((r <= 6.5 and math.hypot(c - 6, r - 6.5) <= 5.7) or (6.5 < r <= 11 and 1 <= c <= 11))
                if inside:
                    g.p(c, r)
        for c in range(5, 8):
            for r in range(7, 12):
                g.off(c, r)
        g.off(6, 6)
        g.off(6, 1); g.off(6, 2)      # smoke hole at the ridge
    elif key == 'go':
        g.box(1, 5, 5, 7)
        for i, c in enumerate(range(6, 12)):
            g.v(c, 1 + i, 11 - i)
    elif key == 'food':
        g.h(11, 0, 12)
        for cx in (2, 6, 10):
            g.h(10, cx - 1, cx + 1)
        g.v(6, 1, 9)                                                # corn
        for c, r in [(7, 3), (8, 2), (5, 5), (4, 4), (7, 7), (8, 6)]:
            g.p(c, r)
        g.v(2, 6, 9); g.p(1, 5); g.p(1, 6); g.p(2, 4); g.p(3, 5)    # bean vine curl
        g.box(9, 7, 11, 8); g.p(10, 9); g.p(10, 6)                  # squash leaf
    elif key == 'water':
        rows({1: (6, 6), 2: (6, 6), 3: (5, 7), 4: (5, 7), 5: (4, 8), 6: (3, 9), 7: (3, 9), 8: (3, 9), 9: (3, 9),
              10: (4, 8), 11: (5, 7)})
        g.off(4, 7); g.off(4, 8)
    elif key == 'medicine':
        g.p(6, 0)
        g.h(1, 3, 4); g.h(1, 8, 9); g.h(2, 4, 8)
        rows({4: (2, 10), 5: (1, 11), 6: (1, 11), 7: (2, 10), 8: (3, 9), 9: (4, 8), 10: (5, 7), 11: (6, 6)})
        for c, r in [(4, 6), (8, 6), (6, 8)]:
            g.off(c, r)
    elif key == 'home':
        rows({3: (2, 10), 4: (1, 11), 5: (0, 12), 6: (0, 12), 7: (0, 12), 8: (0, 12), 9: (0, 12), 10: (0, 12)})
        for c in (3, 6, 9):
            g.off(c, 4)                    # smoke holes along the ridge
        g.box(5, 8, 7, 10)
        for c in range(5, 8):
            for r in range(8, 11):
                g.off(c, r)                # door
        g.h(11, 0, 12)
    elif key == 'learn':
        # elder and child side by side (not joined, unequal: not MEETING)
        g.box(2, 1, 4, 2); g.p(3, 3); g.box(2, 4, 4, 8); g.h(4, 1, 5); g.v(2, 9, 11); g.v(4, 9, 11)
        g.box(8, 5, 10, 6); g.p(9, 7); g.box(8, 8, 10, 9); g.h(8, 7, 11); g.v(8, 10, 11); g.v(10, 10, 11)
    elif key == 'exchange':
        g.box(1, 3, 8, 4); g.v(9, 1, 6); g.v(10, 2, 5); g.v(11, 3, 4)       # arrow right, above
        g.box(4, 8, 11, 9); g.v(3, 6, 11); g.v(2, 7, 10); g.v(1, 8, 9)      # arrow left, below
    elif key == 'record':
        g.box(2, 4, 10, 8)
        for c, r in [(6, 5), (5, 6), (7, 6), (6, 7)]:
            g.off(c, r)
        for r in (4, 6, 8):
            g.h(r, 0, 1); g.h(r, 11, 12)
    elif key == 'seven':
        g.box(5, 10, 7, 12)                # the present
        for c in (0, 2, 4, 6, 8, 10, 12):  # seven generations: seven tube beads in an arch over it
            y = 9.2 - 6.4 * math.sqrt(max(0.0, 1 - ((c - 6) / 6.6) ** 2))
            r0 = int(round(y))
            g.v(c, r0, r0 + 2)
    elif key == 'help':
        g.box(3, 6, 9, 10); g.h(11, 4, 8)
        g.v(3, 3, 5); g.v(5, 1, 5); g.v(7, 2, 5); g.v(9, 4, 5)
        g.p(2, 7); g.p(1, 6); g.p(2, 8)
    elif key == 'grove':
        rows({1: (6, 6), 2: (5, 7), 3: (4, 8), 4: (5, 7), 5: (4, 8), 6: (4, 8), 7: (4, 8)})
        g.v(6, 8, 10)
        for cx in (2, 10):
            g.p(cx, 5); g.h(6, cx - 1, cx + 1); g.h(7, cx - 1, cx + 1); g.h(8, cx - 2, cx + 2); g.v(cx, 9, 10)
        g.h(11, 0, 12)
    elif key == 'caution':
        for base in (3, 7):
            for c in range(N):
                g.p(c, base + [0, 1, 2, 1][c % 4])
    elif key == 'stop':
        g.box(1, 5, 11, 7)
    else:
        raise KeyError(key)
    return g


SIGNS = [
    # id, key, english name, meaning, group, polarity, source, construction, usage
    ('W01', 'pine', 'CONFEDERACY', 'the Great Tree: Confederacy-run, public service', 'I', 'purple',
     'Tree of Peace (Great Law; a public emblem) as a white pine; rigid signs only',
     'Purple ground; solid white pine of stacked tiers on a short trunk; a wide root row (the white roots spreading).',
     'Prefix for anything run by the Confederacy: council offices, public transit, clinics, schools. Rigid sign panels and plaques only (canon: the pine is never on banners, pennants or flags).'),
    ('W02', 'fire', 'COUNCIL FIRE', 'council house, civic hall; Onondaga as a destination', 'I', 'purple',
     'belt vocabulary: an outlined figure for a fire or nation (design-level, no specific belt quoted)',
     'Purple ground; double-bead diamond outline; small solid white diamond at the centre (the fire).',
     'Council houses and civic halls; on intercity panels it names Onondaga, the city of the council fire.'),
    ('W03', 'east_door', 'EASTERN DOOR', 'eastbound; toward Skahnéhtati', 'I', 'purple',
     '2035 coinage on the longhouse metaphor (Mohawk keep the Eastern Door)',
     'Purple ground; solid longhouse plan with its central aisle open at the right (east) end; an arrowhead outside the door.',
     'Direction east on every east-west street and tram line; on intercity panels it names Skahnéhtati.'),
    ('W04', 'west_door', 'WESTERN DOOR', 'westbound; toward Ganondagan', 'I', 'purple',
     '2035 coinage on the longhouse metaphor (Seneca keep the Western Door)',
     'Mirror of EASTERN DOOR: the aisle opens at the left (west) end.',
     'Direction west; on intercity panels it names Ganondagan. Mirrored so the pair differs by shape, not colour.'),
    ('W05', 'lake', 'LAKE', 'lakeshore, lakeward, harbour', 'I', 'purple',
     '2035 coinage', 'Purple ground; three double-bead white wave rows.',
     'Toward the lake; harbours and shore paths. With FERRY it marks a pier.'),
    ('W06', 'here', 'HERE', 'you are here, centre of a plan', 'I', 'white',
     '2035 coinage', 'White ground; purple bead ring; solid purple centre square.',
     'YOU ARE HERE on every map and plan; the home position on devices.'),
    ('W07', 'path', 'PATH', 'footpath, greenway, walkway', 'II', 'purple',
     'belt vocabulary: the wampum human figure (as ornament_ref) on a white path row',
     'Purple ground; one wampum figure, legs apart, above a full-width white path row.',
     'Footpaths, greenways along every east-west street, stairs (with GO pointing down).'),
    ('W08', 'tram', 'TRAM', 'tram, rail, station', 'II', 'purple',
     '2035 coinage (head-on car under a barrel roof, the city roof grammar)',
     'Purple ground; tram seen head-on: rounded barrel roof, pantograph, wide windscreen, two headlights, wheels on a rail row.',
     'Tram stops, rail stations, platforms. Followed by a direction sign and a bead-string line numeral.'),
    ('W09', 'ferry', 'FERRY', 'ferry, vessel, pier', 'II', 'purple',
     '2035 coinage', 'Purple ground; hull and cabin with two windows, a wave row below.',
     'Ferry piers and water taxis (lake, harbour, Tkaronto).'),
    ('W10', 'meeting', 'MEETING', 'interchange, meeting point, messages', 'II', 'purple',
     'belt vocabulary: linked human figures (ornament_ref hand-in-hand band)',
     'Purple ground; two wampum figures joined by one continuous arm row.',
     'Transfer points between lines, meeting points, the messages app on devices.'),
    ('W11', 'door', 'DOOR', 'entrance, exit, gate', 'II', 'purple',
     '2035 coinage (longhouse gable end seen head-on)',
     'Purple ground; solid white barrel-vault gable with a purple door opening and a ridge smoke hole.',
     'Entrances; EXIT is DOOR followed by GO pointing away from the space.'),
    ('W12', 'go', 'GO', 'this way (the only sign that rotates)', 'II', 'purple',
     '2035 coinage', 'Purple ground; white arrow, short shaft and stepped head, pointing right.',
     'Direction. Rotated in 90-degree steps only (right, left, up = straight on, down = level below).'),
    ('W13', 'food', 'FOOD', 'food, kitchen, market produce', 'III', 'purple',
     'Three Sisters as knee-high hills (canon)',
     'Purple ground; three small hills; corn stalk with leaves on the centre hill, bean curl on the left, squash leaf on the right.',
     'Eating places, kitchens, produce markets, cooperative stores.'),
    ('W14', 'water', 'WATER', 'drinking water, washrooms', 'III', 'white',
     '2035 coinage', 'White ground; purple drop with a small white highlight.',
     'Drinking fountains, washrooms, baths.'),
    ('W15', 'medicine', 'MEDICINE', 'clinic, pharmacy, first aid', 'III', 'white',
     'the strawberry as the medicine berry (public Strawberry ceremony tradition); 2035 coinage',
     'White ground; purple strawberry with white seeds under a leaf crown.',
     'Clinics, hospitals, pharmacies, first aid. Never a cross of any kind.'),
    ('W16', 'home', 'HOME', 'housing, lodging, guest house', 'III', 'purple',
     '2035 coinage (longhouse side elevation under its barrel roof)',
     'Purple ground; long solid longhouse seen from the side: rounded barrel roof, three ridge smoke holes, a door, a ground row.',
     'Housing, guest houses and hotels; home on a device. A clan symbol before it = that clan\'s houses.'),
    ('W17', 'learn', 'LEARNING', 'school, library, museum', 'III', 'purple',
     '2035 coinage (knowledge passed between generations)', 'Purple ground; a tall elder figure and a small child figure side by side, not joined (MEETING is two equal joined figures).',
     'Schools, language-immersion houses, universities, libraries, museums.'),
    ('W18', 'exchange', 'EXCHANGE', 'market, trade, customs, treaty-port desk', 'III', 'purple',
     '2035 coinage', 'Purple ground; two white arrows, the upper pointing right, the lower pointing left.',
     'Markets, exchange desks, Tkaronto customs, trade houses.'),
    ('W19', 'record', 'RECORD', 'information point, archive, data', 'IV', 'white',
     'a belt as a record (wampum as the culture\'s own information technology); 2035 coinage',
     'White ground; purple belt with a small open diamond woven in, three fringe strands at each end.',
     'Information points, archives, any record or data screen; the record icon on devices.'),
    ('W20', 'seven', 'SEVEN GENERATIONS', 'reviewed: passed the seventh-generation review', 'IV', 'purple',
     '2035 invention (the seventh-generation principle as a civic mark)',
     'Purple ground; a small solid square (the present) under an arch of seven upright tube beads (the generations ahead).',
     'Mark carried by every AI, device and service that passed the review; the review authority\'s offices.'),
    ('W21', 'help', 'HELP', 'help point, peacekeepers, emergency', 'IV', 'white',
     '2035 coinage', 'White ground; purple open hand, four fingers and thumb.',
     'Help points, peacekeeper posts, emergency call points.'),
    ('W22', 'grove', 'GROVE', 'the pine grove: the one sacred zone, quiet', 'IV', 'white',
     '2035 coinage; white pine on a rigid panel only', 'White ground; three solid purple pines on a ground row, the centre one taller.',
     'Marks the one sacred zone per city (the old white-pine grove) and quiet areas; no devices beyond. Never on commercial goods.'),
    ('W23', 'caution', 'CAUTION', 'hazard, works, take care', 'IV', 'red',
     'red-painted belts carried urgent news (design-level use of the colour only)',
     'Red ground; two white saw-tooth rows.', 'Hazards, works zones, slippery or deep water, high voltage.'),
    ('W24', 'stop', 'STOP', 'no entry, closed, stop line', 'IV', 'red',
     '2035 coinage', 'Red ground; one solid white bar.',
     'Closed routes, stop lines, no entry. GROVE + STOP = no entry beyond, by the grove.'),
]
GROUPS = {'I': 'PLACE AND COUNCIL', 'II': 'MOVEMENT', 'III': 'SERVICES', 'IV': 'RECORD, CARE AND SAFETY'}
BYKEY = {s[1]: s for s in SIGNS}
POL = {s[1]: s[5] for s in SIGNS}
GRIDS = {s[1]: build_grid(s[1]) for s in SIGNS}


def pol_colours(pol):
    if pol == 'purple':
        return P['purple'], P['white'], GAP['purple']
    if pol == 'white':
        return P['white'], P['purple'], GAP['white']
    return P['red'], P['white'], GAP['red']


def draw_sign(pen, key, x, y, s, beads=True, rotate=0):
    """One sign cell: a 13x13 bead grid. beads=False draws solid pixels (for very small sizes)."""
    ground, fig, gap = pol_colours(POL[key])
    g = GRIDS[key]
    on = g.on
    if rotate:
        k = (rotate // 90) % 4
        for _ in range(k):   # rotate counter-clockwise 90 degrees
            on = {(r, N - 1 - c) for c, r in on}
    u = s / N
    pen.rect(x, y, x + s, y + s, fill=gap if beads else ground)
    for r in range(N):
        for c in range(N):
            col = fig if (c, r) in on else ground
            if beads:
                pen.rect(x + c * u + u * 0.1, y + r * u + u * 0.04, x + (c + 1) * u - u * 0.1, y + (r + 1) * u - u * 0.04,
                         fill=col, radius=u * 0.36)
            elif col == fig:
                pen.rect(x + c * u, y + r * u, x + (c + 1) * u, y + (r + 1) * u, fill=col)


def sign_cell(pen, key, x, y, s, frame=None, rotate=0, beads=True):
    f = max(2, s / 26.0) if frame is None else frame
    pen.rect(x - f, y - f, x + s + f, y + s + f, fill=LEATHER)
    draw_sign(pen, key, x, y, s, beads=beads, rotate=rotate)


# ---------------------------------------------------------------- clan symbols (smooth silhouettes, 0..100 box)
CLANS = [
    ('C1', 'turtle', 'TURTLE'), ('C2', 'wolf', 'WOLF'), ('C3', 'bear', 'BEAR'),
    ('C4', 'snipe', 'SNIPE'), ('C5', 'heron', 'HERON'), ('C6', 'deer', 'DEER'),
    ('C7', 'hawk', 'HAWK'), ('C8', 'eel', 'EEL'), ('C9', 'beaver', 'BEAVER'),
]
NATIONS = ['Mohawk', 'Oneida', 'Onondaga', 'Cayuga', 'Seneca']
CLAN_NATIONS = {   # best-attested historic lists; communities differ (see spec note)
    'Mohawk': ['turtle', 'wolf', 'bear'],
    'Oneida': ['turtle', 'wolf', 'bear'],
    'Onondaga': ['turtle', 'wolf', 'bear', 'snipe', 'heron', 'deer', 'hawk', 'eel', 'beaver'],
    'Cayuga': ['turtle', 'wolf', 'bear', 'snipe', 'heron'],
    'Seneca': ['turtle', 'wolf', 'bear', 'snipe', 'heron', 'deer', 'hawk', 'beaver'],
}


def draw_clan(pen, key, x, y, s, fg, ko):
    """Clan silhouette in a 0..100 box at (x, y) size s. fg = figure colour, ko = knock-out colour."""
    k = s / 100.0

    def T(pts):
        return [(x + a * k, y + b * k) for a, b in pts]

    def F(pts, col=fg):
        pen.poly(T(pts), fill=col)

    def Lw(pts, w, col=fg):
        pen.line(T(pts), col, w * k)

    def C(cx, cy, r, col=fg):
        pen.circle(x + cx * k, y + cy * k, r * k, fill=col)

    if key == 'turtle':
        for (cx, cy, d) in [(27, 34, -35), (73, 34, 35), (28, 72, 35), (72, 72, -35)]:
            F(ell(cx, cy, 11, 6.5, d))
        F(ell(50, 16, 7.5, 9.5))
        F([(45, 20), (55, 20), (55, 30), (45, 30)])
        F([(46, 80), (54, 80), (50, 92)])
        F(ell(50, 53, 25, 29))
        hexp = [(50, 40), (60, 46), (60, 60), (50, 66), (40, 60), (40, 46)]
        Lw(hexp + [hexp[0]], 3.2, ko)
        for (a, b) in [((50, 40), (50, 24)), ((60, 46), (73, 39)), ((60, 60), (73, 67)), ((50, 66), (50, 82)),
                       ((40, 60), (27, 67)), ((40, 46), (27, 39))]:
            Lw([a, b], 3.2, ko)
    elif key == 'bear':
        F([(13, 52), (20, 41), (33, 34), (45, 29), (51, 28), (58, 31), (64, 31), (67, 25), (72, 25), (74, 30), (79, 32),
           (88, 37), (92, 40), (91, 44), (82, 46), (73, 50), (71, 58), (73, 76), (75, 80), (63, 80), (61, 65), (54, 66),
           (42, 66), (40, 76), (41, 80), (27, 80), (25, 70), (16, 63)])
        C(80, 37, 1.6, ko)
    elif key == 'wolf':
        F([(26, 42), (42, 40), (56, 39), (62, 36), (66, 29), (68, 22), (71, 17), (74, 24), (78, 25), (90, 31), (93, 35),
           (86, 39), (79, 41), (75, 47), (71, 56), (72, 84), (66, 84), (63, 63), (55, 60), (38, 60), (35, 66), (37, 84),
           (31, 84), (26, 68), (22, 60), (19, 64), (13, 78), (6, 76), (8, 62), (14, 50), (20, 44)])
        C(80, 31, 1.5, ko)
    elif key == 'deer':
        F([(22, 46), (40, 45), (58, 44), (65, 37), (69, 27), (66, 15), (74, 21), (78, 22), (90, 28), (91, 32), (84, 33),
           (77, 33), (73, 44), (70, 52), (72, 86), (68, 86), (65, 58), (54, 58), (34, 58), (31, 64), (29, 86), (25, 86),
           (24, 62), (20, 54), (15, 43), (19, 41)])
        for off in (0, -6):
            Lw([(75 + off, 21), (73 + off, 13), (76 + off, 6), (84 + off, 2)], 2.6)
            Lw([(74 + off, 14), (80 + off, 11)], 2.4)
            Lw([(75 + off, 8), (79 + off, 4)], 2.2)
        C(80, 26, 1.4, ko)
    elif key == 'heron':
        Lw([(44, 64), (42, 95)], 2.6); Lw([(50, 64), (54, 95)], 2.6)
        Lw([(36, 95), (48, 95)], 2.2); Lw([(50, 95), (61, 95)], 2.2)
        F([(26, 64), (38, 51), (52, 46), (61, 49), (60, 59), (50, 67), (37, 68)])
        F(tube(bz((57, 50), (71, 40), (51, 30), (64, 17)), 8, 5))
        F(ell(66, 16, 5.5, 4.2))
        F([(69, 13.5), (93, 18), (69, 19)])
        Lw([(63, 13), (50, 9)], 2.2)
        C(67, 15, 1.2, ko)
    elif key == 'hawk':
        right = [(50, 13), (55, 15), (57, 22), (61, 30), (76, 26), (90, 24), (97, 28), (99, 33), (93, 34), (97, 39),
                 (90, 40), (93, 45), (85, 46), (71, 50), (59, 53), (57, 62), (63, 80), (57, 85), (50, 86)]
        left = [(100 - a, b) for a, b in right[::-1]]
        F(right + left[1:])
    elif key == 'snipe':
        F([(13, 57), (20, 48), (32, 40), (46, 38), (56, 34), (62, 30), (68, 32), (71, 36), (72, 38), (97, 44), (72, 42),
           (68, 45), (64, 53), (56, 62), (40, 64), (24, 62)])
        Lw([(44, 63), (42, 78), (37, 80)], 2.4); Lw([(50, 63), (52, 78), (57, 80)], 2.4)
        Lw([(24, 52), (48, 42)], 2.4, ko); Lw([(27, 57), (52, 47)], 2.4, ko)
        C(64, 36, 1.8, ko)
    elif key == 'eel':
        c1 = bz((86, 26), (56, 8), (66, 54), (44, 54))
        c2 = bz((44, 54), (24, 54), (34, 86), (14, 86))
        body = c1 + c2[1:]
        F(tube(body, 15, 9))
        F(tube(body[8:], 19, 3), )                 # continuous dorsal/anal fin fringe, tapering to the tail
        F(tube(body, 12, 6), P['cream'] if False else fg)
        F(ell(87, 27, 9, 6.5, 30))
        F(ell(76, 26, 5, 2.4, 60))                  # pectoral fin
        C(90, 26, 1.6, ko)
        Lw([(81, 25), (80, 31)], 1.4, ko)           # gill slit
    elif key == 'beaver':
        F(ell(15, 66, 13, 5.5, 12))
        for i in range(5):
            xx = 6 + i * 4.5
            Lw([(xx, 60 + i * 0.9), (xx - 1.5, 70 + i * 0.9)], 1.3, ko)
        Lw([(4, 63), (27, 68)], 1.3, ko)
        F([(22, 62), (30, 58), (32, 68), (24, 70)])
        F([(26, 64), (28, 48), (40, 37), (54, 34), (64, 37), (70, 41), (76, 39), (83, 42), (90, 50), (91, 54), (84, 58),
           (77, 60), (75, 69), (79, 72), (70, 73), (60, 70), (46, 72), (41, 77), (30, 77), (32, 70)])
        C(75, 39, 2.6)
        C(82, 46, 1.6, ko)
    else:
        raise KeyError(key)


def clan_plaque(pen, key, x, y, s, ground=None, fg=None, border=True):
    """Clan plaque: cream ground, purple silhouette, a bead-dot border on a purple frame (gable-plaque style)."""
    ground = ground or P['cream']
    fg = fg or P['purple']
    f = s * 0.075
    if border:
        pen.rect(x, y, x + s, y + s, fill=P['purple'], radius=s * 0.06)
        n = 9
        for i in range(n):
            t = f / 2 + (s - f) * i / (n - 1)
            for (cx, cy) in [(x + t, y + f / 2), (x + t, y + s - f / 2), (x + f / 2, y + t), (x + s - f / 2, y + t)]:
                pen.circle(cx, cy, f * 0.26, fill=P['white'])
        pen.rect(x + f, y + f, x + s - f, y + s - f, fill=ground)
        m = f * 1.25
    else:
        m = 0
    draw_clan(pen, key, x + m, y + m, s - 2 * m, fg, ground)


# ---------------------------------------------------------------- white pine livery emblem (smooth, rigid use only)
def draw_pine_emblem(pen, x, y, s, col):
    k = s / 100.0

    def T(pts):
        return [(x + a * k, y + b * k) for a, b in pts]
    pen.poly(T([(48.5, 10), (51.5, 10), (52.5, 88), (47.5, 88)]), fill=col)
    tiers = [(14, 9, 11), (27, 16, 20), (41, 24, 28), (55, 30, 36), (69, 36, 42)]
    for (ty, wl, wr) in tiers:
        pts = [(50 - wl, ty + 2), (50 - wl * 0.6, ty - 3.5), (50, ty - 5), (50 + wr * 0.6, ty - 4), (50 + wr, ty - 1),
               (50 + wr * 0.7, ty + 4), (50, ty + 5.5), (50 - wl * 0.7, ty + 5)]
        pen.poly(T(pts), fill=col)
    pen.poly(T([(12, 92), (50, 87), (88, 92), (88, 94), (50, 90.5), (12, 94)]), fill=col)


# ---------------------------------------------------------------- bead-string numerals
def tally_width(value, h):
    w = 0
    digits = [int(c) for c in str(value)]
    for i, d in enumerate(digits):
        if d == 0:
            w += h * 0.6
        else:
            w += (h * 0.62 if d >= 5 else 0) + (d % 5) * h * 0.3 - (h * 0.1 if d % 5 else 0)
            if d >= 5 and d % 5:
                w += h * 0.12
        if i < len(digits) - 1:
            w += h * 0.46
    return w


def tally(pen, x, y, value, h, col, thread=None, center=False):
    """Bead-string numeral: decimal digits left to right on one thread. 1-4 = upright tube beads, 5 = a diamond bead,
    6-9 = diamond + 1-4 tubes, 0 = an open ring. Returns the width."""
    w = tally_width(value, h)
    if center:
        x -= w / 2
    th = thread or tuple(int(v * 0.6) for v in col)
    cy = y + h / 2
    pen.rect(x - h * 0.12, cy - h * 0.03, x + w + h * 0.12, cy + h * 0.03, fill=th)
    xx = x
    digits = [int(c) for c in str(value)]
    for i, d in enumerate(digits):
        if d == 0:
            r = h * 0.3
            pen.circle(xx + r, cy, r * 0.82, outline=col, width=max(1.5, h * 0.09))
            xx += h * 0.6
        else:
            if d >= 5:
                pen.poly([(xx, cy), (xx + h * 0.31, y + h * 0.1), (xx + h * 0.62, cy), (xx + h * 0.31, y + h * 0.9)], fill=col)
                xx += h * 0.62 + (h * 0.12 if d % 5 else 0)
            for t in range(d % 5):
                pen.rect(xx, y + h * 0.1, xx + h * 0.2, y + h * 0.9, fill=col, radius=h * 0.08)
                xx += h * 0.3
            if d % 5:
                xx -= h * 0.1
        if i < len(digits) - 1:
            xx += h * 0.46
    return w


def knot(pen, x, cy, h, col):
    pen.circle(x, cy, h * 0.11, fill=col)


# ---------------------------------------------------------------- bands
def band(pen, keys, x, y, s, gap=None, rotations=None, beads=True):
    """Message belt: leather edge, sign cells separated by leather gaps, read left to right."""
    g = s / 10.0 if gap is None else gap
    n = len(keys)
    w = n * s + (n + 1) * g
    pen.rect(x, y, x + w, y + s + 2 * g, fill=LEATHER, radius=g * 0.6)
    for i, k in enumerate(keys):
        rot = rotations.get(i, 0) if rotations else 0
        cx = x + g + i * (s + g)
        if k.startswith('clan:'):
            pen.rect(cx, y + g, cx + s, y + g + s, fill=P['cream'])
            draw_clan(pen, k[5:], cx + s * 0.06, y + g + s * 0.06, s * 0.88, P['purple'], P['cream'])
        else:
            draw_sign(pen, k, cx, y + g, s, beads=beads, rotate=rot)
    return w


def bead_band(pen, x, y, cols, rows, u, pattern, ground='purple'):
    """Generic woven bead band; pattern(c, r) -> True for figure beads."""
    gcol, fcol, gap = pol_colours(ground)
    pen.rect(x - 3, y - 3, x + cols * u + 3, y + rows * u + 3, fill=FRAME)
    pen.rect(x, y, x + cols * u, y + rows * u, fill=gap)
    for r in range(rows):
        for c in range(cols):
            col = fcol if pattern(c, r) else gcol
            pen.rect(x + c * u + u * 0.1, y + r * u + u * 0.05, x + (c + 1) * u - u * 0.1, y + (r + 1) * u - u * 0.05,
                     fill=col, radius=u * 0.36)


def hiawatha_pattern(cols, rows):
    mid = rows // 2
    sq = [int(cols * f) for f in (0.14, 0.32, 0.68, 0.86)]
    tree_c = cols // 2

    def f(c, r):
        for sc in sq:
            dc, dr = abs(c - sc), abs(r - mid)
            m = max(dc, dr)
            if m == 4 or m == 2 or (dc == 0 and dr == 0):
                return True
            if m < 4:
                return False
        if r == mid and 2 <= c <= cols - 3:
            if abs(c - tree_c) > 3:
                return True
        # central tree (heart-shaped crown on a short trunk, as ornament_ref)
        dc, dr = c - tree_c, r - mid
        if -5 <= dr <= 3:
            half = {-5: 0, -4: 1, -3: 2, -2: 2, -1: 3, 0: 3, 1: 3, 2: 2, 3: 1}[dr]
            if abs(dc) <= half:
                return True
        if dr == 4 and abs(dc) <= 0:
            return True
        if dr == 5 and abs(dc) <= 3:
            return True
        return False
    return f


def two_row_pattern(rows):
    a, b = rows // 2 - 3, rows // 2 + 2

    def f(c, r):
        return r in (a, a + 1, b, b + 1)
    return f


def diamonds_pattern(rows):
    mid = rows // 2

    def f(c, r):
        cc = c % (rows - 1)
        d = abs(cc - mid) + abs(r - mid)
        return d == mid or d == mid - 3 if mid - 3 > 0 else d == mid
    return f


# ---------------------------------------------------------------- board layout
W, H, S = 3840, 2160, 2


def section_head(pen, x, y, label, w, col=INK):
    pen.text(x, y, label, 34, bold=True, fill=col)
    pen.rect(x, y + 46, x + w, y + 50, fill=col)


def draw_library(pen):
    x0, y0, colw = 60, 160, 353
    section_head(pen, x0, y0, '24 WAMPUM SIGNS  ·  one bead cell = one word (pictograms, not an alphabet)', 2120)
    cell = 146
    y = y0 + 70
    for g in ['I', 'II', 'III', 'IV']:
        pen.text(x0, y, f'{g}  ·  {GROUPS[g]}', 26, bold=True, fill=GREY)
        yc = y + 42
        items = [s for s in SIGNS if s[4] == g]
        for i, sg in enumerate(items):
            tx = x0 + i * colw + colw / 2 - 8
            sign_cell(pen, sg[1], tx - cell / 2, yc, cell)
            pen.text(tx, yc + cell + 18, f'{sg[0]}  {sg[2]}', 24, bold=True, anchor='ma')
            words, lines, cur = sg[3].split(), [], ''
            for wd in words:
                t = (cur + ' ' + wd).strip()
                if pen.tw(t, 20) <= colw - 22:
                    cur = t
                else:
                    lines.append(cur); cur = wd
            lines.append(cur)
            assert len(lines) <= 2, (sg[0], lines)
            for li, ln in enumerate(lines):
                pen.text(tx, yc + cell + 50 + li * 24, ln, 20, fill=GREY, anchor='ma')
        y = yc + cell + 50 + 2 * 24 + 30


def draw_clans(pen):
    x0, y0 = 2250, 160
    section_head(pen, x0, y0, 'NINE CLAN SYMBOLS  ·  they say WHO, never WHICH WAY', 1530)
    lab_w = 176
    colw = (1530 - lab_w) / 9.0
    ps = 112
    py = y0 + 74
    for i, (cid, key, name) in enumerate(CLANS):
        cx = x0 + lab_w + i * colw + colw / 2
        clan_plaque(pen, key, cx - ps / 2, py, ps)
        pen.text(cx, py + ps + 12, name, 21, bold=True, anchor='ma')
    ry = py + ps + 52
    for j, nat in enumerate(NATIONS):
        yy = ry + j * 38
        if j % 2 == 0:
            pen.rect(x0, yy - 4, x0 + 1530, yy + 32, fill=(204, 201, 196))
        pen.text(x0 + 10, yy + 14, nat, 21, bold=True, anchor='lm')
        for i, (cid, key, name) in enumerate(CLANS):
            cx = x0 + lab_w + i * colw + colw / 2
            if key in CLAN_NATIONS[nat]:
                pen.circle(cx, yy + 14, 10, fill=P['purple'])
                pen.circle(cx, yy + 14, 4, fill=P['white'])
            else:
                pen.rect(cx - 8, yy + 13, cx + 8, yy + 16, fill=(160, 156, 150))
    ny = ry + 5 * 38 + 8
    pen.wrap(x0, ny, 'Clans are matrilineal and cross nation lines. Uses: clan-house plaques on longhouse blocks, maker marks of '
             'women-led cooperatives, signatures and council seating. Historic lists differ between communities and sources; '
             'confirm with Haudenosaunee cultural advisers before filming. Tuscarora not shown (canon).', 18, 1530, fill=GREY,
             lh=1.25)


def draw_key(pen):
    x0, y0 = 2250, 668
    section_head(pen, x0, y0, 'BEAD KEY  ·  how to read', 1530)
    # ---- how to read (left column)
    ax, aw = x0, 735
    pen.text(ax, y0 + 70, 'HOW TO READ', 26, bold=True)
    notes = [
        'A sign is one cell of 13 x 13 beads and stands for one word. No alphabet, no syllabary: the spoken '
        'languages are not spelled in-world.',
        'Message belts: 1 to 4 cells on one leather edge, read left to right: WHAT · WHERE · WHICH WAY, then a '
        'bead-string numeral.',
        'The city is one longhouse: east = toward the Eastern Door (Mohawk keep it), west = toward the Western '
        'Door (Seneca); the council fire burns in the middle.',
        'A clan symbol before HOME = that clan\'s houses; before a product = the cooperative that made it.',
        'English line (example only): smaller, at most 40% of the cell height, under its belt, never alone; '
        'words only, numbers stay as beads.',
    ]
    yy = y0 + 112
    for n in notes:
        pen.rect(ax, yy + 9, ax + 8, yy + 17, fill=P['purple'])
        yy = pen.wrap(ax + 20, yy, n, 20, aw - 20, fill=INK, lh=1.27) + 7
    # ---- colour grammar
    cy = yy + 14
    pen.text(ax, cy, 'COLOUR GRAMMAR', 26, bold=True)
    rows = [('fire', 'white on purple', 'places, movement, services (the default)'),
            ('water', 'purple on white', 'care and peace: water, medicine, help, here, record, grove'),
            ('caution', 'white on red', 'hazard and stop (red paint once marked urgent news)')]
    for i, (k, t, d) in enumerate(rows):
        yy2 = cy + 40 + i * 58
        sign_cell(pen, k, ax + 2, yy2, 46, frame=2)
        pen.text(ax + 64, yy2 + 2, t, 19, bold=True)
        pen.text(ax + 64, yy2 + 26, d, 17, fill=GREY)
    ly = cy + 40 + 3 * 58 + 6
    pen.text(ax, ly, 'tram lines take the bright bead colours:', 17, fill=GREY)
    for i, (c, n) in enumerate([('blue', 1), ('red', 2), ('yellow', 3), ('green', 4)]):
        lx = ax + 340 + i * 98
        pen.rect(lx, ly - 4, lx + 34, ly + 24, fill=P[c], outline=INK, width=1)
        pen.rect(lx + 40, ly - 6, lx + 78, ly + 26, fill=SCREEN, radius=4)
        tally(pen, lx + 59, ly - 2, n, 24, P['white'], center=True)

    # ---- numerals (right column)
    bx, bw = x0 + 790, 740
    pen.text(bx, y0 + 70, 'BEAD-STRING NUMERALS  ·  screens, signs, livery', 26, bold=True)
    th = 100
    py = y0 + 112
    hh = 44
    widths = [tally_width(d, hh) + 26 for d in range(10)]
    extra = (bw - sum(widths) - 9 * 6) / 10.0
    nx = bx
    for d in range(10):
        tile = widths[d] + extra
        pen.rect(nx, py, nx + tile, py + th, fill=SCREEN, radius=7)
        tally(pen, nx + tile / 2, py + (th - hh) / 2, d, hh, P['white'], center=True)
        pen.text(nx + tile / 2, py + th + 8, str(d), 20, bold=True, anchor='ma')
        nx += tile + 6
    ey = py + th + 46
    pen.rect(bx, ey, bx + bw, ey + 62, fill=SCREEN, radius=7)
    w1 = tally(pen, bx + 24, ey + 15, 14, 32, P['white'])
    knot(pen, bx + 24 + w1 + 18, ey + 31, 32, P['yellow'])
    w2 = tally(pen, bx + 24 + w1 + 36, ey + 15, 5, 32, P['white'])
    pen.text(bx + 24 + w1 + 36 + w2 + 18, ey + 31, '= 14:05  (hour, knot, minutes)', 18, fill=(196, 190, 180), anchor='lm')
    w3 = tally_width(2035, 32)
    tally(pen, bx + bw - 110 - w3, ey + 15, 2035, 32, P['white'])
    pen.text(bx + bw - 18, ey + 31, '= 2035', 18, fill=(196, 190, 180), anchor='rm')
    pen.wrap(bx, ey + 72, 'Decimal, read left to right on one thread: 1-4 = upright tube beads, 5 = a diamond bead, 6-9 = '
             'diamond + tubes, 0 = an open ring so it never vanishes. Grounded in counting strings and invitation tallies; '
             'the system itself is a 2035 standard.', 17, bw, fill=GREY, lh=1.24)

    # ---- reserved / never
    ry = ey + 156
    pen.text(bx, ry, 'RESERVED  ·  bands only, never a sign', 26, bold=True)
    u = 6.3
    bead_band(pen, bx, ry + 44, 76, 13, u, hiawatha_pattern(76, 13))
    pen.text(bx + 76 * u + 18, ry + 52, 'Hiawatha-belt geometry', 18, bold=True)
    pen.wrap(bx + 76 * u + 18, ry + 76, 'council buildings, formal coats', 16, bw - 76 * u - 18, fill=GREY, lh=1.2)
    bead_band(pen, bx, ry + 140, 76, 11, u, two_row_pattern(11), ground='white')
    pen.text(bx + 76 * u + 18, ry + 142, 'Two Row', 18, bold=True)
    pen.wrap(bx + 76 * u + 18, ry + 166, 'treaty ports, Tkaronto and Onguiaahra liveries', 16, bw - 76 * u - 18, fill=GREY,
             lh=1.2)
    nyy = ry + 140 + 11 * u + 18
    for n in ['Never as a sign cell, flag, banner, caption or logo.',
              'White pine: vehicle and vessel liveries, rigid plaques and rigid sign panels only.',
              'Never drawn: medicine masks (Grand Council policy), condolence strings, or new meanings for real belts. '
              'Every belt on this board except these two is a 2035 invention.']:
        pen.rect(bx, nyy + 8, bx + 8, nyy + 16, fill=P['red'])
        nyy = pen.wrap(bx + 20, nyy, n, 17, bw - 20, fill=INK, lh=1.24) + 4


# ---------------------------------------------------------------- applications
def tile_frame(pen, x, y, w, h, title, note):
    pen.text(x, y, title, 26, bold=True)
    pen.wrap(x, y + h - 62, note, 18, w, fill=GREY, lh=1.25)


def num_box(pen, x, y, h, value, w=None):
    th = h * 0.62
    tw_ = tally_width(value, th)
    w = w or tw_ + h * 0.5
    pen.rect(x, y, x + w, y + h, fill=(42, 40, 48), radius=4)
    tally(pen, x + w / 2, y + (h - th) / 2, value, th, P['white'], center=True)
    return w


def app_wayfinding(pen, x, y, w, h):
    tile_frame(pen, x, y, w, h, '1  WAYFINDING PANEL (tram stop)',
               'Belts read WHAT · WHERE · WHICH WAY + bead numeral. English line only at hubs, ports and clinics, '
               'smaller, words only, never alone (example only).')
    pw = 452
    px, py, ph = x, y + 40, h - 112
    pen.rect(px, py, px + pw, py + ph, fill=TIMBER, radius=6)
    pen.rect(px + 12, py + 12, px + pw - 12, py + ph - 12, fill=SCREEN)
    s, g = 56, 6
    rows = [(['tram', 'east_door', 'go'], 0, 2, 'Tram · eastbound to Skahnéhtati', 'tram, line 2 → Eastern Door'),
            (['ferry', 'lake', 'go'], 90, 4, None, 'ferry pier, lakeward, straight on, 4 min'),
            (['clan:turtle', 'home', 'go'], 180, None, None, 'Turtle clan houses ← left'),
            (['medicine', 'go'], 270, None, 'Clinic', 'clinic, level below')]
    yy = py + 26
    for keys, rot, num, en, legend in rows:
        bw = band(pen, keys, px + 30, yy, s, gap=g, rotations={len(keys) - 1: rot} if rot else None)
        bh = s + 2 * g
        if num is not None:
            num_box(pen, px + 30 + bw + 12, yy, bh, num, w=64)
        pen.wrap(px + pw + 18, yy + 8, legend, 18, w - pw - 18, fill=GREY, lh=1.2)
        yy += bh
        if en:
            pen.text(px + 32, yy + 8, en, 22, fill=(214, 208, 196))
            yy += 34
        yy += 12


def app_livery(pen, x, y, w, h):
    tile_frame(pen, x, y, w, h, '2  TRAM LIVERY (Onondaga, side)',
               'Forest green and oxblood; waist band of linked diamonds; one rigid white-pine emblem; line at the nose = '
               'line colour + bead numeral. Tkaronto and Onguiaahra swap in the Two Row band.')
    tx, ty, tw_, th = x + 8, y + 112, w - 16, 176
    # pantograph
    pen.line([(tx + 300, ty - 4), (tx + 340, ty - 44), (tx + 380, ty - 4)], INK, 4)
    pen.rect(tx + 310, ty - 50, tx + 370, ty - 44, fill=INK)
    # barrel roof + body
    pen.rect(tx, ty, tx + tw_, ty + th, fill=P['forest'], radius=56)
    pen.rect(tx, ty + 60, tx + tw_, ty + th, fill=P['forest'])
    pen.rect(tx + 30, ty + 4, tx + tw_ - 30, ty + 12, fill=(46, 96, 72), radius=4)   # ridge skylight strip
    # windows
    for i in range(6):
        wx = tx + 70 + i * 86
        if i == 2:
            continue
        pen.rect(wx, ty + 26, wx + 64, ty + 76, fill=(36, 44, 52), radius=10)
    # rigid white pine emblem where window 3 would be
    draw_pine_emblem(pen, tx + 70 + 2 * 86 + 2, ty + 18, 62, P['white'])
    # nose window
    pen.rect(tx + tw_ - 66, ty + 26, tx + tw_ - 16, ty + 76, fill=(36, 44, 52), radius=12)
    # waist band: linked diamonds (wampum)
    u = 6.0
    cols = int((tw_ - 150) / u)
    bead_band(pen, tx + 24, ty + 90, cols, 9, u, diamonds_pattern(9))
    # line id at nose
    nx = tx + tw_ - 104
    pen.rect(nx, ty + 88, nx + 92, ty + 144, fill=SCREEN, radius=5)
    pen.rect(nx + 8, ty + 98, nx + 42, ty + 134, fill=P['red'])
    tally(pen, nx + 66, ty + 102, 2, 30, P['white'], center=True)
    # oxblood skirt
    pen.rect(tx, ty + th - 26, tx + tw_, ty + th, fill=P['oxblood'])
    for bxx in (tx + 90, tx + tw_ - 170):
        pen.rect(bxx, ty + th, bxx + 80, ty + th + 16, fill=INK)
        pen.circle(bxx + 18, ty + th + 22, 12, fill=INK)
        pen.circle(bxx + 62, ty + th + 22, 12, fill=INK)
    pen.rect(tx - 6, ty + th + 34, tx + tw_ + 6, ty + th + 38, fill=GREY)


def app_phone(pen, x, y, w, h):
    # 26 Oct digital canon: the personal device is the palm-stone, a thick OVAL of dark glass with a domed face,
    # pale elm-burl back showing as a rim, and a beaded rim; no rectangular phones (docs/canon/haudenosaunee.md, Digital life)
    tile_frame(pen, x, y, w, h, '3  DEVICE SCREEN (palm-stone home)',
               'Apps are sign cells; clock and counts are bead strings; no letters on screen. The SEVEN GENERATIONS mark '
               'shows the assistant passed review.')
    phw, phh = 300, h - 112
    cx, cy = x + 18 + phw / 2, y + 42 + phh / 2
    rx, ry = phw / 2, phh / 2
    ELM = (198, 164, 118)
    pen.poly(ell(cx, cy + 4, rx + 2, ry + 2), fill=(150, 120, 84))          # shadow edge of the elm back
    pen.poly(ell(cx, cy, rx, ry), fill=ELM)                                  # elm-burl back seen as a rim
    for k in range(64):                                                     # beaded rim
        t = 2 * math.pi * k / 64
        pen.circle(cx + (rx - 13) * math.cos(t), cy + (ry - 13) * math.sin(t), 5.2,
                   fill=P['purple'] if k % 2 else P['white'])
    irx, iry = rx - 26, ry - 26
    pen.poly(ell(cx, cy, irx, iry), fill=SCREEN)                             # domed dark-glass face
    pen.poly(ell(cx - irx * 0.32, cy - iry * 0.55, irx * 0.34, iry * 0.10, deg=-20), fill=(44, 42, 52))  # soft glare
    # status: clock 14:05 and the SEVEN GENERATIONS mark
    w1 = tally_width(14, 16)
    w2 = tally_width(5, 16)
    tot = w1 + 14 + w2
    sx0 = cx - tot / 2 - 18
    tally(pen, sx0, cy - iry + 40, 14, 16, P['white'])
    knot(pen, sx0 + w1 + 7, cy - iry + 48, 16, P['yellow'])
    tally(pen, sx0 + w1 + 14, cy - iry + 40, 5, 16, P['white'])
    sign_cell(pen, 'seven', sx0 + tot + 10, cy - iry + 36, 24, frame=2, beads=False)
    # nine app cells in a 3 x 3 block inside the oval
    keys = ['record', 'tram', 'medicine', 'food', 'meeting', 'home', 'learn', 'exchange', 'lake']
    cs, pitch = 50, 62
    gx0, gy0 = cx - pitch - cs / 2, cy - pitch - cs / 2 - 6
    for i, k in enumerate(keys):
        ax = gx0 + (i % 3) * pitch
        ay = gy0 + (i // 3) * pitch
        pen.rect(ax - 3, ay - 3, ax + cs + 3, ay + cs + 3, fill=LEATHER, radius=6)
        draw_sign(pen, k, ax, ay, cs)
    # badge on messages (meeting = index 4): one white bead on a short thread
    bx, by = gx0 + pitch + cs - 6, gy0 + pitch - 14
    pen.rect(bx - 2, by, bx + 2, by + 18, fill=(150, 146, 140))
    pen.circle(bx, by + 20, 7, fill=P['white'])
    # dock: the owner's clan + help
    dy = gy0 + 3 * pitch + 6
    clan_plaque(pen, 'wolf', cx - 52, dy, 44)
    sign_cell(pen, 'help', cx + 8, dy, 44, frame=3)
    # the assistant at work: a row of white light-beads along the lower edge, lighting one by one
    for k in range(7):
        pen.circle(cx - 54 + k * 18, cy + iry - 22, 4.5, fill=P['white'] if k < 4 else (70, 66, 74))
    sx = x + 18 + phw + 26
    notes = [('form', 'oval palm-stone: dark glass, elm-burl back, beaded rim'),
             ('clock', 'bead strings 14 and 5 with a knot = 14:05'),
             ('apps', 'record, tram, clinic, food, messages, home, school, market, ferry'),
             ('badge', 'one white bead hanging on the messages cell'),
             ('dock', "the owner's clan plaque (profile) and HELP")]
    yy = y + 48
    for t, d in notes:
        pen.text(sx, yy, t, 18, bold=True)
        yy = pen.wrap(sx, yy + 24, d, 17, x + w - sx, fill=GREY, lh=1.22) + 10


def app_packaging(pen, x, y, w, h):
    tile_frame(pen, x, y, w, h, '4  PACKAGING (cooperative flour)',
               'Belt = contents; weight as a bead string; the maker is a women-led clan cooperative (clan plaque). '
               'Treaty-port export packs add one small English line.')
    bx, by, bw, bh = x + 30, y + 58, 250, h - 150
    pen.poly([(bx, by + 22), (bx + bw, by + 22), (bx + bw - 8, by + bh), (bx + 8, by + bh)], fill=(206, 184, 146))
    pen.rect(bx - 4, by, bx + bw + 4, by + 26, fill=(174, 148, 106))
    for xx in range(int(bx), int(bx + bw), 10):
        pen.rect(xx, by + 5, xx + 4, by + 21, fill=(148, 124, 88))
    band(pen, ['food'], bx + 22, by + 48, 62, gap=6)
    pen.rect(bx + 22, by + 136, bx + 132, by + 186, fill=P['cream'], radius=6)
    tally(pen, bx + 77, by + 146, 500, 30, INK, thread=(150, 140, 120), center=True)
    clan_plaque(pen, 'wolf', bx + bw - 96, by + 130, 74)
    # floral bead strip at the bottom (clothing-style ornament allowed on goods)
    sy = by + bh - 46
    pen.rect(bx + 14, sy, bx + bw - 14, sy + 26, fill=P['black'])
    for i in range(7):
        cx = bx + 36 + i * 31
        col = [P['red'], P['blue'], P['yellow'], P['pink']][i % 4]
        for a in range(5):
            ang = math.radians(a * 72 - 90)
            pen.circle(cx + 6 * math.cos(ang), sy + 13 + 6 * math.sin(ang), 4, fill=col)
        pen.circle(cx, sy + 13, 3, fill=P['yellow'] if col != P['yellow'] else P['red'])
    # export carton
    ex, ey = x + 330, y + 104
    pen.poly([(ex, ey + 30), (ex + 60, ey), (ex + 330, ey), (ex + 270, ey + 30)], fill=(196, 176, 140))
    pen.rect(ex, ey + 30, ex + 270, ey + 240, fill=(214, 196, 160))
    pen.poly([(ex + 270, ey + 30), (ex + 330, ey), (ex + 330, ey + 210), (ex + 270, ey + 240)], fill=(176, 156, 120))
    band(pen, ['food', 'exchange'], ex + 16, ey + 50, 52, gap=5)
    pen.text(ex + 18, ey + 128, 'White flint corn flour', 19, fill=INK)
    pen.text(ex + 18, ey + 154, 'example English line', 15, fill=GREY)
    clan_plaque(pen, 'wolf', ex + 206, ey + 178, 52)


def app_review(pen, x, y, w, h):
    tile_frame(pen, x, y, w, h, '5  SEVENTH-GENERATION REVIEW (AI)',
               'Invented 2035 belt on a bead wall: one segment per generation ahead (white clear, hollow concern, empty not '
               'yet woven). Below: the matter crosses the fire, Elder to Younger Brothers and back, then to the firekeepers.')
    px, py, pw, ph = x, y + 40, w, h - 134
    pen.rect(px, py, px + pw, py + ph, fill=TIMBER, radius=6)
    pen.rect(px + 10, py + 10, px + pw - 10, py + ph - 10, fill=(10, 9, 14))
    # header belt
    band(pen, ['seven', 'record'], px + 24, py + 22, 34, gap=4)
    # review belt: 7 segments x 9 beads, 9 rows
    u = 9.2
    seg, rows = 9, 9
    bx0, by0 = px + 24, py + 76
    states = ['clear', 'clear', 'clear', 'clear', 'concern', 'empty', 'empty']
    total = 7 * seg + 6
    pen.rect(bx0 - 4, by0 - 4, bx0 + total * u + 4, by0 + rows * u + 4, fill=(84, 66, 52))
    for si, st in enumerate(states):
        sx = bx0 + si * (seg + 1) * u
        for r in range(rows):
            for c in range(seg):
                d = abs(c - 4) + abs(r - 4)
                cx0, cy0 = sx + c * u + u * 0.1, by0 + r * u + u * 0.06
                cx1, cy1 = sx + (c + 1) * u - u * 0.1, by0 + (r + 1) * u - u * 0.06
                if st == 'empty':
                    pen.rect(cx0, cy0, cx1, cy1, outline=(150, 132, 120), width=1.5, radius=u * 0.3)
                    continue
                figure = (d <= 3) if st == 'clear' else (d == 3)
                pen.rect(cx0, cy0, cx1, cy1, fill=(250, 244, 230) if figure else (88, 56, 116), radius=u * 0.34)
        if si < 6:
            pen.rect(sx + seg * u + u * 0.3, by0, sx + seg * u + u * 0.7, by0 + rows * u, fill=(84, 66, 52))
        tally(pen, sx + seg * u / 2, by0 + rows * u + 10, si + 1, 22, (200, 194, 210), center=True)
    # path across the fire: three lanes
    ly = [py + 236, py + 296, py + 356]   # elder, fire, younger
    lx0, lx1 = px + 104, px + pw - 30
    for yy in ly:
        for xx in range(int(lx0), int(lx1), 18):
            pen.rect(xx, yy - 1, xx + 8, yy + 1, fill=(56, 52, 66))
    sign_cell(pen, 'east_door', px + 24, ly[0] - 16, 32, frame=2, beads=False)
    sign_cell(pen, 'west_door', px + 62, ly[0] - 16, 32, frame=2, beads=False)
    sign_cell(pen, 'fire', px + 43, ly[1] - 16, 32, frame=2, beads=False)
    for k, cx in ((0, px + 40), (1, px + 78)):
        pen.rect(cx - 13, ly[2] - 13, cx + 13, ly[2] + 13, fill=P['purple'])
        pen.rect(cx - 7, ly[2] - 7, cx + 7, ly[2] + 7, fill=P['white'])
    # fire glow in the middle lane
    fx = px + pw * 0.5
    pen.circle(fx, ly[1], 18, fill=(120, 60, 30))
    pen.circle(fx, ly[1], 11, fill=(230, 150, 60))
    pen.circle(fx, ly[1], 5, fill=(255, 230, 170))
    WP = (250, 244, 230)
    xa, xb, xc, xd = lx0 + 10, fx - 70, fx + 70, lx1 - 60
    path = [(xa, ly[0]), (xb, ly[0]), (xb, ly[2]), (xc, ly[2]), (xc, ly[0]), (xd, ly[0])]
    pen.line(path, WP, 5)
    for pt in path[1:]:
        pen.circle(pt[0], pt[1], 6, fill=WP)
    # pending last step to the firekeepers: dashed
    for yy in range(int(ly[0] + 8), int(ly[1] - 4), 10):
        pen.rect(xd - 2, yy, xd + 2, yy + 5, fill=(170, 160, 150))
    pen.circle(xd, ly[1], 9, outline=WP, width=3)


def build_board():
    img = Image.new('RGB', (W * S, H * S), BG)
    pen = Pen(img, S)
    pen.text(60, 54, 'LONGHOUSE CONFEDERACY 2035  ·  SCRIPT AND SIGNAGE: WAMPUM SIGNS AND CLAN SYMBOLS', 48, bold=True)
    pen.text(3780, 66, 'Four Suns · Haudenosaunee · code-drawn reference · v1 · 25 Oct 2026', 24, fill=GREY, anchor='ra')
    pen.text(3780, 98, 'renders stay text-free; exact signs only by code overlay', 24, fill=GREY, anchor='ra')
    draw_library(pen)
    draw_clans(pen)
    draw_key(pen)
    ay = 1486
    section_head(pen, 60, ay, 'IN USE  ·  how the signs appear in 2035', 3720)
    tw_, gap = 720, 30
    th = 2098 - (ay + 66)
    funcs = [app_wayfinding, app_livery, app_phone, app_packaging, app_review]
    for i, f in enumerate(funcs):
        f(pen, 60 + i * (tw_ + gap), ay + 66, tw_, th)
    pen.rect(0, 2112, W, H, fill=INK)
    pen.text(60, 2136, 'RULES:  one cell = one word, no alphabet or syllabary  ·  message belts 1-4 cells, left to right  ·  '
                       'clan symbols say who, never which way  ·  Hiawatha and Two Row are bands only  ·  white pine on vehicles '
                       'and rigid plaques only  ·  no masks  ·  English line smaller, words only, never alone', 21,
             fill=P['cream'], anchor='lm')
    out = img.resize((W, H), Image.LANCZOS)
    out.save(OUT_BOARD, optimize=True)
    return out


# ---------------------------------------------------------------- glyph PNGs
def save_glyphs():
    os.makedirs(OUT_GLYPHS, exist_ok=True)
    files = {}
    G, SS = 512, 4
    for sg in SIGNS:
        img = Image.new('RGBA', (G * SS, G * SS), (0, 0, 0, 0))
        pen = Pen(img, SS)
        m, f = 16, 14
        pen.rect(m, m, G - m, G - m, fill=LEATHER + (255,), radius=10)
        draw_sign(pen, sg[1], m + f, m + f, G - 2 * (m + f))
        fn = f'{sg[0]}_{sg[2].lower().replace(" ", "_")}.png'
        img.resize((G, G), Image.LANCZOS).save(os.path.join(OUT_GLYPHS, fn))
        files[sg[0]] = REL_GLYPHS + fn
    for cid, key, name in CLANS:
        img = Image.new('RGBA', (G * SS, G * SS), (0, 0, 0, 0))
        pen = Pen(img, SS)
        clan_plaque(pen, key, 16, 16, G - 32)
        fn = f'{cid}_clan_{key}.png'
        img.resize((G, G), Image.LANCZOS).save(os.path.join(OUT_GLYPHS, fn))
        files[cid] = REL_GLYPHS + fn
        img = Image.new('RGBA', (G * SS, G * SS), (0, 0, 0, 0))
        pen = Pen(img, SS)
        draw_clan(pen, key, 16, 16, G - 32, P['purple'] + (255,), (0, 0, 0, 0))
        fn = f'{cid}_clan_{key}_silhouette.png'
        img.resize((G, G), Image.LANCZOS).save(os.path.join(OUT_GLYPHS, fn))
        files[cid + '_silhouette'] = REL_GLYPHS + fn
    for variant, col in (('light', P['white']), ('dark', INK)):
        for d in range(10):
            img = Image.new('RGBA', (160 * SS, 128 * SS), (0, 0, 0, 0))
            pen = Pen(img, SS)
            tally(pen, 80, 24, d, 80, col + (255,), thread=tuple(int(v * 0.6) for v in col) + (255,), center=True)
            fn = f'bead_numeral_{d}_{variant}.png'
            img.resize((160, 128), Image.LANCZOS).save(os.path.join(OUT_GLYPHS, fn))
            files[f'N{d}_{variant}'] = REL_GLYPHS + fn
    img = Image.new('RGBA', (G * SS, G * SS), (0, 0, 0, 0))
    pen = Pen(img, SS)
    draw_pine_emblem(pen, 16, 16, G - 32, P['white'] + (255,))
    img.resize((G, G), Image.LANCZOS).save(os.path.join(OUT_GLYPHS, 'emblem_white_pine_livery.png'))
    files['emblem_white_pine'] = REL_GLYPHS + 'emblem_white_pine_livery.png'
    return files


# ---------------------------------------------------------------- spec
def write_spec(files):
    signs = []
    for sg in SIGNS:
        sid, key, name, meaning, grp, pol, src, cons, use = sg
        ground, fig, _ = pol_colours(pol)
        signs.append({'id': sid, 'name': name, 'meaning': meaning, 'group': f'{grp} {GROUPS[grp]}', 'motif_key': key,
                      'polarity': {'purple': 'white figure on purple', 'white': 'purple figure on white',
                                   'red': 'white figure on red'}[pol],
                      'source': src, 'construction': cons, 'usage': use, 'rotatable': key == 'go',
                      'bead_grid': [''.join('#' if (c, r) in GRIDS[key].on else '.' for c in range(N)) for r in range(N)],
                      'glyph': files[sid]})
    clans = []
    for cid, key, name in CLANS:
        clans.append({'id': cid, 'name': name, 'motif_key': key,
                      'nations': [n for n in NATIONS if key in CLAN_NATIONS[n]],
                      'glyph_plaque': files[cid], 'glyph_silhouette': files[cid + '_silhouette']})
    spec = {
        'world': 'haudenosaunee', 'version': 1, 'date': '2026-10-25', 'board': 'canon/haudenosaunee/script_board.png',
        'built_by': 'scripts/script_boards/haudenosaunee.py',
        'status_of_writing': (
            'The Longhouse Confederacy has no phonetic script in 2035. It records and signs with wampum: a closed set of '
            '24 bead pictograms (one 13x13 bead cell = one word), strung into message belts read left to right, plus '
            'bead-string numerals. Clan symbols are a second register (smooth silhouettes, as on gable plaques and in '
            'pictographic treaty signatures) that names WHO, never WHICH WAY. Mohawk, Oneida, Onondaga, Cayuga and Seneca '
            'are spoken, not spelled, in-world. The only phonetic writing in public is the English trade line, smaller, '
            'words only, never alone. No syllabary is invented: none existed and a made-up one would read as costume.'),
        'panel_notes': {
            'historian': (
                'Grounded in public sources on wampum as record and credential: tubular shell beads, white (whelk) and '
                'purple (quahog); belts read by keepers, the Onondaga as Firekeepers and wampum keepers; figures limited to '
                'lines, hollow squares and diamonds, linked human figures and trees; dark or red-painted belts for grave or '
                'urgent matters. The Hiawatha belt and Two Row stay ornament bands exactly as canon says; their meanings '
                'are not restated or extended. Every other belt here (message belts, the review belt) is a 2035 invention '
                'and is labelled so. Not depicted: medicine (False Face) masks, whose display and reproduction the '
                'Haudenosaunee Grand Council has asked to stop; condolence strings; the Circle Wampum; any named historic '
                'belt beyond the two canon bands. Clans: matrilineal, crossing nation lines; the nine-symbol set follows '
                'the canon list; per-nation lists are best-attested historic lists and vary between communities, so '
                'they must be checked with Haudenosaunee advisers. Sign names are English production labels; spoken '
                'names are left to a language consultant rather than spelled wrongly here.'),
            'graphic_wayfinding': (
                'Every sign differs by silhouette, not only colour (EASTERN/WESTERN DOOR are mirrored; TREE vs GROVE '
                'differ by count; HOME is a closed plan with hearths, the doors are open plans with a path). Three '
                'polarities carry meaning: white on purple = default, purple on white = care and peace, white on red = '
                'hazard. GO is the only rotating sign. Bead texture survives down to about 40 px per cell; below that use '
                'the solid-pixel version. Tram lines use the four bright floral-bead colours so they never compete with '
                'wampum purple and white.'),
            'futurist': (
                'Wampum was already a data medium; in 2035 it is the native format of the civic record. The '
                'seventh-generation review is visible as a belt that cannot be finished: one segment per generation '
                'ahead, woven white only when that generation is judged clear, and a matter travels across the fire '
                '(Elder Brothers to Younger Brothers and back, then the Onondaga firekeepers) before it is woven. An AI '
                'not yet woven carries no SEVEN GENERATIONS mark and may not be deployed.'),
            'production_design': (
                'Renders cannot spell or weave reliably: prompts ask for plain glowing panels and purple-and-white bead '
                'bands; exact signs are composited in code from canon/haudenosaunee/glyphs/. Liveries: forest green and '
                'oxblood, linked-diamond waist band, one rigid white-pine emblem; Two Row band only at Tkaronto and '
                'Onguiaahra. Clan plaques are rigid gable plaques, never cloth.'),
        },
        'grammar': {
            'sign_cell': '13 x 13 tubular beads, vertical ovals as in ornament_ref; leather-brown edge about 1/26 of the cell.',
            'message_belt': '1 to 4 cells on one leather edge, read left to right: WHAT, WHERE, WHICH WAY, then an optional bead-string numeral (line, minutes, count, weight).',
            'ornament_band': 'Dress, architecture and livery use the canon wampum bands (linked diamonds, hexagons, hand-in-hand figures; Hiawatha geometry on council buildings and formal coats; Two Row at treaty ports). Ornament bands are never read as messages.',
            'polarity': {'white on purple': 'places, movement, services (default)',
                         'purple on white': 'care and peace: WATER, MEDICINE, HELP, HERE, RECORD, GROVE',
                         'white on red': 'CAUTION, STOP (red paint marked urgent news on historic belts)'},
            'directions': 'East = EASTERN DOOR, west = WESTERN DOOR (the city and the Confederacy read as one longhouse); LAKE = lakeward; GO rotates for left, right, straight on, level below.',
            'compounds': ['W01 + any service = Confederacy-run (e.g. W01 W15 public clinic)',
                          'W11 + W12 = exit (door, then go)', 'clan + W16 = that clan\'s houses (address)',
                          'W08 + W03/W04 + numeral = tram line and direction', 'W22 + W24 = no entry beyond, by the grove',
                          'W09 + W05 = ferry pier'],
            'place_names': 'Intercity panels: COUNCIL FIRE = Onondaga, EASTERN DOOR = Skahnéhtati, WESTERN DOOR = Ganondagan; Tkaronto and Onguiaahra are named by the English line only where a hub has one; a pictogram for them is not invented here.',
        },
        'signs': signs,
        'clans': {
            'register': 'Smooth silhouettes on rigid plaques (cream ground, purple figure, bead-dot border), after painted clan emblems on longhouse ends and pictographic treaty signatures.',
            'meaning_rule': 'Clan symbols name WHO: clan-house plaques on longhouse blocks, maker marks of women-led cooperatives, signatures, council seating, the profile on a device. Never a direction, line, hazard, mascot or commercial logo.',
            'symbols': clans,
            'nation_lists_note': 'Best-attested historic lists (Mohawk and Oneida: Turtle, Wolf, Bear; Onondaga: all nine; Cayuga: Turtle, Wolf, Bear, Snipe, Heron; Seneca: eight, no Eel). Lists differ between communities and sources; confirm with Haudenosaunee advisers before filming. Tuscarora not shown (canon). The Deer clan figure keeps its antlers as a clan animal; the antlers of office are never shown (simulated adviser review, 25 Oct).',
        },
        'numerals': {
            'name': 'bead-string numerals',
            'construction': 'Decimal, most significant digit first, left to right on one thread. 1-4 = upright tube beads; 5 = a diamond bead; 6-9 = diamond then 1-4 tubes; 0 = an open ring. Clock = hours, a small knot, minutes.',
            'source': 'counting strings and invitation tallies as the historic basis; the standard itself is a 2035 invention.',
            'use': 'The only numerals in-world: screens, signs, livery, packaging. The English line never carries digits.',
            'glyphs': {k: v for k, v in files.items() if k.startswith('N')},
        },
        'reserved': {
            'hiawatha_band': 'Council buildings and formal coats only; never a sign cell, flag, banner, caption or logo.',
            'two_row_band': 'Treaty-port buildings, Tkaronto and Onguiaahra liveries only; never a sign cell, flag or banner.',
            'white_pine': 'Vehicle and vessel liveries, one rigid gable plaque, rigid sign panels (W01, W22). Never on banners, pennants or pole flags.',
            'never_depicted': ['medicine (False Face) masks', 'condolence strings', 'new meanings for real historic belts',
                               'Plains imagery, war bonnets, feather fans', 'maple leaf (reads as Canada)'],
        },
        'applications': {
            'wayfinding': 'Glulam timber frame, charcoal glass face; one message belt per row; bead numeral in its own dark box; English line only at hubs, ports and clinics.',
            'tram_livery': 'Barrel-roofed car in forest green with an oxblood skirt; linked-diamond waist band in purple and white; one rigid white-pine emblem on the body; nose display = line colour + bead numeral. Line colours: 1 blue, 2 red, 3 yellow, 4 green (bright bead palette).',
            'device_screen': 'Home screen of sign cells; clock as bead strings with a knot; notification = one white bead on a thread; status bar carries the SEVEN GENERATIONS mark of the reviewed assistant; dock = the owner\'s clan plaque.',
            'packaging': 'Kraft pack with a message belt (contents), weight as a bead string, the maker cooperative\'s clan plaque, a small floral bead strip; export packs add one small English line, words only.',
            'seventh_generation_review': 'Digital wampum wall (LED bead matrix in a timber frame): header belt SEVEN GENERATIONS + RECORD; the review belt of seven segments (white = clear, hollow = concern, empty sockets = not yet woven) with bead numerals 1-7; below, three lanes (Elder Brothers marked by the two doors, the fire, Younger Brothers) and the path of the matter across the fire, the last step to the firekeepers pending.',
        },
        'second_language': {
            'language': 'English (coastal successor states and treaty-port trade)',
            'rule': 'Smaller (max 40% of the cell height), always under its belt, never alone, words only (numbers stay as beads); only at transit hubs, treaty ports, borders, clinics and on export packs.',
            'examples': {'Tram · eastbound to Skahnéhtati': 'under TRAM + EASTERN DOOR + GO', 'Clinic': 'under MEDICINE + GO',
                         'White flint corn flour': 'export pack'},
            'in_renders': 'Never. Krea renders stay text-free; this line exists only on this board and in code overlays.',
            'place_name_spelling': "Place names on the English line use the nation's own modern community spelling (Skahnéhtati is the Mohawk form), as the trade-standard transliteration; production convention, to confirm with a speaker (simulated adviser review, 25 Oct).",
        },
        'caption_rules': [
            'Bible captions stay out-of-world: English, scripts/caption.py style (DejaVu Sans Bold, dark rounded box, bottom-left).',
            'A caption naming a sign concept may lead with that glyph PNG at caption height.',
            'Any caption that names a nation or city uses the correct one (no Oneida names in Onondaga).',
            'In-world signage added in code: composite glyph PNGs onto plain glowing panels with a perspective warp; message belts of 1-4 cells; numbers only as bead strings.',
            'Never composite signs onto clothing, faces or moving crowds; dress bands stay as rendered ornament.',
        ],
        'render_rules': {
            'prompt_sentence': 'Signs are plain glowing panels or short purple-and-white shell-bead plaques of separate square cells with simple pictograms (a tree, a door, a tram, waves, linked figures) and rigid clan-animal plaques; numbers appear only as short strings of beads; no letters, digits or characters.',
            'reference': 'This board may be attached as an extra reference image for sign-heavy panels (stations, AI review, devices); the wardrobe sheet and ornament sheet stay references 1 and 2.',
        },
    }
    with open(OUT_SPEC, 'w', encoding='utf-8') as fh:
        json.dump(spec, fh, ensure_ascii=False, indent=1)


def preview(path):
    """Large preview of all 24 signs and 9 clans for shape review."""
    img = Image.new('RGB', (2400 * 2, 1400 * 2), BG)
    pen = Pen(img, 2)
    for i, sg in enumerate(SIGNS):
        x = 30 + (i % 8) * 295
        y = 30 + (i // 8) * 300
        sign_cell(pen, sg[1], x, y, 240)
        pen.text(x, y + 250, sg[2], 22, bold=True)
    for i, (cid, key, name) in enumerate(CLANS):
        x = 30 + i * 262
        clan_plaque(pen, key, x, 940, 240)
        pen.text(x, 1190, name, 22, bold=True)
    img.resize((2400, 1400), Image.LANCZOS).save(path)


if __name__ == '__main__':
    import sys
    if len(sys.argv) > 2 and sys.argv[1] == '--preview':
        preview(sys.argv[2])
        sys.exit(0)
    files = save_glyphs()
    write_spec(files)
    build_board()
    print('board', OUT_BOARD)
    print('spec', OUT_SPEC)
    print('glyphs', len(os.listdir(OUT_GLYPHS)), OUT_GLYPHS)
