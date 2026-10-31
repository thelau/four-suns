"""Encyclopedia plate 'divergence' (section history) for the Haudenosaunee world: one strip, about 1450 to 2035.

Upper lane: attested history (our world); a filled dot means it happens in both worlds, a hollow dot that it happens only in
ours. Lower lane: this world, invented or adapted. The divergence (1633-34) is marked across both lanes.
Facts: docs/canon/haudenosaunee-timeline.md (sections 1-2 and rulings), docs/canon/haudenosaunee.md. Handsome Lake is a
background premise never named on screen, so 1799 is left off. The time axis is piecewise (dense 1600-1730).
Run: python scripts/script_boards/divergence_haud.py  ->  renders/current/haudenosaunee/divergence.jpg
"""
from PIL import Image, ImageDraw

from plate_haud_common import (new_canvas, header, footer, para, wrap, save, mix, K, W,
                               PURPLE, WHITE, TAN, OXBLOOD, NAVY, INK, GREY, PANEL, GRID, BG, SMALL)

AX0, AX1 = 300, 3780
BREAKS = [(1450, 300), (1600, 640), (1730, 2350), (1900, 3080), (2035, 3740)]


def X_lin(yr):
    for (y0, x0), (y1, x1) in zip(BREAKS[:-1], BREAKS[1:]):
        if yr <= y1:
            return x0 + (x1 - x0) * (yr - y0) / (y1 - y0)
    return BREAKS[-1][1]


def X(yr):
    return X_lin(yr)


# (position year, shown year, text, both worlds?)
OURS = [
    (1462, 'Before 1500', 'the Great Law of Peace joins five nations', True),
    (1535, '1535-36', 'Cartier meets the St Lawrence Iroquoians', True),
    (1609, '1609', 'Champlain fights the Mohawk; Hudson arrives', True),
    (1613, '1613', 'the Two Row (Kaswentha), by tradition', True),
    (1633, '1633-34', 'smallpox sweeps the Mohawk country', False),
    (1641, '1640-1701', 'Beaver Wars; Wendat and Erie dispersed', False),
    (1654, '1654-58', 'Le Moyne at the salt springs; Jesuit mission', True),
    (1663, '1661-64', 'Schenectady flats; England takes New Netherland', True),
    (1677, '1677', 'Covenant Chain with the English', True),
    (1701, '1701', 'Great Peace of Montreal', True),
    (1716, '1716', 'ginseng found; in Canton within a decade', True),
    (1721, '1721', 'Boston begins variolation', True),
    (1722, '1722', 'the Tuscarora become the sixth nation', True),
    (1779, '1779', 'Sullivan-Clinton campaign cuts the orchards', False),
    (1828, '1828', 'Oswego Canal opens', True),
    (1884, '1884', 'Solvay works pollute Onondaga Lake', False),
    (1886, '1886', 'Mohawk crews learn high steel', True),
    (1907, '1907', 'Quebec Bridge collapse: 33 Mohawk ironworkers die', False),
    (2013, '2013', 'Two Row Renewal Campaign on the Hudson', True),
    (2024, '8 Apr 2024', 'total eclipse over the homelands', True),
]
THEIRS = [
    (1633, '1630s-50s', 'no collapse, no Beaver Wars: the middleman trade', ),
    (1650, '1650s', 'Wendat, Petun, Neutral, Erie and Lenape survive', ),
    (1661, '1661-64', 'Skahnéhtati the Eastern Door; New Netherland to New England', ),
    (1667, '1660s', 'wampum is record, never price', ),
    (1701, 'c. 1701', 'a Montreal council renews the Dish with One Spoon', ),
    (1720, '1720s', 'smallpox reaches the carrying places, met by variolation', ),
    (1722, '1722', 'the Tuscarora join, with no titles', ),
    (1745, '1700s', 'Chinese ginseng buyers at the treaty ports', ),
    (1779, '1779', 'no campaign: the orchards are never cut', ),
    (1828, '1828-30s', 'Oswego-Seneca canal, then the first corridor rail', ),
    (1835, '1830s', 'silk hats replace beaver: ginseng and timber', ),
    (1882, '1880s', 'ironworkers build New England and Québec bridges', ),
    (1903, '1900s', 'standard time all year; the lake never polluted', ),
    (1925, '1920s-60s', 'rotor sails, portage marine railway, trams', ),
    (1930, 'c. 1930', 'elm disease met by customs seals', ),
    (2013, '2013', 'the paddle becomes the July Two Row renewal', ),
    (2023, '2020s', 'the seventh-generation review of every AI', ),
    (2030, '2030', 'Onondaga\'s one timber lookout', ),
    (2035, '2035', 'ten million people; Treaty Zone council', ),
]
SIZE = 34
PITCH = 40


def rows(c, events, lane_top, dot_style, x_div=None):
    """One event per row, in date order from the top of the lane; the dot sits at its date, the label hangs right
    (or left near the end of the axis). Returns the y of the first row at or after the divergence."""
    y_div = None
    for i, ev in enumerate(events):
        sx = X(ev[0])
        cy = lane_top + 26 + i * PITCH
        both = dot_style == 'ours' and ev[3]
        ycol = OXBLOOD if dot_style == 'theirs' else (PURPLE if both else GREY)
        tcol = INK if (dot_style == 'theirs' or both) else GREY
        yw = c.tw(ev[1] + '  ', SIZE, True)
        wd = yw + c.tw(ev[2], SIZE)
        x0 = sx + 22 if sx + 22 + wd < AX1 + 30 else sx - 22 - wd
        c.rect(x0 - 6, cy - 19, x0 + wd + 6, cy + 19, fill=PANEL if dot_style == 'ours' else LANE2, r=6)
        c.text(x0, cy, ev[1], SIZE, True, ycol, anchor='lm')
        c.text(x0 + yw, cy, ev[2], SIZE, False, tcol, anchor='lm')
        if dot_style == 'theirs':
            c.circle(sx, cy, 11, fill=OXBLOOD, outline=INK, w=3)
        elif both:
            c.circle(sx, cy, 11, fill=PURPLE, outline=INK, w=3)
        else:
            c.circle(sx, cy, 11, fill=PANEL, outline=GREY, w=4)
        if y_div is None and ev[0] >= 1633:
            y_div = cy - 19
    return y_div


def vtext(c, cx, cy, t, size, bold, fill, bg):
    f = c.f(size, bold)
    b = c.d.textbbox((0, 0), t, font=f)
    im = Image.new('RGBA', (b[2] - b[0] + 8, b[3] - b[1] + 8), bg + (0,))
    ImageDraw.Draw(im).text((4 - b[0], 4 - b[1]), t, font=f, fill=fill + (255,))
    im = im.rotate(90, expand=True)
    c.im.paste(im, (int(cx * K - im.width / 2), int(cy * K - im.height / 2)), im)


LANE2 = mix(PANEL, TAN, 0.10)


def build():
    c = new_canvas()
    header(c, 'record', 'TWO HISTORIES, ONE DIVERGENCE',
           'About 1450 to 2035  ·  upper lane: our history (attested)  ·  lower lane: this world (invented or adapted)')
    top0 = 300
    ax_y0 = top0 + 26 + len(OURS) * PITCH + 4
    ax_y1 = ax_y0 + 64
    bot0 = ax_y1 + 6
    bot1 = bot0 + 26 + len(THEIRS) * PITCH
    # lanes and gutters
    c.rect(40, top0 - 10, W - 40, ax_y0 - 6, fill=PANEL, outline=INK, w=3, r=14)
    c.rect(40, bot0, W - 40, bot1, fill=LANE2, outline=INK, w=3, r=14)
    c.rect(40, top0 - 10, 250, ax_y0 - 6, fill=PURPLE, r=14)
    c.rect(40, bot0, 250, bot1, fill=OXBLOOD, r=14)
    vtext(c, 112, (top0 + ax_y0) / 2, 'OUR HISTORY', 50, True, WHITE, PURPLE)
    vtext(c, 186, (top0 + ax_y0) / 2, 'attested', 38, False, WHITE, PURPLE)
    vtext(c, 112, (bot0 + bot1) / 2, 'THIS WORLD', 50, True, WHITE, OXBLOOD)
    vtext(c, 186, (bot0 + bot1) / 2, 'invented or adapted', 38, False, WHITE, OXBLOOD)
    ticks = [1450, 1500, 1550, 1600, 1625, 1650, 1675, 1700, 1725, 1750, 1800, 1850, 1900, 1950, 2000, 2035]
    for t in ticks:                                     # year gridlines across both lanes
        c.line([(X(t), top0), (X(t), ax_y0 - 8)], mix(GRID, PANEL, 0.35), 2, curve=False)
        c.line([(X(t), bot0 + 4), (X(t), bot1 - 6)], mix(GRID, LANE2, 0.35), 2, curve=False)
    xd = X(1633)
    # the shared stretch of the lower lane, before the divergence
    c.rect(270, bot0 + 16, xd - 24, bot1 - 16, fill=mix(LANE2, GRID, 0.45), r=10)
    para(c, 300, bot0 + 50, 'The same history as above until 1633. Everything in this lane follows from one change: the '
         '1600s epidemics never come, and the colonies stay on the coast.', 38, xd - 360, fill=GREY)
    # axis
    c.rect(270, ax_y0, AX1 + 20, ax_y1, fill=INK, r=10)
    for t in ticks:
        tx = X(t)
        c.line([(tx, ax_y0), (tx, ax_y0 + 12)], WHITE, 3, curve=False)
        c.line([(tx, ax_y1 - 12), (tx, ax_y1)], WHITE, 3, curve=False)
        c.text(tx, (ax_y0 + ax_y1) / 2, str(t), 34, True, WHITE, anchor='mm')
    # events
    y_div_top = rows(c, OURS, top0, 'ours')
    rows(c, THEIRS, bot0, 'theirs')
    # divergence marker: from the outbreak row down through the lower lane
    c.line([(xd, y_div_top + 1), (xd, ax_y0)], OXBLOOD, 8, curve=False)
    c.line([(xd, ax_y1), (xd, bot1 + 6)], OXBLOOD, 8, curve=False)
    c.rect(xd - 32, ax_y0 - 2, xd + 32, ax_y1 + 2, fill=OXBLOOD, r=8)
    c.rect(xd - 4, 226, xd + 1080, 280, fill=OXBLOOD, r=10)
    c.poly([(xd - 4, 270), (xd + 26, 270), (xd - 4, 296)], fill=OXBLOOD)
    c.text(xd + 20, 253, 'DIVERGENCE 1633-34: the 1600s epidemics never come', 36, True, WHITE, anchor='lm')
    # key under the strip
    ky = bot1 + 36
    c.circle(70, ky, 11, fill=PURPLE, outline=INK, w=3)
    c.text(94, ky, 'happens in both worlds', SMALL, False, INK, anchor='lm')
    c.circle(560, ky, 11, fill=PANEL, outline=GREY, w=4)
    c.text(584, ky, 'our world only: it never happens here', SMALL, False, INK, anchor='lm')
    c.circle(1240, ky, 11, fill=OXBLOOD, outline=INK, w=3)
    c.text(1264, ky, 'this world only, or changed here', SMALL, False, INK, anchor='lm')
    c.text(W - 60, ky, 'Each dot sits at its date; the axis is compressed before 1600 and after 1730', SMALL, False, GREY, anchor='rm')
    footer(c, 'Canon: docs/canon/haudenosaunee-timeline.md (the one divergence: the 1600s epidemics never come and the colonies '
              'stay coastal), docs/canon/haudenosaunee.md.')
    save(c, 'divergence')


if __name__ == '__main__':
    build()
