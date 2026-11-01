"""Calendar plate, Mexica (Cemanahuac): the festival year 10 Acatl as a wheel. Code-drawn, 3840x2160.

Canon: docs/canon/mexica.md (Religion and calendar; City atlas 5-7; Day chapter date), canon/mexica/religion_governance.md A2,
canon/mexica/atlas_factboard.md G (veintena dates and rain), canon/mexica/atlas_ch5-7.md, canon/mexica/economy_interiors.md
(wages), docs/canon/mexica-timeline.md. Dates assume the Caso-type year start, never leap-corrected (calendar consultant).
Output: renders/current/mexica/calendar.jpg
Run: python scripts/script_boards/calendar_mexica.py
"""
import datetime as dt
import math

from PIL import Image, ImageDraw

from plate_util import (Canvas, K, RED, TURQ, CREAM, INK, OCHRE, JADE, BROWN, STONE, GREY, PANEL, GRID, PURPLE,
                        g, wrap, para, fret_strip, save, mix)

START = dt.date(2034, 10, 21)
NDAYS = 365
# name, high, low, rain mm (canon/mexica/atlas_factboard.md table G; rain used here)
VEINTENAS = [
    ('Atlcahualo', 30), ('Tlacaxipehualiztli', 9), ('Tozoztontli', 4), ('Huey Tozoztli', 5), ('Toxcatl', 5),
    ('Etzalcualiztli', 5), ('Tecuilhuitontli', 6), ('Huey Tecuilhuitl', 8), ('Tlaxochimaco', 17), ('Xocotl Huetzi', 26),
    ('Ochpaniztli', 36), ('Teotleco', 87), ('Tepeilhuitl', 102), ('Quecholli', 114), ('Panquetzaliztli', 112),
    ('Atemoztli', 108), ('Tititl', 94), ('Izcalli', 59)]
NEMONTEMI_RAIN = 12
assert sum(r for _, r in VEINTENAS) + NEMONTEMI_RAIN == 839
CANON_DATES = {  # spot checks against atlas_factboard.md G
    'Huey Tozoztli': ('20 Dec', '8 Jan'), 'Toxcatl': ('9 Jan', '28 Jan'), 'Ochpaniztli': ('9 May', '28 May'),
    'Atemoztli': ('17 Aug', '5 Sep'), 'Tititl': ('6 Sep', '25 Sep'), 'Izcalli': ('26 Sep', '15 Oct')}
WET = range(11, 18)       # veintenas 12-18 (0-based 11..17): the rains, late May to mid-October


def day(d):
    return START + dt.timedelta(days=d)


def fmt(d):
    return f'{d.day} {d.strftime("%b")}'


def doy(date):
    return (date - START).days


for i, (nm, _) in enumerate(VEINTENAS):
    if nm in CANON_DATES:
        assert (fmt(day(20 * i)), fmt(day(20 * i + 19))) == CANON_DATES[nm], nm
assert fmt(day(360)) == '16 Oct' and fmt(day(364)) == '20 Oct' and day(364).year == 2035
WAGE = doy(dt.date(2035, 9, 5))
CROSS = doy(dt.date(2035, 9, 19))
assert WAGE == 20 * 16 - 1                       # last day of Atemoztli (veintena 16)
assert 20 * 16 <= CROSS < 20 * 17                # inside Tititl
# day signs: 5 Sep = 3 Acatl (13th sign), so 19 Sep is 14 days later
assert ((13 - 1 + 14) % 20) + 1 == 7 and ((3 - 1 + 14) % 13) + 1 == 4   # 4 Mazatl (7th sign)

# ------------------------------------------------------------------ geometry
CX, CY = 1490, 1180
R_DISC = 214
R_RAIN0, R_RAIN1 = 222, 336
R_V0, R_V1 = 344, 684
R_M0, R_M1 = 692, 760
R_ANCH = 774


def ang(d):
    """screen angle in degrees (clockwise from +x) of day offset d (0 = 21 Oct 2034 at 12 o'clock)."""
    return -90 + 360 * d / NDAYS


def pt(r, a_deg):
    a = math.radians(a_deg)
    return CX + r * math.cos(a), CY + r * math.sin(a)


def ring_seg(c, r0, r1, d0, d1, fill, outline=None, w=2):
    """Annular sector from day d0 to d1 (exclusive end)."""
    a0, a1 = ang(d0), ang(d1)
    n = max(8, int(abs(a1 - a0) * 2))
    outer = [pt(r1, a0 + (a1 - a0) * i / n) for i in range(n + 1)]
    inner = [pt(r0, a1 - (a1 - a0) * i / n) for i in range(n + 1)]
    c.poly(outer + inner, fill=fill)
    if outline:
        c.line(outer, outline, w)
        c.line(inner, outline, w)
        c.line([pt(r0, a0), pt(r1, a0)], outline, w, curve=False)
        c.line([pt(r0, a1), pt(r1, a1)], outline, w, curve=False)


def rot_text(c, x, y, lines, a_deg, mode='radial'):
    """Draw centred multi-line text rotated: 'radial' runs along the radius, 'tangent' along the ring.
    lines = [(text, size, bold, colour)]. Flipped so it is never upside down."""
    fonts = [c.f(s, b) for _, s, b, _ in lines]
    ws = [c.d.textbbox((0, 0), t, font=f)[2] for (t, _, _, _), f in zip(lines, fonts)]
    lh = [int(s * K * 1.18) for _, s, _, _ in lines]
    wi, hi = max(ws) + 8, sum(lh) + 8
    im = Image.new('RGBA', (wi, hi), (0, 0, 0, 0))
    dd = ImageDraw.Draw(im)
    yy = 4
    for (t, s, b, col), f, h in zip(lines, fonts, lh):
        dd.text((wi / 2, yy + h / 2), t, font=f, fill=col + (255,), anchor='mm')
        yy += h
    a = a_deg if mode == 'radial' else a_deg + 90
    a = (a + 360) % 360
    if 90 < a < 270:
        a -= 180
    im = im.rotate(-a, resample=Image.BICUBIC, expand=True)
    c.im.paste(im, (int(c.s(x) - im.width / 2), int(c.s(y) - im.height / 2)), im)


# ------------------------------------------------------------------ wheel
def wheel(c):
    dry, wet = mix(PANEL, OCHRE, 0.30), mix(PANEL, TURQ, 0.30)
    # veintena ring
    for i, (nm, rain) in enumerate(VEINTENAS):
        d0 = 20 * i
        ring_seg(c, R_V0, R_V1, d0, d0 + 20, wet if i in WET else dry, INK, 3)
        am = ang(d0 + 10)
        x, y = pt((R_V0 + R_V1) / 2, am)
        assert c.tw(f'{i + 1} {nm}', 34, True) < R_V1 - R_V0 - 16, nm
        rot_text(c, x, y, [(f'{i + 1} {nm}', 34, True, INK),
                           (f'{fmt(day(d0))} - {fmt(day(d0 + 19))}', 32, False, GREY)], am)
    ring_seg(c, R_V0, R_V1, 360, 365, INK, INK, 3)
    x, y = pt((R_V0 + R_V1) / 2, ang(362.5))
    rot_text(c, x, y, [('Nemontemi', 30, True, CREAM)], ang(362.5))
    # rain ring
    ring_seg(c, R_RAIN0, R_RAIN1, 0, 365, PANEL)
    for mm in (50, 100):
        r = R_RAIN0 + (R_RAIN1 - R_RAIN0 - 8) * mm / 114
        c.circle(CX, CY, r, outline=GRID, w=2)
    for i, (nm, rain) in enumerate(VEINTENAS + [('nem', NEMONTEMI_RAIN)]):
        d0, d1 = (20 * i + 3, 20 * i + 17) if i < 18 else (360.6, 364.4)
        rr = R_RAIN0 + (R_RAIN1 - R_RAIN0 - 8) * rain / 114
        ring_seg(c, R_RAIN0, max(rr, R_RAIN0 + 3), d0, d1, TURQ)
    c.circle(CX, CY, R_RAIN1, outline=INK, w=2)
    # rain scale labels on the 12 o'clock spoke
    for mm in (50, 100):
        r = R_RAIN0 + (R_RAIN1 - R_RAIN0 - 8) * mm / 114
        c.halo_text(CX - 6, CY - r, f'{mm} mm', 24, False, TURQ, PANEL, 'rm', 3)
    # month ring
    d = 0
    k = 0
    while d < NDAYS:
        dd = day(d)
        nxt = dt.date(dd.year + (dd.month == 12), dd.month % 12 + 1, 1)
        d1 = min(NDAYS, doy(nxt))
        ring_seg(c, R_M0, R_M1, d, d1, CREAM if k % 2 == 0 else mix(CREAM, STONE, 0.35), INK, 2)
        lab = dd.strftime('%b')
        if dd.month == 1 or d == 0:
            lab += f' {dd.year}'
        if d1 - d >= 9:
            am = ang((d + d1) / 2)
            x, y = pt((R_M0 + R_M1) / 2, am)
            rot_text(c, x, y, [(lab, 32, True, INK)], am, mode='tangent')
        d, k = d1, k + 1
    c.circle(CX, CY, R_M1, outline=INK, w=3)
    # wage days: a cloth note (cream, red border) on the last day of every veintena
    for i in range(18):
        a = ang(20 * i + 19.5)
        x, y = pt(R_V0 - 1, a)
        note(c, x, y, 13, a)
    # centre disc
    c.circle(CX, CY, R_DISC, fill=CREAM, outline=INK, w=4)
    c.put(g('day13_acatl'), CX - 60, CY - 186, 120, 120)
    for j in range(10):
        r_, col_ = divmod(j, 5)
        c.circle(CX - 64 + col_ * 32, CY - 44 + r_ * 30, 11, fill=RED, outline=INK, w=2)
    c.text(CX, CY + 56, 'Year 10 Acatl', 44, True, INK, anchor='mm')
    c.text(CX, CY + 104, '21 Oct 2034 -', 30, False, GREY, anchor='mm')
    c.text(CX, CY + 140, '20 Oct 2035', 30, False, GREY, anchor='mm')


def note(c, x, y, s, a_deg=0):
    """Cloth note: cream with a red border, drawn as a small rotated square."""
    a = math.radians(a_deg)
    pts = []
    for u, v in ((-s, -s * 0.7), (s, -s * 0.7), (s, s * 0.7), (-s, s * 0.7)):
        pts.append((x + u * math.cos(a) - v * math.sin(a), y + u * math.sin(a) + v * math.cos(a)))
    c.poly(pts, fill=CREAM, outline=RED, w=4)


# ------------------------------------------------------------------ callouts
CALL = [  # (day offset at anchor, title, body, style)
    (0.5, '21 Oct 2034: 1 Atlcahualo', 'The year opens. Once the first rain feast, Atlcahualo now starts the dry season: '
     'the rain rites split off from the count.', 'feast'),
    (doy(dt.date(2035, 1, 1)), 'The cold weeks', 'About six frost nights a year at the city edge, in Huey Tozoztli and '
     'Toxcatl; none on the Island.', 'season'),
    (90, 'Toxcatl, 9-28 Jan', 'In May in 1519, now in the cold. Popped-maize garlands; the flute player breaks his '
     'flutes at the stair foot and walks free.', 'feast'),
    (179.5, 'Feasts of the dead, 30 Mar-8 May', 'Miccailhuitontli and Huey Miccailhuitl: ashes in the tower niches; '
     'marigolds grown on irrigated beds.', 'feast'),
    (210, 'Ochpaniztli, 9-28 May', 'The street sweep in the hottest weeks, near 27 °C; the lake at its lowest, salt '
     'crust on the shore.', 'feast'),
    (220.5, 'The rains break, late May', 'Field rites follow the weather: the tonalpouhque read their day from the '
     'AI rain forecast.', 'season'),
    (290, 'Panquetzaliztli, 28 Jul-16 Aug', 'The years are bound in this veintena: the New Fire of 2027 was lit here; '
     'the next is in 2079.', 'feast'),
    (WAGE + 0.5, '5 Sep 2035 = 3 Acatl', 'Last day of Atemoztli, "the descent of the water", in the wettest weeks: '
     'a wage day.', 'story'),
    (CROSS + 0.5, '19 Sep 2035 = 4 Mazatl', "In Tititl, about four weeks before the nemontemi: the anniversary of the "
     "1985 and 2017 quakes, when the city rehearses its own end.", 'story'),
    (350, 'Izcalli, 26 Sep-15 Oct', 'Midnight fire-drilling in every calpolli hall; the lake at its yearly high; '
     'marigolds in bloom.', 'feast'),
    (362.5, 'Nemontemi, 16-20 Oct', 'Five empty days: markets, schools and offices shut, non-essential AI dark. '
     '11 Tecpatl begins on 21 Oct.', 'feast'),
]
CW = 600          # callout box width
TS, BS, BLH = 36, 34, 41


def callouts(c):
    left, right = [], []
    for d, t, b, st in CALL:
        a = ang(d)
        ax, ay = pt(R_M1 + 6, a)
        (left if ax < CX - 1 else right).append((ay, ax, a, t, b, st))
    for side, items in (('L', left), ('R', right)):
        items.sort()
        blocks = []
        for ay, ax, a, t, b, st in items:
            lines = wrap(c, b, BS, False, CW - 40)
            h = 18 + 46 + BLH * len(lines) + 14
            blocks.append([ay - h / 2, h, ay, ax, a, t, lines, st])
        # resolve overlaps: push down, then pull up from the bottom limit
        top, bot, gap = 236, 2060, 22
        for i, bl in enumerate(blocks):
            lo = top if i == 0 else blocks[i - 1][0] + blocks[i - 1][1] + gap
            bl[0] = max(bl[0], lo)
        for i in range(len(blocks) - 1, -1, -1):
            hi = bot - blocks[i][1] if i == len(blocks) - 1 else blocks[i + 1][0] - gap - blocks[i][1]
            blocks[i][0] = min(blocks[i][0], hi)
        assert blocks[0][0] >= top - 1, side
        for y0, h, ay, ax, a, t, lines, st in blocks:
            if side == 'L':
                bx0 = 56
                ex = bx0 + CW
            else:
                bx0 = 2310
                ex = bx0
            col = RED if st == 'story' else (TURQ if st == 'season' else INK)
            # leader: radial stub then straight to the box edge
            sx, sy = pt(R_ANCH + 26, a)
            ex2 = ex + (14 if side == 'L' else -14)
            ey = min(max(ay, y0 + 30), y0 + h - 30)
            c.line([(ax, ay), (ex2, ey)], col, 3)
            c.circle(ax, ay, 9, fill=col, outline=INK, w=2)
            fill = mix(CREAM, RED, 0.12) if st == 'story' else PANEL
            c.rect(bx0, y0, bx0 + CW, y0 + h, fill=fill, outline=col, w=4 if st == 'story' else 2, r=10)
            tx = bx0 + 22
            if st == 'story':
                gl = 'day07_mazatl' if 'Mazatl' in t else 'day13_acatl'
                c.put(g(gl), bx0 + CW - 76, y0 + 10, 60, 60)
            c.text(tx, y0 + 16, t, TS, True, RED if st == 'story' else INK)
            yy = y0 + 18 + 46
            for ln in lines:
                c.text(tx, yy, ln, BS, False, INK)
                yy += BLH


# ------------------------------------------------------------------ side panel
def side_panel(c):
    x0, x1, y0, y1 = 2960, 3784, 236, 2060
    c.rect(x0, y0, x1, y1, fill=PANEL, outline=INK, w=3, r=14)
    c.rect(x0, y0, x1, y0 + 84, fill=INK, r=14)
    c.rect(x0, y0 + 50, x1, y0 + 84, fill=INK)
    c.text(x0 + 28, y0 + 42, 'HOW TO READ IT', 48, True, CREAM, anchor='lm')
    x = x0 + 28
    w = x1 - x0 - 56
    y = y0 + 112
    rows = [
        ('sw', mix(PANEL, OCHRE, 0.30), 'Tonalco, the dry season (Nov-May)'),
        ('sw', mix(PANEL, TURQ, 0.30), 'Xopan, the rains: veintenas 12-18, late May to mid-Oct'),
        ('bar', TURQ, 'Rain per veintena, mm (inner ring); 839 mm a year'),
        ('note', None, 'Wage day: the last day of every veintena, 18 a year'),
        ('dot', INK, 'Count feast: falls where the count puts it'),
        ('dot', TURQ, 'Season: follows the sun and the weather'),
        ('dot', RED, 'Key date'),
    ]
    for kind, col, lab in rows:
        if kind == 'sw':
            c.rect(x, y + 4, x + 52, y + 40, fill=col, outline=INK, w=2)
        elif kind == 'bar':
            c.rect(x + 14, y + 2, x + 38, y + 42, fill=col)
        elif kind == 'note':
            note(c, x + 26, y + 22, 16)
        else:
            c.circle(x + 26, y + 22, 13, fill=col, outline=INK, w=2)
        yy = para(c, x + 72, y, lab, 34, w - 72, INK, lh=41)
        y = max(y + 56, yy + 14)
    c.line([(x, y + 4), (x + w, y + 4)], GRID, 2, curve=False)
    y += 30
    c.text(x, y, 'WHY THE FEASTS DRIFT', 34, True, INK)
    y = para(c, x, y + 50, 'The 365-day count has never had a leap day: one would break the 52-year bundle. The '
             'veintenas slip about one day every four years and have moved about four months since 1520.',
             34, w, INK, lh=41)
    y = para(c, x, y + 18, 'Count feasts fall where the count puts them, in any season. The rain rites follow the '
             'weather, dated by a human reader from the AI forecast: the machine counts, a person reads.',
             34, w, INK, lh=41)
    c.line([(x, y + 14), (x + w, y + 14)], GRID, 2, curve=False)
    y += 40
    c.put(g('warn_fire'), x, y, 44, 44)
    c.text(x + 58, y + 22, 'NEW FIRE', 34, True, INK, anchor='lm')
    y = para(c, x, y + 62, 'Every 52 years, in Panquetzaliztli: 2027 (2 Acatl), next 2079.', 34, w, INK, lh=41)
    c.line([(x, y + 14), (x + w, y + 14)], GRID, 2, curve=False)
    y += 40
    c.text(x, y, 'THE TWO COUNTS', 34, True, INK)
    y = para(c, x, y + 50, 'Both run unbroken. The 365-day count gives the veintenas; the 260-day count gives the day '
             'signs: 5 Sep is 3 Acatl, 19 Sep is 4 Mazatl.', 34, w, INK, lh=41)
    y = para(c, x, y + 18, 'Every adult aged 18 to 70 gives blood at each return of their birth day-sign, every 260 days.',
             34, w, INK, lh=41)
    y = para(c, x, y + 18, 'On wage day one cloth note is handed over by hand; the rest goes to the mirror.',
             34, w, INK, lh=41)
    assert y < y1 - 20, y


def build():
    c = Canvas(CREAM, 'arial')
    fret_strip(c, 0, 46, 'fret')
    c.put(g('day13_acatl'), 50, 64, 120, 120)
    c.text(196, 104, 'THE FESTIVAL YEAR 10 ACATL', 96, True, INK, anchor='lm')
    c.text(200, 170, '18 veintenas of 20 days and the 5 nemontemi, laid on our calendar: 21 Oct 2034 to 20 Oct 2035',
           36, False, GREY, anchor='lm')
    wheel(c)
    callouts(c)
    side_panel(c)
    c.text(70, 2094, 'Sources: docs/canon/mexica.md, canon/mexica/religion_governance.md, atlas_factboard.md, '
           'atlas_ch5-7.md. Working dates assume the Caso-type year start; a calendar consultant must confirm them.',
           30, False, GREY)
    fret_strip(c, 2130, 30, 'eye')
    save(c, 'calendar')


if __name__ == '__main__':
    build()
