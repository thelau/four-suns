"""MAP 3 - MAYA LEAGUE WORLD, 2035"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shapely.geometry import box, Polygon
from shapely.ops import unary_union
from common import *
from common import _has
from mapkit import poly
import render

MAYA_BLUE = '#3f7fae'
ROUTE_BLUE = '#3f7fae'

# Western edge of the League, hand-drawn on natural lines: up the Grijalva from its mouth to Villahermosa, along
# the northern and eastern foot of the Chiapas highlands (lowland Chiapas stays in the League), to Tacana volcano
# and down the Suchiate to the Pacific.
MAYA_WEST = [(-92.65, 18.62), (-92.72, 18.42), (-92.82, 18.2), (-92.93, 17.99), (-93.02, 17.8), (-92.98, 17.6),
             (-92.85, 17.45), (-92.68, 17.3), (-92.5, 17.17), (-92.3, 17.0), (-92.13, 16.8), (-92.02, 16.58),
             (-91.96, 16.38), (-91.98, 16.15), (-92.06, 15.9), (-92.14, 15.62), (-92.16, 15.35), (-92.1, 15.13),
             (-92.15, 14.95), (-92.18, 14.75), (-92.23, 14.53), (-92.3, 13.6)]
MAYA_POLY = Polygon(MAYA_WEST + [(-85.0, 13.6), (-85.0, 23.5), (-92.65, 23.5)])
maya = unary_union([MX('Yucatán', 'Campeche', 'Quintana Roo', 'Tabasco', 'Chiapas'), G.c('BLZ'), G.c('GTM')]
                   ).intersection(MAYA_POLY)
# 2035: only the Yucatan conquest failed; Cortes, the epidemics and English/French settlement all happened, so the
# rest of the Americas are post-colonial successor states; only the Arctic and sub-Arctic north is Indigenous-ruled.
NA35 = north_america_2035()
new_spain = unary_union([mexico_central_america(), caribbean_all(), NA35['sw']]).difference(maya)
cuba = G.c('CUB')
# the Guianas were English, Dutch and French, not Spanish
guianas = unary_union([G.c('GUY'), G.c('SUR'), FR_GUIANA])
sp_south = south_america_all().difference(G.c('BRA')).difference(G.c('FLK')).difference(guianas)
brazil = G.c('BRA')
english = NA35['south']        # COLUMBIA: English-speaking republic
northfed = NA35['north']       # UPPER CANADA: English-speaking loyalist federation (Quebec = Lower Canada, separate)
nfrance = NA35['quebec']       # QUEBEC: French-speaking
indig = NA35['band']           # Indigenous nations of the North
NORTH_FED = '#9fb4cc'

regions = [
    dict(key='indig', geom=indig, fc=INDIG),
    dict(key='english', geom=english, fc=ENGLISH),
    dict(key='nfrance', geom=nfrance, fc=NEW_FRANCE),
    dict(key='northfed', geom=northfed, fc=NORTH_FED),
    dict(key='newspain', geom=new_spain, fc=NEW_SPAIN),
    dict(key='spsouth', geom=sp_south, fc=SP_SOUTH),
    dict(key='brazil', geom=brazil, fc=BRAZIL_PT),
    dict(key='guianas', geom=guianas, fc=NEW_FRANCE),
    dict(key='maya', geom=maya, fc=MAYA_BLUE),
    dict(key='china', geom=china(), fc=CHINA),
]
regions_cuba = cuba  # label target
# successor-state borders (white, outline only)
regions += [dict(key='succ_' + c, geom=G.c(c), fc=None) for c in
            ['MEX'] + CENTRAL_AMERICA + [c for c in ('CUB', 'HTI', 'DOM', 'JAM', 'BHS') if _has(c)] +
            [c for c in SOUTH_AMERICA if c not in ('BRA', 'FLK')]]

# City-state boundaries inside the League (thin dashed, detail views only), clipped to League land
J_ICH = (-89.3, 20.0)     # Ichkaansiho' / Chichen / Nojpeten
J_CHA = (-88.85, 19.88)   # Chichen / Nojpeten / Chactemal
J_KUS = (-88.3, 19.78)    # Chichen / Kusamil / Chactemal
J_HIL = (-89.25, 15.78)   # Nojpeten / Chactemal / Iximche'
J_QI = (-90.62, 15.66)    # Nojpeten / Q'umarkaj / Iximche'
CITY_STATE_LINES = [
    [(-88.9, 21.6), (-88.92, 21.2), (-89.0, 20.85), (-89.1, 20.5), J_ICH],                      # Ichk | Chichen
    [(-87.72, 21.75), (-87.78, 21.35), (-87.88, 21.0), (-87.95, 20.6), (-88.08, 20.15), J_KUS],    # Chichen | Kusamil
    [J_ICH, (-89.05, 19.92), J_CHA, (-88.55, 19.8), J_KUS],                                        # Chichen | south
    [J_ICH, (-89.6, 19.65), (-89.95, 19.35), (-90.3, 19.1), (-90.7, 18.95), (-91.1, 18.88), (-91.5, 18.7)],  # Ichk | Nojpeten
    [J_KUS, (-88.0, 19.62), (-87.7, 19.55), (-87.2, 19.5)],                                        # Kusamil | Chactemal
    [J_CHA, (-88.98, 19.4), (-89.1, 18.85), (-89.16, 18.3), (-89.12, 17.85), (-89.02, 17.35),       # Nojpeten | Chactemal
     (-88.96, 16.85), (-89.05, 16.3), J_HIL],
    [(-92.2, 16.12), (-91.75, 16.02), (-91.3, 15.9), (-90.95, 15.78), J_QI, (-90.25, 15.6),        # lowland | highland
     (-89.8, 15.62), J_HIL, (-88.95, 15.86), (-88.6, 15.95)],
    [J_QI, (-90.78, 15.42), (-90.92, 15.22), (-91.04, 15.02), (-91.1, 14.86), (-91.15, 14.62),      # Q'umarkaj | Iximche'
     (-91.28, 14.38), (-91.42, 14.1), (-91.55, 13.7)],
]
dashed = [dict(xy=l, clip=maya.buffer(-0.01), detail_only=True, obstacle=('x',), smooth=2, color='#cfe1ef', lw=0.75, dash=(4, 2.6))
          for l in CITY_STATE_LINES]

labels = [
    dict(text='MAYA\nLEAGUE', region='maya', style='state', color='#ffffff',
         pos={'w': (-89.6, 18.6, 3.8, 0, 'none', 30, 3.2), 'a': (-89.6, 18.6, 6.0, 0, 'hair', 40, 5.0),
              'x': (-89.9, 17.9, 15.0, 0, 'thin', 80, 12)}),
    dict(text='MEXICO', region='newspain', style='state', pos={'w': (-102.5, 24.8, 6.0, 0, 'thin', 40, 4.5),
                                                                 'x': (-96.6, 17.6, 9.0, 0, 'thin', 80, 7.5)}),
    dict(text='CUBA', region='newspain', style='region',
         pos={'w': (-79.2, 21.9, 3.2, [-14, -18, -10, -22], 'none', 30, 2.8),
              'a': (-79.0, 21.8, 5.0, [-14, -18, -10, -22], 'hair', 40, 4.2)}),
    dict(text='SPANISH-SPEAKING\nREPUBLICS', region='spsouth', style='region', pos={'w': (-65.0, -27.0, 5.0, 0, 'thin', 70, 4.0)}),
    dict(text='BRAZIL', region='brazil', style='region', pos={'w': (-51.5, -10.0, 5.4, 0, 'thin', 60, 4.0)}),
    dict(text='COLUMBIA', region='english', style='state', color='#1d2f45',
         pos={'w': (-96.0, 39.0, 5.6, 0, 'thin', 50, 4.4), 'a': (-96.0, 39.0, 8.4, 0, 'thin', 70, 6.6)}),
    dict(text='UPPER\nCANADA', region='northfed', style='region', color='#1d2f45',
         pos={'w': (-106.0, 53.6, 4.4, 0, 'thin', 50, 3.4), 'a': (-106.0, 53.6, 6.8, 0, 'thin', 70, 5.2)}),
    dict(text='QUÉBEC', region='nfrance', style='region', color='#2e3a48',
         pos={'w': (-72.5, 48.6, 3.6, [0, 15, -15, 25], 'none', 40, 3.0), 'a': (-72.5, 48.6, 5.6, [0, 15, -15, 25], 'thin', 50, 4.4)}),
    dict(text='INDIGENOUS NATIONS\nOF THE NORTH', region='indig', style='region', color='#3d5a2c',
         pos={'w': (-117.0, 64.5, 4.6, 0, 'thin', 60, 3.6), 'a': None}),
    dict(text='CHINA', region='china', style='state', color='#ffffff', pos={'w': (102.5, 33.5, 7.5)}),
    dict(text='EUROPE', style='grey', pos={'w': (12, 49.5, 6.2)}),
    dict(text='AFRICA', style='grey', pos={'w': (20, 5, 6.2)}),
    dict(text='INDIA', style='grey', pos={'w': (78.5, 21.5, 5.8)}),
    dict(text='RUSSIA', style='grey', pos={'w': (98, 62, 6.2)}),
    dict(text='AUSTRALIA', style='grey', pos={'w': (134, -24.5, 6.2)}),
    # detail-only context labels
    dict(text='HONDURAS', region='newspain', style='grey', color='#7b6650', pos={'x': (-87.0, 14.6, 6.0, 0, 'thin', 60, 5)}),
]
cities = [
    dict(label="ICHKAANSIHO'", lon=-89.62, lat=20.97, cap=True, port=True, pos={'x': ('t', 10.0), 'd': ('t', 5.0)},
         dot_only_views=('w', 'a')),
    dict(label='KUSAMIL', lon=-86.92, lat=20.42, port=True, pos={'x': ('l', 8.6), 'd': ('l', 4.2)},
         leader={'x': (-86.25, 20.05), 'd': (-86.2, 19.95)}, dot_only_views=('w', 'a')),
    dict(label='CHACTEMAL', lon=-88.3, lat=18.5, port=True, pos={'x': ('l', 8.6), 'd': ('b', 4.2)}),
    dict(label="IXIMCHE'", lon=-90.99, lat=14.74, pos={'x': ('r', 8.6), 'd': ('r', 4.2)}),
    dict(label='CHICHÉN', lon=-88.57, lat=20.68, pos={'x': ('b', 8.6), 'd': ('b', 4.2)}),
    dict(label='NOJPETÉN', lon=-89.89, lat=16.93, pos={'x': ('r', 8.6), 'd': ('r', 4.2)}),
    dict(label="Q'UMARKAJ", lon=-91.17, lat=15.02, pos={'x': ('l', 8.6), 'd': ('l', 4.2)}),
    dict(label='LONDON', lon=-0.12, lat=51.5, pos={'w': ('tl', 4.0)}),
    dict(label='AMSTERDAM', lon=4.9, lat=52.37, pos={'w': ('tr', 4.0)}),
    dict(label='CANTON', lon=113.3, lat=23.1, pos={'w': ('tl', 4.2)}),
]
ATL = [(20.42, -86.92), (21.0, -86.55), (21.8, -86.1), (23.2, -85.3), (24.1, -83.6), (24.35, -81.5),
       (24.6, -80.4), (26.5, -79.75), (30.5, -78.6), (35.0, -73.5), (41.0, -58.0), (46.0, -38.0), (49.0, -15.0),
       (49.6, -6.8), (50.1, -3.5), (50.6, 0.0), (51.1, 1.6), (51.45, 1.15), (51.5, 0.55), (51.5, -0.12)]
AMS = [(51.1, 1.6), (51.7, 2.8), (52.3, 4.2), (52.47, 4.58), (52.37, 4.9)]
PAC = [(13.93, -90.82), (13.75, -92.5), (13.6, -96), (13.2, -110), (13.0, -135), (14.0, -160), (16.0, 170), (18.3, 145),
       (19.9, 126), (20.55, 121.4), (21.5, 117.0), (22.15, 114.1), (22.5, 113.65), (23.1, 113.3)]
routes = [
    dict(wps=ATL, color=ROUTE_BLUE, tcolor='#2b5f86', label='CARIBBEAN AND ATLANTIC TRADE',
         lpos={'w': (-38, 47.5, 4.6, [13, 10, 16]), 'x': (-85.9, 21.7, 7.0, [60, 55, 65, 50]), 'd': None}),
    dict(wps=AMS, color=ROUTE_BLUE, tcolor='#2b5f86', label='', smooth=1),
    dict(wps=PAC, color=GOLD, tcolor='#8a6d18', label='PACIFIC TRADE',
         lpos={'w': (-140, 16.5, 5.0, [2, 0, 4]), 'x': (-94.6, 14.1, 8.0, [4, 2, 6, 0]), 'd': None}),
]
legend = [
    ('Maya League', [('fill', MAYA_BLUE)]),
    ('Spanish-speaking successor states', [('fill', NEW_SPAIN), ('fill', SP_SOUTH)]),
    ('Other successor states of colonies', [('fill', BRAZIL_PT), ('fill', ENGLISH), ('fill', NORTH_FED),
                                            ('fill', NEW_FRANCE)]),
    ('Indigenous nations of the North', [('fill', INDIG)]),
    ('China', [('fill', CHINA)]),
    ('Other states', [('fill', '#cfc9bf')]),
    ('Trade routes', [('line', ROUTE_BLUE), ('line', GOLD)]),
]
legend_x = [
    ('Maya League', [('fill', MAYA_BLUE)]),
    ('City-state boundary', [('dash', '#cfe1ef', MAYA_BLUE)]),
    ('Spanish-speaking successor states', [('fill', NEW_SPAIN)]),
    ('Capital · city · port', [('cap',), ('dot',), ('port',)]),
    ('2035 rail corridor', [('rail',)]),
    ('Trade routes', [('line', ROUTE_BLUE), ('line', GOLD)]),
]
ICH, CHI = (-89.62, 20.97), (-88.57, 20.68)
rails = [  # 2035 rail corridors (lon, lat)
    dict(xy=[ICH, (-89.1, 20.8), CHI, (-87.9, 20.62), (-87.35, 20.6), (-87.07, 20.63)]),         # to the Kusamil ferry
    dict(xy=[ICH, (-90.1, 20.3), (-90.45, 19.85), (-90.3, 19.2), (-90.2, 18.4), (-90.0, 17.6), (-89.89, 16.93),
             (-90.3, 16.2), (-90.8, 15.6), (-91.17, 15.02), (-91.05, 14.85), (-90.99, 14.74), (-90.9, 14.3),
             (-90.82, 13.93)]),                                                                  # spine to the Pacific
    dict(xy=[CHI, (-88.45, 20.0), (-88.35, 19.3), (-88.3, 18.5)]),                                 # to Chactemal
    dict(xy=[(-88.3, 18.5), (-88.8, 18.0), (-89.4, 17.4), (-89.89, 16.93)]),                      # Chactemal - Nojpeten
]
detail = dict(title='DETAIL · YUCATÁN AND GUATEMALA', x_title='REGIONAL MAP · YUCATÁN AND GUATEMALA', lon0=-98.0, lon1=-85.0, lat0=13.4, box_w=(60, 520, 760, 520),
              x_lon0=-98.0, x_lon1=-85.0, x_lat0=13.3)
spec = dict(title='MAYA LEAGUE WORLD, 2035', subtitle='ALTERNATE-HISTORY POLITICAL MAP · PRODUCTION REFERENCE',
            subtitle_a='THE AMERICAS · DETAIL', regions=regions, labels=labels, cities=cities, routes=routes,
            legend=legend, detail=detail, dashed_lines=dashed, legend_x=legend_x, rails=rails)

if __name__ == '__main__':
    names = {'w': 'maya_map.png', 'a': 'maya_map_americas.png', 'x': 'maya_map_regional.png'}
    for v in sys.argv[1:] or ['w', 'a', 'x']:
        render.render(G, spec, v, OUT + '/' + names[v])
