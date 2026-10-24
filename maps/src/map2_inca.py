"""MAP 2 - TAWANTINSUYU WORLD, 2035"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shapely.geometry import box
from shapely.ops import unary_union
from common import *
from common import _has
from mapkit import poly
import render

AMAZ_FC, AMAZ_HC = '#d5e3c6', '#7fa36c'
MAPUCHE = '#b08a6a'
NORTH_FED = '#9fb4cc'

# Southern Nations: Chile south of the Maule, Argentina south of ~35 S (Atuel headwaters, then the Salado del Sur)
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
new_granada = unary_union([G.c('COL'), G.c('VEN')]).difference(taw)
# 2035: Pizarro failed, but Cortes, the epidemics and English/French settlement all still happened, so North America
# is a set of post-colonial successor states; only the Arctic and sub-Arctic north stays under Indigenous self-rule.
NA35 = north_america_2035()
new_spain = unary_union([mexico_central_america(), caribbean_all(), NA35['sw']])
brazil = unary_union([G.c('BRA'), G.c('URY')]).intersection(BRAZIL_COAST)
mapuche = unary_union([G.c('CHL'), G.c('ARG')]).intersection(SOUTH_POLY).difference(taw)
amazon = south_america_all().difference(unary_union([taw, new_granada, brazil, mapuche, G.c('FLK'), GALAPAGOS]))
english = NA35['south']        # ALLEGHANIA: English-speaking republic (W. Irving's 1839 name)
northfed = NA35['north']       # RUPERT'S LAND: federation grown from the 1670 Hudson's Bay charter lands
nfrance = NA35['quebec']       # QUEBEC: French-speaking republic
indig = NA35['band']           # Indigenous nations of the North

regions = [
    dict(key='indig', geom=indig, fc=INDIG),
    dict(key='english', geom=english, fc=ENGLISH),
    dict(key='nfrance', geom=nfrance, fc=NEW_FRANCE),
    dict(key='northfed', geom=northfed, fc=NORTH_FED),
    dict(key='newspain', geom=unary_union([new_spain, new_granada]), fc=NEW_SPAIN),
    dict(key='brazil', geom=brazil, fc=BRAZIL_PT),
    dict(key='amazon', geom=amazon, fc=AMAZ_FC, hatch='\\\\\\\\', hc=AMAZ_HC),
    dict(key='mapuche', geom=mapuche, fc=MAPUCHE),
    dict(key='taw', geom=taw, fc=GOLD),
    dict(key='china', geom=china(), fc=CHINA),
    dict(key='phil', geom=G.c('PHL'), fc=NEW_SPAIN),
]
# successor-state borders (white, outline only)
regions += [dict(key='succ_' + c, geom=G.c(c), fc=None) for c in
            ['MEX', 'COL', 'VEN'] + CENTRAL_AMERICA + [c for c in ('CUB', 'HTI', 'DOM', 'JAM', 'BHS') if _has(c)]]

QOSQO = (-71.97, -13.53)
dashed = [  # suyu divisions, radiating from Qosqo
    dict(xy=[QOSQO, (-72.35, -12.9), (-72.75, -12.2), (-73.2, -11.55)]),             # Chinchay | Anti
    dict(xy=[QOSQO, (-71.2, -13.85), (-70.3, -14.1), (-69.35, -13.95)]),             # Anti | Qulla
    dict(xy=[QOSQO, (-71.75, -14.6), (-71.25, -15.6), (-70.95, -16.6), (-71.2, -17.4), (-71.36, -17.64)]),  # Qulla | Kunti
    dict(xy=[QOSQO, (-72.75, -14.0), (-73.7, -14.75), (-74.6, -15.25), (-75.05, -15.35)]),  # Kunti | Chinchay
]
for d in dashed:
    d['color'] = '#7a6420'
    d['lw'] = 0.7

labels = [
    dict(text='TAWANTINSUYU', region='taw', style='state',
         pos={'w': (-71.5, -19.0, 5.4, [-62, -58, -66, -54, 0], 'thin', 70, 4.2), 'a': (-68.6, -27.5, 7.4, [-82, -78, -86, 90], 'thin', 60, 6.0),
              'x': (-68.9, -27.0, 13.0, [-82, -78, -86, 90], 'thin', 90, 9.0), 'd': (-68.9, -27.0, 3.6, [-82, -78, -86], 'none', 40, 2.8)}),
    dict(text='CHINCHAYSUYU', region='taw', style='sub', color='#5a4710',
         pos={'a': (-77.6, -7.6, 5.4, [-58, -50, -66], 'hair', 50, 3.8), 'x': (-77.9, -7.0, 8.0, [-58, -50, -66], 'thin', 70, 6.0)}),
    dict(text='ANTISUYU', region='taw', style='sub', color='#5a4710',
         pos={'a': (-70.9, -13.25, 4.4, [0, -15, 15], 'hair', 18, 3.2), 'x': (-70.6, -13.1, 6.4, [0, -15, 15, -30], 'thin', 40, 4.8), 'd': None}),
    dict(text='QULLASUYU', region='taw', style='sub', color='#5a4710',
         pos={'a': (-66.8, -19.6, 5.6, [0, -30, -50], 'hair', 50, 3.8), 'x': (-67.2, -21.6, 8.0, [0, -30, -50], 'thin', 60, 6.0)}),
    dict(text='KUNTISUYU', region='taw', style='sub', color='#5a4710',
         pos={'a': (-73.3, -15.2, 4.6, [-38, -30, -45, 0], 'hair', 30, 3.0), 'x': (-73.4, -15.3, 6.6, [-38, -30, -45, 0], 'thin', 40, 5.0),
              'd': None}),
    dict(text='MEXICO', region='newspain', style='state', pos={'w': (-102.5, 24.8, 6.0, [0, -35, -40], 'thin', 40, 4.5)}),
    dict(text='NEW GRANADA', region='newspain', style='region', pos={'w': (-71.0, 6.0, 4.4, 0, 'thin', 40, 3.4), 'a': (-73.5, 4.0, 6.4, 0, 'thin', 50, 5.0), 'x': (-72.5, 2.3, 7.4, 0, 'thin', 60, 5.6)}),
    dict(text='BRAZIL', region='brazil', style='region',
         pos={'w': (-41.5, -11.5, 4.0, [-64, -58, -70, -52], 'hair', 70, 3.2), 'x': (-42.5, -10.0, 8.0, [-60, -55, -65, 0], 'thin', 80, 6.0)}),
    dict(text='AMAZON NATIONS', region='amazon', style='state', color='#2f4a25', halo=(2.0, AMAZ_FC),
         pos={'w': (-60.0, -6.0, 5.6, 0, 'thin', 60, 4.4), 'x': (-58.5, -8.0, 11.0, 0, 'thin', 90, 8.0)}),
    dict(text='SOUTHERN\nNATIONS', region='mapuche', style='region', color='#2a1e14',
         pos={'w': (-68.0, -41.0, 4.6, 0, 'thin', 60, 3.6), 'x': (-64.0, -36.2, 7.0, 0, 'thin', 60, 5.0)}),
    dict(text='ALLEGHANIA', region='english', style='state', color='#1d2f45',
         pos={'w': (-96.0, 39.0, 6.2, 0, 'thin', 50, 4.8), 'a': (-96.0, 39.0, 9.0, 0, 'thin', 70, 7.0)}),
    dict(text="RUPERT'S\nLAND", region='northfed', style='region', color='#1d2f45',
         pos={'w': (-106.0, 53.6, 4.6, 0, 'thin', 50, 3.6), 'a': (-106.0, 53.6, 7.0, 0, 'thin', 70, 5.4)}),
    dict(text='QUÉBEC', region='nfrance', style='region', color='#2e3a48',
         pos={'w': (-72.5, 48.6, 3.6, [0, 15, -15, 25], 'none', 40, 3.0), 'a': (-72.5, 48.6, 5.6, [0, 15, -15, 25], 'thin', 50, 4.4)}),
    dict(text='INDIGENOUS NATIONS\nOF THE NORTH', region='indig', style='region', color='#3d5a2c',
         pos={'w': (-117.0, 64.5, 4.6, 0, 'thin', 60, 3.6), 'a': None}),
    dict(text='CHINA', region='china', style='state', color='#ffffff', pos={'w': (102.5, 33.5, 7.5)}),
    dict(text='PHILIPPINES', region='phil', style='region', hull=(116, 4.5, 127, 19.5), kind='land',
         pos={'w': (122.6, 11.6, 3.4, 0, 'none', 40, 3.0)}),
    dict(text='EUROPE', style='grey', pos={'w': (12, 49.5, 6.2)}),
    dict(text='AFRICA', style='grey', pos={'w': (20, 5, 6.2)}),
    dict(text='INDIA', style='grey', pos={'w': (78.5, 21.5, 5.8)}),
    dict(text='RUSSIA', style='grey', pos={'w': (98, 62, 6.2)}),
    dict(text='AUSTRALIA', style='grey', pos={'w': (134, -24.5, 6.2)}),
]
cities = [
    dict(label='QOSQO', lon=-71.97, lat=-13.53, cap=True, pos={'w': ('r', 4.4), 'a': ('l', 5.8), 'x': ('l', 10.0), 'd': ('r', 3.6)}),
    dict(label='KITU', lon=-78.47, lat=-0.18, cap=True, pos={'w': ('r', 4.0), 'a': ('r', 5.4), 'x': ('r', 9.0), 'd': ('r', 3.2)}),
    dict(label='RIMAQ', lon=-77.04, lat=-12.05, port=True, pos={'w': ('r', 3.8), 'a': ('r', 5.2), 'x': ('l', 8.6), 'd': ('l', 3.0)}),
    # Chukiwitu (Chucuito) on the Titicaca shore, 15.89 S 69.89 W
    dict(label='CHUKIWITU', lon=-69.89, lat=-15.89, pos={'w': ('r', 3.6), 'a': ('br', 5.0), 'x': ('r', 8.6), 'd': ('r', 3.0)}),
    dict(label='PUTUQSI', lon=-65.75, lat=-19.58, pos={'w': ('r', 3.6), 'a': ('r', 5.0), 'x': ('r', 8.6), 'd': ('r', 3.0)}),
    dict(label='MANILA', lon=121.0, lat=14.6, pos={'w': ((121.25, 16.8, 78), 3.4, 'none', 2.8)}),
    dict(label='CANTON', lon=113.3, lat=23.1, pos={'w': ('tl', 4.2)}),
]
PAC = [(-12.05, -77.04), (-12.6, -80), (-10.5, -95), (-5, -120), (2, -145), (8, -168), (12.0, 170),
       (13.4, 146), (12.9, 135), (12.6, 126.0), (12.55, 124.25), (12.45, 123.6), (12.6, 122.7), (12.95, 121.9), (13.55, 121.1), (13.8, 120.65), (14.3, 120.55), (14.5, 120.8), (14.58, 120.95)]
routes = [
    dict(wps=PAC, color=GOLD, tcolor='#8a6d18', label='PACIFIC ROUTE', smooth=1,
         lpos={'w': (-128, 1.5, 5.0, 14), 'x': (-89.0, -9.6, 8.0, [8, 6, 10, 4])}),
    dict(wps=[(14.58, 120.95), (14.5, 120.8), (14.35, 120.5), (14.6, 120.0), (16.0, 119.3), (19.5, 116.8), (21.6, 114.2), (22.3, 113.75), (22.75, 113.6), (23.1, 113.3)], color=GOLD, tcolor='#8a6d18', label='', smooth=1),
]
legend = [
    ('Tawantinsuyu', [('fill', GOLD)]),
    ('Independent nations', [('hatch', AMAZ_FC, AMAZ_HC, '\\\\\\\\'), ('fill', MAPUCHE)]),
    ('Indigenous nations of the North', [('fill', INDIG)]),
    ('Successor states of colonies', [('fill', NEW_SPAIN), ('fill', BRAZIL_PT), ('fill', ENGLISH), ('fill', NORTH_FED),
                                      ('fill', NEW_FRANCE)]),
    ('China', [('fill', CHINA)]),
    ('Other states', [('fill', '#cfc9bf')]),
    ('Pacific route', [('line', GOLD)]),
]
legend_x = [
    ('Tawantinsuyu', [('fill', GOLD)]),
    ('Suyu boundary', [('dash', '#7a6420', GOLD)]),
    ('Independent nations', [('hatch', AMAZ_FC, AMAZ_HC, '\\\\'), ('fill', MAPUCHE)]),
    ('Successor states of colonies', [('fill', NEW_SPAIN), ('fill', BRAZIL_PT)]),
    ('Capital · city · port', [('cap',), ('dot',), ('port',)]),
    ('2035 rail corridor', [('rail',)]),
    ('Pacific route', [('line', GOLD)]),
]
# 2035 rail: the Qhapaq Nan highland spine Kitu -> Qosqo -> Chukiwitu -> Putuqsi -> the south, and the Rimaq branch
rails = [
    dict(xy=[(-78.47, -0.18), (-78.65, -1.7), (-79.0, -2.9), (-79.2, -4.0), (-78.75, -5.6), (-78.5, -7.16),
             (-77.9, -8.6), (-77.5, -9.5), (-76.25, -10.4), (-75.6, -11.6), (-75.2, -12.07), (-74.2, -13.16),
             (-73.4, -13.65), (-72.6, -13.6), QOSQO, (-71.3, -14.2), (-70.8, -14.9), (-70.1, -15.6),
             (-69.89, -15.89), (-69.3, -16.4), (-68.15, -16.5), (-67.1, -17.97), (-66.5, -18.9), (-65.75, -19.58),
             (-65.4, -21.5), (-65.3, -23.3), (-65.4, -24.8), (-65.2, -26.8), (-66.8, -29.4), (-68.5, -31.5),
             (-68.85, -32.9), (-70.0, -33.0), (-70.65, -33.45), (-71.0, -34.4), (-71.6, -35.2)]),
    dict(xy=[(-77.04, -12.05), (-76.4, -11.75), (-75.6, -11.6)], smooth=1),
]
detail = dict(title='DETAIL · THE ANDES', x_title='REGIONAL MAP · THE ANDES FROM KITU TO THE MAULE',
              lon0=-85.0, lon1=-57.0, lat0=-37.0, box_w=(1900, 140, 440, 640),
              x_lon0=-97.0, x_lon1=-40.3, x_lat0=-37.0)
spec = dict(lon_c=-150, title='TAWANTINSUYU WORLD, 2035', subtitle='ALTERNATE-HISTORY POLITICAL MAP · PRODUCTION REFERENCE',
            subtitle_a='THE AMERICAS · DETAIL', regions=regions, labels=labels, cities=cities, routes=routes,
            legend=legend, dashed_lines=dashed, legend_x=legend_x, rails=rails, detail=detail)

if __name__ == '__main__':
    names = {'w': 'inca_map.png', 'a': 'inca_map_americas.png', 'x': 'inca_map_regional.png'}
    for v in sys.argv[1:] or ['w', 'a', 'x']:
        render.render(G, spec, v, OUT + '/' + names[v])
