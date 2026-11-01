"""Family plate (section: family), Maya League: kinship, names and the life course. Code-drawn, 3840x2160.

Panel 1: one household of Caucel over three generations, coloured by ch'ib'al (father's line), with the naal (mother's
line) in every name, the household that shares one water ration, and the urn in the altar niche.
Panel 2: how a name is built (prefix, personal name, Na + mother's line, father's line; calendar name; nickname).
Panel 3: foreign and mixed families, and kin words.
Panel 4: the life course as ten stations with the tzolk'in day of each example (dates computed here on GMT 584283
with calendar_maya.count, as the canon states it).
Data: docs/canon/maya.md "Family and the life course (1 Nov 2026)"; rulings reviews/family_rulings_maya.md.
All personal names are invented (consultant check). Run: python scripts/script_boards/family_maya.py
"""
import datetime as dt
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from plates_maya_common import (Canvas, mix, TURQ, RED, INDIGO, CREAM, MAIZE, JADE, INK, GREY, PANEL, GRID,  # noqa
                                sign, title_band, panel, footer, save, para, wrap, arrow, BODY, SMALL)
from calendar_maya import count, tz_s, hb_s, DAY_FILE  # noqa: E402

D = dt.date
TAGS = {'A': (INDIGO, CREAM), 'AD': (MAIZE, INK), 'I': (RED, CREAM)}

# ------------------------------------------------------------------ dates, checked
BIRTH = D(2035, 5, 16)
HETZMEK = D(2035, 8, 16)                      # three months: a girl
RETURN1 = BIRTH + dt.timedelta(260)
CAPUTZIHIL = D(2035, 2, 6)                    # Ix Sak, 12
WEDDING = D(2020, 11, 20)                     # Aj Chan and Ix Ts'unun
DEATH = D(2019, 10, 8)                        # Aj Tuz
WINAL = DEATH + dt.timedelta(20)
TZOLKIN = DEATH + dt.timedelta(260)
HP = [D(2035, 11, 3), D(2035, 11, 4), D(2035, 11, 5)]
assert (tz_s(BIRTH), hb_s(BIRTH)) == ('8 Imix', '9 Sip')
assert tz_s(HETZMEK) == "9 B'en" and tz_s(RETURN1) == '8 Imix' and RETURN1 == D(2036, 1, 31)
assert tz_s(CAPUTZIHIL) == "13 Ik'" and tz_s(WEDDING) == '9 Chuwen'
assert tz_s(DEATH) == "3 Ik'" and tz_s(WINAL) == "10 Ik'" and tz_s(TZOLKIN) == "3 Ik'" and TZOLKIN == D(2020, 6, 24)
assert [tz_s(d) for d in HP] == ["10 Eb'", "11 B'en", '12 Ix'] and [hb_s(d) for d in HP] == ['0 Keh', '1 Keh', '2 Keh']


def day_file(d):
    return DAY_FILE[count(d)[1][1]]


def gdate(d):
    return d.strftime('%-d %b %Y')


# ------------------------------------------------------------------ the household (all names invented)
LINE = {'Pat': INDIGO, 'Uc': TURQ, 'Kú': MAIZE, 'Tun': JADE, 'Chi': GREY, 'Canul': GREY, "Ek'": GREY, 'May': GREY}
# key: (personal name with prefix, naal, ch'ib'al, note, in household, dead)
P = {
    'tuz': ("Aj Tuz", 'Chi', 'Pat', '1958-2019', False, True),
    'nik': ("Ix Nikte'", 'Canul', 'Uc', '71, codex keeper', True, False),
    'bal': ("Aj B'alam", "Ek'", 'Kú', '69, Kanasín', False, False),
    'kay': ("Ix K'ayab'", 'May', 'Tun', '66, Kanasín', False, False),
    'cha': ("Aj Chan", 'Uc', 'Pat', '44, hydrologist', True, False),
    'tsu': ("Ix Ts'unun", 'Tun', 'Kú', '41, teacher', True, False),
    'sak': ("Ix Sak", 'Kú', 'Pat', '12', True, False),
    'muy': ("Ix Muyal", 'Kú', 'Pat', 'baby, 8 Imix', True, False),
}
# the naal of each child is the mother's ch'ib'al; the ch'ib'al is the father's
assert P['cha'][1] == P['nik'][2] and P['cha'][2] == P['tuz'][2]
assert P['tsu'][1] == P['kay'][2] and P['tsu'][2] == P['bal'][2]
for k in ('sak', 'muy'):
    assert P[k][1] == P['tsu'][2] and P[k][2] == P['cha'][2]
HOUSEHOLD = [k for k, v in P.items() if v[4]]
assert len(HOUSEHOLD) == 5 and 5 * 50 == 250


def tagpill(c, x, y, tag):
    bg, fg = TAGS[tag]
    w = 70
    c.rect(x, y - 19, x + w, y + 19, fill=bg, outline=INK, w=2, r=19)
    c.text(x + w / 2, y, tag, 26, True, fg, anchor='mm')
    return w


def jar(c, x, y, s, col=INDIGO):
    """Small water jar (the household ration)."""
    c.rect(x + s * 0.32, y, x + s * 0.68, y + s * 0.16, fill=col, r=s * 0.04)
    c.poly([(x + s * 0.34, y + s * 0.14), (x + s * 0.66, y + s * 0.14), (x + s * 0.92, y + s * 0.5),
            (x + s * 0.8, y + s), (x + s * 0.2, y + s), (x + s * 0.08, y + s * 0.5)], fill=col)


def urn(c, x, y, s):
    """Lidded red-slip urn with a jade bead."""
    c.rect(x + s * 0.18, y, x + s * 0.82, y + s * 0.14, fill=INK, r=s * 0.05)
    c.rect(x + s * 0.42, y - s * 0.1, x + s * 0.58, y + s * 0.02, fill=INK, r=s * 0.04)
    c.poly([(x + s * 0.16, y + s * 0.16), (x + s * 0.84, y + s * 0.16), (x + s * 0.94, y + s * 0.5),
            (x + s * 0.76, y + s), (x + s * 0.24, y + s), (x + s * 0.06, y + s * 0.5)], fill=RED)
    c.circle(x + s * 0.5, y + s * 0.55, s * 0.1, fill=JADE, outline=INK, w=2)


BW, BH = 316, 178


def person(c, x, y, key):
    name, naal, chib, note, home, dead = P[key]
    c.rect(x, y, x + BW, y + BH, fill=mix(PANEL, GREY, 0.08) if dead else CREAM, outline=INK, w=3, r=12)
    c.rect(x, y, x + 20, y + BH, fill=LINE[chib], r=8)
    c.rect(x + 10, y, x + 20, y + BH, fill=LINE[chib])
    c.text(x + 38, y + 40, name, 40, True, INK, anchor='lm')
    # line 2: Na <naal> <ch'ib'al>, coloured
    xx = x + 38
    c.text(xx, y + 92, 'Na', 36, False, GREY, anchor='lm')
    xx += c.tw('Na ', 36)
    nc = LINE[naal] if LINE[naal] != GREY else GREY
    c.text(xx, y + 92, naal, 36, True, mix(nc, INK, 0.25), anchor='lm')
    xx += c.tw(naal + ' ', 36, True)
    c.rect(xx - 6, y + 70, xx + c.tw(chib, 36, True) + 8, y + 114, fill=LINE[chib], r=8)
    c.text(xx + 1, y + 92, chib, 36, True, CREAM if LINE[chib] in (INDIGO, JADE, GREY) else INK, anchor='lm')
    assert xx + c.tw(chib, 36, True) + 8 < x + BW - 8, key
    assert c.tw(name, 40, True) < BW - 38 - 62, key
    c.text(x + 38, y + 144, note, 30, False, GREY, anchor='lm')
    assert c.tw(note, 30) < BW - 50, note
    if home:
        jar(c, x + BW - 52, y + 18, 38)
    if dead:
        urn(c, x + BW - 54, y + 22, 38)
    return (x + BW / 2, y, y + BH)


def household_panel(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'ONE HOUSEHOLD, TWO LINES', sub='the Pat of Caucel, 2035')
    gx = [x + 36, x + 36 + BW + 46, x + w - 36 - 2 * BW - 46, x + w - 36 - BW]
    assert gx[1] + BW + 40 < gx[2], gx
    r1 = y0 + 24
    r2 = r1 + BH + 80
    r3 = r2 + BH + 70
    c.text(x + 40, r1 - 12, '', SMALL)
    a = person(c, gx[0], r1, 'tuz')
    b = person(c, gx[1], r1, 'nik')
    cc = person(c, gx[2], r1, 'bal')
    d = person(c, gx[3], r1, 'kay')
    mid = (x + x + w) / 2
    e = person(c, mid - BW - 30, r2, 'cha')
    f = person(c, mid + 30, r2, 'tsu')
    g = person(c, mid - BW - 30, r3, 'sak')
    k = person(c, mid + 30, r3, 'muy')

    def marry(p, q, yy):
        c.line([(p, yy - 7), (q, yy - 7)], INK, 4, curve=False)
        c.line([(p, yy + 7), (q, yy + 7)], INK, 4, curve=False)

    def desc(x0, y_top, x1, y_bot, col):
        ym = (y_top + y_bot) / 2
        c.line([(x0, y_top), (x0, ym), (x1, ym), (x1, y_bot)], col, 6, curve=False)

    # spouses
    marry(gx[0] + BW, gx[1], r1 + BH / 2)
    marry(gx[2] + BW, gx[3], r1 + BH / 2)
    marry(mid - 30, mid + 30, r2 + BH / 2)
    # descent: from the middle of each marriage bar
    m1 = (gx[0] + BW + gx[1]) / 2
    m2 = (gx[2] + BW + gx[3]) / 2
    desc(m1, r1 + BH / 2 + 8, e[0], r2, INDIGO)
    desc(m2, r1 + BH / 2 + 8, f[0], r2, MAIZE)
    c.line([(mid, r2 + BH / 2 + 8), (mid, r3 - 50)], INDIGO, 6, curve=False)
    c.line([(g[0], r3 - 50), (k[0], r3 - 50)], INDIGO, 6, curve=False)
    for p in (g, k):
        c.line([(p[0], r3 - 50), (p[0], r3)], INDIGO, 6, curve=False)
    # labels on the descent lines
    c.text(m1 - 16, r1 + BH + 26, 'surname from the father', 30, False, INDIGO, anchor='rm')
    c.text(m2 + 16, r1 + BH + 26, "mother's line: the naal", 30, False, mix(MAIZE, INK, 0.3), anchor='lm')
    assert m1 - 16 - c.tw('surname from the father', 30) > x + 10 and m2 + 16 + c.tw("mother's line: the naal", 30) < x + w - 10
    # legend under the tree
    ly = r3 + BH + 30
    jar(c, x + 44, ly + 4, 36)
    c.text(x + 104, ly + 24, 'One household, one pooled water ration: 5 people, 250 l a day.', SMALL, False, INK, anchor='lm')
    urn(c, x + 44, ly + 58, 36)
    c.text(x + 104, ly + 76, "Aj Tuz's urn rests in the niche under the home altar.", SMALL, False, INK, anchor='lm')
    c.rect(x + 40, ly + 112, x + 84, ly + 144, fill=INDIGO, r=6)
    c.text(x + 104, ly + 128, "Colour = ch'ib'al, the father's line; Na + name = naal, the mother's line.", SMALL,
           False, INK, anchor='lm')
    yy = ly + 150
    assert yy < y + h - 14, yy


def name_panel(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'HOW A NAME IS BUILT')
    tiles = [('Ix', mix(PANEL, GREY, 0.2), INK, 'prefix'), ('Muyal', CREAM, INK, 'personal name'),
             ('Na Kú', MAIZE, INK, 'naal'), ('Pat', INDIGO, CREAM, "ch'ib'al")]
    gap = 22
    tw_ = [c.tw(t, 72, True) + 70 for t, *_ in tiles]
    tot = sum(tw_) + gap * 3
    xx = x + (w - tot) / 2
    ty = y0 + 50
    for (t, bg, fg, lab), tw in zip(tiles, tw_):
        c.rect(xx, ty, xx + tw, ty + 130, fill=bg, outline=INK, w=3, r=14)
        c.text(xx + tw / 2, ty + 66, t, 72, True, fg, anchor='mm')
        c.text(xx + tw / 2, ty + 172, lab, SMALL, True, GREY, anchor='mm')
        assert c.tw(lab, SMALL, True) < tw + gap, lab
        xx += tw + gap
    rows = [
        ('A', 'Ix', 'a woman, Aj a man; either may be dropped (since the 1990s).'),
        ('I', 'Muyal', '"cloud": the parents choose it; rain names doubled in the drought.'),
        ('A', 'Na Kú', "the naal: Na + the mother's ch'ib'al (Landa: Na Chan Chel)."),
        ('A', 'Pat', "the ch'ib'al: the father's line; always the last word."),
    ]
    yy = ty + 236
    for tag, head, text in rows:
        tagpill(c, x + 32, yy + 22, tag)
        c.text(x + 120, yy + 22, head, BODY, True, INK, anchor='lm')
        hw = c.tw(head + '  ', BODY, True)
        lines = wrap(c, text, SMALL, w - 160 - hw)
        for i, ln in enumerate(lines):
            c.text(x + 120 + hw if i == 0 else x + 120, yy + 22 + i * 44, ln, SMALL, False, INK, anchor='lm')
        yy += len(lines) * 44 + 18
    # calendar name
    yy += 6
    c.line([(x + 30, yy), (x + w - 30, yy)], GRID, 2, curve=False)
    yy += 22
    sign(c, day_file(BIRTH), x + 34, yy, 110, 110)
    c.text(x + 170, yy + 26, 'Calendar name: 8 Imix', BODY, True, RED, anchor='lm')
    yy2 = para(c, x + 170, yy + 52, "her birth day in the 260-day count, read by a day-keeper; Imix is east, so her "
               "first wristband is red.", SMALL, w - 280)
    c.rect(x + w - 92, yy + 6, x + w - 40, yy + 100, fill=RED, outline=INK, w=2, r=10)
    tagpill(c, x + 170 + c.tw('Calendar name: 8 Imix', BODY, True) + 22, yy + 26, 'AD')
    yy = max(yy2, yy + 120) + 14
    yy = para(c, x + 34, yy, 'Plus a nickname (coco k\'aaba\') that everyone uses. Short forms: Ix Muyal Kú Pat, '
              'or Muyal Pat. Nobody changes name at marriage.', SMALL, w - 68)
    assert yy < y + h - 14, yy


def mixed_panel(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'WHEN A PARENT IS FOREIGN')
    yy = y0 + 30
    yy = para(c, x + 30, yy, "The structure stays; the surnames travel. A foreign father's surname becomes a new "
              "League ch'ib'al, a foreign mother's the naal.", SMALL, w - 60)
    # mirror example
    yy += 18
    c.rect(x + 24, yy, x + w - 24, yy + 214, fill=mix(PANEL, RED, 0.05), outline=RED, w=3, r=12)
    c.text(x + 48, yy + 32, 'League register', SMALL, True, GREY, anchor='lm')
    c.text(x + 48, yy + 76, 'Aj Kan Mateo Na Chi Ramírez', 40, True, INK, anchor='lm')
    c.text(x + 48, yy + 128, "Mexico's register", SMALL, True, GREY, anchor='lm')
    c.text(x + 48, yy + 172, 'Mateo Kan Ramírez Chi', 40, True, INK, anchor='lm')
    assert c.tw('Aj Kan Mateo Na Chi Ramírez', 40, True) < w - 96
    c.text(x + w - 48, yy + 128, 'mirror order', SMALL, False, RED, anchor='rm')
    yy += 234
    for tag, t in (('I', "The Lau of Chuburná: a Cantonese line, a League ch'ib'al since the 1880s."),
                   ('I', 'Jamaican mother, Uc father: Aj Tun Na Campbell Uc.'),
                   ('I', "Raised by the mother alone: the child may take her ch'ib'al (since 1974).")):
        tagpill(c, x + 30, yy + 22, tag)
        yy = para(c, x + 118, yy, t, SMALL, w - 148) + 8
    c.line([(x + 30, yy), (x + w - 30, yy)], GRID, 2, curve=False)
    yy += 14
    c.text(x + 30, yy + 20, 'KIN WORDS (Yucatec)', 38, True, INDIGO, anchor='lm')
    tagpill(c, x + 30 + c.tw('KIN WORDS (Yucatec)  ', 38, True), yy + 20, 'A')
    yy += 52
    kin = [("na'", 'mother'), ('taata', 'father'), ('chiich', 'grandmother'), ('nool', 'grandfather'),
           ("suku'un", 'elder brother'), ('kiik', 'elder sister'), ("íits'in", 'younger sibling'),
           ('nojoch', '"great": for elders')]
    colw = (w - 60) / 2
    for i, (a, b) in enumerate(kin):
        cx = x + 30 + (i % 2) * colw
        cy = yy + (i // 2) * 46
        c.text(cx, cy + 20, a, SMALL, True, INK, anchor='lm')
        c.text(cx + 150, cy + 20, b, SMALL, False, GREY, anchor='lm')
        assert c.tw(a, SMALL, True) < 140 and c.tw(b, SMALL) + 150 < colw - 4, b
    yy += 4 * 46
    assert yy < y + h - 14, yy


STATIONS = [
    ('0', 'Birth', BIRTH, 'Ix Muyal', 'Hammock birth, two midwives; own water purse of 50 l.', 'A'),
    ('3-4 mo', 'Hetzmek', HETZMEK, 'Ix Muyal', "Astride the sponsor's hip round nine objects; first wristband.", 'A'),
    ('260 days', 'First return', RETURN1, 'Ix Muyal', 'Her birth day comes round: a small family feast.', 'AD'),
    ('6-14', 'Scribe school', None, 'huun', "06:30 to 12:00: ts'íib, bar-and-dot, the calendar, the meter.", 'I'),
    ('about 12', 'Caputzihil', CAPUTZIHIL, 'Ix Sak', 'Four elders, a white cord, rainwater on the brow.', 'A'),
    ('18', 'Majority', None, 'tun', 'Vote, contracts, marriage; then 360 days of tun-service.', 'I'),
    ('about 28', 'Marriage', WEDDING, "Aj Chan, Ix Ts'unun", 'A go-between, one new mat, a service tun.', 'AD'),
    ('60', 'Elder share', None, 'ha', "A pension; 10 l more on heat days after 70.", 'I'),
    ('death', 'Cremation', DEATH, 'Aj Tuz', 'Within the day; the urn to the altar niche.', 'AD'),
    ('+260 days', 'Ancestor', TZOLKIN, 'Aj Tuz', 'White for 20 days, a white thread until 3 Ik\' returns.', 'I'),
]


def life_panel(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'THE LIFE COURSE', sub="stations, not to scale; tzolk'in day of each example from the "
               "Pat household")
    n = len(STATIONS)
    gap = 18
    cw = (w - 48 - gap * (n - 1)) / n
    spine = y0 + 56
    c.line([(x + 40, spine), (x + w - 70, spine)], INDIGO, 10, curve=False)
    arrow(c, (x + w - 80, spine), (x + w - 30, spine), INDIGO, 10, 34)
    bottom = y + h - 134
    for i, (age, title, d, who, text, tag) in enumerate(STATIONS):
        cx = x + 24 + i * (cw + gap)
        mx = cx + cw / 2
        # age pill on the spine
        aw = c.tw(age, 32, True) + 36
        c.rect(mx - aw / 2, spine - 24, mx + aw / 2, spine + 24, fill=RED if i in (8, 9) else INDIGO, outline=INK, w=2, r=24)
        c.text(mx, spine, age, 32, True, CREAM, anchor='mm')
        top = spine + 44
        c.rect(cx, top, cx + cw, bottom, fill=CREAM, outline=INK, w=2, r=12)
        gy = top + 18
        if d is not None:
            sign(c, day_file(d), mx - 42, gy, 84, 84)
            c.text(mx, gy + 108, tz_s(d), BODY, True, RED, anchor='mm')
            c.text(mx, gy + 148, gdate(d), 30, False, GREY, anchor='mm')
        else:
            sign(c, who, mx - 42, gy, 84, 84, INDIGO)
            c.text(mx, gy + 108, 'every child' if i == 3 else ('everyone' if i == 5 else 'every resident'), BODY, True,
                   INDIGO, anchor='mm')
            c.text(mx, gy + 170, '', 30)
        ty = gy + 180
        c.text(cx + 20, ty + 20, title, 36, True, INK, anchor='lm')
        assert c.tw(title, 36, True) < cw - 116, title
        tagpill(c, cx + cw - 88, ty + 20, tag)
        ty += 50
        if d is not None:
            c.text(cx + 20, ty + 14, who, 30, True, mix(INDIGO, GREY, 0.3), anchor='lm')
            assert c.tw(who, 30, True) < cw - 30, who
            ty += 36
        ty = para(c, cx + 20, ty, text, SMALL, cw - 40, lh=1.24)
        assert ty < bottom - 6, (title, ty)
    # Hanal Pixán band
    by = bottom + 20
    c.rect(x + 24, by, x + w - 24, y + h - 20, fill=mix(PANEL, JADE, 0.1), outline=JADE, w=3, r=12)
    c.text(x + 52, (by + y + h - 20) / 2, 'EVERY YEAR: HANAL PIXÁN', 40, True, JADE, anchor='lm')
    tagpill(c, x + 52 + c.tw('EVERY YEAR: HANAL PIXÁN  ', 40, True), (by + y + h - 20) / 2, 'AD')
    hx = x + 760
    labs = ["children's souls", "adults' souls", 'souls with no kin']
    for j, d in enumerate(HP):
        sx = hx + j * 520
        sign(c, day_file(d), sx + 8, by + 12, 70, 70)
        c.text(sx + 100, by + 36, f'{tz_s(d)}, {hb_s(d)}', BODY, True, RED, anchor='lm')
        c.text(sx + 100, by + 78, f'{d.day} Nov 2035: {labs[j]}', 30, False, INK, anchor='lm')
        assert c.tw(f'{d.day} Nov 2035: {labs[j]}', 30) < 410
    tw_hp = x + w - 50 - (hx + 1580)
    nl = len(wrap(c, 'After the new maize, late in 2035. Each soul first gets a gourd of ration water.', 30, tw_hp))
    yb = para(c, hx + 1580, (by + y + h - 20) / 2 - nl * 36 / 2 - 4, 'After the new maize, late in 2035. Each soul first gets a gourd of ration water.',
              30, x + w - 50 - (hx + 1580), lh=1.2)
    assert yb < y + h - 22, yb


def build():
    c = Canvas(CREAM, 'arial')
    title_band(c, 'naah', 'KINSHIP, NAMES AND THE LIFE COURSE',
               "Maya League, 2035: one household's two lines, how a name is built, and a life from the hammock "
               "to the urn niche")
    kx, ky = 3120, 62
    for i, (tag, lab) in enumerate((('A', 'attested'), ('AD', 'adapted'), ('I', 'invented'))):
        tagpill(c, kx, ky + i * 46, tag)
        c.text(kx + 86, ky + i * 46, lab, 30, False, INK, anchor='lm')
    top, mid_b = 226, 1236
    household_panel(c, 40, top, 1500, mid_b - top)
    name_panel(c, 1570, top, 1210, mid_b - top)
    mixed_panel(c, 2810, top, 990, mid_b - top)
    life_panel(c, 40, mid_b + 26, 3760, 2050 - mid_b - 26)
    footer(c, "Source: docs/canon/maya.md, Family and the life course (1 Nov 2026). Names invented, for consultant check. "
              "Dates on GMT 584283, Classic 0-based Haab'.")
    return save(c, 'family')


if __name__ == '__main__':
    build()
