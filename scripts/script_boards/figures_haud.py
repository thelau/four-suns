"""Historical figures plate, the Longhouse Confederacy (Haudenosaunee). Code-drawn, 3840x2160 (text allowed: code).

Source of every name, date, nation, clan and role: docs/canon/haudenosaunee.md, "Historical figures (1 Nov 2026; keeper
ruling, binding)", table rows 1-24 and rules 1-5, cross-checked with content/worlds/haud/sections/notables.md.
Rule 5 is followed: no faces; each person is a dated node with a nation colour, a clan plaque where the canon names the
clan, and the place in the text; the founders are one undated band at the left (the Peacemaker by his title only).
Marks: filled = attested in our history; half = real person or event kept from our history after 1633-34 (canon tags
AD and A, AD); hollow = invented for this world (canon I and C). Public figures only; nothing from the never-shown list.
Engine: figures_common.py. Look: divergence_haud.py (plate_haud_common).
Output: renders/current/haudenosaunee/figures.jpg
Run: python scripts/script_boards/figures_haud.py
"""
from plate_haud_common import (new_canvas, header, footer, save, mix, K, NATION, PURPLE, WHITE, TAN, OXBLOOD,
                               OLIVE, INK, GREY, PANEL, GRID, BG)
import haudenosaunee as HD
import figures_common as F
from figures_common import Fig

TP = 1633.5           # 1633-34: the smallpox never sweeps the Mohawk country; the colonies stay coastal
# Tuscarora has no colour in the five-nation kit: tan, from the canon's Tuscarora dress tendency (sage, tan and rust;
# docs/canon/haudenosaunee.md, Nation); olive read too close to the Seneca green. Keeper ruling, 10 Nov 2026.
NAT = dict(NATION, Tuscarora=TAN)

FOUNDERS = [
    ('The Peacemaker', 'known by his title; brought the Great Law of Peace'),
    ('Hiawatha', 'carried his words; the five-nation belt keeps his name'),
    ('Jigonhsasee, Mother of Nations', 'the first to accept the Great Law'),
    ('Tadodaho', 'the Onondaga leader who resisted longest, then accepted; the council\'s chair carries his name today'),
]

FIGS = [
    # real people (A), and real people or events kept from our history after the turning point (AD)
    Fig('Samuel de Champlain', 'c. 1567-1635', 'founds Québec (1608); fights a Mohawk force (1609)', 'A', 1608,
        span=(1567, 1635)),
    Fig('Henry Hudson', 'd. 1611', 'sails up the river in 1609 and opens the Dutch trade', 'A', 1609),
    Fig('Harmen Meyndertsz van den Bogaert', '1612-1648', 'journal of 1634-35; here he finds the towns full', 'AD',
        1634.9, span=(1612, 1648)),
    Fig('Simon Le Moyne', '1604-1665', 'Jesuit at the Onondaga salt springs, 1654', 'AD', 1654, span=(1604, 1665)),
    Fig('Joseph-François Lafitau and a Mohawk woman herbalist', '1716', 'identify ginseng near Montréal', 'AD', 1716,
        nation='Mohawk'),
    Fig('Onesimus', 'fl. 1706-1721', 'enslaved West African man in Boston; teaches inoculation', 'AD', 1721,
        span=(1706, 1721)),
    # invented for this world (I), including the canon's people of 2035 (C)
    Fig('The Turtle clan mother of the Mohawk at the Eastern Door', 'fl. 1655-1680',
        '"hold at the door, review, adopt"; the 1661 flats sale', 'I', 1661, span=(1655, 1680), nation='Mohawk',
        clan='turtle'),
    Fig('The Onondaga speaker at the salt springs', 'fl. 1655-1701', 'speaks at the Montréal council of 1701', 'I',
        1701, span=(1655, 1701), nation='Onondaga'),
    # the migration is attested [A]; no single leader is named in our sources, so the speaker is an invented office-holder
    # [I], like the Turtle clan mother at the 1661 flats sale (decisions log 1 Nov: 10 real, 14 invented). Keeper, 10 Nov.
    Fig('The Tuscarora speaker who led the families north', 'fl. 1713-1722',
        'from Carolina; the sixth nation, 1722', 'I', 1722, span=(1713, 1722), nation='Tuscarora'),
    Fig('A Seneca midwife of the Heron clan', 'fl. 1721-1760', 'makes inoculation a clan-house duty', 'I',
        rng=(1721, 1760), nation='Seneca', clan='heron'),
    Fig('The Mohawk runner of 1856', '1856', 'closes the rail at Skahnéhtati; turns back a militia', 'I', 1856,
        nation='Mohawk'),
    Fig('Simon Longbridge', 'Mohawk, 1858-1931', 'leads the first cooperative ironwork crew, 1886', 'I', 1886,
        span=(1858, 1931), nation='Mohawk'),
    Fig('Lydia Stillfalls', 'Seneca, 1861-1940', 'Onguiaahra clan mother; caps the Niagara diversion at a third, 1896', 'I', 1896,
        span=(1861, 1940), nation='Seneca'),
    Fig('Harold Twocreeks', 'Onondaga, 1889-1962', 'plays the first indoor game, 1911', 'I', 1911, span=(1889, 1962),
        nation='Onondaga'),
    Fig('Agnes Westhill', 'Cayuga, 1898-1979', 'botanist; the elm and ash quarantine of the 1930s', 'I',
        rng=(1930, 1939), span=(1898, 1979), nation='Cayuga'),
    Fig('Clara Ridgeline', 'Oneida, 1911-1988', 'engineer of the Long Market Box, 1954', 'I', 1954, span=(1911, 1988),
        nation='Oneida'),
    Fig('Rachel Northbank', 'Cayuga, 1931-2009', 'novelist of ironwork households', 'I', rng=(1931, 2009),
        nation='Cayuga'),
    Fig('Jonah Swiftwater', 'Seneca, b. 1979', 'lacrosse captain; coaches the 2027 cup winners', 'I', 2027,
        span=(1979, 2035), nation='Seneca'),
    Fig('Edith Longmarsh', 'Onondaga, living', 'convener of the Mothers\' Table in 2035', 'I', 2034.6,
        nation='Onondaga', clan='turtle'),
    Fig('Nadine Stillwater', 'Onondaga, b. 2008', 'speaker of the Youth Council in 2035', 'I', 2035,
        span=(2008, 2035), nation='Onondaga', clan='turtle'),
]
assert len(FIGS) + len(FOUNDERS) == 24
N_REAL = sum(f.status != 'I' for f in FIGS) + len(FOUNDERS)

FOUNDERS_X1 = 2000
AXIS = F.Axis([(1600, 470), (1740, 2000), (1850, 2380), (1900, 2620), (2035, 3740)])
TICKS = [1600, 1625, 1650, 1675, 1700, 1725, 1750, 1800, 1850, 1900, 1950, 2000, 2035]


def marker(c, x, y, f, r=15):
    tag = getattr(f, 'status', f)
    if tag == 'A':
        c.circle(x, y, r, fill=PURPLE, outline=INK, w=3)
    elif tag == 'AD':
        c.circle(x, y, r, fill=PANEL, outline=INK, w=3)
        c.d.pieslice([c.s(x - r), c.s(y - r), c.s(x + r), c.s(y + r)], 90, 270, fill=PURPLE)
        c.circle(x, y, r, outline=INK, w=3)
    else:
        c.circle(x, y, r, fill=PANEL, outline=OXBLOOD, w=5)


def prefix_w(c, f):
    w = 0
    if 'nation' in f.kw:
        w += 30 + 12
    if 'clan' in f.kw:
        w += 50 + 12
    return w


def prefix(c, x, y, f):
    if 'nation' in f.kw:
        c.rect(x, y - 15, x + 30, y + 15, fill=NAT[f.kw['nation']], outline=INK, w=2, r=5)
        x += 42
    if 'clan' in f.kw:
        HD.clan_plaque(HD.Pen(c.im, K), f.kw['clan'], x, y - 25, 50)


def axis_fn(c, T, cfg, ay0, ay1):
    X = cfg['axis']
    # the undated stretch: tradition, no fixed date
    xu0, xu1 = F.AX_L - 24, X(1600) - 60     # leaves room for the whole '1600' label
    c.rect(xu0, ay0, xu1, ay1, fill=mix(PURPLE, PANEL, 0.55), r=10)
    for k in range(int((xu1 - xu0) // 22)):
        xx = xu0 + 12 + k * 22
        c.line([(xx, ay1 - 6), (xx + 16, ay0 + 6)], mix(PURPLE, PANEL, 0.35), 3, curve=False)
    c.text((xu0 + xu1) / 2, (ay0 + ay1) / 2, 'tradition', 30, True, WHITE, anchor='mm')
    c.rect(X(1600) - 50, ay0, F.AX_R + 20, ay1, fill=INK, r=10)
    for t in cfg['ticks']:
        x = X(t)
        c.line([(x, ay0), (x, ay0 + 10)], WHITE, 3, curve=False)
        c.line([(x, ay1 - 10), (x, ay1)], WHITE, 3, curve=False)
        c.text(x, (ay0 + ay1) / 2, str(t), 30, True, WHITE, anchor='mm')


def tp_marker(c, x, y):
    c.rect(x - 30, y - 31, x + 30, y + 31, fill=OXBLOOD, r=8)


T = dict(
    ink=INK, grey=GREY, panel=PANEL, grid=GRID, accent=OXBLOOD, flag_txt=WHITE,
    lane_up=PANEL, lane_down=mix(PANEL, TAN, 0.10),
    tab_up=PURPLE, tab_down=OXBLOOD, tab_txt=WHITE,
    when_col=lambda f: PURPLE if f.status != 'I' else OXBLOOD,
    mark_col=lambda f: PURPLE if f.status != 'I' else OXBLOOD, mark_col_up=PURPLE,
    marker=marker, tp_marker=tp_marker, leader=F.thin_leader(mix(GRID, INK, 0.2)), axis_fn=axis_fn,
    prefix_w=prefix_w, prefix=prefix,
)


def build():
    c = new_canvas()
    header(c, 'record', 'HISTORICAL FIGURES',
           f'From the founding to 2035: {len(FIGS) + len(FOUNDERS)} people by date, nation and clan; no faces')
    x = 2160
    for tag, lab in (('A', 'attested in our history'), ('AD', 'real, kept from our history after 1633'),
                     ('I', 'invented for this world')):
        marker(c, x + 16, 84, tag)
        c.text(x + 44, 84, lab, 32, False, INK, anchor='lm')
        x += 44 + c.tw(lab, 32) + 40
    assert x < F.W, x
    x = 2160
    for nat in ('Onondaga', 'Mohawk', 'Oneida', 'Cayuga', 'Seneca', 'Tuscarora'):
        c.rect(x, 156, x + 30, 186, fill=NAT[nat], outline=INK, w=2, r=5)
        c.text(x + 42, 171, nat, 32, False, INK, anchor='lm')
        x += 42 + c.tw(nat, 32) + 34
    HD.clan_plaque(HD.Pen(c.im, K), 'turtle', x, 146, 50)
    c.text(x + 62, 171, 'clan, where named', 32, False, INK, anchor='lm')
    assert x + 62 + c.tw('clan, where named', 32) < F.W - 30
    cfg = dict(
        axis=AXIS, ticks=TICKS, tp=TP, axis_from=1600,
        tp_flag='TURNING POINT, 1633-34: the 1600s epidemics never come and the colonies stay coastal',
        tabs=(('OUR HISTORY', f'{N_REAL} real people'),
              ('THIS WORLD', f'{len(FIGS) + len(FOUNDERS) - N_REAL} invented people')),
        undated=dict(x1=FOUNDERS_X1, title='THE FOUNDERS: KNOWN BY TRADITION, NO FIXED DATE', rows=FOUNDERS),
    )
    out = F.build_plate(c, T, FIGS, cfg)
    # a life bar that starts before the axis (1600) ends in a left-pointing arrowhead instead of a false start
    X = AXIS
    for f, yy, _ in out['rows']:
        if f.span and f.span[0] < 1600:
            col = mix(T['mark_col'](f), T['lane_up'] if f.lane == 'up' else T['lane_down'], 0.55)
            x0 = X(1600)
            c.poly([(x0 - 26, yy), (x0 + 2, yy - 14), (x0 + 2, yy + 14)], fill=col)
    footer(c, 'Source: the Four Suns canon of the Haudenosaunee, Historical figures. Before the 1880s invented people are '
              'named by office, clan and nation only. Marks at the year that defines the person; bars: life or active years; '
              'an arrow: before 1600.')
    save(c, 'figures')


if __name__ == '__main__':
    build()
