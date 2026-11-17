"""Code-drawn Qosqo tower references (17 Nov 2026, Inca keeper). Plain colours, no text, numbers or letters.

  qosqo_tower_oblique.png    a tower district as a light aircraft sees it: true orthographic projection, 35 degrees
                             down, 3.6 px per metre
  qosqo_tower_elevation.png  three sky kancha towers and the court blocks round them, square-on, 10 px per metre

Canon form (canon/inca/city_kit.md, T1 and T2): T1 sky kancha towers, square, 30-45 m a side, 6-20 storeys at 3.3 m,
height:width 1:1 to 2:1, walls vertical from the street to a flat roof garden; the lowest two floors of darker polygonal
andesite with one trapezoid gateway; coursed grey andesite above; deep trapezoid windows (narrower at the top) in
regular rows on EVERY floor; every fifth floor a double-height sky court open on one face, with trees and a parapet,
the block continuing above at the same width; about one tower in three with its upper floors in ochre, rust or red
plaster between thin stone bands; a flat roof garden behind a low plain parapet (beds, trees, solar panels, water
tanks). Towers stand 40-80 m apart in continuous six-storey court blocks round planted courts. No tocapu bands drawn
(at aerial distance they are noise and spread friezes onto every wall). One tree-lined avenue with a paired tram
track in an ochre-paved lane, pale trams, no cars.

v2 (17 Nov 2026, r153b QA): every tower and block draws its own window rhythm (pitch, size, paired or single), panes
read as real glass (dark, sky-reflecting, a few lit, some red or cream curtains), stone tone, rain streaks, lichen and
laundry in sky courts vary, so the model no longer copies one punched-card grid onto every tower.

Usage: python3 -I draw_refs.py <out_dir>"""
import math
import random
import sys
from PIL import Image, ImageDraw

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
S = 2
W, H = 2400, 1350
FL = 3.3

PAVE = (176, 168, 152)
STONE = (150, 147, 140)
STONE_TOP = (172, 169, 160)
FOOT = (112, 110, 106)
JOINT = (84, 82, 80)
WIN = (34, 32, 30)
FRAME = (120, 92, 56)
COURT_SH = (44, 46, 40)
OCHRE = (186, 136, 76)
RUST = (160, 86, 58)
CLAY = (150, 70, 56)
PINK = (160, 140, 136)
GREENS = [(92, 118, 66), (110, 132, 74), (78, 104, 60), (126, 140, 82)]
QUINOA = (150, 96, 70)
TREE = (70, 96, 52)
TREE_HI = (96, 124, 66)
SOLAR = (54, 62, 80)
TANK = (210, 206, 196)
LANE = (188, 140, 84)
RAIL = (70, 66, 62)
TRAM = (232, 226, 210)
SKY = (178, 196, 212)
PANES = [(WIN, 46), ((118, 136, 152), 22), ((150, 166, 180), 10), ((214, 178, 116), 6), ((148, 62, 50), 8),
         ((216, 206, 186), 8)]
LICHEN = (138, 140, 104)
LAUNDRY = [(220, 214, 200), (170, 60, 50), (200, 150, 70), (90, 110, 150)]


def pane(rng):
    t = rng.uniform(0, sum(w for _, w in PANES))
    for c, w in PANES:
        t -= w
        if t <= 0:
            return c
    return WIN


def win_style(rng):
    """One window rhythm per building: pitch, size, single or paired, sill height."""
    return {"pitch": rng.choice([2.6, 3.0, 3.4, 3.9, 4.4]), "s": rng.uniform(0.8, 1.2),
            "pair": rng.random() < 0.35, "sill": rng.uniform(0.8, 1.1), "tone": rng.uniform(0.86, 1.08)}


def shade(c, k):
    return tuple(max(0, min(255, int(a * k))) for a in c)


def mix(c, t, k):
    return tuple(int(a + (b - a) * k) for a, b in zip(c, t))


# ---------------------------------------------------------------- projection (oblique)
AZ = math.radians(38.0)
EL = math.radians(35.0)
K = 3.6
F = (math.cos(AZ), math.sin(AZ))
R = (math.sin(AZ), -math.cos(AZ))
OX, OY = 1180.0, 1180.0


def P(x, y, z):
    sx = OX + K * (R[0] * x + R[1] * y)
    sy = OY - K * (z * math.cos(EL) + (F[0] * x + F[1] * y) * math.sin(EL))
    return (sx * S, sy * S)


def depth(x, y):
    return F[0] * x + F[1] * y


def fill(d, pts, c):
    d.polygon(pts, fill=c)


def face_pt(face, u, v):
    """face = (origin xyz, unit u vector xyz); v is height."""
    (ox, oy, oz), (ux, uy) = face
    return P(ox + ux * u, oy + uy * u, oz + v)


def trap(d, face, uc, v0, wb, wt, h, c):
    fill(d, [face_pt(face, uc - wb / 2, v0), face_pt(face, uc + wb / 2, v0),
             face_pt(face, uc + wt / 2, v0 + h), face_pt(face, uc - wt / 2, v0 + h)], c)


def quad(d, face, u0, u1, v0, v1, c):
    fill(d, [face_pt(face, u0, v0), face_pt(face, u1, v0), face_pt(face, u1, v1), face_pt(face, u0, v1)], c)


def roof_garden(d, rng, x0, y0, x1, y1, z, rim, rich=True):
    fill(d, [P(x0, y0, z), P(x1, y0, z), P(x1, y1, z), P(x0, y1, z)], rim)
    m = 1.6
    a0, b0, a1, b1 = x0 + m, y0 + m, x1 - m, y1 - m
    fill(d, [P(a0, b0, z), P(a1, b0, z), P(a1, b1, z), P(a0, b1, z)], shade(rim, 0.86))
    # beds
    bw = (a1 - a0) / 4
    for i in range(4):
        for j in range(3):
            if rng.random() < 0.72:
                c = rng.choice(GREENS + [QUINOA] if rich else GREENS)
                u0 = a0 + i * bw + 0.8
                v0 = b0 + j * (b1 - b0) / 3 + 0.8
                fill(d, [P(u0, v0, z), P(u0 + bw - 1.6, v0, z), P(u0 + bw - 1.6, v0 + (b1 - b0) / 3 - 1.6, z),
                         P(u0, v0 + (b1 - b0) / 3 - 1.6, z)], c)
    if rich:
        for _ in range(rng.randint(2, 4)):  # solar panels
            u = rng.uniform(a0 + 1, a1 - 7)
            v = rng.uniform(b0 + 1, b1 - 4)
            fill(d, [P(u, v, z + 0.6), P(u + 6, v, z + 0.6), P(u + 6, v + 3, z + 1.2), P(u, v + 3, z + 1.2)], SOLAR)
        for _ in range(rng.randint(1, 2)):  # water tanks
            u = rng.uniform(a0 + 2, a1 - 2)
            v = rng.uniform(b0 + 2, b1 - 2)
            cx, cy = P(u, v, z + 2.2)
            r = 1.3 * K * S
            d.ellipse([cx - r, cy - r * 0.6, cx + r, cy + r * 0.6], fill=TANK)
            d.rectangle([cx - r, cy, cx + r, cy + 2.2 * K * S * math.cos(EL)], fill=shade(TANK, 0.8))
    for _ in range(rng.randint(2, 6) if rich else rng.randint(1, 3)):  # small trees
        u = rng.uniform(a0 + 2, a1 - 2)
        v = rng.uniform(b0 + 2, b1 - 2)
        cx, cy = P(u, v, z + 3.0)
        r = rng.uniform(1.6, 2.6) * K * S
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=TREE)
        d.ellipse([cx - r * 0.6, cy - r * 0.8, cx + r * 0.3, cy], fill=TREE_HI)


def box_faces(x0, y0, x1, y1):
    """The two faces seen from the camera: the -y face (u along +x) and the -x face (u along +y)."""
    return [((x0, y0, 0.0), (1.0, 0.0), x1 - x0, 0.80), ((x0, y0, 0.0), (0.0, 1.0), y1 - y0, 0.62)]


def coursing(d, rng, face, w, v0, v1, base):
    v = v0
    while v < v1:
        v += rng.uniform(0.55, 0.95)
        c = shade(base, rng.uniform(0.9, 0.96))
        fill(d, [face_pt(face, 0, v), face_pt(face, w, v), face_pt(face, w, v + 0.12), face_pt(face, 0, v + 0.12)], c)


def tower(d, rng, x0, y0, side, n, plaster, court_face):
    x1, y1 = x0 + side, y0 + side
    h = n * FL
    up0 = n - max(3, n // 3) if plaster else n  # first plastered floor
    st = win_style(rng)
    stone = shade(STONE, st["tone"])
    for fi, (o, uv, w, lit) in enumerate(box_faces(x0, y0, x1, y1)):
        face = (o, uv)
        # body
        quad(d, face, 0, w, 0, h, shade(stone, lit))
        coursing(d, rng, face, w, 2 * FL, up0 * FL, shade(stone, lit))
        for _ in range(rng.randint(2, 6)):  # rain streaks and lichen
            u = rng.uniform(1, w - 2)
            v = rng.uniform(3 * FL, h - 2)
            quad(d, face, u, u + rng.uniform(0.3, 0.8), v - rng.uniform(4, 12), v, shade(stone, lit * 0.9))
        for _ in range(rng.randint(0, 3)):
            u = rng.uniform(0, w - 4)
            quad(d, face, u, u + rng.uniform(2, 5), h - rng.uniform(2, 4), h - 0.9, shade(LICHEN, lit))
        if plaster:
            quad(d, face, 0, w, up0 * FL, h, shade(plaster, lit))
            quad(d, face, 0, w, up0 * FL - 0.25, up0 * FL + 0.35, shade(STONE, lit * 1.05))
            quad(d, face, 0, w, h - 0.9, h, shade(STONE, lit * 1.05))
        # polygonal foot, two floors
        quad(d, face, 0, w, 0, 2 * FL, shade(FOOT, lit))
        u = 0.0
        while u < w:
            du = rng.uniform(1.4, 2.6)
            vm = rng.uniform(1.8, 4.6)
            for a, b in (((u, 0), (u + rng.uniform(-0.3, 0.3), vm)), ((u, vm), (u + du, vm + rng.uniform(-0.5, 0.5))),
                         ((u + rng.uniform(-0.3, 0.3), vm), (u, 2 * FL))):
                d.line([face_pt(face, *a), face_pt(face, *b)], fill=shade(JOINT, lit), width=S)
            u += du
        # one double-jamb trapezoid gateway at the middle of the foot
        trap(d, face, w / 2, 0, 4.6, 3.6, 5.2, shade(FOOT, lit * 0.7))
        trap(d, face, w / 2, 0, 3.4, 2.6, 4.6, WIN)
        # sky courts on the chosen face, every fifth floor
        courts = set()
        if fi == court_face:
            f = 4
            while f + 2 < n - 1:
                courts.update((f, f + 1))
                quad(d, face, 3.0, w - 3.0, f * FL, (f + 2) * FL, COURT_SH)
                quad(d, face, 3.0, w - 3.0, f * FL, f * FL + 1.1, shade(STONE, lit * 0.95))  # parapet
                lu = rng.uniform(4, w / 2)
                for q in range(rng.randint(2, 5)):  # laundry on a line
                    quad(d, face, lu + q * 1.4, lu + q * 1.4 + 1.0, f * FL + 3.4, f * FL + 4.6, rng.choice(LAUNDRY))
                for _ in range(int(w / 6)):
                    tu = rng.uniform(5, w - 5)
                    cx, cy = face_pt(face, tu, f * FL + 3.0)
                    r = rng.uniform(1.4, 2.2) * K * S
                    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=TREE)
                    d.ellipse([cx - r * 0.5, cy - r * 0.9, cx + r * 0.4, cy - r * 0.1], fill=TREE_HI)
                f += 5
        # windows: regular rows of deep trapezoid windows on every floor above the foot
        cols = max(4, int(w / st["pitch"]))
        pitch = w / cols
        z = st["s"]
        for fl in range(2, n):
            if fl in courts:
                continue
            for c in range(cols):
                if st["pair"] and c % 3 == 2:
                    continue
                uc = pitch * (c + 0.5) + (0.35 * pitch if st["pair"] and c % 3 == 0 else 0)
                trap(d, face, uc, fl * FL + st["sill"], 1.4 * z, 1.0 * z, 1.75 * z, shade(FRAME, lit))
                trap(d, face, uc, fl * FL + st["sill"] + 0.05, 1.15 * z, 0.8 * z, 1.6 * z, shade(pane(rng), lit))
    roof_garden(d, rng, x0, y0, x1, y1, h, STONE_TOP)


def wing(d, rng, x0, y0, x1, y1, n, wall):
    h = n * FL
    wp = rng.choice([2.8, 3.4, 4.0, 4.6])
    for o, uv, w, lit in box_faces(x0, y0, x1, y1):
        face = (o, uv)
        quad(d, face, 0, w, 0, h, shade(wall, lit))
        quad(d, face, 0, w, h - 0.8, h, shade(STONE, lit * 1.05))
        cols = max(1, int(w / wp))
        pitch = w / cols
        for fl in range(n):
            for c in range(cols):
                uc = pitch * (c + 0.5)
                if fl == 0:
                    if c % 3 == 1:
                        trap(d, face, uc, 0, 2.4, 1.8, 2.9, WIN)
                    continue
                trap(d, face, uc, fl * FL + 0.9, 1.2, 0.85, 1.6, shade(pane(rng), lit))
    roof_garden(d, rng, x0, y0, x1, y1, h, STONE_TOP, rich=rng.random() < 0.5)


def court_ground(d, rng, x0, y0, x1, y1):
    fill(d, [P(x0, y0, 0), P(x1, y0, 0), P(x1, y1, 0), P(x0, y1, 0)], GREENS[2])
    for _ in range(int((x1 - x0) * (y1 - y0) / 120)):
        u, v = rng.uniform(x0 + 2, x1 - 2), rng.uniform(y0 + 2, y1 - 2)
        cx, cy = P(u, v, 4)
        r = rng.uniform(2.0, 3.2) * K * S
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=TREE)
        d.ellipse([cx - r * 0.6, cy - r * 0.9, cx + r * 0.3, cy - r * 0.1], fill=TREE_HI)


def draw_oblique():
    im = Image.new("RGB", (W * S, H * S), PAVE)
    d = ImageDraw.Draw(im)
    rng = random.Random(1532)
    TILE, BLK, DEEP = 104.0, 86.0, 13.0
    AV0, AV1 = TILE + BLK + 6, 2 * TILE + 34  # avenue band in y (between block rows 1 and 2)
    items = []
    walls = [STONE, STONE, STONE, OCHRE, STONE, PINK, OCHRE]
    for i in range(-6, 9):
        for j in range(-6, 9):
            x0 = i * TILE
            y0 = j * TILE + (40 if j >= 2 else 0)
            items.append((depth(x0 + BLK / 2, y0 + BLK / 2), "tile", (x0, y0, i, j)))
    # avenue: ground, trees, trams
    y_av = (AV0 + AV1) / 2 - 10

    def avenue():
        a0 = -6 * TILE - 40
        a1 = 9 * TILE + 40
        fill(d, [P(a0, AV0, 0), P(a1, AV0, 0), P(a1, AV1, 0), P(a0, AV1, 0)], (168, 162, 150))
        fill(d, [P(a0, y_av + 3, 0), P(a1, y_av + 3, 0), P(a1, y_av + 17, 0), P(a0, y_av + 17, 0)], LANE)
        for yy in (y_av + 5.5, y_av + 7.0, y_av + 13.0, y_av + 14.5):
            d.line([P(a0, yy, 0), P(a1, yy, 0)], fill=RAIL, width=S)
    for x in range(-6 * 104, 9 * 104, 9):
        items.append((depth(x, AV1 - 2), "tree", (x, AV1 - 2)))
        items.append((depth(x + 4, AV0 + 2), "tree", (x + 4, AV0 + 2)))
    for tx, ty in ((80, y_av + 6.25), (430, y_av + 13.75), (-260, y_av + 13.75)):
        items.append((depth(tx + 16, ty), "tram", (tx, ty)))
    avenue()
    items.sort(key=lambda t: -t[0])
    k = 0
    for _, kind, a in items:
        if kind == "tree":
            cx, cy = P(a[0], a[1], 5)
            r = 2.8 * K * S
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=TREE)
            d.ellipse([cx - r * 0.6, cy - r * 0.9, cx + r * 0.3, cy - r * 0.1], fill=TREE_HI)
        elif kind == "tram":
            x0, y0 = a
            x1, y1 = x0 + 32, y0 + 2.6
            for o, uv, w, lit in box_faces(x0, y0 - 1.3, x1, y1 - 1.3):
                quad(d, (o, uv), 0, w, 0.3, 3.4, shade(TRAM, lit * 1.1))
                for c in range(int(w / 2.2)):
                    quad(d, (o, uv), c * 2.2 + 0.4, c * 2.2 + 1.8, 1.4, 2.8, shade((60, 70, 78), lit * 1.2))
            fill(d, [P(x0, y0 - 1.3, 3.4), P(x1, y0 - 1.3, 3.4), P(x1, y1 - 1.3, 3.4), P(x0, y1 - 1.3, 3.4)], TRAM)
        else:
            x0, y0, i, j = a
            r2 = random.Random(i * 97 + j * 13)
            x1, y1 = x0 + BLK, y0 + BLK
            n = r2.choice([5, 6, 6, 6, 7, 8])
            wall = r2.choice(walls)
            has_tower = r2.random() < 0.82
            side = r2.choice([32.0, 36.0, 40.0, 44.0])
            court_ground(d, r2, x0, y0, x1, y1)
            if has_tower:
                nt = r2.choice([10, 12, 14, 16, 18, 20, 20])
                nt = max(nt, int(side * 1.0 / FL))
                nt = min(nt, int(side * 2.0 / FL))
                k += 1
                plaster = r2.choice([OCHRE, RUST, CLAY]) if k % 3 == 0 else None
                tower(d, r2, x1 - side, y1 - side, side, nt, plaster, r2.choice([0, 1]))
                wing(d, r2, x0 + DEEP, y1 - DEEP, x1 - side, y1, n, wall)       # far wing, +y edge
                wing(d, r2, x1 - DEEP, y0 + DEEP, x1, y1 - side, n, wall)       # far wing, +x edge
            else:
                wing(d, r2, x0 + DEEP, y1 - DEEP, x1, y1, n, wall)
                wing(d, r2, x1 - DEEP, y0 + DEEP, x1, y1 - DEEP, n, wall)
            wing(d, r2, x0, y0 + DEEP, x0 + DEEP, y1, n, wall)                    # near wing, -x edge
            wing(d, r2, x0, y0, x1, y0 + DEEP, n, r2.choice(walls))               # near wing, -y edge
    im.resize((W, H), Image.LANCZOS).save(f"{OUT}/qosqo_tower_oblique.png", optimize=True)


# ---------------------------------------------------------------- elevation
def draw_elevation():
    im = Image.new("RGB", (W * S, H * S), SKY)
    d = ImageDraw.Draw(im)
    k, gy = 10.0, 1290.0
    rng = random.Random(4)

    def rect(x0, z0, x1, z1, c):
        d.rectangle([x0 * S, (gy - z1 * k) * S, x1 * S, (gy - z0 * k) * S], fill=c)

    def tz(xc, z0, wb, wt, h, c):
        d.polygon([((xc - wb / 2 * k) * S, (gy - z0 * k) * S), ((xc + wb / 2 * k) * S, (gy - z0 * k) * S),
                   ((xc + wt / 2 * k) * S, (gy - (z0 + h) * k) * S), ((xc - wt / 2 * k) * S, (gy - (z0 + h) * k) * S)],
                  fill=c)

    def block(x, w_m, n, wall):
        x1 = x + w_m * k
        h = n * FL
        rect(x, 0, x1, h, wall)
        rect(x, h - 0.8, x1, h, STONE)
        cols = int(w_m / rng.choice([2.8, 3.4, 4.2]))
        for fl in range(n):
            for c in range(cols):
                xc = x + (c + 0.5) * w_m / cols * k
                if fl == 0:
                    if c % 3 == 1:
                        tz(xc, 0, 2.4, 1.8, 2.9, WIN)
                    continue
                tz(xc, fl * FL + 0.9, 1.2, 0.85, 1.6, pane(rng))
        for _ in range(int(w_m / 8)):
            cx = rng.uniform(x + 2 * k, x1 - 2 * k)
            r = rng.uniform(1.2, 2.0) * k
            d.ellipse([(cx - r) * S, (gy - (h + 1.6) * k - r) * S, (cx + r) * S, (gy - (h + 1.6) * k + r) * S], fill=TREE)
        return x1

    def twr(x, side, n, plaster):
        x1 = x + side * k
        h = n * FL
        up0 = n - max(3, n // 3) if plaster else n
        st = win_style(rng)
        stone = shade(STONE, st["tone"])
        rect(x, 0, x1, h, stone)
        zz = 2 * FL
        while zz < up0 * FL:
            zz += rng.uniform(0.55, 0.95)
            rect(x, zz, x1, zz + 0.1, shade(stone, 0.92))
        for _ in range(rng.randint(3, 7)):  # rain streaks
            sx = rng.uniform(x + k, x1 - 2 * k)
            sz = rng.uniform(3 * FL, h - 2)
            rect(sx, sz - rng.uniform(4, 12), sx + rng.uniform(0.3, 0.8) * k, sz, shade(stone, 0.9))
        if plaster:
            rect(x, up0 * FL, x1, h, plaster)
            rect(x, up0 * FL - 0.25, x1, up0 * FL + 0.35, STONE)
        rect(x, h - 0.9, x1, h, shade(STONE, 1.05))
        rect(x, 0, x1, 2 * FL, FOOT)
        u = x
        while u < x1:
            du = rng.uniform(1.4, 2.6) * k
            vm = rng.uniform(1.8, 4.6)
            d.line([(u * S, gy * S), (u * S, (gy - vm * k) * S)], fill=JOINT, width=S)
            d.line([(u * S, (gy - vm * k) * S), ((u + du) * S, (gy - (vm + rng.uniform(-0.5, 0.5)) * k) * S)],
                   fill=JOINT, width=S)
            d.line([(u * S, (gy - vm * k) * S), (u * S, (gy - 2 * FL * k) * S)], fill=JOINT, width=S)
            u += du
        xc = (x + x1) / 2
        tz(xc, 0, 4.6, 3.6, 5.2, shade(FOOT, 0.7))
        tz(xc, 0, 3.4, 2.6, 4.6, WIN)
        courts = set()
        f = 4
        while f + 2 < n - 1:
            courts.update((f, f + 1))
            rect(x + 3 * k, f * FL, x1 - 3 * k, (f + 2) * FL, COURT_SH)
            rect(x + 3 * k, f * FL, x1 - 3 * k, f * FL + 1.1, STONE)
            for _ in range(int(side / 5)):
                cx = rng.uniform(x + 5 * k, x1 - 5 * k)
                r = rng.uniform(1.4, 2.1) * k
                cy = gy - (f * FL + 3.2) * k
                d.ellipse([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], fill=TREE)
            # laundry line in the court
            d.line([((x + 6 * k) * S, (gy - (f * FL + 4.6) * k) * S), ((x + 14 * k) * S, (gy - (f * FL + 4.6) * k) * S)],
                   fill=(220, 214, 200), width=S * 2)
            f += 5
        cols = max(4, int(side / st["pitch"]))
        z = st["s"]
        for fl in range(2, n):
            if fl in courts:
                continue
            for c in range(cols):
                if st["pair"] and c % 3 == 2:
                    continue
                xc = x + (c + 0.5 + (0.35 if st["pair"] and c % 3 == 0 else 0)) * side / cols * k
                tz(xc, fl * FL + st["sill"], 1.4 * z, 1.0 * z, 1.75 * z, FRAME)
                tz(xc, fl * FL + st["sill"] + 0.05, 1.15 * z, 0.8 * z, 1.6 * z, pane(rng))
        for _ in range(int(side / 6)):
            cx = rng.uniform(x + 2 * k, x1 - 2 * k)
            r = rng.uniform(1.3, 2.2) * k
            d.ellipse([(cx - r) * S, (gy - (h + 1.8) * k - r) * S, (cx + r) * S, (gy - (h + 1.8) * k + r) * S], fill=TREE)
        rect(xc + 4 * k, h, xc + 6.6 * k, h + 2.4, TANK)
        return x1

    # far haze row of towers
    x = -20.0
    while x < W:
        s = rng.choice([32, 36, 40])
        n = rng.choice([12, 14, 16, 18])
        rect(x, 0, x + s * k * 0.5, n * FL * 0.8 + 20, mix(STONE, SKY, 0.6))
        x += s * k * 0.5 + rng.choice([30, 50, 70])
    x = 10.0
    x = block(x, 22, 6, OCHRE) + 2 * k
    x = twr(x, 40, 12, None) + 2 * k
    x = block(x, 22, 6, STONE) + 18 * k
    x = twr(x, 36, 20, RUST) + 2 * k
    x = block(x, 24, 7, PINK) + 2 * k
    x = twr(x, 44, 16, None) + 2 * k
    x = block(x, 20, 6, STONE)
    rect(0, -20, W, 0, PAVE)
    im.resize((W, H), Image.LANCZOS).save(f"{OUT}/qosqo_tower_elevation.png", optimize=True)


draw_oblique()
draw_elevation()
