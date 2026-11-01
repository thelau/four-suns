"""Family plate for Tawantinsuyu (Inca world): the ayllu and parallel descent, how a name is built, and the life course
on one cord. Code-drawn, 3840x2160 (text allowed: this is code, not a render).

Data: docs/canon/inca.md, section "Family and the life course" (keeper ruling 1 Nov 2026). Style kit: factboard_common
(Canvas) and the helpers of divergence_inca (cords, tassels, badges, knot numerals). Cord colours follow the quipu colour
key of scripts/script_boards/inca.py. Output: renders/current/inca/family.jpg (q92)
Run: <venv>/bin/python scripts/script_boards/family_inca.py
"""
import math
import os
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from factboard_common import Canvas, W, H, K, mix  # noqa: E402
import inca as I  # noqa: E402
from divergence_inca import lines_of, ply_h, ply_v, tassel, attach, badge  # noqa: E402

ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
GL = os.path.join(ROOT, 'canon', 'inca', 'glyphs')
OUT = os.path.join(ROOT, 'renders', 'current', 'inca', 'family.jpg')

P = I.P
RED, WINE, OCHRE, TAN, INK = P['red'], P['wine'], P['ochre'], P['tan'], P['black']
CREAM, NAVY, GREEN, PURPLE, BROWN = P['cream'], P['navy'], P['green'], P['purple'], P['brown']
BG = (234, 224, 200)
PANEL = (244, 238, 221)
GREY = (92, 88, 82)
LGREY = (150, 144, 134)
GRID = (210, 198, 170)
CREAMCORD = (226, 214, 186)
HEADSUB = (200, 190, 165)

# lines in the kinship diagram (each colour = one descent line and its ayllu)
L_MM, L_MF, L_FF, L_FM = OCHRE, GREEN, NAVY, WINE
COL = {'people': CREAMCORD, 'labour': RED, 'ritual': PURPLE, 'time': INK, 'crops': GREEN, 'earth': BROWN,
       'trade': WINE, 'water': NAVY, 'metal': OCHRE}

OVER = []


def wrap(c, x, y, text, size, maxw, bold=False, fill=INK, lh=1.24, maxlines=None, tag=''):
    ls = lines_of(c, text, size, maxw, bold)
    if maxlines and len(ls) > maxlines:
        OVER.append(f'{tag}: {len(ls)} > {maxlines}')
    for i, ln in enumerate(ls):
        c.text(x, y + i * size * lh, ln, size, bold, fill)
    return y + len(ls) * size * lh


def head(c, x, y, w, h, title, sub=None, tag=None):
    c.rect(x, y, x + w, y + h, fill=PANEL, outline=INK, w=3, r=14)
    c.rect(x, y, x + w, y + 84, fill=INK, r=14)
    c.rect(x, y + 50, x + w, y + 84, fill=INK)
    c.text(x + 28, y + 42, title, 52, True, BG, anchor='lm')
    tw = c.tw(title, 52, True)
    if sub:
        c.text(x + 28 + tw + 26, y + 46, sub, 30, False, HEADSUB, anchor='lm')
    if tag:
        bw_ = 64 if tag == 'AD' else 46
        bx_ = x + w - 28 - bw_
        c.rect(bx_ - 4, y + 19, bx_ + bw_ + 4, y + 65, fill=BG, r=8)
        badge(c, bx_, y + 23, tag)
    return y + 84


def subhead(c, x, y, text, w, tag=None, col=GREY):
    c.text(x, y, text, 30, True, col)
    if tag:
        badge(c, x + c.tw(text, 30, True) + 14, y - 3, tag, h=36)
    c.line([(x, y + 42), (x + w, y + 42)], GRID, 2, curve=False)
    return y + 56


# ------------------------------------------------------------------ title
def title(c):
    c.rect(0, 0, W, 22, fill=INK)
    c.put(os.path.join(GL, 'T18_tampu.png'), 56, 50, 136, 136)
    c.text(222, 96, 'KINSHIP, NAMES AND THE LIFE COURSE', 84, True, INK, anchor='lm')
    c.text(226, 162, 'Tawantinsuyu, 2035: the ayllu and parallel descent, how a name is built, and one life from the '
           'birth house to the niche wall', 34, False, GREY, anchor='lm')
    kx, ky = 2460, 34
    c.text(kx, ky, 'KEY', 28, True, GREY)
    rows = [('A', 'attested: real Andean history or practice'), ('I', 'invented: follows from the one divergence'),
            ('AD', 'adapted: real, changed because Spain never came')]
    for i, (tg, tx) in enumerate(rows):
        yy = ky + 38 + i * 46
        badge(c, kx, yy, tg)
        c.text(kx + 80, yy + 19, tx, 28, False, INK, anchor='lm')
    sx = 3240
    c.text(sx, ky, 'SYMBOLS', 28, True, GREY)
    woman(c, sx + 18, ky + 62, 15, CREAM)
    c.text(sx + 46, ky + 62, 'woman', 28, False, INK, anchor='lm')
    man(c, sx + 18, ky + 108, 17, CREAM)
    c.text(sx + 46, ky + 108, 'man', 28, False, INK, anchor='lm')
    c.rect(sx + 2, ky + 146, sx + 34, ky + 160, fill=OCHRE, outline=INK, w=2)
    c.text(sx + 46, ky + 153, 'a line and its ayllu', 28, False, INK, anchor='lm')
    c.line([(sx + 170, ky + 62), (sx + 222, ky + 62)], INK, 4, curve=False)
    c.line([(sx + 170, ky + 72), (sx + 222, ky + 72)], INK, 4, curve=False)
    c.text(sx + 236, ky + 67, 'married', 28, False, INK, anchor='lm')
    c.line([(sx + 170, ky + 108), (sx + 222, ky + 108)], LGREY, 3, curve=False)
    c.text(sx + 236, ky + 108, 'siblings', 28, False, INK, anchor='lm')


# ------------------------------------------------------------------ kinship symbols
def woman(c, x, y, r, col):
    c.circle(x, y, r + 3, fill=INK)
    c.circle(x, y, r - 1, fill=col)


def man(c, x, y, r, col):
    pts = [(x, y - r * 1.15), (x + r * 1.15, y + r * 0.85), (x - r * 1.15, y + r * 0.85)]
    c.poly([(px, py) for px, py in [(x, y - r * 1.15 - 6), (x + r * 1.15 + 6, y + r * 0.85 + 4),
                                     (x - r * 1.15 - 6, y + r * 0.85 + 4)]], fill=INK)
    c.poly(pts, fill=col)


def bez(p0, p1, p2, p3, n=40):
    out = []
    for i in range(n + 1):
        t = i / n
        a = (1 - t) ** 3
        b = 3 * (1 - t) ** 2 * t
        cc = 3 * (1 - t) * t * t
        d = t ** 3
        out.append((a * p0[0] + b * p1[0] + cc * p2[0] + d * p3[0], a * p0[1] + b * p1[1] + cc * p2[1] + d * p3[1]))
    return out


def cord_curve(c, a, b, col, w=16):
    """A thick descent cord from node a down to node b."""
    my = (a[1] + b[1]) / 2
    pts = bez(a, (a[0], my), (b[0], my), b)
    c.line(pts, I.darker(col, 0.55), w + 6)
    c.line(pts, col, w)


# ------------------------------------------------------------------ panel A: parallel descent
def panel_a(c, x, y, w, h):
    y0 = head(c, x, y, w, h, 'TWO LINES UNDER ONE ROOF', 'parallel descent in the ayllu', 'A')
    R = 44
    g1, g2, g3 = y0 + 96, y0 + 336, y0 + 576
    X = {'mf': x + 160, 'mm': x + 470, 'ff': x + 840, 'fm': x + 1150,
         'kaka': x + 160, 'mo': x + 470, 'fa': x + 840, 'aunt': x + 1150, 'da': x + 560, 'so': x + 750}
    nodes = {  # key: (sex, colour, gen y, relation, name)
        'mf': ('m', L_MF, g1, "mother's father", 'Tayta Rumi Mamani'),
        'mm': ('w', L_MM, g1, "mother's mother", 'Mama Kusi Quispe'),
        'ff': ('m', L_FF, g1, "father's father", 'Tayta Kuntur Huaman'),
        'fm': ('w', L_FM, g1, "father's mother", 'Mama Chimpu Condori'),
        'kaka': ('m', L_MF, g2, 'kaka, her brother', 'Sayri Mamani'),
        'mo': ('w', L_MM, g2, 'mother', 'Ocllo Quispe'),
        'fa': ('m', L_FF, g2, 'father', 'Titu Huaman'),
        'aunt': ('w', L_FM, g2, 'his sister', 'Sisa Condori'),
        'da': ('w', L_MM, g3, 'daughter, 15', 'Illari Quispe'),
        'so': ('m', L_FF, g3, 'son, 10', 'Puma Huaman'),
    }
    # household frame (behind everything)
    hx0, hx1 = X['mo'] - 140, X['fa'] + 140
    hy0, hy1 = g2 - 64, g3 + 180
    c.rect(hx0, hy0, hx1, hy1, fill=mix(PANEL, OCHRE, 0.07), r=18)
    for (p0, p1) in [((hx0, hy0), (hx1, hy0)), ((hx1, hy0), (hx1, hy1)), ((hx1, hy1), (hx0, hy1)), ((hx0, hy1), (hx0, hy0))]:
        c.dashed(p0, p1, GREY, 4, dash=22, gap=12)
    c.text((hx0 + hx1) / 2, hy1 - 26, 'ONE HOUSEHOLD, ONE COURT, TWO AYLLUS', 28, True, GREY, anchor='mm')
    # descent cords (behind the nodes)
    for a, b in [('mm', 'mo'), ('mo', 'da'), ('ff', 'fa'), ('fa', 'so'), ('mf', 'kaka'), ('fm', 'aunt')]:
        col = nodes[a][1]
        cord_curve(c, (X[a], nodes[a][2] + 40), (X[b], nodes[b][2] - 30), col, 16 if a in ('mm', 'mo', 'ff', 'fa') else 11)
    # marriages (double bar) and sibling brackets
    def married(a, b, yy):
        xa, xb = X[a] + R + 8, X[b] - R - 8
        c.line([(xa, yy - 6), (xb, yy - 6)], INK, 4, curve=False)
        c.line([(xa, yy + 6), (xb, yy + 6)], INK, 4, curve=False)
    married('mf', 'mm', g1)
    married('ff', 'fm', g1)
    married('mo', 'fa', g2)

    def sibs(a, b, yy):
        c.line([(X[a], yy - 58), (X[a], yy - 76), (X[b], yy - 76), (X[b], yy - 58)], LGREY, 3, curve=False)
    sibs('kaka', 'mo', g2)
    sibs('fa', 'aunt', g2)
    sibs('da', 'so', g3)
    for k, (sx, col, yy, rel, nm) in nodes.items():
        if sx == 'w':
            woman(c, X[k], yy, R, col)
        else:
            man(c, X[k], yy, R, col)
        lw_ = max(c.tw(rel, 28, True), c.tw(nm, 28)) + 20
        c.rect(X[k] - lw_ / 2, yy + 56, X[k] + lw_ / 2, yy + 126, fill=PANEL, r=8)
        c.text(X[k], yy + 60, rel, 28, True, GREY, anchor='ma')
        c.text(X[k], yy + 93, nm, 28, False, INK, anchor='ma')
    # generation labels on the left edge
    for yy, lab in [(g1, 'GRANDPARENTS'), (g2, 'PARENTS'), (g3, 'CHILDREN')]:
        pass
    # right column: what each line carries
    rx, rw = x + 1350, w - 1350 - 30
    yy = subhead(c, rx, y0 + 26, 'WHAT PASSES DOWN A LINE', rw)
    for col, tx in [(OCHRE, "Women's line: cloth, looms and the line's woven selvage mark"),
                    (NAVY, "Men's line: tools and the colours of the herd's ear tassels"),
                    (CREAMCORD, "Both: rights to the ayllu's fields and a place in the line's niche wall"),
                    (None, 'Never: the allotted home, or day credit')]:
        if col:
            c.rect(rx, yy + 4, rx + 30, yy + 34, fill=col, outline=INK, w=2)
        else:
            c.line([(rx + 2, yy + 6), (rx + 28, yy + 32)], RED, 5, curve=False)
            c.line([(rx + 28, yy + 6), (rx + 2, yy + 32)], RED, 5, curve=False)
        yy = wrap(c, rx + 46, yy, tx, 30, rw - 46, maxlines=2, tag='line') + 12
    yy = subhead(c, rx, yy + 16, 'WHERE THE COUPLE LIVES', rw, 'I')
    yy = wrap(c, rx, yy, "The couple picks one partner's ayllu as the house ayllu, where the home is allotted (about half "
              "choose the woman's). Three generations share one court in about 4 homes in 10; 3.9 people per household.",
              30, rw, maxlines=5, tag='res') + 16
    yy = subhead(c, rx, yy + 4, "MIT'A AND THE HOUSEHOLD", rw, 'I')
    yy = wrap(c, rx, yy, "Each adult serves about 30 days on his or her OWN ayllu's roster; the turns are red knots on the "
              "one household cord, kept by the eldest woman. New parents, carers and the over-60s are credited.",
              30, rw, maxlines=5, tag='mita')
    print('panel A right column ends at', round(yy), 'kin table at', g3 + 170)
    # kin terms table along the bottom
    ty = hy1 + 16
    tx0, tx1 = x + 30, x + 1310
    c.text(tx0, ty, 'KIN TERMS', 30, True, GREY)
    badge(c, tx0 + c.tw('KIN TERMS', 30, True) + 14, ty - 3, 'A', h=36)
    c.text(tx0 + c.tw('KIN TERMS', 30, True) + 76, ty + 2, "Cusco Runa Simi: the speaker's sex changes the word", 28,
           False, GREY)
    cols = [('', 250), ('sister', 250), ('brother', 250), ('son', 280), ('daughter', 280)]
    rows = [('a woman says', ['ñaña', 'tura', 'qhari wawa', 'warmi wawa']),
            ('a man says', ['pana', 'wawqi', 'churi', 'ususi'])]
    tw_ = sum(cw for _, cw in cols)
    sc = (tx1 - tx0) / tw_
    xs = [tx0]
    for _, cw in cols:
        xs.append(xs[-1] + cw * sc)
    ry = ty + 40
    rh = 42
    c.rect(tx0, ry, tx1, ry + rh * 3, fill=(250, 246, 234), outline=INK, w=2, r=8)
    for i, (lab, _) in enumerate(cols):
        if lab:
            c.text((xs[i] + xs[i + 1]) / 2, ry + rh / 2, lab, 28, True, GREY, anchor='mm')
    for j, (who, vals) in enumerate(rows):
        yy2 = ry + rh * (j + 1)
        c.line([(tx0, yy2), (tx1, yy2)], GRID, 2, curve=False)
        c.text(xs[0] + 18, yy2 + rh / 2, who, 28, True, INK, anchor='lm')
        for i, v in enumerate(vals):
            c.text((xs[i + 1] + xs[i + 2]) / 2, yy2 + rh / 2, v, 32, False, INK, anchor='mm')
    for i in range(1, len(xs) - 1):
        c.line([(xs[i], ry + 6), (xs[i], ry + rh * 3 - 6)], GRID, 2, curve=False)
    print('kin table bottom', ry + rh * 3, 'panel bottom', y + h)


# ------------------------------------------------------------------ panel B: names
def panel_b(c, x, y, w, h):
    y0 = head(c, x, y, w, h, 'HOW A NAME IS BUILT', 'three parts, spoken, never spelled', 'I')
    cx0 = x + 30
    cw = (w - 60 - 2 * 56) / 3
    cards = [('Pillpintu', 'CHILD NAME', PURPLE, "'butterfly': given at the first haircut, about age 1; used until 15"),
             ('Illari', 'ADULT NAME', INK, "'dawn': taken at coming of age, 15; the everyday name"),
             ('Quispe', 'LINE NAME', OCHRE, "from the same-sex parent (here her mother); never changes, never a spouse's")]
    cy = y0 + 30
    ch = 254
    for i, (nm, lab, col, tx) in enumerate(cards):
        xx = cx0 + i * (cw + 56)
        c.rect(xx, cy, xx + cw, cy + ch, fill=(250, 246, 234), outline=INK, w=3, r=12)
        c.rect(xx, cy, xx + cw, cy + 46, fill=col, r=12)
        c.rect(xx, cy + 30, xx + cw, cy + 46, fill=col)
        c.text(xx + 20, cy + 24, lab, 28, True, BG if col != OCHRE else INK, anchor='lm')
        c.text(xx + cw / 2, cy + 96, nm, 60, True, INK, anchor='mm')
        wrap(c, xx + 20, cy + 136, tx, 28, cw - 40, fill=GREY, maxlines=3, tag='card ' + nm)
        if i < 2:
            c.text(xx + cw + 28, cy + ch / 2, '+', 52, True, GREY, anchor='mm')
    # as spoken
    yy = cy + ch + 28
    lx = x + 30
    lw = (w - 60) * 0.5 - 16
    yy = subhead(c, lx, yy, 'AS SPOKEN', lw, 'A')
    spoken = [('every day', 'Illari Quispe'), ('before 15', 'Pillpintu Quispe; her brother Puma Huaman'),
              ('past 40, elder, office', 'Mama Illari, Tayta Titu'), ('the Sapa Inca', 'a reign name, no line name'),
              ('court titles only', 'Qhapaq, Coya, Ñusta, Auqui')]
    for k, v in spoken:
        c.text(lx, yy, k, 28, True, GREY)
        yy2 = wrap(c, lx + 300, yy - 2, v, 30, lw - 300, maxlines=2, tag='spoken ' + k)
        yy = max(yy + 40, yy2 + 4)
    print('as spoken ends', round(yy))
    # spoken, never spelled: a household cord
    rx = x + 30 + (w - 60) * 0.5 + 16
    rw = (w - 60) * 0.5 - 16
    ry = cy + ch + 28
    ry = subhead(c, rx, ry, 'ON THE HOUSEHOLD CORD', rw, 'I')
    my = ry + 30
    ply_h(c, rx + 10, rx + rw - 10, my, 14, CREAMCORD)
    pend = [('mother', OCHRE, True), ('father', NAVY, False), ('daughter', OCHRE, False), ('son', NAVY, False)]
    pw = (rw - 40) / len(pend)
    for i, (lab, col, baby) in enumerate(pend):
        px = rx + 20 + pw * (i + 0.5) - 40
        attach(c, px, my, CREAMCORD)
        c.rect(px - 13, my + 16, px + 13, my + 34, fill=col, outline=INK, w=2)     # ayllu colour pair tab
        c.rect(px - 13, my + 34, px + 13, my + 46, fill=I.darker(col, 0.7) if col != OCHRE else RED, outline=INK, w=2)
        ply_v(c, px, my + 48, my + 170, 9, CREAMCORD)
        tassel(c, px, my + 168, CREAMCORD)
        c.text(px + 26, my + 100, lab, 28, True, INK, anchor='lm')
        if baby:
            bx = px + 2
            c.line([(bx, my + 120), (bx + 40, my + 132)], I.darker(CREAMCORD, 0.6), 4, curve=False)
            ply_v(c, bx + 44, my + 132, my + 196, 6, CREAMCORD)
            c.text(bx + 58, my + 168, 'wawa', 26, False, GREY, anchor='lm')
    yy3 = wrap(c, rx, my + 222, 'No alphabet: a person is a cream pendant (place = birth order, colour pair = own ayllu); '
               'the name is kept as recorded voice. A newborn hangs on the mother\'s pendant until the first haircut.',
               28, rw, fill=INK, maxlines=4, tag='cord note')
    print('cord note ends', round(yy3))
    # mixed and foreign families, full width
    fy = max(yy, yy3) + 18
    fy = subhead(c, lx, fy, 'MIXED AND FOREIGN FAMILIES: the line still follows the parent of the same sex', w - 60, 'I')
    mixed = [('daughter, Rimaq-Chinese mother', 'Kusi Mei Lin'),
             ('son, Mapuche father', 'Amaru Ñamku Painemal'),
             ('daughter, Mexican mother', "her mother's first surname")]
    fy0 = fy
    for k, v in mixed:
        c.text(lx, fy, k, 28, True, GREY)
        c.text(lx + 470, fy - 2, v, 30, False, INK)
        fy += 42
    fy2 = wrap(c, rx, fy0 - 2, 'Foreign residents keep their own names; in Runa Simi the line name goes last (Lin Mei '
               'is said Mei Lin). A child whose same-sex parent is foreign joins the citizen parent\'s ayllu by an '
               'adoption knot at the first haircut.', 28, rw, fill=INK, maxlines=5, tag='foreign')
    fy = max(fy, fy2)
    print('panel B ends', round(fy), 'bottom', y + h)


# ------------------------------------------------------------------ panel C: life course
STAGES = [  # (age knot or None, reader date, tag, colour, title, text)
    (0, 'age 0', 'A', 'people', 'Birth', "Upright in the ayllu birth house; the midwife's bronze ear horn; father "
     'and grandmother present'),
    (1, 'about 1', 'A', 'ritual', 'Rutuchikuy', 'First haircut and naming: each relative cuts a lock; the grandmother '
     'ties the first cream knot'),
    (6, '6 and 12', 'I', 'crops', 'School', 'Ayllu school in a sky court: garden, yupana and cords; Chinese from 12'),
    (12, 'first period', 'A', 'ritual', 'Kikuchikuy', "A girl's rite with the women of her line: a first full anacu, "
     'her own silver tupu'),
    (15, 'Qhapaq Raymi', 'AD', 'time', 'Warachikuy', 'All 15-year-olds: dawn race down Anahuarque, first sash, bronze '
     'earspools, adult name, own first knot'),
    (18, 'age 18', 'I', 'labour', 'The long turn', "Year-long mit'a turn; the vote; free to marry and found a "
     'household'),
    (24, 'median 24', 'A', 'people', 'Sirvinakuy', "Trial household in a room of one family's court, one to three "
     'years; parting without blame'),
    (28, 'median 28', 'A', 'ritual', 'Wedding', "A sandal on the bride's foot, a woven tunic for the groom, paired "
     'qiru; four hands tie one household cord'),
    (30, 'with each child', 'I', 'labour', 'Parents', "Both credited from birth to the first haircut, on a three-day "
     'trade week; grandparents keep the small ones'),
    (60, 'age 60', 'I', 'people', 'Elder', 'Exempt and credited for life: assembly and court, coca reading, the '
     'household cord, teaching'),
    (79, 'about 79', 'A', 'earth', 'Death', "Night wake with pichqa; the seated bundle to the line's niche wall; "
     'washing on day five; black for a year'),
    (None, 'November', 'A', 'time', 'Aya Marcay', 'Meals with the dead at the niche walls; after four '
     'generations they join the founder'),
]
GRADES = [('wawa', '0-1', 'in the cradle'), ('lluqaq', '1-5', 'crawling'), ('pukllaq', '5-9', 'playing'),
          ('pawau pallaq, tuqllaq', '9-12', 'flower-gatherer, bird-trapper'), ('sipas, maqta', '12-18', 'young woman, young man'),
          ('hatun runa', '18-60', 'full adult householder'), ('paya, machu', '60-80', 'elders'),
          ('puñuq', '80 +', 'sleeping elders')]


def knot_age(c, x, y, age, size=18):
    pen = I.Pen(c.im, K)
    hh = I.numeral_height(age, size)
    c.rect(x - size * 0.75, y - 7, x + size * 0.75, y + hh + 7, fill=(46, 40, 34), r=6)
    I.numeral(pen, x, y, age, col=CREAM, size=size)
    return hh + 14


def panel_c(c, x, y, w, h):
    y0 = head(c, x, y, w, h, 'THE LIFE COURSE', 'rites on one cord; age is counted in solstices, everyone adds a year '
              'at Inti Raymi')
    LX, RX = x + 40, x + w - 40
    yc = y0 + 52
    ply_h(c, LX, RX - 40, yc, 22, CREAMCORD)
    c.circle(LX, yc, 15, fill=INK)
    c.poly([(RX - 46, yc - 26), (RX - 6, yc), (RX - 46, yc + 26)], fill=CREAMCORD, outline=INK, w=3)
    n = len(STAGES)
    slot = (RX - LX - 60) / n
    xs = [LX + 30 + slot * (i + 0.5) for i in range(n)]
    LHc = 38
    t1 = yc + 140
    t2 = t1 + 52 + 3 * LHc + 12
    gap = 30
    for i, (age, date, tag, ck, ttl, text) in enumerate(STAGES):
        xx = xs[i]
        col = COL[ck]
        tier = t1 if i % 2 == 0 else t2
        ply_v(c, xx, yc, tier - 30, 9, col)
        attach(c, xx, yc, col)
        if age is not None:
            knot_age(c, xx, yc + 24, age)
        tassel(c, xx, tier - 32, col)
        lb = xs[i - 1] + gap if i > 0 else LX - 10
        rb = xs[i + 1] - gap if i < n - 1 else RX + 10
        lb, rb = max(lb, xx - slot + gap), min(rb, xx + slot - gap)
        bw = badge(c, lb, tier, tag)
        c.text(lb + bw + 12, tier + 20, ttl, 34, True, INK, anchor='lm')
        dx = lb + bw + 12 + c.tw(ttl, 34, True) + 16
        c.text(dx, tier + 21, date, 28, True, GREY, anchor='lm')
        if dx + c.tw(date, 28, True) > rb:
            OVER.append('title ' + ttl)
        wrap(c, lb, tier + 50, text, 30, rb - lb, lh=LHc / 30, maxlines=3, tag=ttl)
    print('life course labels end at', t2 + 50 + 3 * LHc)
    # age grades
    gy = t2 + 50 + 3 * LHc + 26
    gh = 84
    c.text(LX, gy, 'AGE GRADES', 28, True, GREY)
    badge(c, LX + c.tw('AGE GRADES', 28, True) + 14, gy - 4, 'A', h=34)
    c.text(LX + c.tw('AGE GRADES', 28, True) + 76, gy, "after Guaman Poma's ten 'streets' (1615); the 2035 ages are "
           'invented', 28, False, GREY)
    by = gy + 42
    sw = (RX - LX) / len(GRADES)
    for i, (term, ages, gloss) in enumerate(GRADES):
        bx = LX + i * sw
        fill = mix(PANEL, OCHRE, 0.08 + 0.05 * i) if i != 5 else mix(PANEL, RED, 0.16)
        c.rect(bx + 3, by, bx + sw - 3, by + gh, fill=fill, outline=INK, w=2, r=8)
        c.text(bx + 18, by + 25, term, 30, True, INK, anchor='lm')
        c.text(bx + sw - 18, by + 25, ages, 30, True, GREY, anchor='rm')
        c.text(bx + 18, by + 61, gloss, 28, False, GREY, anchor='lm')
        if c.tw(term, 30, True) + c.tw(ages, 30, True) + 50 > sw or c.tw(gloss, 28) + 30 > sw:
            OVER.append('grade ' + term)
    c.text(LX, by + gh + 22, 'Sources for the attested rites and terms: Garcilaso (1609), Molina (c. 1575), Cobo (1653) and '
           'Guaman Poma (1615); Lounsbury and Zuidema on parallel descent; Silverblatt (1987). Runa Simi spellings await '
           'a Quechua consultant.', 28, False, GREY)
    print('age grades bottom', by + gh, 'panel bottom', y + h)


# ------------------------------------------------------------------ board
def build():
    c = Canvas(BG, 'arial')
    title(c)
    ax, ay, aw, ah = 40, 226, 1990, 1040
    panel_a(c, ax, ay, aw, ah)
    bx = ax + aw + 20
    panel_b(c, bx, ay, 3800 - bx, ah)
    panel_c(c, 40, ay + ah + 20, 3760, 2140 - (ay + ah + 20) - 10)
    c.rect(0, H - 16, W, H, fill=INK)
    out = c.im.resize((W, H), Image.LANCZOS)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    out.convert('RGB').save(OUT, quality=92)
    print('saved', OUT)
    if OVER:
        print('OVERFLOWS:', *OVER, sep='\n  ')


if __name__ == '__main__':
    build()
