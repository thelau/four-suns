"""Federation fact board, Mexica (Excan Tlatoloyan, 2035). Code-drawn, 3840x2160; companion of factboard_mexica.py.

Data: canon/mexica/factbook.md (Levels 1-2 and data table), docs/canon/mexica.md "Geopolitics" (wins on forces and
partners), docs/canon/mexica-timeline.md. No figure here is new; every number is copied from those files.
Output: renders/current/mexica/fedboard.jpg
Run: python scripts/script_boards/fedboard_mexica.py
"""
import math

from factboard_common import panel, stackbar, donut
from factboard_mexica import nahua, numeral_size, decompose
from plate_util import (Canvas, K, RED, TURQ, CREAM, INK, OCHRE, JADE, BROWN, STONE, GREY, PANEL, GRID, PURPLE, BLUE,
                        PAL, g, wrap, para, fret_strip, save, mix)

# ------------------------------------------------------------------ data (factbook.md; geopolitics wins)
AGE = [('0-14', 21, OCHRE), ('15-64', 66, TURQ), ('65+', 13, RED)]
PRODUCTION = [('Services', 55, TURQ), ('Industry', 31, RED), ('Agriculture', 8, JADE), ('Extraction', 6, BROWN)]
OWNERSHIP = [('State', 28, INK), ('Calpolli, cooperatives', 34, JADE), ('Pochteca houses, private', 38, OCHRE)]
ENERGY = [('Solar', 38, OCHRE), ('Gas', 24, STONE), ('Hydro', 14, TURQ), ('Geothermal', 9, RED), ('Wind', 7, BLUE),
          ('Biomass', 5, JADE), ('Nuclear (civil)', 3, PURPLE)]
TRADE = [('China', 31), ('Free Caribbean', 12), ('Atlantic Republic, British North', 11), ('Tawantinsuyu', 9),
         ('Maynila', 7), ('Maya League', 6), ('Others', 24)]
FORCES = [('Eagle order', 'civil defence, rescue', 380000, RED), ('Jaguar order', 'professional army, 6-year volunteers',
          210000, OCHRE), ('Lake and sea flotilla', 'wing-sail catamarans, 12 escorts', 25000, TURQ),
          ('Sky and watch', 'drones, quake and cyber watch', 18000, BLUE)]
BUDGET = [('Eagle', 41, RED), ('Jaguar', 33, OCHRE), ('Flotilla', 13, TURQ), ('Watch, cyber, space', 8, BLUE),
          ('Veterans', 5, STONE)]
CITIES = [('place_tenochtitlan', 'Tenochtitlan', 30.0, 'capital; Tetzcoco and Tlacopan districts, 2.4 M each'),
          ('place_acapolco', 'Acapolco', 4.0, 'Pacific port, Silver Route hall'),
          ('place_coatzacualco', 'Coatzacualco', 3.5, 'Gulf and oil port'),
          ('place_zacatecco', 'Zacatecco', 3.0, 'silver, northern capital'),
          ('place_cholollan', 'Cholollan', 2.0, 'pilgrim city, member')]
for tbl in (AGE, PRODUCTION, OWNERSHIP, ENERGY, BUDGET):
    assert sum(v for _, v, _ in tbl) == 100, tbl
assert sum(v for _, v in TRADE) == 100

LAB, BIG, SUB = 34, 60, 30


def fig(c, x, y, label, value, unit='', sub=None, vsize=BIG):
    """Label over a big value with a unit; returns bottom y."""
    c.text(x, y, label, LAB, True, GREY)
    c.text(x, y + 42, value, vsize, True, INK)
    if unit:
        c.text(x + c.tw(value, vsize, True) + 12, y + 42 + vsize - 32, unit, SUB, False, GREY)
    yy = y + 42 + vsize + 10
    if sub:
        c.text(x, yy, sub, SUB, False, GREY)
        yy += 38
    return yy


# ------------------------------------------------------------------ title
def emblem(c, cx, cy, r):
    """State emblem (canon): a round turquoise mosaic disc with the cactus-on-rock glyph; no flag."""
    c.circle(cx, cy, r, fill=TURQ, outline=INK, w=4)
    for k in range(28):
        a = 2 * math.pi * k / 28
        c.circle(cx + (r - 9) * math.cos(a), cy + (r - 9) * math.sin(a), 4, fill=mix(TURQ, CREAM, 0.5))
    c.circle(cx, cy, r - 20, fill=CREAM, outline=INK, w=2)
    c.put(g('place_tenochtitlan'), cx - (r - 30), cy - (r - 30), 2 * (r - 30), 2 * (r - 30))


def title(c):
    fret_strip(c, 0, 46, 'fret')
    emblem(c, 120, 128, 70)
    c.text(214, 104, 'EXCAN TLATOLOYAN', 96, True, INK, anchor='lm')
    c.text(218, 170, 'Federation fact board, 2035 (year 10 Acatl)  ·  the Mexica Federation  ·  Cemanahuac', 36, False,
           GREY, anchor='lm')
    kx = 2200
    c.text(kx, 70, 'The pivot of a three-pole order', 34, True, INK)
    c.text(kx, 116, 'Atlantic Republic, China, the Federation; Tawantinsuyu the fourth power.', 34, False, GREY)
    c.text(kx, 160, 'Doctrine: "trade before treaty, treaty before war". Non-nuclear.', 34, False, GREY)


# ------------------------------------------------------------------ A: people and land
def panel_people(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'PEOPLE AND LAND', PAL)
    cw = (w - 56) / 2
    cells = [('Population', '150,000,000', '', 'peak about 155 M around 2050'),
             ('Area', '3.8 M', 'km²', 'within the mapped frontier'),
             ('Capital district', '30 M', '= 20 %', 'Tenochtitlan'),
             ('Density', '39', 'per km²', 'capital built-up: 15,000'),
             ('Urban', '78 %', '', 'no informal settlement'),
             ('Growth', '0.3 %', 'a year', 'net migration +0.15 M a year')]
    yy = y0 + 22
    for i, (lab, val, unit, sub) in enumerate(cells):
        cx_ = x + 28 + (i % 2) * cw
        if i % 2 == 0 and i:
            yy += 164
            c.line([(x + 28, yy - 12), (x + w - 28, yy - 12)], GRID, 2, curve=False)
        fig(c, cx_, yy, lab, val, unit, sub, vsize=52)
    yy += 164
    c.line([(x + 28, yy - 12), (x + w - 28, yy - 12)], GRID, 2, curve=False)
    c.text(x + 28, yy, 'Age, share of people:', LAB, True, GREY)
    lx = x + 28 + c.tw('Age, share of people:', LAB, True) + 24
    for lab, v, col in AGE:
        c.rect(lx, yy + 6, lx + 26, yy + 32, fill=col, outline=INK, w=2)
        c.text(lx + 36, yy + 19, lab, SUB, False, INK, anchor='lm')
        lx += 36 + c.tw(lab, SUB) + 30
    yy += 48
    spans = stackbar(c, x + 28, yy, w - 56, 48, [(v, col) for _, v, col in AGE], INK)
    for (lab, v, col), (a, b) in zip(AGE, spans):
        c.text((a + b) / 2, yy + 24, f'{v} %', SUB, True, CREAM if col != OCHRE else INK, anchor='mm')
    yy += 70
    c.line([(x + 28, yy), (x + w - 28, yy)], GRID, 2, curve=False)
    yy += 14
    small = [('Life expectancy', '77', 'capital 80'), ('Median age', '34', 'capital 37'),
             ('Children per woman', '1.9', 'rural; capital 1.6'), ('Literacy', '97 %', '')]
    sw = (w - 56) / 4
    for i, (lab, val, sub) in enumerate(small):
        sx = x + 28 + i * sw
        for j, ln in enumerate(wrap(c, lab, SUB, True, sw - 16)):
            c.text(sx, yy + j * 34, ln, SUB, True, GREY)
        c.text(sx, yy + 76, val, 52, True, INK)
        if sub:
            c.text(sx, yy + 138, sub, SUB, False, GREY)
    assert yy + 172 < y + h - 4, (yy, y + h)


# ------------------------------------------------------------------ B: the federation
def box(c, x, y, w, h, title_, body, col, fill, tsize=36):
    c.rect(x, y, x + w, y + h, fill=fill, outline=col, w=3, r=10)
    c.text(x + 18, y + 14, title_, tsize, True, INK)
    if body:
        yy = y + 14 + tsize + 10
        for ln in wrap(c, body, SUB, False, w - 36):
            c.text(x + 18, yy, ln, SUB, False, GREY)
            yy += 36


def panel_fed(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'MEMBERS AND PROVINCES', PAL)
    colw = (w - 56 - 2 * 24) / 3
    cols = [x + 28 + i * (colw + 24) for i in range(3)]
    heads = [('The Triple Alliance', 'three seats', RED), ('Members, with veto', 'on war and on the pohua rule', OCHRE),
             ('Treaty provinces', 'no veto; pay a contribution', TURQ)]
    hy = y0 + 22
    for cx_, (t, s, col) in zip(cols, heads):
        c.rect(cx_, hy, cx_ + colw, hy + 8, fill=col)
        c.text(cx_, hy + 22, t, 38, True, INK)
        c.text(cx_, hy + 70, s, SUB, False, GREY)
    by = hy + 122
    core = [('Tenochtitlan', 'Huey Tlatoani, Tlatocan'), ('Tetzcoco', 'high court, codex archive'),
            ('Tlacopan', 'treasury, tax office')]
    members = [('Tlaxcallan', 'Flower Treaty, 1611'), ('Purepecha', 'copper mint, Tzintzuntzan'),
               ('Cholollan', ''), ('Metztitlan', ''), ('Yopitzinco', '')]
    provinces = [('Oaxaca', ''), ('Huasteca', ''), ('Gulf coast', ''), ('Xoconochco', 'cacao, quetzal sanctuaries')]
    bottom = y + h - 290
    for cx_, items, col in ((cols[0], core, RED), (cols[1], members, OCHRE), (cols[2], provinces, TURQ)):
        hs = [(60 + 36 * len(wrap(c, b, SUB, False, colw - 36))) if b else 58 for _, b in items]
        gap = (bottom - by - sum(hs)) / (len(items) - 1)
        gap = min(gap, 22)
        assert gap >= 8, (items[0], gap)
        yy = by
        for (t, b), hh in zip(items, hs):
            box(c, cx_, yy, colw, hh, t, b, col, mix(PANEL, col, 0.10))
            yy += hh + gap
        assert yy - gap <= bottom + 1, (t, yy, bottom)
    # Tlatocan bar
    ty = y + h - 262
    c.line([(x + 28, ty - 12), (x + w - 28, ty - 12)], GRID, 2, curve=False)
    c.text(x + 28, ty + 4, 'Tlatocan, 612 delegates', LAB, True, INK)
    nahua(c, x + 28 + c.tw('Tlatocan, 612 delegates', LAB, True) + 24, ty - 4, 612, 26)
    assert numeral_size(decompose(612), 26)[1] - 4 < 84
    sb = stackbar(c, x + 28, ty + 88, w - 56, 50, [(330, RED), (282, OCHRE)], INK)
    c.text(sb[0][0] + 16, ty + 113, '330  altepetl and calpolli leagues', SUB, True, CREAM, anchor='lm')
    c.text(sb[1][0] + 16, ty + 113, '282  members and treaty provinces', SUB, True, INK, anchor='lm')
    ye = para(c, x + 28, ty + 152, 'Huey Tlatoani elected by the Tlatocan for 13 years (term 2027-2040); the '
              'Cihuacoatl heads the government. Every adult from 16 votes by clay bead; turnout 74 %.', SUB, w - 56,
              GREY, lh=36)
    assert ye < y + h - 6, (ye, y + h)


# ------------------------------------------------------------------ C: cities and routes
def panel_cities(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'CITIES', PAL, sub='people, millions')
    yy = y0 + 24
    bx0 = x + 140
    bw = w - 28 - bx0 + x - 130
    for gl, nm, m, note in CITIES:
        c.put(g(gl), x + 28, yy + 4, 84, 84)
        c.text(bx0, yy + 2, nm, 38, True, INK)
        c.text(bx0 + c.tw(nm, 38, True) + 16, yy + 10, note, SUB, False, GREY)
        bl = bw * m / 30
        c.rect(bx0, yy + 52, bx0 + bl, yy + 88, fill=RED if m == 30 else mix(PANEL, RED, 0.55), outline=INK, w=2)
        c.text(bx0 + bl + 14, yy + 70, f'{m:g} M', 36, True, INK, anchor='lm')
        yy += 104
    yy += 6
    c.line([(x + 28, yy), (x + w - 28, yy)], GRID, 2, curve=False)
    yy += 20
    c.text(x + 28, yy, 'SEA ROUTES', LAB, True, GREY)
    yy += 52
    routes = [(TURQ, 'Silver Route', 'Acapolco to Maynila, about three weeks'),
              (BLUE, 'Gulf Route', 'Coatzacualco to Havana and the Free Caribbean'),
              (OCHRE, 'Tehuantepec freight maglev', 'joins the Pacific and Gulf gateways')]
    for col, t, b in routes:
        c.line([(x + 30, yy + 20), (x + 100, yy + 20)], col, 10)
        c.text(x + 124, yy, t, LAB, True, INK)
        bx = x + 124 + c.tw(t, LAB, True) + 18
        assert bx + c.tw(b, LAB) < x + w - 28, t
        c.text(bx, yy, b, LAB, False, GREY)
        yy += 60
    assert yy < y + h - 10, (yy, y + h)


# ------------------------------------------------------------------ D: economy
def panel_economy(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'ECONOMY', PAL, sub='"cacao counts, cloth carries, silver keeps"')
    yy = y0 + 22
    c.text(x + 28, yy, 'GDP-equivalent, international dollars', LAB, True, GREY)
    c.text(x + 28, yy + 42, '3.9 trillion', 72, True, INK)
    yy += 140
    cw = (w - 56) / 3
    for i, (lab, val, sub) in enumerate([('Per head', '26,000', 'capital 52,000'), ('Growth', '2.1 %', 'a year, falling'),
                                         ('Gini', '0.31', 'no property market')]):
        fig(c, x + 28 + i * cw, yy, lab, val, '', sub, vsize=52)
    yy += 172
    for title_, tbl in (('Production', PRODUCTION), ('Ownership', OWNERSHIP)):
        c.line([(x + 28, yy - 10), (x + w - 28, yy - 10)], GRID, 2, curve=False)
        c.text(x + 28, yy + 4, title_, LAB, True, GREY)
        yy += 50
        spans = stackbar(c, x + 28, yy, w - 56, 46, [(v, col) for _, v, col in tbl], INK)
        for (lab, v, col), (a, b) in zip(tbl, spans):
            if b - a > 70:
                c.text((a + b) / 2, yy + 23, f'{v} %', SUB, True, CREAM if col in (INK, RED, JADE, BROWN, TURQ) else INK,
                       anchor='mm')
        yy += 62
        lx = x + 28
        for lab, v, col in tbl:
            t = lab if v > 6 or len(tbl) == 3 else f'{lab} {v} %'
            c.rect(lx, yy + 4, lx + 26, yy + 30, fill=col, outline=INK, w=2)
            c.text(lx + 36, yy + 17, t, SUB, False, INK, anchor='lm')
            lx += 36 + c.tw(t, SUB) + 30
        yy += 60
    c.line([(x + 28, yy - 10), (x + w - 28, yy - 10)], GRID, 2, curve=False)
    for i, (lab, val, sub) in enumerate([('Tax take', '24 %', 'of GDP'), ('Exports', '22 %', 'of GDP'),
                                         ('R and D', '2.1 %', 'of GDP')]):
        fig(c, x + 28 + i * cw, yy + 6, lab, val, sub, None, vsize=52)
    assert yy + 6 + 104 < y + h - 10, (yy, y + h)


# ------------------------------------------------------------------ E: energy
def panel_energy(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'ELECTRICITY', PAL, sub='share of generation')
    cx, cy, ro, ri = x + w / 2, y0 + 226, 196, 104
    donut(c, cx, cy, ro, ri, [(v, col) for _, v, col in ENERGY], INK, PANEL)
    c.put(g('warn_voltage'), cx - 40, cy - 40, 80, 80)
    yy = y0 + 450
    colw = (w - 56) / 2
    for i, (lab, v, col) in enumerate(ENERGY):
        lx = x + 28 + (i % 2) * colw
        ly = yy + (i // 2) * 50
        c.rect(lx, ly + 4, lx + 28, ly + 32, fill=col, outline=INK, w=2)
        c.text(lx + 40, ly + 18, lab, SUB, False, INK, anchor='lm')
        c.text(lx + colw - 20, ly + 18, f'{v} %', SUB, True, INK, anchor='rm')
    yy += 4 * 50 + 6
    c.line([(x + 28, yy), (x + w - 28, yy)], GRID, 2, curve=False)
    yy = para(c, x + 28, yy + 14, 'Four civil reactors in the arid north, none within 300 km of the volcanic belt. '
              'Oil is exported. 2.4 t CO2 a head.', SUB, w - 56, GREY, lh=36)
    assert yy < y + h - 10, (yy, y + h)


# ------------------------------------------------------------------ F: trade
def panel_trade(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'TRADE PARTNERS', PAL, sub='share of trade')
    yy = y0 + 26
    bx0 = x + 28
    bw = w - 56 - 110
    for nm, v in TRADE:
        c.text(bx0, yy, nm, LAB, False, INK)
        bl = bw * v / 31
        col = RED if nm == 'China' else (GREY if nm == 'Others' else mix(PANEL, RED, 0.55))
        c.rect(bx0, yy + 44, bx0 + bl, yy + 70, fill=col, outline=INK, w=2)
        c.text(bx0 + bl + 14, yy + 57, f'{v} %', 34, True, INK, anchor='lm')
        yy += 80
    c.line([(x + 28, yy), (x + w - 28, yy)], GRID, 2, curve=False)
    yy += 14
    c.text(x + 28, yy, 'Sells', LAB, True, GREY)
    yy = para(c, x + 140, yy, 'chocolate, cacao, cochineal, textiles, silver bullion, composites, vaccines',
              SUB, w - 168, INK, lh=36)
    yy += 8
    c.text(x + 28, yy, 'Buys', LAB, True, GREY)
    yy = para(c, x + 140, yy, 'chips and AI hardware, lithium, copper, tin, sugar, tobacco, grain', SUB, w - 168, INK,
              lh=36)
    assert yy < y + h - 10, (yy, y + h)


# ------------------------------------------------------------------ G: forces
def panel_forces(c, x, y, w, h):
    y0 = panel(c, x, y, w, h, 'FORCES', PAL, sub='the dike doctrine: denial and resilience')
    yy = y0 + 24
    bw = w - 56 - 190
    for nm, sub, n, col in FORCES:
        c.text(x + 28, yy, nm, LAB, True, INK)
        c.text(x + 28 + c.tw(nm, LAB, True) + 14, yy + 4, sub, SUB, False, GREY)
        bl = max(6, bw * n / 380000)
        c.rect(x + 28, yy + 46, x + 28 + bl, yy + 78, fill=col, outline=INK, w=2)
        c.text(x + 28 + bl + 14, yy + 62, f'{n:,}', 34, True, INK, anchor='lm')
        yy += 96
    c.text(x + 28, yy, 'Calpolli reservists', LAB, True, INK)
    c.text(x + w - 28, yy - 6, '4.2 M', 52, True, INK, anchor='ra')
    c.text(x + 28, yy + 42, '12 days a year; one service year at 18, about 1.6 M a year', SUB, False, GREY)
    yy += 96
    c.line([(x + 28, yy), (x + w - 28, yy)], GRID, 2, curve=False)
    yy += 14
    c.text(x + 28, yy, 'Budget 2.3 % of GDP, about 90 billion', LAB, True, INK)
    yy += 50
    spans = stackbar(c, x + 28, yy, w - 56, 44, [(v, col) for _, v, col in BUDGET], INK)
    for (lab, v, col), (a, b) in zip(BUDGET, spans):
        if b - a > 60:
            c.text((a + b) / 2, yy + 22, f'{v} %', SUB, True, CREAM if col in (RED, BLUE, TURQ) else INK, anchor='mm')
    yy += 56
    lx = x + 28
    for lab, v, col in BUDGET:
        tw_ = c.tw(lab, SUB) + 66
        if lx + tw_ > x + w - 28:
            lx = x + 28
            yy += 40
        c.rect(lx, yy + 6, lx + 22, yy + 28, fill=col, outline=INK, w=2)
        c.text(lx + 30, yy + 17, lab, SUB, False, INK, anchor='lm')
        lx += tw_
    yy += 52
    c.line([(x + 28, yy), (x + w - 28, yy)], GRID, 2, curve=False)
    yy = para(c, x + 28, yy + 12, 'No nuclear weapons, by decision (Law of the Fifth Sun, 1975). The AI counts, '
              'never selects a target; two-key release. Last war: the 1780s.', SUB, w - 56, INK, lh=36)
    assert yy < y + h - 8, (yy, y + h)


def build():
    c = Canvas(CREAM, 'arial')
    title(c)
    r1y, r1h = 214, 920
    r2y, r2h = 1156, 900
    panel_people(c, 40, r1y, 1000, r1h)
    panel_fed(c, 1060, r1y, 1500, r1h)
    panel_cities(c, 2580, r1y, 1220, r1h)
    panel_economy(c, 40, r2y, 1000, r2h)
    panel_energy(c, 1060, r2y, 760, r2h)
    panel_trade(c, 1840, r2y, 900, r2h)
    panel_forces(c, 2760, r2y, 1040, r2h)
    c.text(60, 2092, 'Figures are canon estimates (canon/mexica/factbook.md; docs/canon/mexica.md "Geopolitics" wins on '
           'forces and partners). All are INVENTED for this world; names await a Nahuatl consultant.', 30, False, GREY)
    fret_strip(c, 2130, 30, 'eye')
    save(c, 'fedboard')


if __name__ == '__main__':
    build()
