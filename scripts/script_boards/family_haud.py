"""Family plate (section: family), Longhouse Confederacy: clans, households and the life course. Code-drawn, 3840x2160.

Panel 1: one clan house (one floor = one mother's line) over three generations, coloured by clan: husbands married in from
other clans, a son who married out, an adopted Quebec-born husband. Roles only, no personal names.
Panel 2: how adoption joins a family (the adoption and its naming are never shown), and citizenship through the mother.
Panel 3: names (held by the clan; no surnames; the line name for the coast) and kin words (English glosses only).
Panel 4: the public life course as ten stations.
Data: docs/canon/haudenosaunee.md "Family and the life course (1 Nov 2026)"; rulings reviews/family_rulings_haud.md.
No Haudenosaunee-language word is used or guessed. Never drawn: naming, youth observances, the condolence, funeral rites,
the tenth-day feast, masks, strings, belts.
Run: python scripts/script_boards/family_haud.py  ->  renders/current/haudenosaunee/family.jpg
"""
import haudenosaunee as HD
from plate_haud_common import (new_canvas, header, footer, panel, para, wrap, save, sign, bead_num, mix, K,
                               PAL, PURPLE, WHITE, TAN, OXBLOOD, NAVY, BLUE, YELLOW, RED, INK, GREY, PANEL, GRID, BODY,
                               SMALL)

CLAN = {'Turtle': PURPLE, 'Wolf': BLUE, 'Bear': OXBLOOD, 'Snipe': TAN}
TAGS = {'A': (NAVY, WHITE), 'AD': (YELLOW, INK), 'I': (RED, WHITE), 'C': (GREY, WHITE)}
HOUSE = mix(PANEL, TAN, 0.12)
R = 38                                                    # person symbol radius


def tag(c, x, y, t, h=40):
    """Tag pill with its left edge at x, vertical centre y. Returns the width."""
    bg, fg = TAGS[t]
    w = c.tw(t, 28, True) + 30
    c.rect(x, y - h / 2, x + w, y + h / 2, fill=bg, r=h / 2)
    c.text(x + w / 2, y + 1, t, 28, True, fg, anchor='mm')
    return w


def person(c, x, y, sex, clan, adopted=False, faded=False, r=R):
    col = CLAN[clan]
    if faded:
        col = mix(col, PANEL, 0.25)
    if adopted:
        c.circle(x, y, r + 13, fill=None, outline=YELLOW, w=8)
    if sex == 'f':
        c.circle(x, y, r, fill=col, outline=INK, w=3)
    else:
        c.poly([(x, y - r * 1.05), (x + r * 1.05, y + r * 0.8), (x - r * 1.05, y + r * 0.8)], fill=col, outline=INK, w=3)


def couple(c, x0, x1, y):
    for dy in (-7, 7):
        c.line([(x0 + R + 6, y + dy), (x1 - R - 6, y + dy)], INK, 4, curve=False)


def label(c, x, y, lines, size=SMALL, fill=INK, bold=False):
    for i, ln in enumerate(lines):
        c.text(x, y + i * size * 1.18, ln, size, bold, fill, anchor='ma')


def plaque(c, key, x, y, s):
    pen = HD.Pen(c.im, K)
    HD.clan_plaque(pen, key, x, y, s)


def arrow(c, pts, col, w=7, head=24):
    import math
    c.line(pts, col, w, curve=False)
    (x0, y0), (x1, y1) = pts[-2], pts[-1]
    a = math.atan2(y1 - y0, x1 - x0)
    p = lambda d, s: (x1 - math.cos(a) * d + math.cos(a + math.pi / 2) * s, y1 - math.sin(a) * d + math.sin(a + math.pi / 2) * s)
    c.poly([(x1 + math.cos(a) * head * 0.3, y1 + math.sin(a) * head * 0.3), p(head, head * 0.6), p(head, -head * 0.6)], fill=col)


# ------------------------------------------------------------------ panel 1: one clan house
def house_panel(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'ONE CLAN HOUSE, ONE MOTHER\'S LINE', PAL, sub='roles only')
    g1, g2, g3 = y0 + 186, y0 + 372, y0 + 528
    bx0, by0, bx1, by1 = x + 30, y0 + 30, x + 1080, y0 + 650
    c.rect(bx0, by0, bx1, by1, fill=HOUSE, outline=PURPLE, w=5, r=26)
    plaque(c, 'turtle', bx0 + 22, by0 + 22, 92)
    c.text(bx0 + 130, by0 + 50, 'THE TURTLE HOUSE', 38, True, PURPLE, anchor='lm')
    c.text(bx0 + 130, by0 + 92, 'one floor: about 58 people', SMALL, False, GREY, anchor='lm')
    ox0, oy0, ox1, oy1 = x + 1110, y0 + 290, x + w - 30, y0 + 650     # the son's wife's house
    c.rect(ox0, oy0, ox1, oy1, fill=mix(PANEL, BLUE, 0.08), outline=BLUE, w=4, r=22)
    c.text((ox0 + ox1) / 2, oy1 - 34, 'HIS WIFE\'S HOUSE', SMALL, True, BLUE, anchor='mm')
    # generation 1
    gm, gf = x + 600, x + 780
    person(c, gm, g1, 'f', 'Turtle')
    person(c, gf, g1, 'm', 'Bear')
    couple(c, gm, gf, g1)
    c.text(gm - 56, g1, 'clan mother', SMALL, True, INK, anchor='rm')
    c.text(gf + 56, g1, 'married in', SMALL, False, INK, anchor='lm')
    d1, h1, d2, h2, son, swife = x + 150, x + 360, x + 600, x + 810, x + 1220, x + 1420
    dbar = g1 + 92
    mid = (gm + gf) / 2
    c.line([(mid, g1 + 7), (mid, dbar)], INK, 4, curve=False)
    c.line([(d1, dbar), (son, dbar)], INK, 4, curve=False)
    for px in (d1, d2):
        c.line([(px, dbar), (px, g2 - R)], INK, 4, curve=False)
    c.line([(son, dbar), (son, g2 - R - 4)], INK, 4, curve=False)
    # generation 2
    person(c, d1, g2, 'f', 'Turtle')
    person(c, h1, g2, 'm', 'Wolf')
    couple(c, d1, h1, g2)
    person(c, d2, g2, 'f', 'Turtle')
    person(c, h2, g2, 'm', 'Snipe', adopted=True)
    couple(c, d2, h2, g2)
    person(c, son, g2, 'm', 'Turtle')
    person(c, swife, g2, 'f', 'Wolf')
    couple(c, son, swife, g2)
    for px, txt in ((d1, 'daughter'), (h1, 'married in'), (d2, 'daughter'), (son, 'son'), (swife, 'wife')):
        label(c, px, g2 + 50, [txt])
    label(c, h2, g2 + 58, ['adopted'], fill=mix(YELLOW, INK, 0.35), bold=True)
    # generation 3: children follow the mother
    for (mx, fx) in ((d1, h1), (d2, h2), (son, swife)):
        cx = (mx + fx) / 2
        clan = 'Wolf' if mx == son else 'Turtle'
        c.line([(cx, g2 + 7), (cx, g3 - 62)], INK, 4, curve=False)
        c.line([(cx - 52, g3 - 62), (cx + 52, g3 - 62)], INK, 4, curve=False)
        for sx, side in (('f', -1), ('m', 1)):
            kx = cx + side * 52
            c.line([(kx, g3 - 62), (kx, g3 - 28)], INK, 4, curve=False)
            person(c, kx, g3, sx, clan, r=26)
    # legend
    ly = y0 + 676
    lx = x + 30
    for i, (key, name) in enumerate((('turtle', 'Turtle'), ('wolf', 'Wolf'), ('bear', 'Bear'), ('snipe', 'Snipe'))):
        px = lx + i * 370
        plaque(c, key, px, ly, 72)
        c.rect(px + 88, ly + 18, px + 124, ly + 54, fill=CLAN[name], outline=INK, w=2, r=6)
        c.text(px + 138, ly + 36, name, BODY, True, INK, anchor='lm')
    yy = ly + 100
    for t, s in (('A', 'Circle = woman, triangle = man, colour = clan. Children take their mother\'s clan; '
                      'a man keeps his mother\'s clan all his life.'),
                 ('A', 'Husbands marry in from other clans. A son marries out to his wife\'s house and stays a Turtle; '
                       'his children are Wolf, like their mother.'),
                 ('C', 'Gold ring: a Québec-born husband, adopted into the Snipe clan, never his wife\'s.')):
        tag(c, lx, yy + 22, t)
        yy = para(c, lx + 80, yy, s, BODY, w - 140) + 6
    return yy


# ------------------------------------------------------------------ panel 2: adoption
def adoption_panel(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'HOW ADOPTION JOINS A FAMILY', PAL)
    steps = [
        ('A', 'At the door', 'Marriage, study or work: a Québec-born husband.'),
        ('A', 'A clan mother adopts', 'Into a clan other than his wife\'s: here Snipe.'),
        ('A', 'A name from that clan', 'At Midwinter or Green Corn; never shown.'),
        ('C', 'What is seen', 'The hearth-hall welcome, a clan-beaded pouch.'),
        ('I', 'After', 'He lives in his wife\'s house; the children are Turtle.'),
    ]
    yy = y0 + 26
    for i, (t, lead, txt) in enumerate(steps):
        c.circle(x + 58, yy + 26, 28, fill=NAVY, outline=WHITE, w=4)
        c.text(x + 58, yy + 27, str(i + 1), 34, True, WHITE, anchor='mm')
        c.text(x + 104, yy + 4, lead, 38, True, INK)
        tag(c, x + 116 + c.tw(lead, 38, True), yy + 26, t)
        yy = para(c, x + 104, yy + 52, txt, BODY, w - 136) + 10
    # citizenship
    c.line([(x + 28, yy), (x + w - 28, yy)], GRID, 2, curve=False)
    yy += 20
    head = 'CITIZENSHIP: ONLY THROUGH THE MOTHER'
    c.text(x + 28, yy, head, 34, True, PURPLE)
    tag(c, x + 40 + c.tw(head, 34, True), yy + 18, 'C')
    yy += 72
    rows = [('f', 'm', 'Citizen mother: the child is a citizen at birth.'),
            ('m', 'f', 'Citizen father, foreign mother: a citizen once she, or the child, is adopted.')]
    for (s1, s2, res) in rows:
        ax, bx = x + 64, x + 170
        for sx, kind, px in ((s1, 'cit', ax), (s2, 'for', bx)):
            col = PURPLE if kind == 'cit' else (196, 190, 180)
            if sx == 'f':
                c.circle(px, yy + 30, 28, fill=col, outline=INK, w=3)
            else:
                c.poly([(px, yy), (px + 30, yy + 52), (px - 30, yy + 52)], fill=col, outline=INK, w=3)
        arrow(c, [(bx + 44, yy + 30), (bx + 104, yy + 30)], INK, 5, 20)
        c.circle(bx + 138, yy + 30, 20, fill=WHITE, outline=INK, w=3)
        para(c, bx + 178, yy + 8, res, BODY, w - (bx - x) - 200)
        yy += 94
    yy += 4
    bead_num(c, x + 28, yy, 40000, 34, PURPLE)
    return para(c, x + 28, yy + 50, '40,000 people a year join by adoption. In Onondaga, 6 % were adopted from '
                'neighbouring nations and 2.6 % from the coast (purple: citizen; grey: foreign-born).', BODY, w - 56)


# ------------------------------------------------------------------ panel 3: names and kin words
def names_panel(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'NAMES AND KIN WORDS', PAL)
    yy = y0 + 28
    items = [('A', 'A clan name', 'Held by the clan, one living holder at a time; given at Midwinter or Green Corn; '
              'it returns to the clan at death.'),
             ('A', 'No surname', 'A person is known by name, clan, nation and house.'),
             ('I', 'A line name', 'An English or French working name for the coast and the treaty ports, since the 1880s; '
              'never used at home.')]
    for t, lead, txt in items:
        c.rect(x + 28, yy + 6, x + 40, yy + 120, fill=PURPLE, r=4)
        c.text(x + 60, yy, lead, 38, True, INK)
        tag(c, x + 68 + c.tw(lead, 38, True), yy + 22, t)
        yy = para(c, x + 60, yy + 50, txt, BODY, w - 92) + 16
    yy += 4
    c.line([(x + 28, yy), (x + w - 28, yy)], GRID, 2, curve=False)
    yy += 20
    c.text(x + 28, yy, 'WHAT A CHILD CALLS THEM', 34, True, PURPLE)
    tag(c, x + 36 + c.tw('WHAT A CHILD CALLS THEM', 34, True), yy + 18, 'A')
    yy += 70
    # top row: father's sister, father's brother, FATHER = MOTHER, mother's sister, mother's brother
    slot = (w - 56) / 6
    xs = [x + 28 + slot * (i + 0.5) for i in range(6)]
    who = [('f', 'aunt', OXBLOOD), ('m', 'father', NAVY), ('m', 'father', NAVY), ('f', 'mother', PURPLE),
           ('f', 'mother', PURPLE), ('m', 'uncle', OXBLOOD)]
    rel = ['his sister', 'his brother', 'father', 'mother', 'her sister', 'her brother']
    ty = yy + 30
    c.line([(xs[0], ty - 52), (xs[2], ty - 52)], INK, 3, curve=False)
    c.line([(xs[3], ty - 52), (xs[5], ty - 52)], INK, 3, curve=False)
    for i in range(6):
        c.line([(xs[i], ty - 52), (xs[i], ty - 30)], INK, 3, curve=False)
    for i, ((sx, term, col), r_) in enumerate(zip(who, rel)):
        if sx == 'f':
            c.circle(xs[i], ty, 26, fill=WHITE, outline=INK, w=3)
        else:
            c.poly([(xs[i], ty - 28), (xs[i] + 28, ty + 22), (xs[i] - 28, ty + 22)], fill=WHITE, outline=INK, w=3)
        c.text(xs[i], ty + 40, r_, 28, False, GREY, anchor='ma')
        c.text(xs[i], ty + 76, term, SMALL, True, col, anchor='ma')
    couple_y = ty
    for dy in (-6, 6):
        c.line([(xs[2] + 32, couple_y + dy), (xs[3] - 32, couple_y + dy)], INK, 3, curve=False)
    # bottom row: their children
    by = ty + 168
    kids = [('cousin', OXBLOOD), ('brother, sister', NAVY), None, ('brother, sister', PURPLE), ('cousin', OXBLOOD)]
    for i, k in enumerate(kids):
        px = xs[i] if i < 2 else xs[i + 1]
        if i == 2:
            continue
        c.line([(px, ty + 118), (px, by - 30)], GRID, 3, curve=False)
        c.circle(px, by, 18, fill=WHITE, outline=INK, w=3)
        t, col = k
        for j, part in enumerate(t.split(', ')):
            c.text(px, by + 30 + j * 38, part + (',' if j == 0 and ',' in t else ''), SMALL, True, col, anchor='ma')
    ex = (xs[2] + xs[3]) / 2
    c.line([(ex, couple_y + 6), (ex, by - 34)], INK, 3, curve=False)
    c.circle(ex, by, 30, fill=YELLOW, outline=INK, w=3)
    c.text(ex, by + 40, 'the child', SMALL, True, INK, anchor='ma')
    yy = by + 126
    return para(c, x + 28, yy, 'English glosses only; the words are each language\'s. Elders are addressed by a kin '
                'word, office-holders by the office.', BODY, w - 56, fill=GREY)


# ------------------------------------------------------------------ panel 4: the life course
STATIONS = [
    ('0', 'medicine', 'Birth', 'A', 'A midwife, the mother\'s mother present; the father\'s side gives the cradleboard.'),
    ('first ceremony', 'moon', 'A name', 'A', 'From the mother\'s clan at Midwinter or Green Corn. Never shown.'),
    ('1-5', 'home', 'Children\'s house', 'I', 'Beside an elders\' day house; grandmothers on the aisle.'),
    ('6-16', 'learn', 'School', 'AD', 'In the nation\'s language, English second; the Address at 7:40.'),
    ('16', 'meeting', 'A voice', 'I', 'School ends; a voice at the house council and the youth council.'),
    ('18', 'go', 'Adulthood', 'I', 'Civil defence and contracts; first hills in the cooperative or a first crew season.'),
    ('about 29', 'food', 'Marriage', 'AD', 'Both mothers agree; marriage bread to the groom\'s mother; a hearth-hall feast.'),
    ('working life', 'east_door', 'Work away', 'AD', 'Fields, works, ports; ironwork seasons on the coast, a homecoming meal.'),
    ('60+', 'fire', 'Elder', 'AD', 'Clan mothers chosen by the women; an elder share from 65; never an institution.'),
    ('death', 'path', 'The ten days', 'A', 'Burial within about three days; a family feast on the tenth day; the name '
     'returns to the clan.'),
]


def life_panel(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'THE LIFE COURSE', PAL, sub='public steps only, not to scale')
    n = len(STATIONS)
    slot = (w - 56) / n
    ly = y0 + 64
    c.line([(x + 40, ly), (x + w - 70, ly)], NAVY, 8, curve=False)
    arrow(c, [(x + w - 80, ly), (x + w - 40, ly)], NAVY, 8, 34)
    for i, (age, key, ttl, t, txt) in enumerate(STATIONS):
        cx = x + 28 + slot * (i + 0.5)
        pw = c.tw(age, 32, True) + 36
        col = RED if age == 'death' else NAVY
        c.rect(cx - pw / 2, ly - 24, cx + pw / 2, ly + 24, fill=col, r=24)
        c.text(cx, ly + 1, age, 32, True, WHITE, anchor='mm')
        bx0, bx1 = cx - slot / 2 + 10, cx + slot / 2 - 10
        top = ly + 50
        c.rect(bx0, top, bx1, y + h - 22, fill=WHITE, outline=GRID, w=3, r=12)
        tag(c, bx0 + 16, top + 34, t, h=36)
        sign(c, key, cx - 42, top + 16, 84)
        c.text(bx0 + 22, top + 112, ttl, 38, True, INK)
        end = para(c, bx0 + 22, top + 164, txt, SMALL, bx1 - bx0 - 40)
        assert end < y + h - 22, (ttl, end)


def build():
    c = new_canvas()
    header(c, 'home', 'CLANS, HOUSEHOLDS AND THE LIFE COURSE',
           'Longhouse Confederacy, 2035: descent through the mother, one floor = one house, how adoption joins a family, '
           'and a life from cradleboard to the tenth day')
    lx = 3380
    for i, (t, lab) in enumerate((('A', 'attested'), ('AD', 'adapted'), ('I', 'invented'), ('C', 'canon rule'))):
        yy = 52 + (i % 2) * 54
        xx = lx + (i // 2) * 230
        tag(c, xx, yy + 18, t)
        c.text(xx + 74, yy + 18, lab, 30, False, INK, anchor='lm')
    top, th = 236, 1164
    for fn, px, pw in ((house_panel, 40, 1540), (adoption_panel, 1600, 1060), (names_panel, 2680, 1120)):
        end = fn(c, px, top, pw, th)
        assert end < top + th - 8, (fn.__name__, end)
    ly = top + th + 18
    life_panel(c, 40, ly, 3760, 2052 - ly)
    foot = ('Source: docs/canon/haudenosaunee.md, Family and the life course (1 Nov 2026). Roles only, no names or words in '
            'the languages; for adviser review. Never drawn: naming, youth rites, the condolence, funerals, the tenth-day feast.')
    assert c.tw(foot, SMALL) < 3720, c.tw(foot, SMALL)
    footer(c, foot)
    save(c, 'family')


if __name__ == '__main__':
    build()
