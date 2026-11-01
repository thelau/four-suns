#!/usr/bin/env python3
"""Inca (Tawantinsuyu) script and signage board: 24 tocapu signs + the quipu key, built in code.

Outputs (paths relative to the repo root):
  canon/inca/script_board.png      3840x2160 reference board (also reference image for renders)
  canon/inca/script_spec.json      sign inventory, grammar, quipu key, usage and caption rules
  canon/inca/glyphs/*.png          transparent PNGs: 24 tocapu signs, knot numerals, knot types

Run with any Python that has Pillow (the project uses a scratch venv):
  <venv>/bin/python scripts/script_boards/inca.py
Palette and motifs follow canon/inca/ornament_ref.png. Self-contained (no glyphkit dependency).
"""
import json
import math
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT_BOARD = os.path.join(ROOT, 'canon', 'inca', 'script_board.png')
OUT_SPEC = os.path.join(ROOT, 'canon', 'inca', 'script_spec.json')
OUT_GLYPHS = os.path.join(ROOT, 'canon', 'inca', 'glyphs')

# ---------------------------------------------------------------- palette (sampled from ornament_ref.png)
P = {
    'red': (150, 28, 30), 'wine': (110, 20, 35), 'ochre': (204, 148, 40), 'tan': (130, 100, 62),
    'black': (26, 24, 22), 'cream': (234, 224, 200), 'navy': (38, 52, 100), 'green': (40, 104, 88),
    'purple': (88, 40, 92), 'brown': (105, 72, 48),
}
BG = (214, 212, 207)
INK = (26, 24, 22)
GREY = (92, 88, 82)
BRONZE = (74, 60, 44)
SCREEN = (16, 18, 22)
HEX = {k: '#%02X%02X%02X' % v for k, v in P.items()}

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
FONT_ZH = next((p for p in ['/System/Library/Fonts/Hiragino Sans GB.ttc', '/System/Library/Fonts/STHeiti Medium.ttc',
                            '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'] if os.path.exists(p)), None)
_FC = {}


def font(size, bold=False, zh=False):
    key = (size, bold, zh)
    if key not in _FC:
        path = FONT_ZH if zh else (FONT_BOLD if bold else FONT_REG)
        _FC[key] = ImageFont.truetype(path, size) if path else ImageFont.load_default()
    return _FC[key]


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
            self.d.rounded_rectangle(b, radius=self._s(radius), fill=fill, outline=outline, width=int(self._s(width)))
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

    def ellipse(self, x0, y0, x1, y1, fill=None, outline=None, width=1):
        self.d.ellipse([self._s(x0), self._s(y0), self._s(x1), self._s(y1)], fill=fill, outline=outline,
                       width=int(self._s(width)) if outline else 0)

    def text(self, x, y, s, size, bold=False, fill=INK, anchor='la', zh=False):
        self.d.text((self._s(x), self._s(y)), s, font=font(int(size * self.S), bold, zh), fill=fill, anchor=anchor)

    def tw(self, s, size, bold=False, zh=False):
        b = self.d.textbbox((0, 0), s, font=font(int(size * self.S), bold, zh))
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


# ---------------------------------------------------------------- the 24 tocapu signs
# Each motif is drawn on a 12x12 module grid inside a square cell (x, y, size s).
SIGNS = [
    # id, key, quechua, english, group, source, ground, colours, construction, usage
    ('T01', 'chakana', 'TAWANTINSUYU', 'the state; public service, official', 'I',
     'ornament_ref row 2 cell 1', ['red', 'black', 'ochre'],
     'Red ground; black stepped cross (chakana) with three steps per corner; ochre centre square.',
     'Prefix for anything run by the state: ministries, storehouse network, courts, public transit operator. The only emblem of the realm (no flags, no crests).'),
    ('T02', 'navel', 'QOSQO', 'the navel: capital, city centre, you are here', 'I',
     'ornament_ref row 2 cell 3', ['ochre', 'black'],
     'Ochre ground; black square ring; black central dot.',
     'Qosqo as destination; on any map or panel it marks YOU ARE HERE. Centre of every district plan.'),
    ('T03', 'suyu_nw', 'CHINCHAYSUYU', 'north-west quarter; northbound (Kitu)', 'I',
     'new 2035 (four-quarter grammar)', ['cream', 'navy', 'black'],
     'Cream ground; north-west quadrant filled navy; small black centre square where the four quarters meet.',
     'Direction quarter on wayfinding and the colour/identity of the Chinchaysuyu transit lines (navy).'),
    ('T04', 'suyu_ne', 'ANTISUYU', 'north-east quarter; the forest, eastbound', 'I',
     'new 2035 (four-quarter grammar)', ['cream', 'green', 'black'],
     'Cream ground; north-east quadrant filled green; small black centre square.',
     'Direction quarter; Antisuyu line colour (green).'),
    ('T05', 'suyu_se', 'QULLASUYU', 'south-east quarter; Titicaca, the altiplano', 'I',
     'new 2035 (four-quarter grammar)', ['cream', 'red', 'black'],
     'Cream ground; south-east quadrant filled red; small black centre square.',
     'Direction quarter; Qullasuyu line colour (red).'),
    ('T06', 'suyu_sw', 'KUNTISUYU', 'south-west quarter; the coast, westbound', 'I',
     'new 2035 (four-quarter grammar)', ['cream', 'ochre', 'black'],
     'Cream ground; south-west quadrant filled ochre; small black centre square.',
     'Direction quarter; Kuntisuyu line colour (ochre).'),
    ('T07', 'nan', 'ÑAN', 'road, walkway, footpath, stairs', 'II',
     'ornament_ref row 1 cell 8', ['cream', 'wine'],
     'Cream ground; wine stepped diagonal band, five steps from top-left to bottom-right.',
     'Pedestrian routes, Qhapaq Ñan trails, stairways and terrace paths.'),
    ('T08', 'rail', 'ANTA ÑAN', 'rail: railway, tram, metro (2035 coinage, "metal road")', 'II',
     'ornament_ref row 1 cell 5', ['purple', 'cream'],
     'Purple ground; four cream horizontal bars.',
     'Stations, platforms, tram stops. Followed by a suyu cell for the line and a knot numeral for the platform.'),
    ('T09', 'cable', 'WASKA', 'rope: gondola, cable car, lift', 'II',
     'new 2035', ['black', 'ochre', 'red', 'cream'],
     'Black ground; ochre rope line near the top; short ochre hanger; red cabin block with a cream window band.',
     'Gondola stations to the carved hill districts, lifts, funiculars.'),
    ('T10', 'cross_x', 'TINKUY', 'meeting: interchange, junction, chasqui relay, messages', 'II',
     'ornament_ref row 1 cell 6', ['black', 'ochre', 'red'],
     'Black ground; ochre diagonal X; red centre square.',
     'Transfer points between lines, post and parcel relays, and the messages app on devices.'),
    ('T11', 'door', 'PUNKU', 'door: entrance, exit, gate', 'II',
     'new 2035 (trapezoidal Inca door)', ['wine', 'cream', 'black'],
     'Wine ground; cream trapezoidal double-jamb doorway with a black trapezoid opening.',
     'Entrances and exits; EXIT is PUNKU followed by PURIY pointing away from the space.'),
    ('T12', 'chevron', 'PURIY', 'go: this way (the only sign that rotates)', 'II',
     'new 2035', ['black', 'cream'],
     'Black ground; cream stepped chevron pointing right.',
     'Direction. Rotated in 90-degree steps only (right, left, up = straight on, down = below/stairs down).'),
    ('T13', 'quad_dots', 'QOLLQA', 'storehouse: allotment point, depot, supplies', 'III',
     'ornament_ref row 1 cell 4', ['navy', 'red', 'ochre', 'cream'],
     'Navy edge; four quadrants red/ochre/ochre/red, each with a cream dot (grain).',
     'Storehouse allotment points (the moneyless economy), depots, supply lockers.'),
    ('T14', 'diamond_brown', 'QHATU', 'market: exchange, trade, foreign trade desk', 'III',
     'ornament_ref row 2 cell 2', ['brown', 'cream', 'red'],
     'Brown ground; cream diamond; small red diamond centre.',
     'Barter and exchange markets, the Rimaq trade houses, foreign-exchange desks for visitors.'),
    ('T15', 'terrace', 'MIKHUY', 'food: eating place, kitchen, farm terrace', 'III',
     'ornament_ref row 1 cell 3', ['ochre', 'red'],
     'Ochre ground; red stepped triangles in the top-left and bottom-right corners (terraces).',
     'Eating places, canteens, state restaurants, farm produce.'),
    ('T16', 'channel', 'UNU', 'water: drinking water, fountain, washrooms, baths', 'III',
     'ornament_ref row 2 cell 4 (mirrored)', ['navy', 'cream'],
     'Navy ground; cream stepped triangles in the top-right and bottom-left corners (mirror of MIKHUY).',
     'Drinking fountains, washrooms, baths, water channels. Mirrored from MIKHUY so the pair differs by shape, not only colour.'),
    ('T17', 'seed', 'HAMPI', 'medicine: clinic, pharmacy, first aid', 'III',
     'new 2035', ['green', 'cream', 'red'],
     'Green ground; cream stepped disc ring (woven circle); red centre square.',
     'Clinics, hospitals, pharmacies, first aid. Never a cross of any kind.'),
    ('T18', 'kancha', 'TAMPU', 'way station: lodging, hotel, home', 'III',
     'ornament_ref row 1 cell 7', ['green', 'cream', 'red'],
     'Green edge; cream square ring; red square; cream centre dot (a kancha courtyard seen from above).',
     'Lodgings and hotels (heirs of the tampu), housing compounds, home on a device.'),
    ('T19', 'khipu', 'KHIPU', 'record: information point, data, the Great Quipu', 'IV',
     'new 2035 (quipu pictogram)', ['cream', 'black', 'red', 'ochre', 'green', 'navy', 'wine'],
     'Cream ground; black main cord across the top; five pendant cords (red, ochre, green, navy, wine) with black knots.',
     'Information points, ledgers, archives, any screen of the Great Quipu; the record icon on devices.'),
    ('T20', 'steps', 'YACHAY', 'learning: school, library, museum', 'IV',
     'new 2035', ['wine', 'cream', 'ochre'],
     'Wine ground; a stepped triangle of squares (one ochre on top, two then three cream below).',
     'Schools (yachay wasi), universities, libraries, museums.'),
    ('T21', 'diamond_red', 'INTI', 'the sun: the sacred zone, festival, solstice', 'IV',
     'ornament_ref row 1 cell 1', ['red', 'ochre', 'black'],
     'Red ground; ochre diamond; black diamond centre.',
     'Marks the one sacred zone (Qorikancha), Inti Raymi and festival routes. Never on commercial goods.'),
    ('T22', 'peak', 'APU', 'mountain lord: protected ground, do not carve', 'IV',
     'new 2035', ['navy', 'tan', 'cream'],
     'Navy ground; stepped tan mountain with a cream snow cap.',
     'Protected mountain ground, trailheads, consent boundaries. APU + HARKAY = no entry beyond, by the mountain.'),
    ('T23', 'checker3', 'QHAWAQ', 'watcher: guard, police, emergency help', 'IV',
     'ornament_ref row 1 cell 2', ['cream', 'black'],
     'Cream ground; 3x3 checker with five black squares (corners and centre), the honour checker in miniature.',
     'Guards, police posts, emergency call points. Derived from the honour checkerboard, which itself stays on dress only.'),
    ('T24', 'hourglass', 'HARKAY', 'block: caution, danger, stop, closed', 'IV',
     'new 2035', ['ochre', 'black'],
     'Ochre ground; two black stepped triangles meeting point to point (blocking hourglass).',
     'Hazards, closed routes, stop lines, works zones; after APU it means the mountain forbids entry.'),
]
GROUPS = {'I': 'STATE AND PLACE', 'II': 'MOVEMENT', 'III': 'SERVICES', 'IV': 'RECORD, SACRED AND SAFETY'}
BYKEY = {s[1]: s for s in SIGNS}
BYID = {s[0]: s for s in SIGNS}


def draw_motif(pen, key, x, y, s):
    u = s / 12.0

    def R(a, b, c, d, col):
        pen.rect(x + a * u, y + b * u, x + c * u, y + d * u, fill=P[col])

    def C(cx, cy, r, col):
        pen.circle(x + cx * u, y + cy * u, r * u, fill=P[col])

    def Q(pts, col):
        pen.poly([(x + a * u, y + b * u) for a, b in pts], fill=P[col])

    def L(pts, col, w):
        pen.line([(x + a * u, y + b * u) for a, b in pts], P[col], w * u)

    if key == 'chakana':
        R(0, 0, 12, 12, 'red')
        R(4.5, 1, 7.5, 11, 'black'); R(1, 4.5, 11, 7.5, 'black')
        R(3.3, 2.2, 8.7, 9.8, 'black'); R(2.2, 3.3, 9.8, 8.7, 'black')
        R(5.2, 5.2, 6.8, 6.8, 'ochre')
    elif key == 'navel':
        R(0, 0, 12, 12, 'ochre')
        R(1.6, 1.6, 10.4, 10.4, 'black'); R(3.2, 3.2, 8.8, 8.8, 'ochre')
        C(6, 6, 1.15, 'black')
    elif key.startswith('suyu_'):
        col = {'nw': 'navy', 'ne': 'green', 'se': 'red', 'sw': 'ochre'}[key[-2:]]
        R(0, 0, 12, 12, 'cream')
        qx = 1.2 if key[-1] == 'w' else 6
        qy = 1.2 if key[-2] == 'n' else 6
        R(qx, qy, qx + 4.8, qy + 4.8, col)
        R(5, 5, 7, 7, 'black')
    elif key == 'nan':
        R(0, 0, 12, 12, 'cream')
        for i in range(5):
            x0 = 1 + 2 * i
            R(x0, 1 + 2 * i, min(x0 + 3, 11), 1 + 2 * i + 2, 'wine')
    elif key == 'rail':
        R(0, 0, 12, 12, 'purple')
        for k in range(4):
            R(1.6, 1.9 + 2.3 * k, 10.4, 3.1 + 2.3 * k, 'cream')
    elif key == 'cable':
        R(0, 0, 12, 12, 'black')
        Q([(0.8, 2.0), (11.2, 1.2), (11.2, 2.0), (0.8, 2.8)], 'ochre')
        R(5.6, 2.2, 6.4, 4.6, 'ochre')
        R(3.0, 4.6, 9.0, 10.2, 'red')
        R(3.8, 5.6, 8.2, 7.2, 'cream')
    elif key == 'cross_x':
        R(0, 0, 12, 12, 'black')
        L([(1.6, 1.6), (10.4, 10.4)], 'ochre', 1.25); L([(10.4, 1.6), (1.6, 10.4)], 'ochre', 1.25)
        R(4.5, 4.5, 7.5, 7.5, 'red')
    elif key == 'door':
        R(0, 0, 12, 12, 'wine')
        Q([(3.7, 1.6), (8.3, 1.6), (9.8, 11), (2.2, 11)], 'cream')
        Q([(5.0, 3.4), (7.0, 3.4), (7.9, 11), (4.1, 11)], 'black')
    elif key == 'chevron':
        R(0, 0, 12, 12, 'black')
        for k in range(3):
            R(2 + 1.5 * k, 1.5 + 1.5 * k, 4.6 + 1.5 * k, 3.1 + 1.5 * k, 'cream')
            R(2 + 1.5 * k, 8.9 - 1.5 * k, 4.6 + 1.5 * k, 10.5 - 1.5 * k, 'cream')
        R(6.5, 4.5, 9.6, 7.5, 'cream')
    elif key == 'quad_dots':
        R(0, 0, 12, 12, 'navy')
        R(0.8, 0.8, 6, 6, 'red'); R(6, 0.8, 11.2, 6, 'ochre'); R(0.8, 6, 6, 11.2, 'ochre'); R(6, 6, 11.2, 11.2, 'red')
        for cx, cy in [(3.4, 3.4), (8.6, 3.4), (3.4, 8.6), (8.6, 8.6)]:
            C(cx, cy, 0.85, 'cream')
    elif key == 'diamond_brown':
        R(0, 0, 12, 12, 'brown')
        Q([(6, 1.4), (10.6, 6), (6, 10.6), (1.4, 6)], 'cream')
        Q([(6, 4.3), (7.7, 6), (6, 7.7), (4.3, 6)], 'red')
    elif key in ('terrace', 'channel'):
        g, f = ('ochre', 'red') if key == 'terrace' else ('navy', 'cream')
        R(0, 0, 12, 12, g)
        for i in range(6):
            a0, a1 = 1, 7 - i
            if key == 'terrace':
                R(a0, 1 + i, a1, 2 + i, f); R(12 - a1, 10 - i, 12 - a0, 11 - i, f)
            else:
                R(12 - a1, 1 + i, 12 - a0, 2 + i, f); R(a0, 10 - i, a1, 11 - i, f)
    elif key == 'seed':
        R(0, 0, 12, 12, 'green')
        halves = [2, 3.5, 4, 4.5, 4.5, 4.5, 4.5, 4, 3.5, 2]
        for j, h in enumerate(halves):
            R(6 - h, 1 + j, 6 + h, 2 + j, 'cream')
        inner = [0, 1, 2, 2.5, 2.5, 2.5, 2.5, 2, 1, 0]
        for j, h in enumerate(inner):
            if h:
                R(6 - h, 1 + j, 6 + h, 2 + j, 'green')
        R(5, 5, 7, 7, 'red')
    elif key == 'kancha':
        R(0, 0, 12, 12, 'green')
        R(1.3, 1.3, 10.7, 10.7, 'cream'); R(3.0, 3.0, 9.0, 9.0, 'red')
        C(6, 6, 0.95, 'cream')
    elif key == 'khipu':
        R(0, 0, 12, 12, 'cream')
        R(0.9, 1.5, 11.1, 2.5, 'black')
        cols = ['red', 'ochre', 'green', 'navy', 'wine']
        ends = [10.6, 9.4, 10.9, 8.6, 10.0]
        knots = [[4.6, 7.8], [5.2, 6.4, 8.2], [4.2, 9.4], [6.0], [4.8, 6.0, 8.6]]
        for i, (c, e, ks) in enumerate(zip(cols, ends, knots)):
            cx = 2.2 + 1.9 * i
            R(cx - 0.35, 2.5, cx + 0.35, e, c)
            for k in ks:
                pen.ellipse(x + (cx - 0.62) * u, y + (k - 0.45) * u, x + (cx + 0.62) * u, y + (k + 0.45) * u, fill=P['black'])
    elif key == 'steps':
        R(0, 0, 12, 12, 'wine')
        R(4.6, 1.4, 7.4, 4.2, 'ochre')
        R(3.0, 4.8, 5.8, 7.6, 'cream'); R(6.2, 4.8, 9.0, 7.6, 'cream')
        R(1.4, 8.2, 4.2, 11.0, 'cream'); R(4.6, 8.2, 7.4, 11.0, 'cream'); R(7.8, 8.2, 10.6, 11.0, 'cream')
    elif key == 'diamond_red':
        R(0, 0, 12, 12, 'red')
        Q([(6, 1.2), (10.8, 6), (6, 10.8), (1.2, 6)], 'ochre')
        Q([(6, 4.0), (8.0, 6), (6, 8.0), (4.0, 6)], 'black')
    elif key == 'peak':
        R(0, 0, 12, 12, 'navy')
        for j in range(9):
            h = 1 + 0.5 * j
            R(6 - h, 2 + j, 6 + h, 3 + j, 'cream' if j < 3 else 'tan')
        R(0.5, 11, 11.5, 11.6, 'tan')
    elif key == 'checker3':
        R(0, 0, 12, 12, 'cream')
        st = 10.0 / 3
        for i in range(3):
            for j in range(3):
                if (i + j) % 2 == 0:
                    R(1 + i * st, 1 + j * st, 1 + (i + 1) * st, 1 + (j + 1) * st, 'black')
    elif key == 'hourglass':
        R(0, 0, 12, 12, 'ochre')
        halves = [4.6, 3.6, 2.6, 1.6, 0.8]
        for j, h in enumerate(halves):
            R(6 - h, 1.2 + j, 6 + h, 2.2 + j, 'black')
            R(6 - h, 9.8 - j, 6 + h, 10.8 - j, 'black')
    else:
        raise KeyError(key)


def draw_cell(pen, key, x, y, s, frame=None, rotate=0):
    """A tocapu cell with its black frame (frame width default s/14)."""
    f = s / 14.0 if frame is None else frame
    pen.rect(x - f, y - f, x + s + f, y + s + f, fill=INK)
    if rotate:
        # draw into a temp image and rotate (only PURIY rotates)
        S = pen.S
        tmp = Image.new('RGB', (int(s * S), int(s * S)), INK)
        tp = Pen(tmp, S)
        draw_motif(tp, key, 0, 0, s)
        tmp = tmp.rotate(rotate, resample=Image.BICUBIC)
        pen.img.paste(tmp, (int(x * S), int(y * S)))
    else:
        draw_motif(pen, key, x, y, s)


def band(pen, keys, x, y, s, gap=None, rotations=None):
    """Tocapu band: black frame, cells separated by black gaps (like ornament_ref)."""
    g = s / 9.0 if gap is None else gap
    n = len(keys)
    w = n * s + (n + 1) * g
    pen.rect(x, y, x + w, y + s + 2 * g, fill=INK)
    for i, k in enumerate(keys):
        rot = rotations.get(i, 0) if rotations else 0
        cx = x + g + i * (s + g)
        if rot:
            draw_cell(pen, k, cx, y + g, s, frame=0, rotate=rot)
        else:
            draw_motif(pen, k, cx, y + g, s)
    return w


# ---------------------------------------------------------------- quipu drawing
def darker(c, f=0.55):
    return tuple(int(v * f) for v in c)


def cord(pen, x, y0, y1, col, w=7):
    pen.rect(x - w / 2 - 1.5, min(y0, y1), x + w / 2 + 1.5, max(y0, y1), fill=darker(col, 0.5))
    pen.rect(x - w / 2, min(y0, y1), x + w / 2, max(y0, y1), fill=col)


def k_single(pen, x, y, col, w=7):
    pen.ellipse(x - w * 1.25, y - w * 0.8, x + w * 1.25, y + w * 0.8, fill=INK)
    pen.ellipse(x - w * 0.55, y - w * 0.45, x + w * 0.15, y - w * 0.05, fill=darker(col, 0.9))


def k_long(pen, x, y, n, col, w=7):
    """long knot of n turns centred at y; returns its height."""
    h = n * w * 0.95 + w
    pen.rect(x - w * 1.2, y - h / 2, x + w * 1.2, y + h / 2, fill=INK, radius=w * 0.9)
    for i in range(n):
        yy = y - h / 2 + w * 0.5 + (i + 0.5) * w * 0.95
        pen.line([(x - w * 0.9, yy - w * 0.25), (x + w * 0.9, yy + w * 0.25)], darker(col, 1.0) if col != P['black'] else P['cream'], max(1.5, w * 0.28))
    return h


def k_eight(pen, x, y, col, w=7):
    r = w * 0.95
    pen.circle(x, y - r * 0.85, r, outline=INK, width=w * 0.5)
    pen.circle(x, y + r * 0.85, r, outline=INK, width=w * 0.5)
    pen.circle(x, y, w * 0.45, fill=INK)


def k_digit(pen, x, cy, d, place, col, w=7, sp=None):
    """Knots for one decimal digit at a place (0 = units)."""
    if d == 0:
        return
    if place == 0:
        if d == 1:
            k_eight(pen, x, cy, col, w)
        else:
            k_long(pen, x, cy, d, col, w)
    else:
        sp = sp or w * 2.05
        top = cy - (d - 1) * sp / 2
        for i in range(d):
            k_single(pen, x, top + i * sp, col, w)


def pendant(pen, x, y0, value, rows, col, w=7, end=None, down=True):
    cord(pen, x, y0, end, col, w)
    digits = [int(c) for c in str(value).rjust(4, '0')][-4:]   # thousands..units
    for place in range(4):
        d = digits[3 - place]
        k_digit(pen, x, rows[place], d, place, col, w)


# ---------------------------------------------------------------- knot numerals (screen glyphs)
def _num_segments(value, size):
    """Layout of a knot numeral: list of (place, digit, height)."""
    digits = [int(c) for c in str(value)]
    seg = []
    for i, d in enumerate(digits):
        place = len(digits) - 1 - i
        if d == 0:
            h = size * 0.5
        elif place == 0 and d == 1:
            h = size * 0.78
        elif place == 0:
            h = size * (0.26 + d * 0.17 + (0.1 if d > 5 else 0))
        else:
            h = size * (0.08 + d * 0.21 + (0.1 if d > 5 else 0))
        seg.append((place, d, h))
    return seg


def numeral_height(value, size=40):
    seg = _num_segments(value, size)
    return sum(h for _, _, h in seg) + size * 0.24 * (len(seg) - 1)


def numeral(pen, x, y, value, col=(234, 224, 200), size=40, cordcol=None):
    """Screen knot numeral: places stacked top (highest) -> bottom (units) on a short cord.
    Upper places = dots (single knots); units = figure-eight (1) or a long-knot capsule with 2-9 turn bars;
    zero = open ring. Knots and bars are grouped in fives for legibility (2035 screen convention). Returns height."""
    seg = _num_segments(value, size)
    total = numeral_height(value, size)
    light = sum(col) > 380
    cc = cordcol or (tuple(int(v * 0.55) for v in col) if light else (120, 114, 104))
    bar = cc if light else (214, 204, 182)
    pen.rect(x - size * 0.035, y - size * 0.12, x + size * 0.035, y + total + size * 0.12, fill=cc)
    y0 = y
    for place, d, h in seg:
        cy = y0 + h / 2
        if d == 0:
            pen.circle(x, cy, size * 0.17, outline=col, width=max(2, size * 0.055))
        elif place == 0 and d == 1:
            r = size * 0.15
            pen.circle(x, cy - r * 0.95, r, outline=col, width=max(2, size * 0.06))
            pen.circle(x, cy + r * 0.95, r, outline=col, width=max(2, size * 0.06))
        elif place == 0:
            pen.rect(x - size * 0.21, y0, x + size * 0.21, y0 + h, fill=col, radius=size * 0.1)
            for t in range(d):
                ty = y0 + size * 0.13 + t * size * 0.17 + (size * 0.1 if t >= 5 else 0) + size * 0.06
                pen.rect(x - size * 0.15, ty - size * 0.035, x + size * 0.15, ty + size * 0.035, fill=bar)
        else:
            for t in range(d):
                ty = y0 + size * 0.04 + t * size * 0.21 + (size * 0.1 if t >= 5 else 0) + size * 0.105
                pen.circle(x, ty, size * 0.085, fill=col)
        y0 += h + size * 0.24
    return total


# ---------------------------------------------------------------- colour key
COLOUR_KEY = [
    ('cream', 'people: households, census, citizens', 'natural undyed cotton, the commonest historic cord'),
    ('green', 'crops and food: harvests, storehouse food', ''),
    ('ochre', 'metals and energy: mines, lithium, power', 'Garcilaso (1609): yellow cords counted gold'),
    ('red', "labour and defence: mit'a turns, guard", 'Garcilaso: red cords counted soldiers'),
    ('navy', 'water: glaciers, rain, channels, reservoirs', ''),
    ('tan', 'herds and fibre: llamas, alpacas, wool', ''),
    ('brown', 'earth and stone: land, inside the mountain', 'the cords the Great Quipu wants to knot'),
    ('purple', 'offerings and ritual: huacas, festivals', ''),
    ('wine', 'goods in transit: freight, chasqui parcels', ''),
    ('black', 'time: days, turns, the calendar', ''),
]


# ---------------------------------------------------------------- board
W, H, S = 3840, 2160, 2


def section_head(pen, x, y, label, w, col=INK):
    pen.text(x, y, label, 34, bold=True, fill=col)
    pen.rect(x, y + 46, x + w, y + 50, fill=col)


def draw_library(pen):
    x0, y0, colw = 60, 160, 353
    section_head(pen, x0, y0, '24 TOCAPU SIGNS  ·  one square = one word (ideograms, not an alphabet)', 2120)
    cell = 146
    y = y0 + 70
    for gi, g in enumerate(['I', 'II', 'III', 'IV']):
        pen.text(x0, y, f'{g}  ·  {GROUPS[g]}', 26, bold=True, fill=GREY)
        yc = y + 42
        items = [s for s in SIGNS if s[4] == g]
        for i, sg in enumerate(items):
            tx = x0 + i * colw + colw / 2 - 8
            draw_cell(pen, sg[1], tx - cell / 2, yc, cell)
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


def draw_quipu(pen):
    x0, y0 = 2250, 160
    section_head(pen, x0, y0, 'QUIPU KEY  ·  numbers and categories', 1530)
    # ---- diagram
    mx0, mx1, my = 2350, 2890, 735
    top_rows = [292, 410, 528, 646]        # units .. thousands (top cord reads upward)
    pen_rows = [1205, 1065, 945, 825]      # units .. thousands (pendants read downward)
    labels = ['× 1', '× 10', '× 100', '× 1000']
    for i in range(4):
        for yy in (top_rows[i], pen_rows[i]):
            for xx in range(mx0, mx1, 22):
                pen.rect(xx, yy - 1, xx + 11, yy + 1, fill=(178, 174, 166))
            pen.text(2340, yy, labels[i], 20, bold=True, fill=GREY, anchor='rm')
    W8 = 8
    tx = 2500
    cord(pen, tx, 250, my, P['green'], W8)
    for place, d in enumerate([6, 2, 7, 4]):
        k_digit(pen, tx, top_rows[place], d, place, P['green'], W8)
    pdefs = [(2440, 3705, 'green'), (2590, 1021, 'green'), (2740, 48, 'cream')]
    for x, v, c in pdefs:
        pendant(pen, x, my, v, pen_rows, P[c], w=W8, end=1275)
    sx0, sy0, sx1 = 2740, 790, 2840
    pen.line([(sx0, sy0), (sx1, sy0 + 60)], darker(P['red'], 0.5), 11)
    pen.line([(sx0, sy0), (sx1, sy0 + 60)], P['red'], 8)
    cord(pen, sx1, sy0 + 58, 1275, P['red'], W8)
    for place, d in enumerate([2, 1, 0, 0]):
        k_digit(pen, sx1, pen_rows[place], d, place, P['red'], W8)
    pen.rect(mx0 - 20, my - 10, mx1 + 10, my + 10, fill=darker(P['tan'], 0.6), radius=9)
    pen.rect(mx0 - 18, my - 8, mx1 + 8, my + 8, fill=P['tan'], radius=8)
    for xx in range(mx0 - 12, mx1, 14):
        pen.line([(xx, my - 7), (xx + 8, my + 7)], darker(P['tan'], 0.7), 2)
    for x, v, c in pdefs:
        pen.text(x, 1292, f'{v:,}', 26, bold=True, anchor='ma')
    pen.text(sx1, 1292, '12', 26, bold=True, fill=P['red'], anchor='ma')
    pen.text(tx + 24, 250, '4,726 = 3,705 + 1,021', 22, bold=True, fill=P['green'], anchor='lm')
    pen.text(mx1 + 10, my - 22, 'main cord', 20, bold=True, fill=GREY, anchor='rb')
    pen.text(2590, 1330, 'pendant cords', 20, bold=True, fill=GREY, anchor='ma')
    pen.text(sx1, 1330, 'subsidiary', 20, bold=True, fill=P['red'], anchor='ma')
    pen.text(tx - 24, 250, 'top cord', 20, bold=True, fill=GREY, anchor='rm')

    # ---- reading notes
    ax = 2960
    pen.text(ax, 228, 'HOW TO READ', 26, bold=True)
    notes = [
        'Pendants hang from the main cord; top cords rise and hold the sum of a group.',
        'Decimal places: units farthest from the main cord, then tens, hundreds, thousands.',
        'Colour = category; order on the main cord = which account.',
        'Example: green pendants 3,705 maize + 1,021 chuño sacks; green top cord 4,726.',
        "Cream pendant 48 households; red subsidiary 12 of them on mit'a turn.",
        '2035 rule: front (recto) knot = intake, back (verso) = allotment out.',
    ]
    yy = 270
    for n in notes:
        pen.rect(ax, yy + 9, ax + 8, yy + 17, fill=P['ochre'])
        yy = pen.wrap(ax + 20, yy, n, 21, 800, fill=INK, lh=1.28) + 5
    # ---- knot types
    ky = yy + 16
    pen.text(ax, ky, 'KNOT TYPES', 26, bold=True)
    kinds = [('single knot', 'one per unit in the tens, hundreds, thousands places'),
             ('long knot', '2 to 9 turns: the units place only'),
             ('figure-eight', 'the value 1 in the units place'),
             ('no knot', 'an empty place = zero')]
    for i, (t, d) in enumerate(kinds):
        kx = ax + 24 + i * 205
        cord(pen, kx, ky + 44, ky + 164, P['cream'], W8)
        if i == 0:
            for j in range(3):
                k_single(pen, kx, ky + 82 + j * 17, P['cream'], W8)
        elif i == 1:
            k_long(pen, kx, ky + 104, 5, P['cream'], W8)
        elif i == 2:
            k_eight(pen, kx, ky + 104, P['cream'], W8)
        pen.text(kx + 22, ky + 54, t, 20, bold=True, anchor='la')
        pen.wrap(kx + 22, ky + 82, d, 17, 160, fill=GREY, lh=1.22)
    # ---- colour key
    cy0 = ky + 186
    pen.text(ax, cy0, 'COLOUR KEY  ·  2035 ledger standard', 26, bold=True)
    for i, (c, t, note) in enumerate(COLOUR_KEY):
        col, row = i // 5, i % 5
        x = ax + col * 410
        y = cy0 + 42 + row * 64
        pen.rect(x, y, x + 42, y + 42, fill=P[c], outline=INK, width=2)
        pen.text(x + 54, y, c, 19, bold=True)
        pen.wrap(x + 54, y + 23, t, 16, 350, fill=GREY, lh=1.12)
    # ---- knot numerals
    ny = cy0 + 42 + 5 * 64 + 10
    pen.text(ax, ny, 'KNOT NUMERALS  ·  screens, signs, livery', 26, bold=True)
    pane_y = ny + 40
    ph = 164
    for d in range(10):
        nx = ax + 34 + d * 82
        pen.rect(nx - 34, pane_y, nx + 34, pane_y + ph, fill=SCREEN, radius=8)
        hh = numeral_height(d, 64)
        numeral(pen, nx, pane_y + (ph - hh) / 2, d, size=64)
        pen.text(nx, pane_y + ph + 8, str(d), 20, bold=True, anchor='ma')
    pen.wrap(ax, pane_y + ph + 40, 'Places stack top to bottom (e.g. 14 = one dot over a 4-turn knot). Knots grouped in fives on '
             'screens. Zero is an open ring so it never vanishes.', 17, 830, fill=GREY, lh=1.22)


def tile_frame(pen, x, y, w, h, title, note):
    pen.text(x, y, title, 26, bold=True)
    pen.wrap(x, y + h - 62, note, 18, w, fill=GREY, lh=1.25)


def app_wayfinding(pen, x, y, w, h):
    tile_frame(pen, x, y, w, h, '1  WAYFINDING PANEL (station concourse)',
               'Message bands read left to right: WHAT · WHERE · WHICH WAY · knot numeral. Chinese second line only at hubs, '
               'max 40% of the cell height, never alone (example only).')
    px, py, pw, ph = x, y + 40, w, h - 112
    pen.rect(px, py, px + pw, py + ph, fill=BRONZE, radius=6)
    pen.rect(px + 12, py + 12, px + pw - 12, py + ph - 12, fill=SCREEN)
    s = 58
    g = 7
    rows = [(['rail', 'navel', 'chevron'], 0, 2, '铁路 · 往中心 · 二号站台', 'rail → centre, platform 2'),
            (['cable', 'suyu_nw', 'chevron'], 90, 4, None, 'gondola → north-west quarter, straight on, 4 min'),
            (['door', 'chevron'], 180, None, None, 'exit ← left'),
            (['chakana', 'quad_dots', 'chevron'], 270, None, None, 'state storehouse (allotment point), level below')]
    yy = py + 26
    for keys, rot, num, zh, legend in rows:
        bw = band(pen, keys, px + 32, yy, s, gap=g, rotations={len(keys) - 1: rot} if rot else None)
        bh = s + 2 * g
        if num is not None:
            bx = px + 32 + bw + 12
            pen.rect(bx, yy, bx + 60, yy + bh, fill=(40, 42, 48), radius=4)
            nh = numeral_height(num, 56)
            numeral(pen, bx + 30, yy + (bh - nh) / 2, num, size=56)
        pen.wrap(px + 420, yy + 10, legend, 19, pw - 450, fill=(196, 190, 178), lh=1.2)
        yy += bh
        if zh:
            pen.text(px + 34, yy + 8, zh, 27, fill=(206, 200, 184), zh=True)
            yy += 40
        yy += 16


def app_phone(pen, x, y, w, h):
    tile_frame(pen, x, y, w, h, '2  FOLD-CLOTH SCREEN (home)',
               'The phone is a fold-cloth: stiff woven cloth, tocapu border, bronze toggle edge, cord tassel; never a '
               'rigid slab. Apps are tocapu cells; clock and counts are knot numerals; badge = a short red cord.')
    phw, phh = 250, h - 118
    px, py = x + 20, y + 42
    # woven cloth body: soft corners, a tocapu border woven into the selvage, a bronze toggle edge, a fold line
    cloth = (122, 52, 46)
    pen.rect(px - 10, py - 8, px + phw + 10, py + phh + 8, fill=cloth, radius=16)
    for yy in range(int(py - 4), int(py + phh + 6), 6):
        pen.rect(px - 8, yy, px + phw + 8, yy + 2, fill=(108, 44, 40))
    bkeys = ['diamond_red', 'quad_dots', 'steps', 'cross_x', 'kancha', 'peak', 'seed', 'rail']
    for i in range(int(phh // 40)):
        draw_motif(pen, bkeys[i % len(bkeys)], px - 6, py + 4 + i * 40, 30)
    pen.rect(px + phw + 2, py + 10, px + phw + 12, py + phh - 10, fill=BRONZE, radius=4)
    for yy in (py + 40, py + phh / 2, py + phh - 40):
        pen.circle(px + phw + 7, yy, 7, fill=(196, 160, 96), outline=INK, width=2)
    # cord tassel at the lower corner
    pen.line([(px + phw + 12, py + phh - 150), (px + phw + 34, py + phh - 110)], P['red'], 4)
    pen.circle(px + phw + 34, py + phh - 108, 6, fill=P['red'])
    for dx in (-6, -2, 2, 6):
        pen.line([(px + phw + 34, py + phh - 106), (px + phw + 34 + dx, py + phh - 66)], P['red'], 3)
    pen.rect(px + 30, py + 9, px + phw - 9, py + phh - 9, fill=SCREEN, radius=14)
    pen.line([(px + 30, py + phh / 2), (px + phw - 9, py + phh / 2)], (60, 64, 72), 2)
    numeral(pen, px + 44, py + 26, 14, size=26)
    numeral(pen, px + 74, py + 26, 5, size=26)
    pen.rect(px + phw - 62, py + 32, px + phw - 30, py + 46, outline=(200, 194, 178), width=2, radius=3)
    pen.rect(px + phw - 59, py + 35, px + phw - 42, py + 43, fill=P['green'])
    keys = ['khipu', 'quad_dots', 'rail', 'seed', 'steps', 'cross_x', 'kancha', 'peak', 'diamond_brown']
    cs = 54
    for i, k in enumerate(keys):
        cx = px + 32 + (i % 3) * 66
        cy = py + 104 + (i // 3) * 72
        pen.rect(cx - 4, cy - 4, cx + cs + 4, cy + cs + 4, fill=INK, radius=6)
        draw_motif(pen, k, cx, cy, cs)
    # badge on messages (tinkuy = index 5)
    bx, by = px + 32 + 2 * 66 + cs - 8, py + 104 + 72 - 12
    pen.rect(bx - 4, by, bx + 4, by + 34, fill=P['red'])
    pen.circle(bx, by + 14, 7, fill=P['cream'])
    pen.circle(bx, by + 14, 4, fill=P['red'])
    dy = py + phh - 70
    pen.rect(px + 32, dy, px + phw - 32, dy + 6, fill=P['tan'])
    for i, c in enumerate(['green', 'red', 'navy', 'ochre', 'cream']):
        xx = px + 56 + i * 34
        pen.rect(xx - 2, dy + 6, xx + 2, dy + 40 - i * 4, fill=P[c])
    sx = px + phw + 28
    notes = [('clock', 'knot numerals 14 and 5 = 14:05'),
             ('apps', 'record, storehouse, rail, clinic, school, messages, home, mountain, market'),
             ('badge', 'a short red cord on the messages cell'),
             ('dock', 'mini quipu: unread counts by category colour')]
    yy = py + 6
    for t, d in notes:
        pen.text(sx, yy, t, 18, bold=True)
        yy = pen.wrap(sx, yy + 24, d, 17, x + w - sx, fill=GREY, lh=1.22) + 12


def app_great_quipu(pen, x, y, w, h):
    tile_frame(pen, x, y, w, h, '3  THE GREAT QUIPU (AI ledger console)',
               'Pendants = accounts in category colours; top cords = live sums. Brown dashed cords = inside the mountain: '
               'NOT knotted, consent withheld. That gap is the state\'s central tension.')
    px, py, pw, ph = x, y + 40, w, h - 112
    pen.rect(px, py, px + pw, py + ph, fill=BRONZE, radius=6)
    pen.rect(px + 10, py + 10, px + pw - 10, py + ph - 10, fill=(10, 12, 16))
    # header band
    band(pen, ['khipu', 'chakana', 'peak', 'suyu_se', 'cross_x', 'quad_dots'], px + 22, py + 22, 34, gap=5)
    # main cord glow
    my = py + 126
    pen.rect(px + 24, my - 4, px + pw - 24, my + 4, fill=(190, 160, 110))
    import random
    rnd = random.Random(7)
    cats = ['green', 'green', 'green', 'cream', 'cream', 'ochre', 'ochre', 'red', 'navy', 'navy', 'tan', 'purple',
            'wine', 'wine', 'brown', 'brown', 'brown', 'brown', 'black']
    n = len(cats)
    sp = (pw - 70) / n
    for i, c in enumerate(cats):
        xx = px + 40 + i * sp
        col = P[c] if c != 'black' else (120, 120, 130)
        glow = tuple(min(255, int(v * 1.3 + 22)) for v in col)
        L = rnd.randint(int(ph * 0.42), int(ph * 0.66))
        if c == 'brown':
            for yy in range(int(my + 6), int(my + L), 16):
                pen.rect(xx - 2, yy, xx + 2, yy + 9, fill=(150, 112, 80))
            pen.rect(xx - 9, my + L * 0.45, xx + 9, my + L * 0.45 + 18, outline=(150, 112, 80), width=2)
        else:
            pen.rect(xx - 2, my + 4, xx + 2, my + L, fill=glow)
            for k in range(rnd.randint(2, 5)):
                ky = my + 30 + rnd.random() * (L - 50)
                pen.circle(xx, ky, 5, fill=(255, 244, 214))
    # top cords
    for i0, i1, c in [(0, 2, 'green'), (8, 9, 'navy'), (5, 6, 'ochre')]:
        xa = px + 40 + i0 * sp
        xb = px + 40 + i1 * sp
        xm = (xa + xb) / 2
        col = tuple(min(255, int(v * 1.3 + 22)) for v in P[c])
        pen.rect(xm - 2, my - 34, xm + 2, my - 4, fill=col)
        pen.circle(xm, my - 38, 6, fill=(255, 244, 214))
    # brown bracket label
    bi = cats.index('brown')
    xa = px + 40 + bi * sp - 12
    xb = px + 40 + (bi + 3) * sp + 12
    pen.rect(xa, py + ph - 52, xb, py + ph - 48, fill=(150, 112, 80))
    draw_cell(pen, 'peak', (xa + xb) / 2 - 30, py + ph - 42 - 2, 24, frame=2)
    draw_cell(pen, 'hourglass', (xa + xb) / 2 + 6, py + ph - 42 - 2, 24, frame=2)


def app_packaging(pen, x, y, w, h):
    tile_frame(pen, x, y, w, h, '4  PACKAGING (storehouse allotment)',
               'Band = contents and origin; weight as knot numeral; a real cord tag carries the storehouse record. '
               'Export packs add one small Chinese line.')
    bx, by, bw, bh = x + 40, y + 60, 230, h - 150
    # pouch
    pen.poly([(bx, by + 20), (bx + bw, by + 20), (bx + bw - 8, by + bh), (bx + 8, by + bh)], fill=(208, 186, 146))
    pen.rect(bx - 4, by, bx + bw + 4, by + 24, fill=(176, 150, 108))
    for xx in range(int(bx), int(bx + bw), 10):
        pen.rect(xx, by + 4, xx + 4, by + 20, fill=(150, 126, 90))
    band(pen, ['quad_dots', 'terrace', 'suyu_se'], bx + 20, by + 50, 54, gap=6)
    # weight 500
    nh = numeral_height(500, 40)
    pen.rect(bx + 20, by + 128, bx + 84, by + 128 + nh + 28, fill=(234, 224, 200), radius=6)
    numeral(pen, bx + 52, by + 142, 500, col=INK, size=40)
    # cord tag
    tx, ty = bx + bw - 10, by + 30
    pen.line([(tx, ty), (tx + 30, ty + 30)], P['tan'], 6)
    pen.rect(tx + 24, ty + 27, tx + 150, ty + 35, fill=P['tan'], radius=3)
    for i, (c, v) in enumerate([('green', 500), ('cream', 1), ('red', 12)]):
        xx = tx + 46 + i * 40
        cord(pen, xx, ty + 35, ty + 300, P[c], w=7)
        rows = [ty + 262, ty + 196, ty + 132, ty + 70]
        digits = [int(ch) for ch in str(v).rjust(4, '0')]
        for place in range(4):
            k_digit(pen, xx, rows[place], digits[3 - place], place, P[c], w=7, sp=13)
        pen.text(xx, ty + 312, f'{v}', 16, bold=True, fill=GREY, anchor='ma')
    # export box
    ex, ey = x + 420, y + 120
    pen.poly([(ex, ey + 30), (ex + 60, ey), (ex + 260, ey), (ex + 200, ey + 30)], fill=(196, 176, 140))
    pen.rect(ex, ey + 30, ex + 200, ey + 220, fill=(214, 196, 160))
    pen.poly([(ex + 200, ey + 30), (ex + 260, ey), (ex + 260, ey + 190), (ex + 200, ey + 220)], fill=(176, 156, 120))
    band(pen, ['quad_dots', 'terrace', 'suyu_se'], ex + 14, ey + 50, 48, gap=5)
    pen.text(ex + 16, ey + 124, '高原冻干土豆', 20, fill=INK, zh=True)
    pen.text(ex + 16, ey + 156, 'export only, small', 15, fill=GREY)


def app_livery(pen, x, y, w, h):
    tile_frame(pen, x, y, w, h, '5  TRANSIT LIVERY (Qosqo tram, side)',
               'Waist band: 8 different cells, no repeat, never a meander. Line = suyu cell + knot numeral at the nose. '
               'Wireless: battery and a flush ground strip, no pantograph or overhead wire.')
    tx, ty, tw_, th = x + 10, y + 110, w - 20, 170
    # roof: battery pods only (no pantograph, no wire)
    for bx_ in (tx + 140, tx + 360):
        pen.rect(bx_, ty - 16, bx_ + 120, ty + 2, fill=(70, 62, 50), radius=6)
    pen.poly([(tx + 40, ty), (tx + tw_ - 40, ty), (tx + tw_, ty + 50), (tx + tw_, ty + th), (tx, ty + th), (tx, ty + 50)],
             fill=BRONZE)
    # windows
    for i in range(6):
        wx = tx + 70 + i * 92
        pen.poly([(wx + 6, ty + 18), (wx + 66, ty + 18), (wx + 72, ty + 70), (wx, ty + 70)], fill=(40, 48, 58))
    # nose window
    pen.poly([(tx + tw_ - 62, ty + 18), (tx + tw_ - 30, ty + 18), (tx + tw_ - 4, ty + 60), (tx + tw_ - 62, ty + 60)],
             fill=(40, 48, 58))
    # waist band
    keys = ['chakana', 'nan', 'quad_dots', 'kancha', 'diamond_red', 'steps', 'channel', 'cross_x']
    band(pen, keys, tx + 70, ty + 86, 50, gap=6)
    # line id at nose: suyu + numeral
    pen.rect(tx + tw_ - 86, ty + 84, tx + tw_ - 8, ty + 150, fill=SCREEN)
    draw_motif(pen, 'suyu_nw', tx + tw_ - 82, ty + 92, 34)
    numeral(pen, tx + tw_ - 26, ty + 117 - numeral_height(3, 40) / 2, 3, size=40)
    pen.rect(tx, ty + th - 14, tx + tw_, ty + th - 6, fill=P['navy'])
    # bogies
    for bxx in (tx + 90, tx + tw_ - 150):
        pen.rect(bxx, ty + th, bxx + 80, ty + th + 18, fill=INK)
        pen.circle(bxx + 18, ty + th + 22, 12, fill=INK)
        pen.circle(bxx + 62, ty + th + 22, 12, fill=INK)
    pen.rect(tx - 10, ty + th + 34, tx + tw_ + 10, ty + th + 38, fill=GREY)
    pen.rect(tx + 60, ty + th + 30, tx + tw_ - 60, ty + th + 34, fill=BRONZE)  # flush ground contact strip
    # line colours = suyu colours
    ly = ty + th + 62
    for i, (k, c, n) in enumerate([('suyu_nw', 'navy', 1), ('suyu_ne', 'green', 2), ('suyu_se', 'red', 3), ('suyu_sw', 'ochre', 4)]):
        lx = tx + i * 176
        draw_cell(pen, k, lx + 3, ly + 3, 40, frame=3)
        pen.rect(lx + 52, ly + 18, lx + 120, ly + 30, fill=P[c])
        pen.rect(lx + 126, ly - 2, lx + 158, ly + 50, fill=SCREEN, radius=4)
        numeral(pen, lx + 142, ly + 24 - numeral_height(n, 34) / 2, n, size=34)


def build_board():
    img = Image.new('RGB', (W * S, H * S), BG)
    pen = Pen(img, S)
    # header
    pen.text(60, 52, 'TAWANTINSUYU 2035  ·  SCRIPT AND SIGNAGE: TOCAPU SIGNS AND THE QUIPU KEY', 52, bold=True)
    pen.text(3780, 66, 'Four Suns · Inca · code-drawn reference · v2 · 31 Oct 2026', 24, fill=GREY, anchor='ra')
    pen.text(3780, 98, 'renders stay text-free; exact signs only by code overlay', 24, fill=GREY, anchor='ra')
    draw_library(pen)
    draw_quipu(pen)
    # applications strip
    ay = 1486
    section_head(pen, 60, ay, 'IN USE  ·  how the signs appear in 2035', 3720)
    tw_, gap = 720, 30
    th = 2098 - (ay + 66)
    funcs = [app_wayfinding, app_phone, app_great_quipu, app_packaging, app_livery]
    for i, f in enumerate(funcs):
        f(pen, 60 + i * (tw_ + gap), ay + 66, tw_, th)
    # footer rules
    pen.rect(0, 2112, W, H, fill=INK)
    pen.text(60, 2136, 'RULES:  ornament bands 6-8 cells, all different  ·  message bands 1-4 cells, left to right  ·  '
                       'black-and-white checkerboard = honour dress only  ·  no Latin letters or Arabic digits in-world  ·  '
                       'Chinese line smaller, never alone  ·  never a Greek-key meander', 22, fill=P['cream'], anchor='lm')
    out = img.resize((W, H), Image.LANCZOS)
    out.save(OUT_BOARD, optimize=True)
    return out


# ---------------------------------------------------------------- glyph PNGs
# T05 label normalised to QULLASUYU (31 Oct, quarter-name ruling); file name kept for the boards that load it
LEGACY_FN = {'T05': 'T05_qollasuyu.png'}


def save_glyphs():
    os.makedirs(OUT_GLYPHS, exist_ok=True)
    files = {}
    G, SS = 512, 4
    for sg in SIGNS:
        img = Image.new('RGBA', (G * SS, G * SS), (0, 0, 0, 0))
        pen = Pen(img, SS)
        m = 16
        f = 22
        pen.rect(m, m, G - m, G - m, fill=INK + (255,))
        draw_motif(pen, sg[1], m + f, m + f, G - 2 * (m + f))
        fn = f'{sg[0]}_{sg[2].lower().replace(" ", "_").replace("ñ", "n")}.png'
        fn = LEGACY_FN.get(sg[0], fn)  # keep file names other boards already reference
        img.resize((G, G), Image.LANCZOS).save(os.path.join(OUT_GLYPHS, fn))
        files[sg[0]] = 'canon/inca/glyphs/' + fn
    # knot numerals 0-9 (units form) and upper-place forms 1-9, cream on transparent and ink on transparent
    for variant, col in (('light', P['cream']), ('dark', INK)):
        for d in range(10):
            img = Image.new('RGBA', (128 * SS, 256 * SS), (0, 0, 0, 0))
            pen = Pen(img, SS)
            size = 90
            hh = numeral_height(d, size)
            numeral(pen, 64, (256 - hh) / 2, d, col=col, size=size)
            fn = f'knot_numeral_{d}_{variant}.png'
            img.resize((128, 256), Image.LANCZOS).save(os.path.join(OUT_GLYPHS, fn))
            files[f'N{d}_{variant}'] = 'canon/inca/glyphs/' + fn
        for d in range(1, 10):
            img = Image.new('RGBA', (128 * SS, 256 * SS), (0, 0, 0, 0))
            pen = Pen(img, SS)
            size = 90
            # upper-place form (tens and above): dots grouped in fives, same metrics as numeral()
            hh = size * (0.08 + d * 0.21 + (0.1 if d > 5 else 0))
            y0 = (256 - hh) / 2
            cc = tuple(int(v * 0.55) for v in col)
            pen.rect(64 - size * 0.035, y0 - size * 0.12, 64 + size * 0.035, y0 + hh + size * 0.12, fill=cc)
            for t in range(d):
                ty = y0 + size * 0.04 + t * size * 0.21 + (size * 0.1 if t >= 5 else 0) + size * 0.105
                pen.circle(64, ty, size * 0.085, fill=col)
            fn = f'knot_place_{d}_{variant}.png'
            img.resize((128, 256), Image.LANCZOS).save(os.path.join(OUT_GLYPHS, fn))
            files[f'P{d}_{variant}'] = 'canon/inca/glyphs/' + fn
    # knot types on a cream cord
    for name in ('single', 'long5', 'figure_eight'):
        img = Image.new('RGBA', (128 * SS, 256 * SS), (0, 0, 0, 0))
        pen = Pen(img, SS)
        cord(pen, 64, 20, 236, P['cream'], w=14)
        if name == 'single':
            k_single(pen, 64, 128, P['cream'], w=14)
        elif name == 'long5':
            k_long(pen, 64, 128, 5, P['cream'], w=14)
        else:
            k_eight(pen, 64, 128, P['cream'], w=14)
        fn = f'knot_{name}.png'
        img.resize((128, 256), Image.LANCZOS).save(os.path.join(OUT_GLYPHS, fn))
        files['K_' + name] = 'canon/inca/glyphs/' + fn
    return files


# ---------------------------------------------------------------- spec
def write_spec(files):
    signs = []
    for sg in SIGNS:
        sid, key, qu, en, grp, src, cols, cons, use = sg
        signs.append({'id': sid, 'name': qu, 'meaning': en, 'group': f'{grp} {GROUPS[grp]}', 'motif_key': key,
                      'source': src, 'construction': cons, 'colours': {c: HEX[c] for c in cols}, 'usage': use,
                      'rotatable': sid == 'T12', 'glyph': files[sid]})
    spec = {
        'world': 'inca', 'version': 1, 'date': '2026-10-25', 'board': 'canon/inca/script_board.png',
        'built_by': 'scripts/script_boards/inca.py',
        'status_of_writing': ('Tawantinsuyu writes with two systems that both descend from real Inca practice: tocapu squares '
                              'are ideograms (one square = one word or concept, a closed official set, not an alphabet) and the '
                              'quipu is the number and ledger system (decimal knots, colour categories). Spoken Runa Simi is '
                              'not spelled out phonetically on public signs; prose lives on quipu records and in speech. '
                              'There are no Latin letters and no Arabic digits in-world.'),
        'panel_notes': {
            'historian': ('Grounded in: Locke 1912 (decimal knot code), Ascher and Ascher 1981 (colour, top cords as sums), '
                          'Urton 2003 (binary features: ply, recto/verso attachment), Urton and Brezine 2005 (Puruchuco '
                          'hierarchical sums), Hyland 2017 (Collata narrative khipus), Garcilaso 1609 (yellow = gold, red = '
                          'soldiers). Tocapu: Dumbarton Oaks royal unku, about 300 cells nearly all different; meaning debated '
                          '(identity, place, office); no proven phonetic reading, so an ideogram set is the defensible '
                          'evolution, an alphabet is not. Twelve signs reuse ornament_ref cells; twelve are 2035 coinages in '
                          'the same woven grammar (stepped edges, flat palette colours, a 12x12 module).'),
            'graphic_wayfinding': ('Every sign differs by silhouette, not only colour (MIKHUY and UNU are mirrored for that '
                                   'reason); four-quarter suyu cells double as line colours; PURIY is the only rotating sign; '
                                   'numerals are knot numerals with zero drawn as an open ring on screens so it never vanishes.'),
            'futurist': ('Five centuries of an unconquered state make the quipu the native data structure: the Great Quipu stores '
                         'accounts as pendant trees with live top-cord sums; consent is visible as cords left unknotted.'),
            'fashion_production': ('Dress and livery use ornament bands (6-8 cells, all different, any order); message bands '
                                   '(1-4 cells) appear only on signs, screens and packs. Renders cannot spell: prompts ask for '
                                   'separate tocapu squares and plain glowing panels; exact signs are composited in code.'),
        },
        'grammar': {
            'ornament_band': 'Dress, livery, architecture: 6 to 8 cells in a black frame, every cell a different motif, no repeats, never a continuous meander or spiral.',
            'message_band': 'Signs, screens, packs: 1 to 4 sign cells read left to right as WHAT, WHERE, WHICH WAY, then an optional knot numeral (count, platform, minutes, weight).',
            'compounds': ['T01 + any service = state-run version (e.g. T01 T13 state storehouse)', 'T11 + T12 = exit (door, then go)',
                          'T22 + T24 = protected mountain, no entry', 'T08 + suyu cell + numeral = rail line and platform'],
            'checkerboard': 'The full black-and-white checkerboard stays on honour and military dress; it is never a sign. T23 is its 3x3 miniature.',
            'cell_frame': 'Black frame about 1/14 of the cell; black gaps between cells about 1/9 of the cell (as ornament_ref).',
        },
        'signs': signs,
        'quipu': {
            'structure': {'main_cord': 'the record spine, light tan', 'pendant_cords': 'hang down, one account each',
                          'top_cords': 'rise up; value = sum of a group of pendants', 'subsidiary_cords': 'tied to a pendant; a qualifier or sub-count'},
            'place_values': 'Decimal. Units farthest from the main cord, then tens, hundreds, thousands toward it (top cords read upward).',
            'knots': {'single': 'one per unit in tens, hundreds, thousands places', 'long': '2 to 9 turns, units place only',
                      'figure_eight': 'value 1 in the units place', 'none': 'empty place = zero'},
            'attachment_2035': 'recto (front) attachment = intake/credit; verso (back) = allotment/debit (extension of Urton\'s observed binary).',
            'colour_key': [{'colour': c, 'hex': HEX[c], 'category': t, 'note': n} for c, t, n in COLOUR_KEY],
            'worked_example': {'pendant_1': {'colour': 'green', 'value': 3705, 'knots': '3 single (thousands), 7 single (hundreds), none (tens), long knot of 5 turns (units)', 'reads': 'maize sacks'},
                               'pendant_2': {'colour': 'green', 'value': 1021, 'knots': '1 single, none, 2 single, figure-eight', 'reads': 'chuño sacks'},
                               'top_cord': {'colour': 'green', 'value': 4726, 'knots': '4 single, 7 single, 2 single, long knot of 6', 'reads': 'sum of the green pendants'},
                               'pendant_3': {'colour': 'cream', 'value': 48, 'reads': 'households'},
                               'subsidiary': {'colour': 'red', 'value': 12, 'reads': "of the 48 households, 12 on mit'a turn"}},
        },
        'knot_numerals': {'use': 'Screens, signs, livery, packaging: the only numerals in-world.',
                          'construction': 'A short vertical cord; places stacked top (highest) to bottom (units). Upper places: dots (single knots). Units: figure-eight for 1, capsule with 2-9 turn marks for 2-9. On screens zero is drawn as an open ring.',
                          'clock': 'hours and minutes as two numerals side by side (14 and 5 = 14:05).',
                          'glyphs': {k: v for k, v in files.items() if k[0] in 'NPK'}},
        'applications': {
            'wayfinding': 'Matte bronze frame, black glass face; one message band per row; knot numeral in its own dark box to the right; Chinese line only at transit hubs, ports, borders and hospitals.',
            'device_screen': 'Home screen of tocapu app cells (black-framed squares); clock and counts as knot numerals; notification = a short red cord; dock = mini quipu of unread counts by colour.',
            'great_quipu': 'Dark console: glowing main cord across the top, pendants in category colours with bright knot nodes, top cords with live sums, header ornament band. Brown cords for the inside of the mountain are dashed and unknotted (consent withheld).',
            'packaging': 'Kraft or cream pack with a message band (contents, origin quarter), weight as a knot numeral and a real cord tag (the storehouse record). Export packs add one small Chinese line.',
            'livery': 'Matte dark bronze body; waist ornament band of 8 different cells; line identity at the nose = suyu cell + knot numeral; sill stripe in the suyu colour.',
        },
        'second_language': {'language': 'Chinese (Silver Route partner)', 'rule': 'Smaller (max 40% of the cell height), always under a tocapu band, never alone; only at transit hubs, ports, borders, hospitals and on export packs.',
                            'examples': {'铁路 · 往中心 · 二号站台': 'rail, to the centre, platform 2', '高原冻干土豆': 'highland freeze-dried potato (export pack)'},
                            'in_renders': 'Never. Krea renders stay text-free; this line exists only on this board and in code overlays.'},
        'caption_rules': [
            'Bible captions stay out-of-world: English, scripts/caption.py style (DejaVu Sans Bold, dark rounded box, bottom-left).',
            'A caption naming a sign concept may lead with that glyph PNG at caption height (e.g. the T13 cell before STOREHOUSE).',
            'In-world signage added in code: composite glyph PNGs onto plain glowing panels in the render with a perspective warp; message bands of 1-4 cells; numbers only as knot numerals.',
            'Never composite signs onto clothing, faces or moving crowds; dress bands stay as rendered ornament.',
            'Never add Latin letters or Arabic digits to an in-world surface; never show the Chinese line without its tocapu band.',
        ],
        'render_rules': {
            'prompt_sentence': 'Signs are plain glowing panels or black-framed bands of separate square tocapu cells, each cell a different flat geometric motif in red, wine, ochre, cream, navy, green, purple and brown; numbers appear only as short knotted cords; no letters, digits or characters.',
            'reference': 'This board may be attached as an extra reference image for sign-heavy panels (stations, Great Quipu, devices); the wardrobe sheet and ornament sheet stay references 1 and 2.',
        },
    }
    with open(OUT_SPEC, 'w', encoding='utf-8') as fh:
        json.dump(spec, fh, ensure_ascii=False, indent=1)


if __name__ == '__main__':
    files = save_glyphs()
    write_spec(files)
    build_board()
    print('board', OUT_BOARD)
    print('spec', OUT_SPEC)
    print('glyphs', len(os.listdir(OUT_GLYPHS)), OUT_GLYPHS)
