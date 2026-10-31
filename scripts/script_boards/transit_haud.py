"""Encyclopedia plate 'transit' (section transport) for the Haudenosaunee world: Onondaga's network as a metro-style diagram.

Facts: docs/canon/haudenosaunee.md (City atlas ch. 1-7; Rail, platforms, wire), canon/haudenosaunee/atlas_ch1-4.md
(Lake End interchange: corridor rail, the two trunk tram lines and the ferry piers; 400,000 a weekday), atlas_ch5-7.md
(corridor about 330 km Skahnéhtati-Ganondagan, 14 stations in the city, Western Rows the type; ferry Lake End to the north
shore and the outlet in about 15 min; Oswego-Seneca route, seven locks; north freight line; winter shuttles Dec-Mar),
atlas_factboard.md (district placing, trips, peak headway). Only canon names: districts, Lake End, Western Rows, the two
Doors. Station positions and the trunk tram routing are diagrammatic and flagged with a dagger on the plate.
Run: python scripts/script_boards/transit_haud.py  ->  renders/current/haudenosaunee/transit.jpg
"""
from plate_haud_common import (new_canvas, header, footer, panel, para, bullet, save, sign, mix,
                               PAL, PURPLE, WHITE, TAN, FOREST, OXBLOOD, NAVY, YELLOW, RED, GREEN, INK, GREY, PANEL,
                               GRID, BODY, SMALL)

WATER = (150, 190, 226)
WATER_EDGE = (70, 110, 170)
FERRY = (40, 110, 170)
L1, L2 = (222, 170, 30), (200, 40, 50)        # trunk tram lines 1 and 2 (bright bead colours of the script board)
GREENWAY = (60, 140, 80)
FREIGHT = (110, 100, 104)
AREA = (150, 136, 160)                          # district labels
CY = 1140                                       # corridor line y


def kx(km):
    """Corridor km (east of the council fire) to x on the diagram."""
    return 1365 + km * 63


# km east of the council fire, from canon/haudenosaunee/city_plan.json (31 Oct 2026; earlier plate positions were drawn)
STATIONS = [-12.7, -10.4, -7.9, -5.8, -4.1, -2.4, -0.5, 1.6, 3.8, 6.0, 8.3, 10.5, 12.8, 15.3]
assert len(STATIONS) == 14
LAKE_END, WESTERN = -2.4, -7.9


def dashed_path(c, pts, col, w, dash=22, gap=14):
    for a, b in zip(pts[:-1], pts[1:]):
        c.dashed(a, b, col, w, dash, gap)


def station(c, x, y, big=False):
    r = 22 if big else 16
    c.circle(x, y, r, fill=WHITE, outline=INK, w=6 if big else 5)


def map_panel(c, x, y, w, h):
    import math
    y0 = panel(c, x, y, w, h, 'THE NETWORK', PAL, sub='diagram, not to scale  ·  west on the left, north at the top')
    # ---- lake (north of the corridor, south-east tip at Lake End), a capsule along the NW-SE axis
    a0, a1 = (1268, 1040), (900, 672)
    ang = math.atan2(a1[1] - a0[1], a1[0] - a0[0])
    rr = 95
    pts = [(a1[0] + rr * math.cos(ang - math.pi / 2 + math.pi * k / 24), a1[1] + rr * math.sin(ang - math.pi / 2 + math.pi * k / 24))
           for k in range(25)]
    pts += [(a0[0] + rr * math.cos(ang + math.pi / 2 + math.pi * k / 24), a0[1] + rr * math.sin(ang + math.pi / 2 + math.pi * k / 24))
            for k in range(25)]
    c.poly(pts, fill=WATER, outline=WATER_EDGE, w=4)
    c.text(990, 560, 'Onondaga Lake', 38, True, (40, 70, 130), anchor='lm')
    # ---- Seneca River from the outlet: ferries, and barges on the Oswego route
    c.line([(833, 605), (790, 520), (800, 430), (780, 340)], WATER_EDGE, 10)
    dashed_path(c, [(850, 600), (810, 518), (820, 430), (802, 350)], FERRY, 6)
    c.halo_text(850, 372, 'Seneca River: ferries; barges on the Oswego', 34, False, WATER_EDGE, PANEL, 'lm', 4)
    c.halo_text(850, 412, 'route to Lake Ontario, seven locks', 34, False, WATER_EDGE, PANEL, 'lm', 4)
    # ---- Onondaga Creek greenway (north-south, into Lake End)
    c.line([(1120, 1700), (1150, 1560), (1210, 1420), (1250, 1290)], GREENWAY, 12)
    # ---- ferry routes from the Lake End piers
    # piers sit ON the shore: the north-east shore (axis offset by the capsule radius) and the outlet at the north-west tip
    dashed_path(c, [(1262, 1030), (1168, 808)], FERRY, 8)            # to the north shore
    dashed_path(c, [(1222, 1040), (852, 624)], FERRY, 8)             # to the outlet
    c.circle(1168, 808, 14, fill=WHITE, outline=FERRY, w=5)
    c.circle(852, 624, 14, fill=WHITE, outline=FERRY, w=5)
    c.halo_text(1200, 808, 'north shore', 34, False, FERRY, PANEL, 'lm', 4)
    c.halo_text(826, 648, 'outlet', 34, False, FERRY, PANEL, 'rm', 4)
    # ---- trunk tram line 1: Outlet Rows - West Shore Works - Lake End - Salt Springs
    l1 = [(690, 690), (1110, 1110), (1150, 1210), (1214, 1210), (1214, 1080), (1400, 1080), (1490, 990), (1490, 880)]
    c.line(l1, WHITE, 26)
    c.line(l1, L1, 16)
    # ---- trunk tram line 2: Western Rows - Lake End - Council Fire - Long Market - Eastern Rows
    l2 = [(kx(-12.9), 1262), (kx(15.5), 1262)]
    c.line(l2, WHITE, 26)
    c.line(l2, L2, 16)
    for (px, py) in (l1[0], l1[-1], l2[0], l2[-1]):
        c.circle(px, py, 14, fill=WHITE, outline=INK, w=5)
    # ---- corridor line: dashed out to the Doors, solid through the city
    dashed_path(c, [(x + 60, CY), (kx(-13.3), CY)], NAVY, 14, 30, 18)
    dashed_path(c, [(kx(15.9), CY), (x + w - 60, CY)], NAVY, 14, 30, 18)
    c.line([(kx(-13.3), CY), (kx(15.9), CY)], WHITE, 34)
    c.line([(kx(-13.3), CY), (kx(15.9), CY)], NAVY, 22)
    for km in STATIONS:
        if km != LAKE_END:
            station(c, kx(km), CY, big=(km == WESTERN))
    # ---- Lake End interchange (corridor, both trunk tram lines, ferry piers)
    ix = kx(LAKE_END)
    c.rect(ix - 70, 1010, ix + 70, 1300, fill=WHITE, outline=INK, w=7, r=36)
    for py in (CY, 1210, 1262):
        c.circle(ix, py, 11, fill=INK)
    c.text(ix + 88, 1312, 'LAKE END', 44, True, INK, anchor='lm')
    c.text(ix + 88, 1358, 'interchange', 36, False, INK, anchor='lm')
    # ---- Western Rows station
    c.text(kx(WESTERN) - 300, CY - 58, 'WESTERN ROWS', 40, True, INK, anchor='lm')
    c.text(kx(WESTERN) - 300 + c.tw('WESTERN ROWS ', 40, True), CY - 56, 'station', 36, False, INK, anchor='lm')
    # ---- inset: the whole corridor, door to door
    ix0, ix1, iy = 1760, 2500, 540
    c.text(ix0 - 20, iy - 150, 'THE WHOLE CORRIDOR, ABOUT 330 KM', 34, True, GREY, anchor='lm')
    c.line([(ix0, iy), (ix1, iy)], NAVY, 14)
    for px, t1, t2 in ((ix0, 'Ganondagan', 'Western Door'), ((ix0 + ix1) / 2, 'Onondaga', 'the council fire'),
                       (ix1, 'Skahnéhtati', 'Eastern Door')):
        station(c, px, iy, big=True)
        c.text(px, iy + 44, t1, 34, True, INK, anchor='ma')
        c.text(px, iy + 84, t2, 34, False, GREY, anchor='ma')
    c.rect((ix0 + ix1) / 2 - 90, iy - 30, (ix0 + ix1) / 2 + 90, iy + 30, outline=PURPLE, w=4, r=28)
    c.text((ix0 + ix1) / 2, iy - 52, 'this map', 34, False, PURPLE, anchor='mb')
    # ---- the Doors at both ends of the line
    sign(c, 'west_door', x + 60, CY - 190, 80)
    c.text(x + 156, CY - 172, 'to Ganondagan,', BODY, True, INK, anchor='lm')
    c.text(x + 156, CY - 128, 'the Western Door', BODY, False, INK, anchor='lm')
    sign(c, 'east_door', x + w - 140, CY - 190, 80)
    c.text(x + w - 156, CY - 172, 'to Skahnéhtati,', BODY, True, INK, anchor='rm')
    c.text(x + w - 156, CY - 128, 'the Eastern Door', BODY, False, INK, anchor='rm')
    c.text(x + w / 2 + 520, CY - 60, 'CORRIDOR LINE', 40, True, NAVY, anchor='mm')
    # ---- council fire district
    fx, fy = kx(1.6), 1420
    sign(c, 'fire', fx - 34, fy - 6, 68)
    c.text(fx + 48, fy + 28, 'Council Fire', 38, True, PURPLE, anchor='lm')
    # ---- district labels (production English names, canon)
    def area(px, py, t, anchor='mm'):
        c.text(px, py, t, 36, True, AREA, anchor=anchor)
    area(790, 900, 'WEST SHORE', 'rm')
    area(790, 940, 'WORKS', 'rm')
    area(640, 560, 'OUTLET ROWS')
    area(1560, 880, 'SALT SPRINGS', 'lm')
    area(1560, 920, 'treaty quarter', 'lm')
    area(1990, 1450, 'LONG MARKET')
    area(1660, 1570, 'SOUTH HILL')
    area(2210, 1340, 'EASTERN ROWS')
    area(900, 1580, 'CREEK VALLEY')
    area(900, 1620, 'ROWS')
    c.halo_text(1150, 1420, 'Onondaga Creek', 34, False, GREENWAY, PANEL, 'rm', 4)
    c.halo_text(1150, 1460, 'greenway', 34, False, GREENWAY, PANEL, 'rm', 4)
    c.text(l2[0][0] - 26, 1262, 'tram 2', 34, True, L2, anchor='rm')
    c.text(l1[0][0] - 26, 690, 'tram 1', 34, True, (150, 110, 10), anchor='rm')
    return y0


def legend(c, x, y, w):
    c.line([(x + 28, y), (x + w - 28, y)], GRID, 2, curve=False)
    y += 24
    cw = (w - 56) / 3
    xs = [x + 28 + i * cw for i in range(3)]
    # column 1: rail
    yy = y
    c.line([(xs[0], yy + 20), (xs[0] + 70, yy + 20)], NAVY, 16)
    yy = para(c, xs[0] + 90, yy, 'Corridor line, about 330 km from door to door; trains every 4 min each way at the peak', BODY, cw - 110)
    yy += 12
    station(c, xs[0] + 35, yy + 20)
    yy = para(c, xs[0] + 90, yy, '14 stations inside the city (positions from the city plan)', BODY, cw - 110)
    yy += 12
    c.rect(xs[0] + 10, yy, xs[0] + 60, yy + 44, fill=WHITE, outline=INK, w=5, r=14)
    para(c, xs[0] + 90, yy, 'Lake End interchange: rail, trams, ferries', BODY, cw - 110)
    # column 2: trams
    yy = y
    c.line([(xs[1], yy + 14), (xs[1] + 70, yy + 14)], L1, 14)
    c.line([(xs[1], yy + 32), (xs[1] + 70, yy + 32)], L2, 14)
    yy = para(c, xs[1] + 90, yy, 'The two trunk tram lines, which meet at Lake End (routes †)', BODY, cw - 110)
    yy += 12
    yy = para(c, xs[1] + 90, yy, 'Besides these, a tram runs in every east-west street. Trams and city rail are free to citizens.', BODY, cw - 110)
    # column 3: water and green
    yy = y
    dashed_path(c, [(xs[2], yy + 20), (xs[2] + 70, yy + 20)], FERRY, 8, 16, 10)
    yy = para(c, xs[2] + 90, yy, 'Lake ferry from the Lake End piers to the north shore and the outlet, about 15 min', BODY, cw - 110)
    yy += 12
    c.line([(xs[2], yy + 20), (xs[2] + 70, yy + 20)], WATER_EDGE, 10)
    yy = para(c, xs[2] + 90, yy, 'River and canal route north', BODY, cw - 110)
    yy += 12
    c.line([(xs[2], yy + 20), (xs[2] + 70, yy + 20)], GREENWAY, 12)
    para(c, xs[2] + 90, yy, 'Greenway; winter shuttle lanes on the greenways, December to March', BODY, cw - 110)


# ------------------------------------------------------------------ right column
def interchange_panel(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'LAKE END INTERCHANGE', PAL)
    # schematic plan: one long barrel-vaulted hall between the lake (north) and the rows (south)
    px0, px1 = x + 40, x + w - 40
    c.rect(px0, y0 + 30, px1, y0 + 110, fill=WATER)
    for k in range(4):
        fx = px0 + 330 + k * (px1 - px0 - 420) / 3
        c.rect(fx - 14, y0 + 40, fx + 14, y0 + 150, fill=(200, 196, 186), outline=INK, w=2)
    c.halo_text(px0 + 16, y0 + 70, 'ferry piers', 34, True, WATER_EDGE, WATER, 'lm', 3)
    hy0, hy1 = y0 + 150, y0 + 360
    c.rect(px0, hy0, px1, hy1, fill=mix(PANEL, TAN, 0.25), outline=INK, w=4, r=60)
    for k, ty in enumerate((hy0 + 36, hy0 + 70, hy0 + 140, hy0 + 174)):
        c.line([(px0 + 40, ty), (px1 - 40, ty)], NAVY, 6, curve=False)
    c.rect(px0 + 60, hy0 + 82, px1 - 60, hy0 + 128, fill=(226, 222, 212), outline=INK, w=2, r=6)
    c.text((px0 + px1) / 2, hy0 + 105, 'corridor platforms', 34, False, INK, anchor='mm')
    ty = hy1 + 40
    c.line([(px0, ty), (px1, ty)], L1, 12, curve=False)
    c.line([(px0, ty + 34), (px1, ty + 34)], L2, 12, curve=False)
    c.text(px0, ty + 76, 'tram stops for lines 1 and 2 at the hall', 34, False, INK)
    yy = ty + 124
    para(c, x + 28, yy, 'One long barrel-vaulted glulam hall at the south-east end of the lake brings the corridor rail, the two '
         'trunk tram lines and the ferry piers together. About 400,000 people pass through it on a weekday; the evening '
         'rush peaks at 17:10.', BODY, w - 56)


def station_panel(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'WESTERN ROWS STATION', PAL, sub='the type')
    gx0, gx1 = x + 60, x + w - 300
    base = y0 + 330
    cxm = (gx0 + gx1) / 2
    rx, ry = (gx1 - gx0) / 2, 270
    import math
    arc = [(cxm + rx * math.cos(math.pi + math.pi * k / 40), base + ry * math.sin(math.pi + math.pi * k / 40)) for k in range(41)]
    c.line(arc, (150, 112, 74), 14)
    for k in range(1, 8):
        t = math.pi + math.pi * k / 8
        c.line([(cxm + rx * math.cos(t), base + ry * math.sin(t)), (cxm + (rx - 34) * math.cos(t), base + (ry - 34) * math.sin(t))],
               (150, 112, 74), 6, curve=False)
    c.rect(cxm - 60, base - ry - 10, cxm + 60, base - ry + 14, fill=(200, 226, 240), outline=INK, w=2)
    c.line([(gx0 - 20, base), (x + w - 40, base)], INK, 4, curve=False)
    span = gx1 - gx0
    tracks = [gx0 + span * f for f in (0.14, 0.36, 0.64, 0.86)]
    for tx in tracks:
        c.rect(tx - 34, base - 10, tx + 34, base, fill=(120, 116, 110))
        c.rect(tx - 26, base - 18, tx - 18, base - 10, fill=INK)
        c.rect(tx + 18, base - 18, tx + 26, base - 10, fill=INK)
    # one contact wire per track, seen end-on: a cross-span between the vault ribs, a dropper and the wire
    import math as _m
    wy = base - 170
    half = rx * _m.cos(_m.asin(min(1.0, 170 / ry)))
    c.line([(cxm - half + 10, wy), (cxm + half - 10, wy)], INK, 2, curve=False)
    for tx in tracks:
        c.line([(tx, wy), (tx, wy + 26)], INK, 2, curve=False)
        c.circle(tx, wy + 30, 6, fill=INK)
    for pxm in (gx0 + span * 0.25, gx0 + span * 0.75):
        c.rect(pxm - 60, base - 54, pxm + 60, base, fill=(226, 222, 212), outline=INK, w=2)
        for k in range(6):
            c.circle(pxm - 50 + k * 20, base - 58, 4, fill=PURPLE)
    c.rect(gx1 + 30, base - 120, gx1 + 220, base - 36, fill=FOREST, outline=INK, w=2, r=10)
    c.rect(gx1 + 30, base - 50, gx1 + 220, base - 36, fill=OXBLOOD)
    c.line([(gx1 + 100, base - 120), (gx1 + 130, base - 160), (gx1 + 160, base - 120)], INK, 3, curve=False)
    c.line([(gx1 + 20, base - 170), (gx1 + 240, base - 170)], INK, 2, curve=False)
    c.text(gx1 + 125, base + 22, 'tram stop at', 34, False, INK, anchor='ma')
    c.text(gx1 + 125, base + 60, 'the side door', 34, False, INK, anchor='ma')
    c.text(cxm, base + 22, 'four tracks, level-boarding platforms', 34, False, INK, anchor='ma')
    yy = base + 120
    para(c, x + 28, yy, 'Most city stations look like this: a long glulam barrel vault, open at both ends, one contact wire over '
         'each track. Departures show as rows of light-beads.', BODY, w - 56)


def numbers_panel(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'IN NUMBERS', PAL)
    yy = y0 + 24
    for lead, t in (('4.2 million', 'trips a day, and no private cars'),
                    ('28 %', 'of trips by tram, 9 % by corridor rail, 3 % by ferry'),
                    ('Freight:', '70 % by rail, 20 % by water, 10 % by trike')):
        yy = bullet(c, x + 28, yy, t, BODY, w - 56, bold_lead=lead) + 12


def build():
    c = new_canvas()
    header(c, 'tram', 'ONONDAGA TRANSIT',
           'Corridor rail, city trams and lake ferries in the 32 km longhouse city, 2035  ·  diagrammatic')
    mx, my, mw, mh = 40, 236, 2600, 1814
    map_panel(c, mx, my, mw, mh)
    legend(c, mx, 1740, mw)
    interchange_panel(c, 2660, 236, 1140, 800)
    station_panel(c, 2660, 1056, 1140, 674)
    numbers_panel(c, 2660, 1750, 1140, 300)
    footer(c, '† tram routes drawn for this plate; station positions follow canon/haudenosaunee/city_plan.json.'
              '  Canon: haudenosaunee.md, atlas_ch1-4.md, atlas_ch5-7.md, atlas_factboard.md.')
    save(c, 'transit')


if __name__ == '__main__':
    build()
