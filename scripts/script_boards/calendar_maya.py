"""Calendar plate (section: religion), Maya League, the civic year 2035. Code-drawn, 3840x2160.

A strip from 1 Jan 2035 to 31 Mar 2036 (Gregorian months, Haab' years and months with their signs, 2035 rain by Haab'
month against the normal, the tun of the Long Count, seasons and the League diary), then ten dated cards with
Long Count, Tzolk'in and Haab'. Every calendar date is computed here on the canon correlation (GMT 584283, Classic
0-based Haab', docs/canon/maya.md "Calendar") and asserted against the canon's own statements.
Data: docs/canon/maya.md (Calendar; Geopolitics summit calendar; City atlas seasons), canon/maya/religion_governance.md
section 2, canon/maya/atlas_factboard.md (Haab' rain, heat hours, hottest day, first rain), canon/maya/story-engine.md.
Run: python scripts/script_boards/calendar_maya.py
"""
import datetime as dt
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from plates_maya_common import (Canvas, mix, TURQ, RED, INDIGO, CREAM, MAIZE, JADE, INK, GREY, PANEL, GRID,  # noqa
                                sign, title_band, panel, footer, save, para, wrap, BODY, SMALL)
from factboard_maya import HAAB as HAAB_RAIN, MONTH_FILE  # noqa: E402  (rain by Haab' month, year 11 Eb')

# ------------------------------------------------------------------ the count (GMT 584283)
GMT = 584283
DAYS = ["Imix", "Ik'", "Ak'b'al", "K'an", "Chikchan", "Kimi", "Manik'", "Lamat", "Muluk", "Ok", "Chuwen", "Eb'",
        "B'en", "Ix", "Men", "Kib'", "Kab'an", "Etz'nab'", "Kawak", "Ajaw"]
DAY_FILE = ['day_01_imix', 'day_02_ik', 'day_03_akbal', 'day_04_kan', 'day_05_chikchan', 'day_06_kimi', 'day_07_manik',
            'day_08_lamat', 'day_09_muluk', 'day_10_ok', 'day_11_chuwen', 'day_12_eb', 'day_13_ben', 'day_14_ix',
            'day_15_men', 'day_16_kib', 'day_17_kaban', 'day_18_etznab', 'day_19_kawak', 'day_20_ajaw']
MONTHS = ["Pop", "Wo'", "Sip", "Sotz'", "Sek", "Xul", "Yaxk'in", "Mol", "Ch'en", "Yax", "Sak'", "Keh", "Mak",
          "K'ank'in", "Muwan", "Pax", "K'ayab'", "Kumk'u", "Wayeb'"]


def count(d):
    n = d.toordinal() + 1721425 - GMT
    lc, x = [], n
    for u in (144000, 7200, 360, 20, 1):
        lc.append(x // u)
        x %= u
    tz = ((4 + n - 1) % 13 + 1, (19 + n) % 20)
    h = (348 + n) % 365                     # 13.0.0.0.0 = 4 Ajaw 8 Kumk'u
    return '.'.join(map(str, lc)), tz, (h % 20 if h < 360 else h - 360, h // 20)


def tz_s(d):
    t = count(d)[1]
    return f'{t[0]} {DAYS[t[1]]}'


def hb_s(d):
    h = count(d)[2]
    return f'{h[0]} {MONTHS[h[1]]}'


D = dt.date
# the canon's own statements, checked
assert count(D(2012, 12, 21))[0] == '13.0.0.0.0' and tz_s(D(2012, 12, 21)) == '4 Ajaw' and hb_s(D(2012, 12, 21)) == "3 K'ank'in"
assert (count(D(2035, 3, 20))[0], tz_s(D(2035, 3, 20)), hb_s(D(2035, 3, 20))) == ('13.1.2.10.4', "3 K'an", "17 Kumk'u")
assert (tz_s(D(2035, 3, 23)), hb_s(D(2035, 3, 23))) == ("6 Manik'", "0 Wayeb'")
assert (tz_s(D(2035, 3, 27)), hb_s(D(2035, 3, 27))) == ("10 Chuwen", "4 Wayeb'")
assert (count(D(2035, 3, 28))[0], tz_s(D(2035, 3, 28)), hb_s(D(2035, 3, 28))) == ('13.1.2.10.12', "11 Eb'", '0 Pop')
assert (count(D(2035, 5, 16))[0], tz_s(D(2035, 5, 16)), hb_s(D(2035, 5, 16))) == ('13.1.2.13.1', '8 Imix', '9 Sip')
assert (tz_s(D(2035, 5, 23)), hb_s(D(2035, 5, 23))) == ('2 Lamat', '16 Sip')
assert (count(D(2035, 7, 1))[0], tz_s(D(2035, 7, 1)), hb_s(D(2035, 7, 1))) == ('13.1.2.15.7', "2 Manik'", '15 Sek')
assert (count(D(2035, 8, 23))[0], tz_s(D(2035, 8, 23)), hb_s(D(2035, 8, 23))) == ('13.1.3.0.0', '3 Ajaw', '8 Mol')
assert (count(D(2032, 9, 7))[0], tz_s(D(2032, 9, 7)), hb_s(D(2032, 9, 7))) == ('13.1.0.0.0', '2 Ajaw', "3 Ch'en")
assert (count(D(2052, 5, 25))[0], tz_s(D(2052, 5, 25)), hb_s(D(2052, 5, 25))) == ('13.2.0.0.0', '13 Ajaw', "3 Sotz'")
assert count(D(2042, 7, 17))[0] == '13.1.10.0.0' and count(D(2036, 8, 17))[0] == '13.1.4.0.0'
assert hb_s(D(2035, 4, 17)) == "0 Wo'" and hb_s(D(2035, 9, 23)) == "19 Ch'en" and hb_s(D(2035, 9, 4)) == "0 Ch'en"
assert (hb_s(D(2036, 3, 22)), hb_s(D(2036, 3, 26)), hb_s(D(2036, 3, 27))) == ("0 Wayeb'", "4 Wayeb'", '0 Pop')
assert (D(2035, 9, 23) - D(2035, 4, 17)).days + 1 == 160      # the heat-hours season (atlas_factboard.md)
YEAR_PREV = tz_s(D(2034, 3, 28))                               # year bearer of the year that ends at the Wayeb'
YEAR_NEXT = tz_s(D(2036, 3, 27))
assert hb_s(D(2034, 3, 28)) == '0 Pop' and YEAR_PREV == "10 Manik'" and YEAR_NEXT == "12 Kab'an"

START, END = D(2035, 1, 1), D(2036, 3, 31)
NDAYS = (END - START).days + 1

# ten dated cards: (start, end or None, title, line)
CARDS = [
    (D(2035, 3, 20), None, 'Equinox serpent, Chichén', "The national day. Envoys observe, nobody negotiates."),
    (D(2035, 3, 23), D(2035, 3, 27), "Wayeb': five closed days", 'Offices, courts, schools and markets shut; devices fold shut.'),
    (D(2035, 3, 28), None, "0 Pop: year 11 Eb' begins", 'The first reception of the year; gifts of cloth.'),
    (D(2035, 4, 17), None, 'Heat hours begin', 'No outdoor work 11:00-16:00 until 19 Ch\'en (23 Sep): 160 days.'),
    (D(2035, 5, 16), None, 'A day in the city (atlas)', 'A Wednesday in the hottest weeks; the maize heat leaf shows.'),
    (D(2035, 5, 23), None, 'The hottest day, 44 °C', 'Late-May peak; the Kusamil canoe festival falls in these weeks.'),
    (D(2035, 7, 1), None, 'First soaking rain', 'Five weeks late; the water table rises only centimetres.'),
    (D(2035, 8, 23), None, 'Tun ending: the water accord', 'Stela bound in white; ten leaves sealed; Mexico co-seals.'),
    (D(2035, 9, 4), D(2035, 9, 23), "Ch'en: the storm month", 'A storm of 84 mm, the wettest month; the heat hours end.'),
    (D(2036, 3, 22), D(2036, 3, 26), "Next Wayeb', a day earlier", "No leap day in the Haab'; 0 Pop is 27 Mar 2036."),
]
# undated rows (canon gives month or season only)
SEASONS = [((1, 1), (1, 31), 'norte', mix(PANEL, INDIGO, 0.25)), ((4, 1), (4, 30), 'April burn', mix(PANEL, RED, 0.35)),
           ((5, 1), (5, 31), 'heat peak', mix(PANEL, RED, 0.55)), ((6, 1), (6, 30), 'rains fail', mix(PANEL, MAIZE, 0.55)),
           ((7, 1), (9, 3), 'late, thin rains', mix(PANEL, TURQ, 0.35)), ((9, 4), (9, 23), "storm", mix(PANEL, TURQ, 0.7)),
           ((11, 1), (11, 30), 'harvest', mix(PANEL, JADE, 0.45))]
DIARY = [((1, 1), (1, 31), ['Kusamil', 'Basin Council']), ((4, 1), (4, 30), ['Grijalva water', 'commission']),
         ((6, 1), (6, 30), ['hurricane', 'talks, Pole']), ((9, 1), (9, 30), ['council and', 'grain talks']),
         ((11, 1), (11, 30), ['cacao levy', 'review'])]          # the late-May Kusamil canoe festival is on card 6


def build():
    c = Canvas(CREAM, 'arial')
    title_band(c, 'tun', "THE CIVIC YEAR 11 EB'",
               "The Maya League's 2035 calendar in Long Count, Tzolk'in and Haab', with its key days")
    # small key in the title band
    kx = 2700
    sign(c, 'day_04_kan', kx, 52, 64, 64)
    c.text(kx + 80, 84, "Tzolk'in day, red cartouche", SMALL, False, INK, anchor='lm')
    sign(c, 'month_18_kumku', kx, 126, 64, 64)
    c.text(kx + 80, 158, "Haab' month, indigo frame", SMALL, False, INK, anchor='lm')
    strip(c, 40, 214, 3760, 790)
    cards(c, 40, 1024, 3760, 960)
    c.text(60, 2014, "Long Count landmarks: 13.0.0.0.0 21 Dec 2012  ·  13.1.0.0.0 7 Sep 2032 (2 Ajaw 3 Ch'en)  ·  "
           "13.1.3.0.0 23 Aug 2035  ·  13.1.4.0.0 17 Aug 2036  ·  13.1.10.0.0 17 Jul 2042  ·  13.2.0.0.0 25 May 2052 (13 Ajaw 3 Sotz')",
           SMALL, True, INDIGO, anchor='lm')
    footer(c, "Correlation GMT 584283 with the Classic 0-based Haab', as used throughout the Maya canon. Open question: on Landa's Yucatec "
              "year bearers the year would begin on 13 Ix (30 Mar) and the Wayeb' would fall on 25-29 Mar.")
    return save(c, 'calendar')


# ------------------------------------------------------------------ the strip
def strip(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'THE STRIP', sub='1 January 2035 to 31 March 2036, one column a day')
    deferred = []                                 # strip text and signs are drawn after the date lines
    real_text = c.text
    c.text = lambda *a, **k: deferred.append((real_text, a, k))

    def S(*a, **k):
        deferred.append((sign, a, k))

    def HT(x_, y_, t, fill, halo, anchor='mm', bold=False, hw=4):
        deferred.append((lambda: c.halo_text(x_, y_, t, SMALL, bold, fill, halo, anchor, hw), (), {}))
    lx = x + 28                                   # row labels
    sx0, sx1 = x + 300, x + w - 30
    pd = (sx1 - sx0) / NDAYS
    X = lambda d: sx0 + (d - START).days * pd
    rows = {}
    yy = y0 + 18

    def row(name, hgt, label):
        nonlocal yy
        rows[name] = (yy, yy + hgt)
        c.text(lx, yy + hgt / 2, label, SMALL, True, GREY, anchor='lm')
        yy += hgt + 8
        return rows[name]

    # Gregorian months
    a, b = row('greg', 56, 'Months')
    d = START
    i = 0
    while d <= END:
        nxt = D(d.year + (d.month == 12), d.month % 12 + 1, 1)
        x0, x1 = X(d), X(min(nxt, END + dt.timedelta(1)))
        fc = mix(PANEL, INDIGO, 0.08 if i % 2 else 0.18)
        c.rect(x0, a, x1, b, fill=fc)
        lab = d.strftime('%b') + (' 2036' if d == D(2036, 1, 1) else '')
        HT((x0 + x1) / 2, (a + b) / 2, lab, INK, fc, bold=d.month == 1)
        d, i = nxt, i + 1
    # Haab' years
    a, b = row('year', 50, "Haab' year")
    for d0, d1, lab, col in ((START, D(2035, 3, 27), f"year {YEAR_PREV} ends", mix(PANEL, GREY, 0.25)),
                             (D(2035, 3, 28), D(2036, 3, 26), "year 11 Eb'", JADE),
                             (D(2036, 3, 27), END, YEAR_NEXT, mix(PANEL, GREY, 0.25))):
        c.rect(X(d0), a, X(d1) + pd, b, fill=col, outline=PANEL, w=2)
        if X(d1) - X(d0) > 300:
            lxc = X(D(2035, 12, 1)) if col == JADE else (X(d0) + X(d1) + pd) / 2     # clear of the date lines
            HT(lxc, (a + b) / 2, lab, CREAM if col == JADE else INK, col, bold=True)
    c.text(X(D(2036, 3, 22)) - 14, (a + b) / 2, 'to 26 Mar 2036', SMALL, False, CREAM, anchor='rm')
    c.text(X(D(2035, 3, 28)) + 12, (a + b) / 2, 'from 28 Mar 2035', SMALL, False, CREAM, anchor='lm')
    # Haab' months: blocks with their sign and name
    a, b = row('haab', 118, "Haab' months")
    m0 = D(2035, 3, 28) - dt.timedelta(5 + 20 * 18)            # 0 Pop of year 10 Manik' minus nothing: walk months
    blocks = []
    p = D(2034, 3, 28)
    for yr in range(3):
        for mi in range(19):
            ln = 20 if mi < 18 else 5
            q = p + dt.timedelta(ln)
            if q > START and p <= END:
                blocks.append((max(p, START), min(q - dt.timedelta(1), END), mi))
            p = q
    for d0, d1, mi in blocks:
        x0, x1 = X(d0), X(d1) + pd
        wb = mi == 18
        c.rect(x0, a, x1, b, fill=mix(PANEL, RED, 0.18) if wb else PANEL, outline=RED if wb else INDIGO, w=2)
        if x1 - x0 > 120:
            S(c, MONTH_FILE[mi], (x0 + x1) / 2 - 27, a + 6, 54, 54)
            HT((x0 + x1) / 2, a + 90, MONTHS[mi], INK, PANEL)
        elif wb:
            c.text((x0 + x1) / 2, a + 59, 'W', SMALL, True, RED, anchor='mm')
    c.text(X(D(2035, 3, 25)) + 2, b + 2, '', SMALL)
    # rain in year 11 Eb' by Haab' month, against the normal (atlas_factboard.md)
    a, b = row('rain', 112, "Rain, mm")
    rmax = 120.0
    p = D(2035, 3, 28)
    for mi, hrow in enumerate(HAAB_RAIN):
        ln = 20 if mi < 18 else 5
        x0, x1 = X(p), X(p + dt.timedelta(ln - 1)) + pd
        nh, rh = (b - a) * hrow[4] / rmax, (b - a) * hrow[3] / rmax
        c.rect(x0 + 6, b - nh, x1 - 6, b, fill=mix(PANEL, TURQ, 0.28), outline=TURQ, w=2)
        c.rect(x0 + (x1 - x0) * 0.3, b - rh, x1 - (x1 - x0) * 0.3, b, fill=TURQ)
        p += dt.timedelta(ln)
    c.line([(X(D(2035, 3, 28)), b), (sx1, b)], INK, 2, curve=False)
    c.text(X(D(2035, 1, 1)) + 10, a + 26, "2035 rain (solid) against", SMALL, False, INK, anchor='lm')
    c.text(X(D(2035, 1, 1)) + 10, a + 66, "the normal (pale): 507 of 953 mm", SMALL, False, INK, anchor='lm')
    # Long Count tun
    a, b = row('tun', 50, 'Long Count')
    tun_end = D(2035, 8, 23)
    c.rect(sx0, a, X(tun_end), b, fill=mix(PANEL, INDIGO, 0.3), outline=PANEL, w=2)
    c.rect(X(tun_end), a, sx1, b, fill=INDIGO, outline=PANEL, w=2)
    HT((sx0 + X(tun_end)) / 2 + 120, (a + b) / 2, 'tun 13.1.2', INK, mix(PANEL, INDIGO, 0.3), bold=True)
    c.text((X(tun_end) + sx1) / 2, (a + b) / 2, 'tun 13.1.3 (13.1.4.0.0 falls on 17 Aug 2036)', SMALL, True, CREAM, anchor='mm')
    # heat-hours shading across the haab', rain and tun rows
    hx0, hx1 = X(D(2035, 4, 17)), X(D(2035, 9, 23)) + pd
    # seasons
    a, b = row('season', 50, 'Season')
    for (m0_, d0_), (m1_, d1_), lab, col in SEASONS:
        x0, x1 = X(D(2035, m0_, d0_)), X(D(2035, m1_, d1_)) + pd
        c.rect(x0, a, x1, b, fill=col, outline=PANEL, w=2)
        HT((x0 + x1) / 2, (a + b) / 2, lab, INK, col)
    c.rect(hx0, b + 4, hx1, b + 12, fill=MAIZE)
    # League diary (month only in canon)
    a, b = row('diary', 84, 'League diary')
    for (m0_, d0_), (m1_, d1_), lines in DIARY:
        x0, x1 = X(D(2035, m0_, d0_)), X(D(2035, m1_, d1_)) + pd
        c.rect(x0 + 2, a, x1 - 2, b, fill=mix(PANEL, JADE, 0.12), outline=JADE, w=2, r=8)
        for k, t in enumerate(lines):
            HT((x0 + x1) / 2, a + 22 + k * 40, t, INK, mix(PANEL, JADE, 0.12), hw=8)
    c.rect(X(D(2035, 2, 6)), a + 16, X(D(2035, 2, 6)) + 50, a + 26, fill=MAIZE)
    c.text(X(D(2035, 2, 6)) + 64, a + 22, 'heat hours', SMALL, False, INK, anchor='lm')
    c.text(X(D(2035, 2, 6)), a + 62, '(card 4)', SMALL, False, GREY, anchor='lm')
    # pins for the ten cards: date lines first, then the deferred text on top, then the badges
    pa = yy
    xcs = []
    for i, (d0, d1, _, _) in enumerate(CARDS):
        xc = (X(d0) + (X(d1) + pd if d1 else X(d0) + pd)) / 2
        xcs.append(xc)
        if d1:
            c.rect(X(d0), rows['greg'][0], X(d1) + pd, rows['season'][1], fill=None, outline=RED, w=3)
            c.line([(xc, rows['season'][1]), (xc, rows['diary'][1])], mix(PANEL, RED, 0.7), 3, curve=False)
        else:
            c.line([(xc, rows['greg'][0]), (xc, rows['diary'][1])], mix(PANEL, RED, 0.7), 3, curve=False)
    del c.text
    for fn, a_, k_ in deferred:
        fn(*a_, **k_)
    bxs = []
    for xc in xcs:                                # spread the badges at least 62 px apart, keeping order
        bxs.append(max(xc, bxs[-1] + 62) if bxs else xc)
    shift = max(0, bxs[-1] - (sx1 - 26))
    bxs = [b_ - shift for b_ in bxs]
    for i, (xc, bx) in enumerate(zip(xcs, bxs)):
        c.line([(xc, rows['diary'][1]), (bx, pa + 10)], RED, 3, curve=False)
        c.circle(bx, pa + 34, 26, fill=RED, outline=INK, w=2)
        c.text(bx, pa + 34, str(i + 1), 30, True, CREAM, anchor='mm')
    hx0, hx1 = X(D(2035, 4, 17)), X(D(2035, 9, 23)) + pd
    # heat-hours label
    c.text(lx, pa + 34, 'Card dates', SMALL, True, GREY, anchor='lm')
    assert pa + 60 < y + h, (pa, y + h)
    return hx0, hx1


# ------------------------------------------------------------------ the ten cards
def cards(c, x, y, w, h):
    cols, rws = 5, 2
    gap = 20
    cw = (w - gap * (cols - 1)) / cols
    ch = (h - gap) / rws
    for i, (d0, d1, title, line) in enumerate(CARDS):
        r, k = divmod(i, cols)
        cx, cy = x + k * (cw + gap), y + r * (ch + gap)
        c.rect(cx, cy, cx + cw, cy + ch, fill=PANEL, outline=INK, w=3, r=14)
        c.circle(cx + 46, cy + 46, 26, fill=RED, outline=INK, w=2)
        c.text(cx + 46, cy + 46, str(i + 1), 30, True, CREAM, anchor='mm')
        c.text(cx + 88, cy + 46, title, 40, True, INDIGO, anchor='lm')
        assert c.tw(title, 40, True) < cw - 110, title
        greg = d0.strftime('%-d %b %Y') if not d1 else f"{d0.day}-{d1.strftime('%-d %b %Y')}"
        c.text(cx + 28, cy + 104, greg, 38, True, INK)
        lc0 = count(d0)[0]
        lc1 = count(d1)[0] if d1 else None
        lc = lc0 if not d1 else (f"{lc0} to .{lc1.split('.')[-1]}" if lc1.split('.')[:-1] == lc0.split('.')[:-1] else f"{lc0} to {lc1}")
        c.text(cx + cw - 28, cy + 108, lc, SMALL, False, GREY, anchor='ra')
        # day sign and month sign with coefficients
        gy = cy + 158
        for j, dd in enumerate([d0] + ([d1] if d1 else [])):
            n, di = count(dd)[1]
            hn, hm = count(dd)[2]
            gx = cx + 28 + j * (cw / 2)
            sign(c, DAY_FILE[di], gx, gy, 82, 82)
            sign(c, MONTH_FILE[hm], gx + 94, gy + 4, 72, 72)
            c.text(gx, gy + 98, f'{n} {DAYS[di]}', BODY, True, RED)
            c.text(gx, gy + 140, f'{hn} {MONTHS[hm]}', BODY, True, INDIGO)
            if d1 and j == 0:
                c.text(gx + 186, gy + 40, 'to', SMALL, False, GREY, anchor='lm')
        c.line([(cx + 28, cy + 346), (cx + cw - 28, cy + 346)], GRID, 2, curve=False)
        ty = cy + 362
        lines = wrap(c, line, BODY, cw - 56)
        for k, t in enumerate(lines):
            c.text(cx + 28, ty + k * 44, t, BODY, False, INK)
        assert ty + len(lines) * 44 < cy + ch - 6, (title, len(lines))


if __name__ == '__main__':
    build()
