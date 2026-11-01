"""Family plate, Mexica (Cemanahuac): kinship, how a name is built, and the life course. Code-drawn, 3840x2160.

Canon: docs/canon/mexica.md "Family and the life course (1 Nov 2026)"; rulings reviews/family_rulings_mexica.md.
Kin words and names await the Nahuatl consultant. Every figure here is copied from the canon section.
Output: renders/current/mexica/family.jpg
Run: python scripts/script_boards/family_mexica.py
"""
from factboard_common import panel
from plate_util import (Canvas, RED, TURQ, CREAM, INK, OCHRE, JADE, STONE, GREY, PANEL, GRID, PAL,
                        g, wrap, para, fret_strip, save, mix)

LIVE = mix(PANEL, TURQ, 0.55)      # lives in the linked flats
REST = mix(PANEL, GREY, 0.45)      # at rest in the tower niche
OTHER = CREAM


# ------------------------------------------------------------------ title
def title(c):
    fret_strip(c, 0, 46, 'fret')
    c.put(g('day20_xochitl'), 50, 64, 120, 120)
    c.text(196, 104, 'KINSHIP, NAMES AND THE LIFE COURSE', 96, True, INK, anchor='lm')
    c.text(200, 170, 'How a Mexica family is reckoned, how a name is built, and a life from birth to remembrance  ·  '
           'Tenochtitlan, 2035 (year 10 Acatl)', 36, False, GREY, anchor='lm')
    kx = 2740
    c.text(kx, 72, 'Both sides count alike', 34, True, INK)
    c.text(kx, 116, 'The calpolli holds; the elders speak at every threshold;', 32, False, GREY)
    c.text(kx, 158, 'a person, never the machine, reads the days.', 32, False, GREY)


# ------------------------------------------------------------------ A: kin and household
R = 34


def person(c, x, y, sex, fill, ego=False):
    if ego:
        c.circle(x, y, R + 14, outline=RED, w=6)
    if sex == 'm':
        c.poly([(x, y - R), (x + R * 0.98, y + R * 0.78), (x - R * 0.98, y + R * 0.78)], fill=fill, outline=INK, w=4)
    else:
        c.circle(x, y, R * 0.86, fill=fill, outline=INK, w=4)


def label(c, x, y, term, eng, name=None, col=INK):
    yy = y + R + 12
    if name:
        c.text(x, yy, name, 28, True, RED, anchor='ma')
        yy += 34
    c.text(x, yy, term, 28, True, col, anchor='ma')
    c.text(x, yy + 34, eng, 24, False, GREY, anchor='ma')


def union(c, x0, x1, y):
    """Union: a double line between two people."""
    c.line([(x0 + R, y - 5), (x1 - R, y - 5)], INK, 3, curve=False)
    c.line([(x0 + R, y + 5), (x1 - R, y + 5)], INK, 3, curve=False)


def descent(c, xm, y0, kids, ybar, ykid):
    """Line from a union midpoint (xm, y0) down to a sibling bar at ybar and on to each child at ykid."""
    c.line([(xm, y0 + 5), (xm, ybar)], INK, 3, curve=False)
    xs = [k for k in kids] + [xm]
    c.line([(min(xs), ybar), (max(xs), ybar)], INK, 3, curve=False)
    for k in kids:
        c.line([(k, ybar), (k, ykid - R)], INK, 3, curve=False)


def panel_kin(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'KIN AND HOUSEHOLD', PAL, sub='descent is bilateral: both sides alike')
    G2, G1, G0, Gm1, Gm2 = (y0 + 66 + 175 * k for k in range(5))
    # grandparents (all at rest)
    pg = [(130, 'm'), (310, 'f')]
    mg = [(480, 'm'), (660, 'f')]
    for (px, s) in pg + mg:
        person(c, px, G2, s, REST)
        label(c, px, G2, 'nocol' if s == 'm' else 'nocih', 'grandfather' if s == 'm' else 'grandmother', col=TURQ)
    union(c, 130, 310, G2)
    union(c, 480, 660, G2)
    # parents: father at rest, mother lives with ego
    fx, mx = 220, 570
    descent(c, 220, G2, [fx], G1 - R - 20, G1)
    descent(c, 570, G2, [mx], G1 - R - 20, G1)
    person(c, fx, G1, 'm', REST)
    label(c, fx, G1, 'notah', 'father')
    person(c, mx, G1, 'f', LIVE)
    label(c, mx, G1, 'nonan', 'mother')
    union(c, fx, mx, G1)
    # spouse's parents
    sfx, smx = 860, 1040
    person(c, sfx, G1, 'm', OTHER)
    label(c, sfx, G1, 'nomontah', 'father-in-law')
    person(c, smx, G1, 'f', OTHER)
    label(c, smx, G1, 'nomonnan', 'mother-in-law')
    union(c, sfx, smx, G1)
    # ego's generation
    sib, ego, sp = 290, 470, 950
    descent(c, (fx + mx) / 2, G1, [sib, ego], G0 - R - 26, G0)
    descent(c, (sfx + smx) / 2, G1, [sp], G0 - R - 26, G0)
    person(c, sib, G0, 'm', OTHER)
    label(c, sib, G0, 'sibling', 'own household')
    person(c, ego, G0, 'f', LIVE, ego=True)
    label(c, ego, G0, 'EGO', 'the speaker')
    person(c, sp, G0, 'm', LIVE)
    label(c, sp, G0, 'nonamic', 'spouse, "my match"')
    union(c, ego, sp, G0)
    # children: daughter Tlaco with her partner Yaotl, a son
    ptn, dau, son = 540, 780, 1010
    xm = (ego + sp) / 2
    descent(c, xm, G0, [dau, son], Gm1 - R - 26, Gm1)
    person(c, ptn, Gm1, 'm', LIVE)
    label(c, ptn, Gm1, 'child\'s partner', 'married in', name='Yaotl')
    person(c, dau, Gm1, 'f', LIVE)
    label(c, dau, Gm1, 'nopil', 'child, either sex', name='Tlaco')
    person(c, son, Gm1, 'm', LIVE)
    label(c, son, Gm1, 'nopil', 'child, either sex')
    union(c, ptn, dau, Gm1)
    # grandchild Xochitl
    gc = (ptn + dau) / 2
    c.line([(gc, Gm1 + 5), (gc, Gm2 - R)], INK, 3, curve=False)
    person(c, gc, Gm2, 'f', LIVE)
    label(c, gc, Gm2, 'noxhuiuh', 'grandchild, born 2035', name='Xochitl')
    # legend
    lx, ly = 92, G0 + 140
    rows = [('m', OTHER, 'man'), ('f', OTHER, 'woman'), ('u', None, 'union'), ('f', LIVE, 'lives in the linked flats'),
            ('f', REST, 'at rest in a tower niche'), ('t', None, 'Turquoise words: same on both sides')]
    for i, (k, col, t) in enumerate(rows):
        yy = ly + i * 44
        if k == 'u':
            c.line([(lx - 18, yy - 5), (lx + 18, yy - 5)], INK, 3, curve=False)
            c.line([(lx - 18, yy + 5), (lx + 18, yy + 5)], INK, 3, curve=False)
        elif k == 'm':
            c.poly([(lx, yy - 16), (lx + 16, yy + 13), (lx - 16, yy + 13)], fill=col, outline=INK, w=3)
        elif k == 't':
            c.text(lx - 18, yy, t, 26, True, TURQ, anchor='lm')
            continue
        else:
            c.circle(lx, yy, 15, fill=col, outline=INK, w=3)
        c.text(lx + 34, yy, t, 26, False, INK, anchor='lm')
    para(c, 840, Gm2 - 20, 'Four generations share one door: mother, ego, her children and her grandchild.', 27, 330,
         TURQ, bold=True, lh=33)
    # where a family belongs: nested boxes
    nest(c, 1200, y0 + 20, 1880 - 1200, 1212 - y0 - 30)
    # rules strip
    ry = 1228
    c.line([(x + 28, ry - 14), (x + w - 28, ry - 14)], GRID, 2, curve=False)
    rules = [('Descent', 'both sides alike; no clans, no surname line'),
             ('Residence', "either partner's calpolli; a flat within 20 days"),
             ('Belonging', "a child joins its household's calpolli"),
             ('Inheritance', 'land is common; goods split equally')]
    cw = (w - 56) / 2
    for i, (k, t) in enumerate(rules):
        cx0 = x + 28 + (i % 2) * cw
        cy0 = ry + (i // 2) * 50
        c.text(cx0, cy0, k, 28, True, INK)
        assert c.tw(t, 28) < cw - 200, t
        c.text(cx0 + 180, cy0, t, 28, False, INK)


def nest(c, x, y, w, h):
    levels = [('TENOCHTITLAN', '30 million people, 12 districts, about 3,000 calpolli'),
              ('CALPOLLI', '5,000-20,000 people; common land, school, clinic, constables, ash niches'),
              ('TOWER', '20-40 storeys; ash niches in the stone base; elders on floors 3-8'),
              ('LINKED FLATS', 'one family on one floor, joined by an inner door'),
              ('HOUSEHOLD (CALLI)', '3.4 people on average; three or more generations in 3 homes in 10')]
    fills = [mix(PANEL, STONE, 0.18), mix(PANEL, JADE, 0.16), mix(PANEL, RED, 0.12), mix(PANEL, OCHRE, 0.16), LIVE]
    inset, step = 26, None
    n = len(levels)
    step = (h - 40) / n
    for i, ((t, s), f) in enumerate(zip(levels, fills)):
        x0, y0 = x + i * inset, y + i * step
        x1, y1 = x + w - i * inset, y + h - i * 8
        c.rect(x0, y0, x1, y1, fill=f, outline=INK, w=3, r=12)
        c.text(x0 + 20, y0 + 14, t, 28, True, INK)
        lines = wrap(c, s, 25, False, x1 - x0 - 40)
        assert 34 + 30 * len(lines) < step - 4, (t, lines)
        for j, ln in enumerate(lines):
            c.text(x0 + 20, y0 + 50 + j * 30, ln, 25, False, INK)


# ------------------------------------------------------------------ B: the name
def dots(c, x, y, n, r=11, gap=30, col=RED):
    for j in range(n):
        rr, cc = divmod(j, 5)
        c.circle(x + cc * gap, y + rr * gap, r, fill=col, outline=INK, w=2)


def panel_name(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'HOW A NAME IS BUILT', PAL, sub='four parts on the register')
    bw, gap = 428, 36
    bx0 = x + 20
    by0, by1 = y0 + 22, y0 + 540
    blocks = [
        ('1  GIVEN NAME', 'tocaitl', 'Xochitl', '"flower"', RED,
         'Chosen by the family: a Nahuatl word, a grandparent\'s name or a birth-order name. An adult name may be '
         'taken when the lock is cut.'),
        ('2  DAY NAME', 'tonalli', 'Nahui Mazatl', '4 Deer', OCHRE,
         'The sign of the naming day, read by a person within thirteen days of birth. It sets the blood-offering '
         'days and never changes.'),
        ('3  BIRTH CALPOLLI', 'calpolli', 'of Huitznahuac', '"great house"', JADE,
         'Kept for life, even after a move. In daily speech it works as the surname.'),
        ('4  BIRTH YEAR', 'by its year-bearer', '10 Acatl', 'born 2035', TURQ,
         'Returns after 52 years: on that day one becomes an elder.'),
    ]
    for i, (hd, nah, ex, gloss, col, body) in enumerate(blocks):
        bx = bx0 + i * (bw + gap)
        c.rect(bx, by0, bx + bw, by1, fill=PANEL, outline=INK, w=3, r=12)
        c.rect(bx, by0, bx + bw, by0 + 58, fill=col, r=12)
        c.rect(bx, by0 + 30, bx + bw, by0 + 58, fill=col)
        c.text(bx + 20, by0 + 29, hd, 30, True, CREAM, anchor='lm')
        gy = by0 + 74
        cx = bx + bw / 2
        if i == 0:
            c.put(g('day20_xochitl'), cx - 64, gy, 128, 128)
        elif i == 1:
            dots(c, cx - 45, gy + 10, 4)
            c.put(g('day07_mazatl'), cx - 54, gy + 30, 108, 100)
        elif i == 2:
            c.put(g('phon_cal'), cx - 64, gy, 128, 128)
        else:
            c.rect(cx - 124, gy - 4, cx + 124, gy + 132, fill=mix(PANEL, TURQ, 0.25), outline=TURQ, w=6, r=16)
            dots(c, cx - 98, gy + 40, 10, r=10, gap=26)
            c.put(g('day13_acatl'), cx + 30, gy + 10, 80, 110)
        c.text(cx, gy + 152, ex, 42, True, INK, anchor='ma')
        c.text(cx, gy + 204, f'{nah}  ·  {gloss}', 26, False, GREY, anchor='ma')
        yy = para(c, bx + 22, gy + 250, body, 27, bw - 44, INK, lh=33)
        assert yy < by1 - 8, (hd, yy)
        if i < 3:
            c.text(bx + bw + gap / 2, (by0 + by1) / 2, '+', 52, True, GREY, anchor='mm')
    # how it is said
    sy0, sy1 = by1 + 22, by1 + 280
    c.rect(x + 20, sy0, x + w - 20, sy1, fill=mix(PANEL, OCHRE, 0.10), outline=INK, w=2, r=12)
    c.text(x + 44, sy0 + 16, 'HOW IT IS SAID', 30, True, INK)
    rows = [('Every day', 'Xochitl Huitznahuac'),
            ('On the register', 'Xochitl  ·  Nahui Mazatl (4 Deer)  ·  of Huitznahuac  ·  born 10 Acatl'),
            ('With respect', 'Xochitzin; and to any elder, nocihtzin or nocoltzin ("grandmother", "grandfather")'),
            ('At rites, with the rope', 'Xochitl, daughter of Tlaco and of Yaotl')]
    for j, (k, v) in enumerate(rows):
        yy = sy0 + 62 + j * 44
        c.text(x + 44, yy, k, 28, True, GREY)
        c.text(x + 420, yy, v, 30, j < 2, RED if j == 0 else INK)
    # mixed and foreign families
    my0 = sy1 + 20
    c.text(x + 30, my0, 'MIXED AND FOREIGN FAMILIES', 30, True, INK)
    items = ['Chinese-Mexica: Lin Xochitl  ·  7 Ehecatl  ·  of Tlatelolco. The Chinese family name comes first, '
             'usually the father\'s.',
             'Maynila, Andean and Atlantic families keep their own forms; every citizen child still gets a day name '
             'on the register, with no rite required.',
             'Birthdays: the day sign returns every 260 days; Chinese-Mexica and Atlantic homes also keep the solar date.']
    yy = my0 + 44
    for t in items:
        c.circle(x + 40, yy + 16, 7, fill=RED)
        yy = para(c, x + 60, yy, t, 28, w - 90, INK, lh=34) + 6
    assert yy < y + h - 6, yy


# ------------------------------------------------------------------ C: the life course
STAGES = [('CHILDHOOD', 0, 4, TURQ), ('YOUTH', 4, 6, OCHRE), ('ADULTHOOD', 6, 8, RED), ('ELDER', 8, 10, JADE),
          ('AFTER DEATH', 10, 12, GREY)]
STATIONS = [
    ('Day 0', 'Birth', 'Hospital ward or midwives\' temazcal clinic. The midwife speaks the welcome; the cord goes to '
     'the hearth (a clay box in the kitchen wall) or to the field at Otumba.'),
    ('Within 13 days', 'Naming day', 'At dawn, a bath in a clay basin on a reed mat. A person reads the day name, '
     'the family gives the given name; children call it through the corridors.'),
    ('0-3', 'Ear-piercing', 'Every fourth Izcalli, in reed years (next: autumn 2035): ears pierced for spools, a '
     'sponsor pair gives the first. Vaccination days give the jade-bead cord.'),
    ('1-15', 'Calpolli school', 'Children\'s house from 1, telpochcalli from 6 to 15. First palm mirror at 8, '
     'from a grandparent; quake drill and first aid from 12.'),
    ('15-18', 'Calmecac or trade', 'District calmecac by examination, or a guild or merchant-house '
     'apprenticeship. The clay-bead vote from 16.'),
    ('18-19', 'Service year', 'A year in the eagle order, the jaguar order or the hospitals. At its end an elder '
     'cuts the youth\'s lock and burns it; an adult name may be taken.'),
    ('About 30', 'The tied mantle', 'Elder women carry the ask, refused once. At dusk the mantle is tied to the '
     'huipil and the union painted on the register. Same-sex unions since 1975.'),
    ('19-65', 'Work and children', '260 days\' leave per child, 80 for each parent. Wages every veintena; nine '
     'days a year of calpolli work. Divorce after 80 days to reconcile.'),
    ('52', 'The bundle', 'One\'s birth year returns: the family ties 52 reeds. An elder in law: pulque, the '
     'elders\' council, the old counsels at family rites.'),
    ('65-80', 'The lower floors', 'Work ends about 65, the blood offering at 70. Elders live on floors 3-8, since '
     'lifts stop in a quake; care at home and by calpolli nurses.'),
    ('Death', 'Wake and fire', 'Mirror veiled four days. Seated cotton bundle, jade bead in the mouth, clay dog at '
     'the feet. Cremation within a day and a half; mourners wash at the door.'),
    ('80 days, 4 years', 'Mourning, arrival', '80 days in undyed cloth; ashes in the tower-base niche. Offerings at '
     'the spring feasts for four years, until the dead arrive.'),
]


def panel_life(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'THE LIFE COURSE', PAL, sub='from birth to remembrance; ages are typical')
    n = len(STATIONS)
    ax0, ax1 = x + 30, x + w - 30
    sw = (ax1 - ax0) / n
    by0, by1 = y0 + 22, y0 + 76
    for name, a, b, col in STAGES:
        c.rect(ax0 + a * sw + 4, by0, ax0 + b * sw - 4, by1, fill=col, r=10)
        c.text((ax0 + a * sw + ax0 + b * sw) / 2, (by0 + by1) / 2, name, 32, True, CREAM, anchor='mm')
    ay = by1 + 110
    c.line([(ax0 + sw / 2, ay), (ax1 - sw / 2, ay)], INK, 6, curve=False)
    for i, (age, t, body) in enumerate(STATIONS):
        col = [s[3] for s in STAGES if s[1] <= i < s[2]][0]
        cx = ax0 + (i + 0.5) * sw
        c.text(cx, by1 + 22, age, 32, True, col if col != GREY else INK, anchor='ma')
        c.circle(cx, ay, 24, fill=col, outline=INK, w=4)
        c.circle(cx, ay, 9, fill=CREAM)
        c.text(cx, ay + 44, t, 32, True, INK, anchor='ma')
        assert c.tw(t, 32, True) < sw - 12, t
        assert c.tw(age, 32, True) < sw - 12, age
        yy = ay + 96
        for ln in wrap(c, body, 25, False, sw - 30):
            c.text(cx - (sw - 30) / 2, yy, ln, 25, False, INK)
            yy += 31
        assert yy < y + h - 10, (t, yy)
        if 0 < i:
            c.line([(cx - sw / 2, ay + 50), (cx - sw / 2, y + h - 24)], GRID, 2, curve=False)


def build():
    c = Canvas(CREAM, 'arial')
    title(c)
    panel_kin(c, 40, 220, 1860, 1130)
    panel_name(c, 1940, 220, 1860, 1130)
    panel_life(c, 40, 1370, 3760, 700)
    c.text(70, 2096, 'Roots: the Florentine Codex (naming, the elders\' counsels, marriage, death) and the Codex Mendoza '
           '(childhood, school, marriage). Figures are invented for this world; kin words and names await a Nahuatl '
           'consultant.', 28, False, GREY)
    fret_strip(c, 2130, 30, 'eye')
    save(c, 'family')


if __name__ == '__main__':
    build()
