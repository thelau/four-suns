#!/usr/bin/env python3
"""Code-drawn reference layout for Cemanahuac lake_water_p1 (the lock through the lake dike).

A matte volume study of masses and heights only (docs/08 "Technique on the shelf: code-painted
geometry"). Pinhole camera with a real horizon, z-buffered planar polygons, one soft light
direction (flat overcast morning, no cast shadows), exponential haze, rendered at 2x and shrunk.
No text, no outlines, no painterly effects.

World frame (metres): x east, y north, z up. Lake surface z = 0. The dike's lake face is the
plane x = 0; the crest runs x 0..-50 at z = 4 (city kit L4: crest about 4 m over the lake);
city canals and the lock chamber (near gates closed) at z = 2.

Camera: 90 m up, 200 m east of the dike, looking due west, 35 mm equivalent (36 mm frame).
Pitch note: the brief asks 25 degrees down; with a 35 mm lens that puts the horizon 9 degrees
ABOVE the top edge, so no skyline or haze shows (the dike itself lies on the 24 degree sightline).
PITCH_DEG sets the tilt; 13 degrees keeps the horizon about a tenth down the frame and the lake
along the bottom. Run with --pitch 25 to see the literal framing.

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
CAM = np.array([200.0, 0.0, 90.0])
P = math.radians(ARGS.pitch)
FWD = np.array([-math.cos(P), 0.0, -math.sin(P)])
RIGHT = np.array([0.0, 1.0, 0.0])          # looking west, right is north
DOWN = np.cross(FWD, RIGHT)

IMG = np.zeros((H, W, 3), np.float32)
ZB = np.full((H, W), np.inf, np.float32)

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
PIER = c(146, 140, 131)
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

T2_COLS = [c(170, 86, 66), c(160, 78, 60), c(176, 96, 72),      # red ochre
           c(214, 202, 177), c(206, 192, 166),                      # cream
           c(98, 158, 152), c(108, 150, 146)]                      # turquoise
T2_W = [0.22, 0.17, 0.13, 0.15, 0.10, 0.12, 0.11]
TOWER_RED = [c(164, 76, 58), c(138, 58, 48), c(176, 96, 74), c(150, 66, 54)]
TOWER_CREAM = [c(212, 200, 174), c(204, 190, 164)]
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
def facade(base, z0, height, tvec, u0, width, kind="t2", arcade=False, rng_seed=0):
    """Vertical face texture. kind 't2': ground floor 4.5 m + 8 window rows + parapet;
    't1': tower floors 3.3 m, two dark base floors, white band every six floors;
    'hall': two-storey hall with portico."""
    tvec = np.asarray(tvec, float)

    def f(Pw, dist, cosang):
        u = Pw @ tvec - u0
        v = Pw[:, 2] - z0
        N = len(v)
        col = np.empty((N, 3), np.float32)
        col[:] = base
        win_mask = np.zeros(N, bool)
        if kind == "t2":
            # floors: ground 0..4.5, then 8 rows of 3.3 (first row still dark tezontle)
            dark = v < 8.1
            col[dark] = TEZ
            fl = np.floor((v - 4.8) / 3.3)
            fv = (v - 4.8) - fl * 3.3
            rows = (fl >= 0) & (fl < 8)
            pu = 3.2
            nc = max(int((width - 3.0) // pu), 1)
            off = (width - nc * pu) / 2.0
            uu = u - off
            cu = uu - np.floor(uu / pu) * pu
            wm = rows & (fv > 0.85) & (fv < 2.45) & (cu > 0.9) & (cu < 2.3) & (uu > 0) & (uu < nc * pu)
            fv_fade = fade(3.3, dist, 1.0)
            fu_fade = fade(pu, dist, cosang)
            a = (fv_fade * fu_fade)[wm]
            col[wm] = col[wm] * (1 - a[:, None]) + WIN * a[:, None]
            # average tone where windows alias
            avg = 1.0 - fv_fade * fu_fade
            wf = 0.15 * avg[rows][:, None]
            col[rows] = col[rows] * (1 - wf) + WIN * wf
            # thin dark band under the flat parapet
            band = (v > height - 1.75) & (v < height - 1.25)
            col[band] = TEZ * 0.85
            if arcade:
                g = v < 4.5
                pp = 5.0
                cg = u - np.floor(u / pp) * pp
                rec = g & (cg > 1.1) & (v < 3.9)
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


def roof_mat(edge_box, kind="t2"):
    """Flat roof: parapet rim, roof gardens, solar panels, plain stucco; fades to average."""
    xa, xb, ya, yb = edge_box

    def f(Pw, dist, cosang):
        N = len(dist)
        col = np.empty((N, 3), np.float32)
        x, y = Pw[:, 0], Pw[:, 1]
        cell = 11.0
        hx = np.floor(x / cell)
        hy = np.floor(y / cell)
        r = hash01(hx, hy, 3)
        col[:] = ROOF
        col[r < 0.38] = GARDEN
        col[(r >= 0.38) & (r < 0.58)] = GARDEN * 0.9 + ROOF * 0.1
        col[(r >= 0.58) & (r < 0.72)] = SOLAR * 0.6 + ROOF * 0.4
        avg = ROOF * 0.28 + GARDEN * 0.58 + SOLAR * 0.08
        a = fade(cell, dist, cosang, lo=2.0, span=3.0)[:, None]
        col = col * a + avg[None, :] * (1 - a)
        rim = (np.minimum(np.minimum(x - xa, xb - x), np.minimum(y - ya, yb - y)) < 1.0)
        col[rim] = col[rim] * 0.4 + c(170, 160, 146) * 0.6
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


def t2_block(xa, xb, ya, yb, height, skin, court=True, arcade_east=False, ground=4.0):
    """Courtyard block (T2): four wings round a planted court; far away a solid box."""
    z0, z1 = ground, ground + height
    def faces(bx0, bx1, by0, by1):
        return {
            "top": roof_mat((xa, xb, ya, yb)),
            "e": facade(skin, z0, height, (0, 1, 0), by0, by1 - by0, "t2", arcade=arcade_east and bx1 == xb),
            "n": facade(skin, z0, height, (-1, 0, 0), -bx1, bx1 - bx0, "t2"),
            "s": facade(skin, z0, height, (1, 0, 0), bx0, bx1 - bx0, "t2"),
            "w": None,
        }
    if not court:
        box(xa, xb, ya, yb, z0, z1, faces(xa, xb, ya, yb))
        return
    wd = 20.0
    raster([(xa + wd, ya + wd, z0 + 0.05), (xb - wd, ya + wd, z0 + 0.05), (xb - wd, yb - wd, z0 + 0.05),
            (xa + wd, yb - wd, z0 + 0.05)], (0, 0, 1), flat(GARDEN * 0.92))
    # west wing's inner (east-facing) wall and the side wings' inner walls are faces of the wing boxes
    box(xa, xa + wd, ya, yb, z0, z1, faces(xa, xa + wd, ya, yb))                 # west wing
    box(xa + wd, xb - wd, ya, ya + wd, z0, z1, faces(xa + wd, xb - wd, ya, ya + wd))  # south wing
    box(xa + wd, xb - wd, yb - wd, yb, z0, z1, faces(xa + wd, xb - wd, yb - wd, yb))  # north wing
    box(xb - wd, xb, ya, yb, z0, z1, faces(xb - wd, xb, ya, yb))                 # east wing


def tower(xc, yc, w, storeys, skin, ground=4.0):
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

# ---- far city ground (street level, z = 4) to well past the horizon
raster([(-80, -40000, 4.0), (-80, 40000, 4.0), (-40000, 40000, 4.0), (-40000, -40000, 4.0)], (0, 0, 1),
       flat(STREET))

# ---- lake (z = 0) in front of the dike
raster([(-3.5, -900, 0.0), (190, -900, 0.0), (190, 900, 0.0), (-3.5, 900, 0.0)], (0, 0, 1), flat(LAKE))

# ---- city canal at the dike's inner foot (z = 2), x -50..-80, and its far quay wall
raster([(-48, -900, 2.0), (-48, 900, 2.0), (-80, 900, 2.0), (-80, -900, 2.0)], (0, 0, 1), flat(FRESH))
box(-88, -80, -900, 900, 0.0, 4.0, {"top": flat(CREST * 0.97), "e": flat(STONE * 1.04)})   # quay wall + walk

# ---- the dike: two bodies either side of the lock chamber (y -21..-7)
CH_Y0, CH_Y1 = -21.0, -7.0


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
    col[(z > 0.12) & (z < 0.95)] = SALT
    col[(z > 3.75)] = STONE * 1.1           # coping
    return col


for (ya, yb) in [(-900.0, CH_Y0), (CH_Y1, 900.0)]:
    box(-50, 0, ya, yb, -1.0, 4.0, {"top": crest_top, "e": lake_face,
                                     "n": flat(STONE * 0.95), "s": flat(STONE * 0.95)})
# low parapet along the lake edge of the crest
for (ya, yb) in [(-900.0, CH_Y0 - 3.0), (CH_Y1 + 3.0, 900.0)]:
    box(-0.6, 0, ya, yb, 4.0, 4.9, {"top": flat(CREST * 1.05), "e": flat(STONE * 1.1),
                                     "n": flat(STONE), "s": flat(STONE)})

# ---- lock chamber water at canal level (z = 2), opening into the canal
#      (only inland of the closed near leaves; inside their V the water is the lake's, z = 0)
_ym = (CH_Y0 + CH_Y1) / 2
raster([(0, CH_Y0, 2.0), (-2.6, _ym, 2.0), (-50, _ym, 2.0), (-50, CH_Y0, 2.0)], (0, 0, 1), flat(FRESH))
raster([(-2.6, _ym, 2.0), (0, CH_Y1, 2.0), (-50, CH_Y1, 2.0), (-50, _ym, 2.0)], (0, 0, 1), flat(FRESH))

# far gate pair OPEN: leaves folded into recesses in the inland end of both chamber walls
for (ya, yb) in [(CH_Y0 - 0.9, CH_Y0), (CH_Y1, CH_Y1 + 0.9)]:
    box(-49.5, -42.0, ya, yb, 1.5, 4.02, {"top": flat(STEEL_TOP), "e": flat(STEEL),
                                           "n": flat(STEEL), "s": flat(STEEL)})

# near gate pair CLOSED in the lake face: two mitre leaves meeting in a shallow V pointing inland
VX = -2.6
gate_th = 0.8
leaves = [((0.0, CH_Y0), (VX, (CH_Y0 + CH_Y1) / 2)), ((VX, (CH_Y0 + CH_Y1) / 2), (0.0, CH_Y1))]
for (xa_, ya_), (xb_, yb_) in leaves:
    zlo, zhi = -0.5, 4.3
    dvec = np.array([xb_ - xa_, yb_ - ya_, 0.0])
    nrm = np.array([dvec[1], -dvec[0], 0.0])
    if nrm[0] < 0:
        nrm = -nrm
    nrm /= np.linalg.norm(nrm)

    def gate_face(Pw, dist, cosang):
        z = Pw[:, 2]
        col = np.empty((len(z), 3), np.float32)
        col[:] = STEEL
        for zb in (1.0, 2.2, 3.4):
            col[np.abs(z - zb) < 0.12] = STEEL * 1.18
        col[(z > 0.1) & (z < 0.6)] = STEEL * 0.8 + SALT * 0.2
        return col
    raster([(xa_, ya_, zlo), (xb_, yb_, zlo), (xb_, yb_, zhi), (xa_, ya_, zhi)], nrm, gate_face)
    off = -nrm * gate_th
    raster([(xa_, ya_, zhi), (xb_, yb_, zhi), (xb_ + off[0], yb_ + off[1], zhi), (xa_ + off[0], ya_ + off[1], zhi)],
           (0, 0, 1), flat(STEEL_TOP), double=True)
# gate pockets: stone faces of the chamber mouth
box(-1.2, 0.0, CH_Y0 - 0.01, CH_Y0 + 0.4, -1.0, 4.0, {"top": flat(CREST), "e": flat(STONE * 1.05)})
box(-1.2, 0.0, CH_Y1 - 0.4, CH_Y1 + 0.01, -1.0, 4.0, {"top": flat(CREST), "e": flat(STONE * 1.05)})

# ---- barge under plain canvas (bow away, toward the city) and small electric tug behind it,
#      both inland of the truss (clearance under a crest-level deck is only ~2 m at canal level)
box(-47.0, -20.0, -18.2, -9.8, 1.4, 3.0, {"top": flat(HULL * 1.2), "e": flat(HULL), "n": flat(HULL), "s": flat(HULL)})
box(-45.5, -21.5, -17.6, -10.4, 3.0, 4.9, {"top": flat(CANVAS), "e": flat(CANVAS * 0.95),
                                            "n": flat(CANVAS * 0.9), "s": flat(CANVAS * 0.9)})
box(-18.5, -11.5, -16.6, -11.4, 1.5, 3.1, {"top": flat(HULL * 1.25), "e": flat(HULL), "n": flat(HULL), "s": flat(HULL)})
box(-16.8, -13.8, -15.6, -12.4, 3.1, 4.9, {"top": flat(c(120, 126, 128)), "e": flat(CREAM_CAB),
                                            "n": flat(CREAM_CAB * 0.95), "s": flat(CREAM_CAB * 0.95)})

# ---- steel truss carrying the cycleway over the chamber at crest level, ends on square stone piers
DX0, DX1 = -9.5, -4.0               # deck x range (the cycleway line)
for (ya, yb) in [(CH_Y0 - 2.6, CH_Y0), (CH_Y1, CH_Y1 + 2.6)]:
    box(DX0 - 0.4, DX1 + 0.4, ya, yb, 1.5, 4.55, {"top": flat(PIER * 1.05), "e": flat(PIER),
                                                  "n": flat(PIER * 0.95), "s": flat(PIER * 0.95)})
DZ = 4.5
raster([(DX0, CH_Y0 - 2.6, DZ), (DX1, CH_Y0 - 2.6, DZ), (DX1, CH_Y1 + 2.6, DZ), (DX0, CH_Y1 + 2.6, DZ)],
       (0, 0, 1), flat(CYCLE))
raster([(DX1, CH_Y0, DZ - 0.7), (DX1, CH_Y1, DZ - 0.7), (DX1, CH_Y1, DZ), (DX1, CH_Y0, DZ)], (1, 0, 0),
       flat(TRUSS * 0.85))                                                     # deck girder edge


def member_pts(p, q, wdt):
    (y0_, z0_), (y1_, z1_) = p, q
    dy_, dz_ = y1_ - y0_, z1_ - z0_
    ln = math.hypot(dy_, dz_)
    ny, nz = -dz_ / ln * wdt / 2, dy_ / ln * wdt / 2
    return [(y0_ + ny, z0_ + nz), (y1_ + ny, z1_ + nz), (y1_ - ny, z1_ - nz), (y0_ - ny, z0_ - nz)]


ZT = DZ + 3.0
span = [CH_Y0 - 1.3, CH_Y1 + 1.3]
npan = 4
ys_ = np.linspace(span[0], span[1], npan + 1)
for xp in (DX1 + 0.15, DX0 - 0.15):
    mem = [((span[0], DZ + 0.2), (span[1], DZ + 0.2), 0.45), ((span[0], ZT), (span[1], ZT), 0.4),
           ((span[0], DZ), (span[0], ZT), 0.4), ((span[1], DZ), (span[1], ZT), 0.4)]
    for i in range(npan):
        a, b = ys_[i], ys_[i + 1]
        if i % 2 == 0:
            mem.append(((a, DZ + 0.2), (b, ZT), 0.32))
        else:
            mem.append(((a, ZT), (b, DZ + 0.2), 0.32))
        if 0 < i:
            mem.append(((a, DZ + 0.2), (a, ZT), 0.22))
    for p, q, wd_ in mem:
        billboard_x(xp, member_pts(p, q, wd_), flat(TRUSS if xp > DX0 else TRUSS * 0.85), shade=0.82)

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


for (ya, yb, hh) in [(-96.0, -31.0, 7.2), (-175.0, -104.0, 7.2)]:
    xa, xb = -45.0, -21.0
    box(xa, xb, ya, yb, 4.0, 4.0 + hh, {
        "top": hall_roof((xa, xb, ya, yb)),
        "e": facade(HALL_RED, 4.0, hh, (0, 1, 0), ya, yb - ya, "hall"),
        "n": facade(HALL_RED, 4.0, hh, (-1, 0, 0), -xb, xb - xa, "hall"),
        "s": facade(HALL_RED, 4.0, hh, (1, 0, 0), xa, xb - xa, "hall")})

# ---- ahuejote row: tall columnar trees, uneven spacing, one gap; none over the chamber or halls' ends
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
    zb = 4.0
    billboard_x(TREE_X - 0.3, [(ty - 0.22, zb), (ty + 0.22, zb), (ty + 0.22, zb + 2.6), (ty - 0.22, zb + 2.6)],
                flat(c(70, 62, 52)), shade=0.85)
    billboard_x(TREE_X, ellipse_pts(ty + rng.uniform(-0.3, 0.3), zb + 1.6 + ht / 2, wd / 2, ht / 2, 24, 0.35),
                tree_mat(zb + 1.6, ht), shade=0.92)

# ---- figures as specks: cyclists on the cycleway, four workers on the crest
FIG = [c(92, 108, 76), c(58, 62, 98), c(120, 92, 78), c(150, 140, 120), c(70, 74, 80)]


def person(xp, yp, hgt=1.72, colr=None):
    colr = FIG[1] if colr is None else colr
    pts = ellipse_pts(yp, 4.0 + hgt / 2, 0.27, hgt / 2, 14)
    billboard_x(xp, pts, flat(colr), shade=0.9)
    billboard_x(xp + 0.02, ellipse_pts(yp, 4.0 + hgt - 0.13, 0.12, 0.14, 10), flat(c(92, 66, 52)), shade=0.95)


def cyclist(xp, yp, colr, z0=4.0):
    for wy in (yp - 0.55, yp + 0.55):
        billboard_x(xp, ellipse_pts(wy, z0 + 0.34, 0.34, 0.34, 12), flat(c(40, 40, 42)), shade=0.9)
    billboard_x(xp - 0.01, ellipse_pts(yp, z0 + 1.05, 0.25, 0.55, 12), flat(colr), shade=0.9)
    billboard_x(xp - 0.02, ellipse_pts(yp + 0.12, z0 + 1.62, 0.11, 0.13, 10), flat(c(92, 66, 52)), shade=0.95)


cyclist(-6.0, -63.0, FIG[2])
cyclist(-7.6, 24.0, FIG[4])
cyclist(-6.2, 77.0, FIG[3])
cyclist(-6.8, CH_Y0 + 4.0, FIG[0], z0=DZ)          # one on the truss
person(-11.2, 11.5, 1.75, FIG[0])
person(-11.0, 12.6, 1.66, FIG[1])
person(-10.8, 33.0, 1.78, FIG[1])
person(-11.5, 66.0, 1.10, FIG[0])                 # kneeling

# ---- small work boat moored at the lake face
box(1.0, 4.6, 31.0, 42.0, -0.2, 1.0, {"top": flat(c(120, 116, 108)), "e": flat(HULL), "n": flat(HULL), "s": flat(HULL)})
box(1.8, 3.9, 33.0, 37.2, 1.0, 3.1, {"top": flat(c(150, 150, 148)), "e": flat(CREAM_CAB),
                                     "n": flat(CREAM_CAB * 0.95), "s": flat(CREAM_CAB * 0.95)})

# ---- city: canal-front wall of courtyard blocks, then the same carpet to the haze
BLOCK, STREET_W = 92.0, 13.0
PITCH = BLOCK + STREET_W
T2_H = 4.5 + 8 * 3.3 + 1.4          # ground floor (arcade) + EIGHT window rows + parapet = 32.3 m
FRONT_X = -88.0


def pick_skin(r):
    acc = 0.0
    u = r.random()
    for colr, wgt in zip(T2_COLS, T2_W):
        acc += wgt
        if u <= acc:
            return colr
    return T2_COLS[0]


# ---- tower clusters: centres on a jittered ~1 km lattice; 7-10 towers each, free-standing in the
#      fabric (they rise straight out of the courtyard-block roofs), 65-125 m between neighbours
crng = random.Random(1520)
clusters = []
for j, (xc_, yoff, ystep) in enumerate([(-640, -230, 1000), (-1650, 420, 1000), (-2750, -150, 1100),
                                         (-4000, 380, 1300), (-5400, -250, 1500)]):
    for k in range(-6, 7):
        cyc = yoff + k * ystep + crng.uniform(-120, 120)
        cxc = xc_ + crng.uniform(-120, 120)
        if not in_view(cxc, cyc, margin=-60.0 if j == 0 else 60.0):
            continue
        clusters.append((cxc, cyc, crng.randint(7, 10), j))


def tower_extent(xc, yc, wdt, storeys):
    """Screen x-range, top y and depth of a tower box."""
    hgt = storeys * 3.3 + 1.2
    pts = np.array([(xc + sx * wdt / 2, yc + sy * wdt / 2, z) for sx in (-1, 1) for sy in (-1, 1)
                    for z in (4.0, 4.0 + hgt)]) - CAM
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
    near, far = (e1, e2) if e1[3] <= e2[3] else (e2, e1)
    return sliver(near, far)


TOWERS = []          # (xc, yc, wdt, storeys, skin, extent)
for (cxc, cyc, nt, row) in clusters:
    mine = []
    tries = 0
    while len(mine) < nt and tries < 600:
        tries += 1
        rr = 200.0 * math.sqrt(crng.random())
        th = crng.uniform(0, 2 * math.pi)
        xc, yc = cxc + rr * math.cos(th), cyc + rr * math.sin(th)
        if xc > FRONT_X - 2 * PITCH:          # never in the canal-front rows
            continue
        if mine:
            dmin = min(math.hypot(xc - t[0], yc - t[1]) for t in mine)
            if dmin < 65.0 or dmin > 125.0:
                continue
        storeys = crng.randint(28, 35)
        hgt = storeys * 3.3
        # about three and a half times as tall as wide: a 32 m carpet hides the lowest third of
        # every tower from 90 m up, so the part above the roofs still reads well over 2:1
        wdt = max(25.0, min(34.0, hgt / 3.5 * crng.uniform(0.95, 1.05)))
        e = tower_extent(xc, yc, wdt, storeys)
        if any(clash(e, t[5]) for t in TOWERS + mine):
            continue
        mine.append((xc, yc, wdt, storeys, None, e))
    # tones: mostly red (neighbours in different shades), at most one turquoise and two cream
    mine.sort(key=lambda t: t[1])
    n_turq = n_cream = 0
    for i, t in enumerate(mine):
        u = crng.random()
        if u > 0.86 and n_turq < 1:
            skin = crng.choice(TOWER_TURQ)
            n_turq += 1
        elif u > 0.68 and n_cream < 2:
            skin = crng.choice(TOWER_CREAM)
            n_cream += 1
        else:
            skin = TOWER_RED[i % len(TOWER_RED)]
        TOWERS.append((t[0], t[1], t[2], t[3], skin, t[5]))

# ---- the courtyard-block carpet, front row first
brng = random.Random(1449)
NEAR_COURT = 1500.0
jmax = int((9000.0 + FRONT_X) // PITCH) + 1
for jx in range(0, jmax):
    xb = FRONT_X - jx * PITCH
    xa = xb - BLOCK
    for ky in range(0, int(40000 / PITCH)):
        ya = -20000.0 + ky * PITCH
        yb = ya + BLOCK
        if not (in_view(xb, ya) or in_view(xb, yb)):
            continue
        skin = pick_skin(brng)
        hvar = 0.0 if brng.random() < 0.8 else brng.choice([-3.3, 3.3])
        dist = CAM[0] - xb
        t2_block(xa, xb, ya, yb, T2_H + hvar, skin, court=dist < NEAR_COURT, arcade_east=(jx == 0))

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
