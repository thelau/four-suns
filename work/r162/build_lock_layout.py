#!/usr/bin/env python3
"""Code-drawn reference layout for Cemanahuac lake_water_p1 (the lock through the lake dike).

A matte volume study of masses and heights only (docs/08 "Technique on the shelf: code-painted
geometry"). Pinhole camera with a real horizon, z-buffered planar polygons, one soft light
direction (flat overcast morning, no cast shadows), exponential haze, rendered at 2x and shrunk.
No text, no outlines, no painterly effects.

World frame (metres): x east, y north, z up. Lake surface z = 0. Heights follow the binding datum
table "Texcoco dike lock" in canon/mexica/city_kit.md (22 Nov 2026):
  lake 0; city canal and lock chamber working water +2 (state A: near/lake gates CLOSED, chamber up);
  city streets and quays +4; dike crest, cycleway, hall floors +6 (the lake face is 6 m tall;
  the dike's inner wall drops 4 m to the canal).
The dike's lake face is the plane x = 0; the crest runs x 0..-50 at z = 6.
Both gate pairs are steel mitre leaves, sill -2.5, top +3 (halfway up the lake face): the near pair
is closed in a notch of the lake face, bare stone mouth walls rising to +6 either side; the far
pair stands open in recesses of the chamber walls at the inland end. A FIXED steel through truss
(two Warren walls) carries the cycleway over the chamber: deck +6.0 (underside +5.6), top chord +9,
span about 17 m, ends on square stone piers on the chamber walls (piers to +6). One barge under
plain canvas (top +4.9, 0.7 m under the deck) lies in the chamber beside the truss. No tug.

Camera: 50 m up, 110 m east of the dike's lake face, looking due west straight across the dike,
13 degrees down, 35 mm equivalent (36 mm frame). The lock fills about 14% of the frame width at the
truss and piers (about 11% at the stone mouth); the lake takes the bottom sixth, the horizon sits
about a tenth down from the top, and the nearest tower cluster (about 1.3 km out) stands just inside
the top edge. A 35 mm lens is the longest that keeps the skyline at 13 degrees down; the lock's
size comes from the closer, lower camera.

City: courtyard blocks all the same height (ground arcade + EIGHT window rows + parapet); variety
comes from facade tones, bay widths, block and street widths, court layouts, roof gardens, roof
trees and the canal-front arcade rhythm, never from storey counts. At most one turquoise block in
any 3x3 neighbourhood. Tower clusters are scattered irregularly (Poisson-like, no rows); the
nearest one mixes red, cream and one turquoise.

Usage: python build_lock_layout.py [--out PATH] [--ss 2] [--pitch 13] [--v2]
Needs numpy and Pillow only.

--v2 (22 Nov 2026) writes lock_layout_v2.png: the same camera, dike, lock and canon heights, with the city drawn in
its ERAS (canon/mexica/city_kit.md section 9, "City layers", table A), a sparse life layer of plain matte marks
(boats, awnings, trikes, bins, people specks where life clusters, roof cisterns and laundry), and weather and wear as
low-frequency tone only (wet patches, damp line, salt edge, stucco age). Without the flag the v1 picture is unchanged.
README_layout.md says which file to attach.
"""
import argparse
import math
import os
import random

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))

ap = argparse.ArgumentParser()
ap.add_argument("--out", default=None)
ap.add_argument("--ss", type=int, default=2, help="supersampling factor")
ap.add_argument("--pitch", type=float, default=13.0, help="camera tilt below horizontal, degrees")
ap.add_argument("--v2", action="store_true", help="city layers + life layer + tone (writes lock_layout_v2.png)")
ARGS = ap.parse_args()
if ARGS.out is None:
    ARGS.out = os.path.join(HERE, "lock_layout_v2.png" if ARGS.v2 else "lock_layout.png")

# ---------------------------------------------------------------- camera
W1, H1 = 3840, 2160
SS = ARGS.ss
W, H = W1 * SS, H1 * SS
FPX = W * 35.0 / 36.0           # 35 mm on a 36 mm wide frame
CX, CY = W / 2.0, H / 2.0
CAM = np.array([110.0, 0.0, 50.0])
P = math.radians(ARGS.pitch)
FWD = np.array([-math.cos(P), 0.0, -math.sin(P)])
RIGHT = np.array([0.0, 1.0, 0.0])          # looking west, right is north
DOWN = np.cross(FWD, RIGHT)

IMG = np.zeros((H, W, 3), np.float32)
ZB = np.full((H, W), np.inf, np.float32)

# ---------------------------------------------------------------- levels (city kit, Texcoco dike lock)
Z_LAKE = 0.0
Z_CANAL = 2.0
Z_STREET = 4.0
Z_CREST = 6.0
Z_SILL = -2.5
Z_GATE_TOP = 3.0
Z_DECK = 6.0
Z_DECK_UNDER = 5.6
Z_TRUSS_TOP = 9.0


# ---------------------------------------------------------------- palette (0..1, matte)
def c(r, g, b):
    return np.array([r, g, b], np.float32) / 255.0


SKY_TOP = c(184, 189, 193)
HAZE = c(212, 214, 213)
LAKE = c(152, 164, 154)          # milky grey-green saline
FRESH = c(92, 110, 112)          # canal and chamber water, darker and bluer
STONE = c(132, 129, 122)         # dike lake face
SALT = c(196, 194, 184)
CREST = c(168, 163, 152)
GRASS = c(130, 138, 98)
CYCLE = c(132, 114, 106)
STEEL = c(70, 78, 82)
STEEL_TOP = c(92, 99, 103)
TRUSS = c(88, 95, 99)
PIER = c(150, 144, 134)
STREET = c(122, 117, 109)
TEZ = c(96, 58, 50)              # dark rough red tezontle base
WIN = c(82, 64, 50)              # deep louvred window, bronze-dark
RECESS = c(52, 44, 40)
WHITE = c(226, 223, 215)
ROOF = c(150, 143, 132)
GARDEN = c(104, 124, 84)
SOLAR = c(62, 68, 80)
CANVAS = c(196, 189, 170)
HULL = c(62, 60, 57)
CREAM_CAB = c(214, 206, 186)
HALL_RED = c(166, 82, 63)
HALL_BAND = c(212, 200, 176)
TREE_DARK = c(78, 98, 62)
TREE_LIGHT = c(112, 132, 86)

BLOCK_RED = [c(170, 86, 66), c(160, 78, 60), c(176, 96, 72), c(150, 72, 58), c(184, 110, 84),
             c(164, 92, 74), c(142, 70, 56)]
BLOCK_CREAM = [c(214, 202, 177), c(206, 192, 166), c(221, 211, 190), c(200, 184, 152), c(210, 196, 162),
               c(196, 186, 168)]
BLOCK_TURQ = [c(98, 158, 152), c(108, 150, 146), c(90, 146, 142)]
TOWER_RED = [c(164, 76, 58), c(138, 58, 48), c(176, 96, 74), c(150, 66, 54), c(184, 108, 82)]
TOWER_CREAM = [c(212, 200, 174), c(204, 190, 164), c(198, 182, 150)]
TOWER_TURQ = [c(92, 150, 146), c(100, 156, 150)]

# one soft light direction: overcast morning, sky brightest a little south of east, high up
LIGHT = np.array([0.45, -0.35, 1.0])
LIGHT = LIGHT / np.linalg.norm(LIGHT)


def shade_of(n):
    n = np.asarray(n, float)
    n = n / np.linalg.norm(n)
    return 0.58 + 0.40 * max(float(n @ LIGHT), 0.0)


def haze(col, dist):
    f = 1.0 - np.exp(-np.maximum(dist - 120.0, 0.0) / 2700.0)
    return col * (1.0 - f[:, None]) + HAZE[None, :] * f[:, None]


# ---------------------------------------------------------------- rasteriser
CHUNK = 384


def raster(verts, normal, mat, shade=None, double=False):
    """Fill one convex planar polygon (world vertices) through the z-buffer.
    mat(P, dist, cosang) -> (N,3) colours before shading/haze."""
    V = np.asarray(verts, float)
    rel = V - CAM
    dz = rel @ FWD
    if np.any(dz < 0.5):
        return
    n = np.asarray(normal, float)
    n = n / np.linalg.norm(n)
    if not double and float(n @ (-rel[0])) <= 0.0:
        return
    px = CX + FPX * (rel @ RIGHT) / dz
    py = CY + FPX * (rel @ DOWN) / dz
    x0, x1 = max(int(math.floor(px.min())), 0), min(int(math.ceil(px.max())) + 1, W)
    y0, y1 = max(int(math.floor(py.min())), 0), min(int(math.ceil(py.max())) + 1, H)
    if x0 >= x1 or y0 >= y1:
        return
    m = len(V)
    area = sum(px[i] * py[(i + 1) % m] - px[(i + 1) % m] * py[i] for i in range(m))
    if abs(area) < 1e-9:
        return
    sg = 1.0 if area > 0 else -1.0
    nf, nr, ndn = float(n @ FWD), float(n @ RIGHT), float(n @ DOWN)
    num = float(n @ rel[0])
    sh = shade_of(n) if shade is None else shade
    xs = np.arange(x0, x1, dtype=np.float32) + 0.5
    for r0 in range(y0, y1, CHUNK):
        r1 = min(r0 + CHUNK, y1)
        ys = np.arange(r0, r1, dtype=np.float32) + 0.5
        X = xs[None, :]
        Y = ys[:, None]
        inside = np.ones((r1 - r0, x1 - x0), bool)
        for i in range(m):
            j = (i + 1) % m
            ex, ey = px[j] - px[i], py[j] - py[i]
            inside &= (ex * (Y - py[i]) - ey * (X - px[i])) * sg >= 0
        if not inside.any():
            continue
        iy, ix = np.nonzero(inside)
        Xs = xs[ix]
        Ys = ys[iy]
        dx = (Xs - CX) / FPX
        dy = (Ys - CY) / FPX
        nd = nf + dx * nr + dy * ndn
        with np.errstate(divide="ignore", invalid="ignore"):
            t = num / nd
        L = np.sqrt(1.0 + dx * dx + dy * dy)
        dist = t * L
        gy = iy + r0
        gx = ix + x0
        ok = (dist > 0) & (dist < ZB[gy, gx])
        if not ok.any():
            continue
        gy, gx, dx, dy, t, dist, nd, L = gy[ok], gx[ok], dx[ok], dy[ok], t[ok], dist[ok], nd[ok], L[ok]
        Pw = CAM[None, :] + t[:, None] * (FWD[None, :] + dx[:, None] * RIGHT[None, :] + dy[:, None] * DOWN[None, :])
        cosang = np.abs(nd) / L
        col = mat(Pw, dist, cosang) * sh
        IMG[gy, gx] = haze(col, dist)
        ZB[gy, gx] = dist


def flat(colr):
    def f(Pw, dist, cosang):
        return np.broadcast_to(colr, (len(dist), 3)).astype(np.float32).copy()
    return f


def fade(pitch_m, dist, cosang, lo=2.5, span=3.0):
    """1 where a repeating detail of pitch_m is resolved, 0 where it would alias."""
    pxs = pitch_m * FPX / np.maximum(dist, 1.0) * cosang
    return np.clip((pxs - lo * SS / 2) / (span * SS / 2), 0.0, 1.0)


# ---------------------------------------------------------------- face materials
def facade(base, z0, height, tvec, u0, width, kind="t2", arcade=False, bay=3.2, win=1.4, win_h=1.6, arc_pp=5.0,
           arc_pier=1.1, arc_h=3.9, nrows=8, dark_h=8.1, bands=True):
    """Vertical face texture. kind 't2': ground floor 4.5 m + 8 window rows + parapet (bay = window
    pitch, win = window width; arcade: pier pitch arc_pp, pier width arc_pier, opening height arc_h);
    't1': tower floors 3.3 m, two dark base floors, white band every six floors;
    'hall': two-storey hall with portico."""
    tvec = np.asarray(tvec, float)

    def f(Pw, dist, cosang):
        u = Pw @ tvec - u0
        v = Pw[:, 2] - z0
        N = len(v)
        col = np.empty((N, 3), np.float32)
        col[:] = base
        if kind == "t2":
            # floors: ground 0..4.5, then 8 rows of 3.3 (first row still dark tezontle)
            dark = v < dark_h
            col[dark] = TEZ
            fl = np.floor((v - 4.8) / 3.3)
            fv = (v - 4.8) - fl * 3.3
            rows = (fl >= 0) & (fl < nrows)
            pu = bay
            nc = max(int((width - 3.0) // pu), 1)
            off = (width - nc * pu) / 2.0
            uu = u - off
            cu = uu - np.floor(uu / pu) * pu
            w0 = (pu - win) / 2.0
            wm = rows & (fv > 2.45 - win_h) & (fv < 2.45) & (cu > w0) & (cu < w0 + win) & (uu > 0) & (uu < nc * pu)
            fv_fade = fade(3.3, dist, 1.0)
            fu_fade = fade(pu, dist, cosang)
            a = (fv_fade * fu_fade)[wm]
            col[wm] = col[wm] * (1 - a[:, None]) + WIN * a[:, None]
            # average tone where windows alias
            avg = 1.0 - fv_fade * fu_fade
            wf = (0.15 * win / 1.4) * avg[rows][:, None]
            col[rows] = col[rows] * (1 - wf) + WIN * wf
            # thin dark band under the flat parapet
            band = (v > height - 1.75) & (v < height - 1.25)
            col[band] = TEZ * 0.85
            if arcade:
                g = v < 4.5
                pp = arc_pp
                cg = u - np.floor(u / pp) * pp
                rec = g & (cg > arc_pier) & (v < arc_h)
                col[rec] = RECESS
        elif kind == "t1":
            dark = v < 6.6
            col[dark] = TEZ
            fl = np.floor(v / 3.3)
            fv = v - fl * 3.3
            nfl = int((height - 1.2) // 3.3)
            rows = (fl >= 1) & (fl < nfl)
            pu = 3.0
            nc = max(int((width - 2.4) // pu), 1)
            off = (width - nc * pu) / 2.0
            uu = u - off
            cu = uu - np.floor(uu / pu) * pu
            wm = rows & (fv > 0.9) & (fv < 2.5) & (cu > 0.8) & (cu < 2.2) & (uu > 0) & (uu < nc * pu)
            ff = fade(3.3, dist, 1.0) * fade(pu, dist, cosang)
            a = ff[wm]
            col[wm] = col[wm] * (1 - a[:, None]) + WIN * a[:, None]
            wf = (0.17 * (1.0 - ff))[rows][:, None]
            col[rows] = col[rows] * (1 - wf) + WIN * wf
            # thin white band every six floors (on the floor line), not on the dark base
            bpos = v - np.floor(v / (6 * 3.3)) * (6 * 3.3)
            bfade = fade(6 * 3.3, dist, 1.0, lo=1.5, span=2.0)
            bm = (bpos < 0.55) & (v > 7.0) & (v < height - 2.0) & bands
            bw = bfade[bm][:, None] * 0.9
            col[bm] = col[bm] * (1 - bw) + WHITE * bw
            # doorways in the base
            door = (v < 2.8) & (cu > 1.0) & (cu < 2.0) & ((np.floor(uu / pu) % 3) == 1)
            col[door] = RECESS
        elif kind == "hall":
            g = v < 4.2
            pp = 4.5
            cg = u - np.floor(u / pp) * pp
            rec = g & (cg > 1.0) & (v < 3.7)
            col[rec] = RECESS * 1.15
            bnd = (v > height - 1.0) & (v < height - 0.55)
            col[bnd] = HALL_BAND
            wm = (v > 4.9) & (v < 6.0) & ((u - np.floor(u / 3.0) * 3.0) > 0.9) & ((u - np.floor(u / 3.0) * 3.0) < 2.1)
            col[wm] = WIN
        return col
    return f


def hash01(a, b, s=0):
    h = np.sin(a * 12.9898 + b * 78.233 + s * 37.719) * 43758.5453
    return h - np.floor(h)


def roof_mat(edge_box, garden=0.45, solar=0.14, cell=11.0, seed=3, rim_col=None):
    """Flat roof: parapet rim, roof gardens, solar panels, plain stucco; fades to average.
    garden/solar are the shares of each roof; cell the patch size (per block)."""
    xa, xb, ya, yb = edge_box
    rim_col = c(170, 160, 146) if rim_col is None else rim_col

    def f(Pw, dist, cosang):
        N = len(dist)
        col = np.empty((N, 3), np.float32)
        x, y = Pw[:, 0], Pw[:, 1]
        hx = np.floor((x - xa) / cell)
        hy = np.floor((y - ya) / (cell * 0.8))
        r = hash01(hx, hy, seed)
        col[:] = ROOF
        g1 = garden * 0.75
        col[r < g1] = GARDEN
        col[(r >= g1) & (r < garden)] = GARDEN * 0.82 + c(120, 110, 70) * 0.18     # maize / dry beds
        col[(r >= garden) & (r < garden + solar)] = SOLAR * 0.6 + ROOF * 0.4
        avg = ROOF * (1 - garden - solar) + GARDEN * garden + (SOLAR * 0.6 + ROOF * 0.4) * solar
        a = fade(cell, dist, cosang, lo=2.0, span=3.0)[:, None]
        col = col * a + avg[None, :] * (1 - a)
        rim = (np.minimum(np.minimum(x - xa, xb - x), np.minimum(y - ya, yb - y)) < 1.0)
        col[rim] = col[rim] * 0.4 + rim_col * 0.6
        return col
    return f


def tower_roof(edge_box, skin):
    xa, xb, ya, yb = edge_box

    def f(Pw, dist, cosang):
        x, y = Pw[:, 0], Pw[:, 1]
        col = np.empty((len(dist), 3), np.float32)
        col[:] = GARDEN
        r = hash01(np.floor(x / 5), np.floor(y / 5), 7)
        col[r < 0.25] = c(190, 182, 168)     # stucco cisterns
        col[(r > 0.25) & (r < 0.45)] = SOLAR
        rim = (np.minimum(np.minimum(x - xa, xb - x), np.minimum(y - ya, yb - y)) < 1.3)
        col[rim] = skin
        return col
    return f


# ---------------------------------------------------------------- primitives
def box(x0, x1, y0, y1, z0, z1, mats):
    """Axis-aligned box. mats: dict with keys top, e, w, n, s -> material or None (skip)."""
    if mats.get("top") is not None:
        raster([(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], (0, 0, 1), mats["top"])
    if mats.get("e") is not None:
        raster([(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)], (1, 0, 0), mats["e"])
    if mats.get("w") is not None:
        raster([(x0, y0, z0), (x0, y1, z0), (x0, y1, z1), (x0, y0, z1)], (-1, 0, 0), mats["w"])
    if mats.get("n") is not None:
        raster([(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)], (0, 1, 0), mats["n"])
    if mats.get("s") is not None:
        raster([(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)], (0, -1, 0), mats["s"])


def billboard_x(xp, pts_yz, mat, shade=0.84):
    """Flat shape in the plane x = xp, facing the camera (east)."""
    raster([(xp, y, z) for (y, z) in pts_yz], (1, 0, 0), mat, shade=shade, double=True)


def ellipse_pts(yc, zc, ry, rz, n=20, top_pinch=0.0):
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        y = math.cos(a)
        z = math.sin(a)
        if z > 0:
            y *= 1.0 - top_pinch * z
        pts.append((yc + ry * y, zc + rz * z))
    return pts


def t2_block(xa, xb, ya, yb, height, skin, rngb, near=True, arcade_east=False, ground=Z_STREET):
    """Courtyard block (T2): wings round planted or paved courts; far away a solid box.
    Every block is the same height; bay width, wing depth, court layout and roof vary per block."""
    z0, z1 = ground, ground + height
    bay = rngb.choice([2.8, 3.0, 3.2, 3.5, 3.8, 4.2])
    win = min(bay - 1.2, rngb.uniform(1.2, 1.7))
    win_h = rngb.choice([1.3, 1.6, 1.9])
    roof = dict(garden=rngb.uniform(0.25, 0.7), solar=rngb.uniform(0.04, 0.22), cell=rngb.uniform(7.0, 16.0),
                seed=rngb.randint(0, 999))
    arc = dict(arc_pp=rngb.choice([3.6, 4.2, 5.0, 6.0, 7.2]), arc_pier=rngb.uniform(0.8, 1.6),
               arc_h=rngb.uniform(3.4, 4.0))

    def faces(bx0, bx1, by0, by1):
        return {
            "top": roof_mat((bx0, bx1, by0, by1), **roof),
            "e": facade(skin, z0, height, (0, 1, 0), by0, by1 - by0, "t2", arcade=arcade_east and bx1 == xb,
                        bay=bay, win=win, win_h=win_h, **arc),
            "n": facade(skin, z0, height, (-1, 0, 0), -bx1, bx1 - bx0, "t2", bay=bay, win=win, win_h=win_h),
            "s": facade(skin, z0, height, (1, 0, 0), bx0, bx1 - bx0, "t2", bay=bay, win=win, win_h=win_h),
            "w": None,
        }
    if not near:
        box(xa, xb, ya, yb, z0, z1, faces(xa, xb, ya, yb))
        return
    wd = rngb.uniform(14.0, 22.0)
    paved = rngb.random() < 0.3
    court_col = c(176, 168, 152) if paved else GARDEN * rngb.uniform(0.85, 1.0)
    raster([(xa + wd, ya + wd, z0 + 0.05), (xb - wd, ya + wd, z0 + 0.05), (xb - wd, yb - wd, z0 + 0.05),
            (xa + wd, yb - wd, z0 + 0.05)], (0, 0, 1), flat(court_col))
    box(xa, xa + wd, ya, yb, z0, z1, faces(xa, xa + wd, ya, yb))                 # west wing
    box(xa + wd, xb - wd, ya, ya + wd, z0, z1, faces(xa + wd, xb - wd, ya, ya + wd))  # south wing
    box(xa + wd, xb - wd, yb - wd, yb, z0, z1, faces(xa + wd, xb - wd, yb - wd, yb))  # north wing
    box(xb - wd, xb, ya, yb, z0, z1, faces(xb - wd, xb, ya, yb))                 # east wing
    # some wide blocks have a cross wing, making two courts
    if (yb - ya) - 2 * wd > 40.0 and rngb.random() < 0.4:
        ym = (ya + yb) / 2 + rngb.uniform(-6, 6)
        box(xa + wd, xb - wd, ym - wd / 2, ym + wd / 2, z0, z1, faces(xa + wd, xb - wd, ym - wd / 2, ym + wd / 2))
    # court trees (seen over the roofs only from close by)
    for _ in range(rngb.randint(1, 4)):
        ty_ = rngb.uniform(ya + wd + 4, yb - wd - 4)
        tx_ = rngb.uniform(xa + wd + 4, xb - wd - 4)
        th_ = rngb.uniform(height * 0.55, height * 0.95)
        tw_ = rngb.uniform(6, 10)
        billboard_x(tx_, ellipse_pts(ty_, z0 + th_ / 2 + 1, tw_ / 2, th_ / 2, 18, 0.1), flat(TREE_DARK), shade=0.9)
    # roof-garden trees: small crowns on some roofs (never a storey)
    if rngb.random() < 0.55:
        for _ in range(rngb.randint(2, 7)):
            wing = rngb.choice(["w", "e", "s", "n"])
            if wing == "w":
                tx_, ty_ = rngb.uniform(xa + 2, xa + wd - 2), rngb.uniform(ya + 3, yb - 3)
            elif wing == "e":
                tx_, ty_ = rngb.uniform(xb - wd + 2, xb - 2), rngb.uniform(ya + 3, yb - 3)
            elif wing == "s":
                tx_, ty_ = rngb.uniform(xa + wd, xb - wd), rngb.uniform(ya + 2, ya + wd - 2)
            else:
                tx_, ty_ = rngb.uniform(xa + wd, xb - wd), rngb.uniform(yb - wd + 2, yb - 2)
            th_ = rngb.uniform(2.5, 4.5)
            billboard_x(tx_, ellipse_pts(ty_, z1 + th_ / 2, rngb.uniform(1.6, 2.8), th_ / 2, 14),
                        flat(TREE_LIGHT * rngb.uniform(0.85, 1.0)), shade=0.92)
    # a light shade pergola on a few roofs (open frame, 2.6 m, never a storey)
    if rngb.random() < 0.2:
        px0 = rngb.uniform(xa + 2, xa + wd - 8)
        py0 = rngb.uniform(ya + 4, yb - 20)
        box(px0, px0 + 6, py0, py0 + 14, z1 + 2.4, z1 + 2.6, {"top": flat(c(176, 170, 158)), "e": flat(c(150, 144, 134))})


def tower(xc, yc, w, storeys, skin, ground=Z_STREET):
    hgt = storeys * 3.3 + 1.2
    xa, xb, ya, yb = xc - w / 2, xc + w / 2, yc - w / 2, yc + w / 2
    z0 = ground
    box(xa, xb, ya, yb, z0, z0 + hgt, {
        "top": tower_roof((xa, xb, ya, yb), skin),
        "e": facade(skin, z0, hgt, (0, 1, 0), ya, w, "t1"),
        "n": facade(skin, z0, hgt, (-1, 0, 0), -xb, w, "t1"),
        "s": facade(skin, z0, hgt, (1, 0, 0), xa, w, "t1"),
        "w": None,
    })


def in_view(x, y, margin=160.0):
    d = CAM[0] - x
    return abs(y) < d * math.tan(math.radians(28.5)) + margin



# ================================================================= v2 helpers (22 Nov 2026): tone, wet ground, layers
# Active only with --v2. Every v2 draw takes its numbers from its own random streams, so the v1 picture (no flag) is
# unchanged to the byte. Principles (Laurent, 22 Nov): the architecture stays precise; variety comes from the ERA of
# each block (canon/mexica/city_kit.md section 9, "City layers"), from a sparse life layer of plain matte marks, and from
# weather and wear as low-frequency tone only (never streaks or specks inside a facade: docs/08, r153c).
V2 = ARGS.v2


def vnoise(x, y, scale, seed=0):
    """Smooth value noise in about [-1, 1] on a lattice of `scale` metres."""
    xs, ys = np.asarray(x, np.float64) / scale, np.asarray(y, np.float64) / scale
    xi, yi = np.floor(xs), np.floor(ys)
    fx, fy = xs - xi, ys - yi
    fx = fx * fx * (3 - 2 * fx)
    fy = fy * fy * (3 - 2 * fy)

    def h(a, b):
        v = np.sin(a * 127.1 + b * 311.7 + seed * 74.7) * 43758.5453
        return (v - np.floor(v)) * 2.0 - 1.0
    return (h(xi, yi) * (1 - fx) * (1 - fy) + h(xi + 1, yi) * fx * (1 - fy)
            + h(xi, yi + 1) * (1 - fx) * fy + h(xi + 1, yi + 1) * fx * fy)


def toned(mat, amp=0.025, scale=40.0, seed=1, amp2=0.012, scale2=9.0):
    """Low-frequency tone (stucco age, dust, damp) over a material; on vertical faces the noise runs on (x+0.61z, y-0.43z)."""
    def f(Pw, dist, cosang):
        col = mat(Pw, dist, cosang)
        u = Pw[:, 0] + 0.61 * Pw[:, 2]
        w = Pw[:, 1] - 0.43 * Pw[:, 2]
        k = 1.0 + amp * vnoise(u, w, scale, seed) + amp2 * vnoise(u, w, scale2, seed + 7)
        return (col * k[:, None]).astype(np.float32)
    return f


_WS = np.random.default_rng(5).uniform(-5000, 5000, (40000, 2))
_WN = 0.7 * vnoise(_WS[:, 0], _WS[:, 1], 1.0, 0) + 0.3 * vnoise(_WS[:, 0], _WS[:, 1], 0.35, 5)


def wetted(mat, cover=0.08, scale=5.0, seed=3):
    """Rain: puddles and wet patches as darker, slightly cooler matte tone (no reflections)."""
    thr = float(np.quantile(_WN, 1.0 - cover))

    def f(Pw, dist, cosang):
        col = mat(Pw, dist, cosang)
        n = 0.7 * vnoise(Pw[:, 0], Pw[:, 1], scale, seed) + 0.3 * vnoise(Pw[:, 0], Pw[:, 1], scale * 0.35, seed + 5)
        w = np.clip((n - thr) / 0.06, 0.0, 1.0)[:, None].astype(np.float32)
        wet = col * 0.88 + np.array([0.0, 0.004, 0.010], np.float32)
        return col * (1 - w) + wet * w
    return f


def roof_mat_v2(edge_box, garden=0.5, solar=0.14, cell=11.0, seed=3, rim_col=None):
    """Flat roof of planted beds with walkways between them (bed sizes differ cell by cell, rows offset), solar
    rows and plain stucco; fades to its average where the cells would alias."""
    xa, xb, ya, yb = edge_box
    rim_col = c(170, 160, 146) if rim_col is None else rim_col
    maize = GARDEN * 0.82 + c(120, 110, 70) * 0.18
    sol = SOLAR * 0.6 + ROOF * 0.4

    def f(Pw, dist, cosang):
        x, y = Pw[:, 0], Pw[:, 1]
        cy_ = cell * 0.8
        hy = np.floor((y - ya) / cy_)
        offx = hash01(hy, 3.0, seed) * cell
        gx = (x - xa + offx) / cell
        hx = np.floor(gx)
        fx, fy = gx - hx, (y - ya) / cy_ - hy
        r, r2, r3 = hash01(hx, hy, seed), hash01(hx, hy, seed + 1), hash01(hx, hy, seed + 2)
        r4 = hash01(hx, hy, seed + 3)
        wide = r4 < 0.35                     # a third of the beds run on into the next cell (no regular tiling)
        inbed = (((fx > 0.04 + 0.3 * r2) & (fx < 0.96 - 0.3 * r3)) | (wide & (fx > 0.04 + 0.3 * r2))) & \
            (fy > 0.06 + 0.22 * r3) & (fy < 0.94 - 0.22 * r2)
        col = np.empty((len(dist), 3), np.float32)
        col[:] = ROOF
        g1 = garden * 0.75
        m = inbed & (r < g1)
        col[m] = GARDEN[None, :] * (0.86 + 0.2 * r4[m])[:, None]
        col[inbed & (r >= g1) & (r < garden)] = maize
        col[inbed & (r >= garden) & (r < garden + solar)] = sol
        share = 0.55
        avg = ROOF * (1 - share * (garden + solar)) + GARDEN * share * garden + sol * share * solar
        a = fade(cell, dist, cosang, lo=2.0, span=3.0)[:, None]
        col = col * a + avg[None, :] * (1 - a)
        rim = (np.minimum(np.minimum(x - xa, xb - x), np.minimum(y - ya, yb - y)) < 1.0)
        col[rim] = col[rim] * 0.4 + rim_col * 0.6
        return col
    return f


# palettes by era (all inside the canon red ochre / cream / turquoise families; city kit section 9)
HER_PAL = {"r": [c(178, 116, 94), c(168, 104, 86), c(204, 162, 122), c(194, 150, 112)],      # soft red, pale ochre
           "c": [c(224, 216, 198), c(216, 206, 184), c(226, 222, 210)],                       # faded lime-wash
           "t": [c(146, 174, 164)]}
STD_PAL = {"r": BLOCK_RED, "c": BLOCK_CREAM, "t": BLOCK_TURQ}
NEW_PAL = {"r": [c(176, 84, 62), c(168, 78, 58), c(186, 98, 72)],                              # crispest stucco
           "c": [c(222, 210, 184), c(214, 200, 172)],
           "t": [c(92, 162, 156), c(102, 156, 150), c(84, 152, 148)]}
T3_SKIN = [c(112, 60, 50), c(104, 56, 46), c(120, 66, 54), c(98, 54, 46)]                     # plain dark red-brown
CLOTH = [c(222, 214, 196), c(62, 62, 64), c(54, 62, 98), c(160, 74, 54), c(72, 142, 138), c(112, 122, 82),
         c(196, 188, 170), c(46, 50, 70)]
AWN = c(224, 216, 198)                                                                         # undyed cotton
TRADE = [c(196, 142, 62), c(168, 52, 44), c(92, 142, 112), c(206, 196, 172), c(52, 56, 80)]   # ochre, red, jade, cream, indigo


# ================================================================= scene
rng = random.Random(162)

# ---- sky (background, gradient to the horizon)
hy = CY - FPX * math.tan(P)
rows = np.arange(H, dtype=np.float32)
tt = np.clip(rows / max(hy, 1.0), 0, 1)[:, None]
sky = SKY_TOP[None, :] * (1 - tt) + HAZE[None, :] * tt
IMG[:] = sky[:, None, :]

# ---- far city ground (street level) to well past the horizon
if not V2:                          # v2 draws the ground in pieces round its canals (below)
    raster([(-80, -40000, Z_STREET), (-80, 40000, Z_STREET), (-40000, 40000, Z_STREET), (-40000, -40000, Z_STREET)],
           (0, 0, 1), flat(STREET))

# ---- lake in front of the dike
raster([(-3.5, -900, Z_LAKE), (105, -900, Z_LAKE), (105, 900, Z_LAKE), (-3.5, 900, Z_LAKE)], (0, 0, 1),
       toned(flat(LAKE), 0.025, 90.0, 81, 0.01, 20.0) if V2 else flat(LAKE))

# ---- city canal at the dike's inner foot (+2, four metres under the crest), x -50..-80, and its quay wall
raster([(-48, -900, Z_CANAL), (-48, 900, Z_CANAL), (-80, 900, Z_CANAL), (-80, -900, Z_CANAL)], (0, 0, 1),
       toned(flat(FRESH), 0.03, 50.0, 82) if V2 else flat(FRESH))
if not V2:                          # v2 splits the quay at the Lock Canal mouth (below)
    box(-88, -80, -900, 900, 0.0, Z_STREET, {"top": flat(CREST * 0.97), "e": flat(STONE * 1.04)})   # quay wall + walk

# ---- the dike: two bodies either side of the lock chamber (y -21..-7), recesses for the open far leaves
CH_Y0, CH_Y1 = -21.0, -7.0
REC_X = -41.0        # recesses run from here to the inland end (x = -50)
REC_D = 1.0          # recess depth into each chamber wall


def crest_top(Pw, dist, cosang):
    x = Pw[:, 0]
    col = np.empty((len(x), 3), np.float32)
    col[:] = CREST
    col[(x < -4.0) & (x > -9.5)] = CYCLE
    col[(x < -19.0) & (x > -47.5)] = GRASS
    col[(x <= -47.5)] = CREST * 0.95
    return col


def lake_face(Pw, dist, cosang):
    z = Pw[:, 2]
    col = np.empty((len(z), 3), np.float32)
    col[:] = STONE
    col[(z > 0.12) & (z < 1.1)] = SALT
    col[(z > Z_CREST - 0.3)] = STONE * 1.1           # coping
    return col


WALL = flat(STONE * 0.95)
if V2:
    _crest_v1 = crest_top

    def _crest_v2(Pw, dist, cosang):
        """Mown and dry patches in the crest grass (tone only)."""
        col = _crest_v1(Pw, dist, cosang)
        x, y = Pw[:, 0], Pw[:, 1]
        g = (x < -19.0) & (x > -47.5)
        k = 1.0 + 0.05 * vnoise(x, y, 14.0, 91) + 0.03 * vnoise(x, y, 4.0, 92)
        col[g] *= k[g][:, None]
        return col
    _crest_wet = wetted(toned(_crest_v2, 0.02, 25.0, 93), cover=0.05, scale=2.2, seed=94)
    _crest_dry = toned(_crest_v2, 0.02, 25.0, 93)

    def crest_top(Pw, dist, cosang):
        x = Pw[:, 0]
        col = _crest_dry(Pw, dist, cosang)
        paved = (x > -19.0) | (x < -47.5)
        if paved.any():
            col[paved] = _crest_wet(Pw[paved], dist[paved], cosang[paved])
        return col

    def _lake_face_v2(Pw, dist, cosang):
        """Damp line at the water, a salt stain whose top edge wanders and thins out, coping stones of mixed ages."""
        y, z = Pw[:, 1], Pw[:, 2]
        col = np.empty((len(z), 3), np.float32)
        col[:] = STONE
        top = 1.1 + 0.25 * vnoise(y, 0 * y + 3.0, 31.0, 95) + 0.08 * vnoise(y, 0 * y + 3.0, 7.0, 96)
        damp = 0.18 + 0.12 * vnoise(y, 0 * y + 5.0, 19.0, 97)
        s_ = (z > damp) & (z < top)
        a = np.clip((top - z) / 0.35, 0, 1)[s_][:, None]
        col[s_] = STONE[None, :] * (1 - a) + SALT[None, :] * a
        col[z <= damp] = STONE * 0.8
        cop = z > Z_CREST - 0.3
        seg = hash01(np.floor(y / 7.5), 1.0, 98)
        col[cop] = (STONE * 1.1)[None, :] * (0.97 + 0.07 * seg[cop])[:, None]
        return col
    lake_face = toned(_lake_face_v2, 0.03, 26.0, 99, 0.012, 6.0)
# south body
box(REC_X, 0, -900.0, CH_Y0, -1.0, Z_CREST, {"top": crest_top, "e": lake_face, "n": WALL, "s": WALL})
box(-50, REC_X, -900.0, CH_Y0 - REC_D, -1.0, Z_CREST, {"top": crest_top, "n": flat(STONE * 0.88)})
# north body
box(REC_X, 0, CH_Y1, 900.0, -1.0, Z_CREST, {"top": crest_top, "e": lake_face, "n": WALL, "s": WALL})
box(-50, REC_X, CH_Y1 + REC_D, 900.0, -1.0, Z_CREST, {"top": crest_top, "s": flat(STONE * 0.88)})
# low parapet along the lake edge of the crest
for (ya, yb) in [(-900.0, CH_Y0 - 3.0), (CH_Y1 + 3.0, 900.0)]:
    box(-0.6, 0, ya, yb, Z_CREST, Z_CREST + 0.9, {"top": flat(CREST * 1.05), "e": flat(STONE * 1.1),
                                                   "n": flat(STONE), "s": flat(STONE)})

# ---- lock chamber water at canal level (+2), opening into the canal
#      (only inland of the closed near leaves; inside their V the water is the lake's, 0)
_ym = (CH_Y0 + CH_Y1) / 2
VX = -2.6
raster([(0, CH_Y0, Z_CANAL), (VX, _ym, Z_CANAL), (-50, _ym, Z_CANAL), (-50, CH_Y0, Z_CANAL)], (0, 0, 1), flat(FRESH))
raster([(VX, _ym, Z_CANAL), (0, CH_Y1, Z_CANAL), (-50, CH_Y1, Z_CANAL), (-50, _ym, Z_CANAL)], (0, 0, 1), flat(FRESH))
raster([(REC_X, CH_Y0 - REC_D, Z_CANAL), (REC_X, CH_Y1 + REC_D, Z_CANAL), (-50, CH_Y1 + REC_D, Z_CANAL),
        (-50, CH_Y0 - REC_D, Z_CANAL)], (0, 0, 1), flat(FRESH))

# far (city) gate pair OPEN: leaves folded into the recesses, top +3, wet steel showing 1 m over the water
for (ya, yb) in [(CH_Y0 - REC_D + 0.1, CH_Y0 - 0.15), (CH_Y1 + 0.15, CH_Y1 + REC_D - 0.1)]:
    box(-49.6, REC_X - 0.4, ya, yb, Z_SILL, Z_GATE_TOP, {"top": flat(STEEL_TOP), "e": flat(STEEL),
                                                          "n": flat(STEEL), "s": flat(STEEL)})

# near (lake) gate pair CLOSED in the notch of the lake face: two mitre leaves, V apex inland, top +3
gate_th = 0.8
leaves = [((0.0, CH_Y0 + 0.4), (VX, _ym)), ((VX, _ym), (0.0, CH_Y1 - 0.4))]
for (xa_, ya_), (xb_, yb_) in leaves:
    zlo, zhi = Z_SILL, Z_GATE_TOP
    dvec = np.array([xb_ - xa_, yb_ - ya_, 0.0])
    nrm = np.array([dvec[1], -dvec[0], 0.0])
    if nrm[0] < 0:
        nrm = -nrm
    nrm /= np.linalg.norm(nrm)

    def gate_face(Pw, dist, cosang):
        z = Pw[:, 2]
        col = np.empty((len(z), 3), np.float32)
        col[:] = STEEL
        for zb in (1.0, 2.0):
            col[np.abs(z - zb) < 0.1] = STEEL * 1.18
        col[(z > 0.1) & (z < 0.6)] = STEEL * 0.8 + SALT * 0.2
        return col
    raster([(xa_, ya_, zlo), (xb_, yb_, zlo), (xb_, yb_, zhi), (xa_, ya_, zhi)], nrm, gate_face)
    off = -nrm * gate_th
    raster([(xa_, ya_, zhi), (xb_, yb_, zhi), (xb_ + off[0], yb_ + off[1], zhi), (xa_ + off[0], ya_ + off[1], zhi)],
           (0, 0, 1), flat(STEEL_TOP), double=True)
# bare stone mouth walls (gate pockets) rising to the crest either side of the closed leaves
box(-1.4, 0.0, CH_Y0 - 0.01, CH_Y0 + 0.4, -1.0, Z_CREST,
    {"top": flat(CREST), "e": flat(STONE * 1.05), "n": flat(STONE * 0.98)})
box(-1.4, 0.0, CH_Y1 - 0.4, CH_Y1 + 0.01, -1.0, Z_CREST, {"top": flat(CREST), "e": flat(STONE * 1.05)})

# ---- one barge under plain canvas in the chamber (bow away, toward the city), stern just inland of
#      the truss; canvas top +4.9, 0.7 m under the deck underside (+5.6). No tug.
box(-41.0, -11.0, -18.2, -9.8, 1.4, 3.0, {"top": flat(HULL * 1.2), "e": flat(HULL), "n": flat(HULL), "s": flat(HULL)})
box(-39.5, -12.5, -17.6, -10.4, 3.0, 4.9, {"top": flat(CANVAS), "e": flat(CANVAS * 0.95),
                                            "n": flat(CANVAS * 0.9), "s": flat(CANVAS * 0.9)})

# ---- fixed steel through truss carrying the cycleway over the chamber at crest level
DX0, DX1 = -9.5, -4.0               # deck x range (the cycleway line)
# square stone piers on the chamber walls, standing proud into the chamber from the water to the crest
PIER_P = 1.1
box(DX0 - 0.6, DX1 + 0.6, CH_Y0, CH_Y0 + PIER_P, Z_CANAL - 0.5, Z_CREST,
    {"top": flat(PIER * 1.05), "e": flat(PIER), "n": flat(PIER * 0.93)})
box(DX0 - 0.6, DX1 + 0.6, CH_Y1 - PIER_P, CH_Y1, Z_CANAL - 0.5, Z_CREST,
    {"top": flat(PIER * 1.05), "e": flat(PIER), "s": flat(PIER * 0.93)})
SPAN = [_ym - 8.5, _ym + 8.5]       # about 17 m between bearings, on the chamber walls
raster([(DX0, SPAN[0], Z_DECK + 0.02), (DX1, SPAN[0], Z_DECK + 0.02), (DX1, SPAN[1], Z_DECK + 0.02),
        (DX0, SPAN[1], Z_DECK + 0.02)], (0, 0, 1), flat(CYCLE))
raster([(DX1, CH_Y0 + PIER_P, Z_DECK_UNDER), (DX1, CH_Y1 - PIER_P, Z_DECK_UNDER), (DX1, CH_Y1 - PIER_P, Z_DECK),
        (DX1, CH_Y0 + PIER_P, Z_DECK)], (1, 0, 0), flat(TRUSS * 0.85))          # deck edge, 0.4 m
raster([(DX0, CH_Y0 + PIER_P, Z_DECK_UNDER), (DX1, CH_Y0 + PIER_P, Z_DECK_UNDER), (DX1, CH_Y1 - PIER_P, Z_DECK_UNDER),
        (DX0, CH_Y1 - PIER_P, Z_DECK_UNDER)], (0, 0, -1), flat(TRUSS * 0.7))   # underside (seen only from below)


def member_pts(p, q, wdt):
    (y0_, z0_), (y1_, z1_) = p, q
    dy_, dz_ = y1_ - y0_, z1_ - z0_
    ln = math.hypot(dy_, dz_)
    ny, nz = -dz_ / ln * wdt / 2, dy_ / ln * wdt / 2
    return [(y0_ + ny, z0_ + nz), (y1_ + ny, z1_ + nz), (y1_ - ny, z1_ - nz), (y0_ - ny, z0_ - nz)]


ZB_ = Z_DECK + 0.2          # bottom chord centre line (a little over the deck)
npan = 6
ys_ = np.linspace(SPAN[0], SPAN[1], npan + 1)
for xp in (DX1 + 0.15, DX0 - 0.15):
    mem = [((SPAN[0], ZB_), (SPAN[1], ZB_), 0.45), ((SPAN[0] + 0.3, Z_TRUSS_TOP), (SPAN[1] - 0.3, Z_TRUSS_TOP), 0.4),
           ((SPAN[0], ZB_), (SPAN[0] + 0.3, Z_TRUSS_TOP), 0.42), ((SPAN[1], ZB_), (SPAN[1] - 0.3, Z_TRUSS_TOP), 0.42)]
    for i in range(npan):
        a, b = ys_[i], ys_[i + 1]
        if i % 2 == 0:
            mem.append(((a, ZB_), (b, Z_TRUSS_TOP), 0.3))
        else:
            mem.append(((a, Z_TRUSS_TOP), (b, ZB_), 0.3))
    for p, q, wd_ in mem:
        billboard_x(xp, member_pts(p, q, wd_), flat(TRUSS if xp > DX0 else TRUSS * 0.85), shade=0.82)
# top lateral bracing (seen from above as a light ladder)
for yy in np.linspace(SPAN[0] + 1.5, SPAN[1] - 1.5, 5):
    raster([(DX0 - 0.15, yy - 0.12, Z_TRUSS_TOP), (DX1 + 0.15, yy - 0.12, Z_TRUSS_TOP),
            (DX1 + 0.15, yy + 0.12, Z_TRUSS_TOP), (DX0 - 0.15, yy + 0.12, Z_TRUSS_TOP)], (0, 0, 1), flat(TRUSS),
           double=True)


# ---- long low red halls with flat solar roofs on the dike, left (south) of the lock
def hall_roof(edge):
    xa, xb, ya, yb = edge

    def f(Pw, dist, cosang):
        x, y = Pw[:, 0], Pw[:, 1]
        col = np.empty((len(x), 3), np.float32)
        col[:] = SOLAR
        gap = (x - np.floor(x / 2.6) * 2.6) > 2.1
        col[gap] = c(150, 146, 140)
        rim = np.minimum(np.minimum(x - xa, xb - x), np.minimum(y - ya, yb - y)) < 1.0
        col[rim] = HALL_RED * 0.95
        return col
    return f


HR = HALL_RED * 0.95 if V2 else HALL_RED                          # v2: the 1860s pump halls, an older red
_hw = (lambda m: toned(m, 0.035, 18.0, 101)) if V2 else (lambda m: m)
for (ya, yb, hh) in [(-57.0, -31.0, 7.2), (-122.0, -64.0, 7.2)]:     # two halls, both in frame
    xa, xb = -45.0, -21.0
    box(xa, xb, ya, yb, Z_CREST, Z_CREST + hh, {
        "top": hall_roof((xa, xb, ya, yb)),
        "e": _hw(facade(HR, Z_CREST, hh, (0, 1, 0), ya, yb - ya, "hall")),
        "n": _hw(facade(HR, Z_CREST, hh, (-1, 0, 0), -xb, xb - xa, "hall")),
        "s": _hw(facade(HR, Z_CREST, hh, (1, 0, 0), xa, xb - xa, "hall"))})

# ---- ahuejote row: tall columnar trees, uneven spacing, one gap; none over the chamber
TREE_X = -13.5


def tree_mat(zb, ht):
    def f(Pw, dist, cosang):
        z = Pw[:, 2]
        k = np.clip((z - zb) / ht, 0, 1)[:, None]
        return c(84, 102, 66)[None, :] * (1 - k) + c(118, 136, 90)[None, :] * k
    return f


_TV = random.Random(77)


def _tt(m):
    """v2: each ahuejote a slightly different green (tone only)."""
    if not V2:
        return m
    k = _TV.uniform(0.88, 1.05)
    return lambda P_, d_, ca_: m(P_, d_, ca_) * k


ty = -128.0
while ty < 140.0:
    step = rng.uniform(7.0, 13.5)
    ty += step
    if CH_Y0 - 5 < ty < CH_Y1 + 5:      # no tree in the lock opening
        continue
    if 38.0 < ty < 58.0:                # the one gap
        continue
    ht = rng.uniform(14.0, 19.0)
    wd = rng.uniform(2.6, 3.6)
    zb = Z_CREST
    billboard_x(TREE_X - 0.3, [(ty - 0.22, zb), (ty + 0.22, zb), (ty + 0.22, zb + 2.6), (ty - 0.22, zb + 2.6)],
                flat(c(70, 62, 52)), shade=0.85)
    billboard_x(TREE_X, ellipse_pts(ty + rng.uniform(-0.3, 0.3), zb + 1.6 + ht / 2, wd / 2, ht / 2, 24, 0.35),
                _tt(tree_mat(zb + 1.6, ht)), shade=0.92)

# ---- figures as specks: cyclists on the cycleway, four workers on the crest
FIG = [c(92, 108, 76), c(58, 62, 98), c(120, 92, 78), c(150, 140, 120), c(70, 74, 80)]


def person(xp, yp, hgt=1.72, colr=None, z0=Z_CREST):
    colr = FIG[1] if colr is None else colr
    pts = ellipse_pts(yp, z0 + hgt / 2, 0.27, hgt / 2, 14)
    billboard_x(xp, pts, flat(colr), shade=0.9)
    billboard_x(xp + 0.02, ellipse_pts(yp, z0 + hgt - 0.13, 0.12, 0.14, 10), flat(c(92, 66, 52)), shade=0.95)


def cyclist(xp, yp, colr, z0=Z_CREST):
    for wy in (yp - 0.55, yp + 0.55):
        billboard_x(xp, ellipse_pts(wy, z0 + 0.34, 0.34, 0.34, 12), flat(c(40, 40, 42)), shade=0.9)
    billboard_x(xp - 0.01, ellipse_pts(yp, z0 + 1.05, 0.25, 0.55, 12), flat(colr), shade=0.9)
    billboard_x(xp - 0.02, ellipse_pts(yp + 0.12, z0 + 1.62, 0.11, 0.13, 10), flat(c(92, 66, 52)), shade=0.95)


cyclist(-6.0, -63.0, FIG[2])
cyclist(-7.6, 24.0, FIG[4])
cyclist(-6.2, 77.0, FIG[3])
cyclist(-6.8, CH_Y0 + 4.0, FIG[0], z0=Z_DECK)          # one on the truss deck
person(-11.2, 11.5, 1.75, FIG[0])
person(-11.0, 12.6, 1.66, FIG[1])
person(-10.8, 33.0, 1.78, FIG[1])
person(-11.5, 66.0, 1.10, FIG[0])                 # kneeling

# ---- small work boat moored at the lake face
box(1.0, 4.6, 31.0, 42.0, -0.2, 1.0, {"top": flat(c(120, 116, 108)), "e": flat(HULL), "n": flat(HULL), "s": flat(HULL)})
box(1.8, 3.9, 33.0, 37.2, 1.0, 3.1, {"top": flat(c(150, 150, 148)), "e": flat(CREAM_CAB),
                                     "n": flat(CREAM_CAB * 0.95), "s": flat(CREAM_CAB * 0.95)})

# ---- city: canal-front wall of courtyard blocks, then the same carpet to the haze
T2_H = 4.5 + 8 * 3.3 + 1.4          # ground floor (arcade) + EIGHT window rows + parapet = 32.3 m, every block
FRONT_X = -88.0
FAR_X = -9000.0
grng = random.Random(1325)

# irregular grid: block widths (north-south) and row depths (east-west) vary, streets 10-16 m
YCUTS = []                           # (ya, yb) of each block column, shared by all rows
yy = -20000.0
while yy < 20000.0:
    bw = grng.choice([68.0, 76.0, 84.0, 92.0, 100.0, 110.0, 118.0]) + grng.uniform(-3, 3)
    YCUTS.append((yy, yy + bw))
    yy += bw + grng.uniform(10.0, 16.0)
XROWS = []                           # (xa, xb) of each row, front row first
xx = FRONT_X
while xx > FAR_X + FRONT_X:
    bd = grng.choice([78.0, 86.0, 92.0, 98.0, 104.0]) + grng.uniform(-3, 3)
    XROWS.append((xx - bd, xx))
    xx -= bd + grng.uniform(10.0, 16.0)


def pick_tones(nrow, ncol, r):
    """Tone per block: reds and creams in many shades, no two neighbours alike, turquoise rare and
    never twice in a 3x3 neighbourhood."""
    tone = {}
    for i in range(nrow):
        for j in range(ncol):
            nb = [tone.get((i + di, j + dj)) for di in (-1, 0, 1) for dj in (-1, 0, 1) if (di, dj) != (0, 0)]
            turq_near = any(t is not None and t[0] == "t" for t in nb)
            u = r.random()
            if u < 0.10 and not turq_near:
                fam, pal = "t", BLOCK_TURQ
            elif u < 0.52:
                fam, pal = "c", BLOCK_CREAM
            else:
                fam, pal = "r", BLOCK_RED
            k = r.randrange(len(pal))
            left, up = tone.get((i, j - 1)), tone.get((i - 1, j))
            for _ in range(6):
                if (fam, k) not in (left, up):
                    break
                k = r.randrange(len(pal))
            tone[(i, j)] = (fam, k)
    pals = {"t": BLOCK_TURQ, "c": BLOCK_CREAM, "r": BLOCK_RED}
    return {key: pals[f][k] for key, (f, k) in tone.items()}


TONES = pick_tones(len(XROWS), len(YCUTS), random.Random(1449))

# ---- tower clusters: irregular scatter (Poisson-like, spacing 650-1300 m, no rows), 7-10 towers each,
#      free-standing in the fabric, 65-125 m between neighbours; the nearest cluster sits just inside
#      the top edge (about 1.2 km out) and mixes red, cream and one turquoise
crng = random.Random(1520)
CENTRES = [(-1200.0, 170.0)]
tries = 0
while tries < 20000:
    tries += 1
    cx_ = crng.uniform(-9000.0, -1400.0)
    d = CAM[0] - cx_
    cy_ = crng.uniform(-1, 1) * (d * math.tan(math.radians(28.5)) + 300.0)
    rmin = crng.uniform(850.0, 1700.0)
    if all(math.hypot(cx_ - a, cy_ - b) > rmin for a, b in CENTRES):
        CENTRES.append((cx_, cy_))
clusters = [(cx_, cy_, 7 if k == 0 else crng.randint(7, 10), k) for k, (cx_, cy_) in enumerate(CENTRES)]


def tower_extent(xc, yc, wdt, storeys):
    """Screen x-range, top y and depth of a tower box."""
    hgt = storeys * 3.3 + 1.2
    pts = np.array([(xc + sx * wdt / 2, yc + sy * wdt / 2, z) for sx in (-1, 1) for sy in (-1, 1)
                    for z in (Z_STREET, Z_STREET + hgt)]) - CAM
    dz = pts @ FWD
    pxs = CX + FPX * (pts @ RIGHT) / dz
    pys = CY + FPX * (pts @ DOWN) / dz
    return pxs.min(), pxs.max(), pys.min(), float(np.mean(dz))


def sliver(e_near, e_far):
    """True when the farther tower would show only as a sliver or a cap beside/above the nearer one:
    that reads as a two-tone or a stepped (set-back) tower, both banned by the city kit."""
    a, b = e_far[0], e_far[1]
    ov = min(b, e_near[1]) - max(a, e_near[0])
    return ov > 0 and ((b - a) - ov) < 0.7 * (b - a)


def clash(e1, e2):
    """Two towers whose silhouettes nearly touch read as one two-tone mass, and a far one showing
    only as a sliver or a cap reads as a set-back: both are banned (city kit). Clear gaps, or an
    overlap that still shows most of the farther tower with a clean step between the edges, pass."""
    near, far = (e1, e2) if e1[3] <= e2[3] else (e2, e1)
    wmin = min(e1[1] - e1[0], e2[1] - e2[0])
    gap = max(far[0] - near[1], near[0] - far[1])
    if near[3] < 3000.0:                      # within 3 km: no overlaps, a clear gap between towers
        return gap < 0.1 * wmin
    if abs(gap) < 0.2 * wmin:                 # edges (nearly) coincide: one mass in two tones
        return True
    if abs(far[0] - near[0]) < 0.2 * wmin or abs(far[1] - near[1]) < 0.2 * wmin:
        return True                           # flush side: reads as a set-back cap
    return sliver(near, far)


TOWERS = []          # (xc, yc, wdt, storeys, skin, extent)
for (cxc, cyc, nt, k) in clusters:
    mine = []
    tries = 0
    while len(mine) < nt and tries < 6000:
        tries += 1
        rr = (160.0 if k == 0 else 190.0) * math.sqrt(crng.random())
        th = crng.uniform(0, 2 * math.pi)
        xc, yc = cxc + rr * math.cos(th), cyc + rr * math.sin(th)

        if xc > FRONT_X - 3 * 110.0:          # never in the canal-front rows
            continue
        if mine:
            dmin = min(math.hypot(xc - t[0], yc - t[1]) for t in mine)
            if dmin < 60.0 or dmin > 125.0:
                continue
        storeys = crng.randint(28, 35)
        hgt = storeys * 3.3
        # about three and a half times as tall as wide (a 32 m carpet hides the lowest third)
        wdt = max(25.0, min(34.0, hgt / 3.5 * crng.uniform(0.95, 1.05)))
        e = tower_extent(xc, yc, wdt, storeys)
        if e[2] < 0.03 * H:                   # keep every tower top clearly inside the frame
            continue
        if any(clash(e, t[5]) for t in TOWERS + mine):
            continue
        mine.append((xc, yc, wdt, storeys, None, e))
    mine.sort(key=lambda t: t[1])
    if k == 0:
        # nearest cluster: a deliberate mix, reds in different shades, creams, one turquoise
        n = len(mine)
        fams = ["r"] * n
        idx = list(range(n))
        crng.shuffle(idx)
        for q in idx[:max(2, n * 3 // 8)]:
            fams[q] = "c"
        fams[idx[-1]] = "t"
        reds = list(TOWER_RED)
        crng.shuffle(reds)
        for i, t in enumerate(mine):
            if fams[i] == "t":
                skin = TOWER_TURQ[0]
            elif fams[i] == "c":
                skin = TOWER_CREAM[i % len(TOWER_CREAM)]
            else:
                skin = reds[i % len(reds)]
            TOWERS.append((t[0], t[1], t[2], t[3], skin, t[5]))
        continue
    # others: mostly red (neighbours in different shades), at most one turquoise and two or three cream
    n_turq = n_cream = 0
    max_cream = crng.choice([1, 2, 3])
    p_turq = crng.choice([0.0, 0.12, 0.2])
    for i, t in enumerate(mine):
        u = crng.random()
        if u < p_turq and n_turq < 1:
            skin = crng.choice(TOWER_TURQ)
            n_turq += 1
        elif u > 0.66 and n_cream < max_cream:
            skin = crng.choice(TOWER_CREAM)
            n_cream += 1
        else:
            skin = TOWER_RED[(i + k) % len(TOWER_RED)]
        TOWERS.append((t[0], t[1], t[2], t[3], skin, t[5]))

# ---- the courtyard-block carpet, front row first
brng = random.Random(1449)
NEAR_COURT = 1500.0
for i, (xa, xb) in enumerate(XROWS if not V2 else []):
    dist = CAM[0] - xb
    for j, (ya, yb) in enumerate(YCUTS):
        if not (in_view(xb, ya) or in_view(xb, yb)):
            continue
        t2_block(xa, xb, ya, yb, T2_H, TONES[(i, j)], random.Random(i * 100003 + j),
                 near=dist < NEAR_COURT, arcade_east=(i == 0))

for (xc, yc, wdt, storeys, skin, _) in (TOWERS if not V2 else []):
    tower(xc, yc, wdt, storeys, skin)


# ================================================================= v2: the city in layers, and the life layer
if V2:
    LG = random.Random(1720)              # layout of the v2 city (the 1720s reclamation grid)
    LOCK_Y = _ym                          # the Lock Canal runs inland on the lock's axis
    WAT0, WAT1 = LOCK_Y - 7.0, LOCK_Y + 7.0          # 14 m of water
    CL0, CL1 = WAT0 - 5.0, WAT1 + 5.0               # 5 m walks either side
    # block columns (north-south widths): a few per cent of jitter on the 1720s cell sizes, streets 10-16 m
    COLS = []
    yy = CL1
    while yy < 20000.0:
        bw = LG.choice([68.0, 76.0, 84.0, 92.0, 100.0, 110.0, 118.0]) * LG.uniform(0.97, 1.03)
        COLS.append((yy, yy + bw))
        yy += bw + LG.uniform(10.0, 16.0)
    yy = CL0
    while yy > -20000.0:
        bw = LG.choice([68.0, 76.0, 84.0, 92.0, 100.0, 110.0, 118.0]) * LG.uniform(0.97, 1.03)
        COLS.append((yy - bw, yy))
        yy -= bw + LG.uniform(10.0, 16.0)
    COLS.sort()
    # block rows (east-west depths), front row first; the old shore canal (1519 east shore of Tlatelolco) 1.4 km in
    ROWS2 = []
    SHORE = None
    xx = FRONT_X
    while xx > FAR_X + FRONT_X:
        if SHORE is None and xx < -1380.0:
            SHORE = (xx - 32.0, xx)
            xx -= 32.0
            continue
        bd = LG.choice([78.0, 86.0, 92.0, 98.0, 104.0]) * LG.uniform(0.97, 1.03)
        ROWS2.append((xx - bd, xx))
        xx -= bd + LG.uniform(10.0, 16.0)
    SH_MID = (SHORE[0] + SHORE[1]) / 2.0
    SH_W0, SH_W1 = SH_MID - 8.0, SH_MID + 8.0        # 16 m of water in a 32 m corridor

    # ---- ground: streets at +4, cut by the Lock Canal and the shore canal (water +2, stone walls to the walks)
    GROUND = wetted(toned(flat(STREET), 0.03, 30.0, 21, 0.015, 7.0), cover=0.035, scale=2.6, seed=31)
    WATER = toned(flat(FRESH), 0.03, 50.0, 41, 0.0, 9.0)
    QWALL = toned(flat(STONE * 0.92), 0.04, 12.0, 43)

    def gquad(x0, x1, y0, y1, z=Z_STREET, mat=None):
        raster([(x0, y0, z), (x0, y1, z), (x1, y1, z), (x1, y0, z)], (0, 0, 1), mat or GROUND)

    gquad(-80.0, SHORE[1], -40000.0, WAT0)
    gquad(-80.0, SHORE[1], WAT1, 40000.0)
    gquad(SH_W1, SHORE[1], -40000.0, WAT0)
    gquad(SH_W1, SHORE[1], WAT1, 40000.0)
    gquad(SHORE[0], SH_W0, -40000.0, 40000.0)
    gquad(-40000.0, SHORE[0], -40000.0, 40000.0)
    gquad(-80.0, SH_W1, WAT0, WAT1, z=Z_CANAL, mat=WATER)                       # Lock Canal water
    gquad(SH_W0, SH_W1, -40000.0, 40000.0, z=Z_CANAL, mat=WATER)                # shore canal water
    raster([(-80.0, WAT0, Z_CANAL), (SH_W1, WAT0, Z_CANAL), (SH_W1, WAT0, Z_STREET), (-80.0, WAT0, Z_STREET)],
           (0, 1, 0), QWALL)                                                     # south wall of the Lock Canal
    raster([(-80.0, WAT1, Z_CANAL), (SH_W1, WAT1, Z_CANAL), (SH_W1, WAT1, Z_STREET), (-80.0, WAT1, Z_STREET)],
           (0, -1, 0), QWALL)
    raster([(SH_W0, -40000.0, Z_CANAL), (SH_W0, 40000.0, Z_CANAL), (SH_W0, 40000.0, Z_STREET),
            (SH_W0, -40000.0, Z_STREET)], (1, 0, 0), QWALL)                       # west wall of the shore canal

    # ---- the quay walk along the dike-foot canal, split at the Lock Canal mouth, and the old bridge over the mouth
    QUAY = wetted(toned(flat(CREST * 0.97), 0.035, 18.0, 51, 0.015, 5.0), cover=0.05, scale=2.2, seed=52)
    QFACE = toned(flat(STONE * 1.04), 0.04, 14.0, 53)
    box(-88, -80, -900, WAT0, 0.0, Z_STREET, {"top": QUAY, "e": QFACE, "n": QFACE})
    box(-88, -80, WAT1, 900, 0.0, Z_STREET, {"top": QUAY, "e": QFACE, "s": QFACE})
    BR = toned(flat(c(150, 146, 138)), 0.04, 6.0, 55)
    box(-88.5, -79.5, WAT0 - 1.0, WAT1 + 1.0, 5.5, 5.95, {"top": BR, "e": flat(c(132, 128, 120)), "n": BR, "s": BR})

    def ramp(x0, x1, ylow, yhigh, zlow, zhigh, mat):
        raster([(x0, ylow, zlow), (x1, ylow, zlow), (x1, yhigh, zhigh), (x0, yhigh, zhigh)],
               (0, -(zhigh - zlow), (yhigh - ylow)) if yhigh > ylow else (0, (zhigh - zlow), (ylow - yhigh)), mat,
               double=True)
        raster([(x1, ylow, zlow), (x1, yhigh, zhigh), (x1, yhigh, zlow)], (1, 0, 0), flat(c(132, 128, 120)))

    ramp(-88.5, -79.5, WAT0 - 8.0, WAT0 - 1.0, Z_STREET, 5.95, BR)
    ramp(-88.5, -79.5, WAT1 + 8.0, WAT1 + 1.0, Z_STREET, 5.95, BR)
    # old lintel bridges where the north-south streets cross the Lock Canal (flat decks, 3.5 m over the water)
    for k in range(len(ROWS2) - 1):
        gx1, gx0 = ROWS2[k][0], ROWS2[k + 1][1]
        if gx1 <= SHORE[1] + 1.0:
            break
        box(gx0 + 0.5, gx1 - 0.5, WAT0 - 0.8, WAT1 + 0.8, 5.5, 5.95, {"top": BR, "e": flat(c(132, 128, 120)),
                                                                      "n": BR, "s": BR})
        ramp(gx0 + 0.5, gx1 - 0.5, WAT0 - 4.8, WAT0 - 0.8, Z_STREET, 5.95, BR)     # steps up from the walks
        ramp(gx0 + 0.5, gx1 - 0.5, WAT1 + 4.8, WAT1 + 0.8, Z_STREET, 5.95, BR)

    # ---- which era each block belongs to (city kit section 9, table A)
    POCKETS = [(-420.0, 260.0, 120.0), (-780.0, -360.0, 130.0), (-1150.0, 480.0, 140.0), (-2350.0, -200.0, 170.0),
               (-3900.0, 900.0, 220.0), (-600.0, -1100.0, 140.0), (-2600.0, 1500.0, 200.0)]
    ER = random.Random(1923)

    def era_of(i, xa, xb, ya, yb):
        if i == 0:
            return "front"
        cx_, cy_ = (xa + xb) / 2.0, (ya + yb) / 2.0
        u = ER.random()
        near_lock = abs(cy_ - LOCK_Y) < 180.0 and cx_ > -560.0
        near_shore = min(abs(xa - SHORE[1]), abs(xb - SHORE[0])) < 20.0
        in_pocket = any(math.hypot(cx_ - px_, cy_ - py_) < pr_ for px_, py_, pr_ in POCKETS)
        if (near_lock and u < 0.5) or (near_shore and u < 0.55) or in_pocket:
            return "her"
        if u > 0.87:
            return "new"
        return "deco"

    def pick_skin(fam_probs, pal, turq_ok, r):
        u = r.random()
        if u < fam_probs[0] and turq_ok:
            fam = "t"
        elif u < fam_probs[0] + fam_probs[1]:
            fam = "c"
        else:
            fam = "r"
        return fam, r.choice(pal[fam]) * r.uniform(0.97, 1.03)

    def t2_v2(xa, xb, ya, yb, skin, rb, nrows=8, near=True, arcade_east=False, dark_h=8.1, bays=None, winh=None,
              wd=(14.0, 22.0), garden=(0.55, 0.9), solar=(0.04, 0.2), tone_amp=0.025, items=True, tree_scale=1.0):
        """Courtyard block of one era: same grammar as t2_block, its own row count, base, bays and roof."""
        z0 = Z_STREET
        height = 4.5 + nrows * 3.3 + 1.4
        z1 = z0 + height
        bay = rb.choice(bays or [2.8, 3.0, 3.2, 3.5, 3.8, 4.2])
        win = min(bay - 1.2, rb.uniform(1.2, 1.7))
        win_h = rb.choice(winh or [1.3, 1.6, 1.9])
        roof = dict(garden=rb.uniform(*garden), solar=rb.uniform(*solar), cell=rb.uniform(7.0, 16.0),
                    seed=rb.randint(0, 999))
        arc = dict(arc_pp=rb.choice([3.6, 4.2, 5.0, 6.0, 7.2]), arc_pier=rb.uniform(0.8, 1.6), arc_h=rb.uniform(3.4, 4.0))
        ts = rb.randint(0, 9999)

        def fc(tv, u0, w_, arcade=False):
            return toned(facade(skin, z0, height, tv, u0, w_, "t2", arcade=arcade, bay=bay, win=win, win_h=win_h,
                                nrows=nrows, dark_h=dark_h, **arc), tone_amp, 34.0, ts, 0.010, 8.0)

        def faces(bx0, bx1, by0, by1):
            return {"top": roof_mat_v2((bx0, bx1, by0, by1), **roof),
                    "e": fc((0, 1, 0), by0, by1 - by0, arcade=arcade_east and bx1 == xb),
                    "n": fc((-1, 0, 0), -bx1, bx1 - bx0), "s": fc((1, 0, 0), bx0, bx1 - bx0), "w": None}
        if not near:
            box(xa, xb, ya, yb, z0, z1, faces(xa, xb, ya, yb))
            return z1
        w_ = rb.uniform(*wd)
        w_ = min(w_, (xb - xa) / 2.0 - 4.0, (yb - ya) / 2.0 - 4.0)
        if w_ < 7.0:                                           # small heritage cell: one solid house round a light well
            box(xa, xb, ya, yb, z0, z1, faces(xa, xb, ya, yb))
        else:
            paved = rb.random() < 0.3
            court_col = c(176, 168, 152) if paved else GARDEN * rb.uniform(0.85, 1.0)
            raster([(xa + w_, ya + w_, z0 + 0.05), (xb - w_, ya + w_, z0 + 0.05), (xb - w_, yb - w_, z0 + 0.05),
                    (xa + w_, yb - w_, z0 + 0.05)], (0, 0, 1), flat(court_col))
            box(xa, xa + w_, ya, yb, z0, z1, faces(xa, xa + w_, ya, yb))
            box(xa + w_, xb - w_, ya, ya + w_, z0, z1, faces(xa + w_, xb - w_, ya, ya + w_))
            box(xa + w_, xb - w_, yb - w_, yb, z0, z1, faces(xa + w_, xb - w_, yb - w_, yb))
            box(xb - w_, xb, ya, yb, z0, z1, faces(xb - w_, xb, ya, yb))
            for _ in range(rb.randint(1, 4)):                 # court trees
                ty_ = rb.uniform(ya + w_ + 3, max(ya + w_ + 3.1, yb - w_ - 3))
                tx_ = rb.uniform(xa + w_ + 3, max(xa + w_ + 3.1, xb - w_ - 3))
                th_ = min(rb.uniform(height * 0.55, height * 0.95) * tree_scale, height + 3.0)
                tw_ = rb.uniform(6, 10) * min(tree_scale, 1.25)
                billboard_x(tx_, ellipse_pts(ty_, z0 + th_ / 2 + 1, tw_ / 2, th_ / 2, 18, 0.1),
                            flat(TREE_DARK * rb.uniform(0.9, 1.06)), shade=0.9)
        if not items:
            return z1
        dcam = CAM[0] - xb
        # roof furniture: stucco cisterns, laundry, pergolas, roof trees; only where a roof shows them (< 900 m)
        if dcam < 900.0:
            for _ in range(rb.choice([0, 1, 1, 2, 3])):
                cx_ = rb.uniform(xa + 2.0, xa + 9.0) if rb.random() < 0.5 else rb.uniform(xb - 9.0, xb - 2.0)
                cy_ = rb.uniform(ya + 3.0, yb - 5.0)
                s_ = rb.uniform(1.8, 2.6)
                box(cx_, cx_ + s_, cy_, cy_ + s_, z1, z1 + rb.uniform(1.6, 2.2),
                    {"top": flat(c(204, 196, 180)), "e": flat(c(198, 190, 174)), "n": flat(c(186, 178, 164)),
                     "s": flat(c(186, 178, 164))})
            if rb.random() < 0.4:                            # one laundry line on the roof (cloths 0.5-0.8 m)
                lx = rb.uniform(xb - 10.0, xb - 3.0)
                ly = rb.uniform(ya + 6.0, yb - 14.0)
                for q in range(rb.randint(3, 6)):
                    cw_ = rb.uniform(0.5, 0.8)
                    ch_ = rb.uniform(0.6, 1.1)
                    yq = ly + q * rb.uniform(0.9, 1.4)
                    billboard_x(lx, [(yq, z1 + 2.0 - ch_), (yq + cw_, z1 + 2.0 - ch_), (yq + cw_, z1 + 2.0),
                                     (yq, z1 + 2.0)], flat(rb.choice(CLOTH)), shade=0.92)
            if rb.random() < 0.18:
                px0 = rb.uniform(xa + 2, xa + 8)
                py0 = rb.uniform(ya + 4, yb - 20)
                box(px0, px0 + 6, py0, py0 + rb.uniform(9, 15), z1 + 2.4, z1 + 2.6,
                    {"top": flat(c(176, 170, 158)), "e": flat(c(150, 144, 134))})
            if rb.random() < 0.5:
                for _ in range(rb.randint(1, 5)):
                    tx_ = rb.uniform(xa + 2, xb - 2) if rb.random() < 0.5 else rb.choice([xa + 3.5, xb - 3.5])
                    ty_ = rb.uniform(ya + 3, yb - 3)
                    th_ = rb.uniform(2.5, 4.8)
                    billboard_x(tx_, ellipse_pts(ty_, z1 + th_ / 2, rb.uniform(1.5, 2.8), th_ / 2, 14),
                                flat(TREE_LIGHT * rb.uniform(0.82, 1.0)), shade=0.92)
        return z1

    # ---- draw the carpet, era by era
    turq_at = set()
    NEAR_COURT2 = 1500.0
    for i, (xa, xb) in enumerate(ROWS2):
        dist_ = CAM[0] - xb
        for j, (ya, yb) in enumerate(COLS):
            if not (in_view(xb, ya) or in_view(xb, yb)):
                continue
            rb = random.Random(i * 100003 + j * 7 + 17)
            if xb <= SHORE[0] + 0.1 and abs(ya - CL1) < 0.01:
                ya = CL0 + 12.0               # west of the shore canal the corridor is an ordinary 12 m street
            era = era_of(i, xa, xb, ya, yb)
            turq_ok = not any((i + di, j + dj) in turq_at for di in (-1, 0, 1) for dj in (-1, 0, 1))
            near = dist_ < NEAR_COURT2
            if era == "front":
                if abs(ya - CL1) < 0.01:
                    # the 1720s Lock-keepers' Hall: the one heritage building in the quay front, beside the Lock Canal
                    hx0, hy1 = -88.0 - 30.0, ya + min(52.0, yb - ya)
                    HC = c(222, 212, 190) * rb.uniform(0.97, 1.0)
                    hm = toned(facade(HC, Z_STREET, 10.0, (0, 1, 0), ya, hy1 - ya, "hall"), 0.035, 20.0, 61)
                    box(hx0, -88.0, ya, hy1, Z_STREET, Z_STREET + 10.0, {
                        "top": toned(flat(GARDEN * 0.95), 0.07, 9.0, 62, 0.04, 3.0),   # T4: one planted roof
                        "e": hm, "s": toned(facade(HC, Z_STREET, 10.0, (1, 0, 0), hx0, 30.0, "hall"), 0.035, 20.0, 63),
                        "n": toned(facade(HC, Z_STREET, 10.0, (-1, 0, 0), 88.0, 30.0, "hall"), 0.035, 20.0, 64)})
                    box(hx0 - 0.5, -88.0 + 0.5, ya - 0.5, hy1 + 0.5, Z_STREET, Z_STREET + 0.6,
                        {"e": flat(TEZ * 1.05), "s": flat(TEZ), "n": flat(TEZ)})          # low plain stone plinth
                    # behind the hall, a Dike Quarter heritage court (4 storeys) fills the rest of its plot
                    fam, skin = pick_skin((0.05, 0.5), HER_PAL, False, rb)
                    t2_v2(xa, hx0 - 7.0, ya, hy1, skin, rb, nrows=3, dark_h=4.5, wd=(9.0, 11.0), garden=(0.5, 0.8),
                          solar=(0.0, 0.06), tone_amp=0.035, tree_scale=1.3)
                    # the rest of the column is quay front again, eight rows like every other front block
                    if yb - hy1 > 30.0:
                        fam, skin = pick_skin((0.0, 0.5), STD_PAL, False, rb)
                        t2_v2(xa, xb, hy1 + 8.0, yb, skin, rb, nrows=8, near=near, arcade_east=True)
                    continue
                fam, skin = pick_skin((0.11, 0.42), STD_PAL, turq_ok, rb)
                t2_v2(xa, xb, ya, yb, skin, rb, nrows=8, near=near, arcade_east=True)
            elif era == "deco":
                fam, skin = pick_skin((0.07, 0.45), STD_PAL, turq_ok, rb)
                t2_v2(xa, xb, ya, yb, skin * 0.985, rb, nrows=rb.choice([6, 7]), near=near, bays=[3.5, 3.8, 4.2],
                      winh=[1.9], tone_amp=0.03)
            elif era == "new":
                fam, skin = pick_skin((0.25, 0.3), NEW_PAL, turq_ok, rb)
                t2_v2(xa, xb, ya, yb, skin, rb, nrows=rb.choice([9, 10]), near=near, garden=(0.3, 0.55),
                      solar=(0.25, 0.4), tone_amp=0.015)
            else:   # heritage: the block cut into small house cells by 6-8 m lanes, 4 storeys, faded lime-wash
                nx = 2 if (xb - xa) > 70 else 1
                ny = max(1, int(round((yb - ya) / 46.0)))
                lane = rb.uniform(6.0, 8.0)
                cw_x = ((xb - xa) - (nx - 1) * lane) / nx
                cw_y = ((yb - ya) - (ny - 1) * lane) / ny
                fam = None
                for p in range(nx):
                    for q in range(ny):
                        cx0 = xa + p * (cw_x + lane)
                        cy0 = ya + q * (cw_y + lane)
                        fam, skin = pick_skin((0.04, 0.5), HER_PAL, turq_ok and fam != "t", rb)
                        t2_v2(cx0, cx0 + cw_x, cy0, cy0 + cw_y, skin, rb, nrows=3, near=near, dark_h=4.5,
                              wd=(8.0, 11.0), garden=(0.5, 0.85), solar=(0.0, 0.06), tone_amp=0.035, tree_scale=1.3,
                              bays=[2.8, 3.0, 3.2])
            if fam == "t":
                turq_at.add((i, j))

    # ---- towers: Tlatelolco's ONE plain T3 cluster round the market, T1 clusters only beyond about 5.5 km
    TG = random.Random(1990)
    TOW2 = []

    def try_cluster(cxc, cyc, nt, rad, skins, bands):
        mine = []
        tries = 0
        while len(mine) < nt and tries < 8000:
            tries += 1
            rr = rad * math.sqrt(TG.random())
            th = TG.uniform(0, 2 * math.pi)
            xc, yc = cxc + rr * math.cos(th), cyc + rr * math.sin(th)
            if mine:
                dmin = min(math.hypot(xc - t[0], yc - t[1]) for t in mine)
                if dmin < 60.0 or dmin > 125.0:
                    continue
            storeys = TG.randint(25, 35)
            wdt = max(25.0, min(34.0, storeys * 3.3 / 3.5 * TG.uniform(0.95, 1.05)))
            e = tower_extent(xc, yc, wdt, storeys)
            if e[2] < 0.03 * H:
                continue
            if any(clash(e, t[5]) for t in TOW2 + mine):
                continue
            mine.append((xc, yc, wdt, storeys, None, e))
        for k_, t in enumerate(mine):
            TOW2.append((t[0], t[1], t[2], t[3], skins(k_), t[5], bands))
        return len(mine)

    n3 = try_cluster(-3110.0, -700.0, 13, 330.0, lambda k_: TG.choice(T3_SKIN) * TG.uniform(0.97, 1.03), False)
    cents = []
    tries = 0
    while tries < 20000:
        tries += 1
        cx_ = TG.uniform(-16000.0, -5800.0)
        cy_ = TG.uniform(-1, 1) * ((CAM[0] - cx_) * math.tan(math.radians(28.5)) + 300.0)
        if -7600.0 < cx_ < -5500.0 and cy_ < 0.0:           # the Island's north-west strip: no towers
            continue
        if all(math.hypot(cx_ - a, cy_ - b) > TG.uniform(900.0, 1700.0) for a, b in cents):
            cents.append((cx_, cy_))

    def t1_skin(k_):
        u = TG.random()
        if u < 0.1:
            return TG.choice(TOWER_TURQ) * TG.uniform(0.97, 1.03)
        if u < 0.33:
            return TG.choice(TOWER_CREAM) * TG.uniform(0.97, 1.03)
        return TG.choice(TOWER_RED) * TG.uniform(0.97, 1.03)
    for (cx_, cy_) in cents:
        try_cluster(cx_, cy_, TG.randint(6, 10), 190.0, t1_skin, True)
    for (xc, yc, wdt, storeys, skin, _, bands) in TOW2:
        hgt = storeys * 3.3 + 1.2
        xa_, xb_, ya_, yb_ = xc - wdt / 2, xc + wdt / 2, yc - wdt / 2, yc + wdt / 2
        tf = lambda tv, u0: toned(facade(skin, Z_STREET, hgt, tv, u0, wdt, "t1", bands=bands), 0.02, 40.0, 71)
        box(xa_, xb_, ya_, yb_, Z_STREET, Z_STREET + hgt, {"top": tower_roof((xa_, xb_, ya_, yb_), skin),
                                                            "e": tf((0, 1, 0), ya_), "n": tf((-1, 0, 0), -xb_),
                                                            "s": tf((1, 0, 0), xa_), "w": None})
    print("v2: rows", len(ROWS2), "cols", len(COLS), "T3", n3, "T1 clusters", len(cents), "towers", len(TOW2))

    # ================================================================= life layer (plain matte marks, sparse)
    LR = random.Random(2035)

    def figure(xp, yp, z0, colr=None, hgt=None):
        person(xp, yp, hgt or LR.uniform(1.5, 1.86), colr or LR.choice(CLOTH), z0=z0)

    def group(xp, yp, z0, n, spread=1.6):
        for _ in range(n):
            figure(xp + LR.uniform(-0.6, 0.6), yp + LR.uniform(-spread, spread), z0)

    def trike(xp, yp, z0, colr, facing=1):
        """Cargo trike side-on: a cargo box ahead of the rider, three dark wheels (two under the box)."""
        yb0 = yp if facing > 0 else yp - 1.3
        box(xp - 0.5, xp + 0.5, yb0, yb0 + 1.3, z0 + 0.45, z0 + 1.35,
            {"top": flat(colr * 1.05), "e": flat(colr), "n": flat(colr * 0.9), "s": flat(colr * 0.9)})
        for wy in (yb0 + 0.35, yb0 + 0.95):
            billboard_x(xp + 0.52, ellipse_pts(wy, z0 + 0.3, 0.3, 0.3, 10), flat(c(40, 40, 42)), shade=0.9)
        ry = yp - 0.6 * facing
        billboard_x(xp + 0.4, ellipse_pts(ry + 0.25 * facing, z0 + 0.3, 0.3, 0.3, 10), flat(c(40, 40, 42)), shade=0.9)
        billboard_x(xp + 0.38, ellipse_pts(ry, z0 + 1.05, 0.24, 0.5, 12), flat(LR.choice(CLOTH)), shade=0.9)
        billboard_x(xp + 0.36, ellipse_pts(ry + 0.05 * facing, z0 + 1.6, 0.11, 0.13, 10), flat(c(92, 66, 52)),
                    shade=0.95)

    def awning(yp, wdt, band):
        """Stall awning from the arcade face (x = -88) over the quay walk: undyed cotton, one trade band."""
        zt, zl, xo = Z_STREET + 3.4, Z_STREET + 2.6, -85.4
        raster([(-88.0, yp, zt), (xo, yp, zl), (xo, yp + wdt, zl), (-88.0, yp + wdt, zt)], (0.3, 0, 1),
               flat(AWN * LR.uniform(0.95, 1.0)), double=True)
        raster([(xo, yp, zl), (xo, yp, zl - 0.35), (xo, yp + wdt, zl - 0.35), (xo, yp + wdt, zl)], (1, 0, 0), flat(band))
        # goods on a low table under it: one mound of produce or cloth
        box(-87.6, -86.0, yp + 0.3, yp + wdt - 0.3, Z_STREET, Z_STREET + 0.8,
            {"top": flat(band * 0.7 + AWN * 0.3), "e": flat(c(120, 100, 80))})

    def boat(x0, x1, y0, y1, kind):
        zw = Z_CANAL
        if kind == "waterbus":       # solar electric water-bus: cream hull, glazed cabin, flat solar roof (air draft 2.6 m)
            box(x0, x1, y0, y1, zw - 0.4, zw + 0.9, {"top": flat(c(200, 194, 180)), "e": flat(c(214, 206, 186)),
                                                     "n": flat(c(196, 188, 170)), "s": flat(c(196, 188, 170))})
            box(x0 + 0.4, x1 - 0.4, y0 + 2.0, y1 - 2.5, zw + 0.9, zw + 2.3,
                {"e": flat(c(64, 72, 78)), "n": flat(c(58, 66, 72)), "s": flat(c(58, 66, 72))})
            box(x0 + 0.1, x1 - 0.1, y0 + 1.6, y1 - 2.0, zw + 2.3, zw + 2.6,
                {"top": flat(SOLAR), "e": flat(c(206, 198, 180)), "n": flat(c(206, 198, 180)), "s": flat(c(206, 198, 180))})
        elif kind == "barge":        # flat electric barge: bundles under canvas, small solar-roofed cabin aft (no mast)
            box(x0, x1, y0, y1, zw - 0.5, zw + 0.7, {"top": flat(HULL * 1.25), "e": flat(HULL), "n": flat(HULL),
                                                     "s": flat(HULL)})
            yy_ = y0 + 1.0
            while yy_ < y1 - 6.0:
                l_ = LR.uniform(2.5, 4.5)
                box(x0 + 0.5, x1 - 0.5, yy_, min(yy_ + l_, y1 - 6.0), zw + 0.7, zw + LR.uniform(1.3, 1.9),
                    {"top": flat(CANVAS * LR.uniform(0.9, 1.0)), "e": flat(CANVAS * 0.92), "n": flat(CANVAS * 0.86),
                     "s": flat(CANVAS * 0.86)})
                yy_ += l_ + LR.uniform(0.3, 0.8)
            box(x0 + 0.4, x1 - 0.4, y1 - 4.5, y1 - 0.8, zw + 0.7, zw + 2.4,
                {"top": flat(SOLAR), "e": flat(CREAM_CAB), "n": flat(CREAM_CAB * 0.95), "s": flat(CREAM_CAB * 0.95)})
        elif kind == "barge_x":      # the same barge lying along the Lock Canal (bow toward the lock)
            box(x0, x1, y0, y1, zw - 0.5, zw + 0.7, {"top": flat(HULL * 1.25), "e": flat(HULL), "n": flat(HULL),
                                                     "s": flat(HULL)})
            box(x0 + 5.0, x1 - 1.2, y0 + 0.5, y1 - 0.5, zw + 0.7, zw + 1.6,
                {"top": flat(CANVAS), "e": flat(CANVAS * 0.92), "n": flat(CANVAS * 0.88), "s": flat(CANVAS * 0.88)})
            box(x0 + 0.6, x0 + 4.2, y0 + 0.4, y1 - 0.4, zw + 0.7, zw + 2.4,
                {"top": flat(SOLAR), "e": flat(CREAM_CAB), "n": flat(CREAM_CAB * 0.95), "s": flat(CREAM_CAB * 0.95)})
        else:                        # canoe / chinampa boat: long, narrow, dark wood
            box(x0, x1, y0, y1, zw - 0.2, zw + 0.45, {"top": flat(c(110, 90, 68)), "e": flat(c(88, 70, 52)),
                                                      "n": flat(c(80, 64, 48)), "s": flat(c(80, 64, 48))})

    def bollard(xp, yp):
        box(xp - 0.2, xp + 0.2, yp - 0.2, yp + 0.2, Z_STREET, Z_STREET + 0.6, {"top": flat(c(70, 70, 70)),
                                                                              "e": flat(c(56, 56, 58))})

    # dike-foot canal: a water-bus at its stop on the quay, two moored barges, two canoes; bollards by the moorings
    boat(-79.6, -75.2, 70.0, 92.0, "waterbus")
    boat(-79.6, -75.0, -104.0, -84.0, "barge")
    boat(-79.6, -75.4, 196.0, 214.0, "barge")
    boat(-79.6, -78.2, 128.0, 135.0, "canoe")
    boat(-51.5, -50.2, -170.0, -163.0, "canoe")
    for yb_ in (71.0, 90.0, -102.0, -86.0, 131.0, 198.0, 212.0):
        bollard(-80.6, yb_)
    # a barge in the Lock Canal, coming toward the lock
    boat(-172.0, -154.0, LOCK_Y - 2.2, LOCK_Y + 2.2, "barge_x")
    # the quay: a small tianguis under undyed awnings north of the hall, one more pair far south, uneven
    y_ = 44.0
    for _ in range(4):
        w_ = LR.uniform(3.0, 4.3)
        awning(y_, w_, LR.choice(TRADE))
        y_ += w_ + LR.choice([0.3, 0.4, 1.2, 2.5])
    awning(-137.0, 3.6, TRADE[2])
    awning(-132.6, 3.1, TRADE[0])
    # people where life clusters: the stalls, the water-bus stop, the bridge, the canal mouth; few elsewhere
    group(-84.0, 50.0, Z_STREET, 4, 4.0)
    group(-82.5, 60.5, Z_STREET, 2, 0.8)
    group(-81.5, 80.0, Z_STREET, 5, 6.0)                    # waiting at the water-bus
    group(-84.0, WAT1 + 3.0, Z_STREET, 2, 0.7)
    figure(-84.0, LOCK_Y + 1.0, 5.95)                       # on the bridge
    figure(-83.0, LOCK_Y - 3.0, 5.95)
    group(-85.0, -60.0, Z_STREET, 2, 0.6)
    figure(-82.0, -125.0, Z_STREET)
    figure(-86.0, 150.0, Z_STREET)
    figure(-81.0, -94.0, Z_STREET)                          # at the barge
    trike(-83.2, 66.0, Z_STREET, c(168, 52, 40), 1)          # lacquer-red Canton delivery trike by the stalls
    trike(-84.5, -40.0, Z_STREET, c(196, 142, 62), -1)       # calpolli carrying trike, ochre
    trike(-82.8, 120.0, Z_STREET, c(214, 206, 186), 1)       # cream with an indigo stripe
    billboard_x(-82.3, [(120.2, Z_STREET + 0.85), (121.4, Z_STREET + 0.85), (121.4, Z_STREET + 1.0),
                        (120.2, Z_STREET + 1.0)], flat(c(52, 56, 80)), shade=0.95)
    cyclist(-82.0, -12.0 - 20.0, LR.choice(CLOTH), z0=Z_STREET)
    for (bx_, by_) in [(-87.2, 41.0), (-87.2, 66.8), (-87.3, -129.0)]:     # waste bins, low and dark
        box(bx_ - 0.3, bx_ + 0.3, by_ - 0.3, by_ + 0.3, Z_STREET, Z_STREET + 0.9,
            {"top": flat(c(70, 74, 70)), "e": flat(c(60, 64, 60))})
    # the Lock Canal walks and the street mouths behind the quay front
    group(-150.0, WAT1 + 2.5, Z_STREET, 3, 2.0)
    group(-260.0, WAT0 - 2.5, Z_STREET, 2, 1.0)
    trike(-205.0, WAT1 + 3.0, Z_STREET, c(92, 142, 112), -1)
    for (ya, yb) in COLS:
        if 0.0 < yb < 330.0 and LR.random() < 0.55:          # a few people at the next street mouths north
            group(FRONT_X - LR.uniform(6.0, 40.0), yb + LR.uniform(3.0, 9.0), Z_STREET, LR.randint(1, 3), 1.5)
    # crest: a dike workers' trike by the workers, a stack of cream sacks, a bench in the ahuejote line
    trike(-12.4, 16.5, Z_CREST, c(112, 122, 82), 1)
    box(-12.6, -11.6, 63.0, 64.6, Z_CREST, Z_CREST + 0.6, {"top": flat(CANVAS), "e": flat(CANVAS * 0.92),
                                                           "s": flat(CANVAS * 0.88)})
    box(-14.6, -14.0, 100.0, 102.2, Z_CREST + 0.42, Z_CREST + 0.5, {"top": flat(c(120, 100, 78)),
                                                                    "e": flat(c(104, 86, 66))})
    # people on two roof gardens near the quay (by laundry and planters)
    figure(-95.0, 238.0, Z_STREET + 4.5 + 8 * 3.3 + 1.4)
    figure(-100.0, -230.0, Z_STREET + 4.5 + 8 * 3.3 + 1.4)

# ---------------------------------------------------------------- shrink and save
img8 = (np.clip(IMG, 0, 1) * 255.0 + 0.5).astype(np.uint8)
out = Image.fromarray(img8, "RGB")
if SS != 1:
    out = out.resize((W1, H1), Image.LANCZOS)
os.makedirs(os.path.dirname(ARGS.out), exist_ok=True)
out.save(ARGS.out, optimize=True)
print("wrote", ARGS.out, out.size, "clusters", len(clusters), "towers", len(TOWERS))
