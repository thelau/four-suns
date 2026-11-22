#!/usr/bin/env python3
"""Code-drawn reference layouts for the Maya League capital, Ichkaansiho' (22 Nov 2026, Maya keeper).

docs/08 "Technique on the shelf: code-painted geometry". Matte volume studies of masses and heights only, for the
six-million-scale aerial the Visual edition still lacks and for the T'Hó platform frames: real pinhole cameras with a
true horizon, a z-buffer over planar triangles, ONE sun vector per view (lambert shading and cast shadows from two
shadow-map cascades), exponential haze by distance, rendered at 2x and shrunk with Lanczos. No ink lines, no text, no
people, no vehicles, no facade detail, no painterly effects. Districts, landmarks, cenotes and metro lines are read
from canon/maya/city_plan.json (the source of truth), so the layout moves if the plan moves.

World frame: metres, x east, y north, z up; origin = the centre of the T'Hó sacred zone (city_plan "centre", the real
Plaza Grande), plaza and street datum z = 0 (= 9 m above sea level).

DIMENSION TABLE (metres; rows marked RULED were open or in conflict and were ruled on 22 Nov 2026 by the Maya keeper,
recorded in canon/maya/city_kit.md section 11 and docs/02-decisions-log.md)

| Element                          | Plan (m)                                              | Height (m, over the street)     |
|----------------------------------|-------------------------------------------------------|---------------------------------|
| Datum                            | street = plaza = 9 m above sea level                  | 0                               |
| City                             | 12 districts of city_plan.json, 1,000 km2, 6.0 M     | horizon dead flat, no hills     |
| Forest and cenote park share     | 36 % of the district area (computed and printed;     | dry forest canopy drawn as      |
|                                  | corridors + parks + inner bands); bare grey/straw    | ground tone (no green)          |
|   corridors (RULED widths)       | 300-800 m along district boundaries, edges wavering  |                                 |
|                                  | (not on the old-core edge); winding bands that grow  |                                 |
|                                  | with distance from T'Hó (about 27 % within 10 km);   |                                 |
|                                  | built islands under 2 km2 in forest become forest    |                                 |
|   cenote park per cluster (RULED)| disc r 100-150 m, centre 400-470 m from the cluster  |                                 |
|                                  | centre; no corridor within 280 m of a cluster centre |                                 |
| G2 courtyard carpet (RULED)      | street-grid cells of 66-96 m pitch (Kanasín 70-90,   | 3-6 storeys of 3.3 m + 1.0 m    |
|                                  | Temozón 80-110); streets 11 m, every 5th an avenue   | parapet = 10.9-20.8; lots in    |
|                                  | of 20 m; perimeter ring 12-14 m deep round a court   | one block step at most one      |
|                                  | 30-58 m across with ONE bare tree (crown 9-13 m);    | storey; Temozón/Tecoh 3-5       |
|                                  | 1 cell in 25 a small square, 1 in 25 a low G3 hall   |                                 |
|   grid orientation (RULED)       | each district's grid runs along its radial sakbe     |                                 |
|                                  | (bearing of the district from T'Hó); T'Hó cardinal;  |                                 |
|                                  | seams fall in forest corridors or the ring avenue    |                                 |
| T'Hó old core (d01)              | radius 2.8 km (25 km2); NO towers; cells 50-68 m     | courtyard houses 2-4 storeys    |
|                                  | split into 4-6 houses round patios 8-14 m; 30 % of   | (7.6-14.2), blocks 3-6          |
|                                  | cells are 3-6 storey blocks; 40 m ring avenue at the | (10.9-20.8)                     |
|                                  | core edge (RULED)                                    |                                 |
| K'iwik (d02), Cholul (d05)       | G2 blocks, market halls; NO towers                   | 4-6 storeys (14.2-20.8)         |
| G1 tower (the only tall type)    | 30-45 x 22-30; height <= 2 x long face and           | 10-25 storeys = 33-83 m to the  |
|                                  | <= 3 x short face (layout margin: long >= H/1.9,     | roof, + 3.3 m pierced roof      |
|                                  | short >= H/2.6 where the plot allows);               |                                 |
|                                  | walls straight on every face;                        |                                 |
|                                  | nothing outside the wall line; NEVER pagoda tiers,   | screen = 86 m cap               |
|                                  | rings, ledges, set-backs, crowns or spires           |                                 |
|   colonnade                      | inside the footprint, flush (drawn as a dark band)   | 0-6.6 (two floors)              |
|   hammock floor (RULED)          | recessed 4 m into BOTH long faces, full width; the   | 6.6 tall (double height); one   |
|                                  | short end walls run through (outline never narrows); | at about 55 % of the height; a  |
|                                  | floor and back wall                                  |                                 |
|                                  | dark                                                 | second at about 80 % from 18    |
|                                  |                                                      | storeys                         |
|   frieze band                    | one storey under the roof, turquoise (3 in 4) or     | H-3.3 to H                      |
|                                  | achiote (1 in 4)                                     |                                 |
|   roof screen                    | 0.7 m thick pale pierced wall flush with the facade  | H to H+3.3                      |
|   air court (RULED)              | square, side = one third of the short face (7-10 m), | dark square in every roof       |
|                                  | centred                                              |                                 |
|   wall colour                    | cream 60 %, pale grey 20 %, ochre 10 %, faded        |                                 |
|                                  | achiote pink 10 % (Chuburná 70 % pale grey)          |                                 |
| Tower heights by district        | Chuburná 22-25 (mostly 25), Itzimná 14-20 (mean 17), | storeys                         |
|                                  | Kanasín 20-25, Caucel 12-18, Umán 10-18, Komchén     |                                 |
|                                  | 10-18, Temozón 10-14, Tecoh 10-14, Chicxulub 6-8     |                                 |
| Clusters                         | 6-10 towers (Temozón 5-7), 0.8-1 km apart (jittered  | canon about 820 and 6,400; this |
|                                  | grid tuned to 820, then a top-up pass); every tower  | layout places about 735 and     |
|                                  | needs built ground all round it; towers              | 5,400 (printed; see README)     |
|                                  | 90-170 m apart centre to centre, Kanasín in adjacent |                                 |
|                                  | cells (40-60 m gaps); always on courtyard streets    |                                 |
| Sacred zone L1 (RULED sizes)     | paving line 600 x 440 (city_plan polygon), pale line |                                 |
|                                  | 2 m wide at its edge                                 |                                 |
|   platform                       | x -150..150, y -150..110 (300 x 260), 1 m batter     | 8                               |
|   colonnaded hall                | on the platform top along its SOUTH edge, 240 x 22,  | roof 14 (landmark height 14)    |
|                                  | square pillars 1.4 m every 6 m, banded               |                                 |
|   south stair                    | 30 wide, 12 run, 16 steps                            | 0-8                             |
|   summit temple base             | centre (+40, +45), set back north; 48 x 40 -> 32 x 24 | 8-17, three stages of 3 m      |
|                                  | in three stages; stair 8 wide on its south face      |                                 |
|   temple house                   | 18 x 8, achiote walls, turquoise frieze, flat roof   | 17-21 (21 = tallest in the core)|
|   ballcourt L2                   | centre (+200, -100); two sloped walls 46 long, 12 at | 7                               |
|                                  | the foot, 4 at the top, alley 10                     |                                 |
|   no-tower clearance             | no tower in T'Hó (r < 2.8 km); nothing over 21 m     | viaducts 12 (deck) / 13.1       |
|                                  | within 500 m (viaducts checked and printed)          | (parapet) stay beyond 500 m     |
| Civic district L3                | plaza 300 x 200 at (0, +550); halls (G3) as rings    | 10-15 (landmark heights)        |
|                                  | 90 x 60, 15 deep, at the plan's landmark points      |                                 |
| Cenotes (drought, 2035 low)      | shaft r 18-60 (named ones from the plan); pale       | water 5-10 m below the rim      |
|                                  | limestone apron to 1.8 r; dark water; about one in   | (plan: water table 0.6-0.8 m    |
|                                  | six cluster cenotes dry to a rubble floor (RULED)    | asl); never turquoise, no pools |
| Umán aguada                      | 320 x 200 lime-lined basin, cracked clay floor, one  | flush                           |
|                                  | small dark pool                                      |                                 |
| Sakbej viaducts (RULED details)  | the 7 metro lines (+ regional lines off them) as     | rail level 12; slab 10.3-12;    |
|                                  | straight runs between plan stations; deck 11 wide;   | parapets to 13.1; station halls |
|                                  | square piers 2.6 every 32 m; station halls 150 x 26  | roof 19                         |
|                                  | on the deck; 80 m open strip, no buildings           |                                 |
|   sakbe causeway road (RULED)    | white raised road 16 wide, 22 m right of each        | 0.9                             |
|                                  | viaduct axis                                         |                                 |
| G3 / G4 landmarks in view        | Itzimná hall 420 x 70; K'iwik market halls 140 x 40; | 14; 9; 34; 52; 14; 16           |
|                                  | Mat Arena 170 x 120; League Stadium 260 x 200;       |                                 |
|                                  | Xoclán velodrome 250 x 90; Umán works halls 220 x 70 |                                 |

Views (3840 x 2160, 16:9):
  city_v1_high   THE SIX-MILLION AERIAL. 620 m over Kanasín, 1.6 km behind the Kanasín cluster nearest (9.3, -5.6) km
                 (camera about 10.9 km east, 5.6 km south of T'Hó), looking WNW (287 deg), 12.5 deg down, 60 deg
                 horizontal field (about 31 mm full frame). An elevated V1: a Kanasín cluster in the lower third, the
                 courtyard carpet from the bottom edge, forest corridors and cenote parks, Umán left, Caucel centre,
                 Chuburná right, city to the haze; the old core is too low to read from here (city kit s.6). Sun
                 from 100 deg (ESE), 34 deg up, behind the camera's left shoulder (about 08:30 in May): no sun disc.
  tho_platform   The T'Hó platform with no towers over it: drone 430 m up, 1.13 km SSE of the platform, looking NNW
                 (340 deg), 15.5 deg down, 56 deg field; the platform about a quarter of the frame wide, the
                 tower-free old core all round to about 2.8 km, the first clusters faint in the haze near the top.
                 Sun from 95 deg (E), 38 deg up (about 08:45 in May).
  tho_platform_p8  The same scene from 300 m up and 23 deg down: no horizon, no tower anywhere in the frame (the
                 atlas_above_p8 job's "no tower anywhere in the frame").

Usage: python build_layout.py [view ...] [--ss 2] [--out DIR]
Needs numpy and Pillow only. Writes maya_<view>.png. About 1 minute for the city rasters, then about 1 minute a view
at --ss 2 (vectorised z-buffer; back faces culled, every solid wound outward).
"""
import argparse
import json
import math
import os
import random
import time

import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
PLAN = json.load(open(os.path.join(ROOT, "canon", "maya", "city_plan.json")))
LON0, LAT0 = PLAN["centre"]["lon"], PLAN["centre"]["lat"]
KX = 111320.0 * math.cos(math.radians(LAT0))
KY = 110570.0


def ll2xy(lon, lat):
    return ((lon - LON0) * KX, (lat - LAT0) * KY)


STOREY = 3.3

# ------------------------------------------------------------------ colours (lit base tones, matte)
CREAMS = [(234, 222, 198), (228, 216, 190), (238, 228, 208), (226, 212, 184)]
PGREY = (210, 208, 200)
OCHRE = (216, 186, 128)
PINK = (214, 164, 144)
SCREEN = (242, 238, 228)
TURQ = (92, 162, 152)
ACHIOTE = (182, 88, 64)
HAMMOCK = (66, 58, 52)
COLONNADE = (128, 110, 94)
HALL_SHADE = (166, 150, 130)   # open colonnade sides of G3 halls
ROOF = (224, 216, 200)
SOLAR = (104, 108, 114)
COURT_DARK = (44, 42, 40)
G2_ROOF = (220, 212, 196)
TREE = (138, 128, 112)
PAVING = (200, 192, 174)
PLAZA = (218, 210, 192)
LINE = (246, 242, 232)
FOREST_A = (142, 136, 126)
FOREST_B = (178, 164, 130)
APRON = (214, 208, 192)
ROCKWALL = (150, 140, 124)
WATER = (30, 36, 36)
RUBBLE = (140, 130, 114)
CLAY = (176, 150, 116)
VIADUCT = (240, 238, 230)
TRACKBED = (150, 146, 138)
CAUSEWAY = (236, 232, 222)
HALL = (230, 220, 200)
PLATFORM = (236, 230, 214)
HAZE = (214, 208, 196)
SKY_TOP = (178, 190, 202)


def jitter(col, rng, amt=0.035):
    k = 1.0 + rng.uniform(-amt, amt)
    return tuple(min(255.0, c * k) for c in col)


# ------------------------------------------------------------------ hashing and value noise
def hash2(ix, iy, seed):
    h = (np.asarray(ix, np.int64) * 374761393 + np.asarray(iy, np.int64) * 668265263 + seed * 1442695041) & 0xFFFFFFFF
    h = ((h ^ (h >> 13)) * 1274126177) & 0xFFFFFFFF
    h = h ^ (h >> 16)
    return (h & 0xFFFFFF).astype(np.float64) / float(0x1000000)


def vnoise(x, y, scale, seed):
    gx, gy = np.asarray(x) / scale, np.asarray(y) / scale
    ix, iy = np.floor(gx), np.floor(gy)
    fx, fy = gx - ix, gy - iy
    fx, fy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
    a = hash2(ix, iy, seed)
    b = hash2(ix + 1, iy, seed)
    c = hash2(ix, iy + 1, seed)
    d = hash2(ix + 1, iy + 1, seed)
    return (a * (1 - fx) + b * fx) * (1 - fy) + (c * (1 - fx) + d * fx) * fy


def fbm(x, y, scale, seed, oct=3):
    s, amp, tot = 0.0, 1.0, 0.0
    for o in range(oct):
        s = s + amp * vnoise(x, y, scale / (2 ** o), seed + 17 * o)
        tot += amp
        amp *= 0.5
    return s / tot


# ------------------------------------------------------------------ scene (numpy batches, outward winding)
class Scene:
    def __init__(self):
        self.T, self.C = [], []

    def add(self, tris, cols):
        if len(tris):
            self.T.append(np.asarray(tris, np.float64).reshape(-1, 3, 3))
            self.C.append(np.asarray(cols, np.float32).reshape(-1, 3))

    def obox(self, cx, cy, hu, hv, th, z0, z1, top, su, sv=None, top_face=True):
        """n oriented boxes. th = angle of the local u axis (radians, CCW from east). Colours (n,3) or (3,)."""
        cx, cy, hu, hv, th, z0, z1 = [np.atleast_1d(np.asarray(a, np.float64)) for a in (cx, cy, hu, hv, th, z0, z1)]
        n = max(len(cx), len(cy), len(hu), len(hv), len(th), len(z0), len(z1))
        cx, cy, hu, hv, th, z0, z1 = [np.broadcast_to(a, (n,)) for a in (cx, cy, hu, hv, th, z0, z1)]
        top = np.broadcast_to(np.asarray(top, np.float32), (n, 3))
        su = np.broadcast_to(np.asarray(su, np.float32), (n, 3))
        sv = su if sv is None else np.broadcast_to(np.asarray(sv, np.float32), (n, 3))
        ux, uy = np.cos(th), np.sin(th)
        vx, vy = -uy, ux

        def P(a, b, z):
            return np.stack([cx + a * hu * ux + b * hv * vx, cy + a * hu * uy + b * hv * vy, z], axis=-1)

        quads, cols = [], []
        if top_face:
            quads.append((P(-1, -1, z1), P(1, -1, z1), P(1, 1, z1), P(-1, 1, z1)))
            cols.append(top)
        quads.append((P(1, -1, z0), P(1, 1, z0), P(1, 1, z1), P(1, -1, z1))); cols.append(su)
        quads.append((P(-1, 1, z0), P(-1, -1, z0), P(-1, -1, z1), P(-1, 1, z1))); cols.append(su)
        quads.append((P(1, 1, z0), P(-1, 1, z0), P(-1, 1, z1), P(1, 1, z1))); cols.append(sv)
        quads.append((P(-1, -1, z0), P(1, -1, z0), P(1, -1, z1), P(-1, -1, z1))); cols.append(sv)
        tris, cc = [], []
        for (a, b, c, d), col in zip(quads, cols):
            tris.append(np.stack([a, b, c], 1)); cc.append(col)
            tris.append(np.stack([a, c, d], 1)); cc.append(col)
        self.add(np.concatenate(tris), np.concatenate(cc))

    def decal(self, cx, cy, hu, hv, th, z, col):
        cx, cy, hu, hv, th, z = [np.atleast_1d(np.asarray(a, np.float64)) for a in (cx, cy, hu, hv, th, z)]
        n = max(map(len, (cx, cy, hu, hv, th, z)))
        cx, cy, hu, hv, th, z = [np.broadcast_to(a, (n,)) for a in (cx, cy, hu, hv, th, z)]
        col = np.broadcast_to(np.asarray(col, np.float32), (n, 3))
        ux, uy = np.cos(th), np.sin(th)
        vx, vy = -uy, ux

        def P(a, b):
            return np.stack([cx + a * hu * ux + b * hv * vx, cy + a * hu * uy + b * hv * vy, z], axis=-1)
        a, b, c, d = P(-1, -1), P(1, -1), P(1, 1), P(-1, 1)
        self.add(np.concatenate([np.stack([a, b, c], 1), np.stack([a, c, d], 1)]), np.concatenate([col, col]))

    def prism(self, cx, cy, r, z0, z1, col, seg=8):
        cx, cy, r, z0, z1 = [np.atleast_1d(np.asarray(a, np.float64)) for a in (cx, cy, r, z0, z1)]
        n = len(cx)
        col = np.broadcast_to(np.asarray(col, np.float32), (n, 3))
        ang = [2 * math.pi * (k + 0.5) / seg for k in range(seg)]
        ring = [(cx + r * math.cos(a), cy + r * math.sin(a)) for a in ang]
        tris, cc = [], []
        for k in range(seg):
            (ax, ay), (bx, by) = ring[k], ring[(k + 1) % seg]
            A0, B0 = np.stack([ax, ay, z0], -1), np.stack([bx, by, z0], -1)
            A1, B1 = np.stack([ax, ay, z1], -1), np.stack([bx, by, z1], -1)
            tris += [np.stack([A0, B0, B1], 1), np.stack([A0, B1, A1], 1)]; cc += [col, col]
        c1 = np.stack([cx, cy, z1], -1)
        for k in range(seg):
            (ax, ay), (bx, by) = ring[k], ring[(k + 1) % seg]
            tris.append(np.stack([c1, np.stack([ax, ay, z1], -1), np.stack([bx, by, z1], -1)], 1)); cc.append(col)
        self.add(np.concatenate(tris), np.concatenate(cc))

    def frustum(self, xb0, xb1, yb0, yb1, ins, z0, z1, col, top_col=None):
        B = [(xb0, yb0), (xb1, yb0), (xb1, yb1), (xb0, yb1)]
        Tt = [(xb0 + ins, yb0 + ins), (xb1 - ins, yb0 + ins), (xb1 - ins, yb1 - ins), (xb0 + ins, yb1 - ins)]
        tris, cc = [], []
        for i in range(4):
            j = (i + 1) % 4
            a, b = (*B[i], z0), (*B[j], z0)
            c, d = (*Tt[j], z1), (*Tt[i], z1)
            tris += [(a, b, c), (a, c, d)]; cc += [col, col]
        tc = top_col or col
        a, b, c, d = [(*p, z1) for p in Tt]
        tris += [(a, b, c), (a, c, d)]; cc += [tc, tc]
        self.add(np.array(tris), np.array(cc))

    def add_oriented(self, tris, col):
        """small convex solid: flip each triangle so its normal points away from the solid's centroid"""
        c = tris.reshape(-1, 3).mean(0)
        n = np.cross(tris[:, 1] - tris[:, 0], tris[:, 2] - tris[:, 0])
        flip = np.einsum("ij,ij->i", n, tris.mean(1) - c) < 0
        tris[flip] = tris[flip][:, [0, 2, 1]]
        self.add(tris, np.tile(np.asarray(col, np.float32), (len(tris), 1)))

    def arrays(self):
        T = np.concatenate(self.T)
        C = np.concatenate(self.C)
        n = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0])
        ln = np.linalg.norm(n, axis=1, keepdims=True)
        ok = ln[:, 0] > 1e-9
        return T[ok], C[ok], n[ok] / ln[ok]


# ------------------------------------------------------------------ districts and the land-use rasters
RES = 10.0
X0, X1, Y0, Y1 = -34000.0, 24000.0, -34000.0, 42000.0
NX, NY = int((X1 - X0) / RES), int((Y1 - Y0) / RES)

DPARAM = {  # g2 storeys, tower storeys (None = no towers), pitch range, towers per cluster, min centre spacing
    "d01": dict(g2=(3, 6), tw=None, pitch=(50, 68)),
    "d02": dict(g2=(4, 6), tw=None, pitch=(66, 90)),
    "d03": dict(g2=(3, 6), tw=[22, 23, 24, 25, 25, 25, 25], pitch=(66, 96), n=(6, 10), sep=100, grey=0.7),
    "d04": dict(g2=(3, 6), tw=[14, 15, 16, 17, 17, 18, 19, 20], pitch=(66, 96), n=(6, 10), sep=95),
    "d05": dict(g2=(4, 6), tw=None, pitch=(70, 96)),
    "d06": dict(g2=(3, 5), tw=[10, 11, 12, 13, 14], pitch=(80, 110), n=(5, 7), sep=170),
    "d07": dict(g2=(3, 6), tw=list(range(12, 19)), pitch=(66, 96), n=(6, 10), sep=100),
    "d08": dict(g2=(4, 6), tw=[20, 21, 22, 23, 24, 25], pitch=(70, 90), n=(8, 10), sep=78),
    "d09": dict(g2=(3, 5), tw=list(range(10, 19)), pitch=(66, 96), n=(6, 10), sep=110),
    "d10": dict(g2=(3, 5), tw=[10, 11, 12, 13, 14], pitch=(70, 100), n=(6, 8), sep=120),
    "d11": dict(g2=(3, 5), tw=list(range(10, 19)), pitch=(66, 96), n=(6, 10), sep=110),
    "d12": dict(g2=(3, 4), tw=[6, 7, 8], pitch=(66, 96), n=(6, 8), sep=110),
}


def to_px(x, y):
    return (np.asarray(x) - X0) / RES, (Y1 - np.asarray(y)) / RES


def lookup(arr, x, y):
    px, py = to_px(x, y)
    i = np.clip(px.astype(np.int64), 0, NX - 1)
    j = np.clip(py.astype(np.int64), 0, NY - 1)
    return arr[j, i]


def lookup_bilinear(arr, x, y):
    px, py = to_px(x, y)
    px, py = px - 0.5, py - 0.5
    i0 = np.clip(np.floor(px).astype(np.int64), 0, NX - 2)
    j0 = np.clip(np.floor(py).astype(np.int64), 0, NY - 2)
    fx, fy = np.clip(px - i0, 0, 1), np.clip(py - j0, 0, 1)
    a, b = arr[j0, i0], arr[j0, i0 + 1]
    c, d = arr[j0 + 1, i0], arr[j0 + 1, i0 + 1]
    return (a * (1 - fx) + b * fx) * (1 - fy) + (c * (1 - fx) + d * fx) * fy


def seg_dist(px, py, ax, ay, bx, by):
    """distance from points (n) to segments (m) -> (n, m)"""
    px, py = px[:, None], py[:, None]
    dx, dy = bx - ax, by - ay
    L2 = np.maximum(dx * dx + dy * dy, 1e-9)
    t = np.clip(((px - ax) * dx + (py - ay) * dy) / L2, 0, 1)
    qx, qy = ax + t * dx, ay + t * dy
    return np.hypot(px - qx, py - qy)


def small_islands(mask, min_cells):
    """cells of 4-connected components of mask smaller than min_cells (label propagation + pointer jumping)"""
    H, W = mask.shape
    big = H * W
    idx = np.arange(H * W).reshape(H, W)
    lab = np.where(mask, idx, big)
    while True:
        m = lab.copy()
        m[1:, :] = np.minimum(m[1:, :], lab[:-1, :])
        m[:-1, :] = np.minimum(m[:-1, :], lab[1:, :])
        m[:, 1:] = np.minimum(m[:, 1:], lab[:, :-1])
        m[:, :-1] = np.minimum(m[:, :-1], lab[:, 1:])
        m = np.where(mask, m, big).ravel()
        for _ in range(6):
            v = m < big
            m[v] = m[m[v]]
        m = m.reshape(H, W)
        if np.array_equal(m, lab):
            break
        lab = m
    v = lab[mask]
    u, cnt = np.unique(v, return_counts=True)
    smallset = u[cnt < min_cells]
    out = np.zeros_like(mask)
    out[mask] = np.isin(v, smallset)
    return out


class City:
    def __init__(self, seed=11):
        t0 = time.time()
        self.rng = random.Random(seed)
        self.districts = []
        for k, d in enumerate(PLAN["districts"]):
            poly = [ll2xy(lon, lat) for lon, lat in d["ring"]]
            P = np.array(poly)
            a = 0.5 * np.sum(P[:-1, 0] * P[1:, 1] - P[1:, 0] * P[:-1, 1])
            cx = np.sum((P[:-1, 0] + P[1:, 0]) * (P[:-1, 0] * P[1:, 1] - P[1:, 0] * P[:-1, 1])) / (6 * a)
            cy = np.sum((P[:-1, 1] + P[1:, 1]) * (P[:-1, 0] * P[1:, 1] - P[1:, 0] * P[:-1, 1])) / (6 * a)
            th = 0.0 if d["id"] in ("d01", "d12") else math.atan2(cy, cx)
            self.districts.append(dict(k=k + 1, id=d["id"], name=d["name"], poly=poly, area=d["area_km2"],
                                       th=th, cen=(cx, cy), **DPARAM[d["id"]]))
        self.byid = {d["id"]: d for d in self.districts}
        self.lines = self._lines()
        self.cenotes = []      # (x, y, r_shaft, depth, dry, r_apron)
        self.specials = []     # footprints that clear the carpet: (cx, cy, hu, hv, th)
        self._rasters()
        print(f"  city rasters {time.time() - t0:.1f}s", flush=True)
        self._cells()
        self._towers()
        print(f"  city ready {time.time() - t0:.1f}s", flush=True)

    # ---- metro and regional lines as straight runs between plan stations
    def _lines(self):
        segs = []
        metro = [ln for ln in PLAN["transit"]["lines"] if ln["service"] == "metro"]
        other = [ln for ln in PLAN["transit"]["lines"] if ln["service"] != "metro"]
        for ln in metro:
            pts = [ll2xy(s["lon"], s["lat"]) for s in ln["stations"]]
            if ln.get("loop"):
                pts = pts + [pts[0]]
            for a, b in zip(pts[:-1], pts[1:]):
                segs.append((a, b, ln["id"]))
        S = np.array([(a[0], a[1], b[0], b[1]) for a, b, _ in segs])
        for ln in other:
            pts = [ll2xy(s["lon"], s["lat"]) for s in ln["stations"]]
            for a, b in zip(pts[:-1], pts[1:]):
                m = np.array([(a[0] + b[0]) / 2]), np.array([(a[1] + b[1]) / 2])
                if seg_dist(m[0], m[1], S[:, 0], S[:, 1], S[:, 2], S[:, 3]).min() > 400:
                    segs.append((a, b, ln["id"]))
        stations = {}
        for ln in PLAN["transit"]["lines"]:
            for s in ln["stations"]:
                stations[s["name"]] = ll2xy(s["lon"], s["lat"])
        self.stations = list(stations.items())
        A = np.array([(a[0], a[1], b[0], b[1]) for a, b, _ in segs])
        d = seg_dist(np.array([0.0]), np.array([0.0]), A[:, 0], A[:, 1], A[:, 2], A[:, 3])[0]
        print(f"  viaduct segments {len(segs)}; nearest viaduct to the summit temple {d.min():.0f} m "
              f"({'OK, beyond 500 m' if d.min() > 500 else 'INSIDE 500 m'})", flush=True)
        return segs

    def _rasters(self):
        rng = self.rng
        dimg = Image.new("L", (NX, NY), 0)
        dd = ImageDraw.Draw(dimg)
        for d in self.districts:
            px, py = to_px(*zip(*d["poly"]))
            dd.polygon(list(zip(px.tolist(), py.tolist())), fill=d["k"])
        self.DIST = np.array(dimg)
        # forest corridors along district boundaries (not on the old-core edge)
        fimg = Image.new("L", (NX, NY), 0)
        fd = ImageDraw.Draw(fimg)
        for d in self.districts:
            if d["id"] in ("d01",):
                continue
            P = d["poly"]
            for a, b in zip(P[:-1], P[1:]):
                ra, rb = math.hypot(*a), math.hypot(*b)
                if ra < 3000 and rb < 3000:
                    continue
                if d["id"] == "d12" or (ra > 33000 and rb > 33000):
                    continue
                # 300-800 m wide, edges wavering (never a ruled strip: it reads as an airfield)
                L_ = math.hypot(b[0] - a[0], b[1] - a[1])
                if L_ < 1:
                    continue
                nx_, ny_ = -(b[1] - a[1]) / L_, (b[0] - a[0]) / L_
                nseg_ = max(1, int(L_ // 120))
                for q in range(nseg_ + 1):
                    f = q / nseg_
                    x_, y_ = a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f
                    w = 300 + 500 * vnoise(x_, y_, 2500.0, 5).item()
                    w *= 0.75 + 0.5 * vnoise(x_, y_, 400.0, 6).item()
                    off = (vnoise(x_, y_, 900.0, 7).item() - 0.5) * 220
                    px_, py_ = to_px(x_ + nx_ * off, y_ + ny_ * off)
                    rr_ = w / 2 / RES
                    fd.ellipse([float(px_ - rr_), float(py_ - rr_), float(px_ + rr_), float(py_ + rr_)], fill=255)
        # ring avenue round the old core: kept clear (paving), and K'iwik joins the core without a corridor
        self.F = np.array(fimg) > 0
        inside = self.DIST > 0
        # cluster centres (jittered grid tuned to the canon cluster count) and their cenote parks
        self.clusters = self._cluster_centres()
        pimg = Image.new("L", (NX, NY), 0)
        pd = ImageDraw.Draw(pimg)
        protect = Image.new("L", (NX, NY), 0)
        prd = ImageDraw.Draw(protect)
        cen_img = Image.new("I", (NX, NY), 0)
        cd = ImageDraw.Draw(cen_img)

        def disc(draw, x, y, r, fill):
            px, py = to_px(x, y)
            rr = r / RES
            draw.ellipse([float(px - rr), float(py - rr), float(px + rr), float(py + rr)], fill=fill)

        def add_cenote(x, y, r, depth, dry, park_r):
            apron = 1.8 * r
            self.cenotes.append((x, y, r, depth, dry, apron))
            disc(cd, x, y, apron + 4, len(self.cenotes))
            if park_r > 0:
                disc(pd, x, y, park_r, 255)

        for w in PLAN["water"]:
            if w["kind"] != "cenote":
                continue
            x, y = ll2xy(w["lon"], w["lat"])
            r = float(w["radius_m"])
            park = 0 if "T'Hó" in w["name"] else max(150.0, 2.6 * r)
            add_cenote(x, y, r, float(w["water_below_rim_m"]), False, park)
        for c in self.clusters:
            x, y = c["x"], c["y"]
            disc(prd, x, y, 300, 255)
            a = rng.uniform(0, 2 * math.pi)
            dist = rng.uniform(400, 470)
            px_, py_ = x + dist * math.cos(a), y + dist * math.sin(a)
            if any(math.hypot(px_ - cx, py_ - cy) < 400 for cx, cy, *_ in self.cenotes):
                continue
            park_r = rng.uniform(100, 150)
            r = rng.uniform(18, 0.28 * park_r)
            dry = rng.random() < 1 / 6
            depth = rng.uniform(6.0, 9.5)
            add_cenote(px_, py_, r, depth, dry, park_r)
            c["park"] = (px_, py_, park_r)
        park = np.array(pimg) > 0
        prot = np.array(protect) > 0
        self.CEN = np.array(cen_img, dtype=np.int32)
        # winding forest bands inside the large districts, tuned so forest + parks = 36 % of the district area
        allow = inside & ~np.isin(self.DIST, [self.byid["d01"]["k"], self.byid["d02"]["k"], self.byid["d12"]["k"]])
        # noise at 50 m, upsampled
        cs = 5
        gx = X0 + (np.arange(NX // cs) + 0.5) * RES * cs
        gy = Y1 - (np.arange(NY // cs) + 0.5) * RES * cs
        GX, GY = np.meshgrid(gx, gy)
        nz = fbm(GX, GY, 5200.0, 77, oct=3).astype(np.float32)
        nz = np.array(Image.fromarray(nz).resize((NX, NY), Image.BILINEAR))
        base = (self.F | park) & inside
        tot = inside.sum()
        # radial weight: the inner city keeps corridors and parks only; the winding bands grow toward the edge
        # (canon: forest also lies "beyond the edge (Tecoh, the north corridor)")
        RX = X0 + (np.arange(NX) + 0.5) * RES
        RY = Y1 - (np.arange(NY) + 0.5) * RES
        rr = np.hypot(RX[None, :].astype(np.float32), RY[:, None].astype(np.float32))
        wr = np.clip((rr - 6000.0) / 9000.0, 0.0, 1.0) * 1.6 + 0.15
        wr[np.isin(self.DIST, [self.byid["d10"]["k"], self.byid["d11"]["k"]])] *= 1.5
        del rr
        # tune at 50 m: winding bands, then built islands under 2 km2 cut off by forest become forest too
        # (a cluster never stands on an island in forest: canon failure mode d)
        def pool(m):
            return m[:NY // cs * cs, :NX // cs * cs].reshape(NY // cs, cs, NX // cs, cs).mean(axis=(1, 3)) > 0.5
        base_c, inside_c, allow_c, prot_c = pool(base), pool(inside), pool(allow), pool(prot)
        nz_c, wr_c = nz[::cs, ::cs][:NY // cs, :NX // cs], wr[::cs, ::cs][:NY // cs, :NX // cs]
        lo, hi = 0.02, 0.10
        for _ in range(9):
            b = 0.5 * (lo + hi)
            band_c = (np.abs(nz_c - 0.5) < b * wr_c) & allow_c & ~prot_c
            isl = small_islands(inside_c & ~(base_c | band_c), 2.0e6 / (RES * cs) ** 2)
            share = ((base_c | band_c | isl) & inside_c).sum() / inside_c.sum()
            if share < 0.36:
                lo = b
            else:
                hi = b
        self.band_b = bw = b
        up = np.array(Image.fromarray(((band_c | isl) * 255).astype(np.uint8)).resize((NX // cs * cs, NY // cs * cs),
                                                                                    Image.NEAREST)) > 0
        band = np.zeros_like(inside)
        band[:up.shape[0], :up.shape[1]] = up
        forest = (base | band) & inside
        # top-up: built land with no cluster within 750 m gets one (and its cenote park), so the count holds
        rng2 = random.Random(5)
        have = np.array([(c["x"], c["y"]) for c in self.clusters if not c.get("park_only")])
        added = 0
        for d in self.districts:
            if not d["tw"]:
                continue
            P = np.array(d["poly"])
            gx_ = np.arange(P[:, 0].min(), P[:, 0].max(), 450.0)
            gy_ = np.arange(P[:, 1].min(), P[:, 1].max(), 450.0)
            GX_, GY_ = [a.ravel() for a in np.meshgrid(gx_, gy_)]
            ok = (lookup(self.DIST, GX_, GY_) == d["k"]) & ~lookup(forest, GX_, GY_)
            for x, y in zip(GX_[ok], GY_[ok]):
                if np.min(np.hypot(have[:, 0] - x, have[:, 1] - y)) < 750:
                    continue
                ring = [lookup(forest, np.array([x + 300 * math.cos(q)]), np.array([y + 300 * math.sin(q)]))[0]
                        for q in np.linspace(0, 2 * np.pi, 8, endpoint=False)]
                if sum(ring) > 2:
                    continue
                self.clusters.append(dict(x=float(x), y=float(y), d=d["id"]))
                have = np.vstack([have, [x, y]])
                added += 1
                a_ = rng2.uniform(0, 2 * math.pi)
                px_, py_ = x + 430 * math.cos(a_), y + 430 * math.sin(a_)
                if any(math.hypot(px_ - cx, py_ - cy) < 400 for cx, cy, *_ in self.cenotes):
                    continue
                park_r = rng2.uniform(100, 140)
                r = rng2.uniform(18, 0.28 * park_r)
                self.cenotes.append((px_, py_, r, rng2.uniform(6.0, 9.5), rng2.random() < 1 / 6, 1.8 * r))
                disc(cd, px_, py_, 1.8 * r + 4, len(self.cenotes))
                disc(pd, px_, py_, park_r, 255)
        forest |= (np.array(pimg) > 0) & inside
        self.CEN = np.array(cen_img, dtype=np.int32)
        print(f"  top-up clusters {added}", flush=True)
        self.forest_share = forest.sum() / tot
        inner = inside & (np.hypot(*np.meshgrid(RX, RY)) < 10000)
        print(f"  forest share inside 10 km of T'Hó {100 * (forest & inner).sum() / inner.sum():.1f} %", flush=True)
        # sakbe strips (viaduct + causeway), plazas and special footprints
        kimg = Image.new("L", (NX, NY), 0)
        kd = ImageDraw.Draw(kimg)
        for (la, lb, _) in self.lines:
            pa, pb = to_px(*la), to_px(*lb)
            kd.line([(float(pa[0]), float(pa[1])), (float(pb[0]), float(pb[1]))], fill=255, width=int(84 / RES))
        # ring avenue round the old core (40 m), drawn as a strip
        ring = [(2800 * math.cos(t), 2800 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 361)]
        rp = [tuple(float(v) for v in to_px(*p)) for p in ring]
        kd.line(rp, fill=255, width=int(40 / RES))
        K = np.array(kimg) > 0
        self.LU = np.zeros((NY, NX), np.uint8)
        self.LU[inside] = 1
        self.LU[K & inside] = 3
        self.LU[forest] = 2
        self._special_footprints()
        simg = Image.fromarray(self.LU)
        sd = ImageDraw.Draw(simg)
        for (cx, cy, hu, hv, th) in self.specials:
            ux, uy, vx, vy = math.cos(th), math.sin(th), -math.sin(th), math.cos(th)
            pts = [(cx + a * hu * ux + b * hv * vx, cy + a * hu * uy + b * hv * vy)
                   for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
            sd.polygon([tuple(float(v) for v in to_px(*p)) for p in pts], fill=4)
        self.LU = np.array(simg)
        self.forest_f = (self.LU == 2).astype(np.float32)
        print(f"  forest and cenote-park share {100 * self.forest_share:.1f} % of {tot * RES * RES / 1e6:.0f} km2 "
              f"(band half-width {bw:.3f})", flush=True)

    def _cluster_centres(self):
        tower_ds = [d for d in self.districts if d["tw"]]
        target = 820

        def gen(s, rng):
            out = []
            for d in tower_ds:
                P = np.array(d["poly"])
                x0, x1, y0, y1 = P[:, 0].min(), P[:, 0].max(), P[:, 1].min(), P[:, 1].max()
                xs = np.arange(x0 + s / 2, x1, s)
                ys = np.arange(y0 + s / 2, y1, s)
                XX, YY = np.meshgrid(xs, ys)
                XX = XX + (np.array([rng.uniform(-0.3, 0.3) for _ in range(XX.size)]).reshape(XX.shape)) * s
                YY = YY + (np.array([rng.uniform(-0.3, 0.3) for _ in range(YY.size)]).reshape(YY.shape)) * s
                XX, YY = XX.ravel(), YY.ravel()
                ok = (lookup(self.DIST, XX, YY) == d["k"]) & ~lookup(self.F, XX, YY)
                for a_ in np.linspace(0, 2 * np.pi, 8, endpoint=False):   # no corridor inside the cluster
                    ok &= ~lookup(self.F, XX + 280 * np.cos(a_), YY + 280 * np.sin(a_))
                for x, y in zip(XX[ok], YY[ok]):
                    out.append(dict(x=float(x), y=float(y), d=d["id"]))
            return out

        lo, hi = 600.0, 1300.0
        for _ in range(14):
            s = 0.5 * (lo + hi)
            n = len(gen(s, random.Random(3)))
            if n > target:
                lo = s
            else:
                hi = s
        cl = gen(s, random.Random(3))
        self.cluster_spacing = s
        # park-only centres in K'iwik and Cholul (every cluster faces a park; these districts have parks, no towers)
        for did in ("d02", "d05"):
            d = self.byid[did]
            P = np.array(d["poly"])
            for x in np.arange(P[:, 0].min() + 600, P[:, 0].max(), 1200):
                for y in np.arange(P[:, 1].min() + 600, P[:, 1].max(), 1200):
                    if lookup(self.DIST, np.array([x]), np.array([y]))[0] == d["k"]:
                        cl.append(dict(x=float(x), y=float(y), d=did, park_only=True))
        return cl

    def _special_footprints(self):
        L = {l["name"]: ll2xy(l["lon"], l["lat"]) for l in PLAN["landmarks"]}
        self.L = L
        sp = self.specials
        sp.append((0.0, 0.0, 300.0, 220.0, 0.0))                     # sacred zone (paving line)
        sp.append((0.0, 550.0, 150.0, 100.0, 0.0))                   # civic plaza
        for nm in ("League council hall", "Water court", "Draw-rights exchange", "Aquifer Commission house and crisis room",
                   "Bean house (treasury reserve)"):
            x, y = L[nm]
            sp.append((x, y, 50.0, 35.0, 0.0))
        th = self.byid["d02"]["th"]
        kx, ky = L["K'iwik market halls"]
        self.market_halls = []
        for i in range(-1, 2):
            for j in range(-1, 1):
                cx = kx + i * 170 * math.cos(th) - (j + 0.5) * 70 * math.sin(th)
                cy = ky + i * 170 * math.sin(th) + (j + 0.5) * 70 * math.cos(th)
                self.market_halls.append((cx, cy, 70.0, 20.0, th))
                sp.append((cx, cy, 76.0, 26.0, th))
        ix, iy = L["Itzimná interchange"]
        # hall along the L2 west-east line through the interchange
        self.itz = (ix, iy, 210.0, 35.0, 0.0)
        sp.append((ix, iy, 220.0, 50.0, 0.0))
        self.venues = []
        for name, (x, y), hu, hv, h in (("mat", (6800.0, -2600.0), 85.0, 60.0, 34.0),
                                        ("stadium", (-7600.0, -4900.0), 130.0, 100.0, 52.0),
                                        ("velodrome", (-6000.0, 2000.0), 125.0, 45.0, 14.0)):
            th = self.districts[lookup(self.DIST, np.array([x]), np.array([y]))[0] - 1]["th"]
            self.venues.append((name, x, y, hu, hv, th, h))
            sp.append((x, y, hu + 25, hv + 25, th))
        ux, uy = L["Umán works (cordage, composite hulls, solar)"]
        th = self.byid["d09"]["th"]
        self.works = []
        for i in range(-1, 3):
            for j in range(-1, 1):
                cx = ux + i * 260 * math.cos(th) - (j + 0.5) * 110 * math.sin(th)
                cy = uy + i * 260 * math.sin(th) + (j + 0.5) * 110 * math.cos(th)
                self.works.append((cx, cy, 110.0, 35.0, th))
                sp.append((cx, cy, 118.0, 42.0, th))
        self.aguada = (-8600.0, -6000.0, 160.0, 100.0, th)
        sp.append((-8600.0, -6000.0, 175.0, 115.0, th))

    # ---- street grid cells per district
    def _cells(self):
        rows = []
        for d in self.districts:
            rng = random.Random(1000 + d["k"])
            th = d["th"]
            c, s = math.cos(th), math.sin(th)
            P = np.array(d["poly"])
            U = P[:, 0] * c + P[:, 1] * s
            V = -P[:, 0] * s + P[:, 1] * c

            def lines(lo, hi):
                g, sw, x, k = [], [], lo - 120, 0
                while x < hi + 120:
                    g.append(x)
                    sw.append(20.0 if k % 5 == 0 else 11.0)
                    x += rng.uniform(*d["pitch"])
                    k += 1
                return np.array(g), np.array(sw)
            gu, su = lines(U.min(), U.max())
            gv, sv = lines(V.min(), V.max())
            u0 = gu[:-1] + su[:-1] / 2
            u1 = gu[1:] - su[1:] / 2
            v0 = gv[:-1] + sv[:-1] / 2
            v1 = gv[1:] - sv[1:] / 2
            I, J = np.meshgrid(np.arange(len(u0)), np.arange(len(v0)), indexing="ij")
            I, J = I.ravel(), J.ravel()
            uc, vc = (u0[I] + u1[I]) / 2, (v0[J] + v1[J]) / 2
            hu, hv = (u1[I] - u0[I]) / 2, (v1[J] - v0[J]) / 2
            xc, yc = uc * c - vc * s, uc * s + vc * c
            ok = np.ones(len(xc), bool)
            for a, b in ((0, 0), (-0.95, -0.95), (0.95, -0.95), (0.95, 0.95), (-0.95, 0.95), (0, 0.95), (0, -0.95),
                         (0.95, 0), (-0.95, 0)):
                px = xc + a * hu * c - b * hv * s
                py = yc + a * hu * s + b * hv * c
                ok &= (lookup(self.DIST, px, py) == d["k"]) & (lookup(self.LU, px, py) == 1)
            n = ok.sum()
            rows.append(np.stack([xc[ok], yc[ok], hu[ok], hv[ok], np.full(n, th), np.full(n, d["k"]),
                                  I[ok], J[ok]], 1))
        C = np.concatenate(rows)
        self.cells = C
        self.cell_type = np.zeros(len(C), np.int8)    # 0 G2, 1 tower
        self.tower_par = {}
        print(f"  {len(C)} street-grid cells", flush=True)

    def _towers(self):
        rng = random.Random(42)
        C = self.cells
        # spatial hash on 250 m bins
        bins = {}
        for idx, (x, y) in enumerate(C[:, :2]):
            bins.setdefault((int(x // 250), int(y // 250)), []).append(idx)
        n_cl, n_tw = 0, 0
        for cl in self.clusters:
            if cl.get("park_only"):
                continue
            d = self.byid[cl["d"]]
            bx, by = int(cl["x"] // 250), int(cl["y"] // 250)
            cand = []
            for i in range(bx - 2, bx + 3):
                for j in range(by - 2, by + 3):
                    cand += bins.get((i, j), [])
            if not cand:
                continue
            cand = np.array(cand)
            cand = cand[C[cand, 5] == d["k"]]
            dist = np.hypot(C[cand, 0] - cl["x"], C[cand, 1] - cl["y"])
            keep = dist < 320
            cand, dist = cand[keep], dist[keep]
            order = cand[np.argsort(dist + np.array([rng.uniform(0, 40) for _ in dist]))]
            want = rng.randint(*d["n"])
            placed = []
            for idx in order:
                if len(placed) >= want:
                    break
                x, y = C[idx, 0], C[idx, 1]
                if any(math.hypot(x - a, y - b) < d["sep"] for a, b in placed):
                    continue
                hu, hv = C[idx, 2], C[idx, 3]
                if min(hu, hv) < 16:
                    continue
                # a tower always rises out of courtyard streets: built ground all round it
                ring1 = [lookup(self.LU, np.array([x + 110 * math.cos(q)]), np.array([y + 110 * math.sin(q)]))[0]
                         for q in np.linspace(0, 2 * np.pi, 8, endpoint=False)]
                ring2 = [lookup(self.LU, np.array([x + 210 * math.cos(q)]), np.array([y + 210 * math.sin(q)]))[0]
                         for q in np.linspace(0, 2 * np.pi, 12, endpoint=False)]
                if sum(v in (1, 3) for v in ring1) < 7 or sum(v in (1, 3) for v in ring2) < 9:
                    continue
                placed.append((x, y))
                n = rng.choice(d["tw"])
                # broad, never slender: canon height <= 2 x long face and <= 3 x short face; the layout keeps
                # a margin (long face >= H/1.9, short face >= H/2.6) so no tower reads as a shaft
                H = n * STOREY
                Lmax = min(45.0, 2 * max(hu, hv) - 6)
                Dmax = min(30.0, 2 * min(hu, hv) - 6)
                L = min(max(rng.uniform(32, 45), H / 1.9), Lmax)
                D = min(max(rng.uniform(22, 30), H / 2.6), Dmax, L - 3)
                while n > 6 and (n * STOREY > 2 * L or n * STOREY > 3 * D):
                    n -= 1
                along_u = hu >= hv
                if rng.random() < 0.3:
                    along_u = not along_u
                if d["id"] == "d03":
                    col = PGREY if rng.random() < d.get("grey", 0.2) else rng.choice(CREAMS)
                else:
                    col = rng.choices([rng.choice(CREAMS), PGREY, OCHRE, PINK], [60, 20, 10, 10])[0]
                band = TURQ if rng.random() < 0.75 else ACHIOTE
                self.cell_type[idx] = 1
                self.tower_par[idx] = dict(n=n, L=L, D=D, along_u=along_u, col=jitter(col, rng, 0.02), band=band)
            if placed:
                n_cl += 1
                n_tw += len(placed)
        self.n_clusters, self.n_towers = n_cl, n_tw
        print(f"  clusters {n_cl} (spacing {self.cluster_spacing:.0f} m), towers {n_tw} "
              f"(canon: about 820 and 6,400)", flush=True)


# ------------------------------------------------------------------ geometry for one view
def tower_geom(S, x, y, th, p, lod):
    n, L, D = p["n"], p["L"], p["D"]
    t = th if p["along_u"] else th + math.pi / 2
    hu, hv = L / 2, D / 2
    H = n * STOREY
    col, band = p["col"], p["band"]
    # hammock floors (double height, storey indices)
    hf = []
    if n >= 18:
        hf = [int(round(0.42 * n)), int(round(0.74 * n))]
    elif n >= 8:
        hf = [int(round(0.52 * n))]
    hf = [k for k in hf if 2 <= k <= n - 4]
    if lod >= 3:
        S.obox(x, y, hu, hv, t, 0, H + STOREY, SCREEN, col)
        S.decal(x, y, D / 6, D / 6, t, H + STOREY + 0.1, COURT_DARK)
        return
    S.obox(x, y, hu, hv, t, 0, 2 * STOREY, HAMMOCK, COLONNADE)
    z = 2 * STOREY
    for k in hf:
        zk = k * STOREY
        if zk > z:
            S.obox(x, y, hu, hv, t, z, zk, HAMMOCK, col)
        if lod <= 1:
            S.obox(x, y, hu - 0.8, hv - 4.0, t, zk, zk + 2 * STOREY, HAMMOCK, col, HAMMOCK)
            # the short end walls run straight through the hammock floor: the outline never narrows
            for sgn in (1, -1):
                S.obox(x + sgn * (hu - 0.4) * math.cos(t), y + sgn * (hu - 0.4) * math.sin(t), 0.4, hv, t,
                       zk, zk + 2 * STOREY, HAMMOCK, col, col)
        else:
            S.obox(x, y, hu, hv, t, zk, zk + 2 * STOREY, HAMMOCK, col, HAMMOCK)
        z = zk + 2 * STOREY
    S.obox(x, y, hu, hv, t, z, H - STOREY, ROOF, col)
    S.obox(x, y, hu, hv, t, H - STOREY, H, ROOF, band)
    a = D / 6.0
    if lod <= 1:
        w = 0.7
        S.obox(x + (hu - w / 2) * math.cos(t), y + (hu - w / 2) * math.sin(t), w / 2, hv, t, H, H + STOREY, SCREEN, SCREEN)
        S.obox(x - (hu - w / 2) * math.cos(t), y - (hu - w / 2) * math.sin(t), w / 2, hv, t, H, H + STOREY, SCREEN, SCREEN)
        S.obox(x - (hv - w / 2) * math.sin(t), y + (hv - w / 2) * math.cos(t), hu - w, w / 2, t, H, H + STOREY, SCREEN, SCREEN)
        S.obox(x + (hv - w / 2) * math.sin(t), y - (hv - w / 2) * math.cos(t), hu - w, w / 2, t, H, H + STOREY, SCREEN, SCREEN)
        S.decal(x, y, a, a, t, H + 0.08, COURT_DARK)
        # solar panels either side of the air court
        sl = (hu - 1.6 - a - 1.5) / 2
        if sl > 1:
            for sgn in (1, -1):
                off = a + 1.5 + sl
                solar_rows(S, np.array([[x + sgn * off * math.cos(t), y + sgn * off * math.sin(t), sl, hv - 2.2, t,
                                         H + 0.5]]))
    else:
        S.obox(x, y, hu, hv, t, H, H + STOREY, SCREEN, SCREEN)
        S.decal(x, y, a, a, t, H + STOREY + 0.08, COURT_DARK)


def solar_rows(S, a):
    """solar panels as parallel rows with walkways between, never one dark sheet (a dark sheet reads as a pool)"""
    cx, cy, hu, hv, th, z = a.T
    nrow = np.maximum(2, np.round(hv / 2.4)).astype(int)
    out = []
    for k in range(int(nrow.max())):
        m = k < nrow
        f = (2 * k + 1) / nrow[m] - 1
        off = f * hv[m]
        out.append(np.stack([cx[m] - off * np.sin(th[m]), cy[m] + off * np.cos(th[m]), hu[m],
                             np.minimum(0.8, hv[m] / nrow[m] * 0.55), th[m], z[m]], 1))
    b = np.concatenate(out)
    S.decal(b[:, 0], b[:, 1], b[:, 2], b[:, 3], b[:, 4], b[:, 5], SOLAR)


def g2_colour(rng):
    return jitter(rng.choices([rng.choice(CREAMS), PGREY, OCHRE, PINK], [84, 9, 5, 2])[0], rng, 0.03)


def ring_parts(hu, hv, dp):
    """the four strips of a perimeter ring in local (u, v): (cu, cv, hu, hv)"""
    return [(0.0, hv - dp / 2, hu, dp / 2), (0.0, -hv + dp / 2, hu, dp / 2),
            (hu - dp / 2, 0.0, dp / 2, hv - dp), (-hu + dp / 2, 0.0, dp / 2, hv - dp)]


def build_view(S, city, view):
    cam = np.array(view["pos"])
    fa = math.radians(view["az"])
    fwd = np.array([math.sin(fa), math.cos(fa)])
    half = math.radians(view["hfov"] / 2 + 6)
    fpx2 = 1920.0 / math.tan(math.radians(view["hfov"] / 2))   # LOD in final (3840 px) pixels
    max_d = view["max_d"]
    C = city.cells
    dx, dy = C[:, 0] - cam[0], C[:, 1] - cam[1]
    d = np.hypot(dx, dy)
    d3 = np.sqrt(d * d + cam[2] ** 2)
    ang = np.arctan2(dx, dy) - fa
    ang = (ang + np.pi) % (2 * np.pi) - np.pi
    vis = (d < max_d) & ((np.abs(ang) <= half + np.arctan2(120, np.maximum(d, 1))) | (d < 300))
    mpp = d3 / fpx2
    lod = np.where(mpp < 1.0, 0, np.where(mpp < 2.8, 1, np.where(mpp < 6.0, 2, 3)))
    idx = np.nonzero(vis)[0]
    print(f"  cells in view {len(idx)} (lod0 {np.sum(lod[idx] == 0)}, lod1 {np.sum(lod[idx] == 1)}, "
          f"lod2 {np.sum(lod[idx] == 2)}, lod3 {np.sum(lod[idx] == 3)})", flush=True)
    tho_k = city.byid["d01"]["k"]
    boxes = {k: [] for k in ("cx", "cy", "hu", "hv", "th", "z0", "z1", "top", "su")}

    def B(cx, cy, hu, hv, th, z0, z1, top, su):
        for k, v in zip(boxes, (cx, cy, hu, hv, th, z0, z1, top, su)):
            boxes[k].append(v)

    trees, solar, tanks = [], [], []
    n_tw = 0
    for i in idx:
        x, y, hu, hv, th, dk, I, J = C[i]
        dk = int(dk)
        rng = random.Random(int(I) * 7919 + int(J) * 104729 + dk * 13)
        Lo = int(lod[i])
        c, s = math.cos(th), math.sin(th)
        dist = city.districts[dk - 1]
        if city.cell_type[i] == 1:
            tower_geom(S, x, y, th, city.tower_par[i], Lo)
            n_tw += 1
            continue
        lo_s, hi_s = dist["g2"]
        col = g2_colour(rng)
        roof = jitter(G2_ROOF, rng, 0.03)
        if dk == tho_k and rng.random() < 0.7:
            # courtyard houses: 2 x 2 or 2 x 3 houses, each round its own patio
            nu = 2 if hu < 33 else 3
            nv = 2
            if Lo >= 2:
                h = rng.choice([2, 3, 3, 4]) * STOREY + 0.8
                B(x, y, hu, hv, th, 0, h, roof, col)
                continue
            for a in range(nu):
                for b in range(nv):
                    lhu, lhv = hu / nu, hv / nv
                    lu = -hu + lhu * (2 * a + 1)
                    lv = -hv + lhv * (2 * b + 1)
                    cx, cy = x + lu * c - lv * s, y + lu * s + lv * c
                    h = rng.choice([2, 2, 3, 3, 4]) * STOREY + 0.8
                    hcol = g2_colour(rng)
                    dp = rng.uniform(6.0, 8.0)
                    if lhu - dp < 4 or lhv - dp < 4 or Lo == 1:
                        B(cx, cy, lhu - 0.3, lhv - 0.3, th, 0, h, roof, hcol)
                        continue
                    for pu, pv, phu, phv in ring_parts(lhu - 0.3, lhv - 0.3, dp):
                        B(cx + pu * c - pv * s, cy + pu * s + pv * c, phu, phv, th, 0, h, roof, hcol)
                    if rng.random() < 0.5:
                        trees.append((cx, cy, min(lhu, lhv) - dp - 1.0, 0.0))
            continue
        base = rng.randint(lo_s, hi_s)
        if Lo >= 3:
            h = base * STOREY + 1.0
            B(x, y, hu, hv, th, 0, h, tuple(v * 0.92 for v in roof), col)
            continue
        dp = rng.uniform(12.0, 14.0)
        kind = rng.random()
        if kind < 0.04:
            # a small paved square with one tree
            if Lo <= 1:
                trees.append((x, y, 6.0, 0.0))
            continue
        if kind < 0.08 or hu - dp < 6 or hv - dp < 6:
            # a G3 colonnaded hall (school, ward, market hall): long, low, flat solar roof
            h = rng.choice([2, 3]) * STOREY + 1.0
            B(x, y, hu, hv, th, 0, h, roof, col)
            if Lo <= 2:
                solar.append((x, y, hu * 0.8, hv * 0.6, th, h + 0.35))
            continue
        if Lo == 2:
            for pu, pv, phu, phv in ring_parts(hu, hv, dp):
                st = min(hi_s, max(lo_s, base + rng.choice([-1, 0, 0, 1])))
                B(x + pu * c - pv * s, y + pu * s + pv * c, phu, phv, th, 0, st * STOREY + 1.0, roof, col)
            continue
        for pu, pv, phu, phv in ring_parts(hu, hv, dp):
            if Lo == 0:
                # lots of their own height (at most one storey off the block)
                long_u = phu >= phv
                ln = 2 * (phu if long_u else phv)
                nl = max(1, min(4, int(ln // 26)))
                for k in range(nl):
                    f0, f1 = k / nl, (k + 1) / nl
                    if long_u:
                        lu0, lu1 = pu - phu + 2 * phu * f0, pu - phu + 2 * phu * f1
                        lcu, lcv, lhu_, lhv_ = (lu0 + lu1) / 2, pv, (lu1 - lu0) / 2, phv
                    else:
                        lv0, lv1 = pv - phv + 2 * phv * f0, pv - phv + 2 * phv * f1
                        lcu, lcv, lhu_, lhv_ = pu, (lv0 + lv1) / 2, phu, (lv1 - lv0) / 2
                    st = min(hi_s, max(lo_s, base + rng.choice([-1, 0, 0, 0, 1])))
                    h = st * STOREY + 1.0
                    cx, cy = x + lcu * c - lcv * s, y + lcu * s + lcv * c
                    B(cx, cy, lhu_, lhv_, th, 0, h, roof, jitter(col, rng, 0.015))
                    if rng.random() < 0.45 and lhu_ > 5 and lhv_ > 4:
                        solar.append((cx, cy, lhu_ * 0.6, lhv_ * 0.5, th, h + 0.35))
                    elif rng.random() < 0.25:
                        tanks.append((cx + rng.uniform(-3, 3), cy + rng.uniform(-3, 3), th, h))
            else:
                st = min(hi_s, max(lo_s, base + rng.choice([-1, 0, 0, 1])))
                B(x + pu * c - pv * s, y + pu * s + pv * c, phu, phv, th, 0, st * STOREY + 1.0, roof, col)
        if Lo == 0 and min(hu, hv) - dp > 9:
            trees.append((x + rng.uniform(-4, 4), y + rng.uniform(-4, 4), min(5.5 + rng.uniform(0, 1.5), min(hu, hv) - dp - 3), 0))
    if boxes["cx"]:
        S.obox(*(np.array(boxes[k]) for k in ("cx", "cy", "hu", "hv", "th", "z0", "z1")),
               np.array(boxes["top"]), np.array(boxes["su"]))
    if solar:
        solar_rows(S, np.array(solar))
    if tanks:
        a = np.array(tanks)
        S.obox(a[:, 0], a[:, 1], 1.2, 1.2, a[:, 2], a[:, 3], a[:, 3] + 2.0, SCREEN, SCREEN)
    if trees:
        a = np.array(trees)
        r = np.maximum(a[:, 2], 2.0)
        S.prism(a[:, 0], a[:, 1], r * 1.15, a[:, 3] + 4.0, a[:, 3] + 4.0 + 1.4 * r, TREE, seg=10)
    print(f"  towers in view {n_tw}", flush=True)
    add_viaducts(S, city, cam, fa, half, max_d, fpx2)
    add_landmarks(S, city, cam, fpx2)


def add_viaducts(S, city, cam, fa, half, max_d, fpx2):
    for (a, b, lid) in city.lines:
        ax, ay = a
        bx, by = b
        L = math.hypot(bx - ax, by - ay)
        if L < 1:
            continue
        th = math.atan2(by - ay, bx - ax)
        nseg = max(1, int(L // 400))
        for k in range(nseg):
            f0, f1 = k / nseg, (k + 1) / nseg
            sx, sy = ax + (bx - ax) * f0, ay + (by - ay) * f0
            ex, ey = ax + (bx - ax) * f1, ay + (by - ay) * f1
            mx, my = (sx + ex) / 2, (sy + ey) / 2
            hl = L / nseg / 2
            dx, dy = mx - cam[0], my - cam[1]
            d = math.hypot(dx, dy)
            if d > max_d + hl:
                continue
            ang = (math.atan2(dx, dy) - fa + math.pi) % (2 * math.pi) - math.pi
            if abs(ang) > half + math.atan2(hl + 50, max(d, 1)) and d > hl + 100:
                continue
            mpp = math.hypot(d, cam[2]) / fpx2
            ox, oy = -math.sin(th), math.cos(th)
            # causeway road 22 m to the right of the axis
            S.obox(mx + 22 * math.sin(th), my - 22 * math.cos(th), hl + 0.5, 8.0, th, 0, 0.9, CAUSEWAY, CAUSEWAY)
            if mpp < 1.0:
                S.obox(mx, my, hl + 0.3, 5.5, th, 10.3, 12.0, VIADUCT, VIADUCT)
                for sgn in (1, -1):
                    S.obox(mx + sgn * 5.3 * ox, my + sgn * 5.3 * oy, hl + 0.3, 0.2, th, 12.0, 13.1, VIADUCT, VIADUCT)
                for sgn in (1, -1):
                    S.decal(mx + sgn * 2.4 * ox, my + sgn * 2.4 * oy, hl + 0.3, 1.5, th, 12.05, TRACKBED)
            else:
                S.obox(mx, my, hl + 0.3, 5.5, th, 10.3, 13.1, VIADUCT, VIADUCT)
            if mpp < 2.2:
                npier = int(2 * hl // 32)
                ts = (np.arange(npier) + 0.5) / max(npier, 1)
                px = sx + (ex - sx) * ts
                py = sy + (ey - sy) * ts
                if npier:
                    S.obox(px, py, 1.3, 1.3, th, 0, 10.3, VIADUCT, VIADUCT)
    for name, (x, y) in city.stations:
        if "Itzimná" in name:
            continue
        dx, dy = x - cam[0], y - cam[1]
        d = math.hypot(dx, dy)
        if d > max_d:
            continue
        # orientation of the nearest segment
        best, th = 1e9, 0.0
        for (a, b, _) in city.lines:
            if min(math.hypot(a[0] - x, a[1] - y), math.hypot(b[0] - x, b[1] - y)) < best:
                best = min(math.hypot(a[0] - x, a[1] - y), math.hypot(b[0] - x, b[1] - y))
                th = math.atan2(b[1] - a[1], b[0] - a[0])
        S.obox(x, y, 75, 13, th, 10.3, 18.0, HALL, COLONNADE)
        S.obox(x, y, 77, 14, th, 18.0, 19.0, ROOF, HALL)


def g3_hall(S, x, y, hu, hv, th, h, ring=False):
    if ring:
        c, s = math.cos(th), math.sin(th)
        for pu, pv, phu, phv in ring_parts(hu, hv, 15.0):
            S.obox(x + pu * c - pv * s, y + pu * s + pv * c, phu, phv, th, 0, h - 1.2, ROOF, HALL_SHADE)
            S.obox(x + pu * c - pv * s, y + pu * s + pv * c, phu, phv, th, h - 1.2, h, ROOF, HALL)
    else:
        S.obox(x, y, hu, hv, th, 0, h * 0.55, ROOF, HALL_SHADE)
        S.obox(x, y, hu, hv, th, h * 0.55, h, ROOF, HALL)
        solar_rows(S, np.array([[x, y, hu * 0.85, hv * 0.6, th, h + 0.4]]))


def add_landmarks(S, city, cam, fpx2):
    # --- T'Hó sacred zone (the ONE stepped form in the city)
    S.frustum(-150, 150, -150, 110, 1.0, 0, 8, PLATFORM, PLATFORM)
    # south stair, 30 wide, 16 steps of 0.5 m over 12 m
    ks = np.arange(16)
    S.obox(np.zeros(16), (-162.0 + ks * 0.75 + -149.0) / 2, 15.0, (-149.0 - (-162.0 + ks * 0.75)) / 2, 0.0,
           0.0, (ks + 1) * 0.5, PLATFORM, (214, 208, 192), PLATFORM)
    # colonnaded hall on the platform top along the south edge: pillars, back wall, roof slab with frieze
    S.obox(0.0, -128.0, 120.0, 1.0, 0.0, 8, 13, HALL, HALL)
    px = np.arange(-117.0, 118.0, 6.0)
    n = len(px)
    S.obox(px, np.full(n, -145.3), 0.7, 0.7, 0.0, 8.0, 9.7, ACHIOTE, ACHIOTE)
    S.obox(px, np.full(n, -145.3), 0.7, 0.7, 0.0, 9.7, 11.4, HALL, HALL)
    S.obox(px, np.full(n, -145.3), 0.7, 0.7, 0.0, 11.4, 13.0, TURQ, TURQ)
    S.obox(0.0, -136.5, 121.0, 10.5, 0.0, 13.0, 14.0, ROOF, ACHIOTE)
    # summit temple: three 3 m stages, set back north; stair on its south face; temple house to 21 m
    cx, cy = 40.0, 45.0
    for k, (hx, hy) in enumerate(((24, 20), (20, 16), (16, 12))):
        S.frustum(cx - hx, cx + hx, cy - hy, cy + hy, 0.6, 8 + 3 * k, 11 + 3 * k, PLATFORM, PLATFORM)
    for k in range(12):
        z1 = 8 + (k + 1) * 0.75
        y0 = cy - 20 - 3.0 + k * 0.8
        S.obox(cx, (y0 + cy - 12) / 2, 4.0, (cy - 12 - y0) / 2, 0.0, 8, z1, PLATFORM, (214, 208, 192), PLATFORM)
    S.obox(cx, cy + 2, 9.0, 4.0, 0.0, 17, 20.0, ACHIOTE, ACHIOTE)
    S.obox(cx, cy + 2, 9.3, 4.3, 0.0, 20.0, 21.0, PLATFORM, TURQ)
    # ballcourt: two sloped walls running north-south
    for sgn in (1, -1):
        xw = 200 + sgn * 11.0
        x_in, x_out = 200 + sgn * 5.0, 200 + sgn * 17.0
        x_top_in = 200 + sgn * 13.0
        y0, y1 = -123.0, -77.0
        a_in0, a_out0 = (x_in, y0, 0), (x_out, y0, 0)
        t_in0, t_out0 = (x_top_in, y0, 7), (x_out, y0, 7)
        a_in1, a_out1 = (x_in, y1, 0), (x_out, y1, 0)
        t_in1, t_out1 = (x_top_in, y1, 7), (x_out, y1, 7)
        quads = [(a_in0, a_in1, t_in1, t_in0), (t_in0, t_in1, t_out1, t_out0), (a_out1, a_out0, t_out0, t_out1),
                 (a_in0, t_in0, t_out0, a_out0), (a_in1, a_out1, t_out1, t_in1)]
        tris = []
        for qa, qb, qc, qd in quads:
            tris += [(qa, qb, qc), (qa, qc, qd)]
        S.add_oriented(np.array(tris, float), PLATFORM)
    # civic halls (G3, round sunken squares) at the plan's points, heights from the plan
    L = city.L
    for nm, h in (("League council hall", 15), ("Water court", 12), ("Draw-rights exchange", 10),
                  ("Aquifer Commission house and crisis room", 12), ("Bean house (treasury reserve)", 10)):
        x, y = L[nm]
        g3_hall(S, x, y, 45.0, 30.0, 0.0, h, ring=True)
    for (x, y, hu, hv, th) in city.market_halls:
        g3_hall(S, x, y, hu, hv, th, 9.0)
    for (x, y, hu, hv, th) in city.works:
        g3_hall(S, x, y, hu, hv, th, 16.0)
    x, y, hu, hv, th = city.itz
    g3_hall(S, x, y, hu, hv, th, 14.0)
    for name, x, y, hu, hv, th, h in city.venues:
        if name == "velodrome":
            g3_hall(S, x, y, hu, hv, th, h)
            continue
        S.obox(x, y, hu, hv, th, 0, 12.0, ROOF, COLONNADE)
        S.obox(x, y, hu, hv, th, 12.0, h - STOREY, ROOF, HALL)
        S.obox(x, y, hu, hv, th, h - STOREY, h, ROOF, TURQ)
        S.obox(x, y, hu, hv, th, h, h + 2.0, ROOF, SCREEN)
        solar_rows(S, np.array([[x, y, hu * 0.8, hv * 0.75, th, h + 0.5]]))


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


def raster(X, Y, D, ids, buf, W, H, eps=1e-6):
    """Vectorised z-buffer: buf (H*W uint64) keeps max(key), key = float32 depth bits << 32 | triangle id.
    Larger depth wins (1/z for the camera, distance toward the sun for shadow maps)."""
    xmin = np.maximum(np.ceil(X.min(1) - 0.5), 0).astype(np.int64)
    xmax = np.minimum(np.floor(X.max(1) - 0.5), W - 1).astype(np.int64)
    ymin = np.maximum(np.ceil(Y.min(1) - 0.5), 0).astype(np.int64)
    ymax = np.minimum(np.floor(Y.max(1) - 0.5), H - 1).astype(np.int64)
    x0, x1, x2 = X[:, 0], X[:, 1], X[:, 2]
    y0, y1, y2 = Y[:, 0], Y[:, 1], Y[:, 2]
    area = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
    ok = (xmin <= xmax) & (ymin <= ymax) & (np.abs(area) > 1e-10)
    area = np.where(ok, area, 1.0)
    b0x, b0y, b0c = (y1 - y2) / area, (x2 - x1) / area, (x1 * y2 - x2 * y1) / area
    b1x, b1y, b1c = (y2 - y0) / area, (x0 - x2) / area, (x2 * y0 - x0 * y2) / area
    d0, d1, d2 = D[:, 0], D[:, 1], D[:, 2]
    w = xmax - xmin + 1
    h = ymax - ymin + 1
    size = np.maximum(w, h)
    prev = 0
    for s in (1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096, 8192):
        sel = np.nonzero(ok & (size > prev) & (size <= s))[0]
        prev = s
        if not len(sel):
            continue
        oy, ox = np.divmod(np.arange(s * s), s)
        chunk = max(1, 6_000_000 // (s * s))
        for c0 in range(0, len(sel), chunk):
            t = sel[c0:c0 + chunk]
            if s * s > 6_000_000:
                # very large triangle: rows in strips
                for tt in t:
                    _raster_big(tt, xmin, xmax, ymin, ymax, b0x, b0y, b0c, b1x, b1y, b1c, d0, d1, d2, ids, buf, W, eps)
                continue
            px = xmin[t][:, None] + ox[None, :]
            py = ymin[t][:, None] + oy[None, :]
            m = (ox[None, :] < w[t][:, None]) & (oy[None, :] < h[t][:, None])
            xc, yc = px + 0.5, py + 0.5
            w0 = b0c[t][:, None] + b0x[t][:, None] * xc + b0y[t][:, None] * yc
            w1 = b1c[t][:, None] + b1x[t][:, None] * xc + b1y[t][:, None] * yc
            w2 = 1.0 - w0 - w1
            m &= (w0 >= -eps) & (w1 >= -eps) & (w2 >= -eps)
            dep = w0 * d0[t][:, None] + w1 * d1[t][:, None] + w2 * d2[t][:, None]
            dep = np.maximum(dep[m], 1e-12).astype(np.float32)
            key = (dep.view(np.uint32).astype(np.uint64) << np.uint64(32)) | np.broadcast_to(
                ids[t][:, None], m.shape)[m].astype(np.uint64)
            np.maximum.at(buf, (py[m] * W + px[m]), key)


def _raster_big(t, xmin, xmax, ymin, ymax, b0x, b0y, b0c, b1x, b1y, b1c, d0, d1, d2, ids, buf, W, eps):
    xs = np.arange(xmin[t], xmax[t] + 1) + 0.5
    for r0 in range(ymin[t], ymax[t] + 1, 256):
        r1 = min(ymax[t] + 1, r0 + 256)
        ys = (np.arange(r0, r1) + 0.5)[:, None]
        w0 = b0c[t] + b0x[t] * xs[None, :] + b0y[t] * ys
        w1 = b1c[t] + b1x[t] * xs[None, :] + b1y[t] * ys
        w2 = 1.0 - w0 - w1
        m = (w0 >= -eps) & (w1 >= -eps) & (w2 >= -eps)
        if not m.any():
            continue
        dep = np.maximum((w0 * d0[t] + w1 * d1[t] + w2 * d2[t])[m], 1e-12).astype(np.float32)
        key = (dep.view(np.uint32).astype(np.uint64) << np.uint64(32)) | np.uint64(ids[t])
        rr, cc = np.nonzero(m)
        np.maximum.at(buf, (rr + r0) * W + (cc + xmin[t]), key)


def decode(buf):
    hit = buf > 0
    ids = (buf & np.uint64(0xFFFFFFFF)).astype(np.int64)
    dep = (buf >> np.uint64(32)).astype(np.uint32).view(np.float32)
    ids[~hit] = -1
    return ids, dep


def clip_near(Pc, near):
    z = Pc[:, :, 2]
    allin = (z >= near).all(1)
    anyin = (z >= near).any(1)
    outT, outI = [Pc[allin]], [np.nonzero(allin)[0]]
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


def sun_vec(az, el):
    a, e = math.radians(az), math.radians(el)
    return np.array([math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e)])


def shadow_map(T, N, center, half, res, s):
    lr = np.cross(s, [0, 0, 1.0]); lr /= np.linalg.norm(lr)
    lu = np.cross(lr, s)
    front = (N @ s) > 0
    Tt = T[front]
    ids = np.nonzero(front)[0].astype(np.int64)
    A = (Tt @ lr - (center @ lr) + half) / (2 * half) * res
    B = (Tt @ lu - (center @ lu) + half) / (2 * half) * res
    B = res - B
    Dd = Tt @ s + 2e5
    keep = (A.max(1) >= 0) & (A.min(1) < res) & (B.max(1) >= 0) & (B.min(1) < res)
    buf = np.zeros(res * res, np.uint64)
    raster(A[keep], B[keep], Dd[keep], ids[keep], buf, res, res)
    _, dep = decode(buf)
    dep = dep.reshape(res, res)
    dep[buf.reshape(res, res) == 0] = -1e9
    return dict(zb=dep, lr=lr, lu=lu, c=center, half=half, res=res)


def shadow_lookup(sm, P, s):
    res = sm["res"]
    a = (P @ sm["lr"] - sm["c"] @ sm["lr"] + sm["half"]) / (2 * sm["half"]) * res - 0.5
    b = res - (P @ sm["lu"] - sm["c"] @ sm["lu"] + sm["half"]) / (2 * sm["half"]) * res - 0.5
    d = P @ s + 2e5
    inside = (a >= 0) & (a < res - 1) & (b >= 0) & (b < res - 1)
    lit = np.ones(P.shape[0], dtype=np.float32)
    if not inside.any():
        return lit, inside
    ai, bi = a[inside], b[inside]
    i0, j0 = np.floor(ai).astype(np.int64), np.floor(bi).astype(np.int64)
    fa, fb = ai - i0, bi - j0
    texel = 2 * sm["half"] / res
    bias = 0.15 + 1.5 * texel
    dd = d[inside]
    zb = sm["zb"]
    acc = np.zeros(ai.shape[0], dtype=np.float64)
    # 3 x 3 percentage-closer filter of bilinear taps: soft, unserrated shadow edges
    for oi in (-1, 0, 1):
        for oj in (-1, 0, 1):
            ii, jj = np.clip(i0 + oi, 0, res - 2), np.clip(j0 + oj, 0, res - 2)
            for di, dj, wt in [(0, 0, (1 - fa) * (1 - fb)), (1, 0, fa * (1 - fb)), (0, 1, (1 - fa) * fb),
                               (1, 1, fa * fb)]:
                acc += wt * (dd >= zb[jj + dj, ii + di] - bias)
    lit[inside] = acc / 9.0
    return lit, inside


def ground_colour(city, x, y):
    """base colour of the analytic ground at world points (n,)"""
    n = len(x)
    out = np.empty((n, 3), np.float32)
    lu = lookup(city.LU, x, y)
    ff = lookup_bilinear(city.forest_f, x, y)
    jit = (fbm(x, y, 9.0, 5, oct=2) - 0.5) * 0.5
    forest = (ff + jit * 0.9) > 0.5
    inside = lu > 0
    # paving (streets, courts, plazas)
    pn = (vnoise(x, y, 25.0, 9) - 0.5) * 0.06
    out[:] = np.array(PAVING, np.float32)[None, :] * (1 + pn[:, None]).astype(np.float32)
    # outside the city: milpa, henequen and dry forest patches on rotated 140 m fields
    out_m = ~inside
    if out_m.any():
        xo, yo = x[out_m], y[out_m]
        u = (xo * 0.97 + yo * 0.24) / 140.0
        v = (-xo * 0.24 + yo * 0.97) / 110.0
        hsh = hash2(np.floor(u), np.floor(v), 31)
        cols = np.array([(194, 180, 140), (172, 156, 126), (184, 172, 136), FOREST_A, FOREST_B], np.float32)
        k = np.minimum((hsh * 5).astype(int), 4)
        out[out_m] = cols[k]
    fm = forest & (inside | (lu == 0))
    fm &= inside
    if fm.any():
        xf, yf = x[fm], y[fm]
        t = fbm(xf, yf, 60.0, 21, oct=2)
        crowns = vnoise(xf, yf, 5.0, 23)
        c = np.array(FOREST_A, np.float32)[None, :] * (1 - t[:, None]) + np.array(FOREST_B, np.float32)[None, :] * t[:, None]
        out[fm] = c * (0.9 + 0.16 * crowns[:, None]).astype(np.float32)
    pl = lu == 4
    if pl.any():
        out[pl] = np.array(PLAZA, np.float32)
    # sacred zone: pale paving and the pale line at its edge
    zone = (np.abs(x) <= 300) & (np.abs(y) <= 220)
    out[zone] = np.array(PLAZA, np.float32) * 1.02
    edge = zone & ((300 - np.abs(x) < 2.0) | (220 - np.abs(y) < 2.0))
    out[edge] = np.array(LINE, np.float32)
    # causeway strips are geometry; viaduct strips paving
    # aguada
    ax, ay, ahu, ahv, ath = city.aguada
    u = (x - ax) * math.cos(ath) + (y - ay) * math.sin(ath)
    v = -(x - ax) * math.sin(ath) + (y - ay) * math.cos(ath)
    ag = (np.abs(u) < ahu) & (np.abs(v) < ahv)
    if ag.any():
        rim = ag & ((ahu - np.abs(u) < 8) | (ahv - np.abs(v) < 8))
        cl = ag & ~rim
        crack = vnoise(x[cl], y[cl], 3.0, 61)
        out[cl] = np.array(CLAY, np.float32) * (0.9 + 0.15 * crack[:, None]).astype(np.float32)
        pool = cl & (((u - 30) / 45.0) ** 2 + ((v + 10) / 25.0) ** 2 < 1)
        out[pool] = np.array(WATER, np.float32)
        out[rim] = np.array(APRON, np.float32)
    return out


def render(view, city, scene, out_path, ss=2, W1=3840, H1=2160):
    t0 = time.time()
    W, H = W1 * ss, H1 * ss
    cam = Camera(view["pos"], view["az"], view["pitch"], view["hfov"], W, H)
    T, COL, N = scene.arrays()
    s = sun_vec(*view["sun"])
    print(f"  {len(T)} triangles", flush=True)
    cen = T.mean(1)
    front = np.einsum("ij,ij->i", N, cam.C[None, :] - cen) > 0
    Tc = T[front]
    idc = np.nonzero(front)[0]
    Pc = np.stack([(Tc - cam.C) @ cam.r, (Tc - cam.C) @ cam.u, (Tc - cam.C) @ cam.f], axis=-1)
    Pc, k = clip_near(Pc, 1.0)
    idc = idc[k]
    X = W / 2 + cam.fpx * Pc[:, :, 0] / Pc[:, :, 2]
    Y = H / 2 - cam.fpx * Pc[:, :, 1] / Pc[:, :, 2]
    buf = np.zeros(W * H, np.uint64)
    raster(X, Y, 1.0 / Pc[:, :, 2], idc.astype(np.int64), buf, W, H)
    ids, inv = decode(buf)
    del buf
    ids, inv = ids.reshape(H, W), inv.reshape(H, W)
    print(f"  camera pass {time.time() - t0:.1f}s", flush=True)
    g = np.array([cam.f[0], cam.f[1], 0.0])
    g /= np.linalg.norm(g)
    cams = []
    for dist, half, res in view["cascades"]:
        cams.append(shadow_map(T, N, np.array([cam.C[0], cam.C[1], 0.0]) + g * dist, half, res, s))
    print(f"  shadow pass {time.time() - t0:.1f}s", flush=True)
    img = np.zeros((H, W, 3), dtype=np.uint8)
    hz = np.array(HAZE, dtype=np.float32)
    sky_top = np.array(SKY_TOP, dtype=np.float32)
    hazeL = view["haze"]
    cen_list = np.array([c[:5] for c in city.cenotes]) if city.cenotes else np.zeros((0, 5))
    for r0 in range(0, H, 192):
        r1 = min(H, r0 + 192)
        rows = np.arange(r0, r1) + 0.5
        cols = np.arange(W) + 0.5
        xn = (cols[None, :] - W / 2) / cam.fpx
        yn = (H / 2 - rows[:, None]) / cam.fpx
        dirs = (cam.f[None, None, :] + cam.r[None, None, :] * xn[..., None] + cam.u[None, None, :] * yn[..., None]).reshape(-1, 3)
        ii = ids[r0:r1].reshape(-1)
        zi = inv[r0:r1].reshape(-1).astype(np.float64)
        hit = ii >= 0
        P = np.zeros_like(dirs)
        P[hit] = cam.C + dirs[hit] / zi[hit, None]
        base = np.zeros(dirs.shape, np.float32)
        nrm = np.zeros_like(dirs)
        base[hit] = COL[ii[hit]]
        nrm[hit] = N[ii[hit]]
        g_ = (~hit) & (dirs[:, 2] < -1e-7)
        tg = -cam.C[2] / dirs[g_, 2]
        Pg = cam.C + dirs[g_] * tg[:, None]
        far = tg * np.linalg.norm(dirs[g_], axis=1) > 80000
        gb = ground_colour(city, Pg[:, 0], Pg[:, 1])
        gn = np.tile(np.array([0, 0, 1.0]), (len(Pg), 1))
        self_lit = np.ones(len(Pg), np.float32)
        # cenote shafts: the rim, the wall and the water metres below
        cid = lookup(city.CEN, Pg[:, 0], Pg[:, 1])
        has = np.nonzero(cid > 0)[0]
        if len(has):
            cc = cen_list[cid[has] - 1]
            ap = np.array([city.cenotes[k - 1][5] for k in cid[has]])
            rx, ry = Pg[has, 0] - cc[:, 0], Pg[has, 1] - cc[:, 1]
            rr = np.hypot(rx, ry)
            apr = (rr >= cc[:, 2]) & (rr < ap)
            if apr.any():
                tex = vnoise(Pg[has[apr], 0], Pg[has[apr], 1], 4.0, 71)
                fade = np.clip((ap[apr] - rr[apr]) / (0.25 * ap[apr]), 0, 1)
                c0 = gb[has[apr]]
                ca = np.array(APRON, np.float32) * (0.92 + 0.1 * tex[:, None]).astype(np.float32)
                gb[has[apr]] = ca * fade[:, None] + c0 * (1 - fade[:, None])
            hole = rr < cc[:, 2]
            if hole.any():
                hh = has[hole]
                cx, cy, r, dep, dry = cc[hole].T
                d = dirs[g_][hh]
                ox, oy = Pg[hh, 0] - cx, Pg[hh, 1] - cy
                a2 = d[:, 0] ** 2 + d[:, 1] ** 2
                b2 = 2 * (ox * d[:, 0] + oy * d[:, 1])
                c2 = ox * ox + oy * oy - r * r
                disc = np.maximum(b2 * b2 - 4 * a2 * c2, 0)
                t1 = (-b2 + np.sqrt(disc)) / (2 * np.maximum(a2, 1e-12))
                zw = Pg[hh, 2] + t1 * d[:, 2]
                wall = zw > -dep
                Pn = Pg[hh].copy()
                Pn[wall] = Pg[hh][wall] + d[wall] * t1[wall, None]
                tw = (-dep[~wall] - Pg[hh][~wall, 2]) / d[~wall, 2]
                Pn[~wall] = Pg[hh][~wall] + d[~wall] * tw[:, None]
                Pg[hh] = Pn
                nn = np.tile(np.array([0, 0, 1.0]), (len(hh), 1))
                nn[wall, 0] = -(Pn[wall, 0] - cx[wall]) / r[wall]
                nn[wall, 1] = -(Pn[wall, 1] - cy[wall]) / r[wall]
                nn[wall, 2] = 0
                gn[hh] = nn
                colh = np.where(wall[:, None], np.array(ROCKWALL, np.float32),
                                np.where((dry > 0.5)[:, None], np.array(RUBBLE, np.float32), np.array(WATER, np.float32)))
                gb[hh] = colh
                # the rim shades the shaft: trace toward the sun to the cylinder
                sx, sy = s[0], s[1]
                qx, qy = Pn[:, 0] - cx, Pn[:, 1] - cy
                a3 = sx * sx + sy * sy
                b3 = 2 * (qx * sx + qy * sy)
                c3 = qx * qx + qy * qy - r * r
                t3 = (-b3 + np.sqrt(np.maximum(b3 * b3 - 4 * a3 * c3, 0))) / (2 * a3)
                zexit = Pn[:, 2] + t3 * s[2]
                self_lit[hh] = (zexit >= -0.01).astype(np.float32)
        P[g_] = Pg
        base[g_] = gb
        nrm[g_] = gn
        surf = hit | g_
        lam = np.clip(nrm @ s, 0, None)
        Ps = P + nrm * 0.25
        lit = np.ones(len(P), np.float32)
        sp = np.nonzero(surf)[0]
        got = np.zeros(len(sp), bool)
        for sm in cams:
            l, ins = shadow_lookup(sm, Ps[sp], s)
            new = ins & ~got
            lit[sp[new]] = l[new]
            got |= ins
        gl = np.ones(len(P), np.float32)
        gl[g_] = self_lit
        lit *= gl
        amb = 0.56 + 0.07 * nrm[:, 2]
        shade = amb + 0.52 * lam * lit
        c = base * shade[:, None]
        dist = np.linalg.norm(P - cam.C, axis=1)
        f = (1 - np.exp(-dist / hazeL)).astype(np.float32)[:, None]
        c = c * (1 - f) + hz * f
        out = np.zeros_like(base)
        out[surf] = c[surf]
        sk = ~surf
        el = dirs[sk, 2] / np.linalg.norm(dirs[sk], axis=1)
        kk = np.clip(el / 0.30, 0, 1) ** 0.75
        out[sk] = hz * (1 - kk[:, None]) + sky_top * kk[:, None]
        img[r0:r1] = np.clip(out.reshape(r1 - r0, W, 3) + 0.5, 0, 255).astype(np.uint8)
    im = Image.fromarray(img).resize((W1, H1), Image.LANCZOS)
    im.save(out_path, optimize=True)
    print(f"  wrote {out_path} ({time.time() - t0:.1f}s)", flush=True)


# ------------------------------------------------------------------ views
VIEWS = {
    "city_v1_high": dict(anchor=("d08", (9300.0, -5600.0), 1600.0, 620.0), az=287.0, pitch=-12.5, hfov=60.0,
                         haze=16000.0, max_d=38000.0, sun=(100.0, 34.0),
                         cascades=[(3500.0, 3600.0, 8192), (14000.0, 16000.0, 8192)]),
    "tho_platform": dict(pos=(380.0, -1060.0, 430.0), az=340.0, pitch=-15.5, hfov=56.0, haze=3500.0, max_d=16000.0,
                         sun=(95.0, 38.0), cascades=[(1100.0, 1300.0, 8192), (4000.0, 5000.0, 6144)]),
    "tho_platform_p8": dict(pos=(300.0, -820.0, 300.0), az=340.0, pitch=-23.0, hfov=56.0, haze=3500.0, max_d=6000.0,
                            sun=(95.0, 38.0), cascades=[(700.0, 1000.0, 8192), (2500.0, 3000.0, 6144)]),
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("views", nargs="*", default=list(VIEWS))
    ap.add_argument("--ss", type=int, default=2)
    ap.add_argument("--out", default=HERE)
    a = ap.parse_args()
    city = City()
    for name in a.views:
        v = dict(VIEWS[name])
        if "anchor" in v:
            did, (tx, ty), back, alt = v["anchor"]
            best = min((c for c in city.clusters if c["d"] == did and not c.get("park_only")),
                       key=lambda c: math.hypot(c["x"] - tx, c["y"] - ty))
            az = math.radians(v["az"])
            v["pos"] = (best["x"] - back * math.sin(az), best["y"] - back * math.cos(az), alt)
            print(f"  camera behind the {did} cluster at ({best['x']:.0f}, {best['y']:.0f}): "
                  f"({v['pos'][0]:.0f}, {v['pos'][1]:.0f}, {alt:.0f})", flush=True)
        v["W"] = 3840 * a.ss
        print(name, flush=True)
        S = Scene()
        build_view(S, city, v)
        render(v, city, S, os.path.join(a.out, f"maya_{name}.png"), ss=a.ss)


if __name__ == "__main__":
    main()
