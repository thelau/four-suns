"""Code-drawn references for r151_mexica_g (city_kit p3, p4, p8). Flat elevations and a section,
plain colours, no text, numbers or letters anywhere."""
import math
import random
import sys
from PIL import Image, ImageDraw

OUT = sys.argv[1]
S = 2  # supersampling
W, H = 2400, 1350

SKY = (216, 217, 218)
RED = (168, 74, 58)
RED_D = (110, 44, 38)
PIER = (142, 58, 44)
CREAM = (227, 211, 176)
TURQ = (62, 156, 151)
OCHRE = (181, 82, 59)
WHITE = (240, 234, 220)
LOUVRE_BG = (58, 46, 38)
BRONZE = (176, 134, 72)
DARK = (35, 38, 34)
GREEN = (66, 106, 60)
GREEN_D = (48, 80, 46)
TRUNK = (70, 52, 40)
STEEL = (78, 82, 86)
STEEL_L = (130, 134, 138)
CABLE = (40, 40, 42)
GREY_BEAM = (154, 156, 156)
GREY_BEAM_D = (118, 120, 120)
STONE = (126, 126, 120)
STONE_D = (100, 100, 96)
SALT = (232, 230, 222)
WATER = (150, 164, 162)
WATER_D = (128, 144, 142)
CAB_RED = (155, 47, 38)
CAB_CREAM = (232, 220, 192)
GLASS = (52, 60, 66)
HAZE = (196, 186, 182)


def canvas(bg=SKY):
    im = Image.new("RGB", (W * S, H * S), bg)
    return im, ImageDraw.Draw(im)


def R(d, x0, y0, x1, y1, fill, outline=None, width=0):
    d.rectangle([x0 * S, y0 * S, x1 * S, y1 * S], fill=fill, outline=outline, width=width * S)


def L(d, pts, fill, width):
    d.line([(x * S, y * S) for x, y in pts], fill=fill, width=int(width * S), joint="curve")


def E(d, x0, y0, x1, y1, fill=None, outline=None, width=0):
    d.ellipse([x0 * S, y0 * S, x1 * S, y1 * S], fill=fill, outline=outline, width=int(width * S))


def P(d, pts, fill):
    d.polygon([(x * S, y * S) for x, y in pts], fill=fill)


def save(im, name):
    im = im.resize((W, H), Image.LANCZOS)
    im.save(f"{OUT}/{name}.png", optimize=True)


def louvre(d, x, y, w, h):
    R(d, x, y, x + w, y + h, LOUVRE_BG)
    n = max(3, int(h / 11))
    for i in range(1, n + 1):
        yy = y + i * h / (n + 1)
        L(d, [(x + 3, yy), (x + w - 3, yy)], BRONZE, max(2, h / 22))


def tree(d, cx, base, r):
    L(d, [(cx, base), (cx, base - r * 1.2)], TRUNK, r / 5)
    E(d, cx - r, base - r * 2.6, cx + r, base - r * 0.6, fill=GREEN)


def hook_band(d, x0, x1, y0, y1, bg, ink):
    """Continuous xicalcoliuhqui band: stepped hooks rising from one unbroken base line."""
    R(d, x0, y0, x1, y1, bg)
    h = y1 - y0
    base_h = h * 0.16
    R(d, x0, y1 - base_h, x1, y1, ink)  # unbroken base line
    R(d, x0, y0, x1, y0 + h * 0.08, ink)  # thin top line
    unit = h * 1.25
    x = x0 - unit * 0.3
    top = y0 + h * 0.14
    bot = y1 - base_h
    while x < x1:
        steps = 3
        sw = unit * 0.16
        sh = (bot - top) * 0.62 / steps
        for i in range(steps):
            R(d, x + i * sw, bot - (i + 1) * sh, x + unit * 0.62, bot, ink)
        # hook: ring at the top of the step run, joined to it
        cx = x + unit * 0.62
        cy = top + (bot - top) * 0.28
        r = (bot - top) * 0.26
        E(d, cx - r, cy - r, cx + r, cy + r, fill=ink)
        ri = r * 0.45
        E(d, cx - ri + r * 0.12, cy - ri, cx + ri + r * 0.12, cy + ri, fill=bg)
        R(d, cx - r * 0.35, cy, cx + r * 0.1, bot, ink)
        x += unit
    # clip overflow at band ends
    R(d, x1, y0 - 2, x1 + unit * 2, y1 + 2, SKY)
    R(d, x0 - unit * 2, y0 - 2, x0, y1 + 2, SKY)


def blocks_row(d, x0, x1, top_choices, bottom, rng, win=26, pitch=44, cols=(OCHRE, CREAM, TURQ), roofs=True):
    """Courtyard blocks wall to wall, one colour per lot, louvred window grid, flat roof gardens."""
    x = x0
    k = 0
    while x < x1:
        lw = rng.choice([5, 6, 7]) * pitch
        top = rng.choice(top_choices)
        c = cols[k % len(cols)]
        k += 1
        R(d, x, top, x + lw, bottom, c)
        R(d, x, top + 10, x + lw, top + 14, WHITE)
        yy = top + 30
        while yy + win < bottom - 6:
            xx = x + (pitch - win) / 2
            while xx + win < x + lw - 4:
                louvre(d, xx, yy, win, win)
                xx += pitch
            yy += pitch
        if roofs:
            gx = x + 12
            while gx < x + lw - 30:
                if rng.random() < 0.55:
                    E(d, gx, top - 22, gx + 34, top + 4, fill=GREEN_D)
                elif rng.random() < 0.5:
                    R(d, gx, top - 14, gx + 22, top, CREAM)  # stucco roof cistern
                gx += 46
        x += lw


# ---------------------------------------------------------------- p3
def draw_p3():
    im, d = canvas()
    rng = random.Random(3)
    # far towers in haze (broad, clusters), behind the city at right
    for cx, tw, th in [(1180, 150, 470), (1340, 140, 400), (1480, 160, 520), (1800, 150, 440),
                       (1950, 140, 380), (2090, 160, 500), (2330, 150, 420)]:
        col = rng.choice([(176, 112, 96), (176, 112, 96), (204, 190, 164), (112, 160, 156)])
        R(d, cx - tw / 2, 1040 - th, cx + tw / 2, 1040, col)
        for yy in range(int(1040 - th + 20), 1030, 30):
            for xx in range(int(cx - tw / 2 + 12), int(cx + tw / 2 - 12), 22):
                R(d, xx, yy, xx + 10, yy + 10, tuple(max(0, v - 50) for v in col))
    # near city: eight-storey courtyard blocks wall to wall
    blocks_row(d, 1000, 2400, [960, 975, 990], 1350, rng)

    # tower: x 250..980, storey 80
    tx0, tx1 = 250, 980
    st = 80
    pitch = (tx1 - tx0) / 8
    win = 46
    y = 110
    hook_band(d, tx0, tx1, y, y + 58, RED, (22, 20, 18))
    y += 58
    R(d, tx0, y, tx1, y + 10, WHITE)
    y += 10

    def rows(y, n):
        R(d, tx0, y, tx1, y + n * st, RED)
        for r in range(n):
            for c in range(8):
                louvre(d, tx0 + c * pitch + (pitch - win) / 2, y + r * st + (st - win) / 2, win, win)
        return y + n * st

    y = rows(y, 5)
    # sky garden: two storeys, open to the right corner
    sg0, sg1 = y, y + 2 * st
    R(d, tx0, sg0, tx1, sg0 + 14, RED)  # ceiling slab edge
    R(d, tx0, sg0 + 14, tx1, sg1 - 12, DARK)
    R(d, tx0, sg1 - 12, tx1, sg1, (190, 178, 160))  # floor slab edge
    for px in (tx0, tx0 + 3 * pitch):
        R(d, px, sg0, px + 22, sg1, RED)
    for cx in range(int(tx0 + 50), 660, 62):
        tree(d, cx, sg1 - 12, 26)
    # station: bullwheel under the ceiling, frame, rail, docked cabin
    cx, cy, rx, ry = 820, sg0 + 38, 112, 19
    for hx in (cx - 60, cx, cx + 60):
        L(d, [(hx, sg0 + 14), (hx, cy - 4)], STEEL, 8)
    E(d, cx - rx, cy - ry, cx + rx, cy + ry, fill=STEEL, outline=STEEL_L, width=5)
    E(d, cx - 22, cy - 6, cx + 22, cy + 6, fill=STEEL_L)
    # cable wraps the far (left) half of the wheel, then two strands leave right from top and bottom
    arc = [(cx + rx * math.cos(t), cy + ry * math.sin(t)) for t in [math.pi / 2 + i * math.pi / 40 for i in range(41)]]
    up_y, lo_y = cy - ry, cy + ry
    CAB_IN = (168, 172, 176)

    def strand(y0, x_start, sag, drop):
        pts = []
        x_end = W + 10
        for i in range(81):
            t = i / 80
            x = x_start + (x_end - x_start) * t
            pts.append((x, y0 + drop * t + sag * 4 * t * (1 - t)))
        return pts

    upper = strand(up_y, cx, 26, 80)
    lower = strand(lo_y, cx, 26, 80)
    L(d, upper, CABLE, 5)
    L(d, lower, CABLE, 5)
    L(d, [p for p in upper if p[0] <= tx1], CAB_IN, 5)
    L(d, [p for p in lower if p[0] <= tx1], CAB_IN, 5)
    L(d, arc, CAB_IN, 6)
    # station rail under the near rim, joining the lower strand
    L(d, [(cx - 130, lo_y + 8), (cx - 20, lo_y + 8), (cx + 30, lo_y + 2), (cx + 60, lo_y)], STEEL_L, 7)

    def cabin(x, rail_y, open_doors):
        arm_top = rail_y
        L(d, [(x, arm_top), (x, arm_top + 20)], STEEL_L, 6)
        E(d, x - 7, arm_top - 7, x + 7, arm_top + 7, fill=STEEL_L)  # single grip
        bx0, bx1 = x - 38, x + 38
        by0 = arm_top + 20
        R(d, bx0, by0, bx1, by0 + 5, (90, 90, 92))
        R(d, bx0, by0 + 5, bx1, by0 + 32, CAB_CREAM)
        R(d, bx0, by0 + 32, bx1, by0 + 62, CAB_RED)
        for k in range(3):
            R(d, bx0 + 6 + k * 23, by0 + 10, bx0 + 23 + k * 23, by0 + 28, GLASS)
        if open_doors:
            R(d, x - 11, by0 + 9, x + 11, by0 + 62, (22, 22, 22))
        return by0 + 62

    bottom = cabin(cx - 90, lo_y + 8, True)
    # platform with rail at the docked cabin
    R(d, cx - 170, sg1 - 20, tx1, sg1 - 12, (170, 160, 146))
    L(d, [(cx - 170, sg1 - 40), (cx - 140, sg1 - 40)], STEEL_L, 3)
    L(d, [(cx - 170, sg1 - 40), (cx - 170, sg1 - 20)], STEEL_L, 3)
    # outer cabin on the lower strand, heading away
    t = (1520 - cx) / (W + 10 - cx)
    ycab = lo_y + 80 * t + 26 * 4 * t * (1 - t)
    cabin(1520, ycab, False)

    y = sg1
    R(d, tx0, y, tx1, y + 10, WHITE)
    y += 10
    y = rows(y, 5)
    R(d, tx0, y, tx1, y + 10, WHITE)
    y += 10
    rows(y, 3)
    save(im, "p3_station_elevation")


# ---------------------------------------------------------------- p4
def draw_p4():
    im, d = canvas()
    rng = random.Random(4)
    # water and quay
    R(d, 0, 1185, W, H, WATER)
    for k in range(14):
        yy = 1200 + k * 11
        L(d, [(0, yy), (W, yy)], WATER_D, 2)
    R(d, 0, 1112, W, 1185, STONE)
    for yy in (1130, 1150, 1168):
        L(d, [(0, yy), (W, yy)], STONE_D, 2)
    R(d, 0, 1100, W, 1112, (196, 190, 178))  # quay walk edge
    # block geometry
    top_parapet = 128
    stripe_top = 168
    wall_top = 180
    storey = 148
    wall_bot = wall_top + 5 * storey  # 920
    arc_top = wall_bot + 12  # white stripe 920..932
    arc_bot = 1100
    pitch = 140
    win = 82
    lots = [(-120, OCHRE), (440, CREAM), (1000, TURQ), (1560, OCHRE), (2120, CREAM)]
    lot_w = 4 * pitch
    for x0, col in lots:
        x1 = x0 + lot_w
        R(d, x0, top_parapet, x1, wall_bot, col)
        R(d, x0, stripe_top - 10, x1, stripe_top, WHITE)  # thin stripe under the parapet
        for r in range(5):
            for c in range(4):
                louvre(d, x0 + c * pitch + (pitch - win) / 2, wall_top + r * storey + (storey - win) / 2 + 6, win, win)
    R(d, 0, wall_bot, W, arc_top, WHITE)  # thin stripe over the arcade
    # arcade: square red piers, flat lintel, dark shop openings, awnings, round plaques
    R(d, 0, arc_top, W, arc_top + 26, PIER)  # flat lintel
    R(d, 0, arc_top + 26, W, arc_bot, (46, 40, 36))
    for px in range(-120, W + 140, pitch * 2):
        R(d, px - 22, arc_top + 26, px + 22, arc_bot, PIER)
    gate_x = 1140
    for px in range(-120, W, pitch * 2):
        mx = px + pitch
        if abs(mx - gate_x) < 10:
            R(d, mx - 110, arc_top + 26, mx + 110, arc_bot, (92, 132, 84))  # court seen through the gateway
            for tx in (mx - 60, mx + 10, mx + 70):
                tree(d, tx, arc_bot - 4, 22)
            continue
        col = rng.choice([(226, 214, 186), (52, 120, 116), (160, 70, 52)])
        P(d, [(mx - 112, arc_top + 30), (mx + 112, arc_top + 30), (mx + 124, arc_top + 62), (mx - 124, arc_top + 62)], col)
        E(d, mx - 18, arc_top + 76, mx + 18, arc_top + 112, fill=(234, 226, 206))
    # parapet top and roof garden
    R(d, 0, top_parapet - 4, W, top_parapet, (200, 190, 175))
    gx = 20
    while gx < W:
        k = rng.random()
        if k < 0.45:
            E(d, gx, top_parapet - 46, gx + 60, top_parapet + 2, fill=GREEN_D)
        elif k < 0.7:
            P(d, [(gx, top_parapet - 4), (gx + 70, top_parapet - 4), (gx + 80, top_parapet - 30), (gx + 10, top_parapet - 30)], (70, 86, 110))
        gx += 90
    save(im, "p4_block_elevation")


# ---------------------------------------------------------------- p8 section
def draw_p8_section():
    im, d = canvas()
    R(d, 0, 1130, W, H, WATER)
    for k in range(12):
        L(d, [(0, 1145 + k * 17), (W, 1145 + k * 17)], WATER_D, 2)
    # geometry: 1 m = 70 px
    m = 70
    cxl, cxr = 870, 1530  # beam centres, 9.4 m apart
    bw, bd = 3 * m, 2 * m
    btop = 560
    bbot = btop + bd
    cb_top, cb_bot = bbot, bbot + 90
    R(d, cxl - bw / 2 - 90, cb_top, cxr + bw / 2 + 90, cb_bot, PIER)  # crossbeam
    for cx in (cxl, cxr):
        R(d, cx - m, cb_bot, cx + m, 1135, PIER)  # square pier under each beam
        R(d, cx - m - 10, 1100, cx + m + 10, 1135, RED_D)  # plain pier foot
        R(d, cx - bw / 2, btop, cx + bw / 2, bbot, GREY_BEAM)  # identical box beams
        R(d, cx - bw / 2, btop, cx + bw / 2, btop + 14, GREY_BEAM_D)
        R(d, cx - bw / 2, btop, cx - bw / 2 + 16, btop + 34, GREY_BEAM_D)  # raised lip
        R(d, cx + bw / 2 - 16, btop, cx + bw / 2, btop + 34, GREY_BEAM_D)
    # straddle train on the left beam: body above, skirts down both sides to half the beam depth
    gap = 10
    sk = 26
    bx0 = cxl - bw / 2 - gap - sk
    bx1 = cxl + bw / 2 + gap + sk
    body_top = btop - 4 * m
    d.rounded_rectangle([bx0 * S, body_top * S, bx1 * S, (btop - gap) * S], radius=60 * S, fill=CAB_CREAM)
    R(d, bx0 + 30, body_top + 70, bx1 - 30, body_top + 150, GLASS)
    R(d, bx0, btop - gap - 30, bx1, btop - gap, (210, 198, 170))
    skirt_bot = btop + bd / 2
    R(d, bx0, btop - gap - 2, bx0 + sk, skirt_bot, CAB_CREAM)
    R(d, bx1 - sk, btop - gap - 2, bx1, skirt_bot, CAB_CREAM)
    R(d, bx0 + sk, btop - gap - 2, bx1 - sk, btop - gap, (90, 90, 92))
    save(im, "p8_twin_beam_section")


# ---------------------------------------------------------------- p8 side view
def draw_p8_line():
    im, d = canvas()
    rng = random.Random(8)
    water_y = 1010
    crest_y = 880
    beam_top, beam_bot = 640, 700
    # far towers: clusters of broad towers, varied heights, window grids, behind the city at right
    hz = []
    x = 1320
    while x < W + 100:
        cl = rng.randint(3, 4)
        for i in range(cl):
            tw = rng.randint(120, 150)
            th = int(tw * rng.uniform(2.4, 3.4))
            hz.append((x, tw, th))
            x += tw + rng.randint(18, 40)
        x += rng.randint(60, 120)
    for x0, tw, th in hz:
        col = rng.choice([(176, 112, 96), (176, 112, 96), (204, 190, 164), (112, 160, 156)])
        R(d, x0, 900 - th, x0 + tw, 900, col)
        for yy in range(900 - th + 16, 890, 26):
            for xx in range(x0 + 10, x0 + tw - 10, 20):
                R(d, xx, yy, xx + 9, yy + 9, tuple(max(0, v - 50) for v in col))
    # lake
    R(d, 0, water_y, 1180, H, WATER)
    for k in range(18):
        L(d, [(0, water_y + 12 + k * 18), (1180, water_y + 12 + k * 18)], WATER_D, 2)
    # dike: vertical stone face on the lake, flat crest with cycleway and slim upright trees
    R(d, 1180, crest_y, 1500, H, STONE)
    for yy in range(crest_y + 20, H, 26):
        L(d, [(1180, yy), (1500, yy)], STONE_D, 2)
    R(d, 1180, water_y - 22, 1500, water_y + 6, SALT)  # pale salt band at the waterline
    R(d, 1180, crest_y - 8, 1500, crest_y, (120, 112, 104))  # cycleway
    for tx in range(1200, 1500, 44):
        if abs(tx - 1340) < 40:
            continue
        L(d, [(tx, crest_y - 8), (tx, crest_y - 40)], TRUNK, 5)
        E(d, tx - 12, crest_y - 150, tx + 12, crest_y - 36, fill=GREEN)
    R(d, 1500, crest_y + 20, W, H, (128, 122, 114))  # city ground behind the dike
    # station hall right behind the dike: long, low, red tezontle, portico, planted roof
    hx0, hx1, htop = 1540, 2120, 520
    R(d, hx0, htop, hx1, crest_y + 20, RED)
    R(d, hx0, htop - 26, hx1, htop, GREEN_D)  # planted roof
    R(d, hx0, htop + 22, hx1, htop + 32, CREAM)
    R(d, hx0, crest_y - 110, hx1, crest_y - 100, CREAM)
    R(d, hx0, crest_y - 100, hx1, crest_y + 20, (52, 40, 36))  # deep portico
    for px in range(hx0, hx1, 72):
        R(d, px, crest_y - 100, px + 26, crest_y + 20, PIER)
    R(d, hx1 - 26, crest_y - 100, hx1, crest_y + 20, PIER)
    for wy in (600, 690):
        for wx in range(hx0 + 190, hx1 - 40, 64):
            louvre(d, wx, wy, 36, 36)
    R(d, hx0 - 4, beam_top - 30, hx0 + 120, beam_bot + 30, (28, 26, 24))  # portal where the beams enter
    # low island roofs beyond the hall
    blocks_row(d, hx1, W + 40, [600, 640, 680], crest_y + 20, rng, win=22, pitch=38)
    # the line: level beam on piers in the lake, over the crest on a pier standing on the cycleway
    R(d, -10, beam_top, hx0 + 60, beam_bot, GREY_BEAM)
    R(d, -10, beam_top, hx0 + 60, beam_top + 10, GREY_BEAM_D)
    for px in range(90, 1180, 230):
        R(d, px - 24, beam_bot, px + 44, beam_bot + 24, PIER)  # crossbeam end
        R(d, px - 20, beam_bot + 24, px + 40, H, PIER)
    R(d, 1316, beam_bot, 1384, beam_bot + 24, PIER)
    R(d, 1320, beam_bot + 24, 1380, crest_y, PIER)  # pier pair standing on the crest
    # straddle train: body over the beam, skirts down to half the beam depth, beam lower half visible
    tx0, tx1 = 260, 1010
    sk_bot = beam_top + 30
    body_top = beam_top - 120
    d.rounded_rectangle([tx0 * S, body_top * S, tx1 * S, sk_bot * S], radius=48 * S, fill=CAB_CREAM)
    for k, cx in enumerate(range(tx0, tx1, 250)):
        if k:
            L(d, [(cx, body_top + 6), (cx, sk_bot)], (180, 168, 140), 4)
    R(d, tx0 + 40, body_top + 26, tx1 - 30, body_top + 64, GLASS)
    pass
    save(im, "p8_line_side")


if __name__ == "__main__":
    draw_p3()
    draw_p4()
    draw_p8_section()
    draw_p8_line()
