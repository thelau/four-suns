#!/usr/bin/env python3
"""Code-painted Templo Mayor reference layouts (22 Nov 2026), docs/08 "Technique on the shelf: code-painted geometry".

Matte volume studies of masses, stairs and heights only, for the Templo Mayor family jobs (reviews/render_queue_rules.json
"after" -> mexica:atlas_above_p5). Real pinhole cameras with a true horizon, a z-buffer over planar triangles, ONE sun
vector (shading and cast shadows from one shadow map), exponential haze by distance (the depth bands), rendered at 2x and
shrunk with Lanczos. No ink lines, no text, no people, no facade detail, no painterly effects.

World frame: metres, x east, y north, z up; origin = the middle of the platform's foot, plaza paving level (z = 0).

DIMENSION TABLE (every height and width used below; sources: canon/mexica/city_kit.md L1, s.3 and the dike datum table;
docs/canon/mexica.md "Templo Mayor massing" and "family key"; canon/mexica/city_plan.json; the 16 Nov drawings,
work/templo_mayor_refs/README.md, whose temple numbers are kept unchanged so old and new references agree)

| Element                         | Plan (m)                                     | Height (m, over the plaza)      |
|---------------------------------|----------------------------------------------|---------------------------------|
| Datum                           | plaza = city streets = 2,240 m               | 0                               |
| City canals (water)             | 6 m channel in some 10 m streets             | -2 (2,238 m)                    |
| Lake Texcoco (water)            | east of the dike, x > 3,050                  | -4 (2,236 m)                    |
| Texcoco dike                    | x 3,000-3,050, straight north-south          | crest +2 (2,242 m; 6 m over lake)|
| Platform foot                   | 100 N-S x 90 E-W (x -45..45, y -50..50)      | 0                               |
| Stages: FOUR, each turning all four corners, battered 3.5 m in over its height, 4 m terrace on every side   |||
|   stage 1                       | 100 x 90 -> 93 x 83                          | 0 - 8.25                        |
|   stage 2                       | 85 x 75 -> 78 x 68                           | 8.25 - 16.5                     |
|   stage 3                       | 70 x 60 -> 63 x 53                           | 16.5 - 24.75                    |
|   stage 4 (summit)              | 55 x 45 -> 48 x 38                           | 24.75 - 33                      |
| Two stairs, side by side, west  | each 14 wide; foot 7 m out (x -52), top at   | 0 -> 33 at 45 deg; 100 steps    |
|   face only                     | the summit edge (x -19)                      | of 0.33 rise x 0.33 run          |
| Balustrades                     | 2 (north) + 3 (shared, middle) + 2 (south)   | 1.0 over the nosings; stair     |
|                                 | stair block y -17.5..17.5                    | block = both shrines' width      |
| Shrine houses (2, on ONE summit)| 16 x 16 each, x -17..-1; Tlaloc y 1.5..17.5  | walls 33-39, band 39-39.8,      |
|                                 | (north, blue-white), Huitzilopochtli         | leaning striped roof 39.8-44.2, |
|                                 | y -17.5..-1.5 (south, red-white)             | cap to 45 (three times the      |
|                                 | doors 3.4 x 4.3 in a 5 x 5 colour frame, west| Island roofs, 11-17)            |
| Ehecatl temple                  | on the axis, centre x -115 (63 m before the  | steps 0-1 (r 7.0), 1-2 (r 5.6); |
|                                 | stair foot); door + small stair on the EAST  | drum r 3.6, 2-6; smooth red-    |
|                                 | (facing the platform)                        | ochre cone r 4.0, 6-13          |
| Serpent wall (basalt)           | round N, E, S of the platform only: y +-62..  | 2.4                             |
|                                 | 64.5 from x -48..64; east side x 61.5..64    |                                 |
| Precinct wall                   | square x -230..120, y -175..175, 2 thick;    | 5                               |
|                                 | gates 18 wide: west on the axis, north and    |                                 |
|                                 | south at x -60                                |                                 |
| Colonnades (calmecac; blood     | x -205..-95, y 128..146 and -146..-128;      | roof slab 5-6 on square red     |
|   house and day-count readers)  | back wall on the outer side                  | piers 1.6 m every 6 m           |
| Hall behind the platform        | x 88..104, y -80..80                         | 5.5                             |
| Ring street outside the wall    | 20 wide                                      | 0                               |
| The Island (district 1)         | x -5,000..3,000, y -9,000..1,500; courtyard  | 3-5 storeys: 11, 12.5, 14,      |
|                                 | blocks 56 x 56, streets 10, ring 14 deep     | 15.5, 17; NO towers             |
| Tlatelolco (district 2)         | x -2,500..3,000, y 1,500..6,200; T3 cluster  | T2 20-40; T3 towers 85-118      |
|                                 | round the market (0, 2,500)                  | (25-35 storeys)                 |
| Mainland (other districts)      | beyond the Island                            | T2 20-40; T1 clusters 85-118,   |
|                                 |                                              | a cluster about every 1 km      |
| Sun (one for every view)        | from 200 deg (SSW), 48 deg up                | terraces lit, south faces       |
|                                 |                                              | brightest, west faces mid, N/E  |
|                                 |                                              | faces in shade                  |

Why FOUR stages: docs/canon/mexica.md (family key ruling) and the passed key (atlas_above_p5, 81ce1b7d); the rule every
family scene carries: "each of the four stages turns every corner, stepped on all sides". Here every stage is a closed
frustum, so its terrace runs round all four sides and every corner steps; the stair block only sits in front of the
west face between y -17.5 and 17.5.

Views (all 3840 x 2160, 16:9; see README.md for the jobs each serves):
  drone_wsw    the key's own camera: 500 m up, 600 m back to the WSW, 40 deg down
  roof_wsw     a 5-storey roof garden across the west ring street, 255 m west of the platform, eye 19.5 m
  plaza_sw     eye level (1.6 m) in the west plaza, three-quarter from the south-west, 140 m from the stair foot
  plaza_nw     eye level (1.6 m) at the north colonnade, three-quarter from the north-west (the key's weak corner)
  stair_foot   eye level 30 m from the stair foot, looking up both stairs
  north_far    a high roof garden in Tlatelolco, 105 m up, 2.15 km north and 260 m west, looking south (lake side left)

Usage: python build_layout.py [view ...] [--ss 2] [--out DIR]
Needs numpy and Pillow only. Writes tm_<view>.png.
"""
import argparse
import math
import os
import random
import time

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))

# ------------------------------------------------------------------ colours (lit base tones, matte)
PLASTER = (240, 236, 226)      # lime plaster on the platform, stairs, shrines, Ehecatl drum
PLASTER_B = (236, 231, 219)
RISER_SHADE = (170, 166, 158)
TERRACE = (226, 219, 204)      # terrace floors: worn plaster, a shade warmer than the faces  # under-nosing shade band on each riser    # balustrades, a hair warmer so they part from the treads
BLUE = (44, 98, 172)
RED = (182, 46, 40)
DOOR = (34, 31, 30)
CONE = (196, 112, 88)          # light red ochre, smooth
BASALT = (82, 84, 78)
PWALL = (232, 226, 212)
PAVING = (190, 182, 166)
HALL = (226, 214, 190)
PIER = (150, 66, 52)
STREET = (138, 133, 124)
CANAL = (92, 110, 112)
LAKE = (168, 176, 168)         # milky grey-green
DIKE = (150, 146, 136)
COURT = (104, 128, 84)
GARDEN = (98, 124, 80)
OCHRE = (178, 88, 64)
CREAM = (224, 210, 178)
TURQ = (78, 154, 148)
TEZONTLE = (150, 70, 56)
SKY_TOP = (170, 186, 202)
HAZE = (208, 208, 203)

SUN_AZ, SUN_EL = 200.0, 48.0   # degrees: from the SSW, 48 up (one sun for every view)


def sun_vec():
    a, e = math.radians(SUN_AZ), math.radians(SUN_EL)
    return np.array([math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e)])


# ------------------------------------------------------------------ scene container
class Scene:
    def __init__(self):
        self.tris = []
        self.cols = []

    def tri(self, a, b, c, col):
        self.tris.append((a, b, c))
        self.cols.append(col)

    def quad(self, a, b, c, d, col):
        self.tri(a, b, c, col)
        self.tri(a, c, d, col)

    def poly(self, pts, col):  # convex planar polygon, fan
        for i in range(1, len(pts) - 1):
            self.tri(pts[0], pts[i], pts[i + 1], col)

    def box(self, x0, x1, y0, y1, z0, z1, col, top=None, sides=None):
        top = top or col
        s = sides or {}
        self.quad((x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1), top)
        self.quad((x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1), s.get("s", col))
        self.quad((x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1), s.get("n", col))
        self.quad((x0, y0, z0), (x0, y1, z0), (x0, y1, z1), (x0, y0, z1), s.get("w", col))
        self.quad((x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1), s.get("e", col))

    def frustum(self, xb0, xb1, yb0, yb1, xt0, xt1, yt0, yt1, z0, z1, col, top=True, top_col=None):
        B = [(xb0, yb0, z0), (xb1, yb0, z0), (xb1, yb1, z0), (xb0, yb1, z0)]
        T = [(xt0, yt0, z1), (xt1, yt0, z1), (xt1, yt1, z1), (xt0, yt1, z1)]
        for i in range(4):
            j = (i + 1) % 4
            self.quad(B[i], B[j], T[j], T[i], col)
        if top:
            self.quad(*T, top_col or col)

    def cylinder(self, cx, cy, r, z0, z1, col, seg=96, top=True):
        pts = [(cx + r * math.cos(2 * math.pi * i / seg), cy + r * math.sin(2 * math.pi * i / seg)) for i in range(seg)]
        for i in range(seg):
            (ax, ay), (bx, by) = pts[i], pts[(i + 1) % seg]
            self.quad((ax, ay, z0), (bx, by, z0), (bx, by, z1), (ax, ay, z1), col)
            if top:
                self.tri((cx, cy, z1), (ax, ay, z1), (bx, by, z1), col)

    def cone(self, cx, cy, r, z0, z1, col, seg=96):
        for i in range(seg):
            a0, a1 = 2 * math.pi * i / seg, 2 * math.pi * (i + 1) / seg
            self.tri((cx + r * math.cos(a0), cy + r * math.sin(a0), z0),
                     (cx + r * math.cos(a1), cy + r * math.sin(a1), z0), (cx, cy, z1), col)
            self.tri((cx, cy, z0), (cx + r * math.cos(a0), cy + r * math.sin(a0), z0),
                     (cx + r * math.cos(a1), cy + r * math.sin(a1), z0), col)

    def arrays(self):
        T = np.array(self.tris, dtype=np.float64)
        C = np.array(self.cols, dtype=np.float32)
        n = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0])
        ln = np.linalg.norm(n, axis=1, keepdims=True)
        ok = ln[:, 0] > 1e-12
        return T[ok], C[ok], (n[ok] / ln[ok])


# ------------------------------------------------------------------ the temple and precinct (dimension table)
STAGES = [  # x half bottom, y half bottom, x half top, y half top, z0, z1
    (45.0, 50.0, 41.5, 46.5, 0.0, 8.25),
    (37.5, 42.5, 34.0, 39.0, 8.25, 16.5),
    (30.0, 35.0, 26.5, 31.5, 16.5, 24.75),
    (22.5, 27.5, 19.0, 24.0, 24.75, 33.0),
]
SUMMIT = 33.0
FOOT_X, TOP_X = -52.0, -19.0
N_STEPS = 100
STAIRS = [(1.5, 15.5), (-15.5, -1.5)]
BALS = [(15.5, 17.5), (-1.5, 1.5), (-17.5, -15.5)]
SHRINES = [(1.5, 17.5, BLUE), (-17.5, -1.5, RED)]
SH_X0, SH_X1 = -17.0, -1.0
EHE_X = -115.0


def add_temple(S, steps=N_STEPS):
    for hx, hy, tx, ty, z0, z1 in STAGES:
        S.frustum(-hx, hx, -hy, hy, -tx, tx, -ty, ty, z0, z1, PLASTER, top_col=TERRACE if z1 < SUMMIT else PLASTER)
    rise = SUMMIT / steps
    run = (TOP_X - FOOT_X) / steps
    for y0, y1 in STAIRS:
        for i in range(steps):
            xa, xb = FOOT_X + i * run, FOOT_X + (i + 1) * run
            za, zb = i * rise, (i + 1) * rise
            zm = za + 0.3 * rise  # lower third of each riser: the shade under the nosing, baked as a tone
            S.quad((xa, y0, za), (xa, y1, za), (xa, y1, zm), (xa, y0, zm), RISER_SHADE)
            S.quad((xa, y0, zm), (xa, y1, zm), (xa, y1, zb), (xa, y0, zb), PLASTER)  # riser (faces west)
            S.quad((xa, y0, zb), (xb, y0, zb), (xb, y1, zb), (xa, y1, zb), PLASTER)  # tread
    bh = 1.0
    for y0, y1 in BALS:
        prof = [(FOOT_X, 0.0), (FOOT_X, bh), (TOP_X, SUMMIT + bh), (TOP_X, 0.0)]
        S.quad((FOOT_X, y0, bh), (FOOT_X, y1, bh), (TOP_X, y1, SUMMIT + bh), (TOP_X, y0, SUMMIT + bh), PLASTER_B)
        S.quad((FOOT_X, y0, 0), (FOOT_X, y1, 0), (FOOT_X, y1, bh), (FOOT_X, y0, bh), PLASTER_B)
        S.poly([(x, y0, z) for x, z in prof], PLASTER_B)
        S.poly([(x, y1, z) for x, z in prof], PLASTER_B)
        S.quad((TOP_X, y0, SUMMIT), (TOP_X, y1, SUMMIT), (TOP_X, y1, SUMMIT + bh), (TOP_X, y0, SUMMIT + bh), PLASTER_B)
    for y0, y1, col in SHRINES:
        S.box(SH_X0, SH_X1, y0, y1, SUMMIT, 39.0, PLASTER)
        S.box(SH_X0, SH_X1, y0, y1, 39.0, 39.8, col)
        ins = 0.8
        # leaning roof, vertical stripes on each face (5 per face, colour first)
        z0, z1 = 39.8, 44.2
        B = [(SH_X0, y0), (SH_X1, y0), (SH_X1, y1), (SH_X0, y1)]
        Tp = [(SH_X0 + ins, y0 + ins), (SH_X1 - ins, y0 + ins), (SH_X1 - ins, y1 - ins), (SH_X0 + ins, y1 - ins)]
        for i in range(4):
            j = (i + 1) % 4
            for k in range(5):
                f0, f1 = k / 5, (k + 1) / 5
                L = lambda p, q, f: (p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f)
                b0, b1 = L(B[i], B[j], f0), L(B[i], B[j], f1)
                t0, t1 = L(Tp[i], Tp[j], f0), L(Tp[i], Tp[j], f1)
                S.quad((*b0, z0), (*b1, z0), (*t1, z1), (*t0, z1), col if k % 2 == 0 else PLASTER)
        S.box(SH_X0 + ins, SH_X1 - ins, y0 + ins, y1 - ins, z1, 45.0, col)
        yc = (y0 + y1) / 2
        S.quad((SH_X0 - 0.04, yc - 2.5, SUMMIT), (SH_X0 - 0.04, yc + 2.5, SUMMIT), (SH_X0 - 0.04, yc + 2.5, SUMMIT + 5.0),
               (SH_X0 - 0.04, yc - 2.5, SUMMIT + 5.0), col)
        S.quad((SH_X0 - 0.08, yc - 1.7, SUMMIT), (SH_X0 - 0.08, yc + 1.7, SUMMIT), (SH_X0 - 0.08, yc + 1.7, SUMMIT + 4.3),
               (SH_X0 - 0.08, yc - 1.7, SUMMIT + 4.3), DOOR)


def add_ehecatl(S):
    cx, cy = EHE_X, 0.0
    S.cylinder(cx, cy, 7.0, 0.0, 1.0, PLASTER)
    S.cylinder(cx, cy, 5.6, 1.0, 2.0, PLASTER)
    S.cylinder(cx, cy, 3.6, 2.0, 6.0, PLASTER, top=False)
    S.cone(cx, cy, 4.0, 6.0, 13.0, CONE)
    # east doorway and a small stair up the east side of the round base (faces the platform)
    S.quad((cx + 3.62, -0.9, 2.0), (cx + 3.62, 0.9, 2.0), (cx + 3.62, 0.9, 4.6), (cx + 3.62, -0.9, 4.6), DOOR)
    xa, xb, w = cx + 10.0, cx + 5.4, 1.6
    S.quad((xa, -w, 0.0), (xa, w, 0.0), (xb, w, 2.0), (xb, -w, 2.0), PLASTER)
    S.tri((xa, -w, 0.0), (xb, -w, 2.0), (xb, -w, 0.0), PLASTER)
    S.tri((xa, w, 0.0), (xb, w, 2.0), (xb, w, 0.0), PLASTER)


PE0, PE1, PN0, PN1 = -230.0, 120.0, -175.0, 175.0


def add_precinct(S):
    S.quad((PE0, PN0, 0.04), (PE1, PN0, 0.04), (PE1, PN1, 0.04), (PE0, PN1, 0.04), PAVING)
    wz, g, gx = 5.0, 9.0, -60.0
    S.box(PE0, PE0 + 2, PN0, -g, 0, wz, PWALL)
    S.box(PE0, PE0 + 2, g, PN1, 0, wz, PWALL)
    S.box(PE1 - 2, PE1, PN0, PN1, 0, wz, PWALL)
    for y0, y1 in [(PN1 - 2, PN1), (PN0, PN0 + 2)]:
        S.box(PE0 + 2, gx - g, y0, y1, 0, wz, PWALL)
        S.box(gx + g, PE1 - 2, y0, y1, 0, wz, PWALL)
    sz = 2.4
    S.box(-48, 64, 62, 64.5, 0, sz, BASALT)
    S.box(-48, 64, -64.5, -62, 0, sz, BASALT)
    S.box(61.5, 64, -62, 62, 0, sz, BASALT)
    for sgn in (1, -1):
        yin, yout = 128.0 * sgn, 146.0 * sgn
        ylo, yhi = min(yin, yout), max(yin, yout)
        S.box(-205, -95, (144 if sgn > 0 else -146), (146 if sgn > 0 else -144), 0, 6.0, HALL)  # back wall
        S.box(-205, -95, ylo, yhi, 5.0, 6.0, HALL)                                             # roof slab
        S.box(-205, -203, ylo, yhi, 0, 5.0, HALL)
        S.box(-97, -95, ylo, yhi, 0, 5.0, HALL)
        x = -200.0
        while x < -97:
            pa = 128.0 if sgn > 0 else -129.6
            S.box(x, x + 1.6, pa, pa + 1.6, 0, 5.0, PIER)
            x += 6.0
    S.box(88, 104, -80, 80, 0, 5.5, HALL)


# ------------------------------------------------------------------ the city
def series(lo_edge, hi_edge, far_lo, far_hi):
    """Block intervals: outward from the precinct ring on both sides, 56 m blocks on a 66 m pitch, plus six blocks
    in the band beside the precinct."""
    out = []
    a = lo_edge
    while a > far_lo:
        out.append((a - 56, a, "out"))
        a -= 66
    a = hi_edge
    while a < far_hi:
        out.append((a, a + 56, "out"))
        a += 66
    mid0, mid1 = lo_edge + 10, hi_edge - 10
    w = (mid1 - mid0 - 10 * 5) / 6
    mids = [(mid0 + i * (w + 10), mid0 + i * (w + 10) + w, "mid") for i in range(6)]
    return out, mids


def district(x, y):
    if x > 2990:
        return "lake"
    if -5000 <= x <= 2990 and -9000 <= y <= 1500:
        return "island"
    if -2500 <= x <= 2990 and 1500 < y <= 6200:
        return "tlatelolco"
    return "mainland"


def towers_list(seed=5):
    """Tower footprints (x, y, half-width, height, colour). T3 round the Tlatelolco market, T1 clusters on the
    mainland about every kilometre; never on the Island."""
    rng = random.Random(seed)
    out = []

    def cluster(cx, cy, n, rad, hmin, hmax):
        placed = []
        tries = 0
        while len(placed) < n and tries < 400:
            tries += 1
            x, y = cx + rng.uniform(-rad, rad), cy + rng.uniform(-rad, rad)
            if district(x, y) in ("island", "lake"):
                continue
            if any((x - a) ** 2 + (y - b) ** 2 < 75 ** 2 for a, b in placed):
                continue
            placed.append((x, y))
            col = rng.choices([TEZONTLE, CREAM, TURQ], [6, 2, 1])[0]
            out.append((x, y, rng.uniform(16, 20), rng.choice([85, 92, 99, 105, 112, 118]), col))

    cluster(0, 2550, 13, 330, 85, 118)
    for gx in range(-16, 17):
        for gy in range(-16, 17):
            cx, cy = gx * 1000 + rng.uniform(-250, 250), gy * 1000 + rng.uniform(-250, 250)
            if district(cx, cy) != "mainland":
                continue
            if rng.random() < 0.25:
                continue
            cluster(cx, cy, rng.randint(6, 10), 190, 85, 118)
    return out


def add_city(S, cam, fwd_az, hfov, max_d=15000.0, skip_r=0.0, near_lod=1200.0, mid_lod=4000.0, seed=3):
    rng = random.Random(seed)
    cx, cy = cam[0], cam[1]
    half = math.radians(hfov / 2 + 8)
    fa = math.radians(fwd_az)

    def visible(x, y, rad):
        dx, dy = x - cx, y - cy
        d = math.hypot(dx, dy)
        if d > max_d:
            return False, d
        if d < rad + 60:
            return True, d
        ang = math.atan2(dx, dy) - fa
        ang = (ang + math.pi) % (2 * math.pi) - math.pi
        return abs(ang) <= half + math.atan2(rad, d), d

    xs_out, xs_mid = series(-250.0, 140.0, -16000, 16000)
    ys_out, ys_mid = series(-195.0, 195.0, -16000, 16000)
    canal_x = {i for i in range(len(xs_out)) if i % 3 == 0}
    canal_y = {i for i in range(len(ys_out)) if i % 4 == 1}
    # canals: water strips in some Island streets (flush; the 2 m drop is below layout resolution at these distances)
    for (xa, xb, kind), i in zip(xs_out, range(len(xs_out))):
        if i in canal_x and -5000 < xb < 2990:
            xm = xb + 5.0 if xa > 0 else xa - 5.0
            for y0 in range(-9000, 1500, 500):
                ok, d = visible(xm, y0 + 250, 260)
                if ok and d < 6000:
                    S.quad((xm - 3, y0, 0.03), (xm + 3, y0, 0.03), (xm + 3, y0 + 500, 0.03), (xm - 3, y0 + 500, 0.03), CANAL)
    for (ya, yb, kind), i in zip(ys_out, range(len(ys_out))):
        if i in canal_y and -9000 < yb < 1500:
            ym = yb + 5.0 if ya > 0 else ya - 5.0
            for x0 in range(-5000, 2990, 500):
                ok, d = visible(x0 + 250, ym, 260)
                if ok and d < 6000:
                    x1 = min(x0 + 500, 2990)
                    S.quad((x0, ym - 3, 0.03), (x1, ym - 3, 0.03), (x1, ym + 3, 0.03), (x0, ym + 3, 0.03), CANAL)

    XS = sorted(xs_out + xs_mid)
    YS = sorted(ys_out + ys_mid)
    # far LOD: merge 2 x 2 blocks into one tile
    for xa, xb, kx in XS:
        for ya, yb, ky in YS:
            if kx == "mid" and ky == "mid":
                continue  # the precinct
            bx, by = (xa + xb) / 2, (ya + yb) / 2
            dist = district(bx, by)
            if dist == "lake":
                continue
            ok, d = visible(bx, by, 45)
            if not ok or d < skip_r:
                continue
            seedv = hash((round(xa), round(ya))) & 0xffffffff
            r2 = random.Random(seedv)
            if dist == "island":
                col = r2.choices([OCHRE, CREAM, TURQ], [5, 3, 2])[0]
                hs = [11.0, 12.5, 14.0, 15.5, 17.0]
                hb = r2.randrange(1, 4)  # one base height per block; lots step at most one storey from it
                hs = hs[hb - 1:hb + 2]
            else:
                col = r2.choices([OCHRE, CREAM, TURQ, TEZONTLE], [4, 3, 1, 2])[0]
                hs = [20.0, 24.0, 27.0, 31.0, 34.0, 37.0, 40.0]
            top = tuple(min(255, int(c * 1.0)) for c in col)
            if d > mid_lod:
                # keep one tile per 2 x 2: only the block whose index parity is even in both axes, doubled in size
                ix, iy = int(round(xa / 66.0)), int(round(ya / 66.0))
                if ix % 2 or iy % 2:
                    continue
                S.box(xa, xa + 122, ya, ya + 122, 0, r2.choice(hs), col)
                continue
            if d > near_lod:
                S.box(xa, xb, ya, yb, 0, r2.choice(hs), col)
                continue
            # near: a courtyard ring 14 m deep, cut into house lots of their own height, roof gardens on some
            dp = 14.0
            S.quad((xa, ya, 0.04), (xb, ya, 0.04), (xb, yb, 0.04), (xa, yb, 0.04), COURT)
            parts = [(xa, xb, yb - dp, yb), (xa, xb, ya, ya + dp), (xa, xa + dp, ya + dp, yb - dp),
                     (xb - dp, xb, ya + dp, yb - dp)]
            for a0, a1, b0, b1 in parts:
                if a1 - a0 > b1 - b0 and a1 - a0 > 40:
                    c = r2.uniform(a0 + 16, a1 - 16)
                    lots = [(a0, c, b0, b1), (c, a1, b0, b1)]
                elif b1 - b0 > 26:
                    c = r2.uniform(b0 + 10, b1 - 10)
                    lots = [(a0, a1, b0, c), (a0, a1, c, b1)]
                else:
                    lots = [(a0, a1, b0, b1)]
                for l0, l1, m0, m1 in lots:
                    z = r2.choice(hs)
                    S.box(l0, l1, m0, m1, 0, z, col, top=top)
                    if r2.random() < 0.35 and (l1 - l0) > 12 and (m1 - m0) > 10:
                        S.box(l0 + 3.5, l1 - 3.5, m0 + 3.0, m1 - 3.0, z, z + 0.6, GARDEN)
    for x, y, hw, h, col in TOWERS:
        ok, d = visible(x, y, hw)
        if ok and d > skip_r + hw:
            S.box(x - hw, x + hw, y - hw, y + hw, 0, h, col)
    # the Texcoco dike: crest +2 over the streets, lake face 6 m tall
    for y0 in range(-8000, 8000, 1000):
        ok, d = visible(3025, y0 + 500, 520)
        if ok:
            S.box(3000, 3050, y0, y0 + 1000, -4.0, 2.0, DIKE)


TOWERS = towers_list()


# ------------------------------------------------------------------ rendering
class Camera:
    def __init__(self, pos, az, pitch, hfov, w, h):
        self.C = np.array(pos, dtype=np.float64)
        a, p = math.radians(az), math.radians(pitch)
        self.f = np.array([math.sin(a) * math.cos(p), math.cos(a) * math.cos(p), math.sin(p)])
        self.r = np.array([math.cos(a), -math.sin(a), 0.0])
        self.u = np.cross(self.r, self.f)
        self.w, self.h = w, h
        self.fpx = (w / 2) / math.tan(math.radians(hfov / 2))
        self.cy = h / 2


def raster(X, Y, D, ids, zb, ib, eps=1e-7):
    """Fill triangles (screen x, y and an affine depth D, larger = nearer) into zb / ib. Pixel centres at +0.5."""
    H, W = zb.shape
    xmin = np.ceil(X.min(1) - 0.5).astype(np.int64)
    xmax = np.floor(X.max(1) - 0.5).astype(np.int64)
    ymin = np.ceil(Y.min(1) - 0.5).astype(np.int64)
    ymax = np.floor(Y.max(1) - 0.5).astype(np.int64)
    xmin = np.maximum(xmin, 0); ymin = np.maximum(ymin, 0)
    xmax = np.minimum(xmax, W - 1); ymax = np.minimum(ymax, H - 1)
    keep = np.nonzero((xmin <= xmax) & (ymin <= ymax))[0]
    for t in keep:
        x0, x1, x2 = X[t]
        y0, y1, y2 = Y[t]
        area = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
        if abs(area) < 1e-12:
            continue
        # barycentric weights as affine functions of (px, py)
        b0x, b0y = (y1 - y2) / area, (x2 - x1) / area
        b0c = (x1 * y2 - x2 * y1) / area
        b1x, b1y = (y2 - y0) / area, (x0 - x2) / area
        b1c = (x2 * y0 - x0 * y2) / area
        d0, d1, d2 = D[t]
        xs = np.arange(xmin[t], xmax[t] + 1) + 0.5
        for r0 in range(ymin[t], ymax[t] + 1, 384):
            r1 = min(ymax[t] + 1, r0 + 384)
            ys = (np.arange(r0, r1) + 0.5)[:, None]
            w0 = b0c + b0x * xs[None, :] + b0y * ys
            w1 = b1c + b1x * xs[None, :] + b1y * ys
            w2 = 1.0 - w0 - w1
            m = (w0 >= -eps) & (w1 >= -eps) & (w2 >= -eps)
            if not m.any():
                continue
            dep = w0 * d0 + w1 * d1 + w2 * d2
            sz = zb[r0:r1, xmin[t]:xmax[t] + 1]
            si = ib[r0:r1, xmin[t]:xmax[t] + 1]
            upd = m & (dep > sz)
            sz[upd] = dep[upd]
            si[upd] = ids[t]


def clip_near(Pc, near):
    """Pc: (T,3,3) camera-space (x, y, z forward). Returns triangles with z >= near (Sutherland-Hodgman) and indices."""
    z = Pc[:, :, 2]
    allin = (z >= near).all(1)
    anyin = (z >= near).any(1)
    outT = [Pc[allin]]
    outI = [np.nonzero(allin)[0]]
    extraT, extraI = [], []
    for t in np.nonzero(anyin & ~allin)[0]:
        poly = list(Pc[t])
        res = []
        for i in range(3):
            a, b = poly[i], poly[(i + 1) % 3]
            ain, bin_ = a[2] >= near, b[2] >= near
            if ain:
                res.append(a)
            if ain != bin_:
                k = (near - a[2]) / (b[2] - a[2])
                res.append(a + (b - a) * k)
        for i in range(1, len(res) - 1):
            extraT.append([res[0], res[i], res[i + 1]])
            extraI.append(t)
    if extraT:
        outT.append(np.array(extraT))
        outI.append(np.array(extraI))
    return np.concatenate(outT), np.concatenate(outI)


def shadow_map(T, center, half, res, s):
    lr = np.cross(s, [0, 0, 1.0]); lr /= np.linalg.norm(lr)
    lu = np.cross(lr, s)
    A = (T @ lr - (center @ lr) + half) / (2 * half) * res
    B = (T @ lu - (center @ lu) + half) / (2 * half) * res
    Dd = T @ s
    near = (A.max(1) >= 0) & (A.min(1) < res) & (B.max(1) >= 0) & (B.min(1) < res)
    zb = np.full((res, res), -1e9, dtype=np.float32)
    ib = np.zeros((res, res), dtype=np.int32)
    raster(A[near], B[near], Dd[near], np.nonzero(near)[0].astype(np.int32), zb, ib)
    return dict(zb=zb, lr=lr, lu=lu, c=center, half=half, res=res)


def shadow_lookup(sm, P, s):
    a = (P @ sm["lr"] - sm["c"] @ sm["lr"] + sm["half"]) / (2 * sm["half"]) * sm["res"] - 0.5
    b = (P @ sm["lu"] - sm["c"] @ sm["lu"] + sm["half"]) / (2 * sm["half"]) * sm["res"] - 0.5
    d = P @ s
    res = sm["res"]
    inside = (a >= 0) & (a < res - 1) & (b >= 0) & (b < res - 1)
    lit = np.ones(P.shape[0], dtype=np.float32)
    if not inside.any():
        return lit, inside
    ai, bi = a[inside], b[inside]
    i0, j0 = np.floor(ai).astype(np.int64), np.floor(bi).astype(np.int64)
    fa, fb = ai - i0, bi - j0
    texel = 2 * sm["half"] / res
    bias = 0.06 + 2.5 * texel
    dd = d[inside]
    zb = sm["zb"]
    acc = np.zeros(ai.shape[0], dtype=np.float64)
    for di, dj, wt in [(0, 0, (1 - fa) * (1 - fb)), (1, 0, fa * (1 - fb)), (0, 1, (1 - fa) * fb), (1, 1, fa * fb)]:
        acc += wt * (dd >= zb[j0 + dj, i0 + di] - bias)
    lit[inside] = acc
    return lit, inside


def render(view, scene, out_path, ss=2, W1=3840, H1=2160):
    t0 = time.time()
    W, H = W1 * ss, H1 * ss
    cam = Camera(view["pos"], view["az"], view["pitch"], view["hfov"], W, H)
    cam.cy = H / 2 + view.get("shift", 0.0) * H  # shift lens: verticals stay parallel
    T, COL, N = scene.arrays()
    s = sun_vec()
    print(f"  {len(T)} triangles", flush=True)
    # camera pass
    Pc = np.stack([(T - cam.C) @ cam.r, (T - cam.C) @ cam.u, (T - cam.C) @ cam.f], axis=-1)
    Pc, idx = clip_near(Pc, 0.3)
    X = W / 2 + cam.fpx * Pc[:, :, 0] / Pc[:, :, 2]
    Y = cam.cy - cam.fpx * Pc[:, :, 1] / Pc[:, :, 2]
    inv = 1.0 / Pc[:, :, 2]
    zb = np.zeros((H, W), dtype=np.float32)
    ib = np.full((H, W), -1, dtype=np.int32)
    raster(X, Y, inv, idx.astype(np.int32), zb, ib)
    print(f"  camera pass {time.time() - t0:.1f}s", flush=True)
    # shadow maps: fine round the temple, coarse over the whole view
    fine = shadow_map(T, np.array(view.get("sm_center", (-60.0, 0.0, 0.0))), view.get("sm_half", 320.0), 6144, s)
    coarse = shadow_map(T, np.array([cam.C[0], cam.C[1], 0.0]) + cam.f * np.array([1, 1, 0]) * 3000,
                        view.get("sm_coarse", 6000.0), 4096, s)
    print(f"  shadow pass {time.time() - t0:.1f}s", flush=True)
    img = np.zeros((H, W, 3), dtype=np.uint8)
    hazeL = view["haze"]
    hz = np.array(HAZE, dtype=np.float32)
    sky_top = np.array(SKY_TOP, dtype=np.float32)
    ground_n = np.array([0, 0, 1.0])
    for r0 in range(0, H, 256):
        r1 = min(H, r0 + 256)
        rows = np.arange(r0, r1) + 0.5
        cols = np.arange(W) + 0.5
        xn = (cols[None, :] - W / 2) / cam.fpx
        yn = (cam.cy - rows[:, None]) / cam.fpx
        dirs = cam.f[None, None, :] + cam.r[None, None, :] * xn[..., None] + cam.u[None, None, :] * yn[..., None]
        dirs = dirs.reshape(-1, 3)
        zi = zb[r0:r1].reshape(-1).astype(np.float64)
        ii = ib[r0:r1].reshape(-1)
        hit = ii >= 0
        P = np.zeros_like(dirs)
        P[hit] = cam.C + dirs[hit] / zi[hit, None]
        # analytic ground: streets at 0, lake at -4 east of the dike
        g = (~hit) & (dirs[:, 2] < -1e-6)
        tg = (0.0 - cam.C[2]) / dirs[g, 2]
        Pg = cam.C + dirs[g] * tg[:, None]
        lake = Pg[:, 0] > 3050
        if lake.any():
            tl = (-4.0 - cam.C[2]) / dirs[g][lake, 2]
            Pg[lake] = cam.C + dirs[g][lake] * tl[:, None]
        P[g] = Pg
        base = np.zeros_like(dirs, dtype=np.float32)
        nrm = np.zeros_like(dirs)
        base[hit] = COL[ii[hit]]
        nrm[hit] = N[ii[hit]]
        gb = np.where(lake[:, None], np.array(LAKE, np.float32), np.array(STREET, np.float32))
        base[g] = gb
        nrm[g] = ground_n
        surf = hit | g
        # face the normal toward the camera
        flip = np.einsum("ij,ij->i", nrm, cam.C - P) < 0
        nrm[flip] *= -1
        lam = np.clip(nrm @ s, 0, None)
        Ps = P + nrm * 0.12
        lit_f, in_f = shadow_lookup(fine, Ps[surf], s)
        lit_c, _ = shadow_lookup(coarse, Ps[surf], s)
        lit = np.where(in_f, lit_f, lit_c)
        amb = 0.55 + 0.06 * nrm[surf, 2]
        shade = amb + 0.50 * lam[surf] * lit
        c = base[surf] * shade[:, None]
        dist = np.linalg.norm(P[surf] - cam.C, axis=1)
        f = (1 - np.exp(-dist / hazeL)).astype(np.float32)[:, None]
        c = c * (1 - f) + hz * f
        out = np.zeros_like(base)
        out[surf] = c
        # sky: haze at the horizon to a pale blue-grey higher up
        sk = ~surf
        el = dirs[sk, 2] / np.linalg.norm(dirs[sk], axis=1)
        k = np.clip(el / 0.35, 0, 1) ** 0.7
        out[sk] = hz * (1 - k[:, None]) + sky_top * k[:, None]
        img[r0:r1] = np.clip(out.reshape(r1 - r0, W, 3) + 0.5, 0, 255).astype(np.uint8)
    im = Image.fromarray(img)
    im = im.resize((W1, H1), Image.LANCZOS)
    im.save(out_path, optimize=True)
    print(f"  wrote {out_path} ({time.time() - t0:.1f}s)", flush=True)


# ------------------------------------------------------------------ views
def look(pos, target):
    d = np.array(target, float) - np.array(pos, float)
    az = math.degrees(math.atan2(d[0], d[1])) % 360
    pitch = math.degrees(math.atan2(d[2], math.hypot(d[0], d[1])))
    return az, pitch


def drone_pos():
    tx, ty = -55.0, 0.0
    a = math.radians(247.5)
    return (tx + 600 * math.sin(a), ty + 600 * math.cos(a), 500.0), (tx, ty, 0.0)


VIEWS = {}


def view(name, pos, target, hfov, haze, pitch_add=0.0, az_add=0.0, city=True, steps=N_STEPS, **kw):
    az, p = look(pos, target)
    VIEWS[name] = dict(pos=pos, az=az + az_add, pitch=p + pitch_add, hfov=hfov, haze=haze, city=city, steps=steps, **kw)


_dp, _dt = drone_pos()
view("drone_wsw", _dp, _dt, 46.0, 3200.0, ss=3)
view("roof_wsw", (-253.0, -75.0, 19.5), (-30.0, 0.0, 19.5), 46.0, 3800.0, pitch_add=-2.0, az_add=-2.0)
view("plaza_sw", (-178.0, -96.0, 1.6), (-25.0, 0.0, 1.6), 53.0, 2600.0, az_add=-3.5, shift=0.15)
view("plaza_nw", (-150.0, 124.0, 1.6), (-30.0, 0.0, 1.6), 54.0, 2600.0, az_add=-6.0, shift=0.13)
view("stair_foot", (-84.0, -10.0, 1.6), (-30.0, 0.0, 1.6), 74.0, 2600.0, pitch_add=9.0, shift=0.2)
view("north_far", (-260.0, 2150.0, 105.0), (0.0, 0.0, 105.0), 40.0, 4200.0, az_add=-6.0, shift=-0.17, skip_r=40.0,
     sm_center=(-60.0, 200.0, 0.0), sm_half=900.0)


def build_scene(v):
    S = Scene()
    add_temple(S, v["steps"])
    add_ehecatl(S)
    add_precinct(S)
    if v["city"]:
        add_city(S, v["pos"], v["az"], v["hfov"], skip_r=v.get("skip_r", 0.0))
    return S


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("views", nargs="*", default=list(VIEWS))
    ap.add_argument("--ss", type=int, default=2)
    ap.add_argument("--out", default=HERE)
    a = ap.parse_args()
    for name in a.views:
        v = VIEWS[name]
        print(name, flush=True)
        render(v, build_scene(v), os.path.join(a.out, f"tm_{name}.png"), ss=max(a.ss, v.get("ss", a.ss)))


if __name__ == "__main__":
    main()
