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

Usage: python build_layout.py [view ...] [--ss 2] [--out DIR] [--v2]
  --v2 (22 Nov 2026) writes maya_<view>_v2.png: the same canon geometry with controlled irregularity (street widths
  +-4 %, each ring side its own depth inside 12-14 m, uneven lot splits, court trees off-centre with 9-13 m crowns),
  the dry forest as a lit canopy, broken drought cenotes, tonal wear and dust, the junction rule on the viaducts, a long
  meander on the forest corridors (clusters unmoved), and a sparse life layer (README). Without --v2 the original
  files are rebuilt bit for bit.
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

# --v2 (22 Nov 2026): the same city with controlled irregularity and a sparse life layer. Without the flag the original
# layouts are rebuilt unchanged: the v1 code paths and random streams are untouched, every v2 draw has its own stream.
# The architecture stays precise (widths and tones jitter a few percent inside the ruled ranges; no wobbly geometry);
# the realism comes from the dry forest canopy, broken cenote rims, wear and dust, and the life layer (README).
V2 = False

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
# v2 only
FLOOR = (178, 168, 152)         # lit floor of a recessed hammock floor
BACKWALL = (98, 88, 78)         # its shaded back wall
SHOPS = (112, 98, 86)           # shop bays behind the colonnade pillars
LID = (152, 148, 140)           # chultun cistern lids on roofs
TANK = (238, 236, 228)          # pale water tanks (never black plastic drums)
CLOTH = [(232, 228, 216), (222, 210, 184), (214, 186, 124), (186, 112, 90), (126, 172, 162)]  # undyed, maize, achiote, turquoise
DRESS = ([(234, 230, 220), (216, 204, 176), (66, 68, 78), (198, 164, 96), (172, 84, 66), (96, 152, 142)],
         [45, 20, 12, 8, 8, 7])
JAR = (170, 106, 78)
SHRUB = (150, 140, 112)
CROWNS = [(170, 164, 152), (184, 178, 166), (178, 164, 134), (152, 144, 130)]
CANOPY = [(148, 142, 132), (182, 168, 134), (126, 116, 102), (170, 166, 156), (106, 100, 90)]
CANOPY_W = np.array([35, 25, 20, 12, 8], np.float64)
LITTER = (140, 122, 98)
DUST = (212, 194, 160)
PATH = (186, 172, 144)
CALCITE = (204, 196, 178)       # the bleached drought band in a cenote shaft (old water levels)
TRACKBED2 = (188, 184, 176)     # slab between the rails, pale (dark strips read as a rail yard)
BUS = (236, 234, 226)
TANKER = (241, 241, 237)
TRAIN = (238, 234, 222)
TRAINROOF = (200, 200, 196)
WOOD = (176, 150, 112)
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
        self.cen_meta = []     # v2: (park radius or 0, the cluster centre it serves or None)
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
        if V2:
            # junction rule (city kit s.11): a line leaving a station within 15 degrees of another line runs through
            # on that line's deck to its next station and branches there (never two decks side by side in a long V)
            changed = True
            while changed:
                changed = False
                for i, (a, b, li) in enumerate(segs):
                    for j, (c, d, lj) in enumerate(segs):
                        if i == j or li == lj:
                            continue
                        for p0, p1, q1 in ((a, b, d) if a == c else (b, a, c) if b == d else
                                           (a, b, c) if a == d else (b, a, d) if b == c else (None, None, None),):
                            if p0 is None:
                                continue
                            t1 = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
                            t2 = math.atan2(q1[1] - p0[1], q1[0] - p0[0])
                            L1_, L2_ = math.hypot(p1[0] - p0[0], p1[1] - p0[1]), math.hypot(q1[0] - p0[0], q1[1] - p0[1])
                            if abs(math.sin(t1 - t2)) < 0.26 and math.cos(t1 - t2) > 0 and L1_ > L2_ + 200:
                                segs[i] = (q1, p1, li)
                                print(f"  junction: {li} runs through on {lj}'s deck, branches {L2_:.0f} m out",
                                      flush=True)
                                changed = True
                                break
                        if changed:
                            break
                    if changed:
                        break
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
        fimg2 = Image.new("L", (NX, NY), 0)     # v2: the same corridors with a long meander (clusters stay put)
        fd2 = ImageDraw.Draw(fimg2)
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
                    if V2:
                        off2 = off + (vnoise(x_, y_, 2600.0, 8).item() - 0.5) * 520
                        px_, py_ = to_px(x_ + nx_ * off2, y_ + ny_ * off2)
                        fd2.ellipse([float(px_ - rr_), float(py_ - rr_), float(px_ + rr_), float(py_ + rr_)], fill=255)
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
            self.cen_meta.append((park_r, None))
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
            self.cen_meta[-1] = (park_r, (x, y))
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
        if V2:
            # the meandered corridor keeps the ruled 280 m clear round every cluster centre
            base = ((np.array(fimg2) > 0) & ~prot | park) & inside
        else:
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
                self.cen_meta.append((park_r, (float(x), float(y))))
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
        if V2:
            # park id raster: which cenote park a point lies in (paths, pump houses, tap walls)
            pk = Image.new("I", (NX, NY), 0)
            pkd = ImageDraw.Draw(pk)
            for i, (pr, _) in enumerate(self.cen_meta):
                if pr > 0:
                    disc(pkd, self.cenotes[i][0], self.cenotes[i][1], pr, i + 1)
            self.PARK = np.array(pk, dtype=np.int32)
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
        self.streets = []
        for d in self.districts:
            rng = random.Random(1000 + d["k"])
            wrng = random.Random(7000 + d["k"])
            th = d["th"]
            c, s = math.cos(th), math.sin(th)
            P = np.array(d["poly"])
            U = P[:, 0] * c + P[:, 1] * s
            V = -P[:, 0] * s + P[:, 1] * c

            def lines(lo, hi):
                g, sw, x, k = [], [], lo - 120, 0
                while x < hi + 120:
                    g.append(x)
                    w_ = 20.0 if k % 5 == 0 else 11.0
                    if V2:
                        w_ *= wrng.uniform(0.96, 1.04)   # a few percent; the ruled 11 m / 20 m stand
                    sw.append(w_)
                    x += rng.uniform(*d["pitch"])
                    k += 1
                return np.array(g), np.array(sw)
            gu, su = lines(U.min(), U.max())
            gv, sv = lines(V.min(), V.max())
            self.streets.append(dict(k=d["k"], th=th, gu=gu, su=su, gv=gv, sv=sv))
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
def tower_geom(S, x, y, th, p, lod, seed=0, mpp=1.0):
    if V2:
        return tower_geom_v2(S, x, y, th, p, lod, seed, mpp)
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
    crowns, rims, lids, squares = [], [], [], []
    LB = Boxes()                     # v2 small objects (roof furniture, court laundry)
    n_tw = 0
    for i in idx:
        x, y, hu, hv, th, dk, I, J = C[i]
        dk = int(dk)
        rng = random.Random(int(I) * 7919 + int(J) * 104729 + dk * 13)
        rv = random.Random(int(I) * 15485863 + int(J) * 32452843 + dk * 977 + 5) if V2 else None
        Lo = int(lod[i])
        c, s = math.cos(th), math.sin(th)
        dist = city.districts[dk - 1]
        if city.cell_type[i] == 1:
            tower_geom(S, x, y, th, city.tower_par[i], Lo, seed=int(i), mpp=float(mpp[i]))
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
                        if V2:
                            pr_ = min(lhu, lhv) - dp
                            cr_ = min(rv.uniform(2.6, 4.2), pr_ - 0.8)
                            if cr_ > 1.8:
                                off = max(0.0, pr_ - cr_ - 1.0)
                                crowns.append((cx + rv.uniform(-off, off), cy + rv.uniform(-off, off), cr_,
                                               rv.uniform(6.5, 9.5)))
                        else:
                            trees.append((cx, cy, min(lhu, lhv) - dp - 1.0, 0.0))
            continue
        base = rng.randint(lo_s, hi_s)
        if Lo >= 3:
            h = base * STOREY + 1.0
            B(x, y, hu, hv, th, 0, h, tuple(v * 0.92 for v in roof), col)
            continue
        dp = rng.uniform(12.0, 14.0)
        kind = rng.random()
        if V2:
            # each side of the ring its own depth, inside the ruled 12-14 m (courts never quite centred)
            dd4 = [min(14.0, max(12.0, dp + rv.uniform(-0.9, 0.9))) for _ in range(4)]
            parts = ring_parts4(hu, hv, *dd4)
        else:
            parts = ring_parts(hu, hv, dp)
        if kind < 0.04:
            # a small paved square with one tree
            if Lo <= 1:
                if V2:
                    ox_, oy_ = rv.uniform(-0.3, 0.3) * hu, rv.uniform(-0.3, 0.3) * hv
                    crowns.append((x + ox_ * c - oy_ * s, y + ox_ * s + oy_ * c, rv.uniform(4.5, 6.5),
                                   rv.uniform(9.0, 12.5)))
                    squares.append((x, y, hu, hv, th, int(I) * 31 + int(J)))
                else:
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
            for pu, pv, phu, phv in parts:
                st = min(hi_s, max(lo_s, base + rng.choice([-1, 0, 0, 1])))
                B(x + pu * c - pv * s, y + pu * s + pv * c, phu, phv, th, 0, st * STOREY + 1.0, roof, col)
            continue
        for pu, pv, phu, phv in parts:
            if Lo == 0:
                # lots of their own height (at most one storey off the block)
                long_u = phu >= phv
                ln = 2 * (phu if long_u else phv)
                nl = max(1, min(4, int(ln // 26)))
                if V2 and nl > 1:
                    cuts = [0.0] + sorted((q + rv.uniform(-0.14, 0.14)) / nl for q in range(1, nl)) + [1.0]
                else:
                    cuts = [q / nl for q in range(nl + 1)]
                for k in range(nl):
                    f0, f1 = cuts[k], cuts[k + 1]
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
                    has_solar = False
                    if rng.random() < 0.45 and lhu_ > 5 and lhv_ > 4:
                        solar.append((cx, cy, lhu_ * 0.6, lhv_ * 0.5, th, h + 0.35))
                        has_solar = True
                    elif rng.random() < 0.25:
                        tanks.append((cx + rng.uniform(-3, 3), cy + rng.uniform(-3, 3), th, h))
                    if V2:
                        roof_life(LB, rims, lids, rv, cx, cy, lhu_, lhv_, th, h, roof, has_solar)
            else:
                st = min(hi_s, max(lo_s, base + rng.choice([-1, 0, 0, 1])))
                B(x + pu * c - pv * s, y + pu * s + pv * c, phu, phv, th, 0, st * STOREY + 1.0, roof, col)
        if V2 and Lo <= 1:
            # ONE bare tree per court, crown 9-13 m, not always in the middle; laundry lines in some courts
            dt_, db_, dr_, dl_ = dd4
            chu, chv = hu - (dl_ + dr_) / 2, hv - (dt_ + db_) / 2
            cu_, cv_ = (dl_ - dr_) / 2, (db_ - dt_) / 2
            if min(chu, chv) > 7:
                cr_ = min(rv.uniform(4.5, 6.5), min(chu, chv) - 2.5)
                off = max(0.0, min(chu, chv) - cr_ - 1.5) * 0.6
                tu, tv = cu_ + rv.uniform(-off, off), cv_ + rv.uniform(-off, off)
                crowns.append((x + tu * c - tv * s, y + tu * s + tv * c, cr_, rv.uniform(9.0, 12.5)))
                if Lo == 0 and rv.random() < 0.3:
                    su_ = rv.choice((-1, 1))
                    lu0 = cu_ + su_ * (chu - rv.uniform(1.5, 3.0))
                    lv0 = cv_ + rv.uniform(-chv + 2, chv - 2)
                    n_ = rv.randint(4, 9)
                    for q in range(n_):
                        uu = lu0 - su_ * (0.9 + q * rv.uniform(0.8, 1.3))
                        vv = lv0 + rv.uniform(-0.2, 0.2)
                        LB.add(x + uu * c - vv * s, y + uu * s + vv * c, 0.35, 0.05, th, 1.3, 2.1,
                               rv.choice(CLOTH))
        elif Lo == 0 and min(hu, hv) - dp > 9:
            trees.append((x + rng.uniform(-4, 4), y + rng.uniform(-4, 4), min(5.5 + rng.uniform(0, 1.5), min(hu, hv) - dp - 3), 0))
    if boxes["cx"]:
        S.obox(*(np.array(boxes[k]) for k in ("cx", "cy", "hu", "hv", "th", "z0", "z1")),
               np.array(boxes["top"]), np.array(boxes["su"]))
    if solar:
        solar_rows(S, np.array(solar))
    if tanks:
        a = np.array(tanks)
        S.obox(a[:, 0], a[:, 1], 1.2, 1.2, a[:, 2], a[:, 3], a[:, 3] + 2.0, TANK if V2 else SCREEN, TANK if V2 else SCREEN)
    if rims:
        a = np.array(rims)
        S.decal(a[:, 0], a[:, 1], a[:, 2], a[:, 3], a[:, 4], a[:, 5], a[:, 6:9])
    if lids:
        a = np.array(lids)
        S.decal(a[:, 0], a[:, 1], a[:, 2], a[:, 2], a[:, 3], a[:, 4], LID)
    if crowns:
        crown_mesh(S, np.array(crowns))
    LB.flush(S)
    if trees:
        a = np.array(trees)
        r = np.maximum(a[:, 2], 2.0)
        S.prism(a[:, 0], a[:, 1], r * 1.15, a[:, 3] + 4.0, a[:, 3] + 4.0 + 1.4 * r, TREE, seg=10)
    print(f"  towers in view {n_tw}", flush=True)
    add_viaducts(S, city, cam, fa, half, max_d, fpx2)
    add_landmarks(S, city, cam, fpx2)
    if V2:
        life_layer(S, city, cam, fa, half, fpx2, squares)


def pt_seg(px, py, q):
    ax, ay, bx, by = q[:4]
    dx, dy = bx - ax, by - ay
    t = max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / max(dx * dx + dy * dy, 1e-9)))
    return math.hypot(px - ax - t * dx, py - ay - t * dy)


def add_viaducts(S, city, cam, fa, half, max_d, fpx2):
    drawn_cw = []    # v2: causeway chunk axes already drawn (two lines in one corridor share one road)
    drawn_cw_seg, drawn_deck = [], []
    for (a, b, lid) in city.lines:
        ax, ay = a
        bx, by = b
        L = math.hypot(bx - ax, by - ay)
        if L < 1:
            continue
        th = math.atan2(by - ay, bx - ax)
        nseg = max(1, int(L // (100 if V2 else 400)))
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
            cwx, cwy = mx + 22 * math.sin(th), my - 22 * math.cos(th)
            shared = False
            if V2:
                # one causeway road per corridor; two lines leaving one station at a small angle share one deck
                # until their axes are a deck-width apart (a junction, never two decks side by side)
                dup = any(abs(math.sin(th - q[4])) < 0.35 and pt_seg(cwx, cwy, q) < 40 for q in drawn_cw_seg)
                if not dup:
                    S.obox(cwx, cwy, hl + 0.5, 8.0, th, 0, 0.9, CAUSEWAY, CAUSEWAY)
                    drawn_cw.append((cwx, cwy, th, hl))
                    drawn_cw_seg.append((cwx - hl * math.cos(th), cwy - hl * math.sin(th),
                                         cwx + hl * math.cos(th), cwy + hl * math.sin(th), th))
                shared = any(abs(math.sin(th - q[4])) < 0.26 and pt_seg(mx, my, q) < 18 for q in drawn_deck)
                if not shared:
                    drawn_deck.append((sx, sy, ex, ey, th))
            else:
                S.obox(cwx, cwy, hl + 0.5, 8.0, th, 0, 0.9, CAUSEWAY, CAUSEWAY)
            if shared:
                continue
            if mpp < 1.0:
                S.obox(mx, my, hl + 0.3, 5.5, th, 10.3, 12.0, VIADUCT, VIADUCT)
                for sgn in (1, -1):
                    S.obox(mx + sgn * 5.3 * ox, my + sgn * 5.3 * oy, hl + 0.3, 0.2, th, 12.0, 13.1, VIADUCT, VIADUCT)
                for sgn in (1, -1):
                    S.decal(mx + sgn * 2.4 * ox, my + sgn * 2.4 * oy, hl + 0.3, 1.5, th, 12.05,
                            TRACKBED2 if V2 else TRACKBED)
            else:
                S.obox(mx, my, hl + 0.3, 5.5, th, 10.3, 13.1, VIADUCT, VIADUCT)
            if mpp < 2.2:
                npier = int(2 * hl // 32)
                ts = (np.arange(npier) + 0.5) / max(npier, 1)
                px = sx + (ex - sx) * ts
                py = sy + (ey - sy) * ts
                if npier:
                    S.obox(px, py, 1.3, 1.3, th, 0, 10.3, VIADUCT, VIADUCT)
    city.cw_drawn = drawn_cw
    city.deck_drawn = drawn_deck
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
        if V2:
            # stair and lift houses at both ends, on the left of the deck (the causeway is on the right)
            for e in (-1, 1):
                sx_ = x + e * 58 * math.cos(th) - 18.5 * math.sin(th)
                sy_ = y + e * 58 * math.sin(th) + 18.5 * math.cos(th)
                S.obox(sx_, sy_, 5.0, 3.5, th, 0, 12.4, ROOF, HALL)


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


# ------------------------------------------------------------------ v2: irregularity and the life layer (22 Nov 2026)
class Boxes:
    """small matte boxes batched into one obox call (side colour, top colour)"""

    def __init__(self):
        self.r = []

    def add(self, cx, cy, hu, hv, th, z0, z1, col, top=None):
        top = col if top is None else top
        self.r.append((cx, cy, hu, hv, th, z0, z1, *col, *top))

    def flush(self, S):
        if self.r:
            a = np.array(self.r, np.float64)
            S.obox(a[:, 0], a[:, 1], a[:, 2], a[:, 3], a[:, 4], a[:, 5], a[:, 6], a[:, 10:13], a[:, 7:10])
            self.r = []


def mix(a, b, t):
    return tuple(a[i] * (1 - t) + b[i] * t for i in range(3))


def ring_parts4(hu, hv, dt, db, dr, dl):
    """the four strips of a perimeter ring, each side its own depth: top, bottom, right, left"""
    return [(0.0, hv - dt / 2, hu, dt / 2), (0.0, -hv + db / 2, hu, db / 2),
            (hu - dr / 2, (db - dt) / 2, dr / 2, hv - (dt + db) / 2),
            (-hu + dl / 2, (db - dt) / 2, dl / 2, hv - (dt + db) / 2)]


def roof_life(LB, rims, lids, rv, cx, cy, lhu, lhv, th, h, roof, has_solar):
    """a G2 lot roof: the low parapet read as a paler rim, chultun lids, a tank, a laundry line (canon city kit s.2)"""
    c, s = math.cos(th), math.sin(th)

    def W(u, v):
        return cx + u * c - v * s, cy + u * s + v * c
    rims.append((cx, cy, lhu - 0.45, lhv - 0.45, th, h + 0.05) + tuple(v * 0.955 for v in roof))
    if rv.random() < 0.35:
        lids.append((*W(rv.uniform(-0.6, 0.6) * lhu, rv.uniform(-0.6, 0.6) * lhv), 0.65, th, h + 0.1))
    if rv.random() < 0.12:
        LB.add(*W(rv.uniform(-0.5, 0.5) * lhu, rv.uniform(-0.5, 0.5) * lhv), 0.9, 0.9, th, h, h + 1.6, TANK)
    if not has_solar and rv.random() < 0.2 and lhu > 4 and lhv > 4:
        u0, v0 = rv.uniform(-0.5, 0.2) * lhu, rv.uniform(-0.6, 0.6) * lhv
        along = rv.random() < 0.5
        for q in range(rv.randint(3, 7)):
            d = q * rv.uniform(0.8, 1.3)
            u, v = (u0 + d, v0) if along else (u0, v0 + d)
            if abs(u) < lhu - 0.6 and abs(v) < lhv - 0.6:
                LB.add(*W(u, v), 0.3 if along else 0.05, 0.05 if along else 0.3, th, h + 0.9, h + 1.6,
                       rv.choice(CLOTH))


def dome(S, x, y, r, zb, zt, cols, rng, seg=7):
    """irregular low dome (one crown lobe): two rings and an apex, a closed underside"""
    n = len(x)
    rot = rng.uniform(0, 2 * np.pi, n)
    ang = 2 * np.pi * (np.arange(seg)[None, :] + 0.5) / seg + rot[:, None]
    V = []
    for zk, fk in ((zb, 0.85), (zb + 0.5 * (zt - zb), 1.0)):
        rr = r[:, None] * fk * rng.uniform(0.85, 1.1, (n, seg))
        V.append(np.stack([x[:, None] + rr * np.cos(ang), y[:, None] + rr * np.sin(ang),
                           np.broadcast_to(zk[:, None], (n, seg))], -1))
    apex = np.stack([x, y, zt], -1)
    cb = np.stack([x, y, zb], -1)
    tris = []
    for k in range(seg):
        k1 = (k + 1) % seg
        tris.append(np.stack([V[0][:, k], V[0][:, k1], V[1][:, k1]], 1))
        tris.append(np.stack([V[0][:, k], V[1][:, k1], V[1][:, k]], 1))
        tris.append(np.stack([apex, V[1][:, k], V[1][:, k1]], 1))
        tris.append(np.stack([cb, V[0][:, k1], V[0][:, k]], 1))
    S.add(np.concatenate(tris), np.tile(cols, (len(tris), 1)))


def crown_mesh(S, a):
    """bare dry-season crowns (crown 9-13 m in courts): a clump of 4-6 low lobes on a short trunk, light silver-grey
    and straw, so from above it reads as a tree, never as a drum, a tank or a boulder"""
    x, y, r, ht = a.T
    n = len(x)
    rng = np.random.default_rng(int(abs(x.sum() * 7.0 + y.sum() * 3.0)) % (2 ** 32))
    pal = np.array(CROWNS, np.float32)
    tcol = pal[rng.integers(0, len(CROWNS), n)] * rng.uniform(0.95, 1.05, (n, 1)).astype(np.float32)
    LX, LY, LR, LB_, LT, LC = [], [], [], [], [], []
    for j in range(8):
        use = rng.random(n) < (1.0 if j < 5 else 0.5)
        if j == 0:
            dist, lr = np.zeros(n), r * 0.5
        else:
            lr = r * rng.uniform(0.3, 0.45, n)
            dist = np.minimum(r * rng.uniform(0.35, 0.75, n), r - lr)
        an = rng.uniform(0, 2 * np.pi, n)
        zb = ht * rng.uniform(0.6, 0.78, n)
        LX.append((x + dist * np.cos(an))[use]); LY.append((y + dist * np.sin(an))[use]); LR.append(lr[use])
        LB_.append(zb[use]); LT.append(np.minimum(ht, zb + lr * rng.uniform(0.35, 0.6, n))[use])
        LC.append((tcol * rng.uniform(0.93, 1.07, (n, 1)).astype(np.float32))[use])
    dome(S, np.concatenate(LX), np.concatenate(LY), np.concatenate(LR), np.concatenate(LB_), np.concatenate(LT),
         np.concatenate(LC), rng)
    S.obox(x, y, 0.3, 0.3, 0.0, 0.0, ht * 0.5, (112, 102, 90), (112, 102, 90))


def tower_geom_v2(S, x, y, th, p, lod, seed, mpp):
    """G1 tower, canon geometry unchanged (outline, air court, hammock recess 4 m into both long faces, end walls through,
    frieze one storey under the roof, screen one storey); v2 adds the colonnade pillars, a real recess with a lit floor,
    the thinner band at each hammock floor (city kit s.2), a frieze set into the wall in tone (triangles on cream),
    a pierced screen where it can be resolved, and roof and hammock-floor furniture"""
    rng = random.Random(seed * 7 + 3)
    n, L, D = p["n"], p["L"], p["D"]
    t = th if p["along_u"] else th + math.pi / 2
    c, s = math.cos(t), math.sin(t)
    hu, hv = L / 2, D / 2
    H = n * STOREY
    col, band = p["col"], p["band"]
    fband = mix(band, (238, 228, 208), 0.3)
    tband = mix(band, col, 0.55)
    hf = []
    if n >= 18:
        hf = [int(round(0.42 * n)), int(round(0.74 * n))]
    elif n >= 8:
        hf = [int(round(0.52 * n))]
    hf = [k for k in hf if 2 <= k <= n - 4]
    a = D / 6.0
    if lod >= 3:
        S.obox(x, y, hu, hv, t, 0, H + STOREY, SCREEN, col)
        S.decal(x, y, a, a, t, H + STOREY + 0.1, COURT_DARK)
        return

    def W(u, v):
        return x + u * c - v * s, y + u * s + v * c
    LBt = Boxes()
    if lod == 0:
        # colonnaded ground floor: square pillars on the wall line, shop bays 2.2 m behind (inside the footprint)
        S.obox(x, y, hu - 2.2, hv - 2.2, t, 0, 2 * STOREY, SHOPS, SHOPS)
        pts = []
        for u in np.linspace(-hu + 0.5, hu - 0.5, max(2, int(round(L / 5.6)) + 1)):
            pts += [(u, hv - 0.5), (u, -hv + 0.5)]
        for v in np.linspace(-hv + 0.5, hv - 0.5, max(2, int(round(D / 5.6)) + 1))[1:-1]:
            pts += [(hu - 0.5, v), (-hu + 0.5, v)]
        P_ = np.array([W(u, v) for u, v in pts])
        S.obox(P_[:, 0], P_[:, 1], 0.5, 0.5, t, 0, 2 * STOREY, col, col)
    else:
        S.obox(x, y, hu, hv, t, 0, 2 * STOREY, HAMMOCK, COLONNADE)
    z = 2 * STOREY
    bw = jitter(BACKWALL, rng, 0.06)
    for k in hf:
        zk = k * STOREY
        if zk > z:
            S.obox(x, y, hu, hv, t, z, zk, FLOOR, col)
        S.obox(x, y, hu - 0.8, hv - 4.0, t, zk, zk + 2 * STOREY, HAMMOCK, col, bw)
        for sgn in (1, -1):
            S.obox(x + sgn * (hu - 0.4) * c, y + sgn * (hu - 0.4) * s, 0.4, hv, t, zk, zk + 2 * STOREY, HAMMOCK, col, col)
        if lod == 0:
            # hung hammocks, water jars, dry potted shrubs, laundry: a few, uneven, in the 4 m deep void
            for sgn in (1, -1):
                for _ in range(rng.randint(2, 7)):
                    px, py = W(rng.uniform(-hu + 1.6, hu - 1.6), sgn * (hv - rng.uniform(0.8, 3.4)))
                    kd = rng.random()
                    if kd < 0.4:
                        LBt.add(px, py, 1.2, 0.3, t, zk + 0.9, zk + 1.2, rng.choice(CLOTH))
                    elif kd < 0.6:
                        LBt.add(px, py, 0.3, 0.3, t, zk, zk + 0.7, JAR)
                    elif kd < 0.8:
                        LBt.add(px, py, 0.45, 0.45, t, zk, zk + 0.9, SHRUB)
                    else:
                        LBt.add(px, py, 0.35, 0.05, t, zk + 1.6, zk + 2.4, rng.choice(CLOTH))
        zb = zk + 2 * STOREY
        S.obox(x, y, hu, hv, t, zb, zb + 0.6, ROOF, tband)
        z = zb + 0.6
    S.obox(x, y, hu, hv, t, z, H - STOREY, ROOF, col)
    # the frieze, one storey, set 0.15 m into the wall (nothing outside the wall line)
    S.obox(x, y, hu - 0.15, hv - 0.15, t, H - STOREY, H, ROOF, fband)
    w = 0.7

    def walls(z0, z1, colr):
        S.obox(x + (hu - w / 2) * c, y + (hu - w / 2) * s, w / 2, hv, t, z0, z1, colr, colr)
        S.obox(x - (hu - w / 2) * c, y - (hu - w / 2) * s, w / 2, hv, t, z0, z1, colr, colr)
        S.obox(x - (hv - w / 2) * s, y + (hv - w / 2) * c, hu - w, w / 2, t, z0, z1, colr, colr)
        S.obox(x + (hv - w / 2) * s, y - (hv - w / 2) * c, hu - w, w / 2, t, z0, z1, colr, colr)
    if lod == 0 and mpp < 0.45:
        # pierced lattice screen: a top rail on posts (only where the openings are several pixels wide)
        walls(H + 2.4, H + STOREY, SCREEN)
        sp = rng.uniform(1.0, 1.4)
        pts, hus, hvs = [], [], []
        for v in np.arange(-hv + sp / 2, hv, sp):
            for sg in (1, -1):
                pts.append(W(sg * (hu - w / 2), v)); hus.append(w / 2); hvs.append(0.22)
        for u in np.arange(-hu + w + sp / 2, hu - w, sp):
            for sg in (1, -1):
                pts.append(W(u, sg * (hv - w / 2))); hus.append(0.22); hvs.append(w / 2)
        P_ = np.array(pts)
        S.obox(P_[:, 0], P_[:, 1], np.array(hus), np.array(hvs), t, H, H + 2.4, SCREEN, SCREEN)
    elif lod <= 1:
        walls(H, H + STOREY, mix(SCREEN, (150, 146, 138), 0.1))
    else:
        S.obox(x, y, hu, hv, t, H, H + STOREY, SCREEN, SCREEN)
    if lod <= 1:
        S.decal(x, y, a, a, t, H + 0.08, COURT_DARK)
        sl = (hu - 1.6 - a - 1.5) / 2
        if sl > 1:
            for sgn in (1, -1):
                off = a + 1.5 + sl
                solar_rows(S, np.array([[x + sgn * off * c, y + sgn * off * s, sl, hv - 2.2, t, H + 0.5]]))
        if lod == 0:
            # tanks and a laundry line in the free band beside the air court (below the screen top)
            for _ in range(rng.randint(1, 3)):
                LBt.add(*W(rng.uniform(-a + 0.8, a - 0.8), rng.choice((-1, 1)) * rng.uniform(a + 1.2, hv - 1.6)),
                        0.8, 0.8, t, H, H + 1.8, TANK)
            if rng.random() < 0.5:
                v0 = rng.choice((-1, 1)) * rng.uniform(a + 1.0, hv - 1.2)
                for q in range(rng.randint(3, 7)):
                    u = -a + 0.5 + q * rng.uniform(0.8, 1.2)
                    if u < a:
                        LBt.add(*W(u, v0), 0.3, 0.05, t, H + 0.8, H + 1.5, rng.choice(CLOTH))
    else:
        S.decal(x, y, a, a, t, H + STOREY + 0.08, COURT_DARK)
    LBt.flush(S)


def awn(r):
    """awning cloth: mostly undyed and maize, some faded achiote, few turquoise"""
    return jitter(r.choices(CLOTH, [20, 34, 22, 14, 10])[0], r, 0.04)


def hash01(k, seed):
    k = np.asarray(k, np.int64)
    return hash2(k, k * 0 + 7, seed)


def life_layer(S, city, cam, fa, half, fpx2, squares):
    """v2: the sparse life layer, plain matte marks at the size the camera can see them, uneven and clustered where
    life clusters (stations, cluster colonnades, water points, markets, the sacred-zone edge). 08:30-08:45 in May of a
    drought year: the pre-dawn tanker convoys and tap queues are mostly over. Canon: no private cars; buses, cargo and
    taxi tricycles, bicycles, handcarts, plain white tankers on the causeways; trains centred on their deck."""
    t0 = time.time()
    rng = random.Random(2035)
    nr = np.random.default_rng(2035)
    LB = Boxes()
    cnt = dict(people=0, small=0, bus=0, tanker=0, cars=0, awnings=0)
    camx, camy, camz = cam
    G_PERSON, G_SMALL, G_BIG, G_AWN = 0.75, 1.5, 3.2, 2.4

    def view_mpp(x, y, z=0.0):
        x, y = np.asarray(x, float), np.asarray(y, float)
        dx, dy = x - camx, y - camy
        ang = (np.arctan2(dx, dy) - fa + np.pi) % (2 * np.pi) - np.pi
        return np.abs(ang) <= half, np.sqrt(dx * dx + dy * dy + (camz - z) ** 2) / fpx2

    C = city.cells
    near = np.nonzero(np.hypot(C[:, 0] - camx, C[:, 1] - camy) < 9000)[0]
    bins = {}
    for i in near:
        bins.setdefault((int(C[i, 0] // 100), int(C[i, 1] // 100)), []).append(i)

    def blocked(x, y, pad=0.8):
        bx, by = int(x // 100), int(y // 100)
        for i in range(bx - 1, bx + 2):
            for j in range(by - 1, by + 2):
                for k in bins.get((i, j), ()):
                    cx, cy, hu, hv, th = C[k, :5]
                    du, dv = x - cx, y - cy
                    if (abs(du * math.cos(th) + dv * math.sin(th)) < hu + pad and
                            abs(-du * math.sin(th) + dv * math.cos(th)) < hv + pad):
                        return True
        return False

    def open_ground(x, y, pad=0.8):
        lu = lookup(city.LU, np.array([x]), np.array([y]))[0]
        if lu not in (1, 3, 4) or forest_mask(city, np.array([x]), np.array([y]))[0]:
            return False
        if abs(x) < 151 and -165 < y < 111:      # the platform and its stair
            return False
        return not blocked(x, y, pad)

    CL = np.array([(c["x"], c["y"]) for c in city.clusters if not c.get("park_only")])
    CL = CL[np.hypot(CL[:, 0] - camx, CL[:, 1] - camy) < 14000]
    ST = np.array([p for _, p in city.stations])

    def inten(x, y):
        out = np.empty(len(x))
        for a0 in range(0, len(x), 20000):
            xs, ys = x[a0:a0 + 20000], y[a0:a0 + 20000]
            dc = np.min(np.hypot(xs[:, None] - CL[None, :, 0], ys[:, None] - CL[None, :, 1]), 1) if len(CL) else 1e9
            ds = np.min(np.hypot(xs[:, None] - ST[None, :, 0], ys[:, None] - ST[None, :, 1]), 1)
            dz = np.hypot(np.maximum(np.abs(xs) - 300, 0), np.maximum(np.abs(ys) - 220, 0))
            out[a0:a0 + 20000] = ((0.3 + 1.5 * np.exp(-(dc / 300) ** 2) + 2.0 * np.exp(-(ds / 250) ** 2)
                                   + 1.3 * np.exp(-(dz / 350) ** 2) + 0.6 * (np.hypot(xs, ys) < 2800))
                                  * (0.45 + 1.1 * fbm(xs, ys, 800.0, 977, oct=2)))
        return out

    def person(x, y, z=0.0):
        LB.add(x, y, 0.24, 0.2, rng.uniform(0, math.pi), z, z + rng.uniform(1.5, 1.75),
               rng.choices(DRESS[0], DRESS[1])[0])
        cnt["people"] += 1

    def crowd(x, y, n, sig, z=0.0, check=True):
        ok, m = view_mpp(x, y, z)
        if not ok or m > G_PERSON:
            return
        for _ in range(n):
            px, py = x + rng.gauss(0, sig), y + rng.gauss(0, sig * rng.uniform(0.5, 1.0))
            if not check or open_ground(px, py, 0.3):
                person(px, py, z)

    def queue(x, y, dx, dy, n):
        ok, m = view_mpp(x, y)
        if not ok or m > G_PERSON:
            return
        d = 0.0
        for _ in range(n):
            d += rng.uniform(0.7, 1.4)
            lat = rng.gauss(0, 0.25)
            px, py = x + dx * d - dy * lat, y + dy * d + dx * lat
            if open_ground(px, py, 0.2):
                person(px, py)
                if rng.random() < 0.15:
                    person(px - dy * 0.6, py + dx * 0.6)

    def vehicle(kind, x, y, th, z0=0.0):
        if kind == "bicycle":
            LB.add(x, y, 0.9, 0.12, th, z0, z0 + 0.9, (84, 84, 86))
            LB.add(x, y, 0.25, 0.22, th, z0 + 0.9, z0 + 1.65, rng.choices(DRESS[0], DRESS[1])[0])
        elif kind == "trike":       # tricycle taxi under a woven-fibre hood
            LB.add(x, y, 1.3, 0.6, th, z0, z0 + 1.0, (150, 146, 140))
            LB.add(x - 0.2 * math.cos(th), y - 0.2 * math.sin(th), 0.95, 0.66, th, z0 + 1.0, z0 + 1.9,
                   rng.choice(CLOTH))
        elif kind == "cargo":       # cargo tricycle: sacks, jars or crates
            LB.add(x, y, 1.4, 0.62, th, z0, z0 + 0.8, (140, 136, 130))
            LB.add(x + 0.3 * math.cos(th), y + 0.3 * math.sin(th), 0.9, 0.6, th, z0 + 0.8, z0 + 1.4,
                   rng.choice([(196, 178, 138), JAR, WOOD, (214, 206, 186)]))
        elif kind == "cart":        # handcart and the person pushing it
            LB.add(x, y, 1.0, 0.6, th, z0, z0 + 1.0, WOOD)
            person(x - 1.5 * math.cos(th), y - 1.5 * math.sin(th), z0)
        elif kind == "bus":         # white electric bus, turquoise or red livery band, pale roof
            bandc = mix(rng.choice([TURQ, ACHIOTE]), BUS, 0.25)
            LB.add(x, y, 6.0, 1.28, th, z0 + 0.35, z0 + 1.3, bandc, TRAINROOF)
            LB.add(x, y, 6.0, 1.28, th, z0 + 1.3, z0 + 3.2, BUS, TRAINROOF)
        elif kind == "tanker":      # plain white water tanker, no marks
            LB.add(x + 3.4 * math.cos(th), y + 3.4 * math.sin(th), 1.1, 1.25, th, z0, z0 + 2.9, TANKER)
            LB.add(x - 1.0 * math.cos(th), y - 1.0 * math.sin(th), 3.2, 1.25, th, z0 + 0.4, z0 + 3.0, TANKER,
                   (226, 226, 222))
        cnt["bus" if kind == "bus" else "tanker" if kind == "tanker" else "small"] += 1

    LEN = dict(bicycle=1.8, trike=2.6, cargo=2.8, cart=3.5, bus=12.0, tanker=9.0)

    # ---- the courtyard streets and avenues: bunched mixed groups, thinning away from where life clusters
    for st in city.streets:
        th = st["th"]
        c, s = math.cos(th), math.sin(th)
        ucam, vcam = camx * c + camy * s, -camx * s + camy * c
        for axis in (0, 1):
            G, SW, O = (st["gu"], st["su"], st["gv"]) if axis == 0 else (st["gv"], st["sv"], st["gu"])
            own, oth = (ucam, vcam) if axis == 0 else (vcam, ucam)
            sel = np.abs(G - own) < 6500
            lo_, hi_ = max(O.min(), oth - 6500), min(O.max(), oth + 6500)
            if not sel.any() or hi_ <= lo_:
                continue
            g, w = G[sel], SW[sel]
            for ped in (False, True):
                lam = (np.full(len(g), 1 / 70.0) if ped else np.where(w > 15, 1 / 45.0, 1 / 110.0))
                nn = nr.poisson(lam * (hi_ - lo_))
                if nn.sum() == 0:
                    continue
                gg, ww = np.repeat(g, nn), np.repeat(w, nn)
                tt = nr.uniform(lo_, hi_, nn.sum())
                uu, vv = (gg, tt) if axis == 0 else (tt, gg)
                xw, yw = uu * c - vv * s, uu * s + vv * c
                ok, m = view_mpp(xw, yw)
                ok &= m < (G_PERSON if ped else G_BIG)
                if not ok.any():
                    continue
                xw, yw, ww, m = xw[ok], yw[ok], ww[ok], m[ok]
                ok = (lookup(city.DIST, xw, yw) == st["k"]) & (lookup(city.LU, xw, yw) == 1)
                nx_, ny_ = (c, s) if axis == 0 else (-s, c)
                for sg in (1, -1):
                    ok &= lookup(city.LU, xw + sg * nx_ * (ww / 2 + 3), yw + sg * ny_ * (ww / 2 + 3)) == 1
                xw, yw, ww, m = xw[ok], yw[ok], ww[ok], m[ok]
                if not len(xw):
                    continue
                keep = nr.random(len(xw)) < np.clip(inten(xw, yw) / 1.6, 0.4, 1.0)
                dx_, dy_ = (-s, c) if axis == 0 else (c, s)
                hd = math.atan2(dy_, dx_)
                for x0, y0, w0, m0 in zip(xw[keep], yw[keep], ww[keep], m[keep]):
                    if ped:
                        side = rng.choice((-1, 1))
                        for _ in range(rng.choice((1, 1, 1, 2, 2, 3, 4))):
                            d, lat = rng.uniform(-3, 3), side * (w0 / 2 - rng.uniform(0.6, 1.8))
                            person(x0 + dx_ * d + nx_ * lat, y0 + dy_ * d + ny_ * lat)
                        continue
                    ng = 1
                    while ng < 5 and rng.random() < 0.5:
                        ng += 1
                    lane = rng.choice((-1, 1))
                    pos = 0.0
                    for _ in range(ng):
                        if w0 > 15:
                            kind = rng.choices(["bus", "trike", "cargo", "bicycle", "cart"], [10, 30, 22, 28, 10])[0]
                        else:
                            kind = rng.choices(["trike", "cargo", "bicycle", "cart"], [30, 22, 33, 15])[0]
                        if kind != "bus" and m0 > G_SMALL:
                            continue
                        if rng.random() < 0.25:
                            lane = -lane
                        lat = lane * (w0 / 4 + rng.uniform(-0.7, 0.7))
                        vehicle(kind, x0 + dx_ * pos + nx_ * lat, y0 + dy_ * pos + ny_ * lat,
                                hd + (0 if lane > 0 else math.pi))
                        pos += LEN[kind] + rng.uniform(3, 11)

    # ---- the causeway roads: buses, tankers, tricycles (one road per corridor)
    for (cx, cy, th, hl) in getattr(city, "cw_drawn", []):
        nn = nr.poisson(2 * hl / 230.0)
        for _ in range(nn):
            f = rng.uniform(-hl, hl)
            lat = rng.choice((-1, 1)) * rng.uniform(2.0, 5.5)
            x0 = cx + f * math.cos(th) - lat * math.sin(th)
            y0 = cy + f * math.sin(th) + lat * math.cos(th)
            ok, m = view_mpp(x0, y0)
            if not ok or m > G_BIG:
                continue
            kind = rng.choices(["bus", "tanker", "trike", "cargo", "bicycle"], [32, 14, 26, 16, 12])[0]
            if kind not in ("bus", "tanker") and m > G_SMALL:
                continue
            vehicle(kind, x0, y0, th + (0 if lat < 0 else math.pi), 0.9)

    # ---- trains: 3 to 6 cars, centred on the deck, about one every 1.6 km of line
    decks = getattr(city, "deck_drawn", [])
    for (a, b, lid) in city.lines:
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        th = math.atan2(b[1] - a[1], b[0] - a[0])
        for _ in range(nr.poisson(L / 1600.0)):
            f = rng.uniform(0.05, 0.95) * L
            mx_, my_ = a[0] + math.cos(th) * f, a[1] + math.sin(th) * f
            ok, m = view_mpp(mx_, my_, 14.0)
            if not ok or m > 7.0:
                continue
            ncar = rng.randint(3, 6)
            bandc = mix(rng.choice([TURQ, ACHIOTE]), TRAIN, 0.2)
            for q in range(ncar):
                off = (q - (ncar - 1) / 2) * 20.6
                if not 0 < f + off < L:
                    continue
                px, py = mx_ + math.cos(th) * off, my_ + math.sin(th) * off
                if not any(pt_seg(px, py, q) < 0.5 and abs(math.sin(th - q[4])) < 0.01 for q in decks):
                    continue
                LB.add(px, py, 10.0, 1.45, th, 12.3, 13.4, bandc, TRAINROOF)
                LB.add(px, py, 10.0, 1.45, th, 13.4, 15.8, TRAIN, TRAINROOF)
                cnt["cars"] += 1

    # ---- stations: crowds at the stair houses, a few stalls
    for name, (x, y) in city.stations:
        if "Itzimná" in name:
            continue
        ok, m = view_mpp(x, y)
        if not ok or m > G_AWN:
            continue
        best, th = 1e9, 0.0
        for (a, b, _) in city.lines:
            dd = min(math.hypot(a[0] - x, a[1] - y), math.hypot(b[0] - x, b[1] - y))
            if dd < best:
                best, th = dd, math.atan2(b[1] - a[1], b[0] - a[0])
        for e in (-1, 1):
            sx_ = x + e * 58 * math.cos(th) - 25 * math.sin(th)
            sy_ = y + e * 58 * math.sin(th) + 25 * math.cos(th)
            crowd(sx_, sy_, rng.randint(6, 24), 3.5)
            for _ in range(rng.randint(0, 4)):
                ax_ = sx_ + rng.uniform(-14, 14) * math.cos(th) - rng.uniform(4, 12) * math.sin(th)
                ay_ = sy_ + rng.uniform(-14, 14) * math.sin(th) + rng.uniform(4, 12) * math.cos(th)
                if open_ground(ax_, ay_, 1.5):
                    LB.add(ax_, ay_, rng.uniform(1.3, 2.0), rng.uniform(1.0, 1.6), th, 2.6, 2.75, awn(rng))
                    cnt["awnings"] += 1

    # ---- water points: pump house at the cenote apron, a tanker drawing, a metered tap wall at the park edge
    for i, (pr, cl) in enumerate(city.cen_meta):
        if pr <= 0 or cl is None:
            continue
        cx, cy, r, dep, dry, ap = city.cenotes[i]
        ok, m = view_mpp(cx, cy)
        if not ok or m > G_AWN:
            continue
        r2 = random.Random(i * 31 + 7)
        an = math.atan2(cl[1] - cy, cl[0] - cx)
        dx_, dy_ = math.cos(an), math.sin(an)
        S.obox(cx + dx_ * (ap + 4.5), cy + dy_ * (ap + 4.5), 2.4, 3.0, an, 0, 3.2, ROOF, HALL)
        if not dry and r2.random() < 0.6:
            vehicle("tanker", cx + dx_ * (ap + 13), cy + dy_ * (ap + 13), an)
        for dd in (pr + 6, pr + 11, pr + 17, pr + 24):
            tx, ty = cx + dx_ * dd, cy + dy_ * dd
            if open_ground(tx, ty, 1.0):
                S.obox(tx, ty, 0.4, 4.0, an, 0, 2.2, ROOF, HALL)
                sg = r2.choice((-1, 1))
                queue(tx + dx_ * 1.2 - sg * dy_ * 3.0, ty + dy_ * 1.2 + sg * dx_ * 3.0, -sg * dy_, sg * dx_,
                      r2.randint(4, 16))
                break

    # ---- small paved squares: some hold a morning market of cloth awnings
    for (x, y, hu, hv, th, sid) in squares:
        r2 = random.Random(sid)
        ok, m = view_mpp(x, y)
        if not ok or m > G_AWN or r2.random() > 0.45:
            continue
        c, s = math.cos(th), math.sin(th)
        for _ in range(r2.randint(4, 11)):
            u, v = r2.uniform(-hu + 3, hu - 3), r2.uniform(-hv + 3, hv - 3)
            LB.add(x + u * c - v * s, y + u * s + v * c, r2.uniform(1.4, 2.4), r2.uniform(1.1, 1.8),
                   th + r2.uniform(-0.06, 0.06), 2.6, 2.75, awn(r2))
            cnt["awnings"] += 1
            crowd(x + u * c - v * s, y + u * s + v * c, r2.randint(0, 3), 2.5)

    # ---- T'Hó: awnings stop at the pale paving line (canon); visitors, few, on the plaza and the platform
    ok, m = view_mpp(0.0, 0.0)
    if ok and m < G_AWN:
        for side in range(4):
            for _ in range(rng.randint(1, 4)):
                f0 = rng.uniform(-0.9, 0.9)
                d = rng.uniform(4.0, 9.0)
                sp = rng.uniform(4.5, 6.5)
                for q in range(rng.randint(3, 8)):
                    f = f0 * (300 if side < 2 else 220) + q * sp
                    if side == 0:
                        x, y, th = f, -220 - d, 0.0
                    elif side == 1:
                        x, y, th = f, 220 + d, 0.0
                    elif side == 2:
                        x, y, th = 300 + d, f, math.pi / 2
                    else:
                        x, y, th = -300 - d, f, math.pi / 2
                    x += rng.uniform(-0.5, 0.5)
                    if open_ground(x, y, 1.8):
                        LB.add(x, y, rng.uniform(1.5, 2.3), rng.uniform(1.2, 1.7), th + rng.uniform(-0.04, 0.04),
                               2.6, 2.75, awn(rng))
                        cnt["awnings"] += 1
                        crowd(x, y, rng.randint(0, 3), 2.5)
        crowd(0.0, -172.0, rng.randint(14, 26), 7.0)                 # at the foot of the south stair
        for _ in range(rng.randint(4, 7)):                            # groups crossing the plaza
            gx, gy = rng.uniform(-280, 280), rng.choice([rng.uniform(-210, -160), rng.uniform(115, 210)])
            crowd(gx, gy, rng.randint(2, 7), 3.0)
        for _ in range(rng.randint(10, 18)):                          # along the hall on the platform top
            person(rng.uniform(-110, 110), rng.uniform(-124, -112), 8.0)
        crowd(40.0, 16.0, rng.randint(3, 6), 3.0, 8.0, check=False)   # at the foot of the temple stair
        crowd(200.0, -100.0, rng.randint(0, 4), 3.0, 0.0, check=False)
        crowd(0.0, 550.0, rng.randint(25, 45), 45.0)                  # the civic plaza

    # ---- cluster colonnades: people on the paved plot round some towers
    for idx, p in city.tower_par.items():
        x, y, hu, hv, th = C[idx, :5]
        ok, m = view_mpp(x, y)
        if not ok or m > G_PERSON or rng.random() > 0.45:
            continue
        t_ = th if p["along_u"] else th + math.pi / 2
        sg = rng.choice((-1, 1))
        ox, oy = -math.sin(t_) * sg * (p["D"] / 2 + 1.6), math.cos(t_) * sg * (p["D"] / 2 + 1.6)
        crowd(x + ox, y + oy, rng.randint(2, 8), 2.5)

    LB.flush(S)
    print(f"  life layer: {cnt} ({time.time() - t0:.1f}s)", flush=True)


def canopy(x, y, s, foot):
    """the dry forest painted on the ground plane as a continuous canopy: lumpy relief from crown-scale (7 m) and
    branch-scale (2.2 m) noise shaded by the sun, deeper hollows darker, crown-scale tone mottling between bare grey,
    silver and straw, a few darker semi-evergreen patches, straw stands, and a short march toward the sun for the
    shadow of the next crown. Each scale fades out where it is under about 2 pixels (no shimmer, no pebbles)."""
    sh = math.hypot(s[0], s[1])
    sx, sy, tan_el = s[0] / sh, s[1] / sh, s[2] / sh
    A = 6.0
    w7 = np.clip((7.0 / np.maximum(foot, 1e-3) - 2.0) / 3.0, 0, 1)
    w2 = np.clip((2.2 / np.maximum(foot, 1e-3) - 2.0) / 3.0, 0, 1)

    def hf(px, py):
        return 0.5 + w7 * (fbm(px, py, 7.0, 431, oct=2) - 0.5) + 0.45 * w2 * (vnoise(px, py, 2.2, 432) - 0.5)
    h = hf(x, y)
    e = 0.5
    hx = (hf(x + e, y) - hf(x - e, y)) / (2 * e)
    hy = (hf(x, y + e) - hf(x, y - e)) / (2 * e)
    nrm = np.stack([-A * hx, -A * hy, np.ones_like(hx)], -1)
    nrm /= np.linalg.norm(nrm, axis=1, keepdims=True)
    sh_ = np.zeros(len(x))
    for tt in (1.5, 3.5):
        sh_ += A * hf(x + sx * tt, y + sy * tt) > A * h + tt * tan_el
    lit = 1.0 - 0.25 * sh_
    grey, silver, straw, dark = (np.array(c_, np.float64) for c_ in ((150, 144, 134), (172, 168, 158), (184, 170, 136),
                                                                    (116, 108, 96)))
    t1 = 0.5 + w7 * (vnoise(x, y, 11.0, 433) - 0.5)
    t2 = vnoise(x, y, 30.0, 434)
    st = np.clip((fbm(x, y, 600.0, 408, oct=2) - 0.45) * 1.6, 0, 0.45)
    a1 = np.clip(t1 * 1.4 - 0.4, 0, 1)[:, None]
    col = grey[None, :] * (1 - a1) + silver[None, :] * a1
    a2 = np.clip(np.clip((t2 - 0.45) * 2, 0, 0.8) + st, 0, 0.85)[:, None]
    col = col * (1 - a2) + straw[None, :] * a2
    a3 = (np.clip((vnoise(x, y, 18.0, 435) - 0.68) * 4, 0, 0.6) * w7)[:, None]
    col = col * (1 - a3) + dark[None, :] * a3
    col *= (0.74 + 0.4 * h)[:, None]
    return col.astype(np.float32), nrm, lit.astype(np.float32)


def edge_shadow(city, Pg, mask, s, self_lit):
    """the forest's edge throws its shadow onto the paving on the side away from the sun (a 10 m canopy)"""
    sh = math.hypot(s[0], s[1])
    sx, sy = s[0] / sh, s[1] / sh
    L = 10.0 * sh / s[2]
    idx = np.nonzero(mask)[0]
    if not len(idx):
        return
    x, y = Pg[idx, 0], Pg[idx, 1]
    nearf = lookup_bilinear(city.forest_f, x + sx * L * 0.5, y + sy * L * 0.5) > 0.01
    idx, x, y = idx[nearf], x[nearf], y[nearf]
    if not len(idx):
        return
    frac = np.zeros(len(idx))
    for t in (0.25, 0.5, 0.75, 1.0):
        frac += forest_mask(city, x + sx * L * t, y + sy * L * t)
    self_lit[idx] *= (1 - 0.65 * frac / 4).astype(np.float32)


def cenote_v2(city, Pg, d_all, gb, gn, self_lit, s, has, cid, foot):
    """cenotes in the 2035 drought: a broken opening (the lip overhangs the shaft by up to 14 % of its radius), a broken
    pale rock apron reaching 1.35-1.8 radii (the ruled 1.8 r is the limit) with litter breaking it, a dark wet lip, the
    shaft wall with vertical streaks, hanging roots near the top, one ledge, and the bleached band of old water levels
    above the low water; dark water with a rubble cone in about half; dry ones a rubble and cracked-mud floor"""
    CLs = np.array([c[:5] for c in city.cenotes])
    AP = np.array([c[5] for c in city.cenotes])
    k = cid[has] - 1
    x0, y0, r, dep, dry = CLs[k].T
    ap = AP[k]
    px, py = Pg[has, 0], Pg[has, 1]
    rx, ry = px - x0, py - y0
    rr = np.hypot(rx, ry)
    ca, sa = rx / np.maximum(rr, 1e-6), ry / np.maximum(rr, 1e-6)
    sd = (k * 0.6180339) % 1.0 * 50.0
    ropen = r * (0.86 + 0.14 * vnoise(ca * 2.2 + sd, sa * 2.2 + sd, 1.0, 501))
    raps = np.minimum(r * (1.35 + 0.45 * vnoise(ca * 1.7 + sd, sa * 1.7 - sd, 1.0, 502)), ap)
    apr = (rr >= ropen) & (rr < raps + (vnoise(px, py, 1.6, 503) - 0.5) * 1.6)
    apr &= ~((fbm(px, py, 3.5, 504, oct=2) > 0.7) & (rr > r * 1.3))
    if apr.any():
        q = has[apr]
        tex = (0.86 + 0.16 * vnoise(px[apr], py[apr], 2.4, 505) + 0.08 * (vnoise(px[apr], py[apr], 0.7, 506) - 0.5))
        colr = np.array(APRON, np.float32)[None, :] * tex[:, None].astype(np.float32)
        lip = rr[apr] < ropen[apr] + 0.8
        colr[lip] *= 0.76
        gb[q] = colr
        gn[q] = (0, 0, 1.0)
        self_lit[q] = 1.0
    hole = rr < ropen
    if not hole.any():
        return
    hh = has[hole]
    cx, cy, rh, dp_, dr_ = x0[hole], y0[hole], r[hole], dep[hole], dry[hole]
    kk = k[hole]
    d = d_all[hh]
    P0 = Pg[hh]
    ox, oy = P0[:, 0] - cx, P0[:, 1] - cy
    a2 = d[:, 0] ** 2 + d[:, 1] ** 2
    b2 = 2 * (ox * d[:, 0] + oy * d[:, 1])
    c2 = ox * ox + oy * oy - rh * rh
    t1 = (-b2 + np.sqrt(np.maximum(b2 * b2 - 4 * a2 * c2, 0))) / (2 * np.maximum(a2, 1e-12))
    zw = P0[:, 2] + t1 * d[:, 2]
    wall = zw > -dp_
    Pn = P0.copy()
    Pn[wall] = P0[wall] + d[wall] * t1[wall, None]
    tw = (-dp_[~wall] - P0[~wall, 2]) / d[~wall, 2]
    Pn[~wall] = P0[~wall] + d[~wall] * tw[:, None]
    nn = np.tile(np.array([0, 0, 1.0]), (len(hh), 1))
    nn[wall, 0] = -(Pn[wall, 0] - cx[wall]) / rh[wall]
    nn[wall, 1] = -(Pn[wall, 1] - cy[wall]) / rh[wall]
    nn[wall, 2] = 0
    colh = np.zeros((len(hh), 3), np.float64)
    # wall
    wi = np.nonzero(wall)[0]
    if len(wi):
        arc = np.arctan2(Pn[wi, 1] - cy[wi], Pn[wi, 0] - cx[wi]) * rh[wi]
        zz = Pn[wi, 2]
        cw_ = np.array(ROCKWALL, np.float64)[None, :] * (0.82 + 0.3 * vnoise(arc, zz * 0.11, 1.2, 513))[:, None]
        ringh = 2.2 + 1.6 * hash01(kk[wi], 511)
        zl = -2.0 - np.maximum(dp_[wi] - ringh - 3.0, 0.5) * hash01(kk[wi], 512)
        band = zz < -dp_[wi] + ringh
        cw_[band] = np.array(CALCITE, np.float64)[None, :] * (0.9 + 0.12 * vnoise(arc[band], zz[band], 0.8, 514))[:, None]
        cw_[np.abs(zz - zl) < 0.3] *= 1.2
        cw_[(zz > zl - 1.1) & (zz < zl - 0.3)] *= 0.72
        cw_[(zz > -2.6) & (vnoise(arc, arc * 0 + 3.0, 0.9, 515) > 0.62)] *= 0.7
        colh[wi] = cw_
    fi = np.nonzero(~wall)[0]
    if len(fi):
        fx, fy = Pn[fi, 0], Pn[fi, 1]
        drym = dr_[fi] > 0.5
        cf = np.array(WATER, np.float64)[None, :] * (0.9 + 0.2 * vnoise(fx, fy, 3.0, 516))[:, None]
        # the debris cone under the opening shows above the low water in about half
        h1, h2, h3 = hash01(kk[fi], 521), hash01(kk[fi], 522), hash01(kk[fi], 523)
        dcx, dcy = cx[fi] + (h1 - 0.5) * 0.5 * rh[fi], cy[fi] + (h2 - 0.5) * 0.5 * rh[fi]
        da = np.arctan2(fy - dcy, fx - dcx)
        rcone = 0.3 * rh[fi] * (0.75 + 0.5 * vnoise(np.cos(da) * 2 + h1 * 9, np.sin(da) * 2, 1.0, 524))
        cone = (h3 < 0.55) & (np.hypot(fx - dcx, fy - dcy) < rcone) & ~drym
        cf[cone] = np.array(RUBBLE, np.float64)[None, :] * (0.75 + 0.35 * vnoise(fx[cone], fy[cone], 0.9, 517))[:, None]
        if drym.any():
            rub = np.array(RUBBLE, np.float64)[None, :] * (0.72 + 0.4 * vnoise(fx[drym], fy[drym], 1.1, 518))[:, None]
            mud = fbm(fx[drym], fy[drym], 4.0, 519, oct=2) > 0.55
            rub[mud] = np.array(CLAY, np.float64)[None, :] * (0.85 + 0.15 * vnoise(fx[drym][mud], fy[drym][mud], 0.6, 520))[:, None]
            cf[drym] = rub
        colh[fi] = cf
    gb[hh] = colh.astype(np.float32)
    gn[hh] = nn
    Pg[hh] = Pn
    qx, qy = Pn[:, 0] - cx, Pn[:, 1] - cy
    a3 = s[0] * s[0] + s[1] * s[1]
    b3 = 2 * (qx * s[0] + qy * s[1])
    c3 = qx * qx + qy * qy - rh * rh
    t3 = (-b3 + np.sqrt(np.maximum(b3 * b3 - 4 * a3 * c3, 0))) / (2 * a3)
    self_lit[hh] = ((Pn[:, 2] + t3 * s[2]) >= -0.01).astype(np.float32)


def wear(P, n, foot):
    """tonal wear on built surfaces: low-frequency patches (patched and older stucco), faint rain and dust streaks on
    walls where they can be resolved, dust at the wall foot, stains on roofs. Tone only, a few percent."""
    x, y, z = P[:, 0], P[:, 1], P[:, 2]
    f = 1 + 0.04 * (fbm(x + 0.37 * z, y + 0.61 * z, 40.0, 91, oct=2) - 0.5)
    vert = np.abs(n[:, 2]) < 0.5
    f[vert & (z < 1.4)] *= 0.965
    roof = n[:, 2] > 0.5
    f[roof] *= 1 + 0.02 * (vnoise(x[roof], y[roof], 9.0, 95) - 0.5)
    return f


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


def forest_mask(city, x, y):
    ff = lookup_bilinear(city.forest_f, x, y)
    jit = (fbm(x, y, 9.0, 5, oct=2) - 0.5) * 0.5
    return (ff + jit * 0.9) > 0.5


def ground_colour(city, x, y, info=None):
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
    if V2:
        # drought dust and wear: low-frequency tone only (never a painted texture)
        dn = fbm(x, y, 240.0, 81, oct=2)
        out *= (1 + 0.07 * (dn - 0.5) + 0.03 * (vnoise(x, y, 35.0, 82) - 0.5))[:, None].astype(np.float32)
        dw = np.clip((fbm(x, y, 700.0, 83, oct=2) - 0.52) * 3.0, 0, 0.35).astype(np.float32)
        out = out * (1 - dw[:, None]) + np.array(DUST, np.float32)[None, :] * dw[:, None]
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
    if V2:
        # a footpath (tanker width) from each cluster's cenote through its park to the courtyard streets
        pid = lookup(city.PARK, x, y)
        pm = np.nonzero(fm & (pid > 0))[0]
        if len(pm):
            k = pid[pm] - 1
            cen = np.array([city.cenotes[i][:3] + (city.cenotes[i][5],) for i in k])
            meta = [city.cen_meta[i] for i in k]
            pr = np.array([m[0] for m in meta])
            ang = np.array([math.atan2(m[1][1] - c_[1], m[1][0] - c_[0]) if m[1] else 0.7 for m, c_ in zip(meta, cen)])
            rx, ry = x[pm] - cen[:, 0], y[pm] - cen[:, 1]
            along = rx * np.cos(ang) + ry * np.sin(ang)
            perp = -rx * np.sin(ang) + ry * np.cos(ang)
            half_w = 2.3 + 0.8 * (vnoise(along, cen[:, 0] * 0.01, 9.0, 88) - 0.5)
            on = (along > cen[:, 3] * 0.9) & (along < pr + 20) & (np.abs(perp) < half_w)
            if on.any():
                q = pm[on]
                out[q] = np.array(PATH, np.float32) * (0.94 + 0.08 * vnoise(x[q], y[q], 3.0, 89))[:, None].astype(np.float32)
                fm[q] = False
    if info is not None:
        info["fm"] = fm
    if fm.any() and not V2:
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
        if V2 and hit.any():
            dh = np.linalg.norm(P[hit] - cam.C, axis=1)
            base[hit] *= wear(P[hit], nrm[hit], dh / cam.fpx)[:, None].astype(np.float32)
        g_ = (~hit) & (dirs[:, 2] < -1e-7)
        tg = -cam.C[2] / dirs[g_, 2]
        Pg = cam.C + dirs[g_] * tg[:, None]
        far = tg * np.linalg.norm(dirs[g_], axis=1) > 80000
        ginfo = {}
        gb = ground_colour(city, Pg[:, 0], Pg[:, 1], ginfo)
        gn = np.tile(np.array([0, 0, 1.0]), (len(Pg), 1))
        self_lit = np.ones(len(Pg), np.float32)
        if V2:
            foot = tg * np.linalg.norm(dirs[g_], axis=1) / cam.fpx      # metres per supersampled pixel
            fmk = ginfo["fm"]
            if fmk.any():
                cc_, cn_, cl_ = canopy(Pg[fmk, 0], Pg[fmk, 1], s, foot[fmk])
                gb[fmk] = cc_
                gn[fmk] = cn_
                self_lit[fmk] = cl_
            edge_shadow(city, Pg, ~fmk, s, self_lit)
        # cenote shafts: the rim, the wall and the water metres below
        cid = lookup(city.CEN, Pg[:, 0], Pg[:, 1])
        has = np.nonzero(cid > 0)[0]
        if V2 and len(has):
            cenote_v2(city, Pg, dirs[g_], gb, gn, self_lit, s, has, cid, foot)
        elif len(has):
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
    ap.add_argument("--v2", action="store_true", help="controlled irregularity and the life layer; writes *_v2.png")
    a = ap.parse_args()
    global V2
    V2 = a.v2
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
        render(v, city, S, os.path.join(a.out, f"maya_{name}{'_v2' if V2 else ''}.png"), ss=a.ss)


if __name__ == "__main__":
    main()
