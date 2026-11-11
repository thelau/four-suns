"""Aquifer plate (section: climate), Maya League, Ichkaansiho' 2035. Code-drawn, 3840x2160.

Left: the freshwater lens under the capital district, coast to the Tecoh edge, with the three water tables of the
Commission ledger (140 cm average, 80 cm 2035 low, 60 cm red line) and their lens bases by Ghyben-Herzberg 40:1
(56, 32, 24 m); halocline, cenote with pump gallery and upconing, Chicxulub desalination, Tecoh saline loop.
Right: the clock (16 months to the red line) against the build (30 months for +50 % desalination).
Data: canon/maya/factbook.md (Water row, data table), canon/maya/story-engine.md (forces table),
canon/maya/atlas_factboard.md section G. Run: python scripts/script_boards/aquifer_maya.py
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from plates_maya_common import (Canvas, mix, TURQ, RED, INDIGO, CREAM, MAIZE, JADE, INK, GREY, PANEL, GRID,  # noqa
                                maya_num, num_h, digits20, sign, title_band, panel, footer, save, para, wrap, arrow,
                                BODY, SMALL)

# ------------------------------------------------------------------ canon figures (factbook.md, story-engine.md)
TABLE = {'avg': 140, 'low': 80, 'red': 60}            # cm above sea level at T'Hó
GH = 40                                               # Ghyben-Herzberg ratio
LENS = {k: v * GH / 100 for k, v in TABLE.items()}    # m below sea level
assert LENS == {'avg': 56, 'low': 32, 'red': 24}
RECH_NORMAL, RECH_2035 = 471, 105                     # Mm3 a year over the 2,600 km2 district
DRAW_LENS, DRAW_DESAL = 165, 120                      # Mm3 a year
CAP_DAY = 780000
assert round(CAP_DAY * 365 / 1e6) == 285 and DRAW_LENS + DRAW_DESAL == 285
assert round(CAP_DAY * 0.58) == 452400 and round(CAP_DAY * 0.42) == 327600
DEFICIT = DRAW_LENS - RECH_2035
assert DEFICIT == 60
MARGIN = 78                                           # Mm3 between 80 cm and 60 cm (20 cm)
CLOCK = MARGIN / DEFICIT * 12
assert round(CLOCK) == 16                             # 15.6 months
BUILD = 30                                            # months for +50 % desalination
ADD = DRAW_DESAL // 2
assert ADD == 60 == DEFICIT                           # the build closes exactly the deficit
CUT = DEFICIT / DRAW_LENS
assert round(CUT * 100) == 36
assert round(181 / 953 * 100) == 19 and round(41 / 507 * 100) == 8
assert 900 - TABLE['low'] == 820                       # depth to water below the 9 m plaza datum

SAND = (214, 203, 176)        # dry limestone
ROCK_DK = (186, 174, 146)
FRESH = (168, 214, 226)
SALT = mix(INDIGO, PANEL, 0.42)
SKY = mix(PANEL, TURQ, 0.06)
SEA = mix(TURQ, INDIGO, 0.35)


def build():
    c = Canvas(CREAM, 'arial')
    title_band(c, 'chen', 'THE LENS AND THE CLOCK',
               "The aquifer under Ichkaansiho', year 11 Eb' (2035): the arithmetic the drought turns on")
    section(c, 40, 214, 2290, 1826)
    clock(c, 2350, 214, 1450, 1826)
    footer(c, 'Figures: the Aquifer Commission ledger in the Four Suns canon of the Maya (invented values on real '
              'physics). The section is a schematic: not to scale across, two vertical scales.')
    return save(c, 'aquifer')


# ------------------------------------------------------------------ left panel: the section
def section(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'THE LENS UNDER THE CAPITAL DISTRICT',
               sub='north (coast) to south, schematic')
    sx0, sx1 = x + 50, x + 1890            # drawing span
    KM0, KM1 = -6.0, 58.0
    X = lambda km: sx0 + (km - KM0) / (KM1 - KM0) * (sx1 - sx0)
    Y0 = y0 + 880                           # sea level
    PA = 3.0                                # px per cm above sea level (0 - 160 cm)
    PB = PA * 100 / GH                      # px per m below: 7.5, so each table mirrors its base

    def up(cm):                             # elevation above sea (cm) -> y, true scale to 160 cm
        return Y0 - cm * PA

    bk = up(160) - 28                       # the scale break across the land

    def gd(km):                             # ground surface: true scale near the shore, compressed above the break
        cm = ground_cm(km)
        if cm <= 160:
            return up(cm)
        return bk - 40 - (cm - 160) / 100 * 8

    def dn(m):
        return Y0 + m * PB

    def f(km):                              # lens profile: 0 at the shore, full height inland of T'Hó
        if km <= 0:
            return 0.0
        t = min(km / 35.0, 1.0)
        return 1 - (1 - t) ** 2

    def ground_cm(km):                      # 0.5 m at the shore, 9 m at the plaza (35 km), 16.5 m at Tecoh edge
        if km <= 35:
            return 50 + (900 - 50) * km / 35
        return 900 + (1650 - 900) * (km - 35) / 19

    kms = [KM0 + i * 0.25 for i in range(int((KM1 - KM0) / 0.25) + 1)]
    land = [k for k in kms if k >= 0]
    bottom = Y0 + 66 * PB
    # sky, land, sea
    c.rect(sx0, y0 + 20, sx1, bottom, fill=SKY)
    gpts = [(X(k), gd(k)) for k in land]
    c.poly(gpts + [(X(KM1), bottom), (X(0), bottom)], fill=SAND)
    c.rect(sx0, Y0, X(0), bottom, fill=SEA)
    c.line([(sx0, Y0), (X(0), Y0)], INDIGO, 3, curve=False)
    # salt water in the rock, everything below sea level on land
    c.rect(X(0), Y0, sx1, bottom, fill=SALT)

    def prof(level_cm, below=False):
        return [(X(k), (dn(level_cm * GH / 100 * f(k)) if below else up(level_cm * f(k)))) for k in land]

    # drained band (between average and 2035 tables), lens, salt-risen band
    avg_t, low_t, red_t = prof(140), prof(80), prof(60)
    avg_b, low_b, red_b = prof(140, True), prof(80, True), prof(60, True)
    c.poly(avg_t + low_t[::-1], fill=mix(SAND, FRESH, 0.35))
    c.poly(low_t + low_b[::-1], fill=FRESH)
    c.poly(low_b + avg_b[::-1], fill=mix(SALT, FRESH, 0.45))
    # halocline: a soft band under the 2035 lens base
    for i in range(14):
        band = [(px, py + i * 3) for px, py in low_b]
        c.line(band, mix(FRESH, SALT, i / 14), 3, curve=False)
    # hatch the salt-risen band
    for k in range(0, 60, 2):
        xk = 1.0 + k
        if xk > KM1:
            break
        ya, yb = dn(32 * f(xk)) + 46, dn(56 * f(xk))
        if yb - ya > 20:
            c.line([(X(xk), ya), (X(xk) + 18, yb)], mix(SALT, INDIGO, 0.3), 2, curve=False)
    # the three pairs of lines
    for (top, bot, col, wdt, dash) in ((avg_t, avg_b, GREY, 4, True), (red_t, red_b, RED, 5, True),
                                       (low_t, low_b, INDIGO, 7, False)):
        for pts in (top, bot):
            if dash:
                for i in range(0, len(pts) - 1, 4):
                    c.line(pts[i:i + 3], col, wdt, curve=False)
            else:
                c.line(pts, col, wdt)
    c.line([(X(0), Y0), (sx1, Y0)], mix(INDIGO, PANEL, 0.2), 2, curve=False)
    # scale break across the land
    zz = []
    k = 4.5
    i = 0
    while k <= KM1:
        zz.append((X(k), bk + (10 if i % 2 else -10)))
        k += 0.5
        i += 1
    for off in (-14, 14):
        c.line([(px, py + off) for px, py in zz], INK, 3, curve=False)
    c.poly([(px, py - 12) for px, py in zz] + [(px, py + 12) for px, py in zz[::-1]], fill=SKY)
    # ground line on top
    c.line(gpts, INK, 4)
    c.line([(X(0), up(50)), (X(0), Y0)], INK, 4, curve=False)

    # ---- towers of T'Hó around the plaza (35 km) and the plaza mark
    for kk, hh in ((31.5, 66), (32.5, 84), (33.4, 74), (37.0, 80), (38.0, 62), (39.2, 70), (27.5, 52), (28.4, 60)):
        gy = gd(kk)
        c.rect(X(kk) - 11, gy - hh, X(kk) + 11, gy, fill=INDIGO, outline=INK, w=2)
        for s in range(1, 4):
            c.rect(X(kk) - 15, gy - hh * s / 4 - 3, X(kk) + 15, gy - hh * s / 4 + 3, fill=JADE)
    gy = gd(35)
    c.poly([(X(34.2), gy), (X(34.5), gy - 18), (X(35.5), gy - 18), (X(35.8), gy)], fill=JADE, outline=INK, w=2)

    # ---- the cenote with its pump gallery (at 24 km, inside the city)
    ck = 22.0
    cx = X(ck)
    g_y = gd(ck)
    wt = up(80 * f(ck))
    pale_top = up(140 * f(ck))
    cav_bot = dn(14)
    mouth, cav = 34, 70
    shaft = [(cx - mouth, g_y), (cx + mouth, g_y), (cx + mouth, bk - 30), (cx + cav, pale_top - 10), (cx + cav, cav_bot - 30),
             (cx + 30, cav_bot), (cx - 30, cav_bot), (cx - cav, cav_bot - 30), (cx - cav, pale_top - 10), (cx - mouth, bk - 30)]
    c.poly(shaft, fill=SKY, outline=INK, w=3)
    # water inside the cenote below the table
    c.poly([(cx - cav + 2, wt), (cx + cav - 2, wt), (cx + cav - 2, cav_bot - 30), (cx + 30, cav_bot - 2),
            (cx - 30, cav_bot - 2), (cx - cav + 2, cav_bot - 30)], fill=FRESH)
    c.line([(cx - cav + 2, wt), (cx + cav - 2, wt)], INDIGO, 5, curve=False)
    # pale band of bare rock on the walls, between the average and the 2035 table
    c.rect(cx - cav + 2, pale_top, cx - cav + 12, wt, fill=(246, 240, 226))
    c.rect(cx + cav - 12, pale_top, cx + cav - 2, wt, fill=(246, 240, 226))
    # pump gallery: a chamber cut beside the cenote, pumps, intake into the lens
    gx0, gx1 = cx + cav, cx + cav + 150
    gy0, gy1 = up(152), up(152) + 34
    c.rect(gx0, gy0, gx1, gy1, fill=mix(SKY, SAND, 0.3), outline=INK, w=3)
    for p in range(2):
        px = gx0 + 40 + p * 62
        c.rect(px - 16, gy1 - 26, px + 16, gy1 - 2, fill=MAIZE, outline=INK, w=2)
    ix = gx0 + 104
    intake = dn(9)
    c.line([(ix, gy1), (ix, intake)], INK, 7, curve=False)
    c.line([(ix, gy1), (ix, intake)], MAIZE, 3, curve=False)
    c.rect(ix - 10, intake - 4, ix + 10, intake + 6, fill=INK)
    # upconing: the salt cone that rises under the intake when the lens is thin
    ib = dn(32 * f(ck + 0.1))
    cone = [(ix - 70, ib + 2), (ix - 22, ib - 52), (ix, ib - 74), (ix + 22, ib - 52), (ix + 70, ib + 2)]
    c.poly(cone, fill=mix(SALT, RED, 0.25))
    c.line(cone, RED, 3)

    # ---- Chicxulub: the desalination plant on the shore, seawater intake, pipe to the city
    pk = 1.6
    py_ = gd(pk)
    c.rect(X(pk) - 34, py_ - 40, X(pk) + 34, py_, fill=PANEL, outline=INK, w=3)
    c.rect(X(pk) - 34, py_ - 48, X(pk) + 34, py_ - 40, fill=TURQ, outline=INK, w=2)
    c.line([(X(pk) - 34, py_ - 10), (X(-3.5), py_ - 10), (X(-3.5), Y0 + 40)], INK, 7, curve=False)
    c.line([(X(pk) - 34, py_ - 10), (X(-3.5), py_ - 10), (X(-3.5), Y0 + 40)], TURQ, 3, curve=False)
    # pipe south to the city, laid on the ground
    pipe = [(X(k), gd(k) - 8) for k in [pk + 1.3 + j * 0.25 for j in range(int((19.5 - pk) / 0.25))] if gd(k) < bk - 30 or k < 4.4]
    c.line(pipe, INK, 8)
    c.line(pipe, TURQ, 4)
    arrow(c, pipe[-6], pipe[-1], TURQ, 4, 20)

    # ---- Tecoh data halls (54 km): saline loop below the halocline
    tk = 56.0
    ty = gd(tk)
    c.rect(X(tk) - 46, ty - 34, X(tk) + 46, ty, fill=PANEL, outline=INK, w=3)
    c.rect(X(tk) - 46, ty - 42, X(tk) + 46, ty - 34, fill=JADE, outline=INK, w=2)
    for dxp, col in ((-14, RED), (14, TURQ)):
        c.line([(X(tk) + dxp, ty), (X(tk) + dxp, dn(46))], INK, 7, curve=False)
        c.line([(X(tk) + dxp, ty), (X(tk) + dxp, dn(46))], col, 3, curve=False)
    c.line([(X(tk) - 14, dn(46)), (X(tk) + 14, dn(46))], INK, 7, curve=False)

    # ---- recharge arrows (rain through the rock)
    for kk in (8.0, 12.5, 43.0, 47.5):
        top_ = gd(kk) + 14
        arrow(c, (X(kk), top_), (X(kk), up(150 * f(kk)) - 6), TURQ, 5, 20)

    # ---- labels inside the section (placed in clear areas)
    L = SMALL
    top = y0 + 46
    c.halo_text(X(-3.0), Y0 + 150, 'Gulf of', L, True, CREAM, SEA, 'mm', 3)
    c.halo_text(X(-3.0), Y0 + 190, 'Mexico', L, True, CREAM, SEA, 'mm', 3)
    c.text(sx0 + 20, top, 'Chicxulub desalination', L, True, INK)
    c.text(sx0 + 20, top + 40, '120 Mm³ a year from the sea,', L, False, GREY)
    c.text(sx0 + 20, top + 80, 'piped 35 km south to the city', L, False, GREY)
    c.line([(X(pk), top + 128), (X(pk), py_ - 56)], INK, 2, curve=False)
    c.text(X(17.0), top, 'cenote', L, True, INK, anchor='ma')
    c.text(X(17.0), top + 40, 'pale band of bare rock', L, False, GREY, anchor='ma')
    c.text(X(17.0), top + 80, 'above the water', L, False, GREY, anchor='ma')
    c.line([(X(19.5), top + 122), (cx - 10, g_y - 6)], INK, 2, curve=False)
    c.text(X(32.5), top, "T'Hó plaza, 9 m above sea", L, True, INK, anchor='ma')
    c.text(X(32.5), top + 40, 'water 820 cm down in 2035', L, False, GREY, anchor='ma')
    c.text(X(46.6), top + 96, 'rain soaks through', L, True, INK, anchor='ma')
    c.text(X(46.6), top + 136, '2035: 41 of 507 mm', L, False, GREY, anchor='ma')
    c.text(X(tk) + 50, top, 'Tecoh data halls:', L, True, INK, anchor='ra')
    c.text(X(tk) + 50, top + 40, 'saline loop below the halocline', L, False, GREY, anchor='ra')
    c.halo_text(X(8.5), bk + 54, 'scale break', L, False, GREY, SAND, 'mm', 4)
    # lens and halocline
    c.text(X(40), Y0 - 150, 'FRESH LENS, 2035', 40, True, INDIGO, anchor='mm')
    c.text(X(40), Y0 - 104, 'one lens under the north, about 55,000 km²', L, False, INDIGO, anchor='mm')
    c.halo_text(X(40), dn(32) + 30, 'halocline: fresh water mixes into salt', L, True, INK, mix(FRESH, SALT, 0.5), 'mm', 3)
    c.halo_text(X(40), dn(49), 'salt has risen here since the average', L, False, CREAM, mix(SALT, FRESH, 0.45), 'mm', 3)
    c.text(X(26), bottom - 34, 'SEAWATER UNDER THE WHOLE PLAIN', 36, True, CREAM, anchor='mm')
    c.halo_text(X(42), up(110) + 2, 'dry since the average (bare rock)', L, False, INK, mix(SAND, FRESH, 0.35), 'mm', 3)
    gl_x = gx1 + 18
    c.halo_text(gl_x, gy0 + 16, 'pump gallery', L, True, INK, SAND, 'lm', 4)
    c.halo_text(ix + 40, ib - 116, 'upconing: under the pumps,', L, True, RED, FRESH, 'lm', 3)
    c.halo_text(ix + 40, ib - 78, 'salt rises to the intake', L, True, RED, FRESH, 'lm', 3)

    # ---- right-hand key: the three tables and their lens bases (values at T'Hó)
    kx = sx1 + 22
    c.text(kx, up(160) - 60, "at T'Hó", L, True, GREY)
    rows_up = [(140, 'average', GREY), (80, '2035 low', INDIGO), (60, 'red line', RED)]
    for cm, lab, col in rows_up:
        yy = up(cm)
        c.text(kx, yy, f'{cm} cm', 38, True, col, anchor='lm')
        c.text(kx + 150, yy, lab, L, False, col, anchor='lm')
    c.text(kx, Y0 - 112, '1 cm above sea', L, False, INK, anchor='lm')
    c.text(kx, Y0 - 72, '= 40 cm below', L, False, INK, anchor='lm')
    c.text(kx, Y0, 'sea level', L, True, INDIGO, anchor='lm')
    c.text(kx, Y0 + 66, 'Ghyben-Herzberg', L, True, INK, anchor='lm')
    c.text(kx, Y0 + 106, 'ratio 40:1', L, False, INK, anchor='lm')
    for cm, lab, col in rows_up[::-1]:
        m = cm * GH // 100
        yy = dn(m)
        c.text(kx, yy, f'{m} m', 38, True, col, anchor='lm')
        c.text(kx + 150, yy, 'lens base', L, False, col, anchor='lm')

    # ---- water budget strip under the section
    by = bottom + 34
    c.line([(x + 28, by - 14), (x + w - 28, by - 14)], GRID, 2, curve=False)
    c.text(x + 40, by, 'WATER BUDGET OF THE CAPITAL DISTRICT, 2,600 km²  (Mm³ a year)', 38, True, INK)
    by += 64
    labx, bx0, bx1 = x + 40, x + 560, x + 1180
    sc = (bx1 - bx0) / RECH_NORMAL
    rows = [('Recharge, normal year', RECH_NORMAL, mix(PANEL, TURQ, 0.35), '471 (19 % of 953 mm)'),
            ('Recharge, 2035', RECH_2035, TURQ, '105 (8 % of 507 mm)'),
            ('Drawn from the lens, 2035', DRAW_LENS, INDIGO, '165: deficit 60'),
            ('Desalinated at Chicxulub', DRAW_DESAL, JADE, '120 (48 MW)')]
    for i, (lab, v, col, note) in enumerate(rows):
        ry = by + i * 62
        c.text(labx, ry + 24, lab, BODY, False, INK, anchor='lm')
        c.rect(bx0, ry + 4, bx0 + v * sc, ry + 44, fill=col, outline=INK, w=2)
        if lab.startswith('Drawn'):
            c.rect(bx0 + RECH_2035 * sc, ry + 4, bx0 + v * sc, ry + 44, fill=RED, outline=INK, w=2)
            c.dashed((bx0 + RECH_2035 * sc, ry - 58), (bx0 + RECH_2035 * sc, ry + 4), INK, 2, 8, 6)
        c.text(bx0 + v * sc + 16, ry + 24, note, BODY, True, RED if lab.startswith('Drawn') else INK, anchor='lm')
    # draw cap split
    qx = x + 1680
    qw = w - (qx - x) - 40
    c.text(qx, by - 64, 'Draw cap, all sources', BODY, True, GREY)
    c.text(qx, by - 20, '780,000 m³ a day', 56, True, INK)
    sy = by + 64
    c.rect(qx, sy, qx + qw * 0.58, sy + 56, fill=INDIGO, outline=INK, w=2)
    c.rect(qx + qw * 0.58, sy, qx + qw, sy + 56, fill=JADE, outline=INK, w=2)
    c.text(qx + qw * 0.29, sy + 28, 'lens 58 %', BODY, True, CREAM, anchor='mm')
    c.text(qx + qw * 0.79, sy + 28, 'sea 42 %', BODY, True, CREAM, anchor='mm')
    c.text(qx, sy + 76, '452,400 + 327,600 m³ a day', BODY, False, INK)
    c.text(qx, sy + 120, '= 165 + 120 Mm³ a year', BODY, False, INK)


# ------------------------------------------------------------------ right panel: the clock against the build
def clock(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'THE CLOCK AGAINST THE BUILD')
    # headline pair
    hy = y0 + 36
    half = (w - 56) / 2
    for i, (n, col, big, l1, l2) in enumerate(((16, RED, '16 months', 'until the red line,', 'at the 2035 deficit'),
                                                (30, INDIGO, '30 months', 'to build +50 %', 'desalination'))):
        hx = x + 28 + i * half
        nh = num_h(digits20(n), 84)
        maya_num(c, hx + 6, hy + (190 - nh) / 2, n, 84, col=col)
        c.text(hx + 118, hy + 4, big, 76, True, col)
        c.text(hx + 118, hy + 96, l1, BODY, False, INK)
        c.text(hx + 118, hy + 140, l2, BODY, False, INK)
    c.text(x + w / 2 - 6, hy + 230, 'The clock runs out 14 months before the build is done.', 40, True, INK, anchor='ma')

    # chart: table height (cm) against months from the 2035 low
    cx0, cx1 = x + 150, x + w - 60
    cy0, cy1 = hy + 380, hy + 900
    MMAX = 32.0
    TMIN, TMAX = 50, 90
    MX = lambda m: cx0 + (cx1 - cx0) * m / MMAX
    TY = lambda t: cy1 - (cy1 - cy0) * (t - TMIN) / (TMAX - TMIN)
    c.text(x + 28, cy0 - 74, 'Water table at the plaza, cm above sea, by months after the 2035 low', BODY, True, GREY)
    # uncovered gap
    c.rect(MX(CLOCK), cy0, MX(BUILD), cy1, fill=mix(PANEL, RED, 0.16))
    for t in (50, 60, 70, 80, 90):
        c.line([(cx0, TY(t)), (cx1, TY(t))], GRID, 2, curve=False)
        c.text(cx0 - 24, TY(t), str(t), BODY, False, INK, anchor='rm')
    # red line
    c.line([(cx0, TY(60)), (cx1, TY(60))], RED, 6, curve=False)
    c.halo_text(cx0 + 20, TY(60) + 30, 'red line 60 cm', SMALL, True, RED, PANEL, 'lm', 4)
    # the falling table: 80 -> 60 in 15.6 months, then on below the line if nothing changes
    rate = 20 / CLOCK
    c.line([(MX(0), TY(80)), (MX(CLOCK), TY(60))], INDIGO, 9)
    m_end = (80 - 50) / rate
    for i in range(14):
        a = CLOCK + (m_end - CLOCK) * i / 14
        b = CLOCK + (m_end - CLOCK) * (i + 0.55) / 14
        c.line([(MX(a), TY(80 - rate * a)), (MX(b), TY(80 - rate * b))], INDIGO, 6, curve=False)
    c.circle(MX(0), TY(80), 14, fill=INDIGO, outline=INK, w=3)
    c.circle(MX(CLOCK), TY(60), 16, fill=RED, outline=INK, w=3)
    c.halo_text(MX(0) + 30, TY(80) - 30, '80 cm: the 2035 low (Sotz\')', SMALL, True, INDIGO, PANEL, 'lm', 4)
    c.halo_text(MX(CLOCK) - 26, TY(60) + 40, 'about Nov 2036', SMALL, True, RED, PANEL, 'rm', 4)
    c.halo_text(MX(24.4), TY(57), 'below it, the wells', SMALL, False, INK, mix(PANEL, RED, 0.16), 'lm', 4)
    c.halo_text(MX(24.4), TY(57) + 40, 'pull up the salt', SMALL, False, INK, mix(PANEL, RED, 0.16), 'lm', 4)
    # build bar along the top of the chart
    bb0, bb1 = TY(89.4), TY(85.4)
    c.rect(MX(0), bb0, MX(BUILD), bb1, fill=INDIGO, outline=INK, w=2)
    c.text(MX(0.6), (bb0 + bb1) / 2, 'the build: +60 Mm³ a year of desalination (+50 %)', SMALL, True, CREAM, anchor='lm')
    c.circle(MX(BUILD), (bb0 + bb1) / 2, 14, fill=JADE, outline=INK, w=3)
    c.halo_text(MX(BUILD) - 22, TY(76), '14 months', 40, True, RED, mix(PANEL, RED, 0.16), 'rm', 4)
    c.halo_text(MX(BUILD) - 22, TY(76) + 46, 'uncovered', SMALL, False, RED, mix(PANEL, RED, 0.16), 'rm', 4)
    # axis
    c.line([(cx0, cy1), (cx1, cy1)], INK, 3, curve=False)
    c.line([(cx0, cy0), (cx0, cy1)], INK, 3, curve=False)
    for m in range(0, 33, 4):
        c.line([(MX(m), cy1), (MX(m), cy1 + 12)], INK, 3, curve=False)
        c.text(MX(m), cy1 + 18, str(m), BODY, False, INK, anchor='ma')
    c.text(MX(16), cy1 + 66, 'months after the 2035 low', BODY, False, GREY, anchor='ma')

    # the arithmetic, step by step
    ay = cy1 + 136
    c.line([(x + 28, ay - 20), (x + w - 28, ay - 20)], GRID, 2, curve=False)
    steps = [('Red line', 'at 60 cm the well fields pull up salt; the whole lens thins far slower'),
             ('Margin', '20 cm of table × 2,600 km² × specific yield 0.15 ≈ 78 Mm³'),
             ('Loss', 'lens draw 165 − recharge 105 = 60 Mm³ a year'),
             ('Clock', '78 ÷ 60 = 1.3 years ≈ 16 months'),
             ('Build', 'desalination 120 → 180 Mm³ a year ≈ 30 months'),
             ('Bridge', 'cut the lens draw 36 % (60 of 165), or the rains return')]
    for i, (k, v) in enumerate(steps):
        ry = ay + i * 66
        col = RED if k in ('Red line', 'Clock', 'Bridge') else INK
        c.text(x + 40, ry, k, BODY, True, col)
        c.text(x + 230, ry, v, BODY, False, INK)
    # the three roads (story-engine.md, section 3)
    ry = ay + 6 * 66 + 34
    c.line([(x + 28, ry - 18), (x + w - 28, ry - 18)], GRID, 2, curve=False)
    c.text(x + 40, ry, 'Three ways the crisis can resolve', BODY, True, GREY)
    roads = [(INDIGO, 'Compel', 'the Commission cuts every draw by its reading'),
             (JADE, 'Cohere', 'the highlands, which have the rain, join as equals'),
             (RED, 'Fracture', 'the League splits along the lens and the mountain')]
    for i, (col, k, v) in enumerate(roads):
        yy = ry + 52 + i * 56
        c.rect(x + 40, yy + 4, x + 66, yy + 30, fill=col, outline=INK, w=2)
        c.text(x + 82, yy, k, BODY, True, col)
        c.text(x + 260, yy, v, BODY, False, INK)


if __name__ == '__main__':
    build()
