"""Code-drawn Templo Mayor references (16 Nov 2026, Mexica keeper). Plain colours, no text, numbers or letters.

  tm_west_elevation.png   the pyramid seen square from the west plaza, to scale (18 px per metre)
  tm_precinct_oblique.png the whole walled precinct as a drone sees it, true orthographic projection from the
                          west-south-west, 40 degrees down (4.1 px per metre)

Canon form (canon/mexica/city_kit.md L1, docs/canon/mexica.md): ONE platform of FOUR stepped stages, each 8.25 m high
with battered faces (3.5 m in) and a 4 m terrace, 100 m north-south by 90 m east-west at the foot, summit 48 by 38 m at
33 m; TWO parallel stairs side by side on the west face (14 m each, outer balustrades 2 m, one shared central balustrade
3 m), at 45 degrees from the plaza 7 m out from the foot to the summit edge; two shrine houses on the one summit, one
over the head of each stair, 16 m wide and deep, walls 6 m with a door framed in the god's colour, a roof 6 m with
slightly leaning sides and a flat cap, vertical stripes: Tlaloc blue and white on the north (left from the west),
Huitzilopochtli red and white on the south (right); top of the roofs 45 m, three times the 3-5 storey roofs. Round
Ehecatl temple on the axis, its centre 63 m west of the stair foot: two round steps (24 m, 20 m, 3 m high), a white drum
7.2 m across and 4 m high with its doorway and a small stair on the east, facing the platform, under a tall
steep pointed cone 7 m high in light red ochre (smooth, no thatch), 13 m in all. Serpent wall: low basalt wall round
the north, east and south sides of the platform, open to the plaza. Precinct wall: square 350 m, plain, 5 m, gates west
(on the axis), north and south. Two long one-storey colonnades of square red piers on the north and south sides of the
plaza (calmecac; blood house and day-count readers), a low hall behind the platform. Outside: a 20 m street, then
courtyard blocks of 3-5 storeys (11-17 m) in house lots, wall to wall. No towers. People: the public at the stair foot,
only priests (black) on the stairs and the summit.

Usage: python3 -I draw_refs.py <out_dir>"""
import math
import random
import sys
from PIL import Image, ImageDraw

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
S = 2  # supersampling
W, H = 2400, 1350

SKY = (164, 180, 196)
WHITE = (250, 248, 241)
WHITE_TOP = (214, 211, 203)
WHITE_SIDE = (176, 174, 168)
STEP_LINE = (150, 148, 142)
BAL = (226, 222, 212)
BAL_EDGE = (96, 94, 90)
EDGE = (120, 118, 112)
BLUE = (38, 98, 176)
RED = (186, 40, 36)
DOOR = (28, 26, 26)
PLAZA = (168, 160, 146)
PLAZA_LINE = (156, 148, 134)
STREET = (120, 116, 110)
CONE = (92, 38, 32)
BASALT = (70, 74, 68)
OCHRE = (176, 84, 62)
CREAM = (222, 206, 172)
TURQ = (70, 150, 146)
COURT = (88, 120, 74)
PIER = (150, 62, 48)
HALL = (226, 214, 190)
HAZE = (190, 192, 194)
PRIEST = (20, 20, 22)
PRIEST_LEG = (226, 214, 190)
CLOTHES = [(232, 222, 198), (176, 84, 62), (62, 150, 146), (54, 58, 92), (232, 222, 198), (198, 150, 60)]
SKIN = (128, 88, 62)


def mix(c, t, k):
    return tuple(int(a + (b - a) * k) for a, b in zip(c, t))


def shade(c, k):
    return tuple(int(a * k) for a in c)


def canvas(bg):
    im = Image.new("RGB", (W * S, H * S), bg)
    return im, ImageDraw.Draw(im)


def save(im, name):
    im.resize((W, H), Image.LANCZOS).save(f"{OUT}/{name}.png", optimize=True)


def poly(d, pts, fill, outline=None, width=0):
    d.polygon([(x * S, y * S) for x, y in pts], fill=fill)
    if outline and width:
        q = [(x * S, y * S) for x, y in pts]
        d.line(q + [q[0]], fill=outline, width=int(width * S), joint="curve")


def line(d, pts, fill, width):
    d.line([(x * S, y * S) for x, y in pts], fill=fill, width=max(1, int(round(width * S))))


def ell(d, cx, cy, rx, ry, fill):
    d.ellipse([(cx - rx) * S, (cy - ry) * S, (cx + rx) * S, (cy + ry) * S], fill=fill)


def figure(d, x, foot, h, body, legs=None):
    """Small standing person: head, robe, legs. x, foot in px; h = height in px."""
    legs = legs or body
    hw = h * 0.13
    ell(d, x, foot - h * 0.9, h * 0.075, h * 0.085, SKIN)
    poly(d, [(x - hw * 0.8, foot - h * 0.8), (x + hw * 0.8, foot - h * 0.8), (x + hw, foot - h * 0.32),
             (x - hw, foot - h * 0.32)], body)
    poly(d, [(x - hw * 0.6, foot - h * 0.33), (x + hw * 0.6, foot - h * 0.33), (x + hw * 0.55, foot),
             (x - hw * 0.55, foot)], legs)


# ---------------------------------------------------------------- canon geometry (metres)
STAGES = [  # (N half-width bottom, top, E half-depth bottom, top, z0, z1)
    (50.0, 46.5, 45.0, 41.5, 0.0, 8.25),
    (42.5, 39.0, 37.5, 34.0, 8.25, 16.5),
    (35.0, 31.5, 30.0, 26.5, 16.5, 24.75),
    (27.5, 24.0, 22.5, 19.0, 24.75, 33.0),
]
SUMMIT_Z = 33.0
STAIR_FOOT_E, STAIR_TOP_E = -52.0, -19.0
# stair bands across N (north = +): outer balustrade, Tlaloc stair, central balustrade, Huitzilopochtli stair, outer
BANDS = [(17.5, 15.5, "bal"), (15.5, 1.5, "stair"), (1.5, -1.5, "bal"), (-1.5, -15.5, "stair"), (-15.5, -17.5, "bal")]
SHRINES = [(9.5, BLUE), (-9.5, RED)]  # centre N, colour (Tlaloc north, Huitzilopochtli south)
SHRINE_HW, SHRINE_E0, SHRINE_E1 = 8.0, -17.0, -1.0
WALL_Z, ROOF_Z = 39.0, 45.0


# ================================================================ 1. west elevation
def draw_elevation():
    im, d = canvas(SKY)
    k, cx, gy = 18.0, 1200.0, 1190.0
    X = lambda n: cx - n * k  # north (+N) is LEFT when looking east
    Y = lambda z: gy - z * k
    rng = random.Random(7)

    # far Island fabric behind (3-5 storeys, 11-17 m), hazed
    x = -40.0
    cols = [OCHRE, CREAM, TURQ, OCHRE, CREAM]
    i = 0
    while x < W + 40:
        w = rng.choice([150, 190, 230])
        z = rng.choice([11.5, 13.5, 15.5, 17.0])
        c = mix(cols[i % 5], SKY, 0.55)
        i += 1
        poly(d, [(x, Y(z)), (x + w, Y(z)), (x + w, gy), (x, gy)], c)
        for r in range(int(z / 3.4)):
            yy = Y(3.4 * r + 2.6)
            for xx in range(int(x) + 14, int(x + w) - 20, 30):
                poly(d, [(xx, yy), (xx + 13, yy), (xx + 13, yy + 18), (xx, yy + 18)], mix(c, (60, 50, 44), 0.35))
        x += w

    # plaza
    poly(d, [(0, gy), (W, gy), (W, H), (0, H)], PLAZA)
    for yy in range(int(gy) + 30, H, 34):
        line(d, [(0, yy), (W, yy)], PLAZA_LINE, 2)

    # four stages: battered faces, a shadow line under each terrace edge
    for nb, nt, _, _, z0, z1 in STAGES:
        poly(d, [(X(nb), Y(z0)), (X(-nb), Y(z0)), (X(-nt), Y(z1)), (X(nt), Y(z1))], WHITE, EDGE, 2)
        line(d, [(X(nt), Y(z1) + 3), (X(-nt), Y(z1) + 3)], WHITE_SIDE, 6)
        line(d, [(X(nb), Y(z0)), (X(nt), Y(z1))], EDGE, 3)
        line(d, [(X(-nb), Y(z0)), (X(-nt), Y(z1))], EDGE, 3)

    # the stair block: two stairs and three balustrades, ground to summit
    for n0, n1, kind in BANDS:
        if kind == "stair":
            poly(d, [(X(n0), Y(0)), (X(n1), Y(0)), (X(n1), Y(SUMMIT_Z)), (X(n0), Y(SUMMIT_Z))], WHITE)
            z = 0.3
            while z < SUMMIT_Z - 0.01:
                line(d, [(X(n0), Y(z)), (X(n1), Y(z))], STEP_LINE, 2.2)
                z += 0.3
        else:
            top = SUMMIT_Z + 1.2
            poly(d, [(X(n0), Y(0)), (X(n1), Y(0)), (X(n1), Y(top)), (X(n0), Y(top))], BAL, BAL_EDGE, 3)
    # summit edge
    line(d, [(X(24), Y(SUMMIT_Z)), (X(-24), Y(SUMMIT_Z))], EDGE, 3)

    # two shrine houses, one over the head of each stair
    for nc, col in SHRINES:
        a, b = nc + SHRINE_HW, nc - SHRINE_HW
        poly(d, [(X(a), Y(SUMMIT_Z)), (X(b), Y(SUMMIT_Z)), (X(b), Y(WALL_Z)), (X(a), Y(WALL_Z))], WHITE, EDGE, 2)
        # door frame in the god's colour, dark doorway facing west
        poly(d, [(X(nc + 2.6), Y(SUMMIT_Z)), (X(nc - 2.6), Y(SUMMIT_Z)), (X(nc - 2.6), Y(SUMMIT_Z + 5.0)),
                 (X(nc + 2.6), Y(SUMMIT_Z + 5.0))], col)
        poly(d, [(X(nc + 1.8), Y(SUMMIT_Z)), (X(nc - 1.8), Y(SUMMIT_Z)), (X(nc - 1.8), Y(SUMMIT_Z + 4.3)),
                 (X(nc + 1.8), Y(SUMMIT_Z + 4.3))], DOOR)
        # eave band, then the tall roof: inward-leaning sides, flat top, vertical stripes colour / white
        poly(d, [(X(a), Y(WALL_Z)), (X(b), Y(WALL_Z)), (X(b), Y(WALL_Z + 0.8)), (X(a), Y(WALL_Z + 0.8))], col)
        z0, z1, h0, h1 = WALL_Z + 0.8, ROOF_Z - 0.8, SHRINE_HW, SHRINE_HW - 0.8
        n = 5
        for j in range(n):
            f0, f1 = j / n, (j + 1) / n
            pb = lambda f: nc + h0 - 2 * h0 * f
            pt = lambda f: nc + h1 - 2 * h1 * f
            poly(d, [(X(pb(f0)), Y(z0)), (X(pb(f1)), Y(z0)), (X(pt(f1)), Y(z1)), (X(pt(f0)), Y(z1))],
                 col if j % 2 == 0 else WHITE)
        poly(d, [(X(nc + h0), Y(z0)), (X(nc - h0), Y(z0)), (X(nc - h1), Y(z1)), (X(nc + h1), Y(z1))], None, EDGE, 2)
        poly(d, [(X(nc + h1), Y(z1)), (X(nc - h1), Y(z1)), (X(nc - h1), Y(ROOF_Z)), (X(nc + h1), Y(ROOF_Z))], col, EDGE, 2)

    # people to scale (1.55-1.8 m): the public at the stair foot, priests in black on the stairs
    fx = rng.sample([v * 0.9 for v in range(-30, 31)], 26)
    for n in sorted(fx):
        h = rng.uniform(1.55, 1.8) * k
        figure(d, X(n), gy + rng.uniform(4, 40), h, rng.choice(CLOTHES), rng.choice([(232, 222, 198), (54, 58, 92)]))
    for n, z in [(8.0, 11.4), (-9.5, 21.6), (-6.0, 4.2)]:
        figure(d, X(n), Y(z), 1.72 * k, PRIEST, PRIEST_LEG)
    figure(d, X(20.5), Y(SUMMIT_Z), 1.7 * k, PRIEST, PRIEST_LEG)
    save(im, "tm_west_elevation")


# ================================================================ 2. precinct, high oblique
TH = math.radians(15)  # camera looks 15 deg north of east (it stands west-south-west)
EL = math.radians(40)  # looking 40 deg down
DE, DN = math.cos(TH), math.sin(TH)
RE, RN = math.sin(TH), -math.cos(TH)  # screen-right vector (towards south-east)
SC = 4.1
OX, OY = 1250.0, 690.0


def P(e, n, z=0.0):
    depth = e * DE + n * DN
    return OX + SC * (e * RE + n * RN), OY - SC * (depth * math.sin(EL) + z * math.cos(EL))


def depth(e, n):
    return e * DE + n * DN


def haze(c, e, n):
    k = max(0.0, min(0.55, (depth(e, n) - 160) / 520))
    return mix(c, HAZE, k)


class Obj:
    def __init__(self, e0, e1, n0, n1, fn, zmax=0.0):
        self.e0, self.e1, self.n0, self.n1, self.fn = e0, e1, n0, n1, fn
        pts = [P(e, n, z) for e in (e0, e1) for n in (n0, n1) for z in (0, zmax)]
        self.bb = (min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts))
        self.dep = depth((e0 + e1) / 2, (n0 + n1) / 2)


def box_faces(d, e0, e1, n0, n1, z0, z1, col, top=None, west=None, south=None, outline=None):
    """Visible faces of an axis-aligned box from the WSW camera: south, west, top."""
    hz = lambda c: haze(c, (e0 + e1) / 2, (n0 + n1) / 2)
    poly(d, [P(e0, n0, z0), P(e1, n0, z0), P(e1, n0, z1), P(e0, n0, z1)], hz(south or shade(col, 0.72)))
    poly(d, [P(e0, n0, z0), P(e0, n1, z0), P(e0, n1, z1), P(e0, n0, z1)], hz(west or shade(col, 0.88)))
    poly(d, [P(e0, n0, z1), P(e1, n0, z1), P(e1, n1, z1), P(e0, n1, z1)], hz(top or col))
    if outline:
        for a, b in [((e0, n0, z1), (e1, n0, z1)), ((e0, n0, z1), (e0, n1, z1)), ((e0, n0, z0), (e0, n0, z1))]:
            line(d, [P(*a), P(*b)], outline, 1.5)


def frustum(d, nb, nt, eb, et, z0, z1, west, south, top, outline):
    poly(d, [P(-eb, -nb, z0), P(eb, -nb, z0), P(et, -nt, z1), P(-et, -nt, z1)], south)
    poly(d, [P(-eb, -nb, z0), P(-eb, nb, z0), P(-et, nt, z1), P(-et, -nt, z1)], west)
    poly(d, [P(-et, -nt, z1), P(et, -nt, z1), P(et, nt, z1), P(-et, nt, z1)], top)
    for a, b in [((-eb, -nb, z0), (-et, -nt, z1)), ((-et, -nt, z1), (-et, nt, z1)), ((-et, -nt, z1), (et, -nt, z1))]:
        line(d, [P(*a), P(*b)], outline, 1.6)


def west_profile():
    """Stepped west face of the platform from summit down to the foot: list of (e, z)."""
    pts = []
    for nb, nt, eb, et, z0, z1 in reversed(STAGES):
        pts += [(-et, z1), (-eb, z0)]
    return pts


def draw_pyramid(d):
    for nb, nt, eb, et, z0, z1 in STAGES:
        frustum(d, nb, nt, eb, et, z0, z1, WHITE, WHITE_SIDE, WHITE_TOP, EDGE)
    # the stair block: south side face down to the stepped profile, then the slope
    n_s = -17.5
    side = [(STAIR_FOOT_E, 0.0), (STAIR_TOP_E, SUMMIT_Z)] + west_profile()[1:]
    poly(d, [P(e, n_s, z) for e, z in side], WHITE_SIDE, EDGE, 1.4)
    for n0, n1, kind in BANDS:
        if kind == "stair":
            poly(d, [P(STAIR_FOOT_E, n0, 0), P(STAIR_FOOT_E, n1, 0), P(STAIR_TOP_E, n1, SUMMIT_Z),
                     P(STAIR_TOP_E, n0, SUMMIT_Z)], WHITE)
            z = 0.9
            while z < SUMMIT_Z - 0.2:
                e = STAIR_FOOT_E + z
                line(d, [P(e, n0, z), P(e, n1, z)], STEP_LINE, 1.3)
                z += 0.9
    for n0, n1, kind in BANDS:
        if kind == "bal":
            r = 0.9
            a = [P(STAIR_FOOT_E, n1, r), P(STAIR_TOP_E, n1, SUMMIT_Z + r + 0.6)]
            poly(d, [P(STAIR_FOOT_E, n1, 0), P(STAIR_TOP_E, n1, SUMMIT_Z)] + a[::-1], WHITE_SIDE)
            poly(d, [P(STAIR_FOOT_E, n0, r), P(STAIR_FOOT_E, n1, r), P(STAIR_TOP_E, n1, SUMMIT_Z + r + 0.6),
                     P(STAIR_TOP_E, n0, SUMMIT_Z + r + 0.6)], BAL, BAL_EDGE, 1.2)
    # priests in black on the stairs and at a shrine door (only priests climb)
    for n, z in [(8.0, 11.0), (-9.0, 22.0), (-5.0, 4.0)]:
        x, y = P(STAIR_FOOT_E + z, n, z)
        figure(d, x, y, 7.5, PRIEST, PRIEST_LEG)
    # two shrine houses (Tlaloc, north, drawn first: it is farther)
    for nc, col in SHRINES:
        a, b = nc - SHRINE_HW, nc + SHRINE_HW
        box_faces(d, SHRINE_E0, SHRINE_E1, a, b, SUMMIT_Z, WALL_Z, WHITE, top=WHITE_TOP, west=WHITE, south=WHITE_SIDE,
                  outline=EDGE)
        x0, y0 = P(SHRINE_E0, nc + 1.8, SUMMIT_Z)
        x1, y1 = P(SHRINE_E0, nc - 1.8, SUMMIT_Z + 4.3)
        poly(d, [P(SHRINE_E0, nc + 2.5, SUMMIT_Z), P(SHRINE_E0, nc - 2.5, SUMMIT_Z),
                 P(SHRINE_E0, nc - 2.5, SUMMIT_Z + 5), P(SHRINE_E0, nc + 2.5, SUMMIT_Z + 5)], col)
        poly(d, [P(SHRINE_E0, nc + 1.7, SUMMIT_Z), P(SHRINE_E0, nc - 1.7, SUMMIT_Z),
                 P(SHRINE_E0, nc - 1.7, SUMMIT_Z + 4.3), P(SHRINE_E0, nc + 1.7, SUMMIT_Z + 4.3)], DOOR)
        # roof: tall frustum with vertical stripes on the west and south faces
        box_faces(d, SHRINE_E0, SHRINE_E1, a, b, WALL_Z, WALL_Z + 0.8, col)
        z0, z1, ib, it = WALL_Z + 0.8, ROOF_Z - 0.8, 0.0, 0.8
        e0b, e1b, n0b, n1b = SHRINE_E0 + ib, SHRINE_E1 - ib, a + ib, b - ib
        e0t, e1t, n0t, n1t = SHRINE_E0 + it, SHRINE_E1 - it, a + it, b - it
        m = 5
        for j in range(m):  # south face, along E
            f0, f1 = j / m, (j + 1) / m
            L = lambda f, lo, hi: lo + (hi - lo) * f
            c = col if j % 2 == 0 else WHITE
            poly(d, [P(L(f0, e0b, e1b), n0b, z0), P(L(f1, e0b, e1b), n0b, z0), P(L(f1, e0t, e1t), n0t, z1),
                     P(L(f0, e0t, e1t), n0t, z1)], shade(c, 0.78))
        for j in range(m):  # west face, along N
            f0, f1 = j / m, (j + 1) / m
            L = lambda f, lo, hi: lo + (hi - lo) * f
            c = col if j % 2 == 0 else WHITE
            poly(d, [P(e0b, L(f0, n0b, n1b), z0), P(e0b, L(f1, n0b, n1b), z0), P(e0t, L(f1, n0t, n1t), z1),
                     P(e0t, L(f0, n0t, n1t), z1)], c)
        box_faces(d, e0t, e1t, n0t, n1t, z1, ROOF_Z, col)
        for p, q in [((e0b, n0b, z0), (e0t, n0t, z1)), ((e0t, n0t, z1), (e0t, n1t, z1)), ((e0t, n0t, z1), (e1t, n0t, z1))]:
            line(d, [P(*p), P(*q)], EDGE, 1.4)


def hull(pts):
    pts = sorted(set(pts))
    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, hi = [], []
    for p in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(hi) >= 2 and cross(hi[-2], hi[-1], p) <= 0: hi.pop()
        hi.append(p)
    return lo[:-1] + hi[:-1]


def draw_ehecatl(d, ec, nc):
    """Round stepped base (2 x 1 m), low white drum (7.2 m across, 4 m high, doorway on the east facing the platform,
    a small stair up the east side of the base), a tall steep pointed cone 7 m high: 13 m in all, smaller than a shrine."""
    def disc(r, z0, z1, top, side):
        x0, y0 = P(ec, nc, z0)
        x1, y1 = P(ec, nc, z1)
        rx, ry = r * SC, r * SC * math.sin(EL)
        ell(d, x0, y0, rx, ry, side)
        poly(d, [(x0 - rx, y0), (x0 + rx, y0), (x1 + rx, y1), (x1 - rx, y1)], side)
        ell(d, x1, y1, rx, ry, top)
    # east stair (behind the drum from this camera): ground 4 m beyond the base edge up to the door sill at 2 m
    e_lo, e_hi, w = ec + 9.5, ec + 3.4, 1.6
    poly(d, [P(e_lo, nc - w, 0), P(e_lo, nc + w, 0), P(e_hi, nc + w, 2.0), P(e_hi, nc - w, 2.0)], WHITE, EDGE, 1.0)
    poly(d, [P(e_lo, nc - w, 0), P(e_hi, nc - w, 2.0), P(e_hi, nc - w, 0)], WHITE_SIDE)
    disc(7.0, 0, 1.0, WHITE_TOP, WHITE_SIDE)
    disc(5.6, 1.0, 2.0, WHITE_TOP, WHITE_SIDE)
    # east doorway: drawn on the drum's far side, so it is hidden here by the drum itself (kept for the record)
    disc(3.6, 2.0, 6.0, WHITE, (222, 219, 210))
    # tall pointed cone, light red ochre, shaded by facet, dark outline so the apex reads
    x1, y1 = P(ec, nc, 6.0)
    xa, ya = P(ec, nc, 13.0)
    rx, ry = 4.0 * SC, 4.0 * SC * math.sin(EL)
    m = 72
    rim = [(x1 + rx * math.cos(2 * math.pi * i / m), y1 + ry * math.sin(2 * math.pi * i / m)) for i in range(m)]
    lo_c, hi_c = (132, 70, 54), (214, 140, 108)
    for i in sorted(range(m), key=lambda i: math.sin(2 * math.pi * (i + 0.5) / m)):
        t = 2 * math.pi * (i + 0.5) / m
        lit = max(0.0, -math.cos(t - 0.5))
        poly(d, [(xa, ya), rim[i], rim[(i + 1) % m]], mix(lo_c, hi_c, lit))
    h = hull(rim + [(xa, ya)])
    line(d, h + [h[0]], (48, 26, 22), 1.6)
    line(d, [rim[i] for i in range(0, m // 2 + 1)], (48, 26, 22), 1.2)  # front eave edge


def draw_precinct():
    im, d = canvas(HAZE)
    rng = random.Random(11)
    # ground: the whole Island floor as street, the precinct as plaza paving
    poly(d, [P(-700, -700), P(700, -700), P(700, 700), P(-700, 700)], STREET)
    PE0, PE1, PN0, PN1 = -230.0, 120.0, -175.0, 175.0
    poly(d, [P(PE0, PN0), P(PE1, PN0), P(PE1, PN1), P(PE0, PN1)], PLAZA)
    for e in range(int(PE0) + 10, int(PE1), 10):
        line(d, [P(e, PN0), P(e, PN1)], PLAZA_LINE, 1)

    objs = []
    # Island fabric: courtyard blocks 3-5 storeys, wall to wall, around a 20 m street ring
    def ints_out(start, step_sign, n):
        return [tuple(sorted((start + step_sign * 66 * i, start + step_sign * (66 * i + 56)))) for i in range(n)]

    def ints_mid(a, b, n):
        w = (b - a - 10 * (n - 1)) / n
        return [(a + i * (w + 10), a + i * (w + 10) + w) for i in range(n)]
    E_w, E_m, E_e = ints_out(-250, -1, 6), ints_mid(-240, 130, 6), ints_out(140, 1, 6)
    N_s, N_m, N_n = ints_out(-195, -1, 6), ints_mid(-185, 185, 6), ints_out(195, 1, 6)
    for ei in E_w + E_m + E_e:
        for ni in N_s + N_m + N_n:
            if ei in E_m and ni in N_m:
                continue
            e0, e1 = ei
            n0, n1 = ni
            poly(d, [P(e0, n0), P(e1, n0), P(e1, n1), P(e0, n1)], haze(COURT, (e0 + e1) / 2, (n0 + n1) / 2))
            dpt = 14
            parts = [(e0, e1, n1 - dpt, n1), (e0, e1, n0, n0 + dpt), (e0, e0 + dpt, n0 + dpt, n1 - dpt),
                     (e1 - dpt, e1, n0 + dpt, n1 - dpt)]
            for (a0, a1, b0, b1) in parts:
                # split long sides into house lots of their own colour and height
                lots = []
                if a1 - a0 > b1 - b0:
                    cuts = sorted(rng.sample(range(int(a0) + 14, int(a1) - 14), 1)) if a1 - a0 > 40 else []
                    xs = [a0] + cuts + [a1]
                    lots = [(xs[i], xs[i + 1], b0, b1) for i in range(len(xs) - 1)]
                else:
                    lots = [(a0, a1, b0, b1)]
                for (l0, l1, m0, m1) in lots:
                    z = rng.choice([11.0, 12.5, 14.0, 15.5, 17.0])
                    c = rng.choices([OCHRE, CREAM, TURQ], [5, 3, 2])[0]
                    objs.append(Obj(l0, l1, m0, m1, (lambda l0=l0, l1=l1, m0=m0, m1=m1, z=z, c=c:
                                                      box_faces(d, l0, l1, m0, m1, 0, z, c, top=mix(c, WHITE, 0.25))), z))
    # precinct wall, 2 m thick, 5 m high; gates west (axis), north and south
    WZ = 5.0
    wc = (238, 232, 218)
    def wall(e0, e1, n0, n1):
        objs.append(Obj(e0, e1, n0, n1, lambda: box_faces(d, e0, e1, n0, n1, 0, WZ, wc, outline=EDGE), WZ))
    g = 9.0
    wall(PE0, PE0 + 2, PN0, -g); wall(PE0, PE0 + 2, g, PN1)
    wall(PE1 - 2, PE1, PN0, PN1)
    gx = -60.0
    wall(PE0 + 2, gx - g, PN1 - 2, PN1); wall(gx + g, PE1 - 2, PN1 - 2, PN1)
    wall(PE0 + 2, gx - g, PN0, PN0 + 2); wall(gx + g, PE1 - 2, PN0, PN0 + 2)
    # serpent wall: low basalt wall round the north, east and south sides of the platform
    SZ = 2.4
    def swall(e0, e1, n0, n1):
        objs.append(Obj(e0, e1, n0, n1, lambda: box_faces(d, e0, e1, n0, n1, 0, SZ, BASALT, top=(104, 108, 100)), SZ))
    swall(-48, 64, 62, 64.5); swall(-48, 64, -64.5, -62); swall(61.5, 64, -62, 62)
    # colonnades on the north and south sides of the plaza; low hall behind the platform
    def colonnade(e0, e1, n0, n1, z=6.0):
        def fn():
            box_faces(d, e0, e1, n0, n1, 0, z, HALL, top=(206, 196, 176))
            # square red piers along the south (visible) face, dark gaps between, flat lintel above
            e = e0 + 2
            poly(d, [P(e0, n0, 0), P(e1, n0, 0), P(e1, n0, z - 1.4), P(e0, n0, z - 1.4)], (60, 50, 44))
            while e < e1 - 2:
                poly(d, [P(e, n0, 0), P(e + 1.6, n0, 0), P(e + 1.6, n0, z - 1.4), P(e, n0, z - 1.4)], PIER)
                e += 6.0
            poly(d, [P(e0, n0, 0), P(e0, n1, 0), P(e0, n1, z), P(e0, n0, z)], shade(HALL, 0.88))
        objs.append(Obj(e0, e1, n0, n1, fn, z))
    colonnade(-205, -95, 128, 146)
    colonnade(-205, -95, -146, -128)
    objs.append(Obj(88, 104, -80, 80, lambda: box_faces(d, 88, 104, -80, 80, 0, 5.5, HALL, top=(206, 196, 176)), 5.5))
    # the platform (one composite) and the Ehecatl temple on the axis
    objs.append(Obj(STAIR_FOOT_E, 45, -50, 50, lambda: draw_pyramid(d), ROOF_Z))
    EC = -115.0
    def ehe_and_people():
        draw_ehecatl(d, EC, 0.0)
    objs.append(Obj(EC - 12, EC + 12, -12, 12, ehe_and_people, 13))
    # the public at the stair foot (a crowd on the paving, none on the stairs)
    def crowd():
        for _ in range(90):
            e = rng.uniform(-74, -54)
            n = rng.uniform(-22, 22)
            x, y = P(e, n)
            figure(d, x, y, 7.2, rng.choice(CLOTHES), rng.choice([(232, 222, 198), (54, 58, 92)]))
    objs.append(Obj(-74, -54, -22, 22, crowd, 2))

    # painter's order: behind before front; ties by depth
    def overlap(a, b):
        return not (a.bb[2] < b.bb[0] or b.bb[2] < a.bb[0] or a.bb[3] < b.bb[1] or b.bb[3] < a.bb[1])

    def behind(a, b):
        ab = a.e0 >= b.e1 - 1e-6 or a.n0 >= b.n1 - 1e-6
        ba = b.e0 >= a.e1 - 1e-6 or b.n0 >= a.n1 - 1e-6
        if ab and not ba:
            return True
        if ba and not ab:
            return False
        return a.dep > b.dep

    n = len(objs)
    succ = [[] for _ in range(n)]
    indeg = [0] * n
    for i in range(n):
        for j in range(i + 1, n):
            if overlap(objs[i], objs[j]):
                if behind(objs[i], objs[j]):
                    succ[i].append(j); indeg[j] += 1
                else:
                    succ[j].append(i); indeg[i] += 1
    ready = sorted([i for i in range(n) if indeg[i] == 0], key=lambda i: -objs[i].dep)
    order = []
    import heapq
    heap = [(-objs[i].dep, i) for i in ready]
    heapq.heapify(heap)
    while heap:
        _, i = heapq.heappop(heap)
        order.append(i)
        for j in succ[i]:
            indeg[j] -= 1
            if indeg[j] == 0:
                heapq.heappush(heap, (-objs[j].dep, j))
    left = [i for i in range(n) if i not in set(order)]
    order += sorted(left, key=lambda i: -objs[i].dep)
    for i in order:
        objs[i].fn()
    save(im, "tm_precinct_oblique")


if __name__ == "__main__":
    draw_elevation()
    draw_precinct()
