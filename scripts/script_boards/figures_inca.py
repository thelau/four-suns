"""Historical figures plate, Tawantinsuyu (Inca). Code-drawn, 3840x2160 (text allowed: it is code, not a render).

As the canon asks (content/worlds/inca/sections/notables.md, to_make): one main cord from about 1200 to 2035 with a pendant
for each person hanging at their date, coloured by role (ochre rulers, red generals and defence, cream civic life, navy
engineering and water, purple ritual and the arts, wine trade and the sea); lives known from the chronicles above the
cord, lives of this world after 1532 below it; the fork at Cajamarca marked by a single knot; names and dates in type.
Source of every name, date and role: docs/canon/inca.md, "Historical figures (24 entries ...)", cross-checked with
docs/canon/inca-timeline.md. Badges as on the divergence plate: A attested, AD real person whose life after the fork is
this world's, I invented. Role colours confirmed by the Inca keeper, 10 Nov 2026 (Minchançaman moved to the coast and sea).
Engine: figures_common.py. Look and cord drawing: divergence_inca.py.
Output: renders/current/inca/figures.jpg
Run: python scripts/script_boards/figures_inca.py
"""
import os

from figures_common import Fig
import figures_common as F
from divergence_inca import (Canvas, mix, I, RED, WINE, OCHRE, INK, CREAM, NAVY, PURPLE, BG, PANEL, GREY, GRID,
                             CREAMCORD, GL, ply_h, ply_v, badge)

OUT = os.path.join(F.ROOT, 'renders', 'current', 'inca', 'figures.jpg')
TP = 1532.875          # 16 November 1532, Cajamarca (Pizarro arrives on the 15th; the refused meeting is the 16th)

ROLE = {'ruler': OCHRE, 'defence': RED, 'civic': CREAMCORD, 'water': NAVY, 'ritual': PURPLE, 'sea': WINE}
ROLE_KEY = [('ruler', 'rulers'), ('defence', 'generals, defence'), ('civic', 'civic life'),
            ('water', 'engineering, water'), ('ritual', 'ritual, the arts'), ('sea', 'trade, the sea')]

FIGS = [
    # lives known from the chronicles (regnal dates after Rowe, debated)
    Fig('Manco Capac and Mama Ocllo', 'c. 1200, by legend', 'the founders of Qosqo', 'A', rng=(1194, 1206),
        fuzzy=True, role_c='ruler'),
    Fig('Pachacuti', 'r. 1438-1471', 'beats the Chanka in 1438 and rebuilds Qosqo', 'A', 1438, span=(1438, 1471),
        role_c='ruler'),
    Fig('Minchançaman', 'c. 1470', 'last king of Chimor, taken to Qosqo; root of Rimaq\'s crafts', 'A', 1470,
        role_c='sea'),      # a coastal king: grouped with the coast and sea (notables.md), not a Sapa Inca
    Fig('Topa Inca Yupanqui', 'r. 1471-1493', 'takes Chimor and pushes south toward the Maule', 'A', 1471,
        span=(1471, 1493), role_c='ruler'),
    Fig('Huayna Capac', 'r. 1493-c. 1527', 'holds the Angasmayo frontier; dies of smallpox', 'A', 1493,
        span=(1493, 1527), role_c='ruler'),
    Fig('Huascar', 'r. 1527-1532, d. c. 1550', 'taken prisoner in 1532; here kept alive, his line a panaca', 'AD',
        1527, span=(1527, 1550), role_c='ruler'),
    Fig('Quizquiz and Challcuchimac', '1532', 'Atahualpa\'s generals; Challcuchimac shadows Pizarro to the coast',
        'AD', 1532.3, role_c='defence'),
    Fig('Francisco Pizarro', '1532, d. 1540s', 'reaches Cajamarca with 168 men; here he returns to Panama', 'AD',
        1532.8, role_c='defence'),
    Fig('Atahualpa', 'c. 1500-1561', 'refuses to meet Pizarro in the plaza; Sapa Inca from 1533', 'AD', 1533,
        span=(1500, 1561), role_c='ruler'),
    Fig('Manco Inca', '1540s', 'son of Huayna Capac; the first Inca master of horse', 'AD', rng=(1540, 1549),
        role_c='defence'),
    # lives of this world after 1532
    Fig('Kusi Waman', '1545', 'huacacamayoc; negotiates the first bounded consent at Putuqsi', 'I', 1545,
        role_c='ritual'),
    Fig('Mama Wayta Quispe', '1558', 'tambo keeper; closes the roads in the epidemic, begins the cord memorial', 'I',
        1558, role_c='civic'),
    Fig('Chen Bao', '1574', 'Canton shipwright; builds the first ocean junks at Rimaq', 'I', 1574, role_c='sea'),
    Fig('Sumaq Amaru and lonko Pangi Lef', '1814', 'tie the first Maule Cord', 'I', 1814, role_c='civic'),
    Fig('Yaku Pari', '1824', 'tunnel master; first tool steel made in quantity', 'I', 1824, role_c='water'),
    Fig('Illa Tupaq', '1864', 'engineer of the first mountain railway', 'I', 1864, role_c='water'),
    Fig('Paqari Rimay Apaza', '1911', 'pleader of the Huanta case; carries the abolition of the death penalty', 'I',
        1911, role_c='civic'),
    Fig('Mama Urpi Sisa Condori', '1924', 'drafts the Household Cord', 'I', 1924, role_c='civic'),
    Fig('Titu Waman Rimay', '1953', 'first envoy to China', 'I', 1953, role_c='sea'),
    Fig('Mama Killa Wayra', '1984', 'founds the National Siku Orchestra', 'I', 1984, role_c='ritual'),
    Fig('Yawar Titu', 'Sapa Inca since 2009', 'the 21st reign since 1533', 'I', 2009, span=(2009, 2035),
        role_c='ruler'),
    Fig('Wayra Cusi Huaman', '2030', 'chief auditor; frames the knot-giver rule', 'I', 2030, role_c='civic'),
    Fig('Sisa Amaru Mamani', '2031', 'relay anchor; wins the Four Quarters relay at the Compact Games', 'I', 2031,
        role_c='civic'),
    Fig('Chaska Illari Quispe and Nina Quyllur Mamani', '2035', 'Inkap rantin; Minister of the Mountain Consent', 'I',
        2035, role_c='ruler'),
]
assert len(FIGS) == 24
N_REAL = sum(f.status != 'I' for f in FIGS)

AXIS = F.Axis([(1180, 250), (1420, 620), (1533, 1880), (1600, 2160), (1800, 2520), (1900, 2860), (2035, 3740)])
TICKS = [1200, 1300, 1400, 1450, 1500, 1550, 1600, 1700, 1800, 1850, 1900, 1950, 2000, 2035]
AXIS_H = 96              # tick strip (46) above the main cord


def rc(f):
    return ROLE[f.kw['role_c']]


def dk(col):
    return I.darker(col, 0.55)


def marker(c, x, y, f, r=17):
    col = rc(f)
    if f.status == 'A':
        c.circle(x, y, r, fill=col, outline=INK, w=3)
    elif f.status == 'AD':
        c.circle(x, y, r, fill=PANEL, outline=INK, w=3)
        c.d.pieslice([c.s(x - r), c.s(y - r), c.s(x + r), c.s(y + r)], 90, 270, fill=col)
        c.circle(x, y, r, outline=INK, w=3)
    else:
        c.circle(x, y, r + 2, fill=INK)
        c.circle(x, y, r - 1, fill=col)
        c.circle(x, y, r - 8, fill=PANEL)


def leader(c, x, edge, yy, f):
    """A plied pendant in the role colour, from the main cord to the person's row."""
    cord_y = edge + 70 if yy < edge else edge - 26     # the cord runs 70 px under the top of the axis strip
    a, b = sorted((yy, cord_y))
    ply_v(c, x, a, b, 9, rc(f))


AX = {}


def axis_fn(c, T, cfg, ay0, ay1):
    X = cfg['axis']
    AX['cord'] = ay0 + 70
    x0 = X(1180) - 24
    c.rect(x0, ay0, F.AX_R + 20, ay0 + 46, fill=INK, r=10)
    for t in TICKS:
        x = X(t)
        c.text(x, ay0 + 23, str(t), 30, True, CREAM, anchor='mm')
    xt = X(TP)
    cy = AX['cord']
    ply_h(c, x0, xt, cy, 22, CREAMCORD)            # the chronicle years: a cream cord
    ply_h(c, xt, F.AX_R + 20, cy, 22, RED)         # this world: the red cord, as on the divergence plate
    c.circle(x0, cy, 14, fill=INK)
    for f in FIGS:                                  # the half-hitch where each pendant hangs
        x = X(f.pos)
        c.circle(x, cy + 1, 12, fill=dk(rc(f)))
        c.circle(x, cy + 1, 8, fill=rc(f))
    # the fork: one single knot on the cord
    c.rect(xt - 22, cy - 30, xt + 22, cy + 30, fill=(46, 40, 34), outline=INK, w=3, r=20)
    for dy in (-14, 0, 14):
        c.line([(xt - 15, cy + dy + 6), (xt + 15, cy + dy - 6)], CREAMCORD, 4, curve=False)


def prefix_w(c, f):
    return (64 if f.status == 'AD' else 46) + 14


def prefix(c, x, y, f):
    badge(c, x, y - 19, f.status)


T = dict(
    ink=INK, grey=GREY, panel=PANEL, grid=GRID, accent=RED, flag_txt=CREAM,
    lane_up=mix(PANEL, OCHRE, 0.10), lane_down=PANEL,
    tab_up=INK, tab_down=RED, tab_txt=BG,
    when_col=lambda f: WINE, mark_col=lambda f: dk(rc(f)) if f.kw['role_c'] == 'civic' else rc(f),
    mark_col_up=OCHRE,
    marker=marker, tp_marker=lambda c, x, y: None, leader=leader, axis_fn=axis_fn,
    prefix_w=prefix_w, prefix=prefix,
)


def header(c):
    c.rect(0, 0, F.W, 22, fill=INK)
    c.put(os.path.join(GL, 'T19_khipu.png'), 56, 50, 136, 136)
    c.text(222, 96, 'HISTORICAL FIGURES', 88, True, INK, anchor='lm')
    c.text(226, 162, f'Tawantinsuyu, c. 1200 to 2035: {len(FIGS)} people as pendants on one cord', 34, False, GREY,
           anchor='lm')
    kx = 1560
    xx = kx
    for tg, lab in (('A', 'attested in our history'), ('AD', 'real person; life after 16 November 1532 is this world\'s'),
                    ('I', 'invented for this world')):
        bw = badge(c, xx, 52, tg)
        c.text(xx + bw + 14, 71, lab, 32, False, INK, anchor='lm')
        xx += bw + 14 + c.tw(lab, 32) + 44
    xx = kx
    c.text(xx, 140, 'PENDANT COLOUR', 28, True, GREY, anchor='lm')
    xx += c.tw('PENDANT COLOUR', 28, True) + 30
    for k, lab in ROLE_KEY:
        c.rect(xx, 126, xx + 28, 154, fill=ROLE[k], outline=INK, w=2)
        c.text(xx + 40, 140, lab, 32, False, INK, anchor='lm')
        xx += 40 + c.tw(lab, 32) + 36
    assert xx < F.W - 20, xx
    # the other two marks, under the subtitle
    xx = 228
    F.diamond(c, xx + 14, 210, 13, PANEL, OCHRE, 4)
    c.text(xx + 40, 210, 'no exact year (legend)', 32, False, INK, anchor='lm')
    xx += 40 + c.tw('no exact year (legend)', 32) + 44
    c.rect(xx, 205, xx + 36, 215, fill=mix(OCHRE, PANEL, 0.55), r=5)
    c.text(xx + 50, 210, 'reign or life years', 32, False, INK, anchor='lm')


def build():
    c = Canvas(BG, 'arial')
    header(c)
    cfg = dict(
        axis=AXIS, ticks=TICKS, tp=TP, axis_from=1180, axis_h=AXIS_H,
        tp_flag='TURNING POINT, 16 NOVEMBER 1532: Atahualpa refuses to meet Pizarro at Cajamarca',
        tabs=(('THE CHRONICLES', f'{N_REAL} real people'), ('THIS WORLD', f'{len(FIGS) - N_REAL} invented people')),
    )
    F.build_plate(c, T, FIGS, cfg)
    c.text(44, 2082, 'Each pendant hangs at the year that defines the person. Regnal dates before 1532 come from colonial '
           'sources and are debated. Source: the Inca canon, Historical figures. No faces are shown.', 28, False, GREY,
           anchor='lm')
    c.rect(0, F.H - 16, F.W, F.H, fill=INK)
    F.save_jpg(c, OUT)


if __name__ == '__main__':
    build()
