"""Encyclopedia plate 'council' (section government) for the Haudenosaunee world: the Grand Council, code-drawn.

Seating of the fifty titles across the fire (Onondaga 14, Cayuga 10, Oneida 9, Mohawk 9, Seneca 8), clan mothers behind
their chiefs, the public gallery with the children's front bench, the path of a matter, and the seven-segment review belt.
Facts: docs/canon/haudenosaunee.md (Governance; AI, the seventh-generation review and the Grand Council),
canon/haudenosaunee/religion_governance.md s.5, ai_tension.md, factbook.md (review queue). Offices only, no names, no
Onondaga-language forms beyond the attested title Tadodaho. Never drawn: the condolence, the raising, antlers, masks, belts.
Run: python scripts/script_boards/council_haud.py  ->  renders/current/haudenosaunee/council.jpg
"""
import math

from plate_haud_common import (new_canvas, header, footer, panel, para, bullet, wrap, save, sign, bead_num, bead_w, mix,
                               NATION, PAL, PURPLE, WHITE, TAN, OXBLOOD, NAVY, YELLOW, RED, INK, GREY, PANEL, GRID, BODY,
                               SMALL)

TITLES = [('Onondaga', 14), ('Cayuga', 10), ('Oneida', 9), ('Mohawk', 9), ('Seneca', 8)]
assert sum(n for _, n in TITLES) == 50
MOTHERS = mix(OXBLOOD, PANEL, 0.08)
HALL = mix(PANEL, TAN, 0.16)
FIRE = (226, 120, 40)
SR = 25                                          # seat radius


def seat(c, x, y, col, ring=False):
    if ring:
        c.circle(x, y, SR + 11, fill=None, outline=YELLOW, w=7)
    c.circle(x, y, SR, fill=col, outline=INK, w=3)


def arrow(c, pts, col, w=8, head=26):
    c.line(pts, col, w)
    (x0, y0), (x1, y1) = pts[-2], pts[-1]
    a = math.atan2(y1 - y0, x1 - x0)
    tip = (x1 + math.cos(a) * head * 0.4, y1 + math.sin(a) * head * 0.4)
    l = (x1 - math.cos(a) * head + math.cos(a + math.pi / 2) * head * 0.6, y1 - math.sin(a) * head + math.sin(a + math.pi / 2) * head * 0.6)
    r = (x1 - math.cos(a) * head - math.cos(a + math.pi / 2) * head * 0.6, y1 - math.sin(a) * head - math.sin(a + math.pi / 2) * head * 0.6)
    c.poly([tip, l, r], fill=col)


def step_badge(c, x, y, n, r=30, fill=NAVY):
    c.circle(x, y, r, fill=fill, outline=WHITE, w=4)
    c.text(x, y + 1, str(n), int(r * 1.25), True, WHITE, anchor='mm')


def bezier(p0, p1, p2, n=30):
    return [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0],
             (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]) for t in [i / n for i in range(n + 1)]]


# ------------------------------------------------------------------ the hall plan
def hall(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'THE HALL, FROM ABOVE', PAL, sub='one long barrel vault with rounded ends  ·  diagram, not to scale')
    hx0, hx1, hy0, hy1 = x + 60, x + w - 60, y0 + 40, y0 + 1140
    c.rect(hx0, hy0, hx1, hy1, fill=HALL, outline=INK, w=5, r=210)
    fx, fy = 1304, (hy0 + hy1) / 2                       # the fire
    # --- Elder Brothers (top): Mohawk 9, Seneca 8
    ey = fy - 250
    xs = [760 + i * 68 for i in range(17)]
    for i, sx in enumerate(xs):
        seat(c, sx, ey, NATION['Mohawk'] if i < 9 else NATION['Seneca'])
    c.rect(xs[0] - 36, ey - 112, xs[-1] + 36, ey - 60, fill=MOTHERS, r=10)
    c.text((xs[0] + xs[-1]) / 2, ey - 86, 'clan mothers, behind their chiefs', SMALL, True, WHITE, anchor='mm')
    c.text(xs[0] - 36, ey - 170, 'ELDER BROTHERS', 46, True, INK, anchor='lm')
    c.text((xs[0] + xs[8]) / 2, ey + 52, 'Mohawk  9', SMALL, True, INK, anchor='mm')
    c.text((xs[9] + xs[16]) / 2, ey + 52, 'Seneca  8', SMALL, True, INK, anchor='mm')
    # --- Younger Brothers (bottom): Oneida 9, Cayuga 10
    yy = fy + 250
    xs2 = [764 + i * 60 for i in range(19)]
    for i, sx in enumerate(xs2):
        seat(c, sx, yy, NATION['Oneida'] if i < 9 else NATION['Cayuga'])
    c.rect(xs2[0] - 36, yy + 60, xs2[-1] + 36, yy + 112, fill=MOTHERS, r=10)
    c.text((xs2[0] + xs2[-1]) / 2, yy + 86, 'clan mothers, behind their chiefs', SMALL, True, WHITE, anchor='mm')
    c.text(xs2[0] - 36, yy + 170, 'YOUNGER BROTHERS', 46, True, INK, anchor='lm')
    c.text((xs2[0] + xs2[8]) / 2, yy - 52, 'Oneida  9', SMALL, True, INK, anchor='mm')
    c.text((xs2[9] + xs2[18]) / 2, yy - 52, 'Cayuga  10', SMALL, True, INK, anchor='mm')
    # --- Onondaga firekeepers (the head of the fire, between the two sides): 14, two rows of 7
    cols = (2010, 2078)
    ys = [fy + (k - 3) * 64 for k in range(7)]
    for cx in cols:
        for k, sy in enumerate(ys):
            seat(c, cx, sy, NATION['Onondaga'], ring=(cx == cols[0] and k == 3))
    c.rect(2132, ys[0] - 36, 2180, ys[-1] + 36, fill=MOTHERS, r=10)
    c.text(2095, ys[0] - 150, 'ONONDAGA', 38, True, INK, anchor='mm')
    c.text(2095, ys[0] - 106, 'FIREKEEPERS  14', 38, True, INK, anchor='mm')
    # --- the fire: a small fire in a low stone hearth
    c.rect(fx - 58, fy - 58, fx + 58, fy + 58, fill=(170, 162, 150), outline=INK, w=3, r=8)
    c.circle(fx, fy, 30, fill=FIRE, outline=(150, 60, 20), w=3)
    c.circle(fx, fy, 13, fill=(250, 210, 90))
    # --- public gallery at the west end: children on the front bench
    gy0, gy1 = fy - 230, fy + 230
    for k, bx in enumerate((380, 450, 520, 590)):
        if k == 3:   # the children's front bench: white with child dots, so it never reads as a nation colour
            c.rect(bx, gy0, bx + 34, gy1, fill=WHITE, outline=INK, w=4, r=6)
            for cy_ in range(int(gy0) + 26, int(gy1) - 10, 42):
                c.circle(bx + 17, cy_, 7, fill=INK)
        else:
            c.rect(bx, gy0, bx + 34, gy1, fill=mix(TAN, PANEL, 0.25), outline=INK, w=2, r=6)
    c.text(497, gy0 - 76, 'PUBLIC', 40, True, INK, anchor='mm')
    c.text(497, gy0 - 32, 'GALLERY', 40, True, INK, anchor='mm')
    c.text(300, gy1 + 44, 'front bench (dotted):', SMALL, True, INK, anchor='lm')
    c.text(300, gy1 + 88, 'children,', SMALL, False, INK, anchor='lm')
    c.text(300, gy1 + 132, '"faces yet to come"', SMALL, False, INK, anchor='lm')
    # --- review wall at the end of the hall
    wx = hx0 + 40
    segs = ['w', 'w', 'w', 'w', 'h', 'e', 'e']
    sh = 54
    wy0 = fy - 3.5 * sh
    c.rect(wx - 8, wy0 - 8, wx + 52, wy0 + 7 * sh + 8, fill=(120, 92, 62), r=6)
    for i, s in enumerate(segs):
        sy = wy0 + i * sh
        c.rect(wx, sy + 3, wx + 44, sy + sh - 3, fill=(40, 24, 52))
        if s == 'w':
            c.poly([(wx + 22, sy + 10), (wx + 38, sy + sh / 2), (wx + 22, sy + sh - 10), (wx + 6, sy + sh / 2)], fill=WHITE)
        elif s == 'h':
            c.poly([(wx + 22, sy + 10), (wx + 38, sy + sh / 2), (wx + 22, sy + sh - 10), (wx + 6, sy + sh / 2)], outline=WHITE, w=4)
    c.text(wx - 6, wy0 - 76, 'review', SMALL, True, INK, anchor='lm')
    c.text(wx - 6, wy0 - 38, 'wall', SMALL, True, INK, anchor='lm')
    # --- the path of a matter (numbers as in the right-hand panel)
    step_badge(c, 1010, ey + 112, 1)
    arrow(c, [(1190, ey + 78), (1190, yy - 92)], NAVY)
    step_badge(c, 1190, fy, 2)
    arrow(c, [(1420, yy - 92), (1420, ey + 78)], NAVY)
    step_badge(c, 1420, fy, 3)
    arrow(c, bezier((1500, ey + 105), (1800, ey + 110), (1960, fy - 60)), NAVY)
    step_badge(c, 1765, ey + 130, 4)
    c.text(fx, fy + 96, 'the fire', SMALL, True, INK, anchor='mm')
    return hy1


def below_hall(c, x, y, w):
    """The fifty titles as one bar, and the legend."""
    c.text(x + 28, y, 'THE FIFTY TITLES, BY NATION', 40, True, INK)
    by = y + 58
    bw = w - 56
    cell = bw / 50
    xx = x + 28
    for nat, n in TITLES:
        for k in range(n):
            c.rect(xx + k * cell + 2, by, xx + (k + 1) * cell - 2, by + 56, fill=NATION[nat], outline=INK, w=2, r=6)
        tcol = INK
        c.text(xx + n * cell / 2, by + 88, f'{nat}  {n}', BODY, True, tcol, anchor='mm')
        xx += n * cell
    ly = by + 150
    colw = (w - 56) / 2
    lx0, lx1 = x + 28, x + 28 + colw
    # left column
    seat(c, lx0 + 28, ly + 22, NATION['Mohawk'])
    para(c, lx0 + 76, ly, 'one seat for each chief title (colour = nation)', BODY, colw - 100)
    seat(c, lx0 + 28, ly + 92, NATION['Onondaga'], ring=True)
    para(c, lx0 + 76, ly + 70, 'the Tadodaho, the Onondaga title that chairs', BODY, colw - 100)
    c.rect(lx0 + 4, ly + 146, lx0 + 52, ly + 182, fill=MOTHERS, r=8)
    para(c, lx0 + 76, ly + 140, 'clan mothers sit behind their nation\'s chiefs', BODY, colw - 100)
    # right column
    step_badge(c, lx1 + 28, ly + 22, 1, r=24)
    para(c, lx1 + 76, ly, 'a matter\'s path across the fire (see right)', BODY, colw - 100)
    c.rect(lx1 + 4, ly + 76, lx1 + 52, ly + 108, fill=WHITE, outline=INK, w=4, r=6)
    for dx_ in (16, 28, 40):
        c.circle(lx1 + dx_, ly + 92, 4, fill=INK)
    para(c, lx1 + 76, ly + 70, 'the children\'s front bench: a gallery custom; speakers still address the fire', BODY, colw - 100)
    para(c, lx1 + 76, ly + 186, 'Tuscarora (sixth nation since 1722): no titles of their own; the fifty are unchanged', BODY,
         colw - 100, fill=GREY)


# ------------------------------------------------------------------ the right column
def path_panel(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'A MATTER\'S PATH', PAL, sub='Great Law order, unchanged')
    steps = [
        ('Elder Brothers', 'The Mohawk and Seneca chiefs deliberate first and reach one mind.'),
        ('Across the fire', 'The matter passes to the Younger Brothers, Oneida and Cayuga.'),
        ('Back', 'The Younger Brothers return it to the Elder Brothers.'),
        ('The firekeepers', 'The Onondaga confirm the matter, or return it to be talked again.'),
    ]
    yy = y0 + 36
    for i, (lead, txt) in enumerate(steps):
        step_badge(c, x + 64, yy + 30, i + 1, r=32)
        c.text(x + 116, yy, lead, 40, True, INK)
        yy = para(c, x + 116, yy + 52, txt, BODY, w - 150)
        yy += 22
    c.line([(x + 28, yy), (x + w - 28, yy)], GRID, 2, curve=False)
    yy += 22
    yy = para(c, x + 28, yy, 'Nothing is decided until everyone agrees.', 40, w - 56, bold=True, fill=PURPLE)
    yy += 8
    para(c, x + 28, yy, 'Every AI crosses the fire on this same path. It is a record, not a voice: it has no seat, and a '
         'keeper reads its findings aloud.', BODY, w - 56)


def belt_panel(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'THE REVIEW BELT', PAL, sub='seven segments, one per generation ahead')
    segs = ['w', 'w', 'w', 'w', 'h', 'e', 'e']
    bx0, by0 = x + 28, y0 + 34
    bw, bh = w - 56, 190
    c.rect(bx0 - 8, by0 - 8, bx0 + bw + 8, by0 + bh + 8, fill=(120, 92, 62), r=8)
    sw = bw / 7
    for i, s in enumerate(segs):
        sx = bx0 + i * sw
        c.rect(sx + 4, by0, sx + sw - 4, by0 + bh, fill=(40, 24, 52))
        cx, cy = sx + sw / 2, by0 + bh / 2
        for gx in range(9):
            for gy in range(9):
                px, py = sx + 16 + gx * (sw - 32) / 8, by0 + 16 + gy * (bh - 32) / 8
                d = abs(gx - 4) + abs(gy - 4)
                if s == 'w' and d <= 4:
                    col = WHITE
                elif s == 'h' and d == 4:
                    col = WHITE
                else:
                    col = (64, 46, 78) if s != 'e' else (30, 20, 38)
                c.circle(px, py, 6.5 if col == WHITE else 4.5, fill=col)
        bead_num(c, cx - bead_w(i + 1, 34) / 2, by0 + bh + 22, i + 1, 34, PURPLE)
    yy = by0 + bh + 80
    keys = [('w', 'white: clear'), ('h', 'hollow: concern'), ('e', 'dark: not yet woven')]
    kx = x + 28
    for s, lab in keys:
        c.rect(kx, yy, kx + 44, yy + 44, fill=(40, 24, 52), r=4)
        if s == 'w':
            c.poly([(kx + 22, yy + 6), (kx + 38, yy + 22), (kx + 22, yy + 38), (kx + 6, yy + 22)], fill=WHITE)
        elif s == 'h':
            c.poly([(kx + 22, yy + 6), (kx + 38, yy + 22), (kx + 22, yy + 38), (kx + 6, yy + 22)], outline=WHITE, w=4)
        c.text(kx + 58, yy + 22, lab, BODY, False, INK, anchor='lm')
        kx += 66 + c.tw(lab, BODY) + 40
    yy += 74
    yy = para(c, x + 28, yy, 'The timber-framed bead wall at the end of the hall shows the belt. After consensus a woman '
              'weaves the segment in real shell beads on a loom: the belt is the record and the wall mirrors it. The belt '
              'is never finished.', BODY, w - 56)
    yy += 14
    c.line([(x + 28, yy), (x + w - 28, yy)], GRID, 2, curve=False)
    yy += 18
    c.text(x + 28, yy, 'THE QUEUE IN 2035, MODELS', 34, True, GREY)
    yy += 50
    figs = [(312, 'submitted'), (41, 'reviewed'), (215, 'waiting'), (56, 'withdrawn')]
    cw = (w - 56) / 4
    for i, (n, lab) in enumerate(figs):
        fx = x + 28 + i * cw
        bead_num(c, fx, yy, n, 30, PURPLE)
        c.text(fx, yy + 44, f'{n}', 56, True, INK)
        c.text(fx, yy + 110, lab, BODY, False, GREY)
    yy += 170
    sign(c, 'seven', x + 28, yy, 66)
    para(c, x + 112, yy + 2, 'A reviewed AI carries the SEVEN GENERATIONS mark. Median wait: 19 months; the weather '
         'and land model is still in the queue.', BODY, w - 140)


def build():
    c = new_canvas()
    header(c, 'fire', 'THE GRAND COUNCIL',
           'How the fifty titles sit across the fire, and how a matter passes  ·  offices only, no names  ·  2035')
    hx, hy, hw, hh = 40, 236, 2400, 1814
    bottom = hall(c, hx, hy, hw, hh)
    below_hall(c, hx, bottom + 40, hw)
    path_panel(c, 2460, 236, 1340, 790)
    belt_panel(c, 2460, 1046, 1340, 1004)
    footer(c, 'Canon: docs/canon/haudenosaunee.md (Governance; AI and the Grand Council), religion_governance.md, factbook.md.  '
              'Never drawn: the condolence, the raising of a chief, antlers of office, masks, real belts.')
    save(c, 'council')


if __name__ == '__main__':
    build()
