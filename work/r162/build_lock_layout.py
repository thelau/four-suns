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

Usage: python build_lock_layout.py [--out PATH] [--ss 2] [--pitch 13]
Needs numpy and Pillow only.
"""
import argparse
import math
import os
import random

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))

ap = argparse.ArgumentParser()
ap.add_argument("--out", default=os.path.join(HERE, "lock_layout.png"))
ap.add_argument("--ss", type=int, default=2, help="supersampling factor")
ap.add_argument("--pitch", type=float, default=13.0, help="camera tilt below horizontal, degrees")
ARGS = ap.parse_args()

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
           arc_pier=1.1, arc_h=3.9):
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
            dark = v < 8.1
            col[dark] = TEZ
            fl = np.floor((v - 4.8) / 3.3)
            fv = (v - 4.8) - fl * 3.3
            rows = (fl >= 0) & (fl < 8)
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
            bm = (bpos < 0.55) & (v > 7.0) & (v < height - 2.0)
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


# ================================================================= scene
rng = random.Random(162)

# ---- sky (background, gradient to the horizon)
hy = CY - FPX * math.tan(P)
rows = np.arange(H, dtype=np.float32)
tt = np.clip(rows / max(hy, 1.0), 0, 1)[:, None]
sky = SKY_TOP[None, :] * (1 - tt) + HAZE[None, :] * tt
IMG[:] = sky[:, None, :]

# ---- far city ground (street level) to well past the horizon
raster([(-80, -40000, Z_STREET), (-80, 40000, Z_STREET), (-40000, 40000, Z_STREET), (-40000, -40000, Z_STREET)],
       (0, 0, 1), flat(STREET))

# ---- lake in front of the dike
raster([(-3.5, -900, Z_LAKE), (105, -900, Z_LAKE), (105, 900, Z_LAKE), (-3.5, 900, Z_LAKE)], (0, 0, 1), flat(LAKE))

# ---- city canal at the dike's inner foot (+2, four metres under the crest), x -50..-80, and its quay wall
raster([(-48, -900, Z_CANAL), (-48, 900, Z_CANAL), (-80, 900, Z_CANAL), (-80, -900, Z_CANAL)], (0, 0, 1), flat(FRESH))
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


for (ya, yb, hh) in [(-57.0, -31.0, 7.2), (-122.0, -64.0, 7.2)]:     # two halls, both in frame
    xa, xb = -45.0, -21.0
    box(xa, xb, ya, yb, Z_CREST, Z_CREST + hh, {
        "top": hall_roof((xa, xb, ya, yb)),
        "e": facade(HALL_RED, Z_CREST, hh, (0, 1, 0), ya, yb - ya, "hall"),
        "n": facade(HALL_RED, Z_CREST, hh, (-1, 0, 0), -xb, xb - xa, "hall"),
        "s": facade(HALL_RED, Z_CREST, hh, (1, 0, 0), xa, xb - xa, "hall")})

# ---- ahuejote row: tall columnar trees, uneven spacing, one gap; none over the chamber
TREE_X = -13.5


def tree_mat(zb, ht):
    def f(Pw, dist, cosang):
        z = Pw[:, 2]
        k = np.clip((z - zb) / ht, 0, 1)[:, None]
        return c(84, 102, 66)[None, :] * (1 - k) + c(118, 136, 90)[None, :] * k
    return f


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
                tree_mat(zb + 1.6, ht), shade=0.92)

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
for i, (xa, xb) in enumerate(XROWS):
    dist = CAM[0] - xb
    for j, (ya, yb) in enumerate(YCUTS):
        if not (in_view(xb, ya) or in_view(xb, yb)):
            continue
        t2_block(xa, xb, ya, yb, T2_H, TONES[(i, j)], random.Random(i * 100003 + j),
                 near=dist < NEAR_COURT, arcade_east=(i == 0))

for (xc, yc, wdt, storeys, skin, _) in TOWERS:
    tower(xc, yc, wdt, storeys, skin)

# ---------------------------------------------------------------- shrink and save
img8 = (np.clip(IMG, 0, 1) * 255.0 + 0.5).astype(np.uint8)
out = Image.fromarray(img8, "RGB")
if SS != 1:
    out = out.resize((W1, H1), Image.LANCZOS)
os.makedirs(os.path.dirname(ARGS.out), exist_ok=True)
out.save(ARGS.out, optimize=True)
print("wrote", ARGS.out, out.size, "clusters", len(clusters), "towers", len(TOWERS))
