"""Mexica (Cemanahuac) 2035 sign inventory: every glyph as a code-drawn function in a 0..100 box.

Codex conventions: profile heads face LEFT (reading direction of a sign block is left-to-right,
top-to-bottom), flat pigment fills, one ink contour. Palette from canon/mexica/ornament_ref.png plus
the codex pigments ochre, jade, brown, stone (glyph figures only) and cochineal purple (transit only).
"""
import math
from glyphkit import bz, qz, arcpts, spiral, tube, rot, tr

RED = (139, 46, 34)
TURQ = (38, 160, 150)
CREAM = (239, 229, 207)
INK = (27, 26, 24)
GREY = (216, 216, 212)
OCHRE = (205, 150, 52)
JADE = (70, 125, 80)
BROWN = (122, 78, 44)
STONE = (178, 152, 120)
PURPLE = (112, 48, 92)
FIG = (28, 27, 25)        # pictogram figure black (stays figure in mono)
PAPER = (239, 229, 206)   # pictogram paper cream (knock-out in mono)
LIGHT = (PAPER,)

GLYPHS = {}
ORDER = []


def glyph(gid, family, name, meaning, construction, usage='', nahuatl='', colours=None):
    def deco(fn):
        GLYPHS[gid] = dict(id=gid, family=family, name=name, nahuatl=nahuatl, meaning=meaning,
                           construction=construction, usage=usage, colours=colours or [], fn=fn)
        ORDER.append(gid)
        return fn
    return deco


# ----------------------------------------------------------------- shared parts
def eye(p, x, y, r=5.5, look=-1):
    p.ell(x, y, r * 1.25, r, CREAM)
    p.dot(x + look * r * 0.35, y, r * 0.5, INK)


def footprint(p, x, y, s=1.0, ang=0, fill=INK, mirror=False):
    """One codex footprint, toes up, centred at x,y; s = 1 => ~30 units tall. mirror=True gives the other foot."""
    m = -1 if mirror else 1
    o = bz((0, 13), (5, 13), (5, 4), (4.5, 0), 10) + bz((4.5, 0), (4, -4), (6.5, -5), (6, -9), 8)[1:] \
        + bz((6, -9), (4, -12.5), (-3, -12.5), (-5, -9), 10)[1:] + bz((-5, -9), (-6.5, -5), (-2, -1), (-2.5, 4), 10)[1:] \
        + bz((-2.5, 4), (-3, 10), (-3.5, 13), (0, 13), 8)[1:]
    pts = rot([(x + m * px * s, y + py * s) for px, py in o], x, y, ang)
    p.poly(pts, fill, ol=False)
    for (tx, ty, r) in [(-3.6, -15.4, 2.2), (-0.2, -16.2, 1.7), (2.6, -15.6, 1.5), (4.9, -14.3, 1.3), (6.6, -12.4, 1.1)]:
        cx, cy = rot([(x + m * tx * s, y + ty * s)], x, y, ang)[0]
        p.dot(cx, cy, r * s, fill)


def tepetl_shape(x0=12, x1=88, top=20, base=86):
    """Codex hill (tepetl): bell-shaped mound whose foot curls outward."""
    cx = (x0 + x1) / 2
    left = bz((x0, base), (x0 + 4, base - 30), (cx - 26, top), (cx, top), 30)
    right = bz((cx, top), (cx + 26, top), (x1 - 4, base - 30), (x1, base), 30)
    return left + right[1:]


def stone(p, x0, y0, x1, y1, fill=STONE):
    w, h = x1 - x0, y1 - y0
    pts = bz((x0, y1), (x0 - w * 0.08, y0 + h * 0.2), (x0 + w * 0.25, y0 - h * 0.1), (x0 + w * 0.5, y0 + h * 0.08), 16)
    pts += bz((x0 + w * 0.5, y0 + h * 0.08), (x0 + w * 0.75, y0 - h * 0.12), (x1 + w * 0.08, y0 + h * 0.2), (x1, y1), 16)[1:]
    p.poly(pts, fill)
    # codex stone markings: two small curls and a band
    p.stroke(spiral(x0 + w * 0.3, y0 + h * 0.48, h * 0.2, h * 0.02, 200, -0.9), 1.6, role='detail')
    p.stroke(spiral(x0 + w * 0.68, y0 + h * 0.5, h * 0.2, h * 0.02, 200, -0.9), 1.6, role='detail')
    p.stroke([(x0 + w * 0.08, y1 - h * 0.18), (x1 - w * 0.08, y1 - h * 0.18)], 1.6, role='detail')


def water_band(p, x0, x1, y, h=10):
    pts = []
    n = 6
    for i in range(n * 8 + 1):
        t = i / (n * 8)
        pts.append((x0 + (x1 - x0) * t, y + math.sin(t * n * math.pi * 2) * 1.2))
    poly = [(px, py - h / 2) for px, py in pts] + [(px, py + h / 2) for px, py in pts[::-1]]
    p.poly(poly, TURQ)
    for i in range(4):
        cx = x0 + (x1 - x0) * (i + 0.5) / 4
        p.circ(cx, y, h * 0.22, CREAM, w=1.4)


def nopal(p, cx, base, s=1.0):
    pads = [(0, -12, 9, 13, 0), (-13, -30, 8, 11, -25), (12, -32, 8, 11, 25), (0, -44, 7.5, 10, 0), (-20, -48, 6, 8, -35), (19, -50, 6, 8, 35)]
    for dx, dy, rx, ry, a in pads:
        pts = rot(arcpts(cx + dx * s, base + dy * s, rx * s, ry * s, 0, 360, 40), cx + dx * s, base + dy * s, a)
        p.poly(pts, JADE)
        # spines dots
        p.dot(cx + dx * s - 2 * s, base + dy * s - 1 * s, 0.9 * s, INK)
        p.dot(cx + dx * s + 2.4 * s, base + dy * s + 2 * s, 0.9 * s, INK)
    for dx, dy in [(-24, -56), (-8, -56), (8, -56), (25, -58), (-26, -38), (26, -40)]:
        p.ell(cx + dx * s, base + dy * s, 3.0 * s, 3.8 * s, RED, w=1.6)


def flower(p, cx, cy, s=1.0, stem=True):
    if stem:
        p.stroke([(cx, cy + 6 * s), (cx, cy + 26 * s)], 3.0 * s, JADE, role='stroke')
        p.poly([(cx, cy + 18 * s), (cx - 10 * s, cy + 12 * s), (cx - 4 * s, cy + 20 * s)], JADE, w=1.4)
    cup = bz((cx - 13 * s, cy - 6 * s), (cx - 12 * s, cy + 10 * s), (cx + 12 * s, cy + 10 * s), (cx + 13 * s, cy - 6 * s), 20)
    p.poly(cup, RED)
    for dx in (-8, 0, 8):
        p.poly(arcpts(cx + dx * s, cy - 8 * s, 4.5 * s, 6.5 * s, 0, 360, 24), RED, w=1.6)
    for dx in (-5, 0, 5):
        p.dot(cx + dx * s, cy - 16 * s, 1.8 * s, OCHRE)
    p.stroke([(cx - 11 * s, cy + 1 * s), (cx + 11 * s, cy + 1 * s)], 1.4 * s, role='detail')


def reed_bundle(p, cx, top, bottom, s=1.0):
    for dx in (-8, 0, 8):
        x = cx + dx * s
        p.rect(x - 3 * s, top + 14 * s, x + 3 * s, bottom, OCHRE, w=1.8)
        for yy in (top + 26 * s, top + 40 * s, top + 54 * s):
            if yy < bottom - 3:
                p.stroke([(x - 3 * s, yy), (x + 3 * s, yy)], 1.4, role='detail')
        # feather tuft
        p.poly([(x - 3 * s, top + 15 * s), (x - 6 * s, top + 2 * s), (x, top + 8 * s), (x + 6 * s, top + 1 * s), (x + 3 * s, top + 15 * s)], JADE, w=1.6)
    p.rect(cx - 13 * s, top + 30 * s, cx + 13 * s, top + 36 * s, RED, w=1.8)


# ================================================================= 1. DAY SIGNS (tonalpohualli)
DAY = 'day sign'
U_DAY = ('Calendar days, birthdays and names; line names on the transit network; device date display. '
         'Always paired with a dot count 1-13 when it is a date.')


@glyph('day01_cipactli', DAY, 'Crocodile', 'Day 1; earth-monster, beginnings', 'Upper jaw only (codex convention), jade head, red gum, cream teeth, ochre scutes.', U_DAY, 'Cipactli', ['jade', 'red', 'cream', 'ochre'])
def g_cipactli(p):
    head = [(90, 34)] + bz((90, 34), (70, 22), (36, 26), (8, 40), 20) + [(8, 52), (40, 52), (66, 50), (82, 60), (92, 70)]
    p.poly([(x, y) for x, y in head], JADE)
    p.poly([(8, 52), (40, 52), (66, 50), (82, 60), (80, 66), (60, 59), (36, 60), (12, 60)], RED)
    for i, x in enumerate(range(14, 66, 9)):
        p.poly([(x, 55), (x + 6, 55), (x + 3, 66)], CREAM, w=1.6)
    for x in (34, 47, 60):
        p.poly([(x - 5, 31 - (x - 34) * -0.05), (x, 20), (x + 5, 30)], OCHRE, w=1.6)
    eye(p, 72, 38, 5.5)
    p.stroke(qz((64, 30), (72, 24), (82, 30)), 2.6, RED)
    p.dot(13, 44, 1.6, INK)


@glyph('day02_ehecatl', DAY, 'Wind', 'Day 2; Ehecatl, the wind', 'Profile head with the red buccal (duck-bill) wind mask, black hair cap, turquoise ear spool.', U_DAY, 'Ehecatl', ['ochre', 'red', 'black', 'turquoise'])
def g_ehecatl(p):
    p.circ(60, 52, 26, OCHRE)
    p.poly(arcpts(60, 52, 26, 26, 180, 360, 30) + [(86, 40), (34, 40)], INK, ol=False)
    p.poly(bz((44, 42), (30, 40), (14, 44), (6, 54), 14) + bz((6, 54), (16, 62), (32, 70), (46, 66), 14), RED)
    p.stroke(qz((10, 55), (26, 56), (40, 56)), 1.6, role='detail')
    eye(p, 54, 50, 5)
    p.circ(72, 60, 7, TURQ)
    p.dot(72, 60, 2.5, CREAM)
    # breath curl
    p.stroke(spiral(16, 30, 9, 1.5, 90, 1.1), 2.6, INK)


@glyph('day03_calli', DAY, 'House', 'Day 3; house; also the -cal phonetic sign', 'Stepped platform, cream walls, dark doorway, red roof band with three discs.', U_DAY + ' Also wayfinding base for "building / exit".', 'Calli', ['cream', 'black', 'red'])
def g_calli(p):
    p.rect(12, 76, 88, 88, CREAM)
    p.rect(22, 44, 78, 76, CREAM)
    p.rect(40, 56, 60, 76, INK)
    p.poly([(14, 26), (86, 26), (80, 44), (20, 44)], RED)
    for x in (32, 50, 68):
        p.circ(x, 35, 4.2, CREAM, w=1.8)
    p.rect(10, 18, 90, 26, TURQ)


@glyph('day04_cuetzpalin', DAY, 'Lizard', 'Day 4; lizard', 'Lizard seen from above, head left, curled tail, four bent legs, dark back spots.', U_DAY, 'Cuetzpalin', ['jade', 'black'])
def g_cuetzpalin(p):
    for (a, b, c) in [((40, 46), (32, 32), (24, 30)), ((40, 56), (32, 70), (24, 72)), ((62, 46), (70, 32), (78, 28)), ((62, 56), (70, 70), (78, 74))]:
        p.stroke([a, b, c], 3.4, INK)
    tail = bz((70, 52), (86, 52), (96, 40), (88, 30), 20)
    p.poly(tube(tail, 9, 1.5), JADE)
    p.ell(51, 51, 22, 9.5, JADE)
    p.ell(24, 51, 11, 7.5, JADE)
    for x in (42, 51, 60):
        p.dot(x, 51, 2.2, INK)
    p.dot(20, 47, 1.7, INK)
    p.dot(20, 55, 1.7, INK)


@glyph('day05_coatl', DAY, 'Serpent', 'Day 5; serpent', 'S-coiled ochre body with cream belly bars, head left, red forked tongue.', U_DAY, 'Coatl', ['ochre', 'cream', 'red'])
def g_coatl(p):
    c = bz((26, 30), (70, 26), (78, 52), (46, 56), 20) + bz((46, 56), (14, 60), (30, 88), (84, 80), 20)[1:]
    p.poly(tube(c, 13, 3), OCHRE)
    for i in range(3, len(c) - 4, 4):
        (x0, y0), (x1, y1) = c[i - 1], c[i + 1]
        dx, dy = x1 - x0, y1 - y0
        m = math.hypot(dx, dy) or 1
        nx, ny = -dy / m, dx / m
        w = (13 + (3 - 13) * i / len(c)) / 2 * 0.85
        p.stroke([(c[i][0] + nx * w, c[i][1] + ny * w), (c[i][0] - nx * w, c[i][1] - ny * w)], 1.4, role='detail')
    p.stroke([(14, 33), (4, 33), (0, 28)], 1.8, RED)
    p.stroke([(4, 33), (0, 37)], 1.8, RED)
    p.ell(22, 30, 11, 8.5, OCHRE)
    p.stroke([(11, 33), (22, 33)], 1.6, role='detail')
    eye(p, 23, 26, 3.4)


@glyph('day06_miquiztli', DAY, 'Death', 'Day 6; death', 'Skull in profile: cream cranium, dark eye socket, nasal notch, upper teeth.', U_DAY, 'Miquiztli', ['cream', 'black'])
def g_miquiztli(p):
    sk = arcpts(56, 42, 28, 28, 150, 400, 40) + [(70, 66), (58, 72), (30, 72), (24, 58)]
    p.poly(sk, CREAM)
    p.circ(42, 42, 9, INK, ol=False)
    p.dot(40, 42, 2.6, CREAM)
    p.poly([(24, 52), (31, 50), (30, 58)], INK, ol=False)
    for x in range(30, 58, 6):
        p.rect(x, 62, x + 5, 74, CREAM, w=1.6)
    p.stroke(spiral(70, 40, 8, 1, 0, -1.0), 1.8, role='detail')


@glyph('day07_mazatl', DAY, 'Deer', 'Day 7; deer', 'Ochre deer head, branching antler, leaf ear, black muzzle.', U_DAY, 'Mazatl', ['ochre', 'cream', 'black'])
def g_mazatl(p):
    head = bz((12, 62), (20, 44), (40, 36), (58, 36), 16) + bz((58, 36), (76, 38), (80, 60), (72, 76), 16)[1:] + bz((72, 76), (56, 80), (26, 74), (12, 66), 16)[1:]
    p.stroke([(52, 38), (46, 22), (38, 6)], 3.0, BROWN)
    p.stroke([(46, 22), (58, 12)], 3.0, BROWN)
    p.stroke([(42, 14), (30, 10)], 3.0, BROWN)
    p.poly(rot(arcpts(74, 28, 6, 14, 0, 360, 30), 74, 28, 30), OCHRE)
    p.poly(head, OCHRE)
    p.ell(14, 64, 4, 3.4, INK, ol=False)
    eye(p, 50, 50, 4.4)
    p.stroke(qz((18, 70), (30, 72), (40, 70)), 1.6, role='detail')


@glyph('day08_tochtli', DAY, 'Rabbit', 'Day 8; rabbit; also a year bearer', 'Cream rabbit head, two long ears with red inner ear, whiskers.', U_DAY, 'Tochtli', ['cream', 'red'])
def g_tochtli(p):
    for cx, a in ((56, -8), (72, 14)):
        p.poly(rot(arcpts(cx, 26, 7.5, 21, 0, 360, 30), cx, 40, a), CREAM)
        p.poly(rot(arcpts(cx, 28, 3.2, 14, 0, 360, 30), cx, 40, a), RED, ol=False)
    p.ell(56, 62, 26, 20, CREAM)
    p.ell(30, 68, 10, 9, CREAM)
    p.dot(22, 64, 2.6, INK)
    eye(p, 48, 56, 4.6)
    for dy in (-3, 2):
        p.stroke([(24, 70 + dy), (8, 70 + dy * 2.2)], 1.3, role='stroke')
    p.dot(66, 70, 1.6, BROWN)
    p.dot(72, 62, 1.6, BROWN)


@glyph('day09_atl', DAY, 'Water', 'Day 9; water; also the a- phonetic sign', 'Turquoise stream band with wave lines and chalchihuitl beads, splitting into two curls with cream drops.', U_DAY, 'Atl', ['turquoise', 'cream'])
def g_atl(p):
    body = [(36, 8), (64, 8), (64, 52)] + bz((64, 52), (64, 66), (82, 66), (86, 76), 14) + bz((86, 76), (90, 88), (74, 92), (70, 82), 10)[1:] \
        + bz((70, 82), (62, 72), (52, 70), (50, 70), 10)[1:] + bz((50, 70), (48, 70), (38, 72), (30, 82), 10)[1:] \
        + bz((30, 82), (26, 92), (10, 88), (14, 76), 10)[1:] + bz((14, 76), (18, 66), (36, 66), (36, 52), 14)[1:]
    p.poly(body, TURQ)
    for y in (20, 34):
        p.stroke([(38 + i * 2.6, y + math.sin(i) * 2) for i in range(10)], 1.5, role='detail')
    for (x, y) in ((50, 27), (50, 44), (50, 58)):
        p.circ(x, y, 4, CREAM, w=1.6)
    for (x, y) in ((78, 80), (22, 80)):
        p.circ(x, y, 4.5, CREAM, w=1.6)


@glyph('day10_itzcuintli', DAY, 'Dog', 'Day 10; dog', 'Ochre dog head, black upright ear, open mouth with teeth, spot.', U_DAY, 'Itzcuintli', ['ochre', 'black', 'red', 'cream'])
def g_itzcuintli(p):
    p.poly([(56, 34), (66, 6), (78, 34)], FIG)
    head = bz((10, 52), (24, 36), (48, 30), (66, 32), 16) + bz((66, 32), (86, 36), (88, 64), (76, 76), 16)[1:] + [(48, 76), (34, 66), (12, 66)]
    p.poly(head, OCHRE)
    p.poly([(12, 60), (34, 62), (44, 72), (24, 72)], RED)
    for x in (16, 23, 30):
        p.poly([(x, 60), (x + 4, 60), (x + 2, 65)], CREAM, w=1.2)
    p.ell(11, 53, 3.8, 3.2, INK, ol=False)
    eye(p, 46, 46, 4.4)
    p.circ(68, 58, 6, BROWN, ol=False)


@glyph('day11_ozomatli', DAY, 'Monkey', 'Day 11; monkey', 'Brown round head, cream face mask round the eye and muzzle, curled black forelock, ear spool.', U_DAY, 'Ozomatli', ['brown', 'cream', 'black', 'turquoise'])
def g_ozomatli(p):
    p.circ(58, 54, 26, BROWN)
    p.poly(arcpts(44, 52, 14, 12, 0, 360, 30), CREAM)
    p.poly(bz((34, 58), (20, 56), (14, 68), (22, 74), 12) + bz((22, 74), (32, 80), (44, 72), (44, 62), 12)[1:], CREAM)
    eye(p, 42, 50, 4.4)
    p.stroke(qz((18, 70), (26, 72), (34, 70)), 1.5, role='detail')
    p.circ(80, 54, 7, BROWN)
    p.circ(80, 54, 3.5, TURQ, w=1.4)
    p.stroke(spiral(50, 22, 12, 1.5, 180, 1.2), 4.0, INK)


@glyph('day12_malinalli', DAY, 'Grass', 'Day 12; twisted grass', 'Two-strand twisted grass rope (jade and ochre) fanning into three blades.', U_DAY, 'Malinalli', ['jade', 'ochre'])
def g_malinalli(p):
    for i in range(6):
        y0 = 88 - i * 10
        col = JADE if i % 2 == 0 else OCHRE
        p.poly([(40, y0), (60, y0 - 4), (60, y0 - 12), (40, y0 - 8)], col, w=1.8)
    for (tip, c1) in (((14, 10), (30, 26)), ((50, 2), (50, 20)), ((86, 10), (70, 26))):
        blade = bz((50, 34), c1, c1, tip, 16)
        p.poly(tube(blade, 9, 1.5), JADE)
    p.stroke(spiral(66, 84, 10, 1.5, 0, 1.0), 2.6, INK)


@glyph('day13_acatl', DAY, 'Reed', 'Day 13; reed; year bearer of 2035 (10 Acatl) and of the New Fire year 2027 (2 Acatl)', 'Three ochre reed shafts with nodes, red binding, jade feather tufts.', U_DAY, 'Acatl', ['ochre', 'red', 'jade'])
def g_acatl(p):
    reed_bundle(p, 50, 6, 92, 1.25)


@glyph('day14_ocelotl', DAY, 'Jaguar', 'Day 14; jaguar', 'Ochre jaguar head with black rosettes, round ear, fang.', U_DAY, 'Ocelotl', ['ochre', 'black', 'cream', 'red'])
def g_ocelotl(p):
    p.circ(68, 30, 9, OCHRE)
    p.circ(68, 30, 4, INK, ol=False)
    head = bz((12, 54), (20, 34), (44, 28), (64, 32), 16) + bz((64, 32), (88, 38), (90, 70), (74, 80), 16)[1:] + [(40, 80), (14, 70)]
    p.poly(head, OCHRE)
    p.poly([(14, 64), (40, 66), (40, 74), (16, 72)], RED)
    p.poly([(22, 64), (27, 64), (24.5, 74)], CREAM, w=1.3)
    p.ell(13, 56, 4, 3.4, INK, ol=False)
    eye(p, 40, 46, 4.4)
    for (x, y) in ((58, 48), (70, 58), (56, 66), (78, 46), (66, 72)):
        p.circ(x, y, 3.6, None, w=1.8)
        p.dot(x, y, 1.2, INK)


@glyph('day15_cuauhtli', DAY, 'Eagle', 'Day 15; eagle', 'Brown eagle head, hooked ochre beak, crest of three feathers, white brow.', U_DAY, 'Cuauhtli', ['brown', 'ochre', 'cream', 'black'])
def g_cuauhtli(p):
    for a in (-20, 0, 20):
        p.poly(rot([(72, 50), (96, 40), (98, 46), (74, 56)], 72, 52, a), CREAM, w=1.6)
        p.poly(rot([(90, 41), (97, 40), (98, 46), (91, 46)], 72, 52, a), INK, ol=False)
    head = bz((40, 36), (56, 18), (84, 26), (82, 52), 16) + bz((82, 52), (80, 74), (60, 84), (44, 80), 16)[1:]
    p.poly(head, BROWN)
    beak = bz((44, 36), (24, 30), (8, 40), (12, 58), 16) + [(18, 52), (24, 54), (44, 62)]
    p.poly(beak, OCHRE)
    p.stroke(qz((40, 40), (52, 32), (66, 36)), 3.0, CREAM)
    eye(p, 54, 44, 4.6)


@glyph('day16_cozcacuauhtli', DAY, 'Vulture', 'Day 16; vulture; old age', 'Bare red head with wrinkle lines, cream hooked beak, black-and-cream feather collar (cozcatl).', U_DAY, 'Cozcacuauhtli', ['red', 'cream', 'black'])
def g_cozcacuauhtli(p):
    for i, x in enumerate(range(36, 92, 9)):
        p.poly(arcpts(x, 78, 6, 10, 0, 360, 20), INK if i % 2 else CREAM, w=1.6)
    head = bz((38, 40), (50, 18), (80, 22), (80, 46), 16) + bz((80, 46), (80, 64), (60, 72), (44, 66), 16)[1:]
    p.poly(head, RED)
    beak = bz((40, 40), (22, 34), (8, 44), (12, 62), 14) + [(20, 54), (40, 60)]
    p.poly(beak, CREAM)
    for k in range(3):
        p.stroke(qz((58 + k * 7, 28), (62 + k * 7, 40), (56 + k * 7, 56)), 1.4, role='detail')
    eye(p, 50, 40, 4.2)


@glyph('day17_ollin', DAY, 'Movement', 'Day 17; movement, earthquake; the Fifth Sun is 4 Ollin and ends in an earthquake. In 2035 it is THE earthquake sign.', 'Two crossing curved bands (red, turquoise) with curled ends, centre eye. Two-fold, never four-fold.', U_DAY + ' Mono version = earthquake warning and alert icon.', 'Ollin', ['red', 'turquoise', 'cream', 'black'])
def g_ollin(p):
    a = bz((14, 22), (40, 34), (60, 66), (86, 78), 24)
    b = bz((86, 22), (60, 34), (40, 66), (14, 78), 24)
    p.poly(tube(b, 18, 18), TURQ)
    for (cx, cy, s) in ((14, 78, 1), (86, 22, -1)):
        p.circ(cx, cy, 11, TURQ)
        p.stroke(spiral(cx, cy, 8, 1, 0, 0.9 * s), 2.0, role='detail')
    p.poly(tube(a, 18, 18), RED)
    for (cx, cy, s) in ((14, 22, 1), (86, 78, -1)):
        p.circ(cx, cy, 11, RED)
        p.stroke(spiral(cx, cy, 8, 1, 180, 0.9 * s), 2.0, role='detail')
    p.circ(50, 50, 12, CREAM)
    p.dot(50, 50, 5.5, INK)


@glyph('day18_tecpatl', DAY, 'Flint', 'Day 18; flint knife; year bearer', 'Pointed lens blade tilted 45 degrees, red upper half and cream lower half, eye and teeth on the division.', U_DAY, 'Tecpatl', ['red', 'cream', 'black'])
def g_tecpatl(p):
    up = bz((12, 88), (14, 40), (40, 14), (88, 12), 24)
    lo = bz((88, 12), (86, 60), (60, 86), (12, 88), 24)
    p.poly(up + lo[1:], CREAM, ol=False)
    p.poly(up, RED, ol=False)
    p.stroke(up + lo[1:] + [up[0]], 2.6, role='detail')
    p.stroke([(12, 88), (88, 12)], 2.0, role='detail')
    for t in (0.36, 0.44, 0.52, 0.60):
        x, y = 12 + 76 * t, 88 - 76 * t
        p.poly([(x - 1, y - 1), (x + 5, y - 5), (x + 6, y + 3)], CREAM, w=1.2)
    eye(p, 44, 40, 5)


@glyph('day19_quiahuitl', DAY, 'Rain', 'Day 19; rain; Tlaloc', 'Tlaloc face: two turquoise goggle rings, curled upper-lip band, cream fangs, three falling drops.', U_DAY, 'Quiahuitl', ['turquoise', 'cream', 'black'])
def g_quiahuitl(p):
    for x in (32, 68):
        p.circ(x, 30, 15, TURQ)
        p.circ(x, 30, 7, CREAM, w=1.8)
        p.dot(x, 30, 3, INK)
    lip = bz((14, 56), (26, 44), (40, 52), (50, 52), 14) + bz((50, 52), (60, 52), (74, 44), (86, 56), 14)[1:]
    p.poly(tube(lip, 9, 9), TURQ)
    p.stroke(spiral(14, 60, 6, 1, 270, -0.9), 2.4, INK)
    p.stroke(spiral(86, 60, 6, 1, 270, 0.9), 2.4, INK)
    for x in (40, 54):
        p.poly([(x - 4, 58), (x + 4, 58), (x, 70)], CREAM, w=1.6)
    for x, y in ((26, 82), (50, 88), (74, 82)):
        p.poly(bz((x, y - 10), (x - 6, y - 2), (x - 5, y + 5), (x, y + 5), 10) + bz((x, y + 5), (x + 5, y + 5), (x + 6, y - 2), (x, y - 10), 10)[1:], TURQ, w=1.6)


@glyph('day20_xochitl', DAY, 'Flower', 'Day 20; flower', 'Red cup flower in profile, three petals, ochre stamens, jade stem and leaf.', U_DAY, 'Xochitl', ['red', 'ochre', 'jade'])
def g_xochitl(p):
    flower(p, 50, 40, 2.0)


# ================================================================= 2. PLACE GLYPHS (toponyms)
PLACE = 'place glyph'
U_PLACE = ('Station names, city limits, addresses, maps, vehicle home ports. A place glyph always stands on a short ground line '
           'and is read as one block; phonetic complements sit inside or under it.')


@glyph('place_tenochtitlan', PLACE, 'Tenochtitlan', 'The capital: "beside the stone prickly pear"',
       'Codex Mendoza form: stone (tetl, phonetic te) + nopal cactus (nochtli) with red fruit; -tlan unwritten. Eagle omitted: the eagle-on-cactus is the state emblem, not the city name.',
       U_PLACE, 'Te-noch-ti-tlan', ['stone', 'jade', 'red'])
def g_tenochtitlan(p):
    nopal(p, 50, 64, 0.95)
    stone(p, 24, 62, 76, 90)


@glyph('place_tlatelolco', PLACE, 'Tlatelolco', 'Twin city, the great market: "at the round mound"',
       'Codex form: round sand mound (xaltelolli), cream-ochre dome speckled with sand dots, on a ground line.',
       U_PLACE, 'Tlatelolco', ['ochre', 'black'])
def g_tlatelolco(p):
    dome = arcpts(50, 82, 38, 52, 180, 360, 40)
    p.poly(dome + [(88, 82), (12, 82)], OCHRE)
    import random
    rnd = random.Random(7)
    for _ in range(46):
        a = rnd.uniform(185, 355)
        r = rnd.uniform(0.1, 0.88)
        x, y = 50 + 38 * r * math.cos(math.radians(a)), 82 + 52 * r * math.sin(math.radians(a))
        p.dot(x, y, 1.3, INK)
    p.rect(8, 82, 92, 90, RED)


@glyph('place_chapoltepec', PLACE, 'Chapoltepec', 'Grasshopper Hill: springs, park, aqueduct head',
       'Codex form: hill (tepetl, -tepec) + grasshopper (chapolin) on the summit.',
       U_PLACE, 'Chapol-tepec', ['jade', 'ochre', 'red'])
def g_chapoltepec(p):
    p.poly(tepetl_shape(12, 88, 34, 88), JADE)
    p.rect(14, 80, 86, 90, OCHRE)
    p.stroke([(18, 85), (82, 85)], 1.4, role='detail')
    # grasshopper
    p.stroke([(56, 26), (70, 8), (80, 30)], 3.0, INK)
    p.ell(48, 26, 18, 6.5, RED)
    p.ell(30, 24, 6, 6, RED)
    p.stroke([(28, 18), (18, 6)], 1.6, INK)
    p.stroke([(40, 31), (36, 36)], 2.0, INK)
    p.stroke([(52, 31), (54, 36)], 2.0, INK)
    p.dot(28, 22, 1.6, INK)


@glyph('place_coyohuacan', PLACE, 'Coyohuacan', 'Place of the coyotes; southern district',
       'Codex form: coyote with a round hole in its body (coyoctic, "hollow", phonetic coyo).',
       U_PLACE, 'Coyo-hua-can', ['ochre', 'black', 'cream'])
def g_coyohuacan(p):
    p.poly([(54, 30), (60, 6), (70, 28)], OCHRE)
    p.poly([(64, 30), (76, 8), (80, 32)], OCHRE)
    head = bz((8, 48), (22, 36), (46, 28), (70, 30), 16) + bz((70, 30), (90, 34), (92, 66), (78, 80), 16)[1:] + bz((78, 80), (60, 86), (44, 66), (14, 58), 16)[1:]
    p.poly(head, OCHRE)
    p.ell(9, 50, 3.6, 3.0, INK, ol=False)
    eye(p, 46, 42, 4.0)
    p.circ(70, 62, 9, CREAM)
    p.dot(70, 62, 4.5, INK)
    p.stroke(qz((14, 56), (28, 58), (40, 56)), 1.5, role='detail')


@glyph('place_xochimilco', PLACE, 'Xochimilco', 'In the flower fields: the fresh-water chinampa south',
       'Codex form: cultivated field (milli, furrow rows) with flowers (xochitl) growing from it.',
       U_PLACE, 'Xochi-mil-co', ['brown', 'red', 'jade'])
def g_xochimilco(p):
    for i, x in enumerate((26, 50, 74)):
        flower(p, x, 26 + (6 if i != 1 else 0), 0.9)
    p.rect(10, 60, 90, 90, BROWN)
    for y in (68, 76, 84):
        for x in range(16, 88, 7):
            p.dot(x, y, 1.4, PAPER)


@glyph('place_cholollan', PLACE, 'Cholollan', 'Federated member city; the great hand-made hill',
       '2035 civic glyph (no single codex form adopted): broad low stepped mound (Tlachihualtepetl) with jade cover and a small round temple.',
       U_PLACE, 'Cholollan', ['jade', 'cream', 'red'])
def g_cholollan(p):
    p.poly([(6, 88), (14, 70), (24, 70), (30, 58), (70, 58), (76, 70), (86, 70), (94, 88)], JADE)
    p.stroke([(14, 70), (86, 70)], 1.6, role='detail')
    p.rect(40, 40, 60, 58, CREAM)
    p.poly([(36, 40), (50, 20), (64, 40)], RED)
    p.rect(47, 48, 53, 58, INK, ol=False)


@glyph('place_acapolco', PLACE, 'Acapolco', 'Pacific port of the Silver Route: "at the great reeds"',
       'Reed bundle (acatl, phonetic aca) on water (atl). 2035 standard simplification of the codex hands-breaking-reeds form.',
       U_PLACE, 'Aca-pol-co', ['ochre', 'jade', 'turquoise'])
def g_acapolco(p):
    reed_bundle(p, 50, 4, 74, 1.0)
    water_band(p, 10, 90, 82, 13)


@glyph('place_coatzacualco', PLACE, 'Coatzacualco', 'Gulf port: "where the serpent hides"',
       'Serpent (coatl) coiled over a stepped mound (tzacualli).',
       U_PLACE, 'Coa-tzacual-co', ['ochre', 'cream', 'red'])
def g_coatzacualco(p):
    p.poly([(14, 90), (20, 74), (28, 74), (32, 60), (68, 60), (72, 74), (80, 74), (86, 90)], CREAM)
    p.stroke([(20, 74), (80, 74)], 1.6, role='detail')
    p.rect(42, 74, 58, 90, RED)
    c = bz((18, 30), (50, 4), (90, 30), (60, 46), 20) + bz((60, 46), (40, 56), (30, 44), (40, 38), 10)[1:]
    p.poly(tube(c, 10, 3), OCHRE)
    p.ell(16, 32, 8.5, 6.5, OCHRE)
    eye(p, 16, 29, 2.6)
    p.stroke([(8, 34), (2, 34)], 1.6, RED)


@glyph('place_zacatecco', PLACE, 'Zacatecco', 'Northern silver city (1600s expansion): "place of the grass"',
       '2035 standard: grass tuft (zacatl, phonetic zaca) on a ground line, tied at the base.',
       U_PLACE, 'Zaca-tec-co', ['ochre', 'jade', 'red'])
def g_zacatecco(p):
    for i, (tip, ctrl) in enumerate([((10, 24), (30, 50)), ((24, 8), (38, 44)), ((44, 4), (46, 40)), ((60, 6), (56, 40)), ((80, 12), (64, 46)), ((92, 30), (72, 54))]):
        blade = bz((44 + i * 2.4, 78), ctrl, ctrl, tip, 16)
        p.poly(tube(blade, 8, 1.5), OCHRE if i % 2 else JADE)
    p.rect(36, 66, 64, 74, RED)
    p.rect(14, 80, 86, 88, BROWN)


@glyph('place_templomayor', PLACE, 'Huey Teocalli (Templo Mayor)', 'The one sacred zone; also its station',
       'Codex twin-temple sign kept to canon: ONE stepped pyramid, TWO parallel stairs, blue-white Tlaloc shrine left, red-white Huitzilopochtli shrine right.',
       U_PLACE, 'Huey Teocalli', ['cream', 'turquoise', 'red', 'black'])
def g_templomayor(p):
    for i, (x0, x1, y0) in enumerate([(8, 92, 76), (14, 86, 64), (20, 80, 52), (26, 74, 42)]):
        p.rect(x0, y0, x1, y0 + 12, CREAM, w=1.8)
    for xs in ((32, 44), (56, 68)):
        p.poly([(xs[0] - 4, 88), (xs[0] + 1, 42), (xs[1] - 1, 42), (xs[1] + 4, 88)], CREAM, w=1.8)
        for y in range(48, 88, 6):
            p.stroke([(xs[0], y), (xs[1], y)], 1.0, role='detail')
    p.rect(26, 22, 46, 42, CREAM)
    p.rect(26, 22, 46, 28, TURQ)
    p.rect(32, 32, 40, 42, INK, ol=False)
    p.rect(54, 22, 74, 42, CREAM)
    p.rect(54, 22, 74, 28, RED)
    p.rect(60, 32, 68, 42, INK, ol=False)
    p.poly([(24, 22), (36, 10), (48, 22)], TURQ, w=1.8)
    p.poly([(52, 22), (64, 10), (76, 22)], RED, w=1.8)


# ================================================================= 3. PHONETIC / SUFFIX SIGNS
PHON = 'phonetic sign'
U_PHON = 'Read for sound (rebus). Sits inside or under the main sign of a block as a phonetic complement; also builds new names (foreign places, people, brands).'


@glyph('phon_a', PHON, 'a (water)', 'syllable a; suffixes -apan, -atl', 'Short turquoise water band with beads.', U_PHON, 'atl', ['turquoise', 'cream'])
def g_pa(p):
    water_band(p, 8, 92, 50, 22)


@glyph('phon_e', PHON, 'e (bean)', 'syllable e', 'Kidney bean (etl), brown with cream spots.', U_PHON, 'etl', ['brown', 'cream'])
def g_pe(p):
    pts = bz((20, 50), (18, 20), (60, 18), (64, 34), 16) + bz((64, 34), (68, 46), (82, 36), (84, 54), 12)[1:] + bz((84, 54), (86, 80), (22, 86), (20, 50), 16)[1:]
    p.poly(pts, BROWN)
    for (x, y) in ((36, 44), (50, 62), (68, 64), (40, 66)):
        p.ell(x, y, 3.5, 2.5, PAPER, ol=False)


@glyph('phon_o', PHON, 'o (road)', 'syllable o; road, route', 'Road band (otli) with two footprints.', U_PHON, 'otli', ['cream', 'black'])
def g_po(p):
    p.rect(8, 30, 92, 70, CREAM)
    footprint(p, 32, 55, 0.85, 90, mirror=True)
    footprint(p, 68, 45, 0.85, 90)


@glyph('phon_te', PHON, 'te (stone)', 'syllable te; stone', 'Codex stone (tetl) with curls.', U_PHON, 'tetl', ['stone', 'black'])
def g_pte(p):
    stone(p, 12, 30, 88, 80)


@glyph('phon_pan', PHON, 'pan (flag)', 'syllable pan; also the number 20', 'Banner (pantli): pole with a rectangular red-and-cream banner.', U_PHON, 'pantli', ['red', 'cream', 'black'])
def g_ppan(p):
    p.stroke([(30, 8), (30, 92)], 4, INK)
    p.rect(30, 12, 82, 50, CREAM)
    p.rect(30, 12, 82, 24, RED)
    p.rect(30, 38, 82, 50, RED)


@glyph('phon_tlan', PHON, 'tlan (teeth)', 'suffix -tlan, "place of"', 'Row of cream teeth (tlantli) set in a red gum.', U_PHON, 'tlantli', ['red', 'cream'])
def g_ptlan(p):
    p.poly(bz((10, 40), (30, 26), (70, 26), (90, 40), 20) + [(90, 50), (10, 50)], RED)
    for x in range(14, 86, 12):
        p.poly([(x, 48), (x + 10, 48), (x + 9, 74), (x + 1, 74)], CREAM, w=1.8)


@glyph('phon_tepec', PHON, 'tepec (hill)', 'suffix -tepec, "on the hill"', 'Codex hill (tepetl): bell mound with outward-curling foot and banded base.', U_PHON, 'tepetl', ['jade', 'ochre'])
def g_ptepec(p):
    p.poly(tepetl_shape(10, 90, 12, 88), JADE)
    p.rect(12, 78, 88, 90, OCHRE)
    p.stroke(spiral(40, 24, 7, 1, 180, 0.9), 2.0, role='detail')


@glyph('phon_cal', PHON, 'cal (house)', 'syllable cal; building', 'House (calli) as in the day sign.', U_PHON, 'calli', ['cream', 'red', 'black'])
def g_pcal(p):
    g_calli(p)


# ================================================================= 4. NUMERALS
NUM = 'numeral'
U_NUM = ('Counting is vigesimal, additive, no zero, no bars (bars are Maya/Zapotec). Dots 1-19 in rows of five; flag = 20; '
         'feather/hair = 400; pouch = 8000. Largest unit first, left to right or top to bottom.')


@glyph('num_1_dot', NUM, 'Dot = 1', '1', 'Solid disc with ink contour, 0.11 of the block height; rows of five with a half-dot gap.', U_NUM, '', ['black or colour'])
def g_n1(p):
    p.circ(50, 50, 22, RED)


@glyph('num_20_flag', NUM, 'Flag = 20', '20 (pantli)', 'Pole with banner, as the pan phonetic sign.', U_NUM, 'pantli', ['red', 'cream'])
def g_n20(p):
    g_ppan(p)


@glyph('num_400_feather', NUM, 'Feather = 400', '400 (tzontli, "hair", read as "countless as hair")', 'Upright plume with a quill and fringe barbs.', U_NUM, 'tzontli', ['jade', 'cream'])
def g_n400(p):
    plume = bz((50, 92), (20, 60), (24, 20), (52, 6), 20) + bz((52, 6), (78, 22), (80, 60), (50, 92), 20)[1:]
    p.poly(plume, JADE)
    p.stroke([(50, 92), (51, 16)], 2.4, role='detail')
    for i in range(7):
        y = 26 + i * 9
        p.stroke([(51, y), (36 - i * 0.2, y - 8)], 1.4, role='detail')
        p.stroke([(51, y), (66, y - 8)], 1.4, role='detail')
    p.ell(51, 20, 6, 8, CREAM, w=1.4)


@glyph('num_8000_pouch', NUM, 'Pouch = 8000', '8000 (xiquipilli, the copal bag)', 'Tied bag with dotted body, red tie and tassels.', U_NUM, 'xiquipilli', ['cream', 'red', 'black'])
def g_n8000(p):
    bag = bz((30, 34), (8, 50), (10, 90), (50, 92), 16) + bz((50, 92), (90, 90), (92, 50), (70, 34), 16)[1:]
    p.poly(bag, CREAM)
    for (x, y) in ((34, 56), (50, 52), (66, 56), (30, 72), (44, 70), (58, 70), (72, 72), (40, 84), (56, 84)):
        p.dot(x, y, 2.2, INK)
    p.poly([(30, 34), (36, 20), (64, 20), (70, 34)], CREAM)
    p.rect(28, 30, 72, 38, RED)
    for x in (40, 50, 60):
        p.stroke([(x, 20), (x - 2, 6)], 2.2, RED)


# ================================================================= 5. WAYFINDING
WAY = 'wayfinding'


@glyph('way_footprints', WAY, 'Go this way', 'Direction (replaces the arrow)', 'Trail of three alternating codex footprints, heel to toe in the direction of travel. Rotate the trail; never draw an arrow.',
       'On every directional panel. One trail per destination. Footprints are the codex sign for a journey.', 'otli', ['black or cream'])
def g_footprints(p):
    footprint(p, 36, 78, 1.05, 0, fill=FIG)
    footprint(p, 62, 50, 1.05, 0, mirror=True, fill=FIG)
    footprint(p, 36, 22, 1.05, 0, fill=FIG)


@glyph('way_exit', WAY, 'Exit', 'Way out', 'Doorway (calli) with footprints leaving it to the right.', 'Exit doors, station exits; jade panel.', 'quiza', ['black', 'cream'])
def g_exit(p):
    p.poly([(6, 90), (6, 16), (44, 16), (44, 90), (36, 90), (36, 26), (14, 26), (14, 90)], FIG, ol=False)
    p.rect(14, 26, 36, 90, PAPER, ol=False)
    footprint(p, 62, 66, 0.85, 90, mirror=True, fill=FIG)
    footprint(p, 84, 46, 0.85, 90, fill=FIG)


@glyph('way_info', WAY, 'Information / help / announcement', 'Speech, information', 'Codex speech scroll: a curl issuing from a mouth point.', 'Help points, information desks, public-address speakers, chat in device UI.', 'tlahtolli', ['turquoise', 'black'])
def g_info(p):
    s = spiral(56, 40, 26, 3, 160, 0.95)
    p.stroke([(30, 80), (34, 66)] + s, 10, TURQ)
    p.stroke(s[-1:] + s[-1:], 10, TURQ)


@glyph('way_stairs', WAY, 'Stairs', 'Stairs', 'Stepped profile with two footprints climbing.', 'Stair cores, platform access.', '', ['black'])
def g_stairs(p):
    pts = [(8, 90), (8, 74), (30, 74), (30, 56), (52, 56), (52, 38), (74, 38), (74, 20), (92, 20), (92, 90)]
    p.poly(pts, FIG, ol=False)
    footprint(p, 20, 58, 0.6, 45, fill=FIG)
    footprint(p, 42, 38, 0.6, 45, mirror=True, fill=FIG)


@glyph('way_lift', WAY, 'Lift', 'Elevator', 'Person in a cabin hanging from its cable.', 'Lifts (every tower has seismic lifts).', '', ['black'])
def g_lift(p):
    p.stroke([(50, 4), (50, 20)], 3.4, FIG)
    p.rect(22, 20, 78, 94, FIG, r=6, ol=False)
    p.rect(30, 28, 70, 86, PAPER, r=3, ol=False)
    p.circ(50, 40, 6.5, FIG, ol=False)
    p.poly([(41, 86), (42, 52), (58, 52), (59, 86)], FIG, ol=False)


@glyph('way_washroom', WAY, 'Washroom', 'Toilets and washing', 'Water jar pouring onto two cupped hands.', 'Washrooms; not gendered (no gender pictograms).', '', ['turquoise', 'black'])
def g_wash(p):
    p.poly(bz((14, 20), (10, 6), (40, 2), (42, 14), 10) + [(46, 24), (28, 34)], TURQ)
    p.stroke(bz((44, 22), (52, 30), (52, 40), (50, 52), 10), 4, TURQ)
    for x0, s in ((50, 1), (50, -1)):
        hand = bz((x0, 62), (x0 + s * 6, 82), (x0 + s * 30, 84), (x0 + s * 38, 64), 14)
        p.poly(hand + [(x0 + s * 30, 66), (x0 + s * 8, 66)], CREAM)


@glyph('way_clinic', WAY, 'Clinic / healer (ticitl)', 'First aid, clinic', 'Herb sprig with roots inside a ring. No cross (no Christian or Red Cross sign in this world).', 'Clinics, first aid points, ambulance boats.', 'ticitl', ['jade', 'cream'])
def g_clinic(p):
    p.ring(50, 50, 42, 6, FIG)
    p.stroke([(50, 80), (50, 26)], 4, JADE)
    for (y, s) in ((62, -1), (50, 1), (38, -1)):
        p.poly(rot(arcpts(50 + s * 12, y, 12, 5, 0, 360, 24), 50 + s * 12, y, -s * 25), JADE, w=1.6)
    p.ell(50, 22, 5, 6, JADE, w=1.6)
    for dx in (-8, 0, 8):
        p.stroke([(50, 80), (50 + dx, 88)], 2.0, FIG)


@glyph('way_water', WAY, 'Drinking water', 'Drinking fountain', 'Round jar (tecomatl) with water rising from its mouth.', 'Fountains, refill points.', 'atl', ['turquoise', 'cream'])
def g_drink(p):
    p.ell(50, 66, 30, 24, CREAM)
    p.rect(40, 36, 60, 46, CREAM)
    p.poly(bz((44, 36), (40, 22), (30, 16), (28, 6), 10) + bz((28, 6), (42, 8), (56, 18), (56, 36), 10)[1:], TURQ)
    p.stroke([(26, 66), (74, 66)], 1.6, role='detail')


@glyph('way_assembly', WAY, 'Earthquake assembly point', 'Safe open ground after a quake', 'Open plaza square with three people standing; always jade green.', 'Every block shows the route (footprints) to its assembly plaza.', '', ['jade', 'cream'])
def g_assembly(p):
    p.frame([(8, 72), (92, 72), (92, 90), (8, 90)], 4, FIG)
    for x in (26, 50, 74):
        p.circ(x, 30, 7, FIG, ol=False)
        p.poly([(x - 9, 66), (x - 7, 42), (x + 7, 42), (x + 9, 66)], FIG, ol=False)


# ================================================================= 6. TRANSPORT MODES
MODE = 'transport mode'


@glyph('mode_waterbus', MODE, 'Water-bus', 'Solar electric water-bus stop', 'Catamaran hull with solar canopy on a wave line.', 'Canal stops; route roundels use the water-bus frame.', 'acalli', ['black'])
def g_waterbus(p):
    p.rect(14, 26, 86, 32, FIG, ol=False)
    for x in (22, 50, 78):
        p.stroke([(x, 32), (x, 50)], 3, FIG)
    p.poly([(8, 50), (92, 50), (84, 66), (16, 66)], FIG, ol=False)
    for k in (78, 88):
        p.stroke([(8 + i * 2, k + math.sin(i * 0.7) * 2.4) for i in range(43)], 3.2, FIG)


@glyph('mode_rail', MODE, 'Elevated rail', 'Rail station', 'Rounded train on a beam carried by two piers.', 'Rail stations, line roundels (disc frame).', '', ['black'])
def g_rail(p):
    p.poly(bz((10, 54), (12, 26), (30, 22), (40, 22), 12) + [(90, 22), (90, 54)], FIG, ol=False)
    for x in (44, 60, 76):
        p.rect(x, 30, x + 10, 40, PAPER, ol=False)
    p.rect(6, 60, 94, 66, FIG, ol=False)
    p.rect(24, 66, 32, 92, FIG, ol=False)
    p.rect(68, 66, 76, 92, FIG, ol=False)


@glyph('mode_cable', MODE, 'Cable car', 'Cable-car station', 'Cabin hanging from a cable that runs to a visible tower.', 'Cable-car stations (diamond frame).', '', ['black'])
def g_cable(p):
    p.stroke([(4, 30), (96, 14)], 2.6, FIG)
    p.poly([(78, 92), (84, 14), (90, 14), (96, 92)], FIG, ol=False)
    p.stroke([(40, 24), (40, 40)], 3, FIG)
    p.rect(22, 40, 58, 74, FIG, r=5, ol=False)
    p.rect(27, 46, 53, 58, PAPER, ol=False)


@glyph('mode_bicycle', MODE, 'Bicycle', 'Cycle lane / bike dock', 'Two wheels and a frame.', 'Cycle lanes, docks.', '', ['black'])
def g_bike(p):
    for x in (24, 76):
        p.ring(x, 64, 18, 4.5, FIG)
    p.stroke([(24, 64), (42, 38), (66, 38), (76, 64)], 4, FIG)
    p.stroke([(42, 38), (52, 64), (66, 38)], 4, FIG)
    p.stroke([(38, 30), (48, 30)], 4, FIG)
    p.stroke([(66, 38), (62, 26), (72, 24)], 4, FIG)


# ================================================================= 7. WARNING SYMBOLS (inner pictograms)
WARN = 'warning'


@glyph('warn_volcano', WARN, 'Volcanic ash', 'Popocatepetl ash fall', 'Smoking mountain: hill with rising smoke scrolls (the codex sign for Popocatepetl).', 'Ash-fall alerts, mask zones.', 'popoca tepetl', ['black'])
def g_volcano(p):
    p.poly([(6, 92), (36, 46), (64, 46), (94, 92)], FIG, ol=False)
    for (x, s) in ((40, 1), (58, -1)):
        p.stroke(spiral(x + s * 2, 26, 9, 1, 90, s * 1.0), 4, FIG)
    p.stroke([(50, 44), (50, 30)], 4, FIG)


@glyph('warn_flood', WARN, 'Flood / high water', 'Canal or lake overtopping', 'Water band rising over a ground line, with level marks.', 'Flood gates, low streets, canal edges.', '', ['black'])
def g_flood(p):
    p.rect(8, 80, 92, 88, FIG, ol=False)
    for y in (34, 52, 70):
        p.stroke([(8 + i * 2, y + math.sin(i * 0.6) * 4) for i in range(43)], 5, FIG)
    p.poly([(80, 8), (92, 8), (86, 20)], FIG, ol=False)


@glyph('warn_voltage', WARN, 'High voltage', 'Electric danger', 'Fire serpent (xiuhcoatl) as a zigzag bolt with a head; the native lightning sign.', 'Substations, rail power, charging hubs.', 'xiuhcoatl', ['black'])
def g_voltage(p):
    # xiuhcoatl: the zigzag bolt is the fire serpent's body; head faces left with open jaws and the upturned snout
    pts = [(60, 30), (30, 56), (52, 56), (32, 98), (76, 46), (54, 46), (72, 30)]
    p.poly(pts, FIG, ol=False)
    p.poly([(74, 32), (74, 12), (64, 6), (40, 8), (26, 14), (46, 18), (60, 19), (60, 21), (44, 24), (32, 30), (50, 32), (58, 32)], FIG, ol=False)
    p.stroke([(28, 13), (22, 7), (24, 1), (31, 2)], 3.4, FIG)
    p.circ(60, 12, 2.8, PAPER, ol=False)


@glyph('warn_fire', WARN, 'Fire', 'Fire danger', 'Codex fire (tletl): three stacked flame tongues with curled tips.', 'Fire risk, no open flame (in a prohibition ring).', 'tletl', ['red', 'ochre'])
def g_fire(p):
    for (x, h, c) in ((30, 52, RED), (70, 52, RED), (50, 80, OCHRE)):
        pts = bz((x - 14, 92), (x - 22, 70), (x - 4, 90 - h * 0.7), (x + 2, 92 - h), 14) + bz((x + 2, 92 - h), (x + 6, 90 - h * 0.5), (x + 20, 76), (x + 14, 92), 14)[1:]
        p.poly(pts, c)


@glyph('warn_deep', WARN, 'Deep water / canal edge', 'Danger of falling in', 'Person at the edge of a ground line over water bands.', 'Canal quays, piers.', '', ['black'])
def g_deep(p):
    p.circ(36, 14, 8, FIG, ol=False)
    p.poly([(26, 26), (46, 26), (52, 50), (42, 50), (40, 40), (36, 52), (28, 52)], FIG, ol=False)
    p.rect(8, 54, 60, 60, FIG, ol=False)
    for y in (72, 86):
        p.stroke([(8 + i * 2, y + math.sin(i * 0.7) * 3) for i in range(43)], 4.5, FIG)


# ================================================================= 8. SHOP MARKS
SHOP = 'shop mark'


@glyph('shop_tortilla', SHOP, 'Tortilla and food stall', 'Food, maize', 'Ear of maize with jade husk leaves.', 'Food stalls, canteens, tortillerias.', 'centli', ['ochre', 'jade'])
def g_maize(p):
    p.poly(rot(arcpts(50, 40, 13, 32, 0, 360, 40), 50, 40, 0), OCHRE)
    for y in range(18, 66, 7):
        p.stroke([(40, y), (60, y)], 1.2, role='detail')
    p.stroke([(50, 12), (50, 70)], 1.2, role='detail')
    p.poly(bz((50, 92), (24, 80), (20, 50), (30, 30), 14) + bz((30, 30), (34, 54), (44, 70), (50, 76), 10)[1:], JADE)
    p.poly(bz((50, 92), (76, 80), (80, 50), (70, 30), 14) + bz((70, 30), (66, 54), (56, 70), (50, 76), 10)[1:], JADE)


@glyph('shop_cacao', SHOP, 'Chocolate house', 'Cacao drink', 'Ribbed cacao pod beside a frothing jar.', 'Chocolate houses; cacao drinks.', 'cacahuatl', ['brown', 'cream'])
def g_cacao(p):
    pod = rot(arcpts(32, 50, 16, 36, 0, 360, 40), 32, 50, -12)
    p.poly(pod, BROWN)
    for dx in (-6, 0, 6):
        p.stroke(rot([(32 + dx, 20), (32 + dx * 1.3, 50), (32 + dx, 80)], 32, 50, -12), 1.4, role='detail')
    p.poly(bz((56, 46), (52, 92), (92, 92), (90, 46), 16), CREAM)
    for x, y in ((62, 40), (72, 36), (82, 40)):
        p.circ(x, y, 6, CREAM, w=1.6)


@glyph('shop_pharmacy', SHOP, 'Herbal pharmacy', 'Medicines', 'Herb sprig growing from a lidded jar.', 'Pharmacies (ticitl tradition).', '', ['jade', 'cream'])
def g_pharm(p):
    p.rect(26, 56, 74, 92, CREAM, r=6)
    p.rect(22, 50, 78, 58, CREAM, r=2)
    p.stroke([(50, 50), (50, 10)], 3.4, JADE)
    for (y, s) in ((40, -1), (28, 1), (16, -1)):
        p.poly(rot(arcpts(50 + s * 11, y, 11, 4.5, 0, 360, 24), 50 + s * 11, y, -s * 25), JADE, w=1.4)
    p.stroke([(32, 74), (68, 74)], 1.6, role='detail')


@glyph('shop_books', SHOP, 'Books and archive', 'Bookshop, library, archive', 'Screenfold book (amoxtli) half open in a zigzag.', 'Bookshops, libraries, the codex archive.', 'amoxtli', ['cream', 'red'])
def g_books(p):
    xs = [8, 30, 52, 74, 92]
    for i in range(4):
        y0a, y0b = (30, 22) if i % 2 == 0 else (22, 30)
        p.poly([(xs[i], y0a), (xs[i + 1], y0b), (xs[i + 1], y0b + 50), (xs[i], y0a + 50)], CREAM if i % 2 == 0 else RED, w=2.0)


@glyph('shop_textiles', SHOP, 'Cloth and clothing', 'Textiles, clothing', 'Folded cotton cloth (quachtli) with a black step-fret border.', 'Clothing shops, tailors.', 'quachtli', ['cream', 'black', 'red'])
def g_cloth(p):
    p.rect(14, 18, 86, 86, CREAM)
    p.rect(14, 18, 86, 30, RED)
    for i in range(6):
        x = 14 + i * 12
        p.poly([(x, 86), (x, 76), (x + 4, 76), (x + 4, 72), (x + 8, 72), (x + 8, 68), (x + 12, 68), (x + 12, 86)], INK, ol=False)
    p.stroke([(14, 52), (86, 52)], 1.6, role='detail')


@glyph('shop_devices', SHOP, 'Devices and repair', 'Phones, screens, repair', 'Obsidian mirror (tezcatl): black disc in a cream rim with a light glint. Screens are called mirrors.', 'Device shops, repair counters, charging.', 'tezcatl', ['black', 'cream', 'turquoise'])
def g_devices(p):
    p.circ(50, 50, 40, CREAM)
    p.circ(50, 50, 30, INK)
    p.poly(arcpts(44, 42, 14, 10, 200, 300, 12) + arcpts(44, 42, 8, 5, 300, 200, 12), TURQ, ol=False)
    for a in (0, 120, 240):
        x, y = 50 + 35 * math.cos(math.radians(a + 90)), 50 + 35 * math.sin(math.radians(a + 90))
        p.dot(x, y, 2.4, RED)


@glyph('shop_pulque', SHOP, 'Pulque house (elders)', 'Pulque, for elders by custom', 'Maguey plant above a round jar.', 'Pulque houses; elders drink (Mexica law).', 'octli', ['jade', 'cream'])
def g_pulque(p):
    for (tip, w) in (((12, 12), 9), ((30, 4), 9), ((50, 2), 10), ((70, 4), 9), ((88, 12), 9)):
        p.poly(tube(bz((50, 50), (50, 40), tip, tip, 12), w, 1.2), JADE, w=1.6)
    p.ell(50, 72, 26, 20, CREAM)
    p.rect(40, 48, 60, 56, CREAM)
    p.stroke([(28, 70), (72, 70)], 1.6, role='detail')


@glyph('shop_money', SHOP, 'Bank / exchange', 'Money, payment', 'Three cacao beans over a folded quachtli cloth (the two historic currencies).', 'Banks, exchange, payment points, wallet app.', 'cacahuatl, quachtli', ['brown', 'cream'])
def g_money(p):
    p.rect(12, 60, 88, 88, CREAM)
    p.stroke([(12, 70), (88, 70)], 1.6, role='detail')
    for x in (28, 50, 72):
        p.ell(x, 40, 10, 15, BROWN)
        p.stroke([(x, 28), (x, 52)], 1.4, role='detail')


@glyph('shop_feather', SHOP, 'Featherwork', 'Luxury featherwork', 'Long quetzal tail feather with an eye at the tip.', 'Luxury featherwork boutiques.', 'quetzalli', ['jade', 'turquoise'])
def g_feather(p):
    plume = bz((30, 94), (10, 60), (40, 20), (80, 6), 20) + bz((80, 6), (70, 40), (50, 70), (30, 94), 20)[1:]
    p.poly(plume, JADE)
    p.stroke(bz((30, 94), (40, 60), (54, 34), (80, 6), 16), 1.8, role='detail')
    p.ell(66, 22, 6, 8, TURQ, w=1.4)


@glyph('shop_amaranth', SHOP, 'Amaranth (huauhtli)', 'Amaranth grain; packaging mark', 'Amaranth plant with drooping red seed plume.', 'Packaging and grain stalls.', 'huauhtli', ['red', 'jade'])
def g_amaranth(p):
    p.stroke([(50, 94), (50, 30)], 3.6, JADE)
    for (y, s) in ((76, -1), (62, 1)):
        p.poly(rot(arcpts(50 + s * 13, y, 13, 5, 0, 360, 24), 50 + s * 13, y, -s * 25), JADE, w=1.4)
    plume = bz((50, 30), (40, 6), (66, 4), (72, 16), 14) + bz((72, 16), (82, 34), (78, 50), (70, 58), 10)[1:] + bz((70, 58), (66, 40), (60, 34), (50, 30), 10)[1:]
    p.poly(plume, RED)
    for (x, y) in ((58, 16), (66, 26), (70, 40), (60, 24)):
        p.dot(x, y, 1.4, CREAM)


# ---- helpers for the board
DAY_ORDER = [g for g in ORDER if g.startswith('day')]
