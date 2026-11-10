"""Historical figures plate, Mexica (Cemanahuac). Code-drawn, 3840x2160 (text allowed: it is code, not a render).

Source of every name, date and role: docs/canon/mexica.md, "Historical figures (23 ...)" (items 1-23, tags A / A to 1520 /
I), cross-checked with docs/canon/mexica-timeline.md and content/worlds/mexica/sections/notables.md. No portraits.
Upper lane: people of our history (filled mark = attested; half mark = real, life after 7 July 1520 belongs to this
world). Lower lane: people invented for this world (hollow mark). Bars: life or reign years the canon gives.
Engine: figures_common.py. Look: divergence_mexica.py (plate_util palette, fret strips).
Output: renders/current/mexica/figures.jpg
Run: python scripts/script_boards/figures_mexica.py
"""
from plate_util import (Canvas, RED, CREAM, INK, OCHRE, BROWN, STONE, GREY, PANEL, GRID,
                        g, fret_strip, save, mix)
import figures_common as F
from figures_common import Fig

TP = 1520.51          # 7 July 1520, Otumba

FIGS = [
    # people of our history (lives as the sources record them; half marks: after 7 July 1520 the life is this world's)
    Fig('Tlacaelel', 'c. 1397-1487', 'cihuacoatl to several rulers; shapes the state cult and offices', 'A',
        rng=(1397, 1487)),
    Fig('Itzcoatl', 'r. 1427-1440', 'founds the Triple Alliance with Tetzcoco and Tlacopan, 1428', 'A', 1428,
        span=(1427, 1440)),
    Fig('Nezahualcoyotl', '1402-1472', 'ruler of Tetzcoco, poet and lawgiver; builds the dike of 1449', 'A', 1449,
        span=(1402, 1472)),
    Fig('Nezahualpilli', '1464-1515', 'ruler of Tetzcoco from 1472, astronomer and judge', 'A', 1472,
        span=(1464, 1515)),
    Fig('Ahuitzotl', 'r. 1486-1502', 'dedicates the Templo Mayor in 1487', 'A', 1487, span=(1486, 1502)),
    Fig('Motecuhzoma Xocoyotzin', 'r. 1502-1520', 'lights the New Fire of 1507; receives Cortés in 1519', 'A', 1507,
        span=(1502, 1520.49)),
    Fig('Malintzin', 'c. 1500-?', 'Nahua interpreter; after Otumba she stays in Tlaxcallan', 'AD', 1519),
    Fig('Cuitlahuac', 'c. 1476-1534', 'tlatoani from June 1520; survives the smallpox and rules to 1534', 'AD',
        1520.495, span=(1476, 1534)),
    Fig('Hernán Cortés', '1485-1520', 'lands in 1519; killed at Otumba on 7 July 1520', 'AD', TP, span=(1485, TP)),
    Fig('Xicotencatl the Younger', 'c. 1484-?', 'Tlaxcaltec captain; sends the Spanish survivors to Cuba, 1521', 'AD',
        1521),
    Fig('Cuauhtemoc', 'r. 1534-1561', 'Huey Tlatoani; closes the causeways in the smallpox of 1558', 'AD', 1534,
        span=(1534, 1561)),
    # invented for this world
    Fig('Michin Acatzin', 'fl. 1537-1560s', 'Pacific pilot; sails home with the first Fujian junk', 'I', 1537),
    Fig('Ameyaltzin', 'fl. 1558', 'nurses the sick on Tepetzinco in the smallpox of 1558', 'I', 1558),
    Fig('Lin Shou', 'fl. 1570s', 'Fujian smith; builds the first forges at Zacatecco', 'I', rng=(1570, 1579)),
    Fig('Xiuhcozcatl and Quiauhtzin of Tizatlan', '1611', 'Huey Tlatoani and Tlaxcaltec lord; sign the Flower Treaty at the New Fire', 'I',
        1611),
    Fig('Tlazohtzin of Tetzcoco', 'c. 1612-1680', 'priest-theologian; his teaching becomes the reform of 1663', 'I',
        1663, span=(1612, 1680)),
    Fig('Mixtli Ocotzin', 'r. 1790-1819', 'last Huey Tlatoani for life; accepts the 13-year term in 1819', 'I', 1819,
        span=(1790, 1819)),
    Fig('Atototl', 'fl. 1800-1830', 'physician; brings the cowpox vaccine about 1805', 'I', 1805, span=(1800, 1830)),
    Fig('Nenetzin Tochtli', '1871-1950', 'Tetzcoco jurist; drafts the New Fire laws of 1923', 'I', 1923,
        span=(1871, 1950)),
    Fig('Chimalxochitl', '1902-1979', 'film-maker; her Otumba (1934) is the founding film', 'I', 1934,
        span=(1902, 1979)),
    Fig('Cuetlachcihuatl', '1941-2016', 'seismologist; her network gives the quake warning of 1991', 'I', 1991,
        span=(1941, 2016)),
    Fig('Ayauhcoatl Tecuhtli', 'b. 1968', 'former dike engineer; Huey Tlatoani 2027-2040', 'I', 2027,
        span=(1968, 2035)),
    Fig('Huitzilin Tepetl', 'b. 1994', 'Tlatelolco women\'s ulama captain; titles 2019, 2022, 2034', 'I', 2019,
        span=(1994, 2035)),
]
assert len(FIGS) == 23
N_REAL = sum(f.status != 'I' for f in FIGS)

AXIS = F.Axis([(1390, 200), (1520, 1720), (1620, 2160), (1800, 2560), (1900, 2900), (2035, 3740)])
TICKS = [1400, 1425, 1450, 1475, 1500, 1550, 1600, 1700, 1800, 1850, 1900, 1950, 2000, 2035]


def marker(c, x, y, f, r=16):
    """As on the divergence plate: filled = attested, half = real and redirected, hollow = invented."""
    tag = getattr(f, 'status', f)
    if tag == 'A':
        c.circle(x, y, r, fill=RED, outline=INK, w=3)
    elif tag == 'AD':
        c.circle(x, y, r, fill=PANEL, outline=INK, w=3)
        c.d.pieslice([c.s(x - r), c.s(y - r), c.s(x + r), c.s(y + r)], 90, 270, fill=RED)
        c.circle(x, y, r, outline=INK, w=3)
    else:
        c.circle(x, y, r, fill=PANEL, outline=RED, w=5)


def tp_marker(c, x, y):
    c.circle(x, y, 30, fill=RED, outline=INK, w=4)
    c.circle(x, y, 10, fill=CREAM)


T = dict(
    ink=INK, grey=GREY, panel=PANEL, grid=GRID, accent=RED, flag_txt=CREAM,
    lane_up=mix(PANEL, STONE, 0.22), lane_down=PANEL,
    tab_up=BROWN, tab_down=INK, tab_txt=CREAM, axis=INK, axis_txt=OCHRE,
    when_col=lambda f: RED, mark_col=lambda f: RED, mark_col_up=RED,
    marker=marker, tp_marker=tp_marker, leader=F.thin_leader(mix(GRID, INK, 0.25)),
)


def header(c):
    fret_strip(c, 0, 46, 'fret')
    c.put(g('place_tenochtitlan'), 50, 64, 120, 120)
    c.text(196, 104, 'HISTORICAL FIGURES', 96, True, INK, anchor='lm')
    c.text(200, 170, f'Cemanahuac, 1397 to 2035: {len(FIGS)} people by date, real before Otumba and of this world '
           'after it', 36, False, GREY, anchor='lm')
    F.legend_row(c, 1700, 104, [
        (lambda c_, x, y: marker(c_, x, y, 'A'), 'attested in our history'),
        (lambda c_, x, y: marker(c_, x, y, 'AD'), 'real person; life after 7 July 1520 is this world\'s'),
        (lambda c_, x, y: marker(c_, x, y, 'I'), 'invented for this world'),
    ], size=32, gap=40)
    F.legend_row(c, 2380, 170, [
        (lambda c_, x, y: c_.rect(x - 18, y - 5, x + 18, y + 5, fill=mix(RED, PANEL, 0.55), r=5),
         'life, reign or active years'),
        (lambda c_, x, y: F.range_bar(c_, x - 18, x + 18, y, RED, 'A'), 'a span with no exact year'),
    ], size=32, gap=40)


def build():
    c = Canvas(CREAM, 'arial')
    header(c)
    cfg = dict(
        axis=AXIS, ticks=TICKS, tp=TP, axis_from=1390,
        tp_flag='TURNING POINT, 7 JULY 1520: Hernán Cortés dies at Otumba and the coastal smallpox outbreak burns out',
        tabs=(('OUR HISTORY', f'{N_REAL} real people'), ('THIS WORLD', f'{len(FIGS) - N_REAL} invented people')),
    )
    F.build_plate(c, T, FIGS, cfg)
    c.text(70, 2084, 'Sources: the Four Suns canon of the Mexica, Historical figures (23 entries). Each mark sits at '
           'the year that defines the person; the axis changes scale at each labelled stretch. c. = about, r. = reigned, fl. = active, b. = born. No portraits. '
           'Invented names await a Nahuatl consultant.', 30, False, GREY, anchor='lm')
    fret_strip(c, 2130, 30, 'eye')
    save(c, 'figures')


if __name__ == '__main__':
    build()
