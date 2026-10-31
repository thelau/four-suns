"""Divergence plate for Tawantinsuyu (Inca world): one cord timeline, real history to 1532, the fork at Cajamarca, the
invented chain to 2035. Code-drawn, 3840x2160 (text allowed: this is code, not a render).

Data: docs/canon/inca-timeline.md (binding for dates), canon/inca/factbook.md section 11. Cord colours follow the quipu
colour key of scripts/script_boards/inca.py (COLOUR_KEY). Knot numerals: inca.numeral().
Output: renders/current/inca/divergence.jpg (q92)
Run: <venv>/bin/python scripts/script_boards/divergence_inca.py
"""
import math
import os
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from factboard_common import Canvas, W, H, K, mix  # noqa: E402
import inca as I  # noqa: E402

ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
GL = os.path.join(ROOT, 'canon', 'inca', 'glyphs')
OUT = os.path.join(ROOT, 'renders', 'current', 'inca', 'divergence.jpg')

P = I.P
RED, WINE, OCHRE, TAN, INK = P['red'], P['wine'], P['ochre'], P['tan'], P['black']
CREAM, NAVY, GREEN, PURPLE, BROWN = P['cream'], P['navy'], P['green'], P['purple'], P['brown']
BG = (234, 224, 200)
PANEL = (244, 238, 221)
GREY = (92, 88, 82)
LGREY = (150, 144, 134)
GRID = (210, 198, 170)
CREAMCORD = (226, 214, 186)

COL = {'people': CREAMCORD, 'labour': RED, 'metal': OCHRE, 'earth': BROWN, 'ritual': PURPLE, 'trade': WINE,
       'water': NAVY, 'time': INK, 'crops': GREEN}
KEYCOLS = [('people', 'people'), ('labour', 'labour, defence'), ('metal', 'metals, energy'), ('earth', 'earth, stone'),
           ('ritual', 'offerings, ritual'), ('trade', 'goods, trade'), ('water', 'water'), ('time', 'time, law')]

# ------------------------------------------------------------------ events (docs/canon/inca-timeline.md)
# (knotted year, reader date, tag A/I/AD, colour, text)
REAL = [
    (1200, 'c. 1200 to 1400', 'A', 'ritual', 'Qosqo, a lordship in the Huatanay valley, where the ayllu and the ceques grow'),
    (1438, '1438', 'A', 'labour', 'Pachacuti beats the Chanka and rebuilds Qosqo as a puma-shaped capital'),
    (1463, 'c. 1463 to 1493', 'A', 'labour', 'Topa Inca takes the Chimu coast and pushes south to the Maule; the Mapuche stay free'),
    (1493, '1493 to c. 1527', 'A', 'earth', 'Huayna Capac holds the Angasmayo. At Putuqsi a voice says: do not dig, "it is for others"'),
    (1500, 'By 1500', 'A', 'people', 'About 10 million people; Qhapaq Ñan, chasqui, qollqa, mit\'a and quipu; no coin, no market money'),
    (1524, 'c. 1524 to 1527', 'A', 'people', 'Smallpox runs ahead of the Spanish and kills Huayna Capac and his heir, here as in our world'),
    (1529, '1529 to 1532', 'A', 'labour', 'Civil war: Atahualpa\'s generals defeat Huascar and take him prisoner, months before Cajamarca'),
    (1532, '15 Nov 1532', 'A', 'time', 'Pizarro reaches Cajamarca with 168 men, 62 of them on horseback'),
]
OURS = [
    ('16 Nov 1532', 'the ambush in the plaza; Atahualpa captured'),
    ('after', 'Huascar murdered; royal mallqui burned or taken to Lima (1559); ceques effaced'),
    ('1573', 'Toledo\'s Potosí mit\'a'),
    ('1780', 'Tupac Amaru II'),
]
HERE_LINE = 'Here instead: Huascar lives, the mallqui are never seized, the ceques stay in use.'
CHAIN1 = [
    (1532, '1532', 'I', 'labour', 'Pizarro, facing tens of thousands, is shadowed back to the coast'),
    (1533, '1533', 'I', 'time', 'Cajamarca settlement: Atahualpa rules, Huascar lives; a Panaca Council chooses heirs'),
    (1533, '1533', 'I', 'ritual', 'The mallqui are never seized; the 41 ceques stay in use; Kitu becomes the second capital'),
    (1537, '1530s to 1540s', 'AD', 'labour', 'Spain keeps Mexico, Panama and, from 1537, New Granada; border at the Angasmayo'),
    (1540, '1540s', 'I', 'metal', 'Putuqsi opens under a bounded consent, offering first: the first "negotiated mountain"'),
    (1550, '1550s to 1560s', 'I', 'people', 'Epidemics come by sea; tambo quarantine and the cord census: a dip, no collapse'),
    (1565, '1565 onward', 'AD', 'trade', 'A Pacific route links Rimaq, Mexico, Manila and Canton; Rimaq becomes the megaport'),
    (1570, 'c. 1570', 'I', 'trade', 'Trade with China: silk and porcelain arrive, Putuqsi silver leaves by weight'),
    (1600, 'By 1600', 'I', 'ritual', 'Capacocha ended long before the modern state; no animal is killed in public rites'),
    (1600, '1600s', 'I', 'earth', 'First carved hall: a lesser hill is cut after a despacho; "guests of the mountain" is custom'),
    (1650, '1650', 'AD', 'earth', 'Cusco earthquake: the fitted walls stand, and there is no cathedral to fall'),
    (1700, '1700s', 'I', 'time', 'Quipu archives fill the niches; no strings or brass in Inca music'),
]
CHAIN2 = [
    (1810, '1810s', 'I', 'labour', 'First shared cord treaty with the Mapuche at the Maule'),
    (1860, '1860s', 'I', 'trade', 'First mountain railway, steam and standard gauge'),
    (1899, 'c. 1899', 'I', 'time', 'The Council of the Four Quarters is elected; the Sapa Inca keeps assent only'),
    (1900, '1900s to 1990s', 'I', 'trade', 'Rack railway, trams, gondolas, foilers and airships moored at stone masts; no private cars'),
    (1910, '1910s', 'I', 'metal', 'Yachaywasi university is founded; shake-table tests of the polygonal walls'),
    (1911, '1911', 'I', 'time', 'The death penalty is abolished'),
    (1930, '1930s', 'I', 'crops', 'Shared cord with the Amazon Nations; carved Art Deco halls with tocapu reliefs'),
    (1947, '1947 and 1952', 'AD', 'water', 'A 200-nautical-mile sea claim for the Humboldt fishery, as Peru made in our world'),
    (2027, '2027', 'I', 'earth', 'First robotic wire-saw carving of a lesser hill, after an offering'),
    (2030, '2030', 'I', 'time', 'The Great Quipu enters daily use; it sums only the knots people tie'),
    (2035, '2035', 'I', 'earth', 'The Great Quipu asks to count the inside of the mountain; consent is withheld'),
    (2035, '21 June 2035', 'I', 'metal', '07:33, Inti Raymi dawn: the solstice the story turns on'),
]


# ------------------------------------------------------------------ helpers
def lines_of(c, text, size, maxw, bold=False):
    words, lines, cur = text.split(), [], ''
    for w_ in words:
        t = (cur + ' ' + w_).strip()
        if c.tw(t, size, bold) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def wrap(c, x, y, text, size, maxw, bold=False, fill=INK, lh=1.24, maxlines=None, tag=''):
    ls = lines_of(c, text, size, maxw, bold)
    if maxlines and len(ls) > maxlines:
        print(f'OVERFLOW {tag}: {len(ls)} lines > {maxlines}: {text}')
    for i, ln in enumerate(ls):
        c.text(x, y + i * size * lh, ln, size, bold, fill)
    return y + len(ls) * size * lh


def ply_h(c, x0, x1, y, w, col):
    """Horizontal plied cord."""
    dk = I.darker(col, 0.55)
    c.rect(x0, y - w / 2 - 2, x1, y + w / 2 + 2, fill=dk, r=w / 2)
    c.rect(x0, y - w / 2, x1, y + w / 2, fill=col, r=w / 2)
    lt = mix(col, (255, 255, 255), 0.25) if sum(col) < 400 else I.darker(col, 0.8)
    xx = x0 + w
    while xx < x1 - w:
        c.line([(xx - w * 0.35, y + w * 0.38), (xx + w * 0.35, y - w * 0.38)], lt, max(2, w * 0.18), curve=False)
        xx += w * 0.9


def ply_v(c, x, y0, y1, w, col):
    dk = I.darker(col, 0.55)
    c.rect(x - w / 2 - 1.5, y0, x + w / 2 + 1.5, y1, fill=dk)
    c.rect(x - w / 2, y0, x + w / 2, y1, fill=col)
    lt = mix(col, (255, 255, 255), 0.25) if sum(col) < 400 else I.darker(col, 0.8)
    yy = y0 + w
    while yy < y1 - w * 0.6:
        c.line([(x - w * 0.38, yy + w * 0.3), (x + w * 0.38, yy - w * 0.3)], lt, max(1.5, w * 0.2), curve=False)
        yy += w * 1.1


def tassel(c, x, y, col):
    dk = I.darker(col, 0.55)
    c.poly([(x - 4, y), (x + 4, y), (x + 11, y + 26), (x - 11, y + 26)], fill=col, outline=dk, w=2)
    c.circle(x, y, 7, fill=INK)


def attach(c, x, y, col):
    """The half-hitch where a pendant hangs from the main cord."""
    c.circle(x, y + 2, 12, fill=I.darker(col, 0.6))
    c.circle(x, y + 2, 8, fill=col)


def badge(c, x, y, tag='I', h=38):
    """A / I / AD badge; (x, y) = top-left. Returns width."""
    w_ = 46 if tag != 'AD' else 64
    if tag == 'A':
        c.rect(x, y, x + w_, y + h, fill=CREAM, outline=INK, w=2.5, r=6)
        c.text(x + w_ / 2, y + h / 2 + 1, 'A', 26, True, INK, anchor='mm')
    elif tag == 'I':
        c.rect(x, y, x + w_, y + h, fill=INK, outline=INK, w=2.5, r=6)
        c.text(x + w_ / 2, y + h / 2 + 1, 'I', 26, True, CREAM, anchor='mm')
    else:
        c.rect(x, y, x + w_, y + h, fill=OCHRE, outline=INK, w=2.5, r=6)
        c.text(x + w_ / 2, y + h / 2 + 1, 'AD', 26, True, INK, anchor='mm')
    return w_


def knot_year(c, x, y, year, size=14):
    """The year tied in knot numerals on a short dark backing (reads on any cord colour). Returns the height used."""
    pen = I.Pen(c.im, K)
    h = I.numeral_height(year, size)
    c.rect(x - size * 0.55, y - 7, x + size * 0.55, y + h + 7, fill=(46, 40, 34), r=6)
    I.numeral(pen, x, y, year, col=CREAM, size=size)
    return h + 14


# ------------------------------------------------------------------ band with pendants
def band_frame(c, x, y, w, h, years, title, sub):
    c.rect(x, y, x + w, y + h, fill=PANEL, outline=INK, w=3, r=14)
    c.rect(x, y, x + 290, y + h, fill=INK, r=14)
    c.rect(x + 270, y, x + 290, y + h, fill=INK)
    c.text(x + 26, y + 30, years, 44, True, BG)
    yy = y + 100
    for ln in lines_of(c, title, 34, 240, True):
        c.text(x + 26, yy, ln, 34, True, BG)
        yy += 42
    yy += 14
    for ln in lines_of(c, sub, 30, 236):
        c.text(x + 26, yy, ln, 30, False, (200, 190, 165))
        yy += 38


LH = 41.5          # body line step at 34 px


def label_h(nlines):
    return 48 + nlines * LH


def pendants(c, events, x0, x1, yc, tier1, tier2, maxlines, gap=34):
    """Pendants at equal slots; labels alternate between two tiers. A tier-1 label stays between its neighbours'
    cords (the long tier-2 cords pass through tier 1); tier-2 labels use the same bounds. Edge labels are clamped."""
    n = len(events)
    slot = (x1 - x0) / n
    xs = [x0 + slot * (i + 0.5) for i in range(n)]
    for i, (yr, date, tag, ck, text) in enumerate(events):
        x = xs[i]
        col = COL[ck]
        tier = tier1 if i % 2 == 0 else tier2
        ply_v(c, x, yc, tier - 30, 9, col)
        attach(c, x, yc, col)
        knot_year(c, x, yc + 24, yr)
        tassel(c, x, tier - 32, col)
        lb = xs[i - 1] + gap if i > 0 else x0 - 10
        rb = xs[i + 1] - gap if i < n - 1 else x1 + 10
        lb, rb = max(lb, x - slot + gap), min(rb, x + slot - gap)
        bw = badge(c, lb, tier, tag)
        c.text(lb + bw + 12, tier + 20, date, 36, True, INK, anchor='lm')
        if lb + bw + 12 + c.tw(date, 36, True) > rb:
            print('DATE OVERFLOW', date)
        wrap(c, lb, tier + 50, text, 34, rb - lb, False, INK, lh=LH / 34, maxlines=maxlines, tag=date)
    return xs, slot


# ------------------------------------------------------------------ title and key
def title(c):
    c.rect(0, 0, W, 22, fill=INK)
    c.put(os.path.join(GL, 'T19_khipu.png'), 56, 50, 136, 136)
    c.text(222, 96, 'THE FORK AT CAJAMARCA', 88, True, INK, anchor='lm')
    c.text(226, 162, 'Tawantinsuyu, one history on one cord: real to 1532, invented from Atahualpa\'s refusal to 2035',
           34, False, GREY, anchor='lm')
    kx, ky = 2300, 34
    c.text(kx, ky, 'KEY', 28, True, GREY)
    rows = [('A', 'attested: real history or living practice'), ('I', 'invented: follows from the one divergence'),
            ('AD', 'adapted: real, changed because Spain never took the Andes')]
    for i, (tg, tx) in enumerate(rows):
        yy = ky + 38 + i * 46
        badge(c, kx, yy, tg)
        c.text(kx + 80, yy + 19, tx, 30, False, INK, anchor='lm')
    cx = 3290
    c.text(cx, ky, 'CORD COLOUR', 28, True, GREY)
    for i, (k_, nm) in enumerate(KEYCOLS):
        col_, row = divmod(i, 4)
        px, py = cx + col_ * 250, ky + 38 + row * 38
        c.rect(px, py + 4, px + 26, py + 30, fill=COL[k_], outline=INK, w=2)
        c.text(px + 36, py + 17, nm, 28, False, INK, anchor='lm')


# ------------------------------------------------------------------ board
def build():
    c = Canvas(BG, 'arial')
    title(c)
    X0, X1 = 40, 3800
    LX = X0 + 290 + 34
    RX = X1 - 26

    # ---------------- band 1: real history, the fork, our world
    b1y, b1h = 226, 668
    band_frame(c, X0, b1y, X1 - X0, b1h, 'to 1532', 'REAL HISTORY', 'one lane, all attested')
    yc = b1y + 60
    tier1 = yc + 160
    tier2 = tier1 + label_h(4) + 10
    fork_x = 2420
    ply_h(c, LX - 10, fork_x, yc, 18, CREAMCORD)
    c.circle(LX - 10, yc, 15, fill=INK)
    pendants(c, REAL, LX, 2240, yc, tier1, tier2, maxlines=4)
    # this world continues: red cord to the right edge
    ply_h(c, fork_x, RX - 40, yc, 22, RED)
    c.poly([(RX - 46, yc - 26), (RX - 6, yc), (RX - 46, yc + 26)], fill=RED, outline=INK, w=3)
    c.text(RX - 20, yc + 36, 'THIS WORLD: the chain continues below', 30, True, RED, anchor='ra')
    # the refusal block under the fork
    rx0, rw = 2292, 470
    ry0, ry1 = tier1 - 20, b1y + b1h - 22
    ply_v(c, fork_x, yc + 30, ry0, 12, RED)
    c.rect(rx0 - 18, ry0, rx0 + rw, ry1, fill=mix(PANEL, RED, 0.10), outline=RED, w=4, r=10)
    c.text(rx0, ry0 + 20, 'THE FORK', 30, True, RED)
    c.text(rx0, ry0 + 58, 'Cajamarca, November 1532', 34, True, INK)
    wrap(c, rx0, ry0 + 112, 'Atahualpa refuses to come down to meet Pizarro and stays in his camp. The plaza trap is '
         'empty: remembered as Chusaq Plaza, the Empty Plaza.', 34, rw - 22, lh=LH / 34, maxlines=7, tag='fork')
    # our world: grey box, grey dashed branch
    bx, by = rx0 + rw + 34, tier1 - 60
    bw_, bh_ = RX - bx, ry1 - by
    c.rect(bx, by, bx + bw_, by + bh_, fill=(232, 228, 220), outline=LGREY, w=4, r=10)
    c.text(bx + 24, by + 20, 'IN OUR WORLD, NOT HERE', 34, True, GREY)
    yy = by + 72
    dw = max(c.tw(d, 34, True) for d, _ in OURS)
    for d, tx in OURS:
        c.rect(bx + 24, yy + 1, bx + 24 + 40, yy + 37, fill=CREAM, outline=GREY, w=2, r=6)
        c.text(bx + 44, yy + 19, 'A', 24, True, GREY, anchor='mm')
        c.text(bx + 80, yy, d, 34, True, GREY)
        yy = wrap(c, bx + 80 + dw + 18, yy, tx, 34, bw_ - 80 - dw - 18 - 24, False, GREY, lh=1.22,
                  maxlines=3, tag=d) + 12
    c.line([(bx + 24, yy + 2), (bx + bw_ - 24, yy + 2)], LGREY, 2, curve=False)
    yy += 16
    badge(c, bx + 24, yy + 1, 'I', h=36)
    yy = wrap(c, bx + 80, yy, HERE_LINE, 34, bw_ - 80 - 24, False, INK, lh=1.22, maxlines=2, tag='here')
    print('our-world box text ends at', yy, 'box bottom', by + bh_)
    c.dashed((fork_x + 30, yc + 18), (bx + 4, by + 4), LGREY, 7, dash=20, gap=12)
    c.circle(fork_x, yc, 34, fill=RED, outline=INK, w=4)
    c.put(os.path.join(GL, 'T21_inti.png'), fork_x - 21, yc - 21, 42, 42, trim=False)

    # ---------------- band 2 and band 3: the invented chain
    def chain_band(by_, bh_, years, ttl, sub, events, arrow_out):
        band_frame(c, X0, by_, X1 - X0, bh_, years, ttl, sub)
        yc_ = by_ + 56
        t1 = yc_ + 160
        t2 = t1 + label_h(3) + 12
        c.poly([(LX - 34, yc_ - 22), (LX - 4, yc_), (LX - 34, yc_ + 22)], fill=RED, outline=INK, w=3)
        ply_h(c, LX - 4, (RX - 40) if arrow_out else (RX - 10), yc_, 22, RED)
        if arrow_out:
            c.poly([(RX - 46, yc_ - 26), (RX - 6, yc_), (RX - 46, yc_ + 26)], fill=RED, outline=INK, w=3)
        pendants(c, events, LX + 10, RX - 16, yc_, t1, t2, maxlines=3)
        print(years, 'labels end at', t2 + label_h(3), 'band bottom', by_ + bh_)

    b2y, b2h = b1y + b1h + 14, 588
    chain_band(b2y, b2h, '1532–1800', 'SETTLING THE SUCCESSION', 'the refusal and what follows', CHAIN1, True)
    b3y, b3h = b2y + b2h + 14, 588
    chain_band(b3y, b3h, '1810–2035', 'STEEL, CABLE AND THE QUIPU', 'from the Maule cord to the 2035 solstice', CHAIN2, False)

    c.text(X0 + 4, b3y + b3h + 8, 'Each pendant carries its year tied in knots (places stacked, ring = zero); the reader date is printed '
           'below it. Source: the consolidated Inca timeline of the canon; invented dates are fixed there.', 28, False, GREY)
    c.rect(0, H - 16, W, H, fill=INK)
    out = c.im.resize((W, H), Image.LANCZOS)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    out.convert('RGB').save(OUT, quality=92)
    print('saved', OUT, 'bottom of band 3:', b3y + b3h)


if __name__ == '__main__':
    build()
