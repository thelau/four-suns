"""Encyclopedia plate 'calendar' (section religion) for the Haudenosaunee world: the year wheel of 2035.

Rings, outside in: months and seasons; the public ceremonial cycle; land and city work; treaty renewals and state business.
New moons are computed in code (Meeus, ch. 49: mean phase plus the main periodic terms; EST, standard time all year) and
checked against the dates canon lists. Anchor days: Midwinter opening (about 14 Jan), 8 Apr new moon (crossing
anniversary), 8 May atlas day. Sacred matters: only the public moments are named; no rite, mask or object is drawn.
Facts: docs/canon/haudenosaunee.md (Religion, calendar and governance; Geopolitics s.8 renewal calendar; City atlas ch.
1-11), canon/haudenosaunee/religion_governance.md s.2, atlas_ch5-7.md (seasons), leftovers.md (leisure, defence).
Run: python scripts/script_boards/calendar_haud.py  ->  renders/current/haudenosaunee/calendar.jpg
"""
import datetime as dt
import math

from plate_haud_common import (new_canvas, header, footer, panel, para, bullet, save, sign, mix, wrap,
                               PAL, PURPLE, WHITE, TAN, FOREST, OXBLOOD, NAVY, YELLOW, GREEN, INK, GREY, PANEL, GRID,
                               BODY, SMALL)


# ------------------------------------------------------------------ new moons (Meeus 49)
def new_moon_jde(k):
    T = k / 1236.85
    jde = (2451550.09766 + 29.530588861 * k + 0.00015437 * T ** 2 - 0.000000150 * T ** 3 + 0.00000000073 * T ** 4)
    E = 1 - 0.002516 * T - 0.0000074 * T ** 2
    M = math.radians(2.5534 + 29.10535670 * k - 0.0000014 * T ** 2)
    Mp = math.radians(201.5643 + 385.81693528 * k + 0.0107582 * T ** 2)
    F = math.radians(160.7108 + 390.67050284 * k - 0.0016118 * T ** 2)
    Om = math.radians(124.7746 - 1.56375588 * k + 0.0020672 * T ** 2)
    corr = (-0.40720 * math.sin(Mp) + 0.17241 * E * math.sin(M) + 0.01608 * math.sin(2 * Mp) + 0.01039 * math.sin(2 * F)
            + 0.00739 * E * math.sin(Mp - M) - 0.00514 * E * math.sin(Mp + M) + 0.00208 * E * E * math.sin(2 * M)
            - 0.00111 * math.sin(Mp - 2 * F) - 0.00057 * math.sin(Mp + 2 * F) + 0.00056 * E * math.sin(2 * Mp + M)
            - 0.00042 * math.sin(3 * Mp) + 0.00042 * E * math.sin(M + 2 * F) + 0.00038 * E * math.sin(M - 2 * F)
            - 0.00024 * E * math.sin(2 * Mp - M) - 0.00017 * math.sin(Om))
    return jde + corr


def jd_to_est(jd):
    return dt.datetime(2000, 1, 1, 12) + dt.timedelta(days=jd - 2451545.0) - dt.timedelta(hours=5, seconds=69)


def new_moons(year):
    out = []
    k0 = math.floor((year - 2000) * 12.3685) - 2
    for k in range(k0, k0 + 16):
        d = jd_to_est(new_moon_jde(k))
        if d.year == year:
            out.append(d)
    return out


MOONS = new_moons(2035)
_canon = {(1, 9), (2, 8), (3, 9), (4, 8), (5, 7), (6, 5), (8, 3), (9, 1), (10, 1), (10, 30), (12, 29)}
assert _canon <= {(m.month, m.day) for m in MOONS}, [(m.month, m.day) for m in MOONS]
_apr = [m for m in MOONS if m.month == 4][0]
assert (_apr.hour, abs(_apr.minute - 58) <= 3) == (5, True), _apr


# ------------------------------------------------------------------ the year as angles
def doy(m, d):
    return (dt.date(2035, m, d) - dt.date(2035, 1, 1)).days + 0.5


def ang(day):
    return -90 + 360 * day / 365.0


MONTHS = ['JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN', 'JUL', 'AUG', 'SEP', 'OCT', 'NOV', 'DEC']
SEASON = {0: (205, 218, 238), 1: (205, 218, 238), 11: (205, 218, 238), 2: (206, 226, 196), 3: (206, 226, 196),
          4: (206, 226, 196), 5: (246, 228, 168), 6: (246, 228, 168), 7: (246, 228, 168), 8: (236, 206, 168),
          9: (236, 206, 168), 10: (236, 206, 168)}
C_CER = mix(PURPLE, PANEL, 0.25)
C_LAND = mix(FOREST, PANEL, 0.15)
C_TREATY = mix(OXBLOOD, PANEL, 0.12)

# (start (m, d), end (m, d), label lines)
CEREMONY = [((1, 14), (1, 22), ['Midwinter']), ((3, 3), (3, 29), ['Maple']), ((5, 3), (5, 29), ['Planting']),
            ((6, 3), (6, 28), ['Strawberry']), ((8, 20), (9, 30), ['Green Corn']), ((10, 3), (10, 29), ['Harvest'])]
LAND = [((1, 3), (2, 26), ['ice fishing,', 'snow snake']), ((3, 3), (3, 29), ['sap run']),
        ((4, 3), (4, 28), ['thaw, land', 'allotted']), ((5, 3), (5, 29), ['women', 'plant']),
        ((6, 3), (6, 28), ['wild', 'berries']), ((7, 3), (7, 29), ['lake', 'swimming']),
        ((8, 3), (8, 29), ['corn soup', 'feasts']), ((9, 3), (9, 28), ['ginseng', 'lifted']),
        ((10, 3), (10, 29), ['corn', 'braided']), ((11, 3), (11, 28), ['first', 'snow'])]
TREATY = [((1, 14), (1, 22), ['closed', 'week']), ((3, 2), (3, 31), ['Mahican', 'Abenaki']),
          ((4, 9), (4, 30), ['Wendat']), ((5, 2), (5, 31), ['no', 'visits']), ((7, 2), (7, 31), ['Two', 'Row']),
          ((9, 2), (9, 30), ['the', 'Chain']), ((10, 2), (10, 31), ['Dish']),
          ((11, 2), (11, 30), ['Québec', '2038']), ((12, 2), (12, 31), ['Treaty', 'Zone'])]


def sector(c, cx, cy, r0, r1, a0, a1, fill, outline=None, w=0):
    n = max(6, int(abs(a1 - a0) / 2))
    pts = [(cx + r1 * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + r1 * math.sin(math.radians(a0 + (a1 - a0) * i / n)))
           for i in range(n + 1)]
    pts += [(cx + r0 * math.cos(math.radians(a1 - (a1 - a0) * i / n)), cy + r0 * math.sin(math.radians(a1 - (a1 - a0) * i / n)))
            for i in range(n + 1)]
    c.poly(pts, fill=fill, outline=outline, w=w)


def ring_label(c, cx, cy, r, a, lines, col, halo, size=34):
    """Text set along the tangent at angle a (screen degrees); flipped on the lower half so it always reads left to right."""
    from PIL import Image, ImageDraw
    from plate_haud_common import K
    a = (a + 180) % 360 - 180
    lower = 0 < a < 180
    rot = (a - 90) if lower else (a + 90)
    n = len(lines)
    for i, ln in enumerate(lines):
        off = ((n - 1) / 2 - i) * size * 1.12
        rr = r - off if lower else r + off
        x, y = cx + rr * math.cos(math.radians(a)), cy + rr * math.sin(math.radians(a))
        f = c.f(size, True)
        bb = c.d.textbbox((0, 0), ln, font=f, stroke_width=int(3 * K))
        im = Image.new('RGBA', (bb[2] - bb[0] + 8, bb[3] - bb[1] + 8), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((4 - bb[0], 4 - bb[1]), ln, font=f, fill=col + (255,), stroke_width=int(3 * K),
                                stroke_fill=halo + (255,))
        im = im.rotate(-rot, resample=Image.BICUBIC, expand=True)
        c.im.paste(im, (int(x * K - im.width / 2), int(y * K - im.height / 2)), im)


def wheel(c, cx, cy):
    R = [(690, 760), (540, 680), (380, 530), (220, 370)]
    # months and seasons
    for m in range(12):
        a0, a1 = ang(doy(m + 1, 1) - 0.5), ang(doy(m + 2, 1) - 0.5 if m < 11 else 365)
        sector(c, cx, cy, R[0][0], R[0][1], a0, a1, SEASON[m], outline=INK, w=2)
        ring_label(c, cx, cy, (R[0][0] + R[0][1]) / 2, (a0 + a1) / 2, [MONTHS[m]], INK, SEASON[m], 34)
    # ring grounds
    for (r0, r1), g in zip(R[1:], (mix(PANEL, PURPLE, 0.06), mix(PANEL, FOREST, 0.06), mix(PANEL, OXBLOOD, 0.05))):
        sector(c, cx, cy, r0, r1, -90, 270, g, outline=GRID, w=2)
    for m in range(12):                                  # month spokes
        a = math.radians(ang(doy(m + 1, 1) - 0.5))
        c.line([(cx + R[3][0] * math.cos(a), cy + R[3][0] * math.sin(a)), (cx + R[1][1] * math.cos(a), cy + R[1][1] * math.sin(a))],
               mix(GRID, PANEL, 0.2), 2, curve=False)
    # winter shuttles band (Dec-Mar) at the inner edge of the land ring
    sector(c, cx, cy, R[2][0] + 4, R[2][0] + 22, ang(doy(12, 1)), ang(doy(12, 31)) + 0.5, NAVY)
    sector(c, cx, cy, R[2][0] + 4, R[2][0] + 22, ang(0), ang(doy(3, 31)), NAVY)
    for rng, items, col, txt in ((R[1], CEREMONY, C_CER, WHITE), (R[2], LAND, C_LAND, WHITE), (R[3], TREATY, C_TREATY, WHITE)):
        r0, r1 = rng
        inset = 26 if rng is R[2] else 8
        for (s, e, lab) in items:
            a0, a1 = ang(doy(*s)), ang(doy(*e))
            hollow = lab[0] == 'Québec'
            sector(c, cx, cy, r0 + inset, r1 - 8, a0, a1, PANEL if hollow else col, outline=col if hollow else None,
                   w=4 if hollow else 0)
            mid = (a0 + a1) / 2
            rr = (r0 + inset + r1 - 8) / 2 if rng is not R[3] else r0 + 8 + (r1 - r0 - 16) * 0.64
            if lab == ['Midwinter'] or lab == ['closed', 'week']:
                ring_label(c, cx, cy, rr, mid + (9 if rng is R[1] else 17), lab, col, PANEL)
            else:
                ring_label(c, cx, cy, rr, mid, lab, col if hollow else txt, PANEL if hollow else col)
    # new moons on the rim between months and ceremonies
    for mn in MOONS:
        d = (mn - dt.datetime(2035, 1, 1)).total_seconds() / 86400
        a = math.radians(ang(d))
        c.circle(cx + 684 * math.cos(a), cy + 684 * math.sin(a), 10, fill=INK, outline=PANEL, w=2)
    # anchor days, badges outside the month ring
    for key, (m, d) in (('A', (1, 14)), ('B', (4, 8)), ('C', (5, 8))):
        a = math.radians(ang(doy(m, d)))
        x0, y0 = cx + 760 * math.cos(a), cy + 760 * math.sin(a)
        x1, y1 = cx + 800 * math.cos(a), cy + 800 * math.sin(a)
        c.line([(x0, y0), (x1, y1)], OXBLOOD, 5)
        c.circle(cx + 826 * math.cos(a), cy + 826 * math.sin(a), 28, fill=OXBLOOD, outline=WHITE, w=3)
        c.text(cx + 826 * math.cos(a), cy + 826 * math.sin(a) + 1, key, 34, True, WHITE, anchor='mm')
    # centre
    c.circle(cx, cy, 210, fill=PANEL, outline=GRID, w=2)
    c.text(cx, cy - 34, '2035', 92, True, PURPLE, anchor='mm')
    c.text(cx, cy + 44, 'standard time', 34, False, GREY, anchor='mm')
    c.text(cx, cy + 84, 'all year', 34, False, GREY, anchor='mm')


# ------------------------------------------------------------------ table
ROWS = [
    ('Jan', 'Midwinter opens about 14 Jan', 'snow, skis and winter shuttles; ice fishing, box lacrosse',
     'closed week: no state business; ports open for freight only'),
    ('Feb', 'or on the 8 Feb moon, where the Pleiades are awaited', 'lake ice, about six weeks in most winters; snow snake', ''),
    ('Mar', 'Maple: first sap', 'sap tubing and steaming sugarhouses', 'Mahican and Abenaki renewals'),
    ('Apr', '', 'the thaw; clan mothers allot land each spring',
     'Wendat Brightened Path at Tkaronto, after 8 Apr; China ginseng contract'),
    ('May', 'Planting', 'women plant the hills of corn, beans and squash', 'no visits at Onondaga during planting'),
    ('Jun', 'Strawberry; a hospitality drink on the greenways after it', 'wild strawberries picked', ''),
    ('Jul', '', 'swimming in the clean lake', 'Two Row renewal on Tkaronto harbour'),
    ('Aug', 'Green Corn from late August', 'corn soup at long tables on the greenways', ''),
    ('Sep', 'Green Corn into September', 'ginseng lifted in the maple woods',
     'Covenant Chain with New England, every 7 years, due in 2035'),
    ('Oct', 'Harvest', 'corn braided on the galleries; the visitors\' season', 'Anishinaabe Dish with One Spoon at Onondaga'),
    ('Nov', '', 'first snow on the stubble hills', 'Québec peace renewal: none in 2035, next in 2038'),
    ('Dec', '', 'winter shuttles from December; blizzard drills in every block', 'Treaty Zone joint council, upper Allegheny'),
]


def table(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'THE YEAR, MONTH BY MONTH', PAL)
    cols = [(x + 28, 110, None), (x + 150, 520, C_CER), (x + 700, 610, C_LAND), (x + 1340, w - 1340 - 28, C_TREATY)]
    heads = ['', 'CEREMONY (public moments)', 'LAND AND CITY', 'TREATIES AND STATE']
    yy = y0 + 18
    for (cx, cw, col), hd in zip(cols, heads):
        if col:
            c.rect(cx, yy + 6, cx + 24, yy + 34, fill=col)
            c.text(cx + 34, yy + 20, hd, 34, True, INK, anchor='lm')
    yy += 56
    rh = (y + h - 20 - yy) / 12
    for i, row in enumerate(ROWS):
        ry = yy + i * rh
        if i % 2 == 0:
            c.rect(x + 16, ry, x + w - 16, ry + rh, fill=mix(PANEL, GRID, 0.25), r=6)
        c.text(cols[0][0], ry + rh / 2, row[0], 36, True, INK, anchor='lm')
        for k in (1, 2, 3):
            lines = wrap(c, row[k], 34, cols[k][1] - 20)
            assert len(lines) <= 2, row[k]
            n = len(lines)
            for j, ln in enumerate(lines):
                c.text(cols[k][0], ry + rh / 2 + (j - (n - 1) / 2) * 40, ln, 34, False, INK, anchor='lm')


def notes(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'SACRED MATTERS AND THE MOON', PAL)
    yy = y0 + 22
    yy = bullet(c, x + 28, yy, 'The faithkeepers, named by the clan mothers, set each date by the moon. Only public moments '
                'are named here: arrivals at Midwinter seen from outside the grove with its doors closed, the first sap, '
                'planting, the strawberry drink, corn soup, braiding. No rite is shown.', BODY, w - 56) + 14
    ms = '  ·  '.join(f'{m.day} {MONTHS[m.month - 1].title()}' for m in MOONS)
    yy = bullet(c, x + 28, yy, ms + '  (EST, computed)', BODY, w - 56, bold_lead='New moons 2035:') + 14
    yy = bullet(c, x + 28, yy, 'rings from outside in: months, ceremony, land and city, treaties; dots are the new moons; '
                'the navy band marks the winter shuttles, December to March; A, B and C are the anchor days.', BODY, w - 56,
                bold_lead='On the wheel:')


def anchors(c, x, y, w):
    items = [('A', 'About 14 Jan:', 'Midwinter opens, about the fifth day after the 9 Jan new moon.'),
             ('B', '8 Apr, 05:58:', 'new moon on the anniversary of the 2024 eclipse; '
                                   'Maple thanks has just been held and Planting is next.'),
             ('C', '8 May, a Tuesday:', 'atlas day, the day after the Planting new moon; sunrise 4:49, sunset 19:13.')]
    yy = y
    for k, lead, t in items:
        c.circle(x + 26, yy + 20, 24, fill=OXBLOOD, outline=WHITE, w=3)
        c.text(x + 26, yy + 21, k, 32, True, WHITE, anchor='mm')
        lw = c.tw(lead + ' ', BODY, True)
        c.text(x + 66, yy, lead, BODY, True, INK)
        lines = wrap(c, t, BODY, w - 66 - lw)
        c.text(x + 66 + lw, yy, lines[0], BODY, False, INK)
        yy += 46
        rest = ' '.join(lines[1:])
        if rest:
            yy = para(c, x + 66, yy, rest, BODY, w - 66) + 2
        yy += 8
    return yy


def build():
    c = new_canvas()
    header(c, 'food', 'THE YEAR AT ONONDAGA',
           'Ceremonial cycle, land work, treaty renewals and the story\'s anchor days, 2035')
    wheel(c, 880, 1060)
    yend = anchors(c, 60, 1846, 1640)
    assert yend < 2070, yend
    table(c, 1760, 236, 2040, 1300)
    notes(c, 1760, 1556, 2040, 494)
    footer(c, 'Canon: docs/canon/haudenosaunee.md (Religion, calendar and governance; Geopolitics, renewal calendar; City atlas), '
              'religion_governance.md, atlas_ch5-7.md, leftovers.md.')
    save(c, 'calendar')


if __name__ == '__main__':
    build()
