#!/usr/bin/env python3
"""Code-painted reference layout for Tawantinsuyu atlas_above_p1, "The Huatanay valley from the air" (22 Nov 2026,
Inca keeper). docs/08 "Technique on the shelf: code-painted geometry". It is a LAYOUT, never a render path.

A matte volume study of masses and heights only: a real pinhole camera with a true horizon (and earth curvature),
a z-buffer over planar triangles, ONE sun vector (shading and cast shadows from two shadow maps), haze that thickens
with distance and thins with altitude, rendered at 2x and shrunk with Lanczos. No ink lines, no text, no people, no
facade detail (no windows), no painterly effects. Kept-up look from plain clean masses, crisp parapets, trimmed roof
gardens and light tones (r154c: blank or dark stone came back as holes and weeds).

World frame: metres; x east, y north, z up; origin = the Haukaypata ushnu; z = 0 is the city datum (3,399 m).
Valley frame used to lay things out: a = along bearing 120 (down-valley), b = along bearing 30 (left of the camera);
n = b - b_c(a) is the offset from the smoothed valley centreline.

DIMENSION TABLE (every number below is used by the code; sources: canon/inca/city_kit.md s.2-5 and 7,
docs/canon/inca.md Geography/Districts/SCALE/VALLEY AERIALS, canon/inca/atlas_factboard.md tiles A and H,
canon/inca/atlas_ch1-4.md, canon/inca/city_plan.json; "RULED" = set by the Inca keeper on 22 Nov 2026 where canon left
a number open or contradicted itself; logged in canon/inca/city_kit.md s.7 "Valley aerial dimension table" and
docs/02-decisions-log.md)

| Element | Plan (m) | Height (m over the datum unless said) |
|---|---|---|
| Datum | Haukaypata ushnu, x = y = 0 | 0 = 3,399 m |
| Valley floor fall | Pumaqchupan a 950 / Wanchaq a 3,720 / Rumiqolqa a 32,600 / Huacarpay a 35,000 | -79 / -89 / -299 / -369; the core head rises +70 per km up-valley (fan) |
| Slope-foot lines (RULED: through the gazetteer points; the valley bends ~13 deg left after Wanchaq) | left foot b (km) at a = 0.3/1.5/3.5/5/7/10/12/15/21/27/33 km: 0.6/0.5/1.3/2.3/3.6/4.0/4.5/5.1/6.1/6.5/6.2; right foot: -1.35/-2.05/-1.6/-1.35/-0.7/0.35/1.15/1.8/3.1/4.1/4.8; smoothed 0.5 km; centreline = their middle | - |
| Floor width, slope foot to slope foot | 2.0 at the core head, 2.55 at the core's edge (a 1.5 km), 3.25 at Wanchaq, 4.0 at Larapa-Qayra, 3.3 at Saylla, 1.4 at the Rumiqolqa neck | foot line wanders +-110 |
| Valley sides | profile z = floor + Hr * tanh(u / (Hr / 0.70)); u = distance past the foot | 35 deg at the foot, 28 deg 600 m up the slope, rounding to the ridge about 2.3 km out |
| North (left) rim (RULED) | ridges with spurs every ~1.7 km | 800 above the datum (4,200 m) near Qosqo, 880-900 down-valley; Pachatusan 1,443 (4,842 m) at a 15.1, b 12.4 km |
| South (right) rim (RULED; kit's "800 m" applies to the north rim) | ridges with spurs | 450-470 near Qosqo (3,850-3,870 m), Wanakawri knob 501 (3,900 m) at a 7.56, b -3.49 km, 650-750 down-valley |
| Building limit (canon) | the 3,750 m terrace line | 351; nothing built above it, upper slopes bare tawny grass |
| Farm terraces | lower slopes, foot to the 3,750 m line | risers every 3.2 m of height (tone bands, faded beyond 4 km) |
| Contour rows (T3) | separate rows along the contours, 12 deep, 40-130 long, gaps 20-60, rows every 30 m of height | 2-4 storeys (6.6-13.2) at the front, built into the slope |
| Saqsaywaman lawn (RULED from canon 3,701 m summit and V1 ~3,650 m) | esplanade in front of (up-valley of) the walls | 250 (3,649 m) |
| Saqsaywaman walls (RULED) | THREE continuous walls, each 360 m long (b 310..670), wall lines across the valley axis; plan zigzag of 15 sharp V points (salients) pointing up-valley, pitch 24, depth 12 (90 deg V); walls 24 m apart (12 m terrace between a V tip and the wall below) | wall 1: 250->258 (8), wall 2: 258->265 (7), wall 3: 265->271 (6); level tops; knob behind at 302 (3,701 m); nothing built on the hill |
| Puma core d1 | a -1,300..1,450, slope foot to hill foot; lanes 6, streets 10; kancha compounds 50-110 x 45-115, ranges 9-11 deep round 1-2 courts | 6.6-8.0 (two storeys, cap 8); Kasana and Hatunkancha 9.5 |
| Haukaypata / Kusipata | a -110..130, b -95..90 / a -150..-40, b -250..-130; Saphy channel 5 wide at b -112 | ushnu 14 x 14 x 0.5 + 8 x 8 x 0.4 |
| Qorikancha (L1, the ONE sacred zone) | centre a 496, b -60; ONE closed outer wall 200 (a) x 150 (b), 1.8 thick; inside, four separate halls 20 deep on the four sides of ONE open paved court 72 x 72, open corners closed by low plain walls; the near (up-valley, west) side bows out in ONE short curved wall, radius 34, 22 out | outer wall 7; halls 9 with flat matte bronze roofs; corner walls 4; ONE gold band 0.8 high along the top of the bow only; maize garden beds on the south-west (right) side |
| Field grid (RULED: straight sightline avenues) | ONE straight frame for avenue, channel, rail and lots: origin at the tram stop (a 1,300, b 200), s along bearing 107.4, q across (left +) | - |
| Tram avenue | q 0, from the stop to s 27 km; 48 wide: paving, tree rows at +-19, ochre lane 28 with two track pairs at +-6.5 (bands 2.5), grass between the pairs | trams 30 x 2.6 x 3.4 |
| Tram stop (r154c rule) | ONE island platform BETWEEN the two pairs, s 10..70, along the rails; rails end at its near end; crossover s 100..160; paved forecourt with trees between it and the core | platform +0.35; flat bronze roof 60 x 6 at 4.8, posts 0.6 square every 9 m |
| Huatanay channel | from Pumaqchupan (a 950, b -120), then q -330 on a lot boundary, dead straight; water 12, stone banks 6 each side; the Saphy (5 wide) runs west of the plaza and round the SW side of the Qorikancha garden | flush (the bank drop is below layout resolution) |
| Valley rail | q -738 (lot boundary) through the Wanchaq interchange (L7), swinging to q -1,044 after it, between the venues; rises from under the core at s 230 | flat deck 8 wide, 1.6 deep, on square piers 3 x 3, 7 high, every 30 m |
| Wanchaq interchange (L7) | on the rail at L7, 240 x 50 | 12 |
| Tower field (T1 in T2) | from a 1,500 (1 km beyond the Qorikancha) slope foot to slope foot; lots 112 (s) x 102 (q) incl. 12 m streets; a 36 m cross avenue every sixth row; 15 % kallanka lots (two halls), 5 % parks; ONE tower per lot on 74 % of lots (92 % in Wanchaq and Larapa) at a random corner, so towers stand 40-80 m apart (canon); ceque rays from the Qorikancha leave tower-free lots | tower sides 29-36 (canon 30-45), height at least 1.45 x side (canon 1-2, never slim) |
| Tower heights by district (canon bands; this view takes the upper part so towers read as towers) | d7 Rimaqpampa and channel 13-14 storeys; d5 right foot 12-14; d6 Wanchaq (a 3.0-5.5 km) 19-20; d8 Larapa (a 5.5-9.5 km, north bank) 19-20; d9 Qayra 10-12; d11-d12 (a > 18 km) 8-14 in clusters with ayllu fields between | storey 3.3 |
| Sky courts | every 4-6 floors a double-height court (6.6) cut 9 deep into ONE face, 4 m piers at its ends, parapet 1.1, two small trees | slot interior shaded |
| Tower plaster | three towers in ten: ochre, rust or red clay plaster on the upper 30-50 % | - |
| Court blocks between towers (RULED for valley aerials: 3-5 storeys so towers stand 2.5-4x above them; canon 3-8) | perimeter ring 12 deep round a planted court, long sides split in two | 9.9-16.5 |
| Roofs | pale stone with a 1.5-3 m clean margin (the parapet), a trimmed planted bed inside, solar strips on some | bed 0.5-0.6, solar 0.4 |
| Venues (T5) at canon spots | Larapa stadium 290 x 240 ring, open 180 x 130; Wanchaq ball stadium 230 x 190 (sliding roof closed); arena 150 x 130; velodrome 160 x 110 | 44 / 35 / 38 / 15 |
| Defence House (L8) | hall 150 x 30 on a 35 m spur at a 3,555, b -1,758 | 10 (its three low walls are below resolution) |
| Yachaywasi (L5) | four pillared halls 130 x 22 along contours at a 450..900, NE slope | 24 |
| Camera (city kit V1, job atlas_above_p1) | 1,550 m up-valley of the plaza along the view and 300 m left of the line through it (behind Saqsaywaman), bearing 113 (ESE; the three walls whole in the lower left, Pachatusan just off the left edge) | 640 (4,039 m); 15 deg down; 60 deg horizontal field = a 31 mm lens on full frame; 16:9 |
| Sun | early afternoon in the June dry season at 13.5 S: azimuth 321 (behind the camera's LEFT shoulder), 43 deg up | - |
| Haze | extinction 1/22 km at the datum, scale height 0.9 km | - |
| Ausangate (L15) | bearing 110 from the plaza, 87 km; a broad glaciated dome about 14 km wide across the line of sight with six summits on it | summit 2,985 (6,384 m), glacier above 1,600 (5,000 m); nearer ranges (closing range 1,120 +-260 at 35-41 km, middle range ~1,330 at 50-65 km) hide its lower half |

Size check (printed by the script): Qosqo holds 4,000,000 on 160 km2 of district land at 25,000 per km2, floor-area
ratio about 3 (canon factboard). The lots drawn here are counted and their floor area summed; at about 40 m2 of floor per
person for homes and work together, the drawn valley holds about the stated population (see README).

Views (3840 x 2160):
  aerial    qosqo_valley_aerial.png    the job's camera (above)
  facades   qosqo_tower_facades.png    facade-grammar study of Rimaqpampa from a contour-row roof (optional 2nd ref)

Usage: python build_layout.py [aerial] [facades] [--ss 2] [--out DIR] [--scale 1.0] [--v2]   (default: aerial only)
  --v2 writes qosqo_valley_aerial_v2.png / qosqo_tower_facades_v2.png: the same layout with small controlled irregularity
  and a sparse life layer (see README "v2"), and since 22 Nov the CITY LAYERS of canon/inca/city_kit.md s.9: the fabric
  shows its era (L0 puma core of fitted stone, L1 clay-plastered kancha town, L2 rail ring and spine, L3 mid-century
  court blocks with the first towers, L4 new towers, enclosed ayllu kancha pockets, two generations of contour rows) on
  the unchanged v1 layout; without it the v1 files come out unchanged.
Needs numpy and Pillow only.
"""
import argparse
import math
import os
import random
import time

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
# --v2 (22 Nov 2026): the same layout with small controlled irregularity (a few percent on non-canon widths and tones,
# never wobbly geometry), three fixes (a less smooth Saqsaywaman hill, less dune-like slopes, a faint window rhythm on
# the aerial towers) and a sparse LIFE LAYER of plain matte marks (people specks, trams, valley-train cars, coaches,
# cargo trikes, katu stalls under cloth, laundry, roof furniture, terrace paths, camelid herds, thin cloud shadow).
# Every v2 draw comes from JR, so the v1 layout (rng) stays the same underneath; without --v2 the output is unchanged.
V2 = False
JR = random.Random(0)

# ------------------------------------------------------------------ valley frame
AX = np.array([math.sin(math.radians(120.0)), math.cos(math.radians(120.0))])
BX = np.array([math.sin(math.radians(30.0)), math.cos(math.radians(30.0))])


def ab2xy(a, b):
    return a * AX[0] + b * BX[0], a * AX[1] + b * BX[1]


def xy2ab(x, y):
    return x * AX[0] + y * AX[1], x * BX[0] + y * BX[1]


def gaz(xkm, ykm):
    """gazetteer km (x east, y north from the ushnu) -> (a, b) metres"""
    return xy2ab(xkm * 1000.0, ykm * 1000.0)


_AG = np.arange(-8000.0, 130001.0, 10.0)


def _smooth(knots, sigma):
    ka = np.array([k[0] for k in knots], float)
    kv = np.array([k[1] for k in knots], float)
    v = np.interp(_AG, ka, kv)
    if sigma > 0:
        s = sigma / 10.0
        r = int(3 * s)
        k = np.exp(-0.5 * (np.arange(-r, r + 1) / s) ** 2)
        k /= k.sum()
        v = np.convolve(np.pad(v, r, mode="edge"), k, mode="valid")
    return v


KM = 1000.0
# slope-foot lines (absolute b, metres) through the gazetteer points; the centreline is their middle
_BL = _smooth([(-8 * KM, 600), (0.3 * KM, 600), (1.5 * KM, 500), (3.5 * KM, 1300), (5 * KM, 2300), (7 * KM, 3600),
               (10 * KM, 4000), (12 * KM, 4500), (15 * KM, 5100), (21 * KM, 6100), (27 * KM, 6500), (33 * KM, 6200),
               (40 * KM, 6100), (130 * KM, 6100)], 500)
_BR = _smooth([(-8 * KM, -1350), (0, -1350), (1.5 * KM, -2050), (3.5 * KM, -1600), (5 * KM, -1350), (7 * KM, -700),
               (10 * KM, 350), (12 * KM, 1150), (15 * KM, 1800), (21 * KM, 3100), (27 * KM, 4100), (33 * KM, 4800),
               (40 * KM, 5100), (130 * KM, 5100)], 500)
_BC = (_BL + _BR) / 2
_DBC = np.gradient(_BC, 10.0)
_FZ = _smooth([(-8 * KM, 560), (-1.6 * KM, 112), (-0.8 * KM, 56), (0, 0), (0.95 * KM, -79), (1.6 * KM, -86),
               (3.72 * KM, -89), (10 * KM, -140), (20 * KM, -220), (32.6 * KM, -299), (35 * KM, -369), (130 * KM, -400)], 150)
_RL = _smooth([(-8 * KM, 800), (5 * KM, 800), (12 * KM, 880), (20 * KM, 900), (30 * KM, 850), (130 * KM, 850)], 1500)
_RR = _smooth([(-8 * KM, 450), (4 * KM, 460), (9 * KM, 500), (15 * KM, 650), (22 * KM, 700), (30 * KM, 750),
               (130 * KM, 750)], 1500)


def b_c(a):
    return np.interp(a, _AG, _BC)


def b_c_slope(a):
    return np.interp(a, _AG, _DBC)


def floor_z(a):
    return np.interp(a, _AG, _FZ)


def foot_left(a):
    return np.interp(a, _AG, _BL)


def foot_right(a):
    return np.interp(a, _AG, _BR)


def S(t):
    t = np.clip(t, 0.0, 1.0)
    return t * t * (3 - 2 * t)


_NG = np.random.default_rng(11).random((1024, 1024))


def vnoise(x, y):
    x = np.asarray(x, float)
    y = np.asarray(y, float)
    xi = np.floor(x)
    yi = np.floor(y)
    fx = x - xi
    fy = y - yi
    fx = fx * fx * (3 - 2 * fx)
    fy = fy * fy * (3 - 2 * fy)
    i0 = xi.astype(np.int64) & 1023
    j0 = yi.astype(np.int64) & 1023
    i1 = (i0 + 1) & 1023
    j1 = (j0 + 1) & 1023
    v = (_NG[j0, i0] * (1 - fx) + _NG[j0, i1] * fx) * (1 - fy) + (_NG[j1, i0] * (1 - fx) + _NG[j1, i1] * fx) * fy
    return 2 * v - 1


def cellv(i, j):
    """a hash in [0, 1) per integer cell (i, j); the index map is a bijection mod 1024"""
    i = np.asarray(i).astype(np.int64)
    j = np.asarray(j).astype(np.int64)
    return _NG[(13 * i + 7 * j + 5) & 1023, (4 * i + 11 * j + 977) & 1023]


def fbm(x, y, octaves=3):
    tot = 0.0
    amp = 1.0
    norm = 0.0
    for k in range(octaves):
        tot = tot + amp * vnoise(x * 2 ** k + 17.3 * k, y * 2 ** k - 9.1 * k)
        norm += amp
        amp *= 0.5
    return tot / norm


# ------------------------------------------------------------------ landmarks (a, b metres)
QORI_A, QORI_B = gaz(0.4, -0.3)            # ~ (496, -60)
PLAZA = (-110.0, 130.0, -95.0, 90.0)
KUSI = (-150.0, -40.0, -250.0, -130.0)
WAN_A, WAN_B = gaz(3.2, -1.9)              # Wanchaq interchange
DEF_A, DEF_B = gaz(2.2, -3.3)              # Defence House
LAR_A, LAR_B = gaz(7.7, -0.8)              # Larapa National Stadium
BALL_A, BALL_B = gaz(4.4, -2.25)
ARENA_A, ARENA_B = gaz(5.1, -2.6)
VELO_A, VELO_B = gaz(4.2, -2.7)
WAKA_A, WAKA_B = gaz(4.8, -6.8)            # Wanakawri
PACHA_A, PACHA_B = gaz(19.3, 3.2)          # Pachatusan
AUS_A, AUS_B = xy2ab(87000 * math.sin(math.radians(110)), 87000 * math.cos(math.radians(110)))
YACHA_A, YACHA_B = gaz(0.9, 0.4)
N_AVE = 350.0
# the field grid: ONE straight frame for the avenue, the channel, the rail and every lot (straight sightline avenues).
# origin at the tram stop; s along the avenue (bearing 107.4, 12.6 deg left of the a axis), q across it (left +)
GO = (1300.0, 200.0)
GTH = math.atan(0.223)
GG = (math.cos(GTH), math.sin(GTH))
GH = (-math.sin(GTH), math.cos(GTH))
Q_CHAN = -330.0      # on a lot boundary: the channel and its banks take the street between two lot rows
S_END = 27000.0
CEQUES = [math.radians(d) for d in (-11.0, 3.0, 15.0)]   # ceque rays from the Qorikancha across the field
SAPHY = [(-500.0, -112.0), (300.0, -112.0), (370.0, -228.0), (700.0, -228.0), (950.0, -120.0)]
N_CHAN = -120.0
A_TOWER = 1500.0
A_CORE_END = 1450.0
STOP_A0, STOP_A1 = 1310.0, 1370.0
WALL_B0, WALL_B1 = 310.0, 670.0
WALL_A = (-800.0, -776.0, -752.0)          # re-entrant lines of walls 1-3 (tips 12 m nearer the camera)
WALL_Z = ((250.0, 258.0), (258.0, 265.0), (265.0, 271.0))


def grid2ab(sv, qv):
    return GO[0] + sv * GG[0] + qv * GH[0], GO[1] + sv * GG[1] + qv * GH[1]


def ab2grid(a, b):
    da, db = a - GO[0], b - GO[1]
    return da * GG[0] + db * GG[1], da * GH[0] + db * GH[1]


def dist_poly(a, b, pts):
    best = 1e9
    for (a0, b0), (a1, b1) in zip(pts[:-1], pts[1:]):
        da, db = a1 - a0, b1 - b0
        t = max(0.0, min(1.0, ((a - a0) * da + (b - b0) * db) / (da * da + db * db)))
        best = min(best, math.hypot(a - a0 - t * da, b - b0 - t * db))
    return best


def rail_q(sv):
    return np.interp(sv, [0, 2600, 3200, 1e6], [-738.0, -738.0, -1044.0, -1044.0])   # on lot boundaries


def hill_profile(a):
    """absolute z of the Saqsaywaman landform along a, before its lateral mask"""
    a = np.asarray(a, float)
    fl = floor_z(a)
    z = np.where(a <= -800, 250 + 0.03 * (-800 - a), 0.0)
    z = np.where((a > -800) & (a <= -700), 250 + (a + 800) / 100 * 21, z)
    z = np.where((a > -700) & (a <= -560), 271 + 31 * S((a + 700) / 140), z)
    t = np.clip((a + 560) / 460, 0, 1)
    down = 302 + (fl - 302) * (0.5 - 0.5 * np.cos(np.pi * t))
    z = np.where(a > -560, down, z)
    return z


def hill_mask(a, b):
    return S((b - 120) / 220) * (1 - S((a + 60) / 60))


def zf(a, b):
    """terrain height (m over the datum) at valley coordinates a, b (arrays)"""
    a = np.asarray(a, float)
    b = np.asarray(b, float)
    fl = floor_z(a)
    n = b - b_c(a)
    z = fl.copy()
    for side, ffun, rfun, ph in ((1, foot_left, _RL, 0.0), (-1, foot_right, _RR, 2.1)):
        foot = ffun(a) + side * 110 * vnoise(a / 900 + (3.1 if side > 0 else 9.2), 7.7 if side > 0 else 1.3)
        u = side * (b - foot)
        up = np.maximum(u, 0.0)
        Habs = np.interp(a, _AG, rfun)
        Hr = np.maximum(Habs - fl, 150.0)
        zs = Hr * np.tanh(up / (Hr / 0.70))
        ramp = S(up / 350)
        if V2:
            # spurs whose amplitude and phase wander (not parallel dune crests), gullies down the fall line and some
            # mid-scale relief; the foot line, the 35 deg foot and the rim heights stay as v1
            z1_ = zs + Hr * 0.10 * np.sin(2 * np.pi * a / 1700 + up / 1300 + ph) * ramp
            z1_ = z1_ + Hr * 0.06 * np.sin(2 * np.pi * a / 640 + up / 700 + 2 * ph) * ramp * S((up - 300) / 600)
            wob = 1.3 * vnoise(a / 2600 + ph, up / 2600 + 4.0)
            amp = 0.75 + 0.35 * vnoise(a / 2100 + 7 + ph, up / 1800)
            zs = zs + Hr * 0.10 * amp * np.sin(2 * np.pi * a / 1700 + up / 1300 + ph + wob) * ramp
            zs = zs + Hr * 0.05 * np.sin(2 * np.pi * a / 640 + up / 700 + 2 * ph + 1.7 * wob) * ramp * S((up - 300) / 600)
            gul = (1 - np.abs(vnoise(a / 240 + 31 * side, up / 1500 + 2.0))) ** 5
            zs = zs - Hr * 0.04 * gul * S((up - 40) / 300)
            zs = zs + Hr * 0.018 * fbm(a / 330 + 13 + ph, up / 330, 2) * ramp
            rill = (1 - np.abs(vnoise(a / 95 + 57 * side, up / 520 + 6.0))) ** 4
            zs = zs - 9.0 * rill * S((up - 60) / 200)
            zs = zs + 5.0 * fbm(a / 120 + 21 + ph, up / 120 - 4, 2) * ramp
            zs = z1_ + (zs - z1_) * S((up - 40) / 120)
        else:
            zs = zs + Hr * 0.10 * np.sin(2 * np.pi * a / 1700 + up / 1300 + ph) * ramp
            zs = zs + Hr * 0.06 * np.sin(2 * np.pi * a / 640 + up / 700 + 2 * ph) * ramp * S((up - 300) / 600)
        zs = zs + Hr * 0.09 * fbm(a / 1100 + ph, up / 1100, 3) * ramp
        zs = zs + 260 * fbm(a / 4000 + ph, up / 4000, 2) * S((up - 1800) / 1800)
        zs = zs + 420 * S((up - 3500) / 6000)
        z = np.where(u > 0, fl + zs, z)
    # Saqsaywaman hill
    hm = hill_mask(a, b) * (1 - S((b - 1400) / 600))
    z = np.maximum(z, fl + hm * (hill_profile(a) - fl))
    if V2:
        # the knob behind the walls: low swells and hollows of a few metres (the summit stays at about 302)
        knob = hm * S((a + 690) / 60) * S((hm - 0.15) / 0.2) * S((hm * (hill_profile(a) - fl) - 8) / 15)
        z = z + knob * (4.5 * fbm(a / 150 + 3.3, b / 150 + 1.1, 3) + 3.0 * vnoise(a / 420, b / 420 + 8))
    # the Defence House spur, a low ridge reaching out from the south slope
    sp = 35 * np.exp(-((a - DEF_A) / 230) ** 2) * S((foot_right(a) + 350 - b) / 300)
    z = np.maximum(z, fl + sp)
    # Wanakawri knob on the southern rim
    z = z + 60 * np.exp(-((a - WAKA_A) ** 2 + (b - WAKA_B) ** 2) / (2 * 500.0 ** 2))
    # Pachatusan massif
    d = np.hypot(a - PACHA_A, b - PACHA_B)
    z = np.maximum(z, 1443 - 0.42 * d + 60 * fbm(a / 900, b / 900, 2))
    # the ranges closing the valley beyond the Rumiqolqa neck
    close = 1120 + 260 * fbm(b / 5000 + 3, a / 5000, 3)
    z = np.maximum(z, fl + (close - fl) * S((a - 34000) / 7000))
    mid_r = 1330 + 200 * fbm(b / 6000 + 7, a / 6000, 3) - 3.5e-6 * (a - 58000) ** 2
    z = np.maximum(z, mid_r)
    # Ausangate: a long serrated ridge across the line of sight
    da, db = a - AUS_A, b - AUS_B
    # line of sight from the plaza: unit vector along (AUS_A, AUS_B)
    L = math.hypot(AUS_A, AUS_B)
    la, lb = AUS_A / L, AUS_B / L
    s_ = da * la + db * lb          # across the ridge (depth)
    t_ = -da * lb + db * la         # along the ridge
    # a broad glaciated dome with a few summits on it (never a single cone, never a row of equal teeth)
    crest = 2250 - 950 * (np.abs(t_ + 400) / 8000) ** 2 + 110 * fbm(t_ / 1800, 4.4, 2)
    for tp, hp, kp in ((-300, 2985, 0.42), (1700, 2790, 0.50), (-2900, 2660, 0.55), (4300, 2470, 0.38),
                       (-5200, 2380, 0.48), (3000, 2600, 0.70)):
        crest = np.maximum(crest, hp - kp * np.abs(t_ - tp))
    steep = np.where(s_ < 0, 0.55, 0.38) + 0.15 * (0.5 + 0.5 * vnoise(t_ / 1300, 1.7))
    aus = crest - steep * np.abs(s_) + 40 * fbm(t_ / 1400, s_ / 900, 2)
    z = np.maximum(z, aus)
    return z


# ------------------------------------------------------------------ colours (lit base tones, matte, light)
PAVE = (194, 188, 176)
PAVE_CORE = (198, 192, 180)
PLAZA_C = (224, 218, 206)
COURT_PAVE = (214, 208, 196)
LAWN = (124, 152, 84)
GARDEN = (112, 140, 80)
BED = (118, 146, 86)
TREE_C = ((74, 98, 56), (84, 106, 60), (70, 92, 58))
TERR_G = (136, 148, 92)
TERR_R = (160, 152, 132)
TAWNY = (182, 160, 120)
TAWNY2 = (150, 134, 104)
FAR_BROWN = (150, 132, 112)
SNOW = (246, 248, 252)
ROCK = (128, 122, 118)
FIELDS = ((150, 156, 98), (176, 164, 112), (132, 146, 88))
CORE_STONE = (190, 184, 172)
CORE_ROOF = (200, 194, 182)
WALLSTONE = (210, 204, 192)
ASHLAR = (198, 192, 180)
BRONZE = (156, 122, 86)
GOLD = (214, 178, 76)
OCHRE_LANE = (204, 160, 98)
TRACK = (150, 130, 104)
GRASS = (122, 150, 82)
WATER = (104, 126, 128)
TRAM = (236, 232, 220)
ROOF = (202, 197, 186)
SOLAR = (118, 128, 142)
TOWER_GREYS = ((188, 184, 176), (180, 178, 172), (194, 188, 180), (190, 178, 170), (184, 174, 168), (176, 174, 170))
PLASTERS = ((212, 182, 132), (204, 160, 124), (198, 150, 126))
BLOCK_TONES = ((196, 190, 178), (188, 184, 176), (204, 196, 182), (200, 172, 128), (192, 186, 176))
HALL_ROOF = (186, 182, 170)
SKY_TOP = (112, 152, 204)
HAZE = (212, 220, 228)

# v2 tones: native trees (aliso dark green, molle bright, q'olle grey-olive, queñua dark brown-olive); ichu straw;
# June terrace fields (green irrigated plots, harvested stubble, fallow); roof beds; life-layer cloth and animals
TREE_V2 = ((66, 90, 52), (80, 104, 58), (88, 110, 60), (86, 98, 70), (92, 102, 76), (60, 80, 50), (74, 82, 56))
TAWNY_V2 = (176, 158, 116)
TAWNY2_V2 = (146, 134, 102)
ICHU_GREY = (150, 146, 118)
SHRUB = (112, 118, 82)
OUTCROP = (142, 136, 126)
DIORITE = (168, 164, 156)
FIELD_V2 = ((124, 146, 84), (114, 138, 78), (172, 160, 110), (154, 140, 104), (140, 150, 92), (182, 168, 118),
            (132, 146, 88))
BEDS_V2 = ((118, 146, 86), (110, 140, 80), (126, 148, 90), (120, 140, 88))
PATH_C = (178, 170, 152)
CLOTH = ((150, 58, 50), (62, 70, 104), (196, 160, 86), (226, 220, 204), (98, 112, 74), (120, 66, 62), (70, 64, 60),
         (176, 98, 66))
MARKET_CLOTH = ((226, 218, 200), (214, 204, 182), (198, 186, 160), (222, 214, 196), (150, 74, 60), (84, 88, 112),
                (176, 140, 90), (220, 212, 192))
CAMELID = ((128, 96, 66), (214, 204, 186), (70, 58, 48), (160, 128, 92), (196, 182, 160))
TRIKE = ((150, 60, 48), (70, 110, 70), (190, 150, 80), (50, 60, 90), (220, 214, 200))
COACH = (226, 224, 216)
CAR_BODY = (224, 220, 210)
CAR_GLASS = (92, 96, 100)
HAIR = (44, 38, 34)
LEGS = (66, 62, 60)

# --v2 CITY LAYERS (22 Nov 2026, canon/inca/city_kit.md s.9 "City layers"): the fabric shows its ERA (plan, height band,
# stone or plaster, age), never noise. Each building keeps ONE tone; era shows in stone cut, plaster and age.
OLD_STONE = ((166, 160, 150), (160, 155, 147), (170, 163, 152), (164, 157, 146))   # L0 fitted andesite, oldest, darkest
#                       (never darker: blank dark stone came back as holes and weeds, r154c)
KT_PLASTER = ((206, 192, 166), (208, 186, 150), (198, 174, 152), (200, 192, 176))  # L1 clay plaster (buff, pale ochre,
#                                                     pale red clay, pale grey) over fieldstone; never white lime-wash
RAIL_STONE = ((168, 166, 160), (164, 160, 154), (172, 168, 160))   # L2 coursed rectangular ashlar (steel-tool cut), dark
MID_PLASTER = ((206, 176, 132), (198, 158, 126), (204, 188, 160), (192, 152, 130))  # L3 clay plaster over a stone floor
MID_STONE = ((186, 182, 174), (182, 178, 170), (190, 184, 174))
NEW_STONE = ((206, 202, 194), (202, 196, 190), (200, 198, 192), (206, 198, 190))   # L4 crisp pale andesite, grey-pink
BRONZE_OLD = (130, 112, 92)          # the flat matte bronze roof plates of the re-used rail-era halls


def core_top(tone):
    """v2 layers: a kancha's parapet and roof margin are its own wall material (old stone or clay plaster), so the era
    reads from above; v1 keeps the one pale roof tone"""
    if not V2:
        return CORE_ROOF
    return tuple(int(min(255, 0.55 * t * 1.08 + 0.45 * c)) for t, c in zip(tone, CORE_ROOF))


class NullScene:
    """swallows draws: a lot whose era replaces its v1 fabric still runs the v1 code here, so the rng stream (and every
    later lot, tower and height) stays the v1 layout"""
    gfa = 0.0

    def box(self, *a, **k):
        pass

    box_ab = tree = rock = quad = box


NULL = NullScene()


def tullumayu_b(a):
    """the left (north-east) edge of the puma body: the Tullumayu, which meets the Saphy at Pumaqchupan"""
    return float(np.interp(a, [-800.0, -200.0, 500.0, 950.0], [520.0, 450.0, 300.0, 100.0]))


def core_era(a, b):
    """L0 = the 1438-1532 puma body between the Saphy and the Tullumayu, with Kusipata across the Saphy (fitted stone);
    L1 = the rest of d1, the kancha town that grew 1533-1860 under the same two-storey cap (clay plaster on fieldstone)"""
    if -720.0 < a < 950.0 and b < tullumayu_b(a) and b > (-330.0 if a < 330.0 else -240.0):
        return "L0"
    return "L1"


def field_era(sm, q0, q1, rq, dname):
    """L2 rail = the 1860s-1900s ring at the station (first five rows of the grid, which the rail surveyors laid) and the
    lots fronting the avenue (the Qullasuyu road, straightened in the 1860s) and the rail in Rimaqpampa;
    L3 mid = 1920s-1970s court blocks (mostly rebuilt after the 1950 quake) with the first towers (1960s-1990s);
    L4 new = 2000s-2030s Wanchaq, Larapa and the down-valley districts"""
    if sm < 560.0:
        return "rail"
    if dname not in ("d6", "d8", "d9", "d11", "d12") and sm < 2400.0 and (
            abs(q0 - 24.0) < 1 or abs(q1 + 24.0) < 1 or abs(q0 - rq) < 1 or abs(q1 - rq) < 1):
        return "rail"
    if dname in ("d6", "d8", "d9", "d11", "d12"):
        return "new"
    return "mid"

SUN_AZ, SUN_EL = 321.0, 43.0


def sun_vec():
    a, e = math.radians(SUN_AZ), math.radians(SUN_EL)
    return np.array([math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e)])


# ------------------------------------------------------------------ scene
class Scene:
    """Triangles with an explicit outward normal, a base colour, a kind (0 solid, 1 terrain) and a closed flag
    (closed solids cast shadows with their sun-averted faces: second-depth shadow mapping)."""

    def __init__(self):
        self.boxes = []      # (cx, cy, ux, uy, l, w, z0, z1, c0, c1, c2, c3, ctop)
        self.octs = []       # (cx, cy, cz, r, rz, col)
        self.quads = []      # (p0, p1, p2, p3, col, closed)
        self.arrays_ = []    # (T, C, N, K, closed)
        self.gfa = 0.0

    def box(self, cx, cy, ux, uy, l, w, z0, z1, col, top=None, faces=None):
        if z1 - z0 < 0.05 or l < 0.05 or w < 0.05:
            return
        f = faces or {}
        self.boxes.append((cx, cy, ux, uy, l, w, z0, z1, *f.get(0, col), *f.get(1, col), *f.get(2, col),
                           *f.get(3, col), *(top or col)))

    def box_ab(self, a, b, ta, tb, l, w, z0, z1, col, top=None, faces=None):
        x, y = ab2xy(a, b)
        ux = ta * AX[0] + tb * BX[0]
        uy = ta * AX[1] + tb * BX[1]
        self.box(x, y, ux, uy, l, w, z0, z1, col, top, faces)

    def tree(self, x, y, z, r, rz=None, col=None):
        if V2:
            k = JR.uniform(0.82, 1.2)
            r2 = r * k
            rz2 = (rz or r * 0.9) * k * JR.uniform(0.85, 1.15)
            c = shade_col(col or JR.choice(TREE_V2), JR.uniform(0.94, 1.06))
            self.octs.append((x, y, z + (rz2 - (rz or r * 0.9)) * 0.6, r2, rz2, c, JR.uniform(0, 6.2832)))
            return
        self.octs.append((x, y, z, r, rz or r * 0.9, col or random.choice(TREE_C), 0.2))

    def rock(self, x, y, z, r, rz, col):
        self.octs.append((x, y, z, r, rz, col, JR.uniform(0, 6.2832)))

    def quad(self, p0, p1, p2, p3, col, closed=False):
        self.quads.append((p0, p1, p2, p3, col, closed))

    def build(self):
        Ts, Cs, Ns, Ks, Cl = [], [], [], [], []
        if self.boxes:
            B = np.array(self.boxes, float)
            cx, cy, ux, uy, l, w, z0, z1 = [B[:, i] for i in range(8)]
            vx, vy = -uy, ux
            cols = [B[:, 8 + 3 * k: 11 + 3 * k] for k in range(5)]
            hl, hw = l / 2, w / 2
            # corners in order: (+u,+v) (-u,+v) (-u,-v) (+u,-v)
            P = []
            for su, sv in ((1, 1), (-1, 1), (-1, -1), (1, -1)):
                P.append((cx + su * hl * ux + sv * hw * vx, cy + su * hl * uy + sv * hw * vy))
            nb = len(B)

            def V(i, z):
                return np.stack([P[i][0], P[i][1], z], axis=1)

            faces = [  # (corner i, corner j, normal, colour index)
                (3, 0, (ux, uy), 0), (0, 1, (vx, vy), 1), (1, 2, (-ux, -uy), 2), (2, 3, (-vx, -vy), 3)]
            for i, j, (nx, ny), ci in faces:
                a0, a1, a2, a3 = V(i, z0), V(j, z0), V(j, z1), V(i, z1)
                nrm = np.stack([nx, ny, np.zeros(nb)], axis=1)
                Ts += [np.stack([a0, a1, a2], 1), np.stack([a0, a2, a3], 1)]
                Cs += [cols[ci], cols[ci]]
                Ns += [nrm, nrm]
            t0, t1, t2, t3 = V(0, z1), V(1, z1), V(2, z1), V(3, z1)
            up = np.tile([0.0, 0.0, 1.0], (nb, 1))
            Ts += [np.stack([t0, t1, t2], 1), np.stack([t0, t2, t3], 1)]
            Cs += [cols[4], cols[4]]
            Ns += [up, up]
            k = sum(len(t) for t in Ts[-10:])
            Ks.append(np.zeros(k, np.int8))
            Cl.append(np.ones(k, bool))
        if self.octs:
            O = np.array([o[:5] for o in self.octs], float)
            OC = np.array([o[5] for o in self.octs], float)
            ROT = np.array([o[6] for o in self.octs], float)
            cx, cy, cz, r, rz = [O[:, i] for i in range(5)]
            c = np.stack([cx, cy, cz], 1)
            top = np.stack([cx, cy, cz + rz], 1)
            bot = np.stack([cx, cy, cz - rz * 0.8], 1)
            up = [np.stack([cx + 0.95 * r * np.cos(t + ROT), cy + 0.95 * r * np.sin(t + ROT), cz + 0.35 * rz], 1)
                  for t in (2 * np.pi * k / 5 for k in range(5))]
            lo = [np.stack([cx + 0.9 * r * np.cos(t + ROT), cy + 0.9 * r * np.sin(t + ROT), cz - 0.35 * rz], 1)
                  for t in (np.pi / 5 + 2 * np.pi * k / 5 for k in range(5))]
            tris = []
            for k in range(5):
                k1 = (k + 1) % 5
                tris += [(up[k], up[k1], top), (lo[k], lo[k1], bot), (up[k], lo[k], up[k1]), (lo[k], lo[k1], up[k1])]
            cnt = 0
            for (p, q, apex) in tris:
                T = np.stack([p, q, apex], 1)
                nrm = np.cross(q - p, apex - p)
                cen = (p + q + apex) / 3 - c
                sgn = np.sign(np.einsum("ij,ij->i", nrm, cen))[:, None]
                nrm = nrm * sgn
                nrm /= np.maximum(np.linalg.norm(nrm, axis=1, keepdims=True), 1e-12)
                Ts.append(T)
                Cs.append(OC)
                Ns.append(nrm)
                cnt += len(T)
            Ks.append(np.zeros(cnt, np.int8))
            Cl.append(np.ones(cnt, bool))
        if self.quads:
            Q = np.array([[q[0], q[1], q[2], q[3]] for q in self.quads], float)
            QC = np.array([q[4] for q in self.quads], float)
            QL = np.array([q[5] for q in self.quads], bool)
            nrm = np.cross(Q[:, 1] - Q[:, 0], Q[:, 2] - Q[:, 0])
            nrm /= np.maximum(np.linalg.norm(nrm, axis=1, keepdims=True), 1e-12)
            Ts += [Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]]
            Cs += [QC, QC]
            Ns += [nrm, nrm]
            Ks.append(np.zeros(2 * len(Q), np.int8))
            Cl.append(np.concatenate([QL, QL]))
        for T, C, N, K, cl in self.arrays_:
            Ts.append(T)
            Cs.append(C)
            Ns.append(N)
            Ks.append(K)
            Cl.append(cl)
        T = np.concatenate(Ts).astype(np.float64)
        C = np.concatenate(Cs).astype(np.float32)
        N = np.concatenate(Ns).astype(np.float32)
        K = np.concatenate(Ks)
        CL = np.concatenate(Cl)
        return T, C, N, K, CL


# ------------------------------------------------------------------ geometry helpers
def tz(a, b):
    return float(zf(np.array([a]), np.array([b]))[0])


def local_axis(a):
    s = float(b_c_slope(np.array([a]))[0])
    L = math.hypot(1.0, s)
    return 1.0 / L, s / L


def overlay_ab(S_, a0, a1, b0, b1, col, dz=0.3, step=40.0, follow=True):
    """a flat ground overlay in the a/b frame, tiled to follow the terrain"""
    na = max(1, int(math.ceil((a1 - a0) / step)))
    nb = max(1, int(math.ceil((b1 - b0) / step)))
    A = np.linspace(a0, a1, na + 1)
    Bv = np.linspace(b0, b1, nb + 1)
    AA, BB = np.meshgrid(A, Bv, indexing="ij")
    ZZ = zf(AA, BB) + dz
    for i in range(na):
        for j in range(nb):
            pts = []
            for (ii, jj) in ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)):
                x, y = ab2xy(AA[ii, jj], BB[ii, jj])
                pts.append((x, y, ZZ[ii, jj]))
            S_.quad(pts[0], pts[1], pts[2], pts[3], col)


def strip_g(S_, s0, s1, q0, q1, col, dz=0.3, step=80.0):
    """a ground strip along the field grid between q0..q1 from s0 to s1 (dead straight), tiled to follow the terrain"""
    Sv = np.arange(s0, s1 + step, step)
    Sv[-1] = s1
    for k in range(len(Sv) - 1):
        pts = []
        for (sv, qv) in ((Sv[k], q0), (Sv[k + 1], q0), (Sv[k + 1], q1), (Sv[k], q1)):
            a, b = grid2ab(sv, qv)
            x, y = ab2xy(a, b)
            pts.append((x, y, tz(a, b) + dz))
        S_.quad(pts[0], pts[1], pts[2], pts[3], col)


def gbox(S_, sv, qv, l, w, z0, z1, col, top=None, faces=None, rot=0.0):
    """a box in the field grid frame (l along s, w along q)"""
    a, b = grid2ab(sv, qv)
    ta, tb = GG
    if rot:
        c, s_ = math.cos(rot), math.sin(rot)
        ta, tb = ta * c - tb * s_, tb * c + ta * s_
    S_.box_ab(a, b, ta, tb, l, w, z0, z1, col, top, faces)


def wall_points(k):
    pts = []
    b = WALL_B0
    i = 0
    while b <= WALL_B1 + 1e-6:
        pts.append((WALL_A[k] - (12.0 if i % 2 == 1 else 0.0), b))
        b += 12.0
        i += 1
    return pts


def add_saqsaywaman(S_, rng):
    for k in range(3):
        zb, zt = WALL_Z[k]
        pts = wall_points(k)
        # terrace top behind wall k (to the next wall's line, or to a = -700 for the top wall)
        for i in range(len(pts) - 1):
            (a0, b0), (a1, b1) = pts[i], pts[i + 1]
            if k < 2:
                (c0, d0), (c1, d1) = wall_points(k + 1)[i], wall_points(k + 1)[i + 1]
            else:
                (c0, d0), (c1, d1) = (-700.0, b0), (-700.0, b1)
            P = [ab2xy(a0, b0), ab2xy(a1, b1), ab2xy(c1, d1), ab2xy(c0, d0)]
            S_.quad(*[(p[0], p[1], zt) for p in P], col=shade_col(LAWN, 1.0 + 0.03 * rng.uniform(-1, 1)))
        # the wall face: a continuous zigzag, level top, giant pale boulders as tone patches (no joint lines)
        for i in range(len(pts) - 1):
            (a0, b0), (a1, b1) = pts[i], pts[i + 1]
            x0, y0 = ab2xy(a0, b0)
            x1, y1 = ab2xy(a1, b1)
            h = zt - zb
            nparts = rng.choice((2, 3, 3))
            cuts = sorted(rng.uniform(0.18, 0.82) for _ in range(nparts - 1))
            tb = [0.0] + cuts + [1.0]
            tt = [0.0] + [min(0.95, max(0.05, c + rng.uniform(-0.12, 0.12))) for c in cuts] + [1.0]
            for q in range(nparts):
                lo = (x0 + (x1 - x0) * tb[q], y0 + (y1 - y0) * tb[q])
                lo2 = (x0 + (x1 - x0) * tb[q + 1], y0 + (y1 - y0) * tb[q + 1])
                hi2 = (x0 + (x1 - x0) * tt[q + 1], y0 + (y1 - y0) * tt[q + 1])
                hi = (x0 + (x1 - x0) * tt[q], y0 + (y1 - y0) * tt[q])
                col = shade_col(WALLSTONE, 1.0 + rng.uniform(-0.06, 0.05))
                if rng.random() < 0.35:   # one horizontal split: a lower and an upper boulder
                    zm = zb + h * rng.uniform(0.35, 0.6)
                    f = (zm - zb) / h
                    m1 = (lo[0] + (hi[0] - lo[0]) * f, lo[1] + (hi[1] - lo[1]) * f)
                    m2 = (lo2[0] + (hi2[0] - lo2[0]) * f, lo2[1] + (hi2[1] - lo2[1]) * f)
                    S_.quad((*lo, zb - 1.5), (*lo2, zb - 1.5), (*m2, zm), (*m1, zm), col, closed=False)
                    S_.quad((*m1, zm), (*m2, zm), (*hi2, zt), (*hi, zt),
                            shade_col(WALLSTONE, 1.0 + rng.uniform(-0.06, 0.05)), closed=False)
                else:
                    S_.quad((*lo, zb - 1.5), (*lo2, zb - 1.5), (*hi2, zt), (*hi, zt), col, closed=False)
            # a dark-enough thin coping line is NOT drawn (no ink); the level top is the terrace edge itself
        # end faces of the terrace at both wall ends
        for bb in (WALL_B0, WALL_B1):
            ak0 = WALL_A[k]
            ak1 = WALL_A[k + 1] if k < 2 else -700.0
            p0 = ab2xy(ak0, bb)
            p1 = ab2xy(ak1, bb)
            S_.quad((*p0, zb - 4), (*p1, zb - 4), (*p1, zt), (*p0, zt), WALLSTONE)
    # the open lawn in front: trees only round its edges, nothing built on the hill
    for _ in range(900):
        a = rng.uniform(-1400, -150)
        b = rng.uniform(150, 1300)
        if -830 < a < -690 and WALL_B0 - 30 < b < WALL_B1 + 30:
            continue
        if a < -812 and WALL_B0 - 120 < b < WALL_B1 + 160:
            continue          # the lawn stays open
        z = tz(a, b)
        if z - float(floor_z(np.array([a]))[0]) < 6:
            continue
        grove = float(fbm(a / 230 + 6, b / 230 - 3, 2)) if V2 else 1.0
        keep = grove > -0.3 or JR.random() < 0.2
        for _k in range(rng.randint(1, 4)):
            aa, bbb = a + rng.gauss(0, 9), b + rng.gauss(0, 9)
            x, y = ab2xy(aa, bbb)
            r = rng.uniform(3.0, 5.0)
            if keep:
                S_.tree(x, y, tz(aa, bbb) + r * 0.9, r)
        if V2 and keep and grove > 0.1:
            for _k in range(JR.randint(2, 5)):        # groves thicken in the hollows
                aa, bbb = a + JR.gauss(0, 14), b + JR.gauss(0, 14)
                x, y = ab2xy(aa, bbb)
                r = JR.uniform(2.6, 5.4)
                S_.tree(x, y, tz(aa, bbb) + r * 0.9, r)
    if V2:
        # grey diorite outcrops on the knob (the polished rock behind the walls): clusters of low rounded boulders,
        # matching the outcrop tone patches in terrain_colour_v2
        for _ in range(500):
            a = JR.uniform(-690, -120)
            b = JR.uniform(260, 1300)
            if hill_mask(a, b) < 0.4 or float(fbm(a / 70 + 4, b / 70 + 2, 2)) < 0.52:
                continue
            for _k in range(JR.randint(1, 3)):
                aa, bbb = a + JR.gauss(0, 5), b + JR.gauss(0, 5)
                x, y = ab2xy(aa, bbb)
                r = JR.uniform(2.2, 4.5)
                S_.rock(x, y, tz(aa, bbb) - r * 0.05, r, r * JR.uniform(0.32, 0.48),
                        shade_col((150, 146, 140), JR.uniform(0.94, 1.04)))


def shade_col(c, k):
    return tuple(max(0, min(255, int(round(v * k)))) for v in c)


# ------------------------------------------------------------------ v2 helpers: roofs and life-layer marks
def roof_bed(S_, cx, cy, ux, uy, l, w, z, furniture=True):
    """v2 roof: trimmed planted beds inside a clean pale margin in one of a few kept-up layouts (one bed, two beds
    with a paved path between, a bed and a paved terrace under a bronze shade plate, planters on a paved roof), with
    sparse roof furniture (a short line of laundry)"""
    vx, vy = -uy, ux
    m = JR.uniform(1.4, 3.0)
    L, Wd = l - 2 * m, w - 2 * m
    if L < 3 or Wd < 3:
        return
    bed = shade_col(JR.choice(BEDS_V2), JR.uniform(0.95, 1.05))
    along_u = L >= Wd
    Lm, Wm = (L, Wd) if along_u else (Wd, L)
    mode = JR.random()
    beds = []          # (offset along the long axis, length) of beds covering the full short width
    if mode < 0.42:
        beds = [(0.0, Lm)]
    elif mode < 0.68 and Lm > 10:
        p = JR.uniform(1.2, 2.2)
        s = JR.uniform(-Lm / 5, Lm / 5)
        beds = [((-Lm / 2 + s - p / 2) / 2, s - p / 2 + Lm / 2), ((s + p / 2 + Lm / 2) / 2, Lm / 2 - s - p / 2)]
    elif mode < 0.86 and Lm > 12:
        f = JR.uniform(0.5, 0.72)
        sg = JR.choice((-1, 1))
        beds = [(sg * (Lm / 2 - f * Lm / 2), f * Lm)]
        # a flat matte bronze shade plate on two posts over the paved end
        po = -sg * (Lm / 2 - (1 - f) * Lm / 2)
        pl, pw = min(5.0, (1 - f) * Lm - 1.0), min(3.5, Wm - 1.0)
        if pl > 1.5:
            ox_, oy_ = (ux * po, uy * po) if along_u else (vx * po, vy * po)
            S_.box(cx + ox_, cy + oy_, ux, uy, pl if along_u else pw, pw if along_u else pl, z + 2.3, z + 2.45, BRONZE)
            for sp in (-1, 1):       # its two slim posts
                o2 = sp * (pl / 2 - 0.3)
                px_, py_ = (ux * o2, uy * o2) if along_u else (vx * o2, vy * o2)
                S_.box(cx + ox_ + px_, cy + oy_ + py_, ux, uy, 0.25, 0.25, z, z + 2.3, ASHLAR)
    else:
        n = JR.randint(2, 5)
        for k in range(n):
            o = -Lm / 2 + (k + 0.5) * Lm / n + JR.uniform(-0.3, 0.3) * Lm / n
            pl_, pw_ = JR.uniform(1.0, 2.4), min(JR.uniform(1.6, 4.0), Wm - 1)
            ow = JR.uniform(-(Wm - 1 - pw_) / 2, (Wm - 1 - pw_) / 2) if Wm - 1 > pw_ else 0.0
            ox_, oy_ = (ux * o + vx * ow, uy * o + vy * ow) if along_u else (vx * o + ux * ow, vy * o + uy * ow)
            S_.box(cx + ox_, cy + oy_, ux, uy, pl_ if along_u else pw_, pw_ if along_u else pl_, z, z + 0.6, bed)
    for (o, ln) in beds:
        if ln < 1.0:
            continue
        ox_, oy_ = (ux * o, uy * o) if along_u else (vx * o, vy * o)
        S_.box(cx + ox_, cy + oy_, ux, uy, ln if along_u else Wm, Wm if along_u else ln, z, z + 0.5, bed)
    if furniture and JR.random() < 0.10:
        laundry(S_, cx + vx * (Wd / 2 - 0.6), cy + vy * (Wd / 2 - 0.6), ux, uy, min(L * 0.6, 8.0), z)


def laundry(S_, x, y, tx, ty, span, z):
    """a short line of hanging cloth: small matte quads in plain cloth tones"""
    n = max(2, int(span / 1.3))
    for k in range(n):
        if JR.random() < 0.25:
            continue
        o = -span / 2 + (k + 0.5) * span / n
        hw = JR.uniform(0.3, 0.55)
        hh = JR.uniform(0.6, 1.1)
        px, py = x + tx * o, y + ty * o
        col = JR.choice(CLOTH)
        S_.quad((px - tx * hw, py - ty * hw, z + 1.8 - hh), (px + tx * hw, py + ty * hw, z + 1.8 - hh),
                (px + tx * hw, py + ty * hw, z + 1.8), (px - tx * hw, py - ty * hw, z + 1.8), col)


def person(S_, x, y, z, fine=False):
    """a person as a plain matte mark: a speck far away, a three-block figure when the camera is close"""
    c = JR.choice(CLOTH)
    if not fine:
        S_.box(x, y, 1.0, 0.0, 0.55, 0.5, z, z + 1.7, c)
        return
    th = JR.uniform(0, 6.2832)
    ux, uy = math.cos(th), math.sin(th)
    S_.box(x, y, ux, uy, 0.34, 0.28, z, z + 0.82, LEGS if JR.random() < 0.7 else c)
    S_.box(x, y, ux, uy, 0.5, 0.32, z + 0.82, z + 1.45, c)
    S_.box(x, y, ux, uy, 0.24, 0.24, z + 1.45, z + 1.7, HAIR)


def crowd(S_, a, b, n, spread, fine=False, zfun=None):
    """n people round (a, b) in a few uneven knots (never a grid)"""
    knots = [(a + JR.gauss(0, spread), b + JR.gauss(0, spread), JR.uniform(1.5, 6.0)) for _ in range(max(1, n // 6))]
    for _ in range(n):
        ka, kb, ks = JR.choice(knots)
        pa, pb = ka + JR.gauss(0, ks), kb + JR.gauss(0, ks)
        x, y = ab2xy(pa, pb)
        person(S_, x, y, (zfun or tz)(pa, pb), fine)


# ------------------------------------------------------------------ the puma core
def core_excluded(a, b):
    if PLAZA[0] - 8 < a < PLAZA[1] + 8 and PLAZA[2] - 8 < b < PLAZA[3] + 8:
        return True
    if KUSI[0] - 8 < a < KUSI[1] + 8 and KUSI[2] - 8 < b < KUSI[3] + 8:
        return True
    if QORI_A - 128 < a < QORI_A + 108 and QORI_B - 150 < b < QORI_B + 85:
        return True
    sv, qv = ab2grid(a, b)
    if sv > -130 and abs(qv) < 62:
        return True          # the tram forecourt and the avenue
    if sv > -60 and abs(qv - Q_CHAN) < 20:
        return True
    if dist_poly(a, b, SAPHY) < 9:
        return True
    return False


CORE_TONES = ((190, 184, 172), (184, 180, 172), (196, 188, 174), (188, 180, 170), (180, 176, 168), (194, 186, 176))


def add_kancha(S_, rng, ca, cb, l_, w_, z0, zbase, tone, test=None, base=None):
    """one kancha: ranges 9-11 deep round an open court (sometimes open on one side to a garden), two storeys;
    base = (colour, height): v2 layers, an older fitted-stone course kept under the clay plaster (L1)"""
    dep = rng.choice((9.0, 10.0, 11.0))
    tl_, tw_ = test or (l_, w_)          # v2: decide on the v1 size so the rng stream is the v1 stream
    if tl_ < 2 * dep + 8 or tw_ < 2 * dep + 8:
        h = rng.choice((6.6, 7.4))
        S_.box_ab(ca, cb, 1, 0, l_, w_, z0, zbase + h, tone, top=core_top(tone))
        S_.box_ab(ca, cb, 1, 0, l_ - 3, w_ - 3, zbase + h, zbase + h + 0.5, BED)
        S_.gfa += l_ * w_ * 2
        return
    sides = [(0, (w_ - dep) / 2, l_, dep), (0, -(w_ - dep) / 2, l_, dep),
             ((l_ - dep) / 2, 0, dep, w_ - 2 * dep), (-(l_ - dep) / 2, 0, dep, w_ - 2 * dep)]
    if rng.random() < 0.18:
        sides.pop(rng.randrange(4))          # a U: one side open to a garden
    roofmode = rng.random()
    for (oa, ob, ll, ww) in sides:
        hh = rng.choice((6.6, 7.0, 7.4, 8.0))
        if base is not None:
            S_.box_ab(ca + oa, cb + ob, 1, 0, ll, ww, z0, zbase + base[1], base[0])
            S_.box_ab(ca + oa, cb + ob, 1, 0, ll, ww, zbase + base[1], zbase + hh, tone, top=core_top(tone))
        else:
            S_.box_ab(ca + oa, cb + ob, 1, 0, ll, ww, z0, zbase + hh, tone, top=core_top(tone))
        if ll > 10 and ww > 7 and V2:
            if roofmode < 0.80:
                xx, yy = ab2xy(ca + oa, cb + ob)
                roof_bed(S_, xx, yy, *xy_dir(1, 0), ll, ww, zbase + hh)
        elif ll > 10 and ww > 7:
            if roofmode < 0.55:
                S_.box_ab(ca + oa, cb + ob, 1, 0, ll - 3.0, ww - 3.0, zbase + hh, zbase + hh + 0.5, BED)
            elif roofmode < 0.80:
                S_.box_ab(ca + oa, cb + ob, 1, 0, ll * 0.5, ww - 4.0, zbase + hh, zbase + hh + 0.5, BED)
        S_.gfa += ll * ww * 2
    ci = [(ca - l_ / 2 + dep, cb - w_ / 2 + dep), (ca + l_ / 2 - dep, cb - w_ / 2 + dep),
          (ca + l_ / 2 - dep, cb + w_ / 2 - dep), (ca - l_ / 2 + dep, cb + w_ / 2 - dep)]
    ccol = COURT_PAVE if rng.random() < 0.65 else GARDEN
    if V2:
        ccol = shade_col(ccol, JR.uniform(0.96, 1.04))
    S_.quad(*[(*ab2xy(qa, qb), zbase + 0.15) for (qa, qb) in ci], col=ccol)
    for _k in range(rng.choice((0, 1, 1, 2))):
        x, y = ab2xy(ca + rng.uniform(-l_ / 5, l_ / 5), cb + rng.uniform(-w_ / 5, w_ / 5))
        r = rng.uniform(3.0, 4.2)
        S_.tree(x, y, zbase + r, r)


def add_core(S_, rng, cam_xy):
    a = -1300.0
    while a < A_CORE_END - 30:
        pa = rng.choice((62.0, 70.0, 78.0, 88.0, 96.0))
        lane_a = 10.0 if rng.random() < 0.3 else 6.0
        b = -2000.0 + rng.uniform(0, 30)
        while b < 1100:
            pb = rng.choice((54.0, 66.0, 80.0, 96.0, 110.0))
            lane_b = 10.0 if rng.random() < 0.25 else 6.0
            la, lb = pa - lane_a, pb - lane_b
            am, bm = a + la / 2, b + lb / 2
            corners = [(a, b), (a + la, b), (a + la, b + lb), (a, b + lb)]
            zs = [tz(ca, cb) for ca, cb in corners]
            fls = [float(floor_z(np.array([ca]))[0]) for ca, cb in corners]
            on_floor = all(z - f < 2.5 for z, f in zip(zs, fls))
            if on_floor and a + la < A_CORE_END and not any(core_excluded(ca, cb) for ca, cb in corners + [(am, bm)]):
                z0 = min(zs) - 0.6
                zbase = sum(zs) / 4
                tone = shade_col(rng.choice(CORE_TONES), 1.0 + rng.uniform(-0.03, 0.03))
                la0c, lb0c = la, lb
                base = None
                if V2:      # lane widths vary by a metre or two: blocks shrink up to 3 % and sit off centre
                    ja, jb = la * JR.uniform(0, 0.03), lb * JR.uniform(0, 0.03)
                    am += JR.uniform(-ja / 2, ja / 2)
                    bm += JR.uniform(-jb / 2, jb / 2)
                    la -= ja
                    lb -= jb
                    # city layers: L0 the puma body keeps narrow walk-only lanes (4-5 m) and the darkest fitted stone;
                    # L1 the kancha town round it has 8 m lanes, clay plaster over a fitted-stone base course
                    if core_era(am, bm) == "L0":
                        la += ja + 1.5
                        lb += jb + 1.5
                        tone = shade_col(JR.choice(OLD_STONE), JR.uniform(0.98, 1.02))
                    else:
                        la -= 2.0
                        lb -= 2.0
                        tone = shade_col(JR.choice(KT_PLASTER), JR.uniform(0.98, 1.02))
                        base = (shade_col(JR.choice(OLD_STONE), JR.uniform(0.97, 1.02)), JR.uniform(1.4, 2.2))
                kind = rng.random()
                if kind < 0.10 and la0c > 40:
                    # a long kallanka hall with a planted roof
                    h = rng.choice((7.4, 8.0))
                    if base is not None:
                        S_.box_ab(am, bm, 1, 0, la, min(lb, 26.0), z0, zbase + base[1], base[0])
                        S_.box_ab(am, bm, 1, 0, la, min(lb, 26.0), zbase + base[1], zbase + h, tone, top=core_top(tone))
                    else:
                        S_.box_ab(am, bm, 1, 0, la, min(lb, 26.0), z0, zbase + h, tone, top=core_top(tone))
                    S_.box_ab(am, bm, 1, 0, la - 4, min(lb, 26.0) - 4, zbase + h, zbase + h + 0.5, BED)
                    S_.gfa += la * min(lb, 26.0) * 2
                else:
                    parts = []
                    if la0c > 80 and kind < 0.45:
                        parts.append((a + la / 4, bm, la / 2 - 1, lb, (la0c / 2 - 1, lb0c)))
                        parts.append((a + 3 * la / 4, bm, la / 2 - 1, lb, (la0c / 2 - 1, lb0c)))
                    elif lb0c > 90 and kind < 0.65:
                        parts.append((am, b + lb / 4, la, lb / 2 - 1, (la0c, lb0c / 2 - 1)))
                        parts.append((am, b + 3 * lb / 4, la, lb / 2 - 1, (la0c, lb0c / 2 - 1)))
                    else:
                        parts.append((am, bm, la, lb, (la0c, lb0c)))
                    for (ca, cb, l_, w_, t0_) in parts:
                        add_kancha(S_, rng, ca, cb, l_, w_, z0, zbase, tone, test=t0_, base=base)
            b += pb
        a += pa
    # paving under the core lanes is the terrain floor colour (PAVE); plazas and the Saphy channel
    overlay_ab(S_, PLAZA[0], PLAZA[1], PLAZA[2], PLAZA[3], PLAZA_C, dz=0.25, step=20)
    overlay_ab(S_, KUSI[0], KUSI[1], KUSI[2], KUSI[3], PLAZA_C, dz=0.25, step=20)
    for (a0, b0), (a1, b1) in zip(SAPHY[:-1], SAPHY[1:]):
        L = math.hypot(a1 - a0, b1 - b0)
        ta, tb = (a1 - a0) / L, (b1 - b0) / L
        n_ = max(1, int(L // 30))
        for k in range(n_):
            pa0, pb0 = a0 + (a1 - a0) * k / n_, b0 + (b1 - b0) * k / n_
            pa1, pb1 = a0 + (a1 - a0) * (k + 1) / n_, b0 + (b1 - b0) * (k + 1) / n_
            pts = [(pa0 - tb * 2.6, pb0 + ta * 2.6), (pa1 - tb * 2.6, pb1 + ta * 2.6), (pa1 + tb * 2.6, pb1 - ta * 2.6),
                   (pa0 + tb * 2.6, pb0 - ta * 2.6)]
            S_.quad(*[(*ab2xy(qa, qb), tz(qa, qb) + 0.35) for qa, qb in pts], col=WATER)
    # the ushnu: a knee-high square dais of two low steps
    z0 = tz(0, 0)
    S_.box_ab(0, 0, 1, 0, 14, 14, z0, z0 + 0.5, WALLSTONE)
    S_.box_ab(0, 0, 1, 0, 8, 8, z0 + 0.5, z0 + 0.9, WALLSTONE)
    # Kasana hall on the plaza's near side, Hatunkancha beyond its far side (core halls, planted roofs)
    z = tz(-134.0, 35.0)
    S_.box_ab(-134.0, 35.0, 1, 0, 24.0, 110.0, z - 1.0, z + 9.5, ASHLAR, top=CORE_ROOF)
    S_.box_ab(-134.0, 35.0, 1, 0, 18.0, 52.0, z + 9.5, z + 10.0, BED)
    z = tz(215.0, 10.0)
    add_kancha(S_, rng, 215.0, 10.0, 100.0, 90.0, z - 1.5, z, ASHLAR)


def wall_ab(S_, a0, b0, a1, b1, t, h, col, seg=20.0, top_col=None):
    """a wall that follows the ground in level-topped segments"""
    L = math.hypot(a1 - a0, b1 - b0)
    n_ = max(1, int(math.ceil(L / seg)))
    ta, tb = (a1 - a0) / L, (b1 - b0) / L
    for k in range(n_):
        ma = a0 + (a1 - a0) * (k + 0.5) / n_
        mb = b0 + (b1 - b0) * (k + 0.5) / n_
        ea = [a0 + (a1 - a0) * k / n_, a0 + (a1 - a0) * (k + 1) / n_]
        eb = [b0 + (b1 - b0) * k / n_, b0 + (b1 - b0) * (k + 1) / n_]
        zs = [tz(ea[0], eb[0]), tz(ea[1], eb[1])]
        S_.box_ab(ma, mb, ta, tb, L / n_ + 0.05, t, min(zs) - 1.0, max(zs) + h, col, top=top_col)


def add_qorikancha(S_):
    """ONE closed outer wall, four separate halls round ONE open court, ONE short curved bow on the near (west) side
    with the ONE gold band; every hall and wall segment stands on its own ground (the floor falls 8 % toward
    Pumaqchupan here)"""
    ca, cb = QORI_A, QORI_B
    ea0, ea1, eb0, eb1 = ca - 100, ca + 100, cb - 75, cb + 75
    overlay_ab(S_, ea0, ea1, eb0, eb1, COURT_PAVE, dz=0.25, step=25)
    court = 36.0
    d, hh = 20.0, 9.0
    hl = 2 * court - 16.0
    for (oa, ob, l_, w_) in ((0, court + d / 2, hl, d), (0, -court - d / 2, hl, d),
                             (court + d / 2, 0, d, hl), (-court - d / 2, 0, d, hl)):
        zs = [tz(ca + oa + sa * l_ / 2, cb + ob + sb * w_ / 2) for sa in (-1, 1) for sb in (-1, 1)]
        S_.box_ab(ca + oa, cb + ob, 1, 0, l_, w_, min(zs) - 1, sum(zs) / 4 + hh, ASHLAR, top=BRONZE)
    for sa in (1, -1):
        for sb in (1, -1):
            a_, b_ = ca + sa * (court + d - 0.9), cb + sb * (court + d / 2)
            wall_ab(S_, a_, b_ - d / 2, a_, b_ + d / 2, 1.8, 4.0, ASHLAR)
            a_, b_ = ca + sa * (court + d / 2), cb + sb * (court + d - 0.9)
            wall_ab(S_, a_ - d / 2, b_, a_ + d / 2, b_, 1.8, 4.0, ASHLAR)
    overlay_ab(S_, ca - court, ca + court, cb - court, cb + court, PLAZA_C, dz=0.35, step=24)
    t = 1.8
    wall_ab(S_, ea0, eb1 - t / 2, ea1, eb1 - t / 2, t, 7.0, ASHLAR)
    wall_ab(S_, ea0, eb0 + t / 2, ea1, eb0 + t / 2, t, 7.0, ASHLAR)
    wall_ab(S_, ea1 - t / 2, eb0, ea1 - t / 2, eb1, t, 7.0, ASHLAR)
    R = 34.0
    wall_ab(S_, ea0 + t / 2, eb0, ea0 + t / 2, cb - R, t, 7.0, ASHLAR)
    wall_ab(S_, ea0 + t / 2, cb + R, ea0 + t / 2, eb1, t, 7.0, ASHLAR)
    nseg = 24
    out = 22.0
    for i in range(nseg):
        th0, th1 = np.pi * i / nseg, np.pi * (i + 1) / nseg
        p0 = (ea0 - out * math.sin(th0), cb - R * math.cos(th0))
        p1 = (ea0 - out * math.sin(th1), cb - R * math.cos(th1))
        q0 = (p0[0] + t * math.sin(th0), p0[1])
        q1 = (p1[0] + t * math.sin(th1), p1[1])
        zg = min(tz(*p0), tz(*p1))
        zt = max(tz(*p0), tz(*p1)) + 7.0
        X0, X1, Y0, Y1 = ab2xy(*p0), ab2xy(*p1), ab2xy(*q0), ab2xy(*q1)
        S_.quad((*X0, zg - 1), (*X1, zg - 1), (*X1, zt - 0.8), (*X0, zt - 0.8), ASHLAR)
        S_.quad((*X0, zt - 0.8), (*X1, zt - 0.8), (*X1, zt), (*X0, zt), GOLD)
        S_.quad((*X0, zt), (*X1, zt), (*Y1, zt), (*Y0, zt), ASHLAR)
        S_.quad((*Y1, zg - 1), (*Y0, zg - 1), (*Y0, zt), (*Y1, zt), ASHLAR)
    # the court inside the bow is paved
    overlay_ab(S_, ea0 - out, ea0, cb - R, cb + R, COURT_PAVE, dz=0.3, step=12)
    # the maize garden between the compound and the Saphy (south-west): flat planted beds, low stone edges
    for k in range(4):
        b0 = eb0 - 6 - 16 * (k + 1)
        overlay_ab(S_, ea0 + 10, ea1 - 10, b0, b0 + 14, (124, 150, 82) if k % 2 == 0 else (138, 156, 88), dz=0.3, step=25)


def add_avenue(S_, rng, s_far=S_END):
    strip_g(S_, -110, s_far, -24, 24, PAVE, dz=0.22)
    strip_g(S_, 0, s_far, -14, 14, OCHRE_LANE, dz=0.30)
    for sg in (-1, 1):
        strip_g(S_, 5, s_far, sg * 6.5 - 1.25, sg * 6.5 + 1.25, TRACK, dz=0.36)
    strip_g(S_, 80, s_far, -2.6, 2.6, GRASS, dz=0.36)
    # crossover beyond the platform: one diagonal track band from one pair to the other
    zc = tz(*grid2ab(130.0, 0.0))
    gbox(S_, 130.0, 0.0, 61.0, 2.2, zc + 0.30, zc + 0.39, TRACK, rot=math.atan2(13.0, 60.0))
    # the stop: ONE island platform between the pairs, ALONG the rails; flat bronze roof on slim square posts
    z = tz(*grid2ab(40.0, 0.0))
    gbox(S_, 40.0, 0.0, 60.0, 5.0, z - 0.5, z + 0.35, WALLSTONE)
    for k in range(7):
        gbox(S_, 13.0 + k * 9, 0.0, 0.6, 0.6, z + 0.35, z + 4.8, ASHLAR)
    gbox(S_, 40.0, 0.0, 60.0, 6.0, z + 4.8, z + 5.15, BRONZE)
    # the paved forecourt with trees between the stop and the core
    for k in range(12):
        sv, qv = rng.uniform(-105, -10), rng.uniform(-50, 50)
        if abs(qv) < 12:
            continue
        a, b = grid2ab(sv, qv)
        x, y = ab2xy(a, b)
        S_.tree(x, y, tz(a, b) + 4, 4.0)
    # tree rows
    sv = 80.0
    while sv < min(s_far, 15000):
        for sg in (-1, 1):
            a, b = grid2ab(sv, sg * 19.0)
            x, y = ab2xy(a, b)
            S_.tree(x, y, tz(a, b) + 4.6, 4.2)
        sv += 13 if sv < 3000 else 19
    # trams: one waiting at the platform, others on the line, each centred on its own pair
    for (sv, sg) in ((28.0, -1), (800, 1), (2000, -1), (3400, 1), (5000, -1), (6900, 1)):
        z = tz(*grid2ab(sv, sg * 6.5))
        gbox(S_, sv, sg * 6.5, 30.0, 2.6, z + 0.35, z + 3.6, TRAM)
    if V2:
        for (sv, sg) in ((1350.0, -1), (4300.0, 1), (8800.0, -1), (11200.0, 1)):
            z = tz(*grid2ab(sv, sg * 6.5))
            gbox(S_, sv, sg * 6.5, 30.0, 2.6, z + 0.35, z + 3.6, TRAM)
        # people: a knot on the island platform by the waiting tram's doors, more in the forecourt, few along the avenue
        zp = tz(*grid2ab(40.0, 0.0)) + 0.35
        for _ in range(JR.randint(9, 15)):
            a, b = grid2ab(JR.uniform(18, 62) if JR.random() < 0.7 else JR.uniform(12, 30), JR.uniform(-1.8, 1.8))
            person(S_, *ab2xy(a, b), zp, FIELD_OPTS.get("fine", False))
        a, b = grid2ab(-60.0, 18.0)
        crowd(S_, a, b, JR.randint(18, 30), 26.0, FIELD_OPTS.get("fine", False))
        for _ in range(60):
            sv = JR.uniform(100, 2500) if JR.random() < 0.5 else JR.uniform(100, 9000)
            a, b = grid2ab(sv, JR.choice((-1, 1)) * JR.uniform(15.5, 22.5))
            for _k in range(JR.choice((1, 1, 2, 3))):
                person(S_, *ab2xy(a + JR.gauss(0, 2), b + JR.gauss(0, 1)), tz(a, b) + 0.22, FIELD_OPTS.get("fine", False))


def xy_dir(ta, tb):
    ux = ta * AX[0] + tb * BX[0]
    uy = ta * AX[1] + tb * BX[1]
    L = math.hypot(ux, uy)
    return ux / L, uy / L


def add_channel(S_, s_far=S_END - 1500):
    # the Huatanay channel: from Pumaqchupan, dead straight down the valley 300 m right of the avenue
    a0, b0 = 950.0, -120.0
    a1, b1 = grid2ab(0.0, Q_CHAN)
    for (w, col, dz) in ((12, (196, 192, 182), 0.22), (6, WATER, 0.30)):
        L = math.hypot(a1 - a0, b1 - b0)
        ta, tb = (a1 - a0) / L, (b1 - b0) / L
        pts = [(a0 - tb * w, b0 + ta * w), (a1 - tb * w, b1 + ta * w), (a1 + tb * w, b1 - ta * w), (a0 + tb * w, b0 - ta * w)]
        S_.quad(*[(*ab2xy(pa, pb), tz(pa, pb) + dz) for pa, pb in pts], col=col)
        strip_g(S_, 0.0, s_far, Q_CHAN - w, Q_CHAN + w, col, dz=dz)
    # the Tullumayu joins at Pumaqchupan from the left of the Qorikancha
    overlay_ab(S_, 650, 950, 95, 100, WATER, dz=0.35, step=30)


def add_rail(S_, s0=230.0, s_end=S_END - 1500):
    """the valley rail on flat lintel beams over square stone piers 7 m high (no arches), rising from under the core
    at its edge, through the Wanchaq interchange hall, down the right of the floor"""
    h = 7.0
    sv = s0
    prev = None
    while sv < s_end:
        qv = float(rail_q(sv))
        a, b = grid2ab(sv, qv)
        z = float(floor_z(np.array([a]))[0])
        rise = min(1.0, (sv - s0) / 220)
        if prev is not None:
            pa, pb, pz = prev
            ma, mb = (a + pa) / 2, (b + pb) / 2
            L = math.hypot(a - pa, b - pb)
            ta, tb = (a - pa) / L, (b - pb) / L
            zd = (z + pz) / 2 - 1.6 + (h + 1.6) * rise
            S_.box_ab(ma, mb, ta, tb, L + 0.5, 8.0, zd, zd + 1.6, (190, 184, 172), top=(176, 172, 164))
            if rise >= 1.0:
                S_.box_ab(a, b, ta, tb, 3.0, 3.0, z - 0.5, z + h, (176, 170, 160))
        prev = (a, b, z)
        sv += 30.0
    if V2:
        # valley trains on the deck (wireless: no masts, no wire), pale cars with a dark window band
        for (s_head, ncar) in ((1180.0, 6), (5600.0, 5), (9800.0, 6)):
            for k in range(ncar):
                svc = s_head - k * 25.5
                qv = float(rail_q(svc))
                a, b = grid2ab(svc, qv)
                zt = float(floor_z(np.array([a]))[0]) + h
                gbox(S_, svc, qv, 24.6, 3.0, zt + 0.25, zt + 4.0, CAR_BODY, top=(212, 208, 200))
                gbox(S_, svc, qv, 23.4, 3.08, zt + 2.0, zt + 3.1, CAR_GLASS)


def district_of(a, b):
    if 3000 <= a <= 5500 and -1500 <= b <= 1000:
        return "d6"
    if 5500 <= a <= 9500 and b > float(foot_left(np.array([a]))[0]) - 1300:
        return "d8"
    if 9000 <= a <= 13000 and b < float(foot_right(np.array([a]))[0]) + 1300:
        return "d9"
    if a < 5000 and b < float(foot_right(np.array([a]))[0]) + 700:
        return "d5"
    if a > 18000:
        return "d12" if a > 24000 else "d11"
    return "d7"


STOREYS = {"d7": (13, 14), "d5": (12, 14), "d6": (19, 20), "d8": (19, 20), "d9": (10, 12), "d11": (10, 14), "d12": (8, 14)}


GLASS = (74, 70, 66)
FRAME = (150, 124, 94)
FOOT = (168, 164, 156)


def add_windows(S_, cx, cy, ux, uy, side, f0, f1, zg, pat, faces=(0, 1, 2, 3), skip_face=None, col_fn=None, ext=None,
                wh=1.9):
    """deep trapezoid windows (narrower at the top) in ONE regular rhythm per tower: every pane one dark bronze-glass
    tone in a bronze frame; pat = (pitch, group, pane width)"""
    pitch, group, pw = pat
    vx, vy = -uy, ux
    dirs = [(ux, uy, vx, vy), (vx, vy, -ux, -uy), (-ux, -uy, -vx, -vy), (-vx, -vy, ux, uy)]
    for fi in faces:
        if fi == skip_face:
            continue
        nx, ny, tx, ty = dirs[fi]
        if ext is None:
            half_d, face_len = side / 2, side
        else:
            half_d, face_len = (ext[0] / 2, ext[1]) if fi in (0, 2) else (ext[1] / 2, ext[0])
        ox, oy = cx + nx * (half_d + 0.06), cy + ny * (half_d + 0.06)
        usable = face_len - 5.0
        if usable < pitch:
            continue
        unit = pitch * group + 1.4
        n_units = max(1, int(usable // unit))
        span = n_units * unit - 1.4
        start = -span / 2
        xs = []
        for u in range(n_units):
            for g in range(group):
                xs.append(start + u * unit + g * pitch + pitch / 2)
        for f in range(f0, f1):
            z0 = zg + f * 3.3 + 0.9
            z1 = z0 + wh
            if col_fn is not None:
                # v2 aerial: ONE faint pane tone per window (no frame), a rhythm rather than a punched grid
                fc = col_fn(f)
                for x in xs:
                    p = [(ox + tx * (x - pw / 2), oy + ty * (x - pw / 2), z0), (ox + tx * (x + pw / 2), oy + ty * (x + pw / 2), z0),
                         (ox + tx * (x + pw * 0.41), oy + ty * (x + pw * 0.41), z1), (ox + tx * (x - pw * 0.41), oy + ty * (x - pw * 0.41), z1)]
                    S_.quad(*p, col=fc)
                continue
            for x in xs:
                for (w0, w1, za, zb, col, off) in ((pw + 0.3, pw * 0.82 + 0.3, z0 - 0.15, z1 + 0.15, FRAME, 0.0),
                                                   (pw, pw * 0.82, z0, z1, GLASS, 0.03)):
                    p = [(ox + tx * (x - w0 / 2) + nx * off, oy + ty * (x - w0 / 2) + ny * off, za),
                         (ox + tx * (x + w0 / 2) + nx * off, oy + ty * (x + w0 / 2) + ny * off, za),
                         (ox + tx * (x + w1 / 2) + nx * off, oy + ty * (x + w1 / 2) + ny * off, zb),
                         (ox + tx * (x - w1 / 2) + nx * off, oy + ty * (x - w1 / 2) + ny * off, zb)]
                    S_.quad(*p, col=col)


def add_tower(S_, rng, cx, cy, ux, uy, side, storeys, zg, lod, face=None, pat=None, plaster=None, tone=None, era=None):
    """one sky kancha tower: vertical prism, sky courts on ONE face, plaster on the upper floors of one in three,
    roof garden behind a clean margin"""
    vx, vy = -uy, ux
    detail = lod == "detail"
    if detail:
        lod = "near"
    tone = tone or rng.choice(TOWER_GREYS)
    if plaster is None:
        plaster = rng.choice(PLASTERS) if rng.random() < 0.30 else None
    elif plaster is False:
        plaster = None
    wh = 1.9
    if V2:      # tone variety within the canon palette: +-3 % light, a slight warm or cool lean; pane height per tower
        w_ = JR.uniform(-0.012, 0.012)
        k_ = JR.uniform(0.97, 1.03)
        tone = shade_col((tone[0] * (1 + w_), tone[1], tone[2] * (1 - w_)), k_)
        if plaster:
            plaster = shade_col(plaster, JR.uniform(0.97, 1.03))
        wh = JR.uniform(1.75, 2.05)
    pfrom = int(storeys * rng.uniform(0.5, 0.7)) if plaster else 999
    if V2 and era in ("rail", "mid"):
        # first towers (1960s-1990s): stone a shade darker and warmer, plaster upper floors on about one in two
        tone = shade_col((tone[0] * 1.012, tone[1], tone[2] * 0.988), 0.965)
        if not plaster and JR.random() < 0.18:
            plaster = shade_col(JR.choice(PLASTERS), JR.uniform(0.97, 1.0))
            pfrom = int(storeys * JR.uniform(0.5, 0.7))
    elif V2 and era == "new":
        # new towers (2000s-2030s): crisp pale andesite, a few grey-pink, plaster on about one in six
        tone = shade_col((tone[0] * 0.995, tone[1], tone[2] * 1.008), 1.035)
        if plaster and JR.random() < 0.5:
            plaster, pfrom = None, 999
    face = rng.randrange(4) if face is None else face
    k = rng.choice((4, 5, 5, 6))
    h = storeys * 3.3
    S_.gfa += side * side * storeys
    # floor ranges: solid runs and 2-storey courts
    runs = []
    f = 0
    while f < storeys:
        solid = min(k, storeys - f)
        if f + solid + 2 + 3 > storeys:     # keep at least 3 solid floors at the top
            solid = storeys - f
        runs.append(("s", f, f + solid))
        f += solid
        if f < storeys:
            runs.append(("c", f, f + 2))
            f += 2
    # face directions: 0 +u, 1 +v, 2 -u, 3 -v
    fdir = [(ux, uy), (vx, vy), (-ux, -uy), (-vx, -vy)][face]
    pdir = (-fdir[1], fdir[0])
    dark = 0.62

    def col_at(floor_idx):
        return plaster if floor_idx >= pfrom else tone

    for kind, f0, f1 in runs:
        z0 = zg + f0 * 3.3 if f0 > 0 else zg - 1.0
        z1 = zg + f1 * 3.3
        if kind == "s":
            # split a run at the plaster line
            cut = [f0] + ([pfrom] if f0 < pfrom < f1 else []) + [f1]
            for q in range(len(cut) - 1):
                za = zg + cut[q] * 3.3 if cut[q] > 0 else zg - 1.0
                zb = zg + cut[q + 1] * 3.3
                c = col_at(cut[q])
                top = ROOF if cut[q + 1] == storeys else c
                S_.box(cx, cy, ux, uy, side, side, za, zb, c, top=top)
        else:
            c = col_at(f0)
            if lod == "far":
                faces = {face: shade_col(c, dark)}
                S_.box(cx, cy, ux, uy, side, side, z0, z1, c, faces=faces)
                continue
            D = 9.0
            # back part: full width, depth side - D, shifted away from the open face
            bx = cx - fdir[0] * D / 2
            by = cy - fdir[1] * D / 2
            # the box axes: keep (ux,uy) as l axis; work out which extent shrinks
            if face in (0, 2):
                S_.box(bx, by, ux, uy, side - D, side, z0, z1, c)
            else:
                S_.box(bx, by, ux, uy, side, side - D, z0, z1, c)
            # end piers 4 m wide at both ends of the open face
            for s in (-1, 1):
                px = cx + fdir[0] * (side / 2 - D / 2) + pdir[0] * s * (side / 2 - 2.0)
                py = cy + fdir[1] * (side / 2 - D / 2) + pdir[1] * s * (side / 2 - 2.0)
                if face in (0, 2):
                    S_.box(px, py, ux, uy, D, 4.0, z0, z1, c)
                else:
                    S_.box(px, py, ux, uy, 4.0, D, z0, z1, c)
            # the court floor inside (shaded), a parapet on the open face, two small trees
            fx = cx + fdir[0] * (side / 2 - D / 2)
            fy = cy + fdir[1] * (side / 2 - D / 2)
            inner = shade_col(c, 0.66)
            if face in (0, 2):
                S_.box(fx, fy, ux, uy, D, side - 8, z0, z0 + 0.15, inner, top=shade_col(GARDEN, 0.9))
                S_.box(cx + fdir[0] * (side / 2 - 0.25), cy + fdir[1] * (side / 2 - 0.25), ux, uy, 0.5, side - 8,
                       z0, z0 + 1.1, c)
            else:
                S_.box(fx, fy, ux, uy, side - 8, D, z0, z0 + 0.15, inner, top=shade_col(GARDEN, 0.9))
                S_.box(cx + fdir[0] * (side / 2 - 0.25), cy + fdir[1] * (side / 2 - 0.25), ux, uy, side - 8, 0.5,
                       z0, z0 + 1.1, c)
            # the court's back wall reads shaded: a thin darker skin on the back part's open-side face
            skin_x = cx + fdir[0] * (side / 2 - D - 0.05)
            skin_y = cy + fdir[1] * (side / 2 - D - 0.05)
            if face in (0, 2):
                S_.box(skin_x, skin_y, ux, uy, 0.1, side - 8, z0 + 0.15, z1, inner)
            else:
                S_.box(skin_x, skin_y, ux, uy, side - 8, 0.1, z0 + 0.15, z1, inner)
            if detail:
                for kx in (-0.3, -0.1, 0.1, 0.3):
                    wx = skin_x + fdir[0] * 0.08 + pdir[0] * kx * (side - 8)
                    wy = skin_y + fdir[1] * 0.08 + pdir[1] * kx * (side - 8)
                    S_.quad((wx - pdir[0] * 0.8, wy - pdir[1] * 0.8, z0 + 0.15), (wx + pdir[0] * 0.8, wy + pdir[1] * 0.8, z0 + 0.15),
                            (wx + pdir[0] * 0.6, wy + pdir[1] * 0.6, z0 + 2.6), (wx - pdir[0] * 0.6, wy - pdir[1] * 0.6, z0 + 2.6), GLASS)
            if lod == "near":
                for s in (-1, 1):
                    tx = fx + pdir[0] * s * side * 0.22
                    ty = fy + pdir[1] * s * side * 0.22
                    S_.tree(tx, ty, z0 + 2.4, 2.3)
                if V2 and JR.random() < (0.55 if detail else 0.35):
                    # laundry in the sky court (canon), on a line across the slot behind the parapet
                    laundry(S_, fx - fdir[0] * 2.5, fy - fdir[1] * 2.5, pdir[0], pdir[1], side * 0.35, z0 + 0.15)
                if V2 and detail:
                    for _k in range(JR.choice((0, 1, 1, 2, 3))):
                        o = JR.uniform(-side / 2 + 5, side / 2 - 5)
                        person(S_, fx + pdir[0] * o + fdir[0] * JR.uniform(-2, 2), fy + pdir[1] * o + fdir[1] * JR.uniform(-2, 2),
                               z0 + 0.15, True)
    if detail:
        # faint level stone courses of irregular height (tone bands only: no joints, no wear); plaster floors smooth,
        # with one thin stone band where the plaster starts
        dirs4 = [(ux, uy), (vx, vy), (-ux, -uy), (-vx, -vy)]
        for kind, f0, f1 in runs:
            for fi, (nx, ny) in enumerate(dirs4):
                if kind == "c" and fi == face:
                    continue
                tx, ty = -ny, nx
                ox, oy = cx + nx * (side / 2 + 0.02), cy + ny * (side / 2 + 0.02)
                zc = zg + max(f0, 2) * 3.3
                ztop = zg + f1 * 3.3
                k = 0
                while zc < ztop - 0.05:
                    hb = min(rng.uniform(0.5, 0.95), ztop - zc)
                    fl_idx = int((zc - zg) / 3.3)
                    if fl_idx >= pfrom:
                        if fl_idx == pfrom and zc - (zg + pfrom * 3.3) < 0.01:
                            c = tone
                            hb = 0.45
                        else:
                            break
                    else:
                        c = shade_col(tone, 1.0 + (0.022 if k % 2 == 0 else -0.018) + rng.uniform(-0.006, 0.006))
                    S_.quad((ox - tx * side / 2, oy - ty * side / 2, zc), (ox + tx * side / 2, oy + ty * side / 2, zc),
                            (ox + tx * side / 2, oy + ty * side / 2, zc + hb), (ox - tx * side / 2, oy - ty * side / 2, zc + hb), c)
                    zc += hb
                    k += 1
        # windows on every floor of every face (the court floors keep them on the faces without the court);
        # the foot: two floors of polygonal andesite with a trapezoid gateway
        for kind, f0, f1 in runs:
            if kind == "s":
                add_windows(S_, cx, cy, ux, uy, side, max(f0, 2), f1, zg, pat, wh=wh)
            else:
                add_windows(S_, cx, cy, ux, uy, side, f0, f1, zg, pat, skip_face=face, wh=wh)
        for fi, (nx, ny) in enumerate([(ux, uy), (vx, vy), (-ux, -uy), (-vx, -vy)]):
            tx, ty = -ny, nx
            ox, oy = cx + nx * (side / 2 + 0.03), cy + ny * (side / 2 + 0.03)
            xcur = -side / 2
            while xcur < side / 2 - 0.5:
                wdt = min(rng.uniform(2.2, 4.5), side / 2 - xcur)
                zcut = zg + rng.uniform(2.2, 4.4)
                for (za, zb) in ((zg - 0.5, zcut), (zcut, zg + 6.6)):
                    c = shade_col(FOOT, 1.0 + rng.uniform(-0.05, 0.05))
                    S_.quad((ox + tx * xcur, oy + ty * xcur, za), (ox + tx * (xcur + wdt), oy + ty * (xcur + wdt), za),
                            (ox + tx * (xcur + wdt), oy + ty * (xcur + wdt), zb), (ox + tx * xcur, oy + ty * xcur, zb), c)
                xcur += wdt
            gw0, gw1 = 4.2, 3.2
            gx, gy = ox + nx * 0.05, oy + ny * 0.05
            S_.quad((gx - tx * gw0 / 2, gy - ty * gw0 / 2, zg), (gx + tx * gw0 / 2, gy + ty * gw0 / 2, zg),
                    (gx + tx * gw1 / 2, gy + ty * gw1 / 2, zg + 4.6), (gx - tx * gw1 / 2, gy - ty * gw1 / 2, zg + 4.6), GLASS)
    if V2 and lod == "near" and not detail and FIELD_OPTS.get("cam") is not None:
        # a faint window rhythm on the faces the camera sees: one pane tone a little darker than the wall, each
        # tower its own pitch and grouping (the aerial towers stop reading as blank grey boxes)
        cam = FIELD_OPTS["cam"]
        if math.hypot(cx - cam[0], cy - cam[1]) < 6500:
            pat_f = JR.choice(((2.6, 1, 1.3), (3.2, 1, 1.7), (2.1, 2, 1.0), (2.0, 3, 0.95), (2.8, 2, 1.4), (3.6, 1, 2.0)))
            dirs4 = [(ux, uy), (vx, vy), (-ux, -uy), (-vx, -vy)]
            seen = tuple(fi for fi, (nx, ny) in enumerate(dirs4) if nx * (cam[0] - cx) + ny * (cam[1] - cy) > 0)

            def fcol(fl_):
                return shade_col(col_at(fl_), 0.78)
            for kind, f0, f1 in runs:
                if kind == "s":
                    add_windows(S_, cx, cy, ux, uy, side, max(f0, 1), f1, zg, pat_f, faces=seen, col_fn=fcol, wh=wh)
                else:
                    add_windows(S_, cx, cy, ux, uy, side, f0, f1, zg, pat_f, faces=seen, skip_face=face, col_fn=fcol, wh=wh)
    # roof garden: trimmed bed inside a clean pale margin; solar strip on some; a tree or two
    if lod != "far":
        m = rng.uniform(2.0, 3.0)
        if V2:
            roof_bed(S_, cx, cy, ux, uy, side, side, zg + h)
        else:
            S_.box(cx, cy, ux, uy, side - 2 * m, side - 2 * m, zg + h, zg + h + 0.6, BED)
        if rng.random() < 0.45:
            off = rng.choice((-1, 1)) * (side / 2 - m - 3.5)
            S_.box(cx + ux * off, cy + uy * off, ux, uy, 5.0, side - 2 * m - 2, zg + h + 0.6, zg + h + 1.0, SOLAR)
        elif V2 and era == "new" and JR.random() < 0.7:
            off = JR.choice((-1, 1)) * (side / 2 - m - 3.5)
            S_.box(cx + ux * off, cy + uy * off, ux, uy, 5.0, side - 2 * m - 2, zg + h + 0.6, zg + h + 1.0, SOLAR)
        if lod == "near" and rng.random() < 0.6:
            S_.tree(cx + rng.uniform(-side / 5, side / 5), cy + rng.uniform(-side / 5, side / 5), zg + h + 2.6, 2.6, 2.0)


FIELD_OPTS = {}


def katu(S_, x, y, ux, uy, length, width, z, fine, people=(5, 14)):
    """a katu fair in a yard: low stalls under flat plain cloth in a broken row (goods on cloth, canon), people"""
    vx, vy = -uy, ux
    o = -length / 2 + JR.uniform(0, 2)
    while o < length / 2 - 3:
        sl = JR.uniform(2.6, 4.0)
        if JR.random() < 0.82:
            off = JR.uniform(-width / 2 + 1.8, width / 2 - 1.8)
            px, py = x + ux * (o + sl / 2) + vx * off, y + uy * (o + sl / 2) + vy * off
            col = shade_col(JR.choice(MARKET_CLOTH), JR.uniform(0.95, 1.04))
            S_.box(px, py, ux, uy, sl, 2.6, z + 2.15 + JR.uniform(-0.1, 0.15), z + 2.3, col)   # the cloth on its frame
            S_.box(px, py, ux, uy, sl - 0.6, 2.0, z, z + 0.75, shade_col(col, 0.8))   # the goods table under it
        o += sl + JR.uniform(0.6, 3.0)
    n = JR.randint(*people)
    for _ in range(n):
        o2, off = JR.uniform(-length / 2, length / 2), JR.uniform(-width / 2 - 2, width / 2 + 2)
        person(S_, x + ux * o2 + vx * off, y + uy * o2 + vy * off, z, fine)


def rail_hall(S_, x, y, ux, uy, la, lb, zg, side, fine, lod):
    """L2 (v2 layers): the 1860s terminus and rail-works halls beside the deck, re-used as katu market halls: long and
    low, dark coursed ashlar, flat bronze roof plates; a paved yard with stalls and old molle between them"""
    vx, vy = -uy, ux
    S_.quad(*[(x + ux * s1 * la / 2 + vx * s2 * lb / 2, y + uy * s1 * la / 2 + vy * s2 * lb / 2, zg + 0.2)
              for s1, s2 in ((-1, -1), (1, -1), (1, 1), (-1, 1))], col=COURT_PAVE)
    tone = shade_col(JR.choice(RAIL_STONE), JR.uniform(0.97, 1.0))
    w1, w2 = 30.0, 16.0
    o1 = side * (lb / 2 - w1 / 2 - 3)
    o2 = -side * (lb / 2 - w2 / 2 - 3)
    S_.box(x + vx * o1, y + vy * o1, ux, uy, la - 6, w1, zg - 1, zg + 11.5, tone, top=BRONZE_OLD)
    S_.box(x + vx * o2, y + vy * o2, ux, uy, la * 0.7, w2, zg - 1, zg + 8.0, tone, top=BRONZE_OLD)
    S_.gfa += (la - 6) * w1 * 2 + la * 0.7 * w2
    e1, e2 = o1 - side * w1 / 2, o2 + side * w2 / 2
    ym, yw = (e1 + e2) / 2, abs(e1 - e2)
    if lod != "far" and yw > 12:
        katu(S_, x + vx * ym, y + vy * ym, ux, uy, la - 16, min(yw - 6, 14.0), zg + 0.2, fine, people=(10, 22))
        for _k in range(3):
            o = JR.uniform(-la / 2 + 6, la / 2 - 6)
            oq = ym + JR.choice((-1, 1)) * (yw / 2 - 3.0)
            S_.tree(x + ux * o + vx * oq, y + uy * o + vy * oq, zg + 6.0, 5.5)


def ayllu_kancha(S_, x, y, ux, uy, la, lb, zg, fine, lod):
    """heritage pocket (v2 layers): the kancha of an old valley ayllu village (Wanchaq, Larapa, Qayra, Kachipampa),
    pre-1532 to the 1800s, kept on one lot among the towers: two-storey compounds of fitted stone, or clay plaster over
    a fitted base course, round paved or planted courts, 4.5-6 m lanes, one big old molle or q'olle"""
    vx, vy = -uy, ux
    na = 2 if la > 70 else 1
    nb = 2 if (lb > 70 and JR.random() < 0.6) else 1
    lane = JR.uniform(4.5, 6.0)
    cl, cw = (la - (na - 1) * lane) / na, (lb - (nb - 1) * lane) / nb
    big = JR.randrange(na * nb)
    for i in range(na):
        for j in range(nb):
            ox, oy = -la / 2 + cl / 2 + i * (cl + lane), -lb / 2 + cw / 2 + j * (cw + lane)
            cx_, cy_ = x + ux * ox + vx * oy, y + uy * ox + vy * oy
            dep = JR.choice((9.0, 10.0, 11.0))
            old = JR.random() < 0.55
            tone = shade_col(JR.choice(OLD_STONE if old else KT_PLASTER), JR.uniform(0.98, 1.02))
            basec = None if old else shade_col(JR.choice(OLD_STONE), 0.98)
            sides = [(0, (cw - dep) / 2, cl, dep), (0, -(cw - dep) / 2, cl, dep),
                     ((cl - dep) / 2, 0, dep, cw - 2 * dep), (-(cl - dep) / 2, 0, dep, cw - 2 * dep)]
            if JR.random() < 0.2:
                sides.pop(JR.randrange(4))
            for (oa, ob, ll, ww) in sides:
                hh = JR.choice((6.6, 7.0, 7.4, 8.0))
                px, py = cx_ + ux * oa + vx * ob, cy_ + uy * oa + vy * ob
                if basec is not None:
                    S_.box(px, py, ux, uy, ll, ww, zg - 1, zg + 1.8, basec)
                    S_.box(px, py, ux, uy, ll, ww, zg + 1.8, zg + hh, tone, top=core_top(tone))
                else:
                    S_.box(px, py, ux, uy, ll, ww, zg - 1, zg + hh, tone, top=core_top(tone))
                if lod != "far" and ll > 10 and ww > 7:
                    roof_bed(S_, px, py, ux, uy, ll, ww, zg + hh)
                S_.gfa += ll * ww * 2
            cc = shade_col(COURT_PAVE if JR.random() < 0.6 else GARDEN, JR.uniform(0.97, 1.03))
            hl_, hw_ = cl / 2 - dep, cw / 2 - dep
            if hl_ > 2 and hw_ > 2:
                S_.quad(*[(cx_ + ux * s1 * hl_ + vx * s2 * hw_, cy_ + uy * s1 * hl_ + vy * s2 * hw_, zg + 0.2)
                          for s1, s2 in ((-1, -1), (1, -1), (1, 1), (-1, 1))], col=cc)
                if i * nb + j == big:
                    S_.tree(cx_, cy_, zg + 7.0, min(6.5, hl_ + 2.0, hw_ + 2.0))
                if fine:
                    for _k in range(JR.randint(1, 5)):
                        person(S_, cx_ + ux * JR.uniform(-hl_ + 1, hl_ - 1) + vx * JR.uniform(-hw_ + 1, hw_ - 1),
                               cy_ + uy * JR.uniform(-hl_ + 1, hl_ - 1) + vy * JR.uniform(-hw_ + 1, hw_ - 1), zg + 0.2, True)


def add_field(S0, rng, cam_xy, cam_bear):
    """lots on the straight field grid, slope foot to slope foot, from the tower line (a 1,500) down the valley;
    ONE tower per lot on most lots, at a random corner, so towers stand 40-80 m apart"""
    counts = {"towers": 0, "lots": 0}
    PS, PQ = 112.0, 102.0
    qcells = [(24.0 + k * PQ, 24.0 + (k + 1) * PQ) for k in range(70)]
    qcells += [(-24.0 - (k + 1) * PQ, -24.0 - k * PQ) for k in range(70)]
    sv0 = -300.0
    heritage = set()
    S_ = S0
    while sv0 < 36000:
        for (q0, q1) in qcells:
            S_ = S0          # v2 layers: a lot whose era replaces its fabric points S_ at NULL for the v1 code below
            sm, qm = sv0 + PS / 2, (q0 + q1) / 2
            am, bm = grid2ab(sm, qm)
            if am < A_TOWER - 20:
                continue
            la, lb = PS - 12.0, PQ - 12.0
            row = int(round((sv0 + 300.0) / PS))
            if row % 6 == 0 and am < 20000:
                la -= 24.0      # a cross avenue of sightline trees (36 m) every sixth row
            rq = float(rail_q(sm))
            for line_q, half in ((Q_CHAN, 13.0), (rq, 5.0)):
                for edge, sgn in ((q0, 1), (q1, -1)):
                    if abs(edge - line_q) < 1.0:
                        cut = max(0.0, half - 6.0)
                        lb -= cut
                        qm += sgn * cut / 2
            if abs(qm - Q_CHAN) < lb / 2 or (abs(qm - rq) < lb / 2 and sm < S_END):
                continue
            am, bm = grid2ab(sm, qm)
            ceque = any(abs(math.sin(ang_c - math.atan2(bm - QORI_B, am - QORI_A))) * math.hypot(am - QORI_A, bm - QORI_B)
                        < 25 for ang_c in CEQUES) and 2500 < am < 16000   # a ceque line passes: no tower on this lot
            land = None
            for (va, vb, ra, rb, kind) in ((LAR_A, LAR_B, 165, 145, "larapa"), (BALL_A, BALL_B, 135, 115, "ball"),
                                           (ARENA_A, ARENA_B, 95, 85, "arena"), (VELO_A, VELO_B, 100, 75, "velo"),
                                           (WAN_A, WAN_B, 150, 60, "wan")):
                if abs(am - va) < ra and abs(bm - vb) < rb:
                    land = kind
            if land:
                continue
            cs = [grid2ab(sm + s1 * la / 2, qm + s2 * lb / 2) for s1, s2 in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
            if min(c[0] for c in cs) < A_CORE_END + 16:
                continue
            zz = zf(np.array([c[0] for c in cs]), np.array([c[1] for c in cs]))
            fl = float(floor_z(np.array([am]))[0])
            if (zz - fl).max() > 5.0:
                continue
            x, y = ab2xy(am, bm)
            dx, dy = x - cam_xy[0], y - cam_xy[1]
            dist = math.hypot(dx, dy)
            ang = (math.degrees(math.atan2(dx, dy)) - cam_bear + 180) % 360 - 180
            if abs(ang) > 40:
                continue
            lod = "near" if dist < 5200 else ("mid" if dist < 11000 else "far")
            counts["lots"] += 1
            dname = district_of(am, bm)
            ux, uy = xy_dir(*GG)
            vx, vy = -uy, ux
            zg = fl
            r = rng.random()
            dz0 = FIELD_OPTS.get("detail")
            in_detail = bool(dz0 and math.hypot(am - dz0[0], bm - dz0[1]) < dz0[2])
            if in_detail:
                r = 1.0
                ceque = False
            fields = dname in ("d11", "d12")
            if fields and rng.random() < (0.35 if dname == "d11" else 0.5):
                continue        # ayllu fields between the clusters (terrain colour)
            fine = FIELD_OPTS.get("fine", False)
            x0_, y0_, la0_, lb0_ = x, y, la, lb      # the v1 lot: every test that draws from rng uses it
            if V2:
                # street widths vary by a few metres: the built footprint shrinks up to 3 % and sits off centre;
                # the street life of the lot (people, cargo trikes, a coach on the cross avenues)
                ja, jb = la * JR.uniform(0, 0.03), lb * JR.uniform(0, 0.03)
                jx, jy = JR.uniform(-ja / 2, ja / 2), JR.uniform(-jb / 2, jb / 2)
                la -= ja
                lb -= jb
                x += ux * jx + vx * jy
                y += uy * jx + vy * jy
                life_r = 6000 if not fine else 900
                if dist < life_r:
                    sx, sy = x + ux * (PS / 2 - jx), y + uy * (PS / 2 - jx)      # the street beyond the lot
                    if JR.random() < (0.30 if not fine else 0.6):
                        o = JR.uniform(-lb / 2, lb / 2)
                        tc = JR.choice(TRIKE)
                        S_.box(sx + vx * o + ux * JR.uniform(-3, 3), sy + vy * o + uy * JR.uniform(-3, 3), vx, vy,
                               2.1, 1.0, zg + 0.05, zg + 1.45, tc)
                    if JR.random() < (0.35 if not fine else 0.8):
                        o = JR.uniform(-lb / 2, lb / 2)
                        for _k in range(JR.choice((1, 1, 2, 3, 4))):
                            person(S_, sx + vx * (o + JR.gauss(0, 2.5)) + ux * JR.choice((-1, 1)) * JR.uniform(3.5, 5.5),
                                   sy + vy * (o + JR.gauss(0, 2.5)) + uy * JR.choice((-1, 1)) * JR.uniform(3.5, 5.5), zg + 0.05, fine)
                    if fine:
                        qx, qy = x + vx * (PQ / 2 - jy), y + vy * (PQ / 2 - jy)   # the street along the lot's side
                        for _g in range(JR.choice((0, 1, 1, 2))):
                            o = JR.uniform(-la / 2, la / 2)
                            for _k in range(JR.choice((1, 1, 2, 3, 5))):
                                person(S_, qx + ux * (o + JR.gauss(0, 2.0)) + vx * JR.choice((-1, 1)) * JR.uniform(2.5, 5.5),
                                       qy + uy * (o + JR.gauss(0, 2.0)) + vy * JR.choice((-1, 1)) * JR.uniform(2.5, 5.5), zg + 0.05, True)
                        if JR.random() < 0.3:
                            o = JR.uniform(-la / 2, la / 2)
                            S_.box(qx + ux * o + vx * JR.uniform(-3, 3), qy + uy * o + vy * JR.uniform(-3, 3), ux, uy,
                                   1.8, 0.6, zg + 0.05, zg + 1.1, JR.choice(TRIKE))          # a bicycle
                    if row % 6 == 0 and JR.random() < 0.10:
                        o = JR.uniform(-lb / 3, lb / 3)
                        S_.box(x + ux * (la / 2 + 9) + vx * o, y + uy * (la / 2 + 9) + vy * o, vx, vy, 12.0, 2.6,
                               zg + 0.3, zg + 3.4, COACH, top=(206, 204, 198))
            era = None
            if V2:
                # city layers (canon/inca/city_kit.md s.9): the lot's era; two eras replace the lot's v1 fabric (drawn
                # here into S0 with JR only; the v1 code below then runs into NULL so the rng stream stays the v1 one)
                era = field_era(sm, q0, q1, rq, dname)
                hk = (row, int(round(q0 / PQ)))
                over = None
                forced = any(math.hypot(am - ha_, bm - hb_) < hr_ for (ha_, hb_, hr_) in FIELD_OPTS.get("heritage_at", ()))
                if forced:      # a pocket placed in view (it may take a facade-study lot: its spec tower then runs into NULL)
                    over = "ayllu"
                elif not in_detail:
                    if era == "rail" and sm < 700 and (abs(q0 - rq) < 1 or abs(q1 - rq) < 1):
                        over = "terminus"
                    elif (era in ("mid", "new") and not fields and not ceque and am < 12000
                          and not FIELD_OPTS.get("heritage_at") and JR.random() < 0.06
                          and not any((hk[0] + d1_, hk[1] + d2_) in heritage for d1_ in (-1, 0, 1) for d2_ in (-1, 0, 1))):
                        over = "ayllu"
                if over == "terminus":
                    rail_hall(S0, x, y, ux, uy, la, lb, zg, -1 if abs(q0 - rq) < 1 else 1, fine, lod)
                    S_ = NULL
                elif over == "ayllu":
                    heritage.add(hk)
                    ayllu_kancha(S0, x, y, ux, uy, la, lb, zg, fine, lod)
                    counts["heritage"] = counts.get("heritage", 0) + 1
                    S_ = NULL
            if r < 0.15 and dname not in ("d6", "d8"):
                # a kallanka hall in a paved yard (market, school, works)
                S_.quad(*[(*ab2xy(*c), zg + 0.2) for c in cs], col=COURT_PAVE)
                tone = rng.choice(BLOCK_TONES)
                if V2:
                    tone = shade_col(tone, JR.uniform(0.97, 1.03))
                    if era == "rail":       # rail-era works and depot halls, re-used: dark coursed ashlar, bronze plates
                        tone = shade_col(JR.choice(RAIL_STONE), JR.uniform(0.98, 1.02))
                        if JR.random() < 0.5:
                            era = "rail_planted"     # this hall pair got a planted roof (the era stays L2)
                for sg in (-1, 1):
                    hh = rng.choice((8.0, 10.0, 12.0))
                    off = sg * (lb / 4 + 2)
                    hx, hy = x + vx * off, y + vy * off
                    S_.box(hx, hy, ux, uy, la - 4, lb / 2 - 8, zg - 1, zg + hh, tone,
                           top=(BRONZE_OLD if era == "rail" else HALL_ROOF))
                    if lod != "far" and V2 and era != "rail":
                        roof_bed(S_, hx, hy, ux, uy, la - 4, lb / 2 - 8, zg + hh, furniture=False)
                    elif lod != "far" and not V2:
                        S_.box(hx, hy, ux, uy, la - 10, lb / 2 - 13, zg + hh, zg + hh + 0.5, BED)
                    S_.gfa += (la - 4) * (lb / 2 - 8) * 2
                if V2 and dist < (5500 if not fine else 1300) and JR.random() < 0.45:
                    katu(S_, x, y, ux, uy, la - 8, 9.0, zg + 0.2, fine)
                continue
            if r < 0.20 and dname not in ("d6", "d8"):
                # a small park
                S_.quad(*[(*ab2xy(*c), zg + 0.2) for c in cs], col=GRASS)
                for _k in range(rng.randint(5, 11)):
                    tx, ty = ab2xy(*grid2ab(sm + rng.uniform(-la / 2.5, la / 2.5), qm + rng.uniform(-lb / 2.5, lb / 2.5)))
                    S_.tree(tx, ty, zg + 4.5, rng.uniform(3.5, 5.0))
                continue
            # court block ring (3-5 storeys) round a planted court
            dep = 12.0
            bt = rng.choice(BLOCK_TONES)
            bbase = None
            if V2:
                dep = JR.choice((11.0, 12.0, 12.0, 13.0))
                if bt == (200, 172, 128) and JR.random() < 0.5:
                    bt = JR.choice(TOWER_GREYS)        # warm walls back to about one in ten blocks
                bt = shade_col(bt, JR.uniform(0.97, 1.03))
                if era == "rail":       # L2: coursed dark ashlar over an older base course
                    bt = shade_col(JR.choice(RAIL_STONE), JR.uniform(0.98, 1.02))
                    bbase = shade_col(bt, 0.92)
                elif era == "mid":      # L3: grey coursed stone, or clay plaster over a grey stone ground floor
                    if JR.random() < 0.3:
                        bt = shade_col(JR.choice(MID_PLASTER), JR.uniform(0.98, 1.02))
                        bbase = shade_col(FOOT, JR.uniform(0.98, 1.03))
                    else:
                        bt = shade_col(JR.choice(MID_STONE), JR.uniform(0.98, 1.02))
                elif era == "new":      # L4: crisp pale andesite
                    bt = shade_col(JR.choice(NEW_STONE), JR.uniform(0.985, 1.015))
            mk = FIELD_OPTS.get("market")
            if V2 and mk and math.hypot(am - mk[0], bm - mk[1]) < mk[2]:
                # the district's market square: paving, katu stalls under plain cloth in uneven rows, people.
                # First consume the v1 draws of this lot (ring storeys, court trees; it is a no-tower lot) so every
                # later lot keeps its v1 layout
                [rng.choice((3, 4, 4, 5)) for _ in range(6)]
                da_ = FIELD_OPTS.get("detail_all")
                for (os0, oq0) in ((-la0_ / 4, lb0_ / 2 - 6), (la0_ / 4, lb0_ / 2 - 6), (-la0_ / 4, -lb0_ / 2 + 6),
                                   (la0_ / 4, -lb0_ / 2 + 6), (la0_ / 2 - 6, 0), (-la0_ / 2 + 6, 0)):
                    if da_ and math.hypot(x0_ + ux * os0 + vx * oq0 - da_[0], y0_ + uy * os0 + vy * oq0 - da_[1]) < 900:
                        rng.choice(((2.8, 1, 1.4), (3.3, 1, 1.8), (2.2, 2, 1.0)))
                if lod == "near":
                    for _k in range(rng.randint(1, 3)):
                        rng.uniform(0, 1), rng.uniform(0, 1), rng.uniform(0, 1)
                S_.quad(*[(*ab2xy(*c), zg + 0.2) for c in cs], col=PLAZA_C)
                nrow = 6
                for k in range(nrow):
                    off = -lb / 2 + 10 + k * (lb - 20) / (nrow - 1) + JR.uniform(-1.5, 1.5)
                    ln = (la - 14) * JR.uniform(0.6, 0.95)
                    so = JR.uniform(-(la - 14 - ln) / 2, (la - 14 - ln) / 2)
                    katu(S_, x + vx * off + ux * so, y + vy * off + uy * so, ux, uy, ln, 7.0, zg + 0.2, fine, people=(8, 20))
                for _k in range(JR.randint(2, 4)):
                    S_.tree(x + ux * JR.uniform(-la / 2.3, la / 2.3) + vx * JR.choice((-1, 1)) * (lb / 2 - 2),
                            y + uy * JR.uniform(-la / 2.3, la / 2.3) + vy * JR.choice((-1, 1)) * (lb / 2 - 2), zg + 3.6, 3.4)
                continue
            ring_st = [rng.choice((3, 4, 4, 5)) for _ in range(6)]
            if era == "rail":           # L2 three storeys, a few four
                ring_st = [4 if s_ == 5 else 3 for s_ in ring_st]
            elif era == "mid":          # L3 four and five
                ring_st = [max(4, s_) for s_ in ring_st]
            elif era == "new":          # L4 one cornice line: five storeys
                ring_st = [5] * 6
            if lod == "far":
                st = ring_st[0]
                S_.box(x, y, ux, uy, la, lb, zg - 1, zg + st * 3.3, bt, top=(178, 180, 160))
                S_.gfa += la * lb * 0.55 * st
            else:
                parts = [(-la / 4, lb / 2 - dep / 2, la / 2, dep), (la / 4, lb / 2 - dep / 2, la / 2, dep),
                         (-la / 4, -lb / 2 + dep / 2, la / 2, dep), (la / 4, -lb / 2 + dep / 2, la / 2, dep),
                         (la / 2 - dep / 2, 0, dep, lb - 2 * dep), (-la / 2 + dep / 2, 0, dep, lb - 2 * dep)]
                parts0 = [(-la0_ / 4, lb0_ / 2 - 6), (la0_ / 4, lb0_ / 2 - 6), (-la0_ / 4, -lb0_ / 2 + 6),
                          (la0_ / 4, -lb0_ / 2 + 6), (la0_ / 2 - 6, 0), (-la0_ / 2 + 6, 0)]
                for q, (os_, oq, l_, w_) in enumerate(parts):
                    px = x + ux * os_ + vx * oq
                    py = y + uy * os_ + vy * oq
                    zt = zg + ring_st[q] * 3.3
                    if bbase is not None and lod == "near":
                        S_.box(px, py, ux, uy, l_, w_, zg - 1, zg + 3.3, bbase)
                        S_.box(px, py, ux, uy, l_, w_, zg + 3.3, zt, bt, top=ROOF)
                    else:
                        S_.box(px, py, ux, uy, l_, w_, zg - 1, zt, bt, top=ROOF)
                    da_ = FIELD_OPTS.get("detail_all")
                    p0x = x0_ + ux * parts0[q][0] + vx * parts0[q][1]
                    p0y = y0_ + uy * parts0[q][0] + vy * parts0[q][1]
                    if da_ and math.hypot(p0x - da_[0], p0y - da_[1]) < 900:
                        add_windows(S_, px, py, ux, uy, 0, 0, ring_st[q], zg, rng.choice(((2.8, 1, 1.4), (3.3, 1, 1.8), (2.2, 2, 1.0))),
                                    ext=(l_, w_))
                    if lod == "near" and l_ > 10 and w_ > 8 and V2:
                        roof_bed(S_, px, py, ux, uy, l_, w_, zt)
                        if JR.random() < {"new": 0.6, "mid": 0.2}.get(era, 0.0):
                            lu = l_ >= w_
                            S_.box(px, py, ux, uy, l_ * 0.6 if lu else 2.4, 2.4 if lu else w_ * 0.6, zt + 0.5, zt + 0.9, SOLAR)
                    elif lod == "near" and l_ > 10 and w_ > 8:
                        S_.box(px, py, ux, uy, l_ - 3.0, w_ - 3.0, zt, zt + 0.5, BED)
                    S_.gfa += l_ * w_ * ring_st[q]
                cpts = [(x + ux * s1 * (la / 2 - dep) + vx * s2 * (lb / 2 - dep), y + uy * s1 * (la / 2 - dep) + vy * s2 * (lb / 2 - dep), zg + 0.2)
                        for s1, s2 in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
                gcol = GARDEN
                if V2:
                    gcol = shade_col(GARDEN, JR.uniform(0.93, 1.06)) if JR.random() < 0.75 else shade_col(COURT_PAVE, JR.uniform(0.97, 1.02))
                    if fine and JR.random() < 0.6:
                        for _k in range(JR.randint(1, 4)):
                            person(S_, x + ux * JR.uniform(-la / 2 + dep + 3, la / 2 - dep - 3) + vx * JR.uniform(-lb / 2 + dep + 3, lb / 2 - dep - 3),
                                   y + uy * JR.uniform(-la / 2 + dep + 3, la / 2 - dep - 3) + vy * JR.uniform(-lb / 2 + dep + 3, lb / 2 - dep - 3),
                                   zg + 0.2, True)
                S_.quad(*cpts, col=gcol)
                if lod == "near":
                    for _k in range(rng.randint(1, 3)):
                        o1, o2 = rng.uniform(-la / 2 + dep + 4, la / 2 - dep - 4), rng.uniform(-lb / 2 + dep + 4, lb / 2 - dep - 4)
                        tsc = {"rail": 1.3, "new": 0.8}.get(era, 1.0) if V2 else 1.0     # old courts, old trees
                        S_.tree(x + ux * o1 + vx * o2, y + uy * o1 + vy * o2, zg + 4.2 * tsc, rng.uniform(3.0, 4.2) * tsc)
            # the tower
            p_tower = 0.92 if dname in ("d6", "d8") else 0.74
            dz_ = FIELD_OPTS.get("detail")
            if dz_ and math.hypot(am - dz_[0], bm - dz_[1]) < dz_[2]:
                k = FIELD_OPTS.setdefault("_k", 0)
                FIELD_OPTS["_k"] = k + 1
                spec = FIELD_OPTS["specs"][k % len(FIELD_OPTS["specs"])]
                stor, side, pat, plaster, tone, s1, s2, face = spec
                tcx = x + ux * s1 * (la / 2 - side / 2) + vx * s2 * (lb / 2 - side / 2)
                tcy = y + uy * s1 * (la / 2 - side / 2) + vy * s2 * (lb / 2 - side / 2)
                add_tower(S_, rng, tcx, tcy, ux, uy, side, stor, zg, "detail", face=face, pat=pat, plaster=plaster, tone=tone)
                counts["towers"] += int(S_ is S0)
                continue
            if any(math.hypot(am - za_, bm - zb_) < zr_ for (za_, zb_, zr_) in FIELD_OPTS.get("notower", ())):
                continue
            if fields:
                p_tower = 0.7
            if rng.random() < p_tower and not ceque:
                lo, hi = STOREYS[dname]
                stor = rng.randint(lo, hi)
                h = stor * 3.3
                side = rng.uniform(29.0, 32.0) if stor < 16 else rng.uniform(32.0, 36.0)
                side = max(28.0, min(side, h / 1.45, la0_ - 4, lb0_ - 4))
                s1 = rng.choice((-1, 1))
                s2 = rng.choice((-1, 1))
                ins = rng.uniform(0.0, 4.0)
                tcx = x + ux * s1 * (la / 2 - side / 2 - ins) + vx * s2 * (lb / 2 - side / 2 - ins)
                tcy = y + uy * s1 * (la / 2 - side / 2 - ins) + vy * s2 * (lb / 2 - side / 2 - ins)
                tl = lod
                pat_ = None
                da_ = FIELD_OPTS.get("detail_all")
                t0x = x0_ + ux * s1 * (la0_ / 2 - side / 2 - ins) + vx * s2 * (lb0_ / 2 - side / 2 - ins)
                t0y = y0_ + uy * s1 * (la0_ / 2 - side / 2 - ins) + vy * s2 * (lb0_ / 2 - side / 2 - ins)
                if da_ and math.hypot(t0x - da_[0], t0y - da_[1]) < da_[2]:
                    tl = "detail"
                    pat_ = rng.choice(((2.6, 1, 1.3), (3.2, 1, 1.7), (2.1, 2, 1.0), (2.0, 3, 0.95), (2.8, 2, 1.4), (3.6, 1, 2.0)))
                tgt = NULL if (V2 and era == "rail" and S_ is S0 and JR.random() < 0.35) else S_   # L2 keeps more old fabric
                add_tower(tgt, rng, tcx, tcy, ux, uy, side, stor, zg, tl, face=(1 if tl == "detail" and rng.random() < 0.6 else None),
                          pat=pat_, era=era)
                counts["towers"] += int(tgt is S0)
        sv0 += PS
    return counts


def add_landmarks_far(S_):
    # Wanchaq interchange: one long low andesite hall open at both ends
    wa, wb = grid2ab(*(lambda sq: (sq[0], float(rail_q(sq[0]))))(ab2grid(WAN_A, WAN_B)))
    for (va, vb, la, lb, h, col, top) in ((wa, wb, 240, 50, 12, ASHLAR, HALL_ROOF),
                                          (BALL_A, BALL_B, 230, 190, 35, (196, 190, 178), (206, 200, 186)),
                                          (ARENA_A, ARENA_B, 150, 130, 38, (196, 190, 178), (150, 162, 120)),
                                          (VELO_A, VELO_B, 160, 110, 15, (196, 190, 178), (190, 186, 176)),
                                          (DEF_A, DEF_B, 150, 30, 10, ASHLAR, HALL_ROOF)):
        ta, tb = local_axis(va)
        z = tz(va, vb)
        S_.box_ab(va, vb, ta, tb, la, lb, z - 2, z + h, col, top=top)
    # Larapa National Stadium: a broad ring 44 m high, open over the field, below the towers round it
    ta, tb = local_axis(LAR_A)
    z = tz(LAR_A, LAR_B)
    nseg = 40
    for i in range(nseg):
        th0, th1 = 2 * np.pi * i / nseg, 2 * np.pi * (i + 1) / nseg
        pts = []
        for (ra, rb, th) in ((145, 120, th0), (145, 120, th1), (90, 65, th1), (90, 65, th0)):
            da, db = ra * math.cos(th), rb * math.sin(th)
            pa_ = LAR_A + da * ta - db * tb
            pb_ = LAR_B + da * tb + db * ta
            pts.append(ab2xy(pa_, pb_))
        (o0, o1, i1, i0) = pts
        S_.quad((*o0, z + 44), (*o1, z + 44), (*i1, z + 40), (*i0, z + 40), (224, 218, 200))
        S_.quad((*o1, z - 1), (*o0, z - 1), (*o0, z + 44), (*o1, z + 44), (190, 184, 172))
        S_.quad((*i0, z - 1), (*i1, z - 1), (*i1, z + 40), (*i0, z + 40), (150, 146, 140))
    overlay_ab(S_, LAR_A - 80, LAR_A + 80, LAR_B - 55, LAR_B + 55, GRASS, dz=0.3, step=40)


def add_yachaywasi(S_, rng):
    """L5: pillared kallanka halls in contour rows up the NE slope (24 m fronts), staggered, never a stacked cluster"""
    for (aa, zt, L) in ((YACHA_A - 170.0, 45.0, 170.0), (YACHA_A + 60.0, 95.0, 160.0), (YACHA_A - 60.0, 150.0, 150.0)):
        b = float(contour_b(np.array([aa]), zt, 1)[0])
        b2 = float(contour_b(np.array([aa + L]), zt, 1)[0])
        ta, tb = L, b2 - b
        Ln = math.hypot(ta, tb)
        ta, tb = ta / Ln, tb / Ln
        ma, mb = aa + L / 2, (b + b2) / 2 + 11
        z = min(tz(aa, b), tz(aa + L, b2))
        S_.box_ab(ma, mb, ta, tb, Ln, 22, z - 2, z + 16, ASHLAR, top=CORE_ROOF)
        S_.box_ab(ma, mb, ta, tb, Ln - 6, 16, z + 16, z + 16.5, BED)
        S_.gfa += Ln * 22 * 4


def contour_b(a, zt, side):
    """absolute b where the terrain reaches absolute height zt on the given side, by bisection from the foot"""
    a = np.asarray(a, float)
    foot = foot_left(a) if side > 0 else foot_right(a)
    lo = np.full(a.shape, -300.0)
    hi = np.full(a.shape, 3500.0)
    for _ in range(32):
        mid = (lo + hi) / 2
        z = zf(a, foot + side * mid)
        above = z >= zt
        hi = np.where(above, mid, hi)
        lo = np.where(above, lo, mid)
    return foot + side * (lo + hi) / 2


def add_contour_rows(S_, rng, cam_xy, cam_bear):
    """T3: separate long low stone rows along the contours below the 3,750 m line, farm terraces between"""
    for side in (1, -1):
        a_start = 300.0 if side > 0 else -600.0
        A = np.arange(a_start, 26000.0, 8.0)
        fl = floor_z(A)
        for zlev in np.arange(-260.0, 345.0, 30.0):
            ok = zlev > fl + 14
            if not ok.any():
                continue
            bb_ = contour_b(A, zlev, side)
            bc = np.zeros_like(A)
            nn = bb_
            i = 0
            while i < len(A) - 1:
                if not ok[i]:
                    i += 1
                    continue
                L = rng.uniform(40, 130)
                j = i
                acc = 0.0
                while j < len(A) - 1 and acc < L and ok[j + 1]:
                    acc += math.hypot(A[j + 1] - A[j], (bc[j + 1] + nn[j + 1]) - (bc[j] + nn[j]))
                    j += 1
                if acc > 30 and rng.random() < 0.82:
                    a0, b0 = A[i], bc[i] + nn[i]
                    a1, b1 = A[j], bc[j] + nn[j]
                    if side > 0 and a0 < 1100 and b0 < 1300:
                        pass       # the Saqsaywaman hill and the Yachaywasi slope stay as drawn
                    else:
                        x0, y0 = ab2xy(a0, b0)
                        x1, y1 = ab2xy(a1, b1)
                        Lx = math.hypot(x1 - x0, y1 - y0)
                        ux, uy = (x1 - x0) / Lx, (y1 - y0) / Lx
                        # uphill = away from the floor: +b for side>0
                        vx, vy = -uy, ux
                        upx, upy = ab2xy(0, side)
                        if vx * upx + vy * upy < 0:
                            vx, vy = -vx, -vy
                        dep = JR.choice((10.0, 11.0, 12.0, 12.0, 13.0, 14.0)) if V2 else 12.0
                        cx = (x0 + x1) / 2 + vx * dep / 2
                        cy = (y0 + y1) / 2 + vy * dep / 2
                        dx, dy = cx - cam_xy[0], cy - cam_xy[1]
                        ang = (math.degrees(math.atan2(dx, dy)) - cam_bear + 180) % 360 - 180
                        if abs(ang) < 42:
                            st = rng.choice((2, 3, 3, 3, 4))
                            zfront = min(zlev, tz(a0, b0), tz(a1, b1)) - 1.0
                            rc = shade_col(CORE_STONE, 1.0 + rng.uniform(-0.04, 0.04))
                            if V2:      # city layers: first rows (1900s-1950s) low on the slope, later rows higher up
                                if zlev - fl[i] < 130:
                                    st, rc = min(st, 3), shade_col((rc[0] * 1.01, rc[1], rc[2] * 0.98), 0.93)
                                else:
                                    st, rc = max(st, 3), shade_col(rc, 1.035)
                            S_.box(cx, cy, ux, uy, Lx, dep, zfront - 2.0, zfront + st * 3.3 + 1.0, rc, top=ROOF)
                            if V2:
                                roof_bed(S_, cx, cy, ux, uy, Lx, dep, zfront + st * 3.3 + 1.0)
                            else:
                                S_.box(cx, cy, ux, uy, Lx - 3, dep - 3, zfront + st * 3.3 + 1.0, zfront + st * 3.3 + 1.5, BED)
                            S_.gfa += Lx * dep * st
                i = j + max(1, int(rng.uniform(20, 60) / 8.0))


def add_slope_trees(S_, rng, cam_xy, cam_bear, n=5200):
    """q'olle and molle in small groups on the lower slopes (never a forest), none on the lawn or the floor"""
    placed = 0
    tries = 0
    while placed < n and tries < n * 8:
        tries += 1
        a = rng.uniform(-200, 14000)
        side = rng.choice((1, -1))
        u = rng.uniform(5, 900)
        foot = float((foot_left if side > 0 else foot_right)(np.array([a]))[0])
        b = foot + side * u
        z = tz(a, b)
        if z > 340 or z - float(floor_z(np.array([a]))[0]) < 4:
            continue
        if side > 0 and a < 300 and b < 1300:
            continue
        x, y = ab2xy(a, b)
        dx, dy = x - cam_xy[0], y - cam_xy[1]
        dist = math.hypot(dx, dy)
        ang = (math.degrees(math.atan2(dx, dy)) - cam_bear + 180) % 360 - 180
        if abs(ang) > 40 or dist > 12000:
            continue
        for _k in range(rng.randint(1, 4)):
            aa, bb = a + rng.gauss(0, 10), b + rng.gauss(0, 10)
            xx, yy = ab2xy(aa, bb)
            r = rng.uniform(3.2, 5.0)
            S_.tree(xx, yy, tz(aa, bb) + r * 0.8, r)
            placed += 1


# ------------------------------------------------------------------ terrain mesh (polar around the camera)
def add_terrain(S_, cam_xy, bear, half_deg=38.0, step_deg=0.15, r0=280.0):
    th = np.radians(np.arange(bear - half_deg, bear + half_deg + 1e-9, step_deg))
    rs = [r0]
    while rs[-1] < 125000:
        r = rs[-1]
        if 76000 <= r <= 98000:
            rs.append(r + 140.0)
        else:
            rs.append(r * 1.01)
    R = np.array(rs)
    RR, TT = np.meshgrid(R, th, indexing="ij")
    X = cam_xy[0] + RR * np.sin(TT)
    Y = cam_xy[1] + RR * np.cos(TT)
    A, B = xy2ab(X, Y)
    Z = zf(A, B)
    V = np.stack([X, Y, Z], -1)
    p00 = V[:-1, :-1].reshape(-1, 3)
    p01 = V[:-1, 1:].reshape(-1, 3)
    p10 = V[1:, :-1].reshape(-1, 3)
    p11 = V[1:, 1:].reshape(-1, 3)
    T = np.concatenate([np.stack([p00, p10, p11], 1), np.stack([p00, p11, p01], 1)])
    nrm = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0])
    nrm *= np.sign(nrm[:, 2:3] + 1e-12)
    nrm /= np.linalg.norm(nrm, axis=1, keepdims=True)
    C = np.tile(np.array(PAVE, np.float32), (len(T), 1))
    S_.arrays_.append((T, C, nrm, np.ones(len(T), np.int8), np.zeros(len(T), bool)))


def terrain_colour(a, b, z, nz, dist):
    """per-pixel terrain colour: paved floor, ayllu fields down-valley, the Saqsaywaman lawn, green farm terraces with
    stone risers below the 3,750 m line, bare tawny grass above, far brown ranges, the glacier"""
    fl = floor_z(a)
    n = b - b_c(a)
    rel = z - fl
    nz = np.clip(nz, 0, 1)
    v1 = fbm(a / 700, b / 700, 3)
    v2 = fbm(a / 160, b / 160, 2)
    col = np.empty(a.shape + (3,), np.float32)
    # upper slopes: tawny grass, darker in the folds
    t = np.clip(0.5 + 0.55 * v1, 0, 1)[..., None]
    col[:] = np.array(TAWNY, np.float32) * (1 - t) + np.array(TAWNY2, np.float32) * t
    v3 = fbm(a / 55, b / 55, 2)
    col *= (1.0 + 0.07 * v2 + 0.05 * v3)[..., None]
    rocky = (nz < 0.80) & (v3 > 0.35)
    col = np.where(rocky[..., None], col * np.array([0.9, 0.9, 0.93], np.float32), col)
    # lower slopes: farm terraces, risers every 3.2 m of height
    line = 351 + 10 * vnoise(a / 300, b / 300)
    lower = (z < line) & (rel > 1.2)
    terr = lower & (fbm(a / 500 + 5, b / 500, 2) > -0.45)
    band = np.mod(z, 3.2) / 3.2
    fade = np.clip((4500 - dist) / 2500, 0, 1)
    riser = (band < 0.17).astype(np.float32) * fade
    g = np.array(TERR_G, np.float32) * (1 + 0.06 * v2)[..., None]
    r_ = np.array(TERR_R, np.float32)
    tc = g * (1 - riser[..., None]) + r_ * riser[..., None]
    col = np.where(terr[..., None], tc, col)
    scrub = lower & ~terr
    col = np.where(scrub[..., None], (np.array((150, 150, 104), np.float32) * (1 + 0.05 * v2)[..., None]), col)
    # the valley floor: paving (the city), ayllu fields beyond Saylla
    flo = rel <= 1.2
    field_mix = np.clip(0.5 + 0.8 * fbm(a / 260 + 2, b / 260, 2), 0, 1)[..., None]
    fcol = np.array(FIELDS[0], np.float32) * (1 - field_mix) + np.array(FIELDS[1], np.float32) * field_mix
    floor_col = np.where((a > 17500)[..., None], fcol, np.array(PAVE, np.float32))
    col = np.where(flo[..., None], floor_col, col)
    # the Saqsaywaman hill: lawn and grass
    hill = (hill_mask(a, b) > 0.3) & (a < -60) & (rel > 1.2)
    lawn = hill & (a < -805) & (b > 200) & (b < 900)
    grass = np.array((134, 146, 90), np.float32) * (1 + 0.06 * v2)[..., None] * (1 + 0.05 * v1)[..., None]
    col = np.where(hill[..., None], grass, col)
    col = np.where(lawn[..., None], np.array(LAWN, np.float32) * (1 + 0.03 * v2)[..., None], col)
    # far ranges: brown-grey
    far = np.clip((dist - 20000) / 25000, 0, 1)[..., None]
    col = col * (1 - far) + np.array(FAR_BROWN, np.float32) * far
    # the glacier
    snow = (z > 1600 + 80 * v1) & (dist > 60000)
    rock = snow & (nz < 0.38) & (vnoise(a / 260, b / 260) > 0.1)
    col = np.where(snow[..., None], np.array(SNOW, np.float32), col)
    col = np.where(rock[..., None], np.array(ROCK, np.float32), col)
    return col


def _gully(a, b, n):
    """the gully field of zf's v2 slopes, for the colour pass (shrubby creases)"""
    fl_ = foot_left(a) + 110 * vnoise(a / 900 + 3.1, 7.7)
    fr_ = foot_right(a) - 110 * vnoise(a / 900 + 9.2, 1.3)
    upl = np.maximum(b - fl_, 0.0)
    upr = np.maximum(fr_ - b, 0.0)
    gl = (1 - np.abs(vnoise(a / 240 + 31, upl / 1500 + 2.0))) ** 5 * S((upl - 40) / 300)
    gr = (1 - np.abs(vnoise(a / 240 - 31, upr / 1500 + 2.0))) ** 5 * S((upr - 40) / 300)
    return np.where(n > 0, gl, gr)


def terrain_colour_v2(a, b, z, nz, dist):
    """v2 terrain colour: the v1 zones with tonal variation where real ground has it: ichu bunchgrass from straw to
    grey-olive with shrub lines in the gullies and small rock outcrops (never sand), terrace fields as a patchwork of
    June plots (green irrigated, harvested stubble, fallow) whose walls end at the plot edges, stone stair paths down
    the terraces, dry-season dust on the paving, a hill of mixed grass with grey diorite outcrops, a mown lawn"""
    fl = floor_z(a)
    n = b - b_c(a)
    rel = z - fl
    nz = np.clip(nz, 0, 1)
    v1 = fbm(a / 700, b / 700, 3)
    v2 = fbm(a / 160, b / 160, 2)
    v3 = fbm(a / 55, b / 55, 2)
    near = np.clip((3500 - dist) / 2500, 0, 1)
    vt = fbm(a / 16 + 3, b / 16 - 7, 2) * near
    col = np.empty(a.shape + (3,), np.float32)
    # upper slopes: ichu grass, straw to grey-olive, shrub lines in the gullies, small outcrops on the steep parts
    t = np.clip(0.5 + 0.6 * v1, 0, 1)[..., None]
    col[:] = np.array(TAWNY_V2, np.float32) * (1 - t) + np.array(TAWNY2_V2, np.float32) * t
    gt = np.clip(0.5 + 0.9 * fbm(a / 1300 + 9, b / 1300 - 4, 2), 0, 1)[..., None] * 0.35
    col = col * (1 - gt) + np.array(ICHU_GREY, np.float32) * gt
    col *= (1.0 + 0.05 * v2 + 0.04 * v3 + 0.06 * vt)[..., None]
    gul = _gully(a, b, n)
    sh = (0.65 * S((gul - 0.3) / 0.45))[..., None]
    col = col * (1 - sh) + np.array(SHRUB, np.float32) * (1 + 0.06 * v3)[..., None] * sh
    rag = vnoise(a / 7 + 1.3, b / 7 - 2.1)
    rocky = (((nz < 0.84) & (fbm(a / 38 + 9, b / 38 - 2, 2) > 0.46)) | ((nz < 0.72) & (v3 > 0.38))) & (rag > -0.25)
    col = np.where(rocky[..., None], col * 0.5 + np.array(OUTCROP, np.float32) * 0.5 * (1 + 0.05 * v3 + 0.05 * vt)[..., None], col)
    # lower slopes: terrace fields as plots; each plot spans three terrace steps and 90-210 m along the slope
    line = 351 + 10 * vnoise(a / 300, b / 300)
    lower = (z < line) & (rel > 1.2)
    terr = lower & (fbm(a / 500 + 5, b / 500, 2) > -0.45)
    row = np.floor(z / 9.6)
    aw = a + 90 * vnoise(a / 500, row * 0.37 + 2)
    pos = aw / 150.0 + 0.9 * cellv(row, 7)
    ci = np.floor(pos)
    key = cellv(ci, row)
    pal = np.array(FIELD_V2, np.float32)
    pc = pal[np.minimum((key * len(FIELD_V2)).astype(np.int64), len(FIELD_V2) - 1)]
    g = (0.3 * np.array(TERR_G, np.float32) + 0.7 * pc) * (1 + 0.05 * v2 + 0.04 * vt)[..., None]
    phase = cellv(ci, row + 50) * 3.2
    band = np.mod(z + phase, 3.2) / 3.2
    rfrac = 0.13 + 0.06 * cellv(ci, row + 90)
    fade = np.clip((4500 - dist) / 2500, 0, 1)
    riser = (band < rfrac).astype(np.float32) * fade
    r_ = np.array(TERR_R, np.float32)
    tc = g * (1 - riser[..., None]) + r_ * riser[..., None]
    col = np.where(terr[..., None], tc, col)
    scrub = lower & ~terr
    col = np.where(scrub[..., None], (np.array((150, 150, 104), np.float32) * (1 + 0.05 * v2 + 0.05 * vt)[..., None]), col)
    # stone stair paths down the terraces (winding a little, every ~260 m), only where the camera can resolve them
    aw2 = a + 30 * vnoise(a / 300 + 2, z / 45) + 12 * vnoise(a / 90, z / 20 + 5)
    pw = np.mod(aw2, 260.0)
    path = lower & (pw < 2.4) & (dist < 5000) & (cellv(np.floor(aw2 / 260), np.floor(z / 28)) < 0.45)
    col = np.where(path[..., None], col * 0.45 + np.array(PATH_C, np.float32) * 0.55, col)
    # the valley floor: paving with dry-season dust in broad soft drifts; ayllu fields beyond Saylla as plots
    flo = rel <= 1.2
    dust = (0.35 * S((fbm(a / 900 + 3, b / 900 - 1, 2) - 0.1) / 0.5))[..., None]
    pave = np.array(PAVE, np.float32) * (1 + 0.02 * fbm(a / 500 + 1, b / 500, 2) + 0.012 * v2)[..., None]
    pave = pave * (1 - dust) + np.array((206, 194, 172), np.float32) * dust
    fk = cellv(np.floor(a / 220 + 0.5 * vnoise(b / 300, 1)), np.floor(b / 170))
    fcol = pal[np.minimum((fk * len(FIELD_V2)).astype(np.int64), len(FIELD_V2) - 1)] * (1 + 0.04 * v2)[..., None]
    floor_col = np.where((a > 17500)[..., None], fcol, pave)
    col = np.where(flo[..., None], floor_col, col)
    # the Saqsaywaman hill: mixed grass (irrigated green, dry June green, tawny), grey diorite outcrops on the knob
    hill = (hill_mask(a, b) > 0.3) & (a < -60) & (rel > 1.2)
    lawn = hill & (a < -805) & (b > 200) & (b < 900)
    hm_ = np.clip(0.5 + 0.9 * fbm(a / 260 + 1, b / 260 + 5, 3), 0, 1)[..., None]
    gA = np.array((126, 148, 86), np.float32)
    gB = np.array((148, 150, 100), np.float32)
    gC = np.array((160, 152, 110), np.float32)
    grass = np.where(hm_ < 0.5, gA * (1 - 2 * hm_) + gB * 2 * hm_, gB * (2 - 2 * hm_) + gC * (2 * hm_ - 1))
    grass = grass * (1 + 0.05 * v2 + 0.04 * v3 + 0.06 * vt)[..., None]
    out_ = hill & (a > -690) & (fbm(a / 70 + 4, b / 70 + 2, 2) > 0.52)
    col = np.where(hill[..., None], grass, col)
    col = np.where(out_[..., None], grass * 0.5 + np.array((150, 146, 140), np.float32) * 0.5 * (1 + 0.05 * v3 + 0.06 * vt)[..., None], col)
    col = np.where(lawn[..., None], np.array(LAWN, np.float32) * (1 + 0.025 * v2 + 0.045 * fbm(a / 220, b / 220, 2)
                                                                  + 0.02 * vt)[..., None], col)
    # far ranges: brown-grey
    far = np.clip((dist - 20000) / 25000, 0, 1)[..., None]
    col = col * (1 - far) + np.array(FAR_BROWN, np.float32) * far
    # the glacier
    snow = (z > 1600 + 80 * v1) & (dist > 60000)
    rock = snow & (nz < 0.38) & (vnoise(a / 260, b / 260) > 0.1)
    col = np.where(snow[..., None], np.array(SNOW, np.float32), col)
    col = np.where(rock[..., None], np.array(ROCK, np.float32), col)
    return col


def cloud(x, y):
    """thin scattered dry-season cloud (density 0..1) on a layer 1,700 m over the datum"""
    return S((fbm(x / 2400 + 5.5, y / 2400 - 3.2, 3) - 0.30) / 0.25)


def add_life_v2(S_, cam_xy, cam_bear, aerial=True):
    """the sparse life layer beyond the streets: people in the plazas and the Qorikancha court (aerial), terrace
    workers in small knots, camelid herds with a herder on the puna grass above the terrace line"""
    def in_view(x, y, rmax):
        dx, dy = x - cam_xy[0], y - cam_xy[1]
        ang = (math.degrees(math.atan2(dx, dy)) - cam_bear + 180) % 360 - 180
        return abs(ang) < 40 and math.hypot(dx, dy) < rmax

    if aerial:
        # Haukaypata: uneven knots (by the ushnu, the Kasana side, the corners) and a thin scatter; Kusipata thinner
        for (a, b, nn, sp) in ((10, 8, 18, 6), (-92, 22, 14, 8), (104, -76, 9, 6), (64, 74, 7, 6)):
            crowd(S_, a, b, nn, sp)
        for _ in range(22):
            a, b = JR.uniform(PLAZA[0] + 4, PLAZA[1] - 4), JR.uniform(PLAZA[2] + 4, PLAZA[3] - 4)
            person(S_, *ab2xy(a, b), tz(a, b) + 0.25)
        crowd(S_, -95, -190, 10, 10)
        z_c = tz(QORI_A, QORI_B) + 0.35
        crowd(S_, QORI_A - 8, QORI_B + 5, 12, 12, zfun=lambda pa, pb: z_c)
    # terrace workers: few, in knots of two to five
    placed = 0
    for _ in range(4000):
        if placed >= 34:
            break
        side = JR.choice((1, -1))
        a = JR.uniform(0, 9000)
        zl = JR.uniform(-40, 330)
        if zl < float(floor_z(np.array([a]))[0]) + 18:
            continue
        b = float(contour_b(np.array([a]), zl, side)[0])
        if side > 0 and a < 1100 and b < 1300:
            continue
        x, y = ab2xy(a, b)
        if not in_view(x, y, 5200):
            continue
        for _k in range(JR.randint(2, 5)):
            aa, bb = a + JR.gauss(0, 4), b + JR.gauss(0, 2)
            person(S_, *ab2xy(aa, bb), tz(aa, bb))
        placed += 1
    # camelid herds on the bare puna grass above the 3,750 m line (canon: camelids only), each with its herder
    placed = 0
    for _ in range(4000):
        if placed >= 9:
            break
        side = JR.choice((1, -1))
        a = JR.uniform(-500, 12000)
        zl = JR.uniform(380, 720)
        b = float(contour_b(np.array([a]), zl, side)[0])
        if abs(tz(a, b) - zl) > 6:
            continue
        x, y = ab2xy(a, b)
        if not in_view(x, y, 6500):
            continue
        n = JR.randint(8, 28)
        hc = JR.random()
        for _k in range(n):
            aa, bb = a + JR.gauss(0, 14), b + JR.gauss(0, 7)
            xx, yy = ab2xy(aa, bb)
            th = JR.uniform(0, 6.2832)
            c = JR.choice(CAMELID[:3] if hc < 0.5 else CAMELID[2:])
            zz = tz(aa, bb)
            S_.box(xx, yy, math.cos(th), math.sin(th), 1.5, 0.55, zz + 0.1, zz + 1.15, c)
        person(S_, *ab2xy(a + JR.gauss(0, 20), b + JR.gauss(0, 10)), tz(a, b))
        placed += 1


# ------------------------------------------------------------------ rasteriser (batched, numpy)
_SIZES = np.array([1, 2, 4, 8, 16, 32, 64])


def raster(X, Y, D, ids, zb, ib=None):
    """Fill triangles (screen x, y; affine depth D, larger = nearer) into zb (and ib). Pixel centres at +0.5."""
    H, W = zb.shape
    zflat = zb.reshape(-1)
    iflat = ib.reshape(-1) if ib is not None else None
    x0, x1, x2 = X[:, 0], X[:, 1], X[:, 2]
    y0, y1, y2 = Y[:, 0], Y[:, 1], Y[:, 2]
    xmin = np.maximum(np.ceil(np.minimum(np.minimum(x0, x1), x2) - 0.5), 0).astype(np.int64)
    xmax = np.minimum(np.floor(np.maximum(np.maximum(x0, x1), x2) - 0.5), W - 1).astype(np.int64)
    ymin = np.maximum(np.ceil(np.minimum(np.minimum(y0, y1), y2) - 0.5), 0).astype(np.int64)
    ymax = np.minimum(np.floor(np.maximum(np.maximum(y0, y1), y2) - 0.5), H - 1).astype(np.int64)
    area = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
    bw = xmax - xmin + 1
    bh = ymax - ymin + 1
    ok = (bw > 0) & (bh > 0) & (np.abs(area) > 1e-12)
    big = ok & ((bw > 64) | (bh > 64))
    small = ok & ~big
    iw = np.searchsorted(_SIZES, bw)
    ih = np.searchsorted(_SIZES, bh)
    eps = -1e-7

    def resolve(pm, dm, tm):
        if pm.size == 0:
            return
        order = np.lexsort((dm, pm))
        pm, dm = pm[order], dm[order]
        last = np.ones(pm.size, bool)
        last[:-1] = pm[1:] != pm[:-1]
        pm, dm = pm[last], dm[last]
        cur = zflat[pm]
        upd = dm > cur
        zflat[pm[upd]] = dm[upd]
        if iflat is not None:
            tm = tm[order][last]
            iflat[pm[upd]] = tm[upd]

    for a_ in range(len(_SIZES)):
        for b_ in range(len(_SIZES)):
            sel = np.nonzero(small & (iw == a_) & (ih == b_))[0]
            if sel.size == 0:
                continue
            sw, sh = int(_SIZES[a_]), int(_SIZES[b_])
            per = max(1, int(2.5e6 // (sw * sh)))
            ox = np.arange(sw)[None, None, :]
            oy = np.arange(sh)[None, :, None]
            for k in range(0, sel.size, per):
                t = sel[k:k + per]
                gx = xmin[t][:, None, None] + ox
                gy = ymin[t][:, None, None] + oy
                px = gx + 0.5
                py = gy + 0.5
                X0, X1, X2 = x0[t][:, None, None], x1[t][:, None, None], x2[t][:, None, None]
                Y0, Y1, Y2 = y0[t][:, None, None], y1[t][:, None, None], y2[t][:, None, None]
                ar = area[t][:, None, None]
                w1 = ((px - X0) * (Y2 - Y0) - (X2 - X0) * (py - Y0)) / ar
                w2 = ((X1 - X0) * (py - Y0) - (px - X0) * (Y1 - Y0)) / ar
                w0 = 1.0 - w1 - w2
                m = (w0 >= eps) & (w1 >= eps) & (w2 >= eps) & (gx <= xmax[t][:, None, None]) & (gy <= ymax[t][:, None, None])
                if not m.any():
                    continue
                d = D[t]
                dep = w0 * d[:, 0][:, None, None] + w1 * d[:, 1][:, None, None] + w2 * d[:, 2][:, None, None]
                pix = gy * W + gx
                pm = np.broadcast_to(pix, m.shape)[m]
                dm = dep[m].astype(np.float32)
                tm = np.broadcast_to(ids[t][:, None, None], m.shape)[m] if iflat is not None else None
                resolve(pm, dm, tm)
    for t in np.nonzero(big)[0]:
        X0, X1, X2, Y0, Y1, Y2 = x0[t], x1[t], x2[t], y0[t], y1[t], y2[t]
        ar = area[t]
        d0, d1, d2 = D[t]
        xs = np.arange(xmin[t], xmax[t] + 1) + 0.5
        for r0 in range(ymin[t], ymax[t] + 1, 256):
            r1 = min(ymax[t] + 1, r0 + 256)
            ys = (np.arange(r0, r1) + 0.5)[:, None]
            w1 = ((xs[None, :] - X0) * (Y2 - Y0) - (X2 - X0) * (ys - Y0)) / ar
            w2 = ((X1 - X0) * (ys - Y0) - (xs[None, :] - X0) * (Y1 - Y0)) / ar
            w0 = 1.0 - w1 - w2
            m = (w0 >= eps) & (w1 >= eps) & (w2 >= eps)
            if not m.any():
                continue
            dep = (w0 * d0 + w1 * d1 + w2 * d2).astype(np.float32)
            sz = zb[r0:r1, xmin[t]:xmax[t] + 1]
            upd = m & (dep > sz)
            sz[upd] = dep[upd]
            if ib is not None:
                ib[r0:r1, xmin[t]:xmax[t] + 1][upd] = ids[t]


def clip_near(Pc, near):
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


def shadow_map(T, sel, center, half, res, s):
    lr = np.cross(s, [0, 0, 1.0])
    lr /= np.linalg.norm(lr)
    lu = np.cross(lr, s)
    TT = T[sel]
    A = (TT @ lr - (center @ lr) + half) / (2 * half) * res
    B = (TT @ lu - (center @ lu) + half) / (2 * half) * res
    Dd = TT @ s
    inside = (A.max(1) >= 0) & (A.min(1) < res) & (B.max(1) >= 0) & (B.min(1) < res)
    zb = np.full((res, res), -1e9, dtype=np.float32)
    raster(A[inside], B[inside], Dd[inside], None, zb, None)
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
    bias = 0.15 + 0.6 * texel
    dd = d[inside]
    zb = sm["zb"]
    acc = np.zeros(ai.shape[0], dtype=np.float64)
    for di, dj, wt in [(0, 0, (1 - fa) * (1 - fb)), (1, 0, fa * (1 - fb)), (0, 1, (1 - fa) * fb), (1, 1, fa * fb)]:
        acc += wt * (dd >= zb[j0 + dj, i0 + di] - bias)
    lit[inside] = acc
    return lit, inside


class Camera:
    def __init__(self, pos, az, pitch, hfov, w, h):
        self.C = np.array(pos, dtype=np.float64)
        a, p = math.radians(az), math.radians(pitch)
        self.f = np.array([math.sin(a) * math.cos(p), math.cos(a) * math.cos(p), math.sin(p)])
        self.r = np.array([math.cos(a), -math.sin(a), 0.0])
        self.u = np.cross(self.r, self.f)
        self.fpx = (w / 2) / math.tan(math.radians(hfov / 2))

    def project(self, P):
        d = np.asarray(P, float) - self.C
        zc = d @ self.f
        return self.fpx * (d @ self.r) / zc, self.fpx * (d @ self.u) / zc, zc


R_EARTH = 6371000.0
K_REFR = 0.87


def render(view, scene, out_path, ss=2, W1=3840, H1=2160):
    t0 = time.time()
    W, H = W1 * ss, H1 * ss
    cam = Camera(view["pos"], view["az"], view["pitch"], view["hfov"], W, H)
    T, COL, N, KIND, CLOSED = scene.build()
    s = sun_vec()
    print(f"  {len(T)} triangles ({int((KIND == 1).sum())} terrain)", flush=True)
    # earth curvature (with refraction) lowers far geometry for the camera only
    Tc = T.copy()
    d2 = (Tc[:, :, 0] - cam.C[0]) ** 2 + (Tc[:, :, 1] - cam.C[1]) ** 2
    Tc[:, :, 2] -= K_REFR * d2 / (2 * R_EARTH)
    # cull faces turned away from the camera (closed solids and terrain)
    cen = Tc.mean(1)
    facing = np.einsum("ij,ij->i", N.astype(np.float64), cam.C - cen) > -1e-6
    keep = facing | ~(CLOSED | (KIND == 1))
    Pc = np.stack([(Tc - cam.C) @ cam.r, (Tc - cam.C) @ cam.u, (Tc - cam.C) @ cam.f], axis=-1)
    idx_all = np.nonzero(keep)[0]
    Pc, idx = clip_near(Pc[keep], 0.5)
    idx = idx_all[idx]
    X = W / 2 + cam.fpx * Pc[:, :, 0] / Pc[:, :, 2]
    Y = H / 2 - cam.fpx * Pc[:, :, 1] / Pc[:, :, 2]
    vis = (X.max(1) >= -2) & (X.min(1) <= W + 2) & (Y.max(1) >= -2) & (Y.min(1) <= H + 2)
    X, Y, Pc, idx = X[vis], Y[vis], Pc[vis], idx[vis]
    inv = 1.0 / Pc[:, :, 2]
    zb = np.zeros((H, W), dtype=np.float32)
    ib = np.full((H, W), -1, dtype=np.int32)
    raster(X, Y, inv, idx.astype(np.int32), zb, ib)
    print(f"  camera pass {time.time() - t0:.1f}s", flush=True)
    # shadow maps: buildings, trees and walls only (terrain casts none at this sun); second-depth for closed solids
    occ = (KIND == 0) & (~CLOSED | (N.astype(np.float64) @ s < 1e-6))
    occ_idx = np.nonzero(occ)[0]
    maps = []
    for (c, half, res) in view["shadow_maps"]:
        maps.append(shadow_map(T, occ_idx, np.array(c, float), half, res, s))
    print(f"  shadow pass {time.time() - t0:.1f}s", flush=True)
    img = np.zeros((H, W, 3), dtype=np.float32)
    hz = np.array(HAZE, np.float32)
    sky_top = np.array(SKY_TOP, np.float32)
    for r0 in range(0, H, 192):
        r1 = min(H, r0 + 192)
        rows = np.arange(r0, r1) + 0.5
        cols = np.arange(W) + 0.5
        xn = (cols[None, :] - W / 2) / cam.fpx
        yn = (H / 2 - rows[:, None]) / cam.fpx
        dirs = cam.f[None, None, :] + cam.r[None, None, :] * xn[..., None] + cam.u[None, None, :] * yn[..., None]
        dirs = dirs.reshape(-1, 3)
        zi = zb[r0:r1].reshape(-1).astype(np.float64)
        ii = ib[r0:r1].reshape(-1)
        hit = ii >= 0
        out = np.zeros((dirs.shape[0], 3), np.float32)
        if hit.any():
            dh = dirs[hit]
            P = cam.C + dh / zi[hit, None]
            hd2 = (P[:, 0] - cam.C[0]) ** 2 + (P[:, 1] - cam.C[1]) ** 2
            P[:, 2] += K_REFR * hd2 / (2 * R_EARTH)          # back to true heights
            dist = np.sqrt(hd2 + (P[:, 2] - cam.C[2]) ** 2)
            tid = ii[hit]
            kind = KIND[tid]
            base = COL[tid].copy()
            nrm = N[tid].astype(np.float64)
            ter = kind == 1
            if ter.any():
                Pt = P[ter]
                a, b = xy2ab(Pt[:, 0], Pt[:, 1])
                e = np.clip(dist[ter] / 900.0, 1.5, 80.0)
                zc = zf(a, b)
                zx = zf(*xy2ab(Pt[:, 0] + e, Pt[:, 1]))
                zy = zf(*xy2ab(Pt[:, 0], Pt[:, 1] + e))
                nn = np.stack([-(zx - zc) / e, -(zy - zc) / e, np.ones_like(zc)], 1)
                nn /= np.linalg.norm(nn, axis=1, keepdims=True)
                nrm[ter] = nn
                base[ter] = (terrain_colour_v2 if V2 else terrain_colour)(a, b, zc, nn[:, 2], dist[ter])
            if V2 and (~ter).any():
                # tonal, not painterly: +-2.5 % low-frequency drift across buildings and paving (world space)
                Pb = P[~ter]
                base[~ter] *= (1 + 0.025 * fbm((Pb[:, 0] + 0.35 * Pb[:, 2]) / 320, (Pb[:, 1] - 0.2 * Pb[:, 2]) / 320, 2)
                               )[:, None].astype(np.float32)
            flip = np.einsum("ij,ij->i", nrm, cam.C - P) < 0
            nrm[flip & ~ter] *= -1
            lam = np.clip(nrm @ s, 0, None)
            lit = np.ones(P.shape[0], np.float32)
            done = np.zeros(P.shape[0], bool)
            Ps = P + nrm * 0.15
            for sm in maps:
                l_, inside = shadow_lookup(sm, Ps, s)
                use = inside & ~done
                lit[use] = l_[use]
                done |= inside
            if V2:      # thin cloud shadow: the cloud layer projected along the sun
                tcl = (1700.0 - P[:, 2]) / s[2]
                lit = lit * (1 - 0.55 * cloud(P[:, 0] + s[0] * tcl, P[:, 1] + s[1] * tcl)).astype(np.float32)
            amb = 0.50 + 0.10 * nrm[:, 2]
            dif = np.full(P.shape[0], 0.56)
            amb[ter] = 0.40 + 0.08 * nrm[ter, 2]
            dif[ter] = 0.78
            shade = amb + dif * lam * lit
            c = base * shade[:, None].astype(np.float32)
            # a faint cool cast in shade, warm in sun
            sunny = (lam * lit)[:, None].astype(np.float32)
            c = c * (np.array([0.97, 0.985, 1.02], np.float32) * (1 - sunny) + np.array([1.02, 1.0, 0.975], np.float32) * sunny)
            # haze: optical depth with altitude decay
            Hs = 900.0
            z0_, z1_ = cam.C[2], P[:, 2]
            dz = z1_ - z0_
            with np.errstate(divide="ignore", invalid="ignore"):
                avg = np.where(np.abs(dz) > 1.0, Hs / dz * (np.exp(-z0_ / Hs) - np.exp(-z1_ / Hs)), np.exp(-z0_ / Hs))
            tau = dist * avg / 22000.0
            f = (1 - np.exp(-tau)).astype(np.float32)[:, None]
            c = c * (1 - f) + hz * f
            out[hit] = c
        sk = ~hit
        if sk.any():
            el = dirs[sk, 2] / np.linalg.norm(dirs[sk], axis=1)
            k = np.clip((el + 0.004) / 0.07, 0, 1) ** 0.75
            out[sk] = hz * (1 - k[:, None]) + sky_top * k[:, None]
            if V2:      # the same thin cloud seen in the sky, fading into the haze with distance
                ds = dirs[sk] / np.linalg.norm(dirs[sk], axis=1, keepdims=True)
                up_ = ds[:, 2] > 0.004
                if up_.any():
                    tt = (1700.0 - cam.C[2]) / ds[up_, 2]
                    cd = cloud(cam.C[0] + ds[up_, 0] * tt, cam.C[1] + ds[up_, 1] * tt) * np.exp(-tt / 45000.0)
                    o_ = out[sk]
                    o_[up_] = o_[up_] * (1 - 0.6 * cd[:, None]) + np.array((246, 247, 250), np.float32) * 0.6 * cd[:, None]
                    out[sk] = o_
        img[r0:r1] = out.reshape(r1 - r0, W, 3)
    im = Image.fromarray(np.clip(img + 0.5, 0, 255).astype(np.uint8))
    if ss != 1 or im.size != (W1, H1):
        im = im.resize((W1, H1), Image.LANCZOS)
    im.save(out_path, optimize=True)
    print(f"  wrote {out_path} ({time.time() - t0:.1f}s)", flush=True)
    return cam


# ------------------------------------------------------------------ views
BEAR = 113.0
PITCH = -15.0
HFOV = 60.0
CAMZ = 640.0


def aerial_camera():
    fwd = np.array([math.sin(math.radians(BEAR)), math.cos(math.radians(BEAR))])
    rgt = np.array([math.sin(math.radians(BEAR + 90)), math.cos(math.radians(BEAR + 90))])
    c = -(1550.0 * fwd + 300.0 * rgt)
    return (float(c[0]), float(c[1]), CAMZ)


def build_aerial(seed=7):
    rng = random.Random(seed)
    random.seed(seed + 1)
    S_ = Scene()
    pos = aerial_camera()
    cam_xy = pos[:2]
    t0 = time.time()
    add_terrain(S_, cam_xy, BEAR)
    print(f"  terrain {time.time() - t0:.1f}s", flush=True)
    add_saqsaywaman(S_, rng)
    add_core(S_, rng, cam_xy)
    gfa_core = S_.gfa
    add_qorikancha(S_)
    add_avenue(S_, rng)
    add_channel(S_)
    add_rail(S_)
    print(f"  core and landmarks {time.time() - t0:.1f}s", flush=True)
    FIELD_OPTS.clear()
    if V2:
        FIELD_OPTS["cam"] = cam_xy
    counts = add_field(S_, rng, cam_xy, BEAR)
    FIELD_OPTS.clear()
    gfa_field = S_.gfa - gfa_core
    add_landmarks_far(S_)
    add_yachaywasi(S_, rng)
    g0 = S_.gfa
    add_contour_rows(S_, rng, cam_xy, BEAR)
    gfa_rows = S_.gfa - g0
    add_slope_trees(S_, rng, cam_xy, BEAR)
    if V2:
        add_life_v2(S_, cam_xy, BEAR, aerial=True)
    print(f"  field {counts} {time.time() - t0:.1f}s", flush=True)
    print(f"  floor area (km2): core {gfa_core / 1e6:.1f}, tower field {gfa_field / 1e6:.1f}, contour rows "
          f"{gfa_rows / 1e6:.1f}, total {S_.gfa / 1e6:.1f} -> {S_.gfa / 40 / 1e6:.2f} M people at 40 m2 each", flush=True)
    return S_, pos


def report_frame(cam, W1=3840, H1=2160):
    f1 = (W1 / 2) / math.tan(math.radians(HFOV / 2))

    def p1(a, b, dz=0.0):
        x, y = ab2xy(a, b)
        d = np.array([x, y, tz(a, b) + dz]) - cam.C
        zc = d @ cam.f
        return int(W1 / 2 + f1 * (d @ cam.r) / zc), int(H1 / 2 - f1 * (d @ cam.u) / zc)

    def bc(a):
        return float(b_c(np.array([a]))[0])

    print("  frame (x, y of 3840 x 2160):")
    print("    plaza", p1(0, 0), " Qorikancha", p1(QORI_A, QORI_B), " stop", p1(*grid2ab(40, 0)))
    print("    tower line on the avenue", p1(*grid2ab(220, 0)), " Wanchaq", p1(WAN_A, WAN_B, 60),
          " Larapa", p1(LAR_A, LAR_B, 60))
    print("    walls", p1(WALL_A[0], WALL_B0), p1(WALL_A[0], WALL_B1), " Ausangate", p1(AUS_A, AUS_B),
          " Pachatusan", p1(PACHA_A, PACHA_B))


VIEWS = {
    "aerial": dict(file="qosqo_valley_aerial.png"),
    "facades": dict(file="qosqo_tower_facades.png"),
}

# the facade study: five towers of Rimaqpampa (d7) and the Wanchaq edge, each with its own window rhythm
FAC_C = (2905.0, 814.0)          # cluster centre (a, b): grid s 1,700, q +250, left of the avenue
FAC_SPECS = [  # storeys, side, (pitch, group, pane width), plaster, tone, corner s1, s2, court face
    (14, 31.0, (2.9, 1, 1.5), False, (188, 184, 176), 1, 1, 1),
    (20, 34.0, (2.2, 2, 1.1), False, (180, 178, 172), -1, 1, 1),
    (13, 30.0, (3.4, 1, 1.9), (212, 182, 132), (190, 178, 170), 1, 1, 2),
    (18, 33.0, (2.0, 3, 1.0), False, (194, 188, 180), -1, 1, 1),
    (14, 30.0, (2.6, 2, 1.3), (204, 160, 124), (184, 174, 168), 1, 1, 1),
    (12, 30.0, (3.1, 1, 1.6), False, (186, 182, 176), -1, 1, 2),
    (19, 34.0, (2.4, 1, 1.2), False, (176, 174, 170), 1, 1, 1),
    (13, 30.0, (2.8, 2, 1.4), (198, 150, 126), (190, 184, 176), -1, 1, 1),
]


def facade_camera():
    global V2
    v2_, V2 = V2, False          # the camera is computed on the v1 ground so v2 never moves it
    try:
        return _facade_camera()
    finally:
        V2 = v2_


def _facade_camera():
    bear_cam = math.radians(10.0)            # from the cluster toward the camera
    da, db = xy2ab(math.sin(bear_cam), math.cos(bear_cam))
    ca, cb = FAC_C[0] + 340 * da, FAC_C[1] + 340 * db
    x, y = ab2xy(ca, cb)
    z = tz(ca, cb) + 62.0
    tx, ty = ab2xy(*FAC_C)
    tzv = tz(*FAC_C) + 36.0
    az = math.degrees(math.atan2(tx - x, ty - y)) % 360
    pitch = math.degrees(math.atan2(tzv - z, math.hypot(tx - x, ty - y)))
    return (x, y, z), az, pitch, (ca, cb)


def build_facades(seed=7):
    rng = random.Random(seed)
    random.seed(seed + 1)
    pos, az, pitch, cab = facade_camera()
    mid = ((FAC_C[0] + cab[0]) / 2, (FAC_C[1] + cab[1]) / 2)
    FIELD_OPTS.clear()
    FIELD_OPTS.update(detail=(FAC_C[0], FAC_C[1], 190.0), specs=FAC_SPECS,
                      notower=[(cab[0], cab[1], 190.0), (mid[0], mid[1], 110.0)], detail_all=(pos[0], pos[1], 1300.0))
    if V2:
        # close-camera life marks; the market-square option (FIELD_OPTS market=(a, b, r)) is not used here: the only
        # in-frame lot it could take carries a facade-study tower, so katu stalls appear in the kallanka yards instead
        FIELD_OPTS.update(fine=True)
        # city layers: two old ayllu kancha pockets placed in view (the random ones are off in this view)
        # (grid lots s 1,660 q +381: near, right of centre, among the study's towers; s 1,548 q +75: far right)
        FIELD_OPTS.update(heritage_at=[(*grid2ab(1660.0, 381.0), 30.0), (*grid2ab(1548.0, 75.0), 30.0)])
    S_ = Scene()
    add_terrain(S_, pos[:2], az, half_deg=36.0, step_deg=0.06, r0=60.0)
    add_avenue(S_, rng)
    add_channel(S_)
    add_rail(S_)
    counts = add_field(S_, rng, pos[:2], az)
    add_landmarks_far(S_)
    add_contour_rows(S_, rng, pos[:2], az)
    add_slope_trees(S_, rng, pos[:2], az)
    if V2:
        add_life_v2(S_, pos[:2], az, aerial=False)
    FIELD_OPTS.clear()
    print(f"  field {counts}", flush=True)
    return S_, pos, az, pitch


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("views", nargs="*", default=["aerial"])
    ap.add_argument("--ss", type=int, default=2)
    ap.add_argument("--scale", type=float, default=1.0)
    ap.add_argument("--out", default=HERE)
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--v2", action="store_true", help="controlled irregularity and the life layer; writes *_v2.png")
    a = ap.parse_args()
    global V2
    V2 = a.v2
    JR.seed(a.seed + 1000)
    suffix = "_v2" if V2 else ""
    W1, H1 = int(3840 * a.scale), int(2160 * a.scale)
    for name in a.views:
        print(name, flush=True)
        if name == "aerial":
            S_, pos = build_aerial(a.seed)
            cam_c = np.array(aerial_camera())
            # fine map round the near third, coarse to 10 km down the valley
            c1 = np.array([*ab2xy(-100.0, 0.0), 0.0])
            c2 = np.array([*ab2xy(4200.0, 600.0), 0.0])
            view = dict(pos=pos, az=BEAR, pitch=PITCH, hfov=HFOV,
                        shadow_maps=[(c1, 1700.0, 8192), (c2, 5600.0, 8192)])
            cam = render(view, S_, os.path.join(a.out, VIEWS[name]["file"].replace(".png", suffix + ".png")), ss=a.ss, W1=W1, H1=H1)
            report_frame(cam)
        elif name == "facades":
            S_, pos, az, pitch = build_facades(a.seed)
            c1 = np.array([*ab2xy(*FAC_C), 0.0])
            view = dict(pos=pos, az=az, pitch=pitch, hfov=44.0,
                        shadow_maps=[(c1, 420.0, 8192), (np.array([*ab2xy(4200.0, 600.0), 0.0]), 5600.0, 8192)])
            render(view, S_, os.path.join(a.out, VIEWS[name]["file"].replace(".png", suffix + ".png")), ss=a.ss, W1=W1, H1=H1)
            print("  camera", [round(v) for v in pos], "bearing", round(az, 1), "pitch", round(pitch, 1))


if __name__ == "__main__":
    main()
