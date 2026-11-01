"""Divergence plate (section: history), Maya League. Code-drawn, 3840x2160.

Lane 1: our history to the 1540s (all ATTESTED). Lane 2: the fork of 1546 and the road our world took (grey).
Lanes 3-4: the League's chain of consequences to 2035, each entry tagged A / AD / I as in the canon.
Data: docs/canon/maya-timeline.md sections 1-2 (its rulings win); treaty years and the 1911 clash from
canon/maya/factbook.md and the Geopolitics section of docs/canon/maya.md. Run: python scripts/script_boards/divergence_maya.py
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from plates_maya_common import (Canvas, mix, TURQ, RED, INDIGO, CREAM, MAIZE, JADE, INK, GREY, PANEL, GRID,  # noqa
                                title_band, panel, footer, save, para, wrap, arrow, BODY, SMALL)

TAGS = {'A': (INDIGO, CREAM), 'AD': (MAIZE, INK), 'I': (RED, CREAM), 'g': (mix(GREY, PANEL, 0.25), CREAM)}
FADE = mix(GREY, PANEL, 0.1)

# ------------------------------------------------------------------ canon (maya-timeline.md section 1, all ATTESTED)
BEFORE = [
    ('A', 'c. 1000 BCE-150 CE', 'Preclassic cities (Nakbe, El Mirador); the 260- and 365-day counts; the Long Count begins.'),
    ('A', '250-800', 'Classic kingdoms: Tikal, Calakmul, Cobá, Palenque; some ruled by women (Lady Six Sky); sacbeob link towns.'),
    ('A', '800-950', 'Terminal Classic collapse after multi-decade droughts; the southern cities empty.'),
    ('A', '900-1200', 'Chichén Itzá at its peak: the Castillo, the Caracol, the Sacred Cenote.'),
    ('A', 'c. 1220-1441', 'Mayapán rules the north by multepal, "joint rule": lords seated together.'),
    ('A', 'c. 1441', 'The Xiu overthrow the Cocom; Mayapán falls; the north splits into 16 to 18 provinces.'),
    ('A', '1510s-1520', 'Mayacimil, the "easy death" pestilence; smallpox reaches the peninsula by 1520.'),
    ('A', '1517-1519', 'Hernández de Córdoba beaten at Champotón; Grijalva; Cortés at Cozumel.'),
    ('A', '1519-1524', 'Cortés takes Tenochtitlan (1521); Alvarado takes Q\'umarkaj and Iximche\' (1524).'),
    ('A', '1527-1535', 'Montejo the Elder lands; Maya resistance pushes him out of the peninsula.'),
    ('A', '1536', 'The Cocom kill Xiu pilgrims at Otzmal, on the road to the Sacred Cenote.'),
    ('A', '1540-1542', 'Campeche founded; Mérida founded on T\'Hó (6 Jan 1542); the Xiu submit. Alvarado dies (1541).'),
    ('A', '1543-1546', 'Valladolid founded; the Pachecos in Uaymil and Chetumal; the Great Maya Revolt rises (1546).'),
]
# our world's road after 1546 (ATTESTED, not taken in this universe)
OURS = [
    ('1547', 'The revolt is crushed: the conquest succeeds.'),
    ('1557', 'Maní land treaty and map.'),
    ('1562', 'Landa burns about 27 codices at Maní; four screenfolds survive.'),
    ('1697', 'Nojpetén falls, the last free kingdom.'),
    ('1847', 'The Caste War begins.'),
]
FORK = ('In 1546 the eastern revolt holds. The northern kingdoms (Pech, Xiu, Cocom, Chel, Cupul) have fought Montejo '
        'for two decades; here the Xiu and Pech, who came to terms in 1542, break with him and join the revolt, and the '
        'Otzmal feud is settled by marriage and a council. Short of '
        'men, water and gold (the north has no rivers; wells and cenotes are guarded), the Spanish retreat to Campeche, '
        'then to Tabasco.')
# the League's chain (maya-timeline.md section 2; treaty years from factbook.md / maya.md Geopolitics)
CHAIN_1 = [
    ('I', '1546-1547', 'The five houses seat a joint council on a woven mat: the multepal rebuilt, meeting at Ichkaansiho\'.'),
    ('I', '1550s', 'After Alvarado\'s death the highland revolts succeed: Q\'umarkaj rebuilt, Iximche\' joins; Verapaz joins without war.'),
    ('AD', '1557', 'The Maní land treaty becomes the League\'s first charter; Maní keeps the library.'),
    ('I', '1562', 'The burning never happens: the codices, the Chilam Balam books and the Ritual of the Bacabs survive.'),
    ('I', '1570s-1700s', 'No encomienda, no missions, no Inquisition; no cross, saint or candle enters Maya religion.'),
    ('AD', '1600s', 'Raiders harass the coast; the League builds coast guards and trades with all. Nojpetén never falls.'),
    ('I', '1700s', 'Variolation, then vaccination, reach the League through Kusamil.'),
    ('AD', '1821', 'New Spain becomes Mexico; the League keeps the Grijalva boundary (accord 1853).'),
    ('I', '1847', 'No Caste War: no haciendas to rise against; henequen stays a smallholder crop.'),
]
CHAIN_2 = [
    ('I', '1900s', 'Cities grow by sea trade, salt and cacao; cremation replaces burial to keep graves out of the aquifer.'),
    ('I', '1911', 'Grijalva bridge clash, the last shooting on the border.'),
    ('AD', '1971', 'Campeche Sound gas found (in our world the Cantarell field); the League develops it, and the royalties pay for desalination.'),
    ('AD', '1980s-2010s', 'Elevated rail on sacbe viaducts, solar power, wing-sail ships, e-paper leaves; the Long Count revived.'),
    ('I', '2000s', 'The lens falls; the Aquifer Commission is set up to measure it every tun.'),
    ('A', '21 Dec 2012', 'Bak\'tun ending 13.0.0.0.0, celebrated across the League.'),
    ('I', '7 Sep 2032', 'K\'atun ending 13.1.0.0.0: K\'atun 13 Ajaw begins, its seat at Chichén (provisional).'),
    ('I', '2035', 'Drought year 11 Eb\': 507 mm of rain against 953 mm (53 %); the lens at its 80 cm low.'),
]

BOXES = {
    'THE LEAGUE, 1546-1900': ("THE NEIGHBOURS THE FORK MADE", [
        "Mexico across the Grijalva; no Mexica empire, since Cortés lived.",
        "A Spanish Caribbean; Columbia and Brazil sell grain and send visitors."]),
    'THE LEAGUE, 1900-2035': ("WHERE THE CHAIN ARRIVES, 2035", [
        "Ten member kingdoms, about 38 M people on about 311,000 km²; council of the mat.",
        "Ichkaansiho', 6 M: a garden city of courtyard streets and garden towers on the dry plain.",
        "Spanish is the second line on signs, never the state language."]),
}

DATE_SZ, TXT_SZ, LH = 38, 36, 47


def runs_wrap(c, date, text, width):
    """Lay out a bold date followed by plain text, wrapping under the date (hanging at the left edge)."""
    words = [(date, True)] + [(wd, False) for wd in text.split(' ')]
    lines, cur, cw = [], [], 0.0
    sp = c.tw('a a', TXT_SZ) - c.tw('aa', TXT_SZ)
    for wd, b in words:
        sz = DATE_SZ if b else TXT_SZ
        ww = c.tw(wd, sz, b)
        gap = (sp * 1.6 if (cur and cur[-1][1]) else sp) if cur else 0
        if cur and cw + gap + ww > width:
            lines.append(cur)
            cur, cw, gap = [], 0.0, 0
        cur.append((wd, b, cw + gap))
        cw += gap + ww
    if cur:
        lines.append(cur)
    return lines


def entry(c, x, y, w, tag, date, text, date_col=None, txt_col=INK):
    """Pill with the tag at x, then the run of text. Returns the y below."""
    bg, fg = TAGS[tag]
    lab = {'g': 'A'}.get(tag, tag)
    c.rect(x, y + 4, x + 70, y + 42, fill=bg, outline=INK if tag != 'g' else None, w=2, r=19)
    c.text(x + 35, y + 23, lab, 26, True, fg, anchor='mm')
    tx = x + 86
    lines = runs_wrap(c, date, text, w - 86)
    for i, ln in enumerate(lines):
        for wd, b, ox in ln:
            c.text(tx + ox, y + i * LH + 24, wd, DATE_SZ if b else TXT_SZ, b,
                   (date_col or bg if tag != 'AD' else (150, 105, 20)) if b else txt_col, anchor='lm')
    return y + len(lines) * LH + 16


def lane(c, x, y, w, items, spine_col):
    yy = y
    tops = []
    for tag, date, text in items:
        tops.append(yy)
        yy = entry(c, x, yy, w, tag, date, text)
    return yy, tops


def build():
    c = Canvas(CREAM, 'arial')
    title_band(c, 'katun', 'THE FORK OF 1546',
               'Maya League: our history to the 1540s, the one divergence, and its chain of consequences to 2035')
    # key
    kx, ky = 2560, 64
    for i, (tag, lab) in enumerate((('A', 'attested: our world\'s history'), ('AD', 'adapted: real root, in-world form'),
                                    ('I', 'invented: this universe only'))):
        yy = ky + (i % 2) * 58 if i < 2 else ky
        xx = kx if i < 2 else kx + 640
        if i == 2:
            yy = ky + 58
            xx = kx + 640
        bg, fg = TAGS[tag]
        c.rect(xx, yy - 19, xx + 70, yy + 19, fill=bg, outline=INK, w=2, r=19)
        c.text(xx + 35, yy, tag, 26, True, fg, anchor='mm')
        c.text(xx + 86, yy, lab, SMALL, False, INK, anchor='lm')
    bg, fg = TAGS['g']
    c.rect(kx + 640, ky - 19, kx + 710, ky + 19, fill=bg, r=19)
    c.text(kx + 675, ky, 'A', 26, True, fg, anchor='mm')
    c.text(kx + 726, ky, 'road not taken here', SMALL, False, GREY, anchor='lm')

    top, bot = 226, 2020
    xs = [(40, 1010), (1110, 790), (2000, 860), (2920, 880)]
    # lane 1
    x, w = xs[0]
    y0 = panel(c, x, top, w, bot - top, 'OUR HISTORY TO THE FORK')
    yend, _ = lane(c, x + 28, y0 + 26, w - 56, BEFORE, INDIGO)
    assert yend < bot - 10, yend
    # lane 2: the fork
    x, w = xs[1]
    y0 = panel(c, x, top, w, bot - top, 'THE FORK, 1546')
    # fork graphic: trunk from the left, League branch on, our world's branch down
    fy = y0 + 120
    c.line([(x - 52, fy), (x + 220, fy)], INDIGO, 16)
    c.line([(x + 220, fy), (x + w + 100, fy)], JADE, 16)
    c.line([(x + 220, fy), (x + 330, fy + 120)], FADE, 12)
    arrow(c, (x + w + 30, fy), (x + w + 96, fy), JADE, 16, 46)
    c.circle(x + 220, fy, 34, fill=RED, outline=INK, w=4)
    c.text(x + 270, fy - 48, 'the revolt holds: the League', BODY, True, JADE, anchor='lm')
    c.text(x + 360, fy + 104, 'our world: the conquest', BODY, False, GREY, anchor='lm')
    # the divergence
    dy = fy + 190
    n1 = len(wrap(c, FORK, TXT_SZ, w - 96)) + len(wrap(c, 'Every change to the right follows from this one.', TXT_SZ, w - 96, True))
    bh = 92 + n1 * TXT_SZ * 1.3 + 14 + 30
    c.rect(x + 24, dy, x + w - 24, dy + bh, fill=mix(PANEL, RED, 0.06), outline=RED, w=4, r=12)
    c.rect(x + 48, dy + 26, x + 118, dy + 64, fill=RED, outline=INK, w=2, r=19)
    c.text(x + 83, dy + 45, 'I', 26, True, CREAM, anchor='mm')
    c.text(x + 134, dy + 45, 'THE ONE DIVERGENCE', 40, True, RED, anchor='lm')
    yy = para(c, x + 48, dy + 92, FORK, TXT_SZ, w - 96, lh=1.3)
    yy = para(c, x + 48, yy + 14, 'Every change to the right follows from this one.', TXT_SZ, w - 96, True, RED, lh=1.3)
    assert yy < dy + bh, yy
    # the road our world took
    oy = dy + bh + 44
    c.text(x + 28, oy, "OUR WORLD'S ROAD, NOT TAKEN HERE", 38, True, GREY)
    oy += 64
    for date, text in OURS:
        oy = entry(c, x + 28, oy, w - 56, 'g', date, text, date_col=GREY, txt_col=GREY)
    assert oy < bot - 10, oy
    # lanes 3 and 4
    for (x, w), items, ttl in ((xs[2], CHAIN_1, 'THE LEAGUE, 1546-1900'), (xs[3], CHAIN_2, 'THE LEAGUE, 1900-2035')):
        y0 = panel(c, x, top, w, bot - top, ttl)
        yend, _ = lane(c, x + 28, y0 + 26, w - 56, items, JADE)
        box_t, box_items = BOXES[ttl]
        by = yend + 24
        c.rect(x + 24, by, x + w - 24, bot - 24, fill=mix(PANEL, JADE, 0.08), outline=JADE, w=3, r=12)
        c.text(x + 48, by + 26, box_t, 38, True, JADE)
        yy = by + 88
        for it in box_items:
            c.circle(x + 60, yy + 20, 7, fill=JADE)
            yy = para(c, x + 80, yy, it, TXT_SZ, w - 136, lh=1.28) + 14
        assert yy < bot - 30, (ttl, yy)
    # arrows between lanes (in the gutters, at the heading)
    arrow(c, (xs[0][0] + xs[0][1] + 8, top + 42), (xs[1][0] - 8, top + 42), INDIGO, 10, 34)
    arrow(c, (xs[2][0] + xs[2][1] + 6, top + 42), (xs[3][0] - 6, top + 42), JADE, 10, 34)
    footer(c, 'Source: the Four Suns canon of the Maya (the timeline is authoritative); treaty years and the 1911 clash from the Maya geopolitics chapter. '
              'One divergence only; every later change is its consequence.')
    return save(c, 'divergence')


if __name__ == '__main__':
    build()
