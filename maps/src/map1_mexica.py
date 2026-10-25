"""MAP 1 - CEMANAHUAC WORLD, 2035"""
import sys
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shapely.geometry import box, Polygon
from shapely.ops import unary_union
from common import *
from common import _has
from mapkit import poly
import render

JADE = '#3f8f6f'
SAGE = '#9bb48a'
LSAGE = '#c3d3b2'
ATL = '#6f8fb8'
BRIT = '#a9b6c4'
LTEAL = '#8fc7bd'
OLIVE = '#d6d3a6'
ALLY_FC, ALLY_HC = '#c9d9b9', '#8fae86'
MAYNILA_FC = '#c9a3b6'

# --- geography --------------------------------------------------------
# All North American internal borders follow rivers, deserts and watersheds (Natural Earth 10m river centrelines),
# never modern state, treaty or survey lines.
LOWER48 = G.c('USA').intersection(box(-126, 24, -66, 49.5))
MOUTH, ST_LOUIS, CAIRO, PITTSBURGH = (-89.41, 28.94), (-90.13, 38.82), (-89.16, 36.99), (-80.0, 40.44)
RED_MOUTH = (-91.66, 31.0)


def sm(pts, n=2):
    """Chaikin corner cutting with fixed end points (hand-drawn frontier segments)."""
    pts = list(pts)
    for _ in range(n):
        out = [pts[0]]
        for (x0, y0), (x1, y1) in zip(pts[:-1], pts[1:]):
            out += [(0.75 * x0 + 0.25 * x1, 0.75 * y0 + 0.25 * y1), (0.25 * x0 + 0.75 * x1, 0.25 * y0 + 0.75 * y1)]
        out.append(pts[-1])
        pts = out
    return pts


# Mexica northern frontier, west -> east:
#  Pacific at ~35 N, Tehachapi and the northern rim of the Mojave, across the Colorado at the Bill Williams mouth and
#  along the Sonoran desert's northern edge to the Gila, up the Gila to its headwaters, then the northern edge of the
#  Chihuahuan desert across the Rio Grande valley (Socorro) to the Pecos, the Caprock edge of the Llano Estacado to
#  the upper Red River (Prairie Dog Town Fork, above the 100th meridian), then the southern edge of the Plains /
#  Cross Timbers to the Red River below Shreveport and down it to the lower Mississippi.
GILA = river_path({'Gila'}, (-112.75, 33.35), (-108.2, 33.58))                 # Gila Bend -> headwaters
RED_UP = river_path({'Prairie Dog Town Fork Red', 'Red'}, (-102.3, 34.95), (-100.15, 34.6))
RED_LOW = river_path({'Red'}, (-93.7, 32.4), RED_MOUTH)
MEX_FRONTIER = (sm([(-121.6, 35.0), (-120.6, 34.98), (-119.6, 35.0), (-118.75, 35.05), (-118.2, 35.2),
                    (-117.4, 35.38), (-116.5, 35.35), (-115.6, 35.1), (-114.9, 34.6), (-114.15, 34.3),
                    (-113.5, 34.0), (-113.1, 33.7), GILA[0]])[:-1] + GILA +
                sm([GILA[-1], (-107.9, 33.8), (-107.4, 34.05), (-106.9, 34.15), (-106.3, 34.3), (-105.6, 34.45),
                    (-104.9, 34.55), (-104.25, 34.5), (-103.5, 34.6), (-102.9, 34.85), RED_UP[0]])[1:-1] + RED_UP +
                sm([RED_UP[-1], (-99.6, 34.25), (-98.9, 33.85), (-98.0, 33.5), (-97.0, 33.28), (-96.0, 33.15),
                    (-95.0, 32.98), (-94.3, 32.7), RED_LOW[0]])[1:-1] + RED_LOW)
MISS_RED = river_path({'Mississippi'}, RED_MOUTH, MOUTH)                          # Red mouth -> Gulf
MEXICA_POLY = Polygon(MEX_FRONTIER + MISS_RED[1:] + [(-89.41, 14), (-130, 14), (-130, 35.0)]).buffer(0)

# Allied nations (Indigenous nations allied to the Mexica): the southern and northern Plains west of the
# Mississippi and Missouri, the Great Basin and California north of ~35 N. Outer edge: the Mississippi to St Louis,
# the Missouri up to its Three Forks headwaters, the Gallatin range, then ~44 N along the northern rim of the
# Snake River plain, the Blue Mountains and the Siuslaw to the Pacific.
MISS_UP = river_path({'Mississippi'}, MOUTH, ST_LOUIS)
MISSOURI = river_path({'Missouri'}, ST_LOUIS, (-111.5, 45.92))
LINE_44 = [(-110.7, 44.12), (-111.3, 44.2), (-111.9, 44.15), (-112.5, 44.05), (-113.1, 43.9), (-113.7, 43.72),
           (-114.3, 43.68), (-114.9, 43.78), (-115.45, 43.86), (-115.95, 43.98), (-116.45, 44.1), (-116.95, 44.2),
           (-117.4, 44.12), (-117.9, 44.0), (-118.45, 44.07), (-119.0, 43.98), (-119.6, 43.9), (-120.2, 43.97),
           (-120.8, 44.06), (-121.35, 43.98), (-121.85, 43.92), (-122.5, 43.88), (-123.15, 43.84), (-123.5, 43.95),
           (-123.86, 44.03), (-124.12, 43.98), (-126.0, 43.98)]
GALLATIN = sm([MISSOURI[-1], (-111.2, 45.7), (-111.05, 45.2), (-110.95, 44.7), (-110.85, 44.35), LINE_44[0]])
ALLY_POLY = Polygon(MISS_UP + MISSOURI[1:] + GALLATIN[1:-1] + LINE_44 +
                    [(-130, 43.98), (-130, 14), (-89.41, 14)]).buffer(0)
MISS_CAIRO = river_path({'Mississippi'}, MOUTH, CAIRO)
OHIO = river_path({'Ohio'}, CAIRO, PITTSBURGH)
# Monongahela south from Pittsburgh, then the North Branch Potomac east to the Blue Ridge
MON_POT = [(-79.93, 40.25), (-79.9, 39.95), (-79.95, 39.65), (-79.6, 39.4), (-79.2, 39.32), (-78.75, 39.5),
           (-78.3, 39.55), (-77.75, 39.4)]
SE_POLY = Polygon(MISS_CAIRO + OHIO[1:] + MON_POT + [(-74, 39.4), (-74, 23), (-89.41, 23)]).buffer(0)
# Atlantic Republic: coast to the Appalachian front -- Savannah / Tugaloo / Chattooga rivers, the Blue Ridge,
# South Mountain and the Kittatinny ridge, then the Hudson and Lake Champlain
SAVANNAH = river_path({'Savannah', 'Tugaloo', 'Chattooga'}, (-80.89, 32.03), (-83.11, 35.07))
ATL_EDGE = SAVANNAH + [
    (-82.75, 35.3), (-82.3, 35.55), (-81.95, 35.85), (-81.68, 36.13), (-81.25, 36.38), (-80.72, 36.67),
    (-80.25, 36.95), (-79.94, 37.27), (-79.45, 37.65), (-79.1, 37.82), (-78.86, 38.03), (-78.62, 38.42),
    (-78.35, 38.7), (-78.19, 38.92), (-77.85, 39.18), (-77.73, 39.32), (-77.55, 39.62), (-77.45, 39.92),
    (-77.15, 40.12), (-76.9, 40.28), (-76.55, 40.42), (-76.2, 40.52), (-75.85, 40.62), (-75.6, 40.75),
    (-75.3, 40.86), (-75.1, 40.97), (-74.75, 41.1), (-74.4, 41.15), (-74.03, 41.2), (-73.96, 41.5),
    (-73.88, 42.1), (-73.72, 42.65), (-73.62, 43.3), (-73.42, 44.05)]
# North of Lake Champlain the Republic stops at the Champlain / Connecticut / Kennebec watershed: the Green Mountain
# crest, the St Lawrence - Atlantic height of land past Lake Megantic, Moosehead Lake, then down the Kennebec.
KENNEBEC = river_path({'Kennebec'}, (-69.706, 45.6), (-69.775, 44.06))
ATL_NORTH = sm([(-73.42, 44.05), (-73.05, 44.1), (-72.85, 44.35), (-72.7, 44.65), (-72.4, 44.88), (-71.95, 45.0),
                (-71.5, 45.08), (-71.1, 45.32), (-70.8, 45.42), (-70.45, 45.72), (-70.15, 45.85), (-69.85, 45.72),
                KENNEBEC[0]])
ATL_POLY = Polygon(ATL_EDGE + ATL_NORTH[1:] + KENNEBEC[1:] + [(-69.6, 43.4), (-60.0, 40.0), (-60.0, 31.9),
                                                             (-80.75, 31.95)]).buffer(0)
# British North: the St Lawrence lowland, the Appalachian south shore and Gaspe, the Maritimes and Newfoundland.
# Inland edge (W -> E): the Frontenac Arch from the Thousand Islands to the Ottawa at Arnprior, down the Ottawa River
# to the Lachute plain, then the foot of the Laurentian upland (St-Jerome, Joliette, Shawinigan, Quebec) meeting
# the river at Cap Tourmente; below it the Shield cliffs of the north shore stay outside. South edge: the Adirondack
# foothills to Lake Champlain, then the Republic's watershed line and the Kennebec.
BRIT_INLAND = sm([(-76.15, 44.3), (-76.02, 44.55), (-76.2, 44.75), (-76.08, 44.98), (-76.3, 45.2), (-76.42, 45.35), (-76.35, 45.47), (-76.05, 45.47),
                  (-75.8, 45.4), (-75.62, 45.47), (-75.3, 45.58), (-75.0, 45.6), (-74.65, 45.62), (-74.35, 45.7),
                  (-73.95, 45.82), (-73.5, 45.98), (-73.05, 46.22), (-72.7, 46.45), (-72.2, 46.62), (-71.6, 46.85),
                  (-71.15, 46.95), (-70.85, 47.05), (-70.6, 47.15)])
BRIT_SOUTH = sm([(-76.15, 44.3), (-75.6, 44.35), (-75.1, 44.5), (-74.6, 44.62), (-74.1, 44.75), (-73.75, 44.68),
                 (-73.55, 44.4), (-73.42, 44.05)])
BRIT_POLY = Polygon(BRIT_INLAND + [(-70.25, 47.55), (-69.3, 48.2), (-67.6, 49.05), (-65.5, 49.45), (-64.2, 49.5),
                                  (-61.5, 49.0), (-59.8, 48.0), (-48.0, 47.0),
                                  (-60.0, 40.0), (-69.6, 43.4)] + KENNEBEC[::-1] + ATL_NORTH[::-1][1:] +
                    BRIT_SOUTH[::-1][1:-1]).buffer(0)

# Federated member states inside the Federation, never conquered (hand-drawn on natural lines):
# Purepecha (Michoacan): Lerma and Lake Chapala to the north, the Balsas to the south-east, the Pacific coast
LERMA = river_path({'Lerma'}, (-102.77, 20.2), (-100.7, 20.05))
BALSAS = river_path({'Balsas'}, (-100.69, 18.42), (-102.18, 17.92))
PUREPECHA_POLY = Polygon(LERMA + sm([LERMA[-1], (-100.45, 19.85), (-100.25, 19.5), (-100.32, 19.1),
                                     (-100.5, 18.75), BALSAS[0]])[1:-1] + BALSAS +
                         [(-102.4, 17.5), (-103.9, 18.2)] +
                         sm([(-103.75, 18.75), (-103.55, 19.25), (-103.25, 19.7), (-103.0, 20.05), LERMA[0]])[:-1]
                         ).buffer(0)
# Tlaxcallan: the Tlaxcala-Puebla valley between the Sierra Nevada (Iztaccihuatl) and La Malinche's eastern plain
# (south edge held at ~19.15 N so Cholollan, an altepetl of its own, stays outside Tlaxcallan as historically)
TLAX_POLY = Polygon(sm([(-98.62, 19.3), (-98.7, 19.5), (-98.45, 19.72), (-98.05, 19.74), (-97.72, 19.55),
                        (-97.7, 19.3), (-97.95, 19.16), (-98.35, 19.15), (-98.62, 19.3)], 3)).buffer(0)

NAM = north_america_all()
atlantic = NAM.intersection(ATL_POLY)
mex_us = LOWER48.intersection(MEXICA_POLY).difference(atlantic)
allied = LOWER48.intersection(ALLY_POLY).difference(unary_union([atlantic, mex_us]))
southeastern = LOWER48.intersection(SE_POLY).difference(unary_union([atlantic, mex_us, allied]))
# Xoconochco (Soconusco): the Pacific coastal plain of Chiapas from Tonala to the Suchiate, below the crest of the Sierra
# Madre de Chiapas, is a Mexica treaty province (cacao, quetzal sanctuaries); the rest of Chiapas stays Maya League.
XOCO_POLY = Polygon(sm([(-94.2, 16.45), (-93.55, 16.3), (-93.1, 15.95), (-92.7, 15.7), (-92.3, 15.5), (-92.0, 15.2),
                        (-91.9, 14.9)], 1) + [(-91.9, 13.5), (-94.2, 13.5)]).buffer(0)
_chiapas = MX('Chiapas')
xoconochco = _chiapas.intersection(XOCO_POLY)
maya = unary_union([MX('Yucatán', 'Campeche', 'Quintana Roo', 'Tabasco'), _chiapas.difference(xoconochco),
                    G.c('BLZ'), G.c('GTM')])
# Treaty provinces of the Federation (the 1519 tribute provinces, converted by the 1611 Flower Treaty): no veto.
# Oaxaca, the Gulf coast (Veracruz), the Huasteca and Xoconochco.
# Huasteca: the Sierra Madre Oriental east slope and coastal plain from the Panuco (south) to the Soto la Marina
# (north) -- eastern San Luis Potosi, south Tamaulipas, north-east Hidalgo, north Queretaro, north Veracruz.
HUAS_POLY = Polygon(sm([(-98.2, 23.35), (-98.95, 23.25), (-99.35, 22.7), (-99.45, 22.1), (-99.3, 21.45), (-99.15, 20.95),
                        (-98.85, 20.55), (-98.3, 20.3), (-97.0, 20.3)], 1) + [(-96.0, 23.35)]).buffer(0)
_huasteca = G.c('MEX').intersection(HUAS_POLY)
_gulf = MX('Veracruz')
treaty = unary_union([MX('Oaxaca'), _gulf, _huasteca, xoconochco])
mexica = unary_union([mexico_central_america(), mex_us])
purepecha = G.c('MEX').intersection(PUREPECHA_POLY)
tlaxcallan = G.c('MEX').intersection(TLAX_POLY)
NFLD = unary_union([q for q in getattr(CA('Newfoundland and Labrador'), 'geoms', [])
                    if q.representative_point().y < 51.75 and q.representative_point().x > -59.6])
british = unary_union([NAM.intersection(BRIT_POLY), NFLD]).difference(unary_union([atlantic, mex_us, allied, southeastern]))
northern = unary_union([
    LOWER48.difference(unary_union([atlantic, mex_us, allied, southeastern])),
    CA('Ontario', 'Québec', 'Newfoundland and Labrador').intersection(box(-96, 40, -50, 63.0)),
    CA('Manitoba', 'Saskatchewan', 'Alberta', 'British Columbia'),
]).difference(british)
# Tawantinsuyu as on the Inca map: the Andes and Pacific coast from southern Colombia (~1 N) to northern Chile and
# north-west Argentina (~27-30 S), without the Amazon lowlands
SOUTH_POLY = poly((-73.2, -35.28), (-72.42, -35.32), (-72.1, -35.42), (-71.75, -35.52), (-71.4, -35.62),
                  (-71.1, -35.78), (-70.8, -35.93), (-70.45, -36.05), (-70.15, -35.7), (-69.9, -35.32),
                  (-69.45, -35.08), (-68.8, -35.0), (-68.0, -35.05), (-67.2, -35.12), (-66.4, -35.08),
                  (-65.6, -35.0), (-64.8, -35.06), (-64.0, -35.12), (-63.2, -35.2), (-62.3, -35.3),
                  (-61.4, -35.45), (-60.5, -35.6), (-59.6, -35.72), (-58.7, -35.82), (-57.9, -35.85),
                  (-57.37, -35.76), (-56.0, -35.6), (-56.0, -60.0), (-80.0, -60.0), (-80.0, -35.28))
GALAPAGOS = box(-92.6, -1.8, -88.9, 1.9)
taw = unary_union([
    G.c('COL').intersection(box(-80, -1, -76.4, 1.45)),
    G.c('ECU').difference(GALAPAGOS),
    G.st('PER').difference(G.st('PER', 'Loreto', 'Ucayali', 'Madre de Dios')),
    G.st('BOL', 'La Paz', 'Oruro', 'Potosí', 'Cochabamba', 'Chuquisaca', 'Tarija'),
    G.c('CHL').intersection(box(-80, -60, -60, -15)).difference(SOUTH_POLY),
    G.st('ARG', 'Jujuy', 'Salta', 'Tucumán', 'Catamarca', 'La Rioja', 'San Juan'),
    G.st('ARG', 'Mendoza').intersection(box(-75, -34.0, -60, -30)),
])
free_carib = unary_union([G.c(c) for c in ('CUB', 'HTI', 'DOM', 'JAM', 'PRI', 'BHS', 'TCA', 'CYM', 'TTO') if _has(c)] +
                         [G.land.intersection(LESSER_ANTILLES_BOX)])
# South America outside Tawantinsuyu. Cortes dies, Spain never builds an American empire; Portugal (Cabral, 1500)
# keeps only a thin Atlantic-coast state, without Spanish silver or an interior to grow into. Everything else is
# Indigenous: Muisca, Carib and Guarani confederations, the Amazon nations and the Mapuche of the south.
_sa = south_america_all().difference(taw).difference(GALAPAGOS)
brazil_s = _sa.intersection(unary_union([G.c('BRA'), G.c('URY')])).intersection(BRAZIL_COAST)
_rest = _sa.difference(brazil_s)
# Muisca Union: Colombian Andes, Caribbean plain and Llanos, west Venezuela. East edge follows the Andean foothills,
# the Guaviare, then the Orinoco (Puerto Carreno bend, Apure confluence) and the edge of the Guarico llanos to the coast.
MUISCA_POLY = Polygon([(-82, -6), (-76.4, -6), (-76.4, 1.45)] +
                      sm([(-76.4, 1.45), (-75.3, 1.2), (-74.5, 1.9), (-73.6, 2.6), (-72.9, 3.3), (-72.0, 3.9),
                          (-70.3, 3.95), (-68.6, 3.75), (-67.75, 4.3), (-67.5, 5.4), (-67.45, 6.2), (-67.2, 6.9),
                          (-66.6, 7.5), (-66.2, 7.9), (-66.35, 8.8), (-66.55, 9.6), (-66.5, 10.3), (-66.5, 11.5)], 2)[1:] +
                      [(-82, 11.5)])
muisca = _rest.intersection(unary_union([G.c('COL'), G.c('VEN')])).intersection(MUISCA_POLY.buffer(0))
carib = _rest.intersection(unary_union([G.c('VEN'), G.c('GUY'), G.c('SUR'), FR_GUIANA])).difference(muisca)
mapuche_s = _rest.intersection(unary_union([G.c('CHL'), G.c('ARG'), G.c('FLK')])).intersection(SOUTH_POLY)
_rest2 = _rest.difference(unary_union([muisca, carib, mapuche_s]))
# Guarani / Amazon divide: the Paraguay-Parana basin against the Amazon basin. From the Andean foothills of the Chaco
# (Chiquitania), north of the Pantanal (Cuiaba rim), up the Serra dos Parecis / Mato Grosso plateau edge, across the
# Araguaia-Paranaiba divide of Goias to the Brasil coast polygon.
GUARANI_N = sm([(-66.0, -19.0), (-63.0, -19.2), (-61.0, -18.0), (-59.0, -17.6), (-57.8, -16.9), (-57.0, -16.4),
                (-56.2, -15.4), (-55.0, -15.0), (-53.6, -15.7), (-52.4, -16.3), (-51.0, -16.9), (-49.6, -16.4),
                (-48.2, -15.9), (-46.0, -16.1), (-42.0, -16.3)], 2)
GUARANI_POLY = Polygon(GUARANI_N + [(-42.0, -60), (-75, -60), (-75, -19.0)]).buffer(0)
guarani = _rest2.intersection(GUARANI_POLY)
amazon_s = _rest2.difference(guarani)

def _polys(g):
    from shapely.ops import unary_union as _u
    return _u([q for q in getattr(g, 'geoms', [g]) if q.geom_type in ('Polygon', 'MultiPolygon')])
muisca, carib, guarani, amazon_s = [_polys(g) for g in (muisca, carib, guarani, amazon_s)]

regions = [
    dict(key='mexica', geom=mexica, fc=JADE),
    dict(key='treaty', geom=treaty, fc=JADE, hatch='xxxxxx', hc='#a9d6c2'),
    dict(key='maya', geom=maya, fc=JADE, hatch='//////', hc='#a9d6c2'),
    dict(key='purepecha', geom=purepecha, fc=JADE, hatch='\\\\\\\\\\\\', hc='#a9d6c2'),
    dict(key='tlaxcallan', geom=tlaxcallan, fc=JADE, hatch='\\\\\\\\\\\\', hc='#a9d6c2'),
    dict(key='allied', geom=allied, fc=ALLY_FC, hatch='////', hc=ALLY_HC),
    dict(key='northern', geom=northern, fc=SAGE),
    dict(key='southeastern', geom=southeastern, fc=LSAGE),
    dict(key='atlantic', geom=atlantic, fc=ATL),
    dict(key='british', geom=british, fc=BRIT),
    dict(key='taw', geom=taw, fc=GOLD),
    dict(key='carib', geom=free_carib, fc=LTEAL),
    dict(key='brazil', geom=brazil_s, fc=OLIVE),
    dict(key='muisca', geom=muisca, fc='#e6d9a0'),
    dict(key='carib', geom=carib, fc='#c9bf8f'),
    dict(key='guarani', geom=guarani, fc='#d9c9a8'),
    dict(key='amazon', geom=amazon_s, fc='#d5e3c6', hatch='\\\\\\\\', hc='#7fa36c'),
    dict(key='mapuche', geom=mapuche_s, fc='#b08a6a'),
    dict(key='china', geom=china(), fc=CHINA),
    # no Legazpi (he sailed from New Spain), so no Spanish Philippines: the Maynila rajahnate and the Sulu sultanate
    # grow into one Islamic maritime state trading with China and Cemanahuac
    dict(key='maynila', geom=G.c('PHL'), fc=MAYNILA_FC),
]

W_ = 'w'
labels = [
    dict(text='MEXICA FEDERATION', region='mexica', style='state',
         pos={'w': (-103.8, 27.6, 5.6, [-38, -34, -42, -30], 'thin', 40, 4.4),
              'a': (-104.2, 27.4, 8.4, [-38, -34, -42, -30], 'thin', 60, 6.6),
              'x': (-101.2, 25.6, 15.0, [-30, -26, -34, 0], 'thin', 90, 11.0),
              'd': (-101.5, 25.4, 4.4, [-30, -26, -34, 0], 'thin', 40, 3.4)}),
    dict(text='ALLIED NATIONS', region='allied', style='state', color='#2f4a2a', halo=(1.8, '#eef3e8'),
         pos={'w': (-108.5, 40.2, 5.4, 0, 'thin', 50, 4.2), 'a': (-108.5, 40.2, 8.0, 0, 'thin', 70, 6.4)}),
    dict(text='PURÉPECHA', region='purepecha', style='region', color='#123d2c', halo=(1.6, '#e8f3ee'),
         pos={'a': (-101.6, 19.6, 4.6, [0, 10, -10], 'none', 20, 3.4),
              'x': (-101.9, 18.75, 9.0, [0, 10, -10], 'thin', 40, 7.0)}),
    dict(text='TLAXCALLAN', style='region', color='#123d2c', halo=(1.6, '#e8f3ee'),
         pos={'a': (-98.2, 19.3, 4.2, [0, -20, 20, -35, 35], 'none', 30, 3.2),
              'x': (-98.1, 19.98, 7.0, [0, -10, 10], 'thin', 30, 5.6)}),
    dict(text='MAYA\nLEAGUE', region='maya', style='state', color='#123d2c', halo=(1.6, '#e8f3ee'),
         pos={'w': (-89.4, 19.4, 3.8, 0, 'none', 30, 3.0), 'x': (-89.7, 18.4, 11.0, 0, 'thin', 70, 8.0),
              'd': (-89.6, 18.6, 3.6, 0, 'none', 30, 2.8)}),
    dict(text='OAXACA', region='treaty', style='region', color='#123d2c', halo=(1.6, '#e8f3ee'),
         pos={'x': (-96.6, 17.0, 10.5, 0, 'none', 30, 8.0)}),
    dict(text='HUASTECA', region='treaty', style='region', color='#123d2c', halo=(1.6, '#e8f3ee'),
         pos={'x': (-98.75, 21.7, 9.0, [-70, -75, -65, 70], 'thin', 30, 7.0)}),
    dict(text='XOCONOCHCO', style='region', color='#123d2c', kind='sea',
         pos={'x': (-93.6, 14.3, 8.4, [-25, -20, -30, 0], 'thin', 30, 6.4)}),
    dict(text='NORTHERN\nCONFEDERACIES', region='northern', style='state', pos={'w': (-108, 53.5, 6.2)}),
    dict(text='SOUTHEASTERN\nNATIONS', region='southeastern', style='region',
         pos={'w': (-86.6, 33.3, 4.0, 0, 'none', 30, 3.2)}),
    dict(text='ATLANTIC\nREPUBLIC', region='atlantic', style='region', color='#16263a',
         pos={'w': (-72.0, 43.0, 3.6, [0, 20, -20, 45, 55], 'none', 45, 3.0)}),
    dict(text='BRITISH NORTH', region='british', style='region', pos={'w': (-66.5, 48.4, 3.6, [0, 20, -20, 30], 'none', 60, 2.8)}),
    dict(text='TAWANTINSUYU', region='taw', style='state', pos={'w': (-71.5, -19.0, 5.2, [-62, -58, -66, -54, 0], 'thin', 70, 4.0)}),
    dict(text='FREE\nCARIBBEAN', style='region', color='#2c6b62', ls=1.0, kind='sea',
         pos={'w': (-70.0, 16.4, 3.4, 0, 'none', 30, 3.0), 'a': (-70.0, 16.2, 5.4, 0, 'hair', 40, 4.4)}),
    dict(text='AMAZON\nCONFEDERACIES', region='amazon', style='state', color='#2f4a25', halo=(1.8, '#d5e3c6'),
         pos={'w': (-62.5, -7.5, 4.6, [0, -15, 15], 'thin', 50, 3.6)}),
    dict(text='BRASIL', region='brazil', style='region', color='#5a3a2a',
         pos={'w': (-41.0, -12.0, 3.0, [60, 70, 50, 80], 'none', 40, 2.2)}),
    dict(text='MUISCA\nUNION', region='muisca', style='region', pos={'w': (-73.0, 5.2, 2.6, 0, 'none', 30, 2.0)}),
    dict(text='CARIB\nLEAGUE', region='carib', style='region', pos={'w': (-62.5, 5.0, 2.8, 0, 'none', 30, 2.2)}),
    dict(text='GUARANI\nCONFEDERATION', region='guarani', style='region', pos={'w': (-58.5, -26.5, 3.4, 0, 'none', 40, 2.6)}),
    dict(text='WALLMAPU', region='mapuche', style='state', color='#ffffff', pos={'w': (-69.0, -43.0, 4.2, [-80, -90, 80], 'thin', 60, 3.0)}),
    dict(text='SULTANATE OF\nMAYNILA', region='maynila', style='region', hull=(116, 4.5, 127, 19.5), kind='land',
         pos={'w': (122.6, 11.0, 3.2, 0, 'none', 40, 2.8)}),
    dict(text='CHINA', region='china', style='state', color='#ffffff', pos={'w': (102.5, 33.5, 7.5)}),
    dict(text='EUROPE', style='grey', pos={'w': (12, 49.5, 6.2)}),
    dict(text='AFRICA', style='grey', pos={'w': (20, 5, 6.2)}),
    dict(text='INDIA', style='grey', pos={'w': (78.5, 21.5, 5.8)}),
    dict(text='JAPAN', style='grey', pos={'w': (138.6, 36.4, 3.6, 38, 'none')}),
    dict(text='RUSSIA', style='grey', pos={'w': (98, 62, 6.2)}),
    dict(text='AUSTRALIA', style='grey', pos={'w': (134, -24.5, 6.2)}),
]
cities = [
    dict(label='TENOCHTITLAN', lon=-99.13, lat=19.43, cap=True,
         pos={'w': ((-101.3, 21.3, [0, -10, -20, -30], 25), 3.6, 'hair', 3.0), 'a': ('t', 5.6), 'x': ('tl', 10.0),
              'd': ('t', 4.0)}),
    dict(label='QOSQO', lon=-71.97, lat=-13.53, cap=True, pos={'w': ('r', 4.4)}),
    dict(label='NEW YORK', lon=-74.0, lat=40.71, cap=True, pos={'w': ('l', 3.9)}),
    dict(label='ACAPOLCO', lon=-99.89, lat=16.85, port=True, pos={'w': ('r', 3.6), 'x': ('r', 8.6), 'd': ('r', 3.6)}),
    dict(label='CHOLOLLAN', lon=-98.30, lat=19.06, pos={'x': ('br', 8.0), 'd': ('b', 3.4)}, dot_only_views=()),
    dict(label='COATZACUALCO', lon=-94.43, lat=18.15, port=True, pos={'x': ('t', 8.6), 'd': ('t', 3.4)}),
    dict(label='ZACATECCO', lon=-102.58, lat=22.77, pos={'x': ('l', 8.6), 'd': ('l', 3.4)}),
    dict(label='MAYNILA', lon=121.0, lat=14.6, pos={'w': ((121.25, 16.8, 78), 3.4, 'none', 2.8)}),
    dict(label='CANTON', lon=113.3, lat=23.1, pos={'w': ('tl', 4.2)}),
]
GALLEON_W = [(16.85, -99.89), (15.5, -105), (13.3, -125), (13.0, -150), (13.3, -175), (13.6, 160),
             (13.0, 140), (12.6, 126.0), (12.55, 124.25), (12.45, 123.6), (12.6, 122.7), (12.95, 121.9), (13.55, 121.1), (13.8, 120.65), (14.3, 120.55), (14.5, 120.8), (14.58, 120.95)]
routes = [
    dict(wps=GALLEON_W, color=GOLD, tcolor='#8a6d18', label='SILVER ROUTE', smooth=1,
         lpos={'w': (-140, 16.6, 5.0), 'x': (-103.4, 15.3, 8.0, [-10, -8, -12, -6])}),
    # Gulf route: Coatzacualco to the Free Caribbean (regional map only)
    dict(wps=[(18.15, -94.43), (18.6, -94.2), (19.6, -93.0), (21.9, -90.4), (22.45, -88.0), (22.3, -86.2),
              (22.6, -84.6), (23.13, -82.38)], color='#3f6f9a', tcolor='#2b5276', label='GULF ROUTE', smooth=1,
         views=('x',), lpos={'x': (-91.9, 21.5, 8.0, [33, 30, 36, 27, 0])}),
    dict(wps=[(14.58, 120.95), (14.5, 120.8), (14.35, 120.5), (14.6, 120.0), (16.0, 119.3), (19.5, 116.8), (21.6, 114.2), (22.3, 113.75), (22.75, 113.6), (23.1, 113.3)], color=GOLD, tcolor='#8a6d18', label='', smooth=1),
]
legend = [
    ('Mexica Federation', [('fill', JADE)]),
    ('Maya League (autonomous)', [('hatch', JADE, '#a9d6c2', '//////')]),
    ('Federated members (never conquered)', [('hatch', JADE, '#a9d6c2', '\\\\\\\\\\\\')]),
    ('Treaty provinces (no veto)', [('hatch', JADE, '#a9d6c2', 'xxxxxx')]),
    ('Allied nations (Indigenous)', [('hatch', ALLY_FC, ALLY_HC, '////')]),
    ('Independent nations', [('fill', SAGE), ('fill', LSAGE), ('fill', GOLD), ('fill', LTEAL), ('fill', MAYNILA_FC)]),
    ('South American nations', [('fill', '#e6d9a0'), ('fill', '#c9bf8f'), ('fill', '#d9c9a8'), ('hatch', '#d5e3c6', '#7fa36c', '\\\\\\\\'), ('fill', '#b08a6a')]),
    ('Brasil (Portuguese-speaking coast)', [('fill', OLIVE)]),
    ('Atlantic Republic and British North', [('fill', ATL), ('fill', BRIT)]),
    ('China', [('fill', CHINA)]),
    ('Other states', [('fill', '#cfc9bf')]),
    ('Silver route', [('line', GOLD)]),
]
legend_x = [
    ('Mexica Federation', [('fill', JADE)]),
    ('Maya League (autonomous)', [('hatch', JADE, '#a9d6c2', '//////')]),
    ('Federated members (never conquered)', [('hatch', JADE, '#a9d6c2', '\\\\\\')]),
    ('Treaty provinces (no veto)', [('hatch', JADE, '#a9d6c2', 'xxxxxx')]),
    ('Capital · city · port', [('cap',), ('dot',), ('port',)]),
    ('2035 rail corridor', [('rail',)]),
    ('Sea routes', [('line', GOLD), ('line', '#3f6f9a')]),
]
# 2035 rail corridors, all radiating from Tenochtitlan (lon, lat)
TEN = (-99.13, 19.43)
rails = [
    dict(xy=[TEN, (-99.35, 19.85), (-99.95, 20.4), (-100.45, 20.75), (-101.05, 21.2), (-101.75, 21.95), (-102.58, 22.77),
             (-103.45, 23.9), (-104.4, 25.2), (-105.3, 26.6), (-106.1, 28.0)]),              # north: silver line
    dict(xy=[TEN, (-98.75, 19.22), (-98.30, 19.06), (-97.75, 18.9), (-97.15, 18.82), (-96.55, 18.5),
             (-95.75, 18.25), (-95.05, 18.1), (-94.43, 18.15)]),                             # east: to the Gulf
    dict(xy=[(-94.43, 18.15), (-94.75, 17.6), (-94.95, 17.0), (-95.1, 16.55), (-95.2, 16.2)], smooth=1),  # isthmus
    dict(xy=[TEN, (-99.2, 18.95), (-99.35, 18.4), (-99.5, 17.9), (-99.6, 17.4), (-99.89, 16.85)]),  # south: Pacific
]
detail = dict(title='DETAIL · CENTRAL MEXICO (CEMANAHUAC)', x_title='REGIONAL MAP · THE VALLEY OF MEXICO AND NEIGHBOURS',
              lon0=-106.5, lon1=-86.5, lat0=14.0, box_w=(1750, 470, 760, 520),
              x_lon0=-106.5, x_lon1=-86.5, x_lat0=13.9)
spec = dict(lon_c=-150, title='CEMANAHUAC WORLD, 2035', subtitle='ALTERNATE-HISTORY POLITICAL MAP · PRODUCTION REFERENCE',
            subtitle_a='THE AMERICAS · DETAIL', regions=regions, labels=labels, cities=cities, routes=routes,
            legend=legend, legend_w=920, legend_x=legend_x, rails=rails, detail=detail)

if __name__ == '__main__':
    names = {'w': 'mexica_map.png', 'a': 'mexica_map_americas.png', 'x': 'mexica_map_regional.png'}
    for v in sys.argv[1:] or ['w', 'a', 'x']:
        render.render(G, spec, v, OUT + '/' + names[v])
