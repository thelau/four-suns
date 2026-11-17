"""Code-drawn layout reference for the Qosqo valley aerial (atlas_above_p1, try 6; 17 Nov 2026, Inca keeper).

Same camera as try 5 (draw_core_ref.py, kept as history): 640 m up behind Saqsaywaman, bearing 112, 15 degrees down,
60 degree field, 16:9. Plain flat colours, no text, numbers or letters.

Changed after try 5 (reviews/qa_r154b_inca_rulings.json): try 5 copied the old drawing's broad flat floor and gentle
green slopes, so the city became a strip on a plain. Here the Huatanay floor is 2.6 km wide at the core's edge, 4 km
down-valley, between STEEP slopes (about 37 degrees at the foot) that rise to tawny ridges 800 m above the floor; the
tower field is drawn as plain windowless massing (broad square blocks, varied grey and grey-pink tones, one in three
with an ochre or rust top, six-storey court blocks between) filling the floor to both slope feet for 20 km; the
Wanchaq cluster (18-20 storeys) right of centre; three-storey row houses along the contours on the lower slopes;
Saqsaywaman's three walls spaced apart with deep V salients in plan and level tops; the Qorikancha as four halls in one
continuous enclosure wall whose near end is the curved wall with the gold band (no roof on it); the tram avenue ends at
the core's edge at one platform between two pairs with a crossover and a grass strip between the pairs; Ausangate a
long serrated ridge partly hidden by nearer brown ranges. Slope tiles are depth-sorted with the buildings.

Usage: python3 -I draw_valley_ref_t6.py <out_dir>  -> qosqo_valley_layout_t6.png"""
import math
import random
import sys
from PIL import Image, ImageDraw

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
W, H = 2400, 1350
HFOV = 60.0
PITCH = math.radians(15.0)
F = (W / 2) / math.tan(math.radians(HFOV / 2))
CX, CY = W / 2, H / 2
random.seed(7)

# world: x east, y north, metres, origin Haukaypata ushnu, z above the plaza datum (3,399 m)
BEAR = math.radians(112.0)
FWD = (math.sin(BEAR), math.cos(BEAR))
RGT = (math.sin(BEAR + math.pi / 2), math.cos(BEAR + math.pi / 2))
# camera placed so the plaza sits 1,550 m ahead and 150 m right
CAM = (-(1550 * FWD[0] + 150 * RGT[0]), -(1550 * FWD[1] + 150 * RGT[1]))
CAMZ = 640.0
# valley frame: a along the axis (bearing 120 from the plaza), b across it (positive = north-east, left of frame)
AX = (math.sin(math.radians(120)), math.cos(math.radians(120)))
BX = (math.sin(math.radians(30)), math.cos(math.radians(30)))


def ab2xy(a, b):
    return (a * AX[0] + b * BX[0], a * AX[1] + b * BX[1])


def cam(x, y, z):
    dx, dy = x - CAM[0], y - CAM[1]
    u = dx * FWD[0] + dy * FWD[1]
    v = dx * RGT[0] + dy * RGT[1]
    w = z - CAMZ
    depth = u * math.cos(PITCH) - w * math.sin(PITCH)
    up = u * math.sin(PITCH) + w * math.cos(PITCH)
    return depth, v, up


def proj(x, y, z):
    d, v, up = cam(x, y, z)
    d = max(d, 1.0)
    return (CX + F * v / d, CY - F * up / d), d


def P(a, b, z):
    x, y = ab2xy(a, b)
    return proj(x, y, z)


def S(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


# ---------------- terrain ----------------
TOWER_LINE = 1500.0   # a of the first towers: about 1 km beyond the Qorikancha (a ~ 500)


def foot_left(a):
    return 1100 + min(700, max(0.0, a - 1500) * 0.04)


def foot_right(a):
    return -1500 - min(600, max(0.0, a - 1500) * 0.035)


def hill_mask(b):
    return S((b - 20) / 260)


def zf(a, b):
    z = 0.0
    fl, fr = foot_left(a), foot_right(a)
    if b > fl:
        u = b - fl
        z += 820 * (1 - math.exp(-u / 1100)) * (1 + 0.28 * S(u / 900) * math.sin(a / 760 + u / 1500))
    if b < fr:
        u = fr - b
        z += 860 * (1 - math.exp(-u / 1100)) * (1 + 0.28 * S(u / 900) * math.sin(a / 690 + 1.7 + u / 1400))
    # Saqsaywaman: lawn plateau up-valley (z 195), the three walls as terraces (drawn apart), the knob top (z 218),
    # then the drop to the core
    hm = hill_mask(b)
    z += hm * (195 * S((-280 - a) / 300) + 23 * S((a + 760) / 70) * S((-430 - a) / 120))
    return z


def floor_zone(a, b):
    return foot_right(a) + 5 < b < foot_left(a) - 5 and zf(a, b) < 3


SUN = (-0.62, 0.45, 0.64)  # from the west-north-west, behind the camera (x east, y north, z up), normalised below
n = math.sqrt(sum(c * c for c in SUN))
SUN = tuple(c / n for c in SUN)


def shade(col, k):
    return tuple(max(0, min(255, int(c * k))) for c in col)


def light(nx, ny, nz):
    l = nx * SUN[0] + ny * SUN[1] + nz * SUN[2]
    return 0.62 + 0.45 * max(0.0, l)


PAPER = (238, 236, 230)
PAVE = (196, 189, 174)
LAWN = (128, 150, 84)
GARDEN = (110, 136, 76)
TERR_G = (138, 140, 86)
ROWS = (150, 146, 138)
TAWNY = (188, 160, 110)
TAWNY2 = (176, 146, 98)
STONE = (168, 163, 152)
WALLSTONE = (200, 192, 176)
ROOF_PLANT = (118, 132, 92)
ROOF_STONE = (160, 156, 146)
COURT = (204, 198, 186)
BRONZE = (92, 72, 50)
GOLD = (214, 176, 70)
OCHRE_LANE = (196, 150, 86)
RAIL = (70, 66, 62)
TREE = (62, 92, 50)
TRAM = (232, 228, 214)

prims = []   # (depth, kind, data)


def add_poly(pts3, col, outline=None, key=None):
    pp, ds = [], []
    for (x, y, z) in pts3:
        p, d = proj(x, y, z)
        pp.append(p)
        ds.append(d)
    if min(ds) < 5:
        return
    prims.append((key if key is not None else sum(ds) / len(ds), 'poly', (pp, col, outline)))


def terrain():
    a = -1150.0
    rows = []
    while a < 60000:
        rows.append(a)
        dist = a + 1600
        a += max(18.0, 0.022 * dist)
    for i in range(len(rows) - 1):
        a0, a1 = rows[i], rows[i + 1]
        dist = (a0 + a1) / 2 + 1600
        step = max(18.0, 0.022 * dist)
        half = min(9000.0, 1.25 * dist)
        b = -half
        while b < half:
            b1 = b + step
            am, bm = (a0 + a1) / 2, (b + b1) / 2
            zs = [zf(a0, b), zf(a1, b), zf(a1, b1), zf(a0, b1)]
            zm = sum(zs) / 4
            # normal from the four corners
            ga = ((zs[1] + zs[2]) - (zs[0] + zs[3])) / (2 * (a1 - a0))
            gb = ((zs[2] + zs[3]) - (zs[0] + zs[1])) / (2 * (b1 - b))
            # gradient in x,y
            gx = ga * AX[0] + gb * BX[0]
            gy = ga * AX[1] + gb * BX[1]
            nn = math.sqrt(gx * gx + gy * gy + 1)
            k = light(-gx / nn, -gy / nn, 1 / nn)
            hill = hill_mask(bm) > 0.05 and am < -200 and zm >= 3 and abs(bm) < 1000
            if hill:
                col = LAWN if zm > 25 else GARDEN
            elif zm < 330:
                col = TERR_G
            else:
                col = TAWNY if zm < 600 else TAWNY2
            # haze
            haze = min(0.85, max(0.0, (dist - 2500) / 30000))
            c = shade(col, k)
            c = tuple(int(c[j] * (1 - haze) + (214, 220, 226)[j] * haze) for j in range(3))
            pts = []
            for (aa, bb, zz) in ((a0, b, zs[0]), (a1, b, zs[1]), (a1, b1, zs[2]), (a0, b1, zs[3])):
                x, y = ab2xy(aa, bb)
                pts.append((x, y, zz))
            if hill:
                k2 = cam(*ab2xy(am, bm), zm)[0] + 25
            elif zm >= 3:
                k2 = cam(*ab2xy(am, bm), zm)[0] + step
            else:
                k2 = 3e6 + dist
            add_poly(pts, c, key=k2)
            b = b1


def floor():
    # the tower field is left as a plain grey band fading into haze: no buildings drawn, so no window grid to copy
    for k in range(40):
        t0, t1 = k / 40, (k + 1) / 40
        a0 = TOWER_LINE + (60000 - TOWER_LINE) * t0 ** 2.2
        a1 = TOWER_LINE + (60000 - TOWER_LINE) * t1 ** 2.2
        haze = min(0.9, max(0.0, (a0 + 1600 - 2500) / 26000))
        col = tuple(int((196, 194, 190)[j] * (1 - haze) + (214, 220, 226)[j] * haze) for j in range(3))
        left, right = [], []
        a = a0
        while True:
            left.append(P(a, foot_left(a), 0)[0])
            right.append(P(a, foot_right(a), 0)[0])
            if a >= a1:
                break
            a = min(a1, a + max(20.0, 0.03 * (a + 1600)))
        prims.append((2e6 + 1, 'poly', (left + right[::-1], col, None)))
    for (a0, a1, col) in ((-1150.0, TOWER_LINE, PAVE),):
        left, right = [], []
        a = a0
        while True:
            left.append(P(a, foot_left(a), 0)[0])
            right.append(P(a, foot_right(a), 0)[0])
            if a >= a1:
                break
            a = min(a1, a + max(20.0, 0.03 * (a + 1600)))
        prims.append((2e6 if col == PAVE else 2e6 + 1, 'poly', (left + right[::-1], col, None)))


# ---------------- boxes ----------------
def box(a, b, la, lb, h, col, roof, z0=None, key_bias=0.0):
    """axis-aligned (valley frame) box: a,b = near corner, la along a, lb along b"""
    if z0 is None:
        z0 = 0.0
    corners = [(a, b), (a + la, b), (a + la, b + lb), (a, b + lb)]
    xy = [ab2xy(*c) for c in corners]
    # faces: each edge i -> i+1 ; outward normal
    cxm = sum(p[0] for p in xy) / 4
    cym = sum(p[1] for p in xy) / 4
    dc, _, _ = cam(cxm, cym, z0 + h / 2)
    for i in range(4):
        p0, p1 = xy[i], xy[(i + 1) % 4]
        mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
        nx, ny = mx - cxm, my - cym
        l = math.hypot(nx, ny)
        nx, ny = nx / l, ny / l
        # visible if facing the camera
        if (CAM[0] - mx) * nx + (CAM[1] - my) * ny <= 0:
            continue
        add_poly([(p0[0], p0[1], z0), (p1[0], p1[1], z0), (p1[0], p1[1], z0 + h), (p0[0], p0[1], z0 + h)],
                 shade(col, light(nx, ny, 0)), key=dc + key_bias + 0.01)
    add_poly([(p[0], p[1], z0 + h) for p in xy], shade(roof, light(0, 0, 1) * 0.92), key=dc + key_bias)


def kancha(a, b, la, lb, h, depth_ring=11.0):
    """a two-storey court block: four ranges round an open court, flat planted roof"""
    r = depth_ring
    dc, _, _ = cam(*ab2xy(a + la / 2, b + lb / 2), h / 2)
    # outer walls + roof slab
    box(a, b, la, lb, h, STONE, ROOF_PLANT if random.random() < 0.8 else ROOF_STONE, key_bias=0.0)
    # court: floor then the far inner walls, then the near roof strip back on top
    ia, ib, ila, ilb = a + r, b + r, la - 2 * r, lb - 2 * r
    if ila < 8 or ilb < 8:
        return
    pts = [ab2xy(ia, ib), ab2xy(ia + ila, ib), ab2xy(ia + ila, ib + ilb), ab2xy(ia, ib + ilb)]
    add_poly([(p[0], p[1], h) for p in pts], shade(STONE, 0.55), key=dc - 0.002)
    # visible inner faces are those whose normal (pointing into the court) faces the camera
    cxm = sum(p[0] for p in pts) / 4
    cym = sum(p[1] for p in pts) / 4
    floor_pts = [(p[0], p[1], 0) for p in pts]
    add_poly(floor_pts, COURT, key=dc - 0.003)
    for i in range(4):
        p0, p1 = pts[i], pts[(i + 1) % 4]
        mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
        nx, ny = cxm - mx, cym - my
        l = math.hypot(nx, ny)
        nx, ny = nx / l, ny / l
        if (CAM[0] - mx) * nx + (CAM[1] - my) * ny <= 0:
            continue
        add_poly([(p0[0], p0[1], 0), (p1[0], p1[1], 0), (p1[0], p1[1], h), (p0[0], p0[1], h)],
                 shade(STONE, light(nx, ny, 0)), key=dc - 0.004)
    # near roof strips drawn last over the court hole: rebuild roof as 4 strips
    strips = [(a, b, la, r), (a, b + lb - r, la, r), (a, b, r, lb), (a + la - r, b, r, lb)]
    for (sa, sb, sla, slb) in strips:
        q = [ab2xy(sa, sb), ab2xy(sa + sla, sb), ab2xy(sa + sla, sb + slb), ab2xy(sa, sb + slb)]
        add_poly([(p[0], p[1], h) for p in q], shade(ROOF_PLANT, 0.92), key=dc - 0.005)


def tree(a, b, z, r=5.0, key_bias=-0.5):
    (px, py), d = P(a, b, z + r)
    if d < 5:
        return
    rr = max(1.2, F * r / d)
    prims.append((d + key_bias, 'ell', ((px - rr, py - rr * 0.9, px + rr, py + rr * 0.9), shade(TREE, 0.9 + 0.2 * random.random()))))


# ---------------- landmarks ----------------
PLAZA = (-110, 130, -95, 90)        # a0,a1,b0,b1 Haukaypata
KUSI = (-150, -40, -250, -130)      # Kusipata, across the Saphy channel
QORI_C = (500.0, -60.0)             # Qorikancha centre (a,b)
STOP = (1250.0, 1500.0, -250.0, -90.0)  # tram forecourt (a0,a1,b0,b1)
AVE_B = -170.0                      # avenue centreline
RAIL_B = -980.0                     # valley rail centreline, among the right-hand towers


def in_rect(a, b, r, pad=0.0):
    return r[0] - pad < a < r[1] + pad and r[2] - pad < b < r[3] + pad


def qorikancha():
    """four long halls round one paved court inside ONE continuous enclosure wall of fitted ashlar; the enclosure's near
    (west) end is the curved wall, unroofed, with one thin gold band along its top; maize terraces to the south-west"""
    ca, cb = QORI_C
    la, lb = 96.0, 78.0       # court, along a and b
    d, hh = 22.0, 10.0        # hall depth and height
    gap = 8.0                 # short corner gaps, closed by the enclosure wall
    a0, a1 = ca - la / 2, ca + la / 2
    b0, b1 = cb - lb / 2, cb + lb / 2
    key = cam(*ab2xy(ca, cb), 0)[0]
    e = 6.0                   # lane between halls and enclosure
    ea0, ea1, eb0, eb1 = a0 - d - e, a1 + d + e, b0 - d - e, b1 + d + e
    q = [ab2xy(ea0 - 30, eb0 - 8), ab2xy(ea1 + 8, eb0 - 8), ab2xy(ea1 + 8, eb1 + 8), ab2xy(ea0 - 30, eb1 + 8)]
    add_poly([(p[0], p[1], 0.3) for p in q], (214, 208, 194), key=key + 59)
    box(a0 + gap / 2, b0 - d, la - gap, d, hh, WALLSTONE, BRONZE)
    box(a0 + gap / 2, b1, la - gap, d, hh, WALLSTONE, BRONZE)
    box(a1, b0 + gap / 2, d, lb - gap, hh, WALLSTONE, BRONZE)
    box(a0 - d, b0 + gap / 2, d, lb - gap, hh, WALLSTONE, BRONZE)
    # the continuous enclosure wall (7 m) on three straight sides
    t = 1.6
    for (sa, sb, la_, lb_) in ((ea0, eb0, ea1 - ea0, t), (ea0, eb1 - t, ea1 - ea0, t), (ea1 - t, eb0, t, eb1 - eb0)):
        box(sa, sb, la_, lb_, 7.0, WALLSTONE, (206, 198, 182), key_bias=-0.5)
    # the near (west) side: straight wall with ONE short curved bow in its middle third, open to the sky, the one thin
    # gold band along the top of the bow only
    R = 26.0
    cbm = (eb0 + eb1) / 2
    for (sb0, sb1) in ((eb0, cbm - R), (cbm + R, eb1)):
        box(ea0, sb0, t, sb1 - sb0, 7.0, WALLSTONE, (206, 198, 182), key_bias=-0.5)
    n = 18
    arc = [(ea0 - 0.8 * R * math.sin(math.pi * i / n), cbm - R * math.cos(math.pi * i / n)) for i in range(n + 1)]
    cxy = ab2xy(ea0, cbm)
    for i in range(n):
        (pa0, pb0), (pa1, pb1) = arc[i], arc[i + 1]
        x0, y0 = ab2xy(pa0, pb0)
        x1, y1 = ab2xy(pa1, pb1)
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        nx, ny = mx - cxy[0], my - cxy[1]
        l = math.hypot(nx, ny) or 1
        if (CAM[0] - mx) * nx + (CAM[1] - my) * ny <= 0:
            continue
        dc = cam(mx, my, 4)[0] - 1
        add_poly([(x0, y0, 0), (x1, y1, 0), (x1, y1, 6.2), (x0, y0, 6.2)], shade(WALLSTONE, light(nx / l, ny / l, 0)), key=dc)
        add_poly([(x0, y0, 6.2), (x1, y1, 6.2), (x1, y1, 7.0), (x0, y0, 7.0)], GOLD, key=dc - 0.01)


def saqsaywaman():
    """three retaining walls one above another on the lawn side of the knob, each a continuous sawtooth of sharp V points
    (salients toward the lawn, -a), giant pillowed polygonal boulders; a grass terrace behind each wall"""
    levels = ((-790.0, 192.0, 9.0), (-750.0, 202.0, 8.0), (-712.0, 211.0, 7.0))
    for i, (a_base, z0, h) in enumerate(levels):
        b0, b1 = 230.0 + i * 18, 700.0 - i * 18
        tooth, depth = 40.0, 28.0
        pts = []
        b = b0
        k = 0
        while b <= b1 + 0.1:
            pts.append((a_base - (depth if k % 2 == 1 else 0.0), b))
            b += tooth / 2
            k += 1
        nxt = levels[i + 1][0] - 22.0 if i < 2 else -640.0
        # the terrace top behind this wall, at the wall's crest height, back to the next wall
        top = [ab2xy(a, b) for (a, b) in pts] + [ab2xy(nxt, pts[-1][1]), ab2xy(nxt, pts[0][1])]
        dct = cam(*ab2xy(a_base + 10, (b0 + b1) / 2), z0 + h)[0]
        add_poly([(p[0], p[1], z0 + h) for p in top], shade(LAWN, 1.04), key=dct)
        for jx in range(len(pts) - 1):
            (a0, bb0), (a1, bb1) = pts[jx], pts[jx + 1]
            x0, y0 = ab2xy(a0, bb0)
            x1, y1 = ab2xy(a1, bb1)
            ex, ey = x1 - x0, y1 - y0
            nx, ny = ey, -ex
            l = math.hypot(nx, ny)
            nx, ny = nx / l, ny / l
            if (CAM[0] - (x0 + x1) / 2) * nx + (CAM[1] - (y0 + y1) / 2) * ny < 0:
                nx, ny = -nx, -ny
            col = shade(WALLSTONE, 1.08 if jx % 2 == 0 else 0.62)
            dc = cam((x0 + x1) / 2, (y0 + y1) / 2, z0)[0] - 1
            add_poly([(x0, y0, z0), (x1, y1, z0), (x1, y1, z0 + h), (x0, y0, z0 + h)], col, key=dc)
            # boulder joints: two or three giant pillowed polygons per face, irregular many-sided outlines
            n = random.choice((2, 3))
            cuts = sorted(random.uniform(0.2, 0.8) for _ in range(n - 1))
            ts = [0.0] + cuts + [1.0]
            jc = shade(WALLSTONE, 0.55)
            for t in ts[1:-1]:
                zs = [z0, z0 + h * random.uniform(0.3, 0.5), z0 + h * random.uniform(0.55, 0.8), z0 + h]
                pl = []
                for q, zz in enumerate(zs):
                    tt = t + random.uniform(-0.07, 0.07) * (q % 2)
                    pl.append(proj(x0 + ex * tt, y0 + ey * tt, zz)[0])
                prims.append((dc - 0.01, 'line', (pl, jc, 1)))
            for q in range(len(ts) - 1):
                if random.random() < 0.6:
                    ta, tb = ts[q], ts[q + 1]
                    zz = z0 + h * random.uniform(0.3, 0.6)
                    pl = [proj(x0 + ex * ta, y0 + ey * ta, zz)[0], proj(x0 + ex * (ta + tb) / 2, y0 + ey * (ta + tb) / 2, zz + h * 0.12)[0], proj(x0 + ex * tb, y0 + ey * tb, zz)[0]]
                    prims.append((dc - 0.01, 'line', (pl, jc, 1)))


def contour_rows():
    """three-storey stone row houses with planted roofs along the contours of the lower slopes, below z 330, broken into
    runs with gaps; never a tower on a slope"""
    for side in (1, -1):
        for L in range(30, 330, 42):
            a = TOWER_LINE - 400.0
            while a < 16000:
                seg = random.uniform(90, 220) * (1 + a / 8000)
                if random.random() < 0.8:
                    if side > 0:
                        b = foot_left(a) - 1100 * math.log(1 - L / 820.0)
                    else:
                        b = foot_right(a) + 1100 * math.log(1 - L / 860.0) - 12
                    z = zf(a + seg / 2, b + 6)
                    box(a, b, seg, 12, 10, (176, 170, 158), ROOF_PLANT, z0=z - 2, key_bias=-2)
                a += seg + random.uniform(20, 60) * (1 + a / 8000)

def tram_stop():
    a0, a1, b0, b1 = STOP
    q = [ab2xy(a0, b0), ab2xy(a1, b0), ab2xy(a1, b1), ab2xy(a0, b1)]
    key = cam(*ab2xy((a0 + a1) / 2, (b0 + b1) / 2), 0)[0]
    add_poly([(p[0], p[1], 0.3) for p in q], (212, 204, 188), key=key + 80)
    # one long raised stone platform between the two pairs, under a flat bronze roof on square stone pillars
    pa0, pa1, pb0, pb1 = a0 + 40, a1 - 10, AVE_B - 3.5, AVE_B + 3.5
    box(pa0, pb0, pa1 - pa0, pb1 - pb0, 1.0, WALLSTONE, (206, 198, 182), key_bias=-0.2)
    for aa in range(int(pa0) + 6, int(pa1), 22):
        box(aa, AVE_B - 0.8, 1.6, 1.6, 4.5, STONE, STONE, z0=1.0, key_bias=-0.3)
    box(pa0 + 4, pb0 - 1, pa1 - pa0 - 8, pb1 - pb0 + 2, 0.5, BRONZE, BRONZE, z0=5.5, key_bias=-0.6)

def rails_and_avenue():
    # avenue: from the stop out into the valley; ochre lane with two pairs of rails and a grass strip between them
    far = 14000.0
    lane_w = 26.0
    a_start = STOP[0] + 20
    for (aa0, aa1) in ((a_start, TOWER_LINE), (TOWER_LINE, far)):
        q = [ab2xy(aa0, AVE_B - 22), ab2xy(aa1, AVE_B - 22), ab2xy(aa1, AVE_B + 22), ab2xy(aa0, AVE_B + 22)]
        add_poly([(p[0], p[1], 0.4) for p in q], (206, 200, 186), key=cam(*ab2xy(aa0, AVE_B), 0)[0] + 70)
        q = [ab2xy(aa0, AVE_B - lane_w / 2), ab2xy(aa1, AVE_B - lane_w / 2), ab2xy(aa1, AVE_B + lane_w / 2), ab2xy(aa0, AVE_B + lane_w / 2)]
        add_poly([(p[0], p[1], 0.5) for p in q], OCHRE_LANE, key=cam(*ab2xy(aa0, AVE_B), 0)[0] + 69)
    gauge = 1.4
    a_plat = STOP[0] + 40
    gs = a_plat + 30
    q = [ab2xy(gs, AVE_B - 3.5), ab2xy(far, AVE_B - 3.5), ab2xy(far, AVE_B + 3.5), ab2xy(gs, AVE_B + 3.5)]
    add_poly([(p[0], p[1], 0.55) for p in q], (120, 140, 80), key=cam(*ab2xy(gs, AVE_B), 0)[0] + 68)
    for side in (-1, 1):
        cb = AVE_B + side * 6.5
        for r in (-gauge / 2, gauge / 2):
            pl = [P(a, cb + r, 0.6)[0] for a in (a_plat - 10, far)]
            prims.append((cam(*ab2xy(a_plat, cb), 0)[0] + 60, 'line', (pl, RAIL, 2)))
    # one crossover beyond the platform end
    xa = a_plat + (STOP[1] - STOP[0])
    for r in (-gauge / 2, gauge / 2):
        pl = [P(xa, AVE_B - 6.5 + r, 0.6)[0], P(xa + 60, AVE_B + 6.5 + r, 0.6)[0]]
        prims.append((cam(*ab2xy(xa, AVE_B), 0)[0] + 59, 'line', (pl, RAIL, 2)))
    a = a_start + 10
    while a < 9000:
        for bb in (AVE_B - 18, AVE_B + 18):
            tree(a, bb, 0, r=4.5)
        a += 14 if a < 3000 else 22
    for (ta, side) in ((STOP[0] + 70, -1), (STOP[0] + 130, 1), (2600, 1), (4200, -1), (6400, 1)):
        box(ta, AVE_B + side * 6.5 - 1.3, 30, 2.6, 3.4, TRAM, (214, 210, 198), z0=0.6, key_bias=-1)

def valley_rail():
    """down the right of the floor on flat stone beams over square stone piers, no arches; piers 7 m"""
    b = RAIL_B
    a = TOWER_LINE
    hdeck = 7.0
    while a < 9000:
        if zf(a, b) < 3:
            box(a, b - 1.5, 3, 3, hdeck, STONE, STONE, key_bias=-0.1)
        a += 30
    for (aa0, aa1) in ((TOWER_LINE, 9000),):
        seg = 60.0
        aa = aa0
        while aa < aa1:
            box(aa, b - 4, seg, 8, 1.6, (176, 170, 158), (150, 146, 138), z0=hdeck, key_bias=-0.2)
            aa += seg
    for ta in (2300.0, 3800.0):
        box(ta, b - 1.6, 80, 3.2, 3.6, TRAM, (210, 206, 196), z0=hdeck + 1.6, key_bias=-0.5)


TOWER_GREYS = ((150, 148, 142), (160, 156, 148), (142, 140, 136), (166, 152, 146), (156, 146, 140), (170, 166, 158))
OCHRE_TOPS = ((186, 140, 86), (170, 104, 72), (176, 120, 80))


def tower_field():
    """plain windowless massing: broad square T1 towers in continuous six-storey court blocks, slope foot to slope foot,
    20 km down the valley; the Wanchaq cluster right of centre"""
    a = TOWER_LINE + 15
    while a < 20000:
        pa = 66.0 if a < 5000 else 84.0 if a < 10000 else 110.0
        fl, fr = foot_left(a), foot_right(a)
        b = fr + 15 + random.uniform(0, 15)
        while b < fl - 25:
            pb = pa * random.uniform(0.9, 1.15)
            bm = b + pb / 2
            if abs(bm - AVE_B) < 40 + pb / 2 - 10 or abs(bm - RAIL_B) < 12 + pb / 2 - 10:
                b += pb
                continue
            wan = 3000 < a < 4600 and -1300 < bm < -260
            r = random.random()
            if (wan and r < 0.8) or r < 0.42:
                s_ = random.uniform(30, 45)
                if wan:
                    h = random.uniform(60, 66)
                else:
                    h = random.choice((33, 36, 40, 43, 46, 50))
                h = min(h, 2.0 * s_)
                col = random.choice(TOWER_GREYS)
                sa, sb = a + random.uniform(0, max(1, pa - s_ - 10)), b + random.uniform(0, max(1, pb - s_ - 10))
                if random.random() < 0.25 and not wan or (wan and random.random() < 0.3):
                    hb = h * random.uniform(0.6, 0.75)
                    box(sa, sb, s_, s_, hb, col, col)
                    box(sa, sb, s_, s_, h - hb, random.choice(OCHRE_TOPS), ROOF_PLANT, z0=hb, key_bias=-0.05)
                else:
                    box(sa, sb, s_, s_, h, col, ROOF_PLANT)
            else:
                la_, lb_ = pa - 12, pb - 12
                h = random.choice((13.0, 16.5, 20.0))
                box(a, b, la_, lb_, h, (164, 160, 150), ROOF_PLANT)
                if la_ > 36 and lb_ > 36 and a < 9000:
                    c = [ab2xy(a + 12, b + 12), ab2xy(a + la_ - 12, b + 12), ab2xy(a + la_ - 12, b + lb_ - 12), ab2xy(a + 12, b + lb_ - 12)]
                    add_poly([(p[0], p[1], h + 0.1) for p in c], (96, 120, 72), key=cam(*ab2xy(a + la_ / 2, b + lb_ / 2), h)[0] - 0.02)
            b += pb
        a += pa


def core():
    """the puma core: two-storey kancha courts of varied size round open courts, narrow walk-only lanes"""
    a = -1150.0
    while a < TOWER_LINE - 40:
        pa = random.choice((58.0, 66.0, 74.0, 90.0))
        b = -1340.0 + random.uniform(0, 30)
        while b < 1040:
            pb = random.choice((52.0, 64.0, 80.0, 96.0, 120.0))
            la = pa - random.uniform(8, 12)
            lb = pb - random.uniform(8, 12)
            am, bm = a + la / 2, b + lb / 2
            ok = all(floor_zone(a + da, b + db) for da in (0, la) for db in (0, lb))
            if ok and a + la < TOWER_LINE - 6:
                if in_rect(am, bm, PLAZA, 40) or in_rect(am, bm, KUSI, 40):
                    pass
                elif in_rect(am, bm, (QORI_C[0] - 120, QORI_C[0] + 90, QORI_C[1] - 85, QORI_C[1] + 85), 30):
                    pass
                elif in_rect(am, bm, STOP, 45):
                    pass
                elif abs(bm - AVE_B) < 60 and am > STOP[0] - 40:
                    pass
                else:
                    if lb > 100 and random.random() < 0.6:
                        kancha(a, b, la, lb / 2 - 2, random.choice((7.0, 7.5, 8.0)))
                        kancha(a, b + lb / 2 + 2, la, lb / 2 - 2, random.choice((7.0, 7.5, 8.0)))
                    else:
                        kancha(a, b, la, lb, random.choice((7.0, 7.5, 8.0)), depth_ring=random.choice((10.0, 11.0, 13.0)))
                    if random.random() < 0.55:
                        tree(a + la / 2 + random.uniform(-6, 6), b + lb / 2 + random.uniform(-6, 6), 0, r=4.0, key_bias=-0.004 + 0.002)
            b += pb
        a += pa


def plazas():
    for r, col in ((PLAZA, (222, 216, 202)), (KUSI, (218, 212, 198))):
        q = [ab2xy(r[0], r[2]), ab2xy(r[1], r[2]), ab2xy(r[1], r[3]), ab2xy(r[0], r[3])]
        add_poly([(p[0], p[1], 0.3) for p in q], col, key=cam(*ab2xy((r[0] + r[1]) / 2, (r[2] + r[3]) / 2), 0)[0] + 90)
    # knee-high ushnu: a square dais of two low steps
    box(-7, -7, 14, 14, 0.5, WALLSTONE, WALLSTONE, key_bias=-1)
    box(-4, -4, 8, 8, 0.9, WALLSTONE, (190, 184, 170), key_bias=-1.2)
    # the narrow stone-lined Saphy channel between the plazas
    pl = [P(-260, -112, 0.4)[0], P(200, -112, 0.4)[0]]
    prims.append((cam(*ab2xy(-30, -112), 0)[0] + 85, 'line', (pl, (120, 136, 140), 3)))
    # people: small dark specks in loose clusters
    for _ in range(46):
        ca, cb = random.uniform(-90, 110), random.uniform(-80, 80)
        for _ in range(random.randint(2, 9)):
            (px, py), d = P(ca + random.gauss(0, 4), cb + random.gauss(0, 4), 0.9)
            prims.append((d - 2, 'dot', (px, py, (58, 52, 46))))


def hill_trees():
    for _ in range(420):
        a = random.uniform(-1150, -230)
        b = random.uniform(-500, 900)
        z = zf(a, b)
        if z < 5:
            continue
        if -830 < a < -640 and 140 < b < 720:   # keep the walls and the lawn in front clear
            continue
        if a < -790 and 120 < b < 720:
            continue
        tree(a, b, z, r=random.uniform(3.5, 6.0), key_bias=-0.6)
    for _ in range(900):
        a = random.uniform(-600, 6000)
        b = random.uniform(-3500, 3500)
        z = zf(a, b)
        if 20 < z < 380 and random.random() < 0.6:
            tree(a, b, z, r=random.uniform(4, 7), key_bias=-0.6)


def mountains(dr):
    # far brown ranges closing the valley; Ausangate a long serrated ice ridge of several sharp summits behind them
    base = CY - F * math.tan(PITCH) + 14
    vx = CX - F * math.tan(math.radians(2.0))
    top = proj(CAM[0] + 87000 * math.sin(math.radians(110)), CAM[1] + 87000 * math.cos(math.radians(110)), 2985)[0][1]
    peaks = [(-360, 40), (-300, 26), (-240, 31), (-196, 12), (-150, 19), (-104, 3), (-82, 9), (-44, -6), (-12, 5), (30, 1),
             (62, 14), (118, 8), (170, 22), (236, 17), (300, 33), (360, 42)]
    pts = [(vx - 420, base)]
    for i, (dx, dy) in enumerate(peaks):
        pts.append((vx + dx, top + dy))
        if i < len(peaks) - 1:
            nx_ = (dx + peaks[i + 1][0]) / 2
            pts.append((vx + nx_ + 7 * math.sin(i * 2.3), top + max(dy, peaks[i + 1][1]) + 9 + 9 * abs(math.sin(i * 1.9))))
    pts.append((vx + 420, base))
    dr.polygon(pts, fill=(240, 243, 248))
    for (dx, dy) in peaks[::2]:
        dr.line([(vx + dx, top + dy + 4), (vx + dx + 14, base)], fill=(200, 208, 220), width=2)
    # nearer brown ranges hiding the massif's foot
    rp = []
    for i in range(0, W + 1, 30):
        y = top + 34 + 10 * math.sin(i / 140.0) + 6 * math.sin(i / 47.0) + (0 if abs(i - vx) < 500 else 14 * math.sin(i / 300.0))
        rp.append((i, y))
    dr.polygon([(0, H)] + rp + [(W, H)], fill=(170, 160, 150))

def main():
    img = Image.new('RGB', (W, H), (176, 204, 232))
    dr = ImageDraw.Draw(img)
    # sky gradient
    for y in range(int(CY)):
        t = y / CY
        dr.line([(0, y), (W, y)], fill=(int(150 + 70 * t), int(186 + 40 * t), int(226 + 10 * t)))
    mountains(dr)
    terrain()
    floor()
    tower_field()
    core()
    plazas()
    qorikancha()
    saqsaywaman()
    tram_stop()
    rails_and_avenue()
    valley_rail()
    hill_trees()
    contour_rows()
    prims.sort(key=lambda p: -p[0])
    for d, kind, data in prims:
        if kind == 'poly':
            pp, col, ol = data
            xs = [p[0] for p in pp]
            ys = [p[1] for p in pp]
            if max(xs) < -50 or min(xs) > W + 50 or max(ys) < -50 or min(ys) > H + 50:
                continue
            dr.polygon(pp, fill=col, outline=ol)
        elif kind == 'line':
            pl, col, wd = data
            dr.line(pl, fill=col, width=wd)
        elif kind == 'ell':
            box_, col = data
            dr.ellipse(box_, fill=col)
        elif kind == 'dot':
            px, py, col = data
            dr.rectangle([px - 1, py - 1, px + 1, py + 1], fill=col)
    img.save(f'{OUT}/qosqo_valley_layout_t6.png')
    print('saved', f'{OUT}/qosqo_valley_layout_t6.png', 'tower line y =', round(P(TOWER_LINE, 0, 0)[0][1]),
          'plaza y =', round(P(0, 0, 0)[0][1]), 'qori', [round(c) for c in P(*QORI_C, 0)[0]])


main()
