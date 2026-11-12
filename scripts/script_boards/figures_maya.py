"""Historical figures plate, the Maya League. Code-drawn, 3840x2160 (text allowed: it is code, not a render).

As the canon asks (content/worlds/maya/sections/notables.md, to_make): a drawn timeline from 603 to 2035 with all
twenty-four figures, each a dated name line with one object for their role (a mat and headband for rulers and office
holders, a brush for scribes and scholars, a ball ring for the player, a jar for midwife and water keepers; a round
shield is added here for the three war leaders) and the emblem of their city where the canon's glyph kit has one
(Chichén, Nojpetén, Q'umarkaj, Kusamil); no faces.
Source of every name, date and role: docs/canon/maya.md, "Historical figures" (14 [A] to 1546, 10 [I]), cross-checked
with content/worlds/maya/sections/notables.md and docs/canon/maya-timeline.md.
Pills as on the divergence plate: A attested, AD real person whose life after 1546 is this world's, I invented.
Engine: figures_common.py. Look: divergence_maya.py (plates_maya_common).
Output: renders/current/maya/figures.jpg
Run: python scripts/script_boards/figures_maya.py
"""
import math

from plates_maya_common import (Canvas, mix, TURQ, RED, INDIGO, CREAM, MAIZE, JADE, INK, GREY, PANEL, GRID,
                                title_band, footer, save, sign)
import figures_common as F
from figures_common import Fig

TP = 1546.5           # 1546: the Xiu and the Pech change sides; the conquest fails
STONE = (150, 140, 124)
CLAY = (176, 92, 52)
TAGS = {'A': (INDIGO, CREAM), 'AD': (MAIZE, INK), 'I': (RED, CREAM)}

FIGS = [
    # our history (lives as known; AD: after 1546 the life is this world's)
    Fig('K\'inich Janaab\' Pakal', 'Palenque, 603-683', 'king from 615; the model of a long reign in stone', 'A', 615,
        span=(603, 683), obj='mat'),
    Fig('Yuknoom Ch\'een II', 'Calakmul, r. 636-686', 'built the widest alliance of the Classic', 'A', 636,
        span=(636, 686), obj='mat'),
    Fig('Lady Six Sky', 'Naranjo, from 682, d. 741', 'Ix Wak Chanil Ajaw; ruled Naranjo for her young son and led its wars',
        'A', 682, span=(682, 741), obj='mat'),
    Fig('K\'ak\'upakal', 'Chichén Itzá, about 869-890', 'lord of Chichén, named in its inscriptions', 'A',
        rng=(869, 890), obj='mat', emblem='emblem_chichen'),
    Fig('Hunac Ceel', 'late 1100s, by tradition', 'Mayapán lord who survived the Sacred Cenote and broke Chichén\'s rule',
        'A', rng=(1150, 1200), fuzzy=True, obj='mat'),
    Fig('Ah Xupan Xiu', 'Mayapán, about 1441', 'led the rising that ended Cocom rule', 'A', 1441, obj='mat'),
    Fig('Gonzalo Guerrero', 'Chetumal, 1511-1536', 'shipwrecked Spaniard who married there and fought for the Maya',
        'A', 1511, span=(1511, 1536), obj='shield'),
    Fig('Tekun Umam', 'K\'iche\', 1524', 'hero said to have fallen at Xelajú fighting Alvarado', 'A', 1524,
        obj='shield'),
    Fig('Kan Ek\'', 'Nojpetén, 1525', 'Itza king who received Cortés; his title still names the ruler', 'A', 1525,
        obj='mat', emblem='emblem_nojpeten'),
    Fig('Kaji\' Imox', 'Iximche\', d. 1540', 'Kaqchikel king, Alvarado\'s ally and then his enemy', 'A', 1540, obj='mat'),
    Fig('Ah Kukum Xiu', 'Maní, 1542 and 1546', 'made terms with Montejo, then broke with him', 'AD', 1546, obj='mat'),
    Fig('Ah Nakuk Pech', 'Chac Xulub Chen, 1546', 'changed sides with the Xiu; wrote the chronicle', 'AD', 1546.2,
        obj='brush'),
    Fig('Nachi Cocom', 'Sotuta, 1547', 'sealed the peace of 1547 by marriage', 'AD', 1547, obj='mat'),
    Fig('Gaspar Antonio Chi', 'Maní, c. 1531-1610', 'scribe of the 1557 charter; first keeper of the library', 'AD',
        1557, span=(1531, 1610), obj='brush'),
    # invented for this world
    Fig('Wuqub\' Kej', 'Q\'umarkaj, fl. 1554-1570', 'ajpop; rebuilt Q\'umarkaj after the 1559 truce', 'I', 1559,
        span=(1554, 1570), obj='mat', emblem='emblem_qumarkaj'),
    Fig('Aj Kan Chel', 'fl. 1680s', 'nakom of the coast; broke the pirate raids on Champotón', 'I', rng=(1680, 1689),
        obj='shield'),
    Fig('Ix Muuch Kú', 'Kusamil, fl. 1720s', 'midwife; brought variolation from the Atlantic ships', 'I',
        rng=(1720, 1729), obj='jar', emblem='emblem_kusamil'),
    Fig('Ix Yaxk\'in Cupul', '1801-1879', 'head of the Mat of Envoys; made the Grijalva Accord of 1853', 'I', 1853,
        span=(1801, 1879), obj='mat'),
    Fig('Ix Ek\' Chi', '1888-1961', 'astronomer-scribe at Maní; revived the Long Count in the 1920s', 'I',
        rng=(1920, 1929), span=(1888, 1961), obj='brush'),
    Fig('Aj K\'in Uc', '1921-2004', 'architect of the first broad towers of the 1960s', 'I', rng=(1960, 1969),
        span=(1921, 2004), obj='brush'),
    Fig('Ix Sak Ha\' Pat', '1949-2027', 'hydrologist; first chair of the Aquifer Commission, 2004', 'I', 2004,
        span=(1949, 2027), obj='jar'),
    Fig('Ix Sak Nikte\' Chel Kan', 'b. 1974', "jo'olpop: speaker of the council from 7 Sep 2032", 'I', 2032,
        span=(1974, 2035), obj='mat'),
    Fig('Aj Chuwen May', 'b. 1988', 'pitz player, twice League champion; coach at Kanasín', 'I', 1988,
        span=(1988, 2035), obj='ring'),
    Fig('Ix Yaxche\' Xiu', 'b. 1981', 'Aquifer Commission chair in the drought year 2035', 'I', 2035,
        span=(1981, 2035), obj='jar'),
]
assert len(FIGS) == 24
N_REAL = sum(f.status != 'I' for f in FIGS)

AXIS = F.Axis([(590, 240), (900, 760), (1100, 900), (1430, 1180), (1505, 1360), (1560, 1980), (1700, 2360),
               (1900, 2900), (2035, 3740)])
TICKS = [600, 700, 800, 900, 1100, 1300, 1450, 1500, 1525, 1600, 1700, 1800, 1900, 1950, 2000, 2035]


# ------------------------------------------------------------------ role objects (code-drawn, 44 px)
def obj_mat(c, cx, cy, s=44):
    x0, y0 = cx - s / 2, cy - s / 2 + 6
    c.rect(x0, y0, x0 + s, y0 + s - 6, fill=MAIZE, outline=INK, w=2)
    n = 4
    for i in range(n):
        for j in range(n):
            if (i + j) % 2:
                w_, h_ = s / n, (s - 6) / n
                c.rect(x0 + i * w_ + 2, y0 + j * h_ + 2, x0 + (i + 1) * w_ - 2, y0 + (j + 1) * h_ - 2,
                       fill=mix(MAIZE, INK, 0.45))
    c.rect(x0 - 2, y0 - 8, x0 + s + 2, y0 - 1, fill=JADE, outline=INK, w=1.5)       # the headband


def obj_brush(c, cx, cy, s=44):
    """A scribe's brush: wooden handle, ink-dark binding, a swelling tuft that tapers to a point (not an arrowhead)."""
    a = math.radians(-50)
    L = s * 0.62
    ux, uy = math.cos(a), math.sin(a)
    nx, ny = -uy, ux
    p0 = (cx - L * ux, cy - L * uy)
    p1 = (cx + L * 0.30 * ux, cy + L * 0.30 * uy)
    c.line([p0, p1], CLAY, 5, curve=False)
    q = (p1[0] + 5 * ux, p1[1] + 5 * uy)
    c.line([p1, q], INK, 7, curve=False)                                               # the binding
    tip = (cx + L * 1.0 * ux, cy + L * 1.0 * uy)
    mid = (q[0] + (tip[0] - q[0]) * 0.38, q[1] + (tip[1] - q[1]) * 0.38)
    c.poly([(q[0] + nx * 3, q[1] + ny * 3), (mid[0] + nx * 5.5, mid[1] + ny * 5.5), tip,
            (mid[0] - nx * 5.5, mid[1] - ny * 5.5), (q[0] - nx * 3, q[1] - ny * 3)], fill=INK)


def obj_ring(c, cx, cy, s=44):
    c.rect(cx - s / 2, cy - 5, cx - s / 2 + 12, cy + 5, fill=STONE, outline=INK, w=2)
    c.circle(cx + 4, cy, s * 0.42, fill=STONE, outline=INK, w=2)
    c.circle(cx + 4, cy, s * 0.20, fill=PANEL, outline=INK, w=2)


def obj_jar(c, cx, cy, s=44):
    r = s * 0.36
    c.circle(cx, cy + 6, r, fill=CLAY, outline=INK, w=2)
    c.rect(cx - 8, cy - s / 2 + 2, cx + 8, cy - 6, fill=CLAY, outline=INK, w=2)
    c.rect(cx - 12, cy - s / 2, cx + 12, cy - s / 2 + 6, fill=CLAY, outline=INK, w=2)


def obj_shield(c, cx, cy, s=44):
    """A Maya round shield (pakal): hide disc with a ring and a feather fringe below; no cross (it would read as a
    Christian or Red Cross sign)."""
    r = s * 0.40
    cy -= 3
    for deg in (35, 62, 90, 118, 145):                                                 # feather fringe
        t = math.radians(deg)
        bx, by = cx + r * 0.85 * math.cos(t), cy + r * 0.85 * math.sin(t)
        ex, ey = cx + (r + 9) * math.cos(t), cy + (r + 9) * math.sin(t)
        c.line([(bx, by), (ex, ey)], JADE, 5, curve=False)
    c.circle(cx, cy, r, fill=(204, 168, 116), outline=INK, w=3)
    for k in range(5):                                                                 # studs on the hide, no target rings
        t = math.radians(-90 + 72 * k)
        c.circle(cx + r * 0.52 * math.cos(t), cy + r * 0.52 * math.sin(t), 2.6, fill=INK)


OBJ = {'mat': obj_mat, 'brush': obj_brush, 'ring': obj_ring, 'jar': obj_jar, 'shield': obj_shield}


def pill(c, x, y, tag):
    bg, fg = TAGS[tag]
    c.rect(x, y - 19, x + 70, y + 19, fill=bg, outline=INK, w=2, r=19)
    c.text(x + 35, y, tag, 26, True, fg, anchor='mm')


def prefix_w(c, f):
    return 70 + 14 + 48 + 12 + (68 if 'emblem' in f.kw else 0)


def prefix(c, x, y, f):
    pill(c, x, y, f.status)
    OBJ[f.kw['obj']](c, x + 84 + 24, y)
    if 'emblem' in f.kw:
        sign(c, f.kw['emblem'], x + 84 + 58, y - 30, 60, 60, INDIGO)


def marker(c, x, y, f, r=16):
    tag = getattr(f, 'status', f)
    if tag == 'A':
        c.circle(x, y, r, fill=INDIGO, outline=INK, w=3)
    elif tag == 'AD':
        c.circle(x, y, r, fill=PANEL, outline=INK, w=3)
        c.d.pieslice([c.s(x - r), c.s(y - r), c.s(x + r), c.s(y + r)], 90, 270, fill=INDIGO)
        c.circle(x, y, r, outline=INK, w=3)
    else:
        c.circle(x, y, r, fill=PANEL, outline=RED, w=5)


def tp_marker(c, x, y):
    c.circle(x, y, 30, fill=RED, outline=INK, w=4)
    c.circle(x, y, 10, fill=CREAM)


T = dict(
    ink=INK, grey=GREY, panel=PANEL, grid=GRID, accent=RED, flag_txt=CREAM,
    lane_up=mix(PANEL, INDIGO, 0.06), lane_down=PANEL,
    tab_up=INDIGO, tab_down=RED, tab_txt=CREAM, axis=INDIGO, axis_txt=CREAM,
    when_col=lambda f: INDIGO if f.status != 'I' else RED,
    mark_col=lambda f: INDIGO if f.status != 'I' else RED, mark_col_up=INDIGO,
    marker=marker, tp_marker=tp_marker, leader=F.thin_leader(mix(GRID, INK, 0.25)),
    prefix_w=prefix_w, prefix=prefix,
)


def header(c):
    title_band(c, 'huun', 'HISTORICAL FIGURES', f'Maya League, 603 to 2035: {len(FIGS)} people, each with one object for '
               'their role')
    x = 2020
    for tag, lab in (('A', 'attested in our history'), ('AD', 'real person; life after 1546 is this world\'s'),
                     ('I', 'invented for this world')):
        pill(c, x, 82, tag)
        c.text(x + 84, 82, lab, 32, False, INK, anchor='lm')
        x += 84 + c.tw(lab, 32) + 40
    x = 2020
    for k, lab in (('mat', 'mat and headband: ruler, office'), ('brush', 'brush: scribe'), ('ring', 'ball ring: player'),
                   ('jar', 'jar: midwife, water'), ('shield', 'shield: war leader')):
        OBJ[k](c, x + 22, 150)
        c.text(x + 54, 150, lab, 30, False, INK, anchor='lm')
        x += 54 + c.tw(lab, 30) + 34
    assert x < F.W, x


def build():
    c = Canvas(CREAM, 'arial')
    header(c)
    cfg = dict(
        axis=AXIS, ticks=TICKS, tp=TP, axis_from=590,
        tp_flag='TURNING POINT, 1546: the Xiu and the Pech change sides and the conquest fails',
        tabs=(('OUR HISTORY', f'{N_REAL} real people'), ('THIS WORLD', f'{len(FIGS) - N_REAL} invented people')),
    )
    F.build_plate(c, T, FIGS, cfg)
    foot = ('Source: the Maya canon, Historical figures. Marks: the defining year; bars: life or reign; '
            'brackets: a span with no exact year (dashed, with a diamond, when uncertain); emblem glyph: the person\'s '
            'city, where the kit has one. No faces.')
    from plates_maya_common import SMALL
    assert 60 + c.tw(foot, SMALL) <= F.W - 40, c.tw(foot, SMALL)
    footer(c, foot)
    save(c, 'figures')


if __name__ == '__main__':
    build()
