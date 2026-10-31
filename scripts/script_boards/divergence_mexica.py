"""Divergence timeline plate, Mexica (Cemanahuac). Code-drawn, 3840x2160 (text allowed: it is code, not a render).

Source of every entry: docs/canon/mexica-timeline.md (rulings win), canon/mexica/factbook.md, docs/canon/mexica.md.
Tags: A = attested (real history), AD = adapted (real, redirected by the divergence), I = invented (this world).
Output: renders/current/mexica/divergence.jpg
Run: python scripts/script_boards/divergence_mexica.py
"""
import math

from plate_util import (Canvas, K, RED, TURQ, CREAM, INK, OCHRE, JADE, BROWN, STONE, GREY, PANEL, GRID,
                        g, wrap, para, fret_strip, save, mix)

# ------------------------------------------------------------------ data
# Shared history up to the divergence (all attested): a list panel at the left, not to scale.
SHARED = [
    ('~1325', 'Mexica settle the island of Tenochtitlan; Tlatelolco follows ~1337'),
    ('1428', 'Itzcoatl, with Tetzcoco and Tlacopan, defeats Azcapotzalco: the Excan Tlatoloyan'),
    ('1449', 'Nezahualcoyotl builds the albarradon, the dike, after a flood'),
    ('1487', 'Ahuitzotl dedicates the Templo Mayor'),
    ('1507', 'The last New Fire before the divergence, lit on Huixachtlan (2 Acatl)'),
    ('1519', 'Cortes lands, allies with Totonacs and Tlaxcallan, enters the city on 8 Nov'),
    ('1520', 'Narvaez brings smallpox (Apr-May); the Toxcatl massacre (22 May); the Noche Triste (30 Jun)'),
]

FORK = ('7 JUL 1520  OTUMBA', 'The Mexica army meets the retreating Spanish. In our history Cortes survives; here he dies. '
        'The smallpox carriers die too, the coastal outbreak burns out, Cuitlahuac survives.')
OURS = ('OUR WORLD', 'Cortes survives Otumba; Tenochtitlan falls on 13 Aug 1521')

# (year for position, label, text, tag)
CHAIN = [
    (1537, '~1537, 1540s', 'A Fujian junk opens the Silver Route; silver found at Zacatecco', 'I'),
    (1558, '1558', 'Smallpox by a Gulf ship: causeways closed; one in eight dies in the Valley', 'I'),
    (1565, '1565', 'The Pacific crossing, Maynila to Acapolco; Maynila is never Spanish', 'AD'),
    (1585, '1580s', 'The Gulf Route opens: Coatzacualco to Havana and Santo Domingo', 'I'),
    (1611, '1611', 'Flower Treaty: Tlaxcallan joins with a veto; the flower war ends', 'I'),
    (1645, '1640s', 'Variolation arrives from China; Spain has left the islands by ~1640', 'I'),
    (1663, '1663', 'New Fire reform: human sacrifice abolished. "The Sun is fed by the living"', 'I'),
    (1715, '1715', 'Quachtli cloth standard fixed; stone dike and sluices in the 1720s', 'I'),
    (1776, '1776-83', 'Atlantic Republic independent; 1780s clashes: the last war', 'AD'),
    (1806, '~1803-10', 'Vaccine arrives by the Gulf Route; the jade-bead cord begins', 'AD'),
    (1819, '1819', 'Sumptuary law lifted; the Huey Tlatoani is elected for 13 years', 'I'),
    (1862, '1860s', 'First railway; steam pumping stations hold the lake through the 1800s', 'I'),
    (1871, '1871', 'Cacao pegged to silver; the Silver Weights Convention at Tlacopan', 'I'),
    (1912, '1912, 1921', 'Treaty of Chiapas with the Maya League; Concord of the Continent', 'I'),
    (1923, '1923', 'Death penalty and debt servitude abolished; "Federation Deco" towers', 'I'),
    (1942, '1940s', 'Blood banking: the nextlahualli offering is medicalised', 'I'),
    (1957, '1957', '"Two Suns" treaty with Tawantinsuyu: copper for cacao', 'I'),
    (1975, '1975', 'Cacao floats free of silver; the Law of the Fifth Sun bars nuclear weapons', 'I'),
    (1985, '1985', '19 Sep earthquake here too: base isolators; early warning by 1991', 'A'),
    (2027, '2027', 'New Fire: blackout, fire on Huixachtlan; Huey Tlatoani term 2027-2040', 'I'),
    (2029, '2029-34', 'Near misses, no war: Gulf convoy, Xoconochco, ash scare, dike halls', 'I'),
    (2035, '2035', "Pohua rule before the council; 19 Sep, 4 Mazatl: the earthquake", 'I'),
]

NEW_FIRES = list(range(1559, 2028, 52))       # 1559 ... 2027, after the 1507 fire
assert NEW_FIRES[0] == 1559 and NEW_FIRES[-1] == 2027 and 1663 in NEW_FIRES and 1819 in NEW_FIRES

ERAS = [  # from the section heads of the timeline
    (1520, 1568, 'Survival'), (1568, 1728, 'The Silver Route century'), (1728, 1900, 'The engineered lake'),
    (1900, 2035, 'The modern federation')]

# ------------------------------------------------------------------ geometry
AX_Y0, AX_Y1 = 1138, 1206          # the time band
PX0, PX1 = 50, 900                 # shared-history panel
SH_Y1 = 1500
X_FORK = 990
X0, X1 = 1066, 3330                # 1520 .. 2035, linear
YR0, YR1 = 1520, 2035


def xr(year):
    return X0 + (X1 - X0) * (year - YR0) / (YR1 - YR0)


CARD_W = 430
TXT = 34
LH = 41
YEAR_S = 38
PITCH = 205
ABOVE = [AX_Y0 - 30 - PITCH * k for k in range(4)]   # bottom y of the card in tier k (above)
BELOW = [AX_Y1 + 30 + PITCH * k for k in range(4)]   # top y of the card in tier k (below)


def card_h(nlines):
    return 14 + 44 + LH * nlines + 8


def marker(c, x, y, tag, r=15, col=RED):
    if tag == 'A':
        c.circle(x, y, r, fill=col, outline=INK, w=3)
    elif tag == 'AD':
        c.circle(x, y, r, fill=PANEL, outline=INK, w=3)
        box = [c.s(x - r), c.s(y - r), c.s(x + r), c.s(y + r)]
        c.d.pieslice(box, 90, 270, fill=col)
        c.circle(x, y, r, outline=INK, w=3)
    else:
        c.circle(x, y, r, fill=PANEL, outline=col, w=5)


class Placer:
    def __init__(self):
        self.items = []   # (side, tier, x0, x1, lx)

    def ok(self, side, tier, x0, x1, lx):
        if x0 < 60 or x1 > 3780:
            return False
        for s, t, a, b, l in self.items:
            if s != side:
                continue
            if t == tier and not (x1 + 18 < a or x0 > b + 18):
                return False
            if t < tier and a - 10 <= lx <= b + 10:
                return False
            if t > tier and x0 - 10 <= l <= x1 + 10:
                return False
        return True

    def place(self, lx, w, sides=('up', 'down'), tiers=range(4)):
        for x0 in (lx - 22, lx - w + 22):
            for tier in tiers:
                for side in sides:
                    if self.ok(side, tier, x0, x0 + w, lx):
                        self.items.append((side, tier, x0, x0 + w, lx))
                        return side, tier, x0
        raise RuntimeError(f'no room for card at {lx}')

    def options(self, lx, w, sides=('up', 'down'), tiers=range(4)):
        out = []
        for x0 in (lx - 22, lx - 140, lx - 215, lx - 290, lx - w + 22):
            for tier in tiers:
                for side in sides:
                    if self.ok(side, tier, x0, x0 + w, lx):
                        out.append((side, tier, x0))
        return out

    def solve(self, xs, w, i=0, res=None, budget=[2000000]):
        """Backtracking: place every leader x in xs (processed in the given order)."""
        res = res if res is not None else []
        if i == len(xs):
            return list(res)
        budget[0] -= 1
        if budget[0] < 0:
            return None
        for side, tier, x0 in self.options(xs[i], w):
            self.items.append((side, tier, x0, x0 + w, xs[i]))
            res.append((side, tier, x0))
            got = self.solve(xs, w, i + 1, res, budget)
            if got:
                return got
            res.pop()
            self.items.pop()
        return None

    def reserve(self, side, tier, x0, x1, lx):
        assert self.ok(side, tier, x0, x1, lx)
        self.items.append((side, tier, x0, x1, lx))


def draw_card(c, side, tier, x0, lx, year, text, tag, w=CARD_W, edge=RED, grey=False):
    lines = wrap(c, text, TXT, False, w - 36)
    assert len(lines) <= 3, (year, lines)
    h = card_h(len(lines))
    if side == 'up':
        y1 = ABOVE[tier]
        y0 = y1 - h
        ya, yb = y1, AX_Y0
    else:
        y0 = BELOW[tier]
        ya, yb = AX_Y1, y0
    ink = GREY if grey else INK
    if grey:
        c.dashed((lx, ya), (lx, yb), GREY, 3, 12, 9)
    else:
        c.line([(lx, ya), (lx, yb)], ink, 3, curve=False)
    strong = year == '1663'
    c.rect(x0, y0, x0 + w, y0 + h, fill=mix(CREAM, RED, 0.12) if strong else PANEL, outline=RED if strong else ink,
           w=5 if strong else 2, r=10)
    c.rect(x0, y0 + 10, x0 + 8, y0 + h - 10, fill=edge)
    c.text(x0 + 22, y0 + 14, year, YEAR_S, True, RED if not grey else GREY)
    yy = y0 + 14 + 46
    for ln in lines:
        c.text(x0 + 22, yy, ln, TXT, False, ink)
        yy += LH
    my = AX_Y0 if side == 'up' else AX_Y1
    if tag:
        marker(c, lx, my, tag, col=GREY if grey else RED)


# ------------------------------------------------------------------ drawing
def title(c):
    fret_strip(c, 0, 46, 'fret')
    c.put(g('day13_acatl'), 50, 64, 120, 120)
    c.text(196, 104, 'THE DIVERGENCE', 96, True, INK, anchor='lm')
    c.text(200, 170, 'One history, ~1325 to 2035: Cortes dies at Otumba and smallpox arrives late', 36, False, GREY,
           anchor='lm')
    # key
    kx, ky = 2240, 66
    c.text(kx, ky, 'KEY', 30, True, GREY)
    items = [('A', 'attested: real history'), ('AD', 'adapted: real, redirected'), ('I', 'invented: this world only')]
    xx = kx
    for tag, lab in items:
        marker(c, xx + 16, ky + 74, tag, r=16)
        c.text(xx + 44, ky + 74, lab, 34, False, INK, anchor='lm')
        xx += 44 + c.tw(lab, 34) + 46
    c.put(g('warn_fire'), kx, ky + 112, 40, 40)
    c.text(kx + 50, ky + 133, 'New Fire: the years are bound every 52 years; the big reforms are made at a New Fire',
           34, False, INK, anchor='lm')


def eras(c):
    y0, y1 = 236, 282
    cols = [mix(CREAM, RED, 0.28), mix(CREAM, OCHRE, 0.4), mix(CREAM, TURQ, 0.32), mix(CREAM, JADE, 0.32)]
    for (a, b, lab), col in zip(ERAS, cols):
        xa, xb = xr(a), xr(b)
        c.rect(xa, y0, xb, y1, fill=col)
        c.text((xa + xb) / 2, (y0 + y1) / 2, lab, 30, True, INK, anchor='mm')
        c.line([(xa, y0), (xa, y1)], CREAM, 4, curve=False)


def shared_panel(c):
    y0, y1 = 236, SH_Y1
    c.rect(PX0, y0, PX1, y1, fill=PANEL, outline=INK, w=3, r=14)
    c.rect(PX0, y0, PX1, y0 + 84, fill=STONE, r=14)
    c.rect(PX0, y0 + 50, PX1, y0 + 84, fill=STONE)
    c.text(PX0 + 28, y0 + 42, 'SHARED HISTORY TO 1520', 48, True, INK, anchor='lm')
    c.text(PX0 + 28, y0 + 120, 'Real events, the same in both worlds', 34, False, GREY, anchor='lm')
    yy = y0 + 170
    tx = PX0 + 190
    for yr, txt in SHARED:
        marker(c, PX0 + 42, yy + 22, 'A', r=14, col=INK)
        c.text(PX0 + 68, yy + 2, yr, 38, True, INK)
        if yr == '1507':
            c.put(g('warn_fire'), PX0 + 66, yy + 50, 40, 40)
        lines = wrap(c, txt, TXT, False, PX1 - 30 - tx)
        for i, ln in enumerate(lines):
            c.text(tx, yy + 4 + i * LH, ln, TXT, False, INK)
        yy += max(2, len(lines)) * LH + 34
        if yr != SHARED[-1][0]:
            c.line([(PX0 + 28, yy - 18), (PX1 - 28, yy - 18)], GRID, 2, curve=False)
    yb = yy
    c.line([(PX0 + 28, yb - 18), (PX1 - 28, yb - 18)], INK, 3, curve=False)
    c.text(PX0 + 28, yb + 2, 'UNCHANGED', 34, True, GREY)
    ye = para(c, PX0 + 28, yb + 50, 'Geology is the same in both worlds: the 19 Sep 1985 earthquake and '
              'Popocatepetl\'s activity happen here too.', TXT, PX1 - PX0 - 56, GREY, lh=LH)
    assert ye < y1 - 10, (ye, y1)
    return yy


POP = [(1519, 0.25), (1558, 0.30), (1559, 0.265), (1600, 0.35), (1663, 0.42), (1700, 0.5), (1850, 1.5),
       (1920, 4), (1950, 7), (1975, 12), (2000, 21), (2035, 30)]   # mexica-timeline.md, ruling 26 Oct 2026


def pop_panel(c):
    y0, y1 = SH_Y1 + 24, 2056
    c.rect(PX0, y0, PX1, y1, fill=PANEL, outline=INK, w=3, r=14)
    c.rect(PX0, y0, PX1, y0 + 84, fill=INK, r=14)
    c.rect(PX0, y0 + 50, PX1, y0 + 84, fill=INK)
    c.text(PX0 + 28, y0 + 42, 'TENOCHTITLAN, PEOPLE', 48, True, CREAM, anchor='lm')
    ax0, ax1 = PX0 + 130, PX1 - 40
    ay0, ay1 = y0 + 180, y1 - 70
    X = lambda yr: ax0 + (ax1 - ax0) * (yr - 1519) / (2035 - 1519)
    Y = lambda m: ay1 - (ay1 - ay0) * m / 30
    for m in (0, 10, 20, 30):
        c.line([(ax0, Y(m)), (ax1, Y(m))], GRID, 2, curve=False)
        c.text(ax0 - 14, Y(m), f'{m} M', 30, False, GREY, anchor='rm')
    for yr in (1600, 1700, 1800, 1900, 2000):
        c.line([(X(yr), ay1), (X(yr), ay1 + 10)], INK, 2, curve=False)
        c.text(X(yr), ay1 + 16, str(yr), 30, False, GREY, anchor='ma')
    pts = [(X(a), Y(b)) for a, b in POP]
    c.poly(pts + [(X(2035), ay1), (X(1519), ay1)], fill=mix(PANEL, RED, 0.18))
    c.line(pts, RED, 6)
    c.line([(ax0, ay1), (ax1, ay1)], INK, 3, curve=False)
    for (a, b), lab, dx, anc in (((1519, 0.25), '250,000 in 1519', 14, 'ld'), ((1850, 1.5), '1.5 M in 1850', 0, 'md'),
                                 ((1975, 12), '12 M', -14, 'rd'), ((2035, 30), '30 M in 2035', -16, 'rm')):
        c.circle(X(a), Y(b), 9, fill=RED, outline=INK, w=2)
        if anc == 'ld':
            c.text(X(a) + 6, Y(b) - 22, lab, 30, True, INK, anchor='ld')
        elif anc == 'md':
            c.text(X(a), Y(b) - 22, lab, 30, True, INK, anchor='md')
        else:
            c.text(X(a) + dx, Y(b) - (22 if anc == 'rd' else 0), lab, 30, True, INK, anchor=anc)
    c.text(PX0 + 28, y0 + 104, 'City population, 1519 to 2035; one in eight died in 1558', 30, False, GREY)



def band(c):
    cy = (AX_Y0 + AX_Y1) / 2
    # link from the panel to the fork
    c.line([(PX1, cy), (X_FORK, cy)], STONE, 22, curve=False)
    # this world's segment
    c.rect(X_FORK, AX_Y0, X1 + 70, AX_Y1, fill=INK)
    # tail to the next New Fire
    c.poly([(X1 + 70, AX_Y0), (X1 + 300, AX_Y0), (X1 + 350, cy), (X1 + 300, AX_Y1), (X1 + 70, AX_Y1)],
           fill=mix(INK, CREAM, 0.35))
    c.put(g('warn_fire'), X1 + 130, cy - 17, 34, 34)
    c.text(X1 + 172, cy + 1, '2079', 32, True, CREAM, anchor='lm')
    for yr in NEW_FIRES:
        x = xr(yr)
        c.put(g('warn_fire'), x - 52, cy - 17, 34, 34)
        c.text(x - 12, cy + 1, str(yr), 32, True, OCHRE, anchor='lm')


def head_card(c, x0, w, top, title_, text, col, fill, edge_w, txtcol, lx, dashed=False, up=True):
    lines = wrap(c, text, TXT, False, w - 44)
    h = card_h(len(lines))
    if up:
        y0 = top
        a, b = y0 + h, AX_Y0
    else:
        y0 = top
        a, b = AX_Y1, y0
    if dashed:
        c.dashed((lx, a), (lx, b), col, 4, 12, 9)
    else:
        c.line([(lx, a), (lx, b)], col, 5, curve=False)
    c.rect(x0, y0, x0 + w, y0 + h, fill=fill, outline=col, w=edge_w, r=10)
    c.text(x0 + 22, y0 + 14, title_, YEAR_S, True, col)
    yy = y0 + 60
    for ln in lines:
        c.text(x0 + 22, yy, ln, TXT, False, txtcol)
        yy += LH
    return h


def build():
    c = Canvas(CREAM, 'arial')
    title(c)
    eras(c)
    shared_panel(c)
    pop_panel(c)
    band(c)
    P = Placer()
    cy = (AX_Y0 + AX_Y1) / 2
    fork_w, ours_w = 640, 520
    fork_lines = len(wrap(c, FORK[1], TXT, False, fork_w - 44))
    fork_top = 300
    fork_bot = fork_top + card_h(fork_lines)
    # the fork card is taller than a tier: it takes tiers 3 and 2 above at its x span
    P.reserve('up', 3, X_FORK - 30, X_FORK - 30 + fork_w, X_FORK)
    if fork_bot > ABOVE[3]:
        P.items.append(('up', 2, X_FORK - 30, X_FORK - 30 + fork_w, X_FORK))
    P.reserve('down', 3, X_FORK - 30, X_FORK - 30 + ours_w, X_FORK)
    todo = [(xr(pos), yr, txt, tag) for (pos, yr, txt, tag) in CHAIN]
    todo.sort(key=lambda t: -t[0])          # right to left: clusters form staircases
    sol = P.solve([t[0] for t in todo], CARD_W)
    assert sol, 'no layout found'
    placed = [(sd, tr, x0, x, yr, txt, tag) for (sd, tr, x0), (x, yr, txt, tag) in zip(sol, todo)]
    for side, tier, x0, x, yr, txt, tag in placed:
        draw_card(c, side, tier, x0, x, yr, txt, tag)
    head_card(c, X_FORK - 30, fork_w, fork_top, FORK[0], FORK[1], RED, mix(CREAM, RED, 0.12), 5, INK, X_FORK)
    head_card(c, X_FORK - 30, ours_w, BELOW[3], OURS[0], OURS[1], GREY, mix(PANEL, GRID, 0.5), 3, GREY, X_FORK,
              dashed=True, up=False)
    c.circle(X_FORK, cy, 30, fill=RED, outline=INK, w=4)
    c.circle(X_FORK, cy, 10, fill=CREAM)
    c.text(70, 2094, 'Sources: docs/canon/mexica-timeline.md (its rulings win), canon/mexica/factbook.md. ~ = approximate. '
           'New Fire years are 1507 + 52 n. Invented names and dates await a Nahuatl and a calendar consultant.',
           30, False, GREY)
    fret_strip(c, 2130, 30, 'eye')
    save(c, 'divergence')


if __name__ == '__main__':
    build()
