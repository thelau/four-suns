"""MAP 4 - HAUDENOSAUNEE WORLD, 2035"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shapely.geometry import box, Polygon
from shapely.ops import unary_union
from common import *
from common import _has
from mapkit import poly
import render

HAUD = '#2f6b4f'
ALLIED = '#93bf9f'
NEUTRAL = '#c6deb1'
WENDAT = '#d8d2a2'
ERIE = '#ead9aa'
SUSQ = '#cdb79c'
LENAPE = '#dcc3b6'
ANISH = '#b5c79c'
OTHER_IND_FC, OTHER_IND_HC = '#eceee4', '#c5cbb8'
WENRO = '#e2bf9a'
HUNT_FC, HUNT_HC = '#f2eedf', '#c4b27e'
WHIT_FC, WHIT_HC = '#f0e6de', '#c9a48e'
MAHICAN = '#cbc3d9'
TK_OUT = '#1f3a2c'
PETUN = '#d6c6cf'
ADOPT_FC = '#b7d3bf'

english = english_colonies()
nfrance = new_france()
def sm(pts, n=2):
    """Chaikin corner cutting with fixed end points: turns a hand-drawn polyline into an organic curve."""
    pts = list(pts)
    for _ in range(n):
        out = [pts[0]]
        for (x0, y0), (x1, y1) in zip(pts[:-1], pts[1:]):
            out += [(0.75 * x0 + 0.25 * x1, 0.75 * y0 + 0.25 * y1), (0.25 * x0 + 0.75 * x1, 0.25 * y0 + 0.75 * y1)]
        out.append(pts[-1])
        pts = out
    return pts


def smring(pts, n=2):
    """Chaikin smoothing of a closed ring."""
    pts = list(pts)
    for _ in range(n):
        out = []
        for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
            out += [(0.75 * x0 + 0.25 * x1, 0.75 * y0 + 0.25 * y1), (0.25 * x0 + 0.75 * x1, 0.25 * y0 + 0.75 * y1)]
        pts = out
    return pts


# Hand-drawn nations on c.1600-1630 boundaries projected to 2035 (no state outlines). Shared edges are defined
# once and reused.
USA_ = G.c('USA')
NA = north_america_all()
# Seneca (western Haudenosaunee): west edge ~77.95 W, bending to 78.05 W at Portageville; N -> S
SEN_W = sm([(-77.95, 43.6), (-77.95, 43.2), (-77.95, 42.95)]) + sm([(-77.95, 42.95), (-77.98, 42.8),
           (-78.04, 42.62), (-78.05, 42.45), (-78.05, 42.3)])[1:]
# Confederacy south edge: ~42.3 N through Seneca country, then down to the upper Susquehanna headwaters; W -> E
J_SUSQ = (-76.7, 41.95)
H_SOUTH = sm([(-78.05, 42.3), (-77.6, 42.31), (-77.15, 42.28), (-76.88, 42.15), J_SUSQ]) + sm([J_SUSQ, (-76.4, 41.9),
           (-76.2, 41.88), (-75.85, 41.9), (-75.6, 41.95)])[1:]  # shared w/ allied lands & Susquehannock
H_SE = sm([(-75.6, 41.95), (-75.3, 42.1), (-74.9, 42.3), (-74.62, 42.33), (-74.42, 42.3)])  # w/ Lenape
# Mahican (Hudson valley, ~73.3-74.3 W, 41.5-43.3 N). Its west edge is the Confederacy's eastern limit: Schoharie
# Creek and the Helderberg escarpment, crossing the Mohawk at the Schoharie mouth (Tiononderoge); N -> S
MAH_W_H = sm([(-73.86, 43.3), (-73.8, 43.12), (-73.7, 42.95), (-73.72, 42.8), (-73.86, 42.68), (-74.05, 42.58),
              (-74.25, 42.48), (-74.42, 42.3)])  # Mohawk land runs to the Cohoes falls, so Schenectady flats are Mohawk (sold by Mohawks in 1661)
MAH_W_L = sm([(-74.42, 42.3), (-74.38, 42.05), (-74.28, 41.8), (-74.15, 41.6), (-73.98, 41.5)])  # w/ Lenape, N -> S
MAH_N = sm([(-73.3, 43.3), (-73.5, 43.36), (-73.86, 43.3)])  # E -> W
MAHICAN_P = Polygon(MAH_W_H + MAH_W_L[1:] + sm([MAH_W_L[-1], (-73.65, 41.52), (-73.3, 41.55), (-73.36, 42.0),
                    (-73.28, 42.5), (-73.25, 43.0), MAH_N[0]])[1:-1] + MAH_N[:-1])
H_EAST = sm([(-73.4, 43.58), (-73.38, 43.8), (-73.42, 44.1), (-73.35, 44.45), (-73.32, 44.8),
          (-73.35, 45.02)])
H_NORTH = sm([(-73.35, 45.02), (-73.42, 45.18), (-73.62, 45.3), (-73.9, 45.3), (-74.2, 45.22), (-74.5, 45.12), (-74.75, 45.02),
           (-75.0, 44.95), (-75.3, 44.82), (-75.5, 44.7), (-75.75, 44.5), (-75.95, 44.35), (-76.2, 44.2),
           (-76.4, 44.1), (-76.6, 43.9), (-77.3, 43.6), SEN_W[0]])
HAUD_P = Polygon(SEN_W + H_SOUTH[1:] + H_SE[1:] + MAH_W_H[::-1][1:] + MAH_N[::-1][1:] + H_EAST + H_NORTH[1:-1])
# west of Cornwall the St Lawrence itself is the edge (US land only); east of it the Confederacy reaches north past
# the 45th parallel to the Chateauguay and the New France line, so no straight treaty-line edge remains
haud = unary_union([USA_.intersection(HAUD_P),
                    NA.intersection(HAUD_P).intersection(box(-74.78, 44.8, -73.0, 45.6))]).difference(
    unary_union([english, nfrance])).difference(MAHICAN_P)
mahican = NA.intersection(MAHICAN_P).difference(unary_union([english, haud]))

# Tkaronto: shared treaty port, a small outlined enclave around the city (43.6-43.75 N, 79.25-79.55 W) striped in
# the partners' colours (Haudenosaunee, Anishinaabe, Wendat)
TK_P = Polygon(smring([(-79.55, 43.62), (-79.52, 43.72), (-79.42, 43.76), (-79.3, 43.75), (-79.24, 43.7),
                       (-79.26, 43.63), (-79.38, 43.6), (-79.5, 43.59)], 3))
tkaronto = CA('Ontario').intersection(TK_P)
TK_STEP = 0.03
_tk_bands = [[], [], []]
for _k in range(-40, 40):
    _x = -79.4 + _k * TK_STEP
    _tk_bands[_k % 3].append(Polygon([(_x, 43.5), (_x + TK_STEP, 43.5), (_x + TK_STEP + 0.4, 43.9), (_x + 0.4, 43.9)]))
tk_h, tk_a, tk_w = [tkaronto.intersection(unary_union(b)) for b in _tk_bands]

# Wenro: between the Seneca and the Niagara, Tonawanda Creek to the Lake Ontario shore
WENRO_S = sm([(-78.85, 42.95), (-78.65, 42.98), (-78.42, 43.0), (-78.18, 42.97), (-77.95, 42.95)])  # W -> E
wenro = USA_.intersection(Polygon(WENRO_S + [(-77.95, 43.7), (-78.85, 43.7)])).difference(haud)
# Neutral: enclave east of the Niagara (Onguiaahra) joined to the core from the Niagara to the Detroit River
BUFFALO_MOUTH = (-78.88, 42.868)
ENCLAVE_P = Polygon([(-78.85, 43.7), (-78.85, 42.95), (-78.86, 42.9), BUFFALO_MOUTH, (-79.1, 42.84), (-79.3, 42.84),
                     (-79.3, 43.7)])
ont = CA('Ontario')
NEUTRAL_N = sm([(-79.2, 43.42), (-79.55, 43.6), (-80.1, 43.6), (-80.7, 43.48), (-81.3, 43.28), (-81.9, 43.08),
                (-82.4, 42.95), (-82.9, 42.9), (-83.4, 42.9)])  # E -> W, Lake Ontario shore to the St Clair
NEUTRAL_P = Polygon([(-79.0, 42.4), (-79.05, 43.25)] + NEUTRAL_N + [(-83.4, 41.6), (-82.5, 41.4)])
neutral = unary_union([USA_.intersection(ENCLAVE_P), ont.intersection(NEUTRAL_P)]).difference(wenro).difference(tkaronto)
# Erie: a ~25 km coastal band from the Buffalo River mouth to Presque Isle
ERIE_IN = sm([BUFFALO_MOUTH, (-78.9, 42.72), (-79.0, 42.56), (-79.2, 42.39), (-79.5, 42.23), (-79.8, 42.09),
              (-80.0, 42.0), (-80.12, 41.98)])  # inland edge, NE -> SW
erie = USA_.intersection(Polygon(ERIE_IN + [(-80.13, 42.2), (-80.0, 42.4), (-79.5, 42.7), (-79.05, 42.92)])
                         ).difference(unary_union([neutral, haud, wenro]))
# Shared hunting ground (no owner) between Seneca, Wenro, Neutral and Erie
HUNT_P = Polygon([(-79.0, 42.3), (-79.0, 42.94)] + WENRO_S + SEN_W[SEN_W.index((-77.95, 42.95)) + 1:])
hunting = USA_.intersection(HUNT_P).difference(unary_union([haud, wenro, neutral, erie]))
# Whittlesey peoples (uncertain): northern Ohio between 80.1 W and 81.8 W
WHIT_S = sm([(-80.1, 41.12), (-80.5, 41.08), (-81.0, 41.02), (-81.4, 41.02), (-81.8, 41.0)])  # E -> W
whittlesey = USA_.intersection(Polygon(sm([(-80.12, 42.4), (-80.15, 41.75), WHIT_S[0]])[:-1] + WHIT_S +
                                       sm([WHIT_S[-1], (-81.76, 41.3), (-81.8, 41.7), (-81.8, 42.2)])[1:])
                               ).difference(erie)

# Lenape (Delaware valley) and Susquehannock (lower Susquehanna) share the Schuylkill-Susquehanna divide
LS_EDGE = sm([(-75.8, 39.45), (-75.75, 39.7), (-75.9, 40.1), (-76.0, 40.5), (-75.85, 40.9), (-75.65, 41.3),
           (-75.6, 41.6), (-75.6, 41.95)])  # S -> N
LENAPE_P = Polygon(H_SE + MAH_W_L[1:] + sm([MAH_W_L[-1], (-73.95, 41.3), (-73.92, 41.0), (-74.0, 40.5), (-74.0, 38.8),
                           (-75.6, 38.8), (-75.75, 39.1), LS_EDGE[0]])[1:-1] + LS_EDGE[:-1])
lenape = NA.intersection(LENAPE_P).difference(unary_union([english, haud, mahican]))
SUSQ_W = sm([(-77.3, 39.55), (-77.75, 39.95), (-77.9, 40.4), (-77.8, 40.9), (-77.5, 41.4), J_SUSQ])  # S -> N
SUSQ_P = Polygon(H_SOUTH[H_SOUTH.index(J_SUSQ):] + LS_EDGE[::-1][1:] + sm([LS_EDGE[0], (-76.0, 39.1), (-76.6, 39.0), (-77.1, 39.2), SUSQ_W[0]])[1:-1] + SUSQ_W[:-1])
susq = NA.intersection(SUSQ_P).difference(unary_union([english, haud, lenape]))

# 2035 treaty zone: a modest zone in the upper Allegheny valley, south of the shared hunting ground and the Erie
# band, between the Whittlesey country and the Susquehannock (south edge along the Clarion / upper Allegheny)
TZ_S = sm([(-80.1, 41.42), (-79.7, 41.3), (-79.2, 41.22), (-78.7, 41.2), (-78.2, 41.28), (-77.75, 41.38),
           (-77.5, 41.4)])  # W -> E
ALLIED_P = Polygon(H_SOUTH[:H_SOUTH.index(J_SUSQ) + 1][::-1] + [(-79.0, 42.3), (-79.0, 42.7), (-80.2, 42.3),
                   (-80.15, 41.75)] + TZ_S + [q for q in SUSQ_W[:-1] if q[1] > 41.45])
allied = NA.intersection(ALLIED_P).difference(unary_union([english, haud, erie, susq, hunting, whittlesey, neutral,
                                                           wenro]))

# Wendat: Huronia, between Georgian Bay and Lake Simcoe (north of the Neutral)
# (Georgian Bay to Lake Simcoe, ~44.3-44.9 N, 79.2-80.3 W)
WENDAT_P = Polygon(smring([(-80.32, 44.32), (-80.3, 44.6), (-80.12, 44.85), (-79.85, 44.95), (-79.5, 44.93),
                           (-79.22, 44.8), (-79.13, 44.52), (-79.25, 44.28), (-79.7, 44.25), (-80.05, 44.27)]))
# Petun (Tionontati): the Blue Mountains south-west of Nottawasaga Bay, the Wendat's western neighbours
PETUN_P = Polygon(smring([(-80.15, 44.56), (-80.14, 44.3), (-80.3, 44.1), (-80.7, 44.06), (-80.95, 44.28),
                          (-80.92, 44.6), (-80.5, 44.64)]))
petun = ont.intersection(PETUN_P).difference(neutral)
wendat = ont.intersection(WENDAT_P).difference(neutral).difference(PETUN_P)
mi = US('Michigan')
up = unary_union([p for p in getattr(mi, 'geoms', [mi]) if p.representative_point().y > 45.95])
# Anishinaabe: north shore of Lakes Huron and Superior and the Bruce peninsula, up to the height of land
ANISH_P = Polygon(smring([(-95.2, 49.4), (-93.5, 50.3), (-91.5, 50.9), (-89.5, 50.7), (-87.5, 50.2), (-85.5, 49.8),
               (-83.8, 49.3), (-82.4, 48.6), (-81.4, 47.7), (-80.8, 46.9), (-80.2, 46.3), (-79.7, 45.75),
               (-80.0, 45.35), (-80.6, 45.2), (-81.0, 44.6), (-81.3, 44.3), (-81.65, 44.2), (-82.5, 44.2),
               (-83.5, 45.3), (-84.8, 45.9), (-88.0, 47.0), (-92.0, 47.5), (-95.2, 48.6)]))
anish = unary_union([up, ont.intersection(ANISH_P).difference(unary_union([wendat, petun, neutral, tkaronto]))])
# Adopted and allied peoples (canon ruling 25 Oct 2026): the "about ten million" count includes nations joined by adoption
# and treaty beyond the solid core: north shore of Lake Ontario, upper Susquehanna, upper Ohio (Allegheny headwaters)
_adopt_n = ont.intersection(Polygon([(-79.2, 43.7), (-79.2, 44.2), (-78.4, 44.45), (-77.2, 44.6), (-76.2, 44.75),
                                      (-75.4, 44.85), (-75.5, 44.5), (-76.4, 44.1), (-77.3, 43.8), (-78.2, 43.8)])
                            ).difference(unary_union([tkaronto, wendat, petun, neutral]))
_adopt_s = NA.intersection(Polygon(H_SOUTH[H_SOUTH.index(J_SUSQ):] + [(-75.6, 41.35), (-76.7, 41.35)])).difference(haud)
_adopt_o = NA.intersection(Polygon(smring([(-80.55, 41.3), (-80.6, 40.7), (-80.35, 40.2), (-79.7, 40.05), (-79.1, 40.3), (-78.85, 40.8), (-78.9, 41.3)], 3))).difference(unary_union([allied, whittlesey, english, erie, haud]))
adopted = unary_union([_adopt_n, _adopt_s, _adopt_o]).buffer(0)
new_spain = unary_union([mexico_central_america(), caribbean_all(), US('Florida')])
sp_south = south_america_all().difference(G.c('BRA')).difference(G.c('FLK'))
named = unary_union([adopted, petun, tkaronto, mahican, haud, wenro, erie, hunting, whittlesey, susq, lenape, allied, neutral, wendat, anish, english,
                     nfrance, new_spain])
other_ind = north_america_all().difference(named).intersection(box(-170, 15, -50, 84))

regions = [
    dict(key='other_ind', geom=other_ind, fc=OTHER_IND_FC, hatch='////', hc=OTHER_IND_HC),
    dict(key='english', geom=english, fc=ENGLISH),
    dict(key='nfrance', geom=nfrance, fc=NEW_FRANCE),
    dict(key='newspain', geom=new_spain, fc=NEW_SPAIN),
    dict(key='spsouth', geom=sp_south, fc=SP_SOUTH),
    dict(key='brazil', geom=G.c('BRA'), fc=BRAZIL_PT),
    dict(key='allied', geom=allied, fc=ALLIED),
    dict(key='erie', geom=erie, fc=ERIE),
    dict(key='wenro', geom=wenro, fc=WENRO),
    dict(key='hunting', geom=hunting, fc=HUNT_FC, hatch='\\\\\\\\', hc=HUNT_HC),
    dict(key='whittlesey', geom=whittlesey, fc=WHIT_FC, hatch='////', hc=WHIT_HC),
    dict(key='susq', geom=susq, fc=SUSQ),
    dict(key='lenape', geom=lenape, fc=LENAPE),
    dict(key='neutral', geom=neutral, fc=NEUTRAL),
    dict(key='wendat', geom=wendat, fc=WENDAT),
    dict(key='petun', geom=petun, fc=PETUN),
    dict(key='anish', geom=anish, fc=ANISH),
    dict(key='mahican', geom=mahican, fc=MAHICAN),
    dict(key='adopted', geom=adopted, fc=ADOPT_FC, hatch='||||', hc=HAUD),
    dict(key='haud', geom=haud, fc=HAUD),
    dict(key='tk_h', geom=tk_h, fc=HAUD, noborder=True),
    dict(key='tk_a', geom=tk_a, fc=ANISH, noborder=True),
    dict(key='tk_w', geom=tk_w, fc=WENDAT, noborder=True),
    dict(key='tkaronto', geom=tkaronto, fc=None, outline=TK_OUT),
    dict(key='china', geom=china(), fc=CHINA),
]
# By 2035 the colonies are independent successor states: draw their mutual borders (white, outline only)
_succ = ['MEX'] + CENTRAL_AMERICA + [c for c in ('CUB', 'HTI', 'DOM', 'JAM', 'BHS') if _has(c)] + \
        [c for c in SOUTH_AMERICA if c not in ('BRA', 'FLK')]
regions += [dict(key='succ_' + c, geom=G.c(c), fc=None) for c in _succ] + [dict(key='succ_fl', geom=US('Florida'), fc=None),
                                                                          dict(key='succ_fg', geom=FR_GUIANA, fc=None)]

DK = '#2a2f2b'
labels = [
    dict(text='HAUDENOSAUNEE\nCONFEDERACY', region='haud', style='state', color='#ffffff',
         pos={'x': (-74.75, 43.85, 11.0, 0, 'thin', 70, 8.0), 'd': (-74.8, 43.85, 3.6, 0, 'none', 50, 2.6)}),
    dict(text='HAUDENOSAUNEE', region='haud', style='state', color='#ffffff', pos={'a': (-74.9, 43.75, 3.0, 0, 'none', 40, 2.4)}),
    dict(text='2035 TREATY\nZONE', region='allied', style='region', color='#1f3d29',
         pos={'x': (-78.9, 41.72, 5.2, 0, 'hair', 40, 3.8)}),
    dict(text='ADOPTED AND\nALLIED NATIONS', region='adopted', style='region', color='#1f3d29',
         pos={'x': (-79.7, 40.7, 4.4, 0, 'hair', 25, 3.4), 'd': None}),
    dict(text='MAHICAN', region='mahican', style='region', color=DK,
         pos={'x': (-73.78, 42.35, 5.6, [90, 86, 94, 0], 'hair', 40, 3.8), 'd': None}),
    dict(text='NEUTRAL\nCONFEDERACY', region='neutral', style='region', color=DK,
         pos={'x': (-80.15, 43.25, 7.0, 0, 'thin', 40, 5.4), 'd': (-80.6, 43.0, 3.4, 0, 'none', 40, 2.6)}),
    dict(text='WENDAT', region='wendat', style='region', color=DK,
         pos={'x': (-79.7, 44.6, 6.6, 0, 'thin', 30, 4.6), 'd': None}),
    dict(text='WENRO', region='wenro', style='region', color=DK,
         pos={'x': (-78.4, 43.15, 6.0, 0, 'thin', 25, 4.4), 'd': None}),
    dict(text='SHARED\nHUNTING GROUND', region='hunting', style='region', color='#5b4d22',
         pos={'x': (-78.55, 42.55, 4.6, 0, 'hair', 25, 3.6), 'd': None}),
    dict(text='ERIE', region='erie', style='region', color=DK,
         pos={'x': (-79.45, 42.38, 5.6, [33, 30, 36, 27, 39], 'thin', 25, 4.0), 'd': None}),
    dict(text='WHITTLESEY PEOPLES\n(UNCERTAIN)', region='whittlesey', style='region', color='#4a3428',
         pos={'x': (-80.95, 41.45, 5.4, 0, 'hair', 40, 4.0), 'd': None}),
    dict(text='KEEPERS OF THE\nWESTERN DOOR', region='haud', style='region', color='#ffffff',
         pos={'x': (-77.83, 42.85, 4.8, [90, 88, 92], 'hair', 16, 3.6), 'd': None}),
    dict(text='SUSQUEHANNOCK', region='susq', style='region', color=DK, pos={'x': (-76.9, 40.25, 6.6, 0, 'thin', 50, 5.0), 'd': (-76.75, 40.6, 3.2, [0, 72, 78, 66, 84], 'hair', 30, 2.6)}),
    dict(text='LENAPE', region='lenape', style='region', color=DK, pos={'x': (-74.8, 40.55, 6.8, 0, 'thin', 50, 5.0)}),
    dict(text='ANISHINAABE\nNATIONS', region='anish', style='region', color=DK,
         pos={'x': (-82.6, 47.6, 7.6, 0, 'thin', 60, 6.0)}),
    dict(text='NEW\nENGLAND', region='english', style='region', color='#1d2f45',
         pos={'x': (-71.2, 42.1, 6.4, [0, 20, 30, 40], 'hair', 60, 5.0)}),
    dict(text='QUÉBEC', region='nfrance', style='region', color='#24303d',
         pos={'x': (-71.3, 47.2, 7.0, [33, 28, 38, 24, 42], 'thin', 70, 5.2)}),
    dict(text='MEXICO', region='newspain', style='state', pos={'w': (-102.5, 24.8, 6.0, 0, 'thin', 40, 4.5)}),
    dict(text='SPANISH-SPEAKING\nREPUBLICS', region='spsouth', style='region', pos={'w': (-65.0, -27.0, 5.0, 0, 'thin', 70, 4.0)}),
    dict(text='BRAZIL', region='brazil', style='region', pos={'w': (-51.5, -10.0, 5.4, 0, 'thin', 60, 4.0)}),
    dict(text='PETUN', region='petun', style='region', color=DK,
         pos={'x': (-80.55, 44.33, 5.6, [0, 20, -20, 40], 'hair', 25, 4.0), 'd': None}),
    dict(text='CHINA', region='china', style='state', color='#ffffff', pos={'w': (102.5, 33.5, 7.5)}),
    dict(text='EUROPE', style='grey', pos={'w': (12, 49.5, 6.2)}),
    dict(text='AFRICA', style='grey', pos={'w': (20, 5, 6.2)}),
    dict(text='INDIA', style='grey', pos={'w': (78.5, 21.5, 5.8)}),
    dict(text='RUSSIA', style='grey', pos={'w': (98, 62, 6.2)}),
    dict(text='AUSTRALIA', style='grey', pos={'w': (134, -24.5, 6.2)}),
]
DV = ('w', 'a')
cities = [
    dict(label="ONOÑDA'GEGÁ'", gloss='Onondaga', lon=-76.15, lat=43.0, cap=True, pos={'x': ('t', 9.4), 'd': ('b', 4.4)},
         dot_only_views=DV),
    dict(label='SKAHNÉHTATI', gloss='EASTERN DOOR', gloss_views=('x',), lon=-73.94, lat=42.81, pos={'x': ('l', 7.6), 'd': ('t', 3.4)}, dot_only_views=('w',)),
    dict(label='GANONDAGAN', lon=-77.413, lat=42.961, pos={'x': ((-76.95, 42.82, 0, 40), 6.6, 'hair', 5.6), 'd': ('t', 3.4)}, dot_only_views=('w',)),
    dict(label='TKARONTO,\nSHARED TREATY PORT', lon=-79.38, lat=43.65, port=True, pos={'x': ('tl', 7.0), 'd': ('t', 3.4)}, dot_only_views=DV),
    dict(label='ONGUIAAHRA,\nNEUTRAL–HAUDENOSAUNEE\nTREATY CITY', lon=-79.07, lat=43.08, pos={'x': ('bl', 6.2), 'd': None},
         dot_only_views=DV + ('d',)),
    # Fur-trade posts at the edge of the coastal colonies: Indigenous nations hold the interior and bring the furs
    dict(label='TADOUSSAC', lon=-69.72, lat=48.15, post=True, pos={'x': ('l', 6.0)}),
    dict(label='TROIS-RIVIÈRES', lon=-72.54, lat=46.34, post=True, pos={'x': ('r', 6.0)}),
    dict(label='MONTRÉAL', lon=-73.55, lat=45.51, post=True, pos={'x': ('tr', 6.0)}),
    dict(label='ESOPUS', lon=-74.02, lat=41.93, post=True, pos={'x': ('l', 6.0)}),
    dict(label='CUSHNOC', lon=-69.78, lat=44.31, post=True, pos={'x': ('r', 6.0)}),
    dict(label='SUSQUEHANNA FLATS', lon=-76.07, lat=39.55, post=True, pos={'x': ('tl', 6.0)}),
    # Hudson Bay: two fur-trade posts (Cree and Anishinaabe trade partners hold the interior); none on the Pacific coast
    dict(label='YORK POST', lon=-92.43, lat=57.0, post=True, pos={'w': ('tl', 3.6), 'a': ('tl', 4.6)}),
    dict(label='MOOSE POST', lon=-80.6, lat=51.27, post=True, pos={'w': ('r', 3.6), 'a': ('r', 4.6)}),
    dict(label='LONDON', lon=-0.12, lat=51.5, pos={'w': ('tl', 4.0)}),
    dict(label='AMSTERDAM', lon=4.9, lat=52.37, pos={'w': ('tr', 4.0)}),
    dict(label='CANTON', lon=113.3, lat=23.1, pos={'w': ('tl', 4.2)}),
]
ATL = [(43.63, -79.36), (43.5, -78.6), (43.48, -77.4), (43.75, -76.75), (44.08, -76.45), (44.3, -75.95),
       (44.6, -75.62), (44.95, -74.95), (45.1, -74.4), (45.3, -73.95), (45.48, -73.5), (45.75, -73.35),
       (46.04, -73.1), (46.2, -72.85), (46.34, -72.5), (46.55, -72.05), (46.73, -71.5), (46.83, -71.15),
       (46.98, -70.85), (47.25, -70.4), (47.65, -69.95), (48.1, -69.4), (48.6, -68.6), (49.05, -67.5),
       (49.25, -66.2), (49.2, -65.0), (48.95, -64.0), (48.4, -62.6), (47.6, -60.6), (47.25, -59.9),
       (46.8, -57.5), (47.5, -45.0), (49.0, -25.0), (49.6, -8.0), (49.9, -5.0), (50.3, -2.0),
       (50.65, 0.3), (51.1, 1.6), (51.45, 1.15), (51.5, 0.55), (51.5, -0.12)]
AMS = [(51.1, 1.6), (51.7, 2.8), (52.3, 4.2), (52.47, 4.58), (52.37, 4.9)]
CHN = [(51.5, -0.12), (51.5, 0.55), (51.4, 1.3), (51.0, 1.45), (50.55, 0.0), (50.0, -3.5), (49.2, -6.5),
       (44.0, -11.0), (36.0, -13.0), (26.0, -21.5), (13.0, -23.0), (3.0, -13.0), (-10.0, -2.0), (-25.0, 8.0),
       (-35.6, 17.5), (-37.0, 22.0), (-33.0, 36.0), (-22.0, 58.0), (-8.0, 74.0), (2.0, 86.0), (6.3, 94.2),
       (5.6, 97.6), (4.0, 99.4), (2.6, 101.2), (1.25, 103.6), (1.35, 104.5), (5.0, 106.0), (10.0, 110.0),
       (16.0, 112.6), (21.0, 114.4), (22.3, 113.7), (23.1, 113.3)]
routes = [
    dict(wps=ATL, color='#3f6f9a', tcolor='#2b5276', label='ATLANTIC TRADE', smooth=1,
         lpos={'w': (-32, 51.5, 5.0, [3, 0, 6])}),
    dict(wps=AMS, color='#3f6f9a', tcolor='#2b5276', label='', smooth=1),
    dict(wps=CHN, color=GOLD, tcolor='#8a6d18', label='CHINA TRADE', smooth=1, lpos={'w': (72, -12.0, 5.0, [32, 28, 36])}),
]
legend = [
    ('Haudenosaunee Confederacy', [('fill', HAUD)]),
    ('2035 treaty zone', [('fill', ALLIED)]),
    ('Adopted and allied nations', [('hatch', ADOPT_FC, HAUD, '||||')]),
    ('Shared treaty port', [('stripes', [HAUD, ANISH, WENDAT], TK_OUT)]),
    ('Neighbouring nations', [('fill', NEUTRAL), ('fill', WENDAT), ('fill', PETUN), ('fill', WENRO), ('fill', ERIE), ('fill', SUSQ),
                              ('fill', LENAPE), ('fill', MAHICAN), ('fill', ANISH)]),
    ('Shared hunting ground', [('hatch', HUNT_FC, HUNT_HC, '\\\\\\\\')]),
    ('Whittlesey peoples (uncertain)', [('hatch', WHIT_FC, WHIT_HC, '////')]),
    ('Other Indigenous nations', [('hatch', OTHER_IND_FC, OTHER_IND_HC, '////')]),
    ('Successor states of colonies', [('fill', ENGLISH), ('fill', NEW_FRANCE), ('fill', NEW_SPAIN),
                                               ('fill', SP_SOUTH), ('fill', BRAZIL_PT)]),
    ('China', [('fill', CHINA)]),
    ('Other states', [('fill', '#cfc9bf')]),
    ('Trade routes', [('line', '#3f6f9a'), ('line', GOLD)]),
]
legend_x = [l for l in legend if l[0] not in ('China', 'Other states', 'Trade routes')] + [
    ('Capital · city · port', [('cap',), ('dot',), ('port',)]),
    ('2035 rail corridor', [('rail',)]),
    ('Atlantic trade', [('line', '#3f6f9a')]),
    ('Fur-trade post', [('post',)]),
    ('Colonial contact line', [('dash', '#1d2f45')]),
]
O_ = (-76.15, 43.0)
rails = [  # the longhouse line, Western Door to Eastern Door, plus the lake, Hudson and Champlain corridors
    dict(xy=[(-79.07, 43.08), (-78.95, 43.22), (-78.6, 43.3), (-78.1, 43.28), (-77.6, 43.2), (-77.45, 43.08),
             (-77.413, 42.961), (-76.9, 43.0), O_, (-75.6, 43.12),
             (-75.2, 43.1), (-74.7, 42.95), (-74.2, 42.85), (-73.94, 42.81)]),
    dict(xy=[(-73.94, 42.81), (-73.75, 42.65), (-73.85, 42.0), (-73.95, 41.5), (-74.0, 40.95), (-74.0, 40.75)]),
    dict(xy=[(-73.94, 42.81), (-73.7, 43.3), (-73.45, 44.0), (-73.4, 44.7), (-73.55, 45.5)]),
    dict(xy=[O_, (-76.3, 43.3), (-76.5, 43.45)], smooth=1),
]
detail = dict(title='DETAIL · GREAT LAKES AND ST LAWRENCE', x_title='REGIONAL MAP · GREAT LAKES AND ST LAWRENCE', lon0=-84.8, lon1=-66.0, lat0=37.3,
              box_w=(60, 712, 800, 490), x_lon0=-84.8, x_lon1=-66.0, x_lat0=36.6)
spec = dict(title='HAUDENOSAUNEE WORLD, 2035', subtitle='ALTERNATE-HISTORY POLITICAL MAP · PRODUCTION REFERENCE',
            subtitle_a='THE AMERICAS · DETAIL', regions=regions, labels=labels, cities=cities, routes=routes,
            legend=legend, legend_w=960, detail=detail, legend_x=legend_x, rails=rails,
            # invisible copy of the Tkaronto outline: city labels keep clear of the enclave (and QC checks it)
            dashed_lines=[
                # colonial contact line: inland edge of the English and French coastal settlements
                dict(xy=[(-70.8, 42.95), (-71.5, 42.75), (-72.25, 42.45), (-72.6, 41.95), (-73.1, 41.55), (-73.55, 41.25),
                         (-73.9, 41.05), (-74.03, 40.88), (-74.12, 40.64), (-74.32, 40.42), (-74.45, 40.0), (-74.65, 39.55),
                         (-74.95, 39.05), (-75.35, 38.95), (-75.65, 38.75), (-76.2, 38.95), (-76.65, 39.05), (-76.8, 38.7),
                         (-77.2, 38.35), (-77.5, 37.55), (-77.2, 37.1), (-76.9, 36.55)], color='#1d2f45', lw=1.1,
                     dash=(4, 2.5), smooth=1, detail_only=True),
                dict(xy=[(-74.45, 45.25), (-74.0, 45.85), (-73.3, 46.25), (-72.3, 46.75), (-71.4, 47.15), (-70.4, 47.65),
                         (-69.6, 48.35), (-68.6, 48.95), (-67.0, 49.4)], color='#24303d', lw=1.1, dash=(4, 2.5), smooth=1,
                     detail_only=True),
                dict(xy=list(max(getattr(tkaronto, 'geoms', [tkaronto]), key=lambda q: q.area).exterior.coords),
                               lw=0, obstacle=('x',), detail_only=True)])

if __name__ == '__main__':
    names = {'w': 'haudenosaunee_map.png', 'a': 'haudenosaunee_map_americas.png',
             'x': 'haudenosaunee_map_regional.png'}
    for v in sys.argv[1:] or ['w', 'a', 'x']:
        render.render(G, spec, v, OUT + '/' + names[v])
