"""Builder for canon/inca/city_plan.json (Qosqo, 2035). Keeper of Tawantinsuyu, 31 Oct 2026."""
import json, math, sys
from shapely.geometry import Polygon, Point, LineString, MultiPoint
import sys
from shapely.ops import unary_union, voronoi_diagram

ROOT = sys.argv[1] if len(sys.argv) > 1 else '/Users/laurentthevenet/Documents/four-suns'
LAT0 = -13.55
KX, KY = 111.32 * math.cos(math.radians(LAT0)), 110.57


def km2(g):
    return g.area * KX * KY


# Built-up envelope on the Huatanay valley floor and lower slopes (below the 3,750 m terrace line), NW -> SE.
# Saqsaywaman park, Q'enqo, Tipón's terraces and Huacarpay lake lie outside it.
ENV = Polygon([
    (-72.046, -13.5080), (-72.041, -13.4985), (-72.027, -13.4925), (-72.011, -13.4912), (-71.998, -13.4945), (-71.989, -13.5015),
    (-71.9845, -13.5102), (-71.976, -13.5112), (-71.968, -13.5122), (-71.961, -13.5075), (-71.950, -13.5048),
    (-71.936, -13.5048), (-71.920, -13.5062), (-71.904, -13.5085), (-71.888, -13.5150), (-71.874, -13.5230),
    (-71.862, -13.5340), (-71.850, -13.5440), (-71.838, -13.5510), (-71.822, -13.5570), (-71.806, -13.5625),
    (-71.794, -13.5735), (-71.778, -13.5815), (-71.760, -13.5880), (-71.742, -13.5935), (-71.722, -13.5985),
    (-71.705, -13.6035), (-71.692, -13.6100), (-71.6865, -13.6195), (-71.692, -13.6270), (-71.704, -13.6270),
    (-71.716, -13.6230), (-71.725, -13.6175), (-71.727, -13.6070), (-71.745, -13.6065), (-71.760, -13.6045),
    (-71.776, -13.6000), (-71.792, -13.5945), (-71.807, -13.5860), (-71.821, -13.5790), (-71.836, -13.5735),
    (-71.851, -13.5700), (-71.866, -13.5675), (-71.881, -13.5665), (-71.896, -13.5660), (-71.911, -13.5640),
    (-71.926, -13.5615), (-71.941, -13.5600), (-71.955, -13.5610), (-71.967, -13.5660), (-71.979, -13.5735),
    (-71.993, -13.5730), (-72.006, -13.5655), (-72.012, -13.5540), (-72.018, -13.5430), (-72.024, -13.5330),
    (-72.034, -13.5250), (-72.046, -13.5160), (-72.046, -13.5080)])

# Terrain limit (canon: nothing built above the 3,750 m terrace line). Terrarium DEM tiles z14 (maps/cache/dem), ~27 m grid.
import os as _os, pickle as _pk
sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from dem_inca import below_poly, elev
BELOW = below_poly(3750)
PROTECTED = unary_union([
    Polygon([(-71.9925, -13.5104), (-71.9845, -13.5106), (-71.9760, -13.5116), (-71.9670, -13.5128), (-71.9580, -13.5060),
             (-71.9600, -13.4880), (-71.9960, -13.4880), (-71.9985, -13.5030), (-71.9925, -13.5104)]),   # Saqsaywaman park
    Point(-71.9675, -13.5105).buffer(0.0022),    # Q'enqo huaca
    Point(-71.7830, -13.5705).buffer(0.0055),    # Tipón water gardens and terraces
    Point(-71.7085, -13.6155).buffer(0.0040),    # Piquillaqta (Wari city)
    Polygon([(-71.7445, -13.6105), (-71.7410, -13.6085), (-71.7355, -13.6082), (-71.7300, -13.6095), (-71.7272, -13.6125),
             (-71.7285, -13.6160), (-71.7335, -13.6182), (-71.7395, -13.6180), (-71.7440, -13.6155), (-71.7455, -13.6128)]).buffer(0.0004),   # Huacarpay lake
])
HAND_ENV = ENV
_box = lambda x0, x1: Polygon([(x0, -13.40), (x1, -13.40), (x1, -13.70), (x0, -13.70)])
_g = unary_union([ENV.buffer(0.007).intersection(_box(-72.10, -71.935)), ENV.buffer(0.0005).intersection(_box(-71.935, -71.80)),
                  ENV.buffer(-0.0012).intersection(_box(-71.80, -71.60))])
_g = _g.intersection(BELOW).difference(PROTECTED)
_g = _g.difference(Polygon([(-71.6860, -13.58), (-71.66, -13.58), (-71.66, -13.65), (-71.6860, -13.65)]))   # beyond the gate
ENV = max(getattr(_g, 'geoms', [_g]), key=lambda q: q.area).simplify(0.0002).buffer(0)

# District 1: the puma core between the Saphy and the Tullumayu, from below Saqsaywaman to Pumaqchupan.
CORE = Polygon([(-71.9925, -13.5150), (-71.9870, -13.5136), (-71.9800, -13.5133), (-71.9740, -13.5133), (-71.9722, -13.5150),
                (-71.9720, -13.5190), (-71.9722, -13.5215), (-71.9705, -13.5240), (-71.9688, -13.5275), (-71.9715, -13.5318),
                (-71.9800, -13.5325), (-71.9880, -13.5300), (-71.9930, -13.5250), (-71.9945, -13.5195), (-71.9925, -13.5150)])

SEEDS = {   # district id -> seed points (cells of all seeds of a district are merged)
    'd2': [(-71.9830, -13.5122), (-71.9880, -13.5080), (-71.9960, -13.5020), (-72.0050, -13.4990), (-72.0130, -13.5000),
           (-72.0060, -13.5050)],
    'd3': [(-71.9670, -13.5130), (-71.9600, -13.5100), (-71.9500, -13.5080), (-71.9380, -13.5085), (-71.9250, -13.5090),
           (-71.9450, -13.5130), (-71.9330, -13.5130)],
    'd4': [(-71.9960, -13.5120), (-72.0060, -13.5130), (-72.0170, -13.5110), (-72.0260, -13.5010), (-72.0350, -13.5080),
           (-72.0380, -13.5190), (-72.0220, -13.5160), (-72.0300, -13.5240)],
    'd5': [(-71.9920, -13.5300), (-71.9880, -13.5390), (-71.9790, -13.5420), (-71.9960, -13.5440), (-71.9850, -13.5470),
           (-71.9765, -13.5370)],
    'd6': [(-71.9500, -13.5240), (-71.9540, -13.5310), (-71.9380, -13.5250), (-71.9420, -13.5330), (-71.9300, -13.5290),
           (-71.9340, -13.5380)],
    'd7': [(-71.9695, -13.5215), (-71.9620, -13.5370), (-71.9470, -13.5440), (-71.9310, -13.5470)],
    'd8': [(-71.9160, -13.5170), (-71.9130, -13.5250), (-71.8990, -13.5270), (-71.9180, -13.5350), (-71.9030, -13.5380),
           ],
    'd9': [(-71.9100, -13.5550), (-71.8900, -13.5580), (-71.8720, -13.5570), (-71.8800, -13.5470), (-71.9220, -13.5580),
           (-71.8600, -13.5650)],
    'd10': [(-71.9900, -13.5590), (-71.9780, -13.5640), (-71.9660, -13.5560), (-71.9990, -13.5660), (-71.9850, -13.5700)],
    'd11': [(-71.8560, -13.5560), (-71.8420, -13.5620), (-71.8300, -13.5660), (-71.8650, -13.5470)],
    'd12': [(-71.8130, -13.5745), (-71.8050, -13.5780), (-71.7880, -13.5860), (-71.7650, -13.5940), (-71.7450, -13.6000), (-71.7200, -13.6040),
            (-71.6980, -13.6150), (-71.7050, -13.6240)],
}


DIST = {  # canon: docs/canon/inca.md "City atlas, chapters 1-4"; canon/inca/atlas_factboard.md table C
    'd1': dict(name='Hanan and Hurin Qosqo (the puma core)', suyu='centre', pop_k=90, area_km2=6, height_m=7, use='civic',
               storeys='2 (1532 heights)', note='The 1532 grid at its 1532 heights: two-storey kancha courts behind trapezoid doors, stone channels, walk-only lanes; Haukaypata, Kusipata, the Qorikancha (the one sacred zone) and Hatun Rumiyoq.'),
    'd2': dict(name='Saqsaywaman and Qolqampata', suyu='Chinchaysuyu', pop_k=110, area_km2=9, height_m=15, use='housing',
               storeys='3-5', note='The puma\'s head and the panaca terraces below it: low compounds in deep gardens of q\'olle and molle, the highest-status district (60 m2 a person). Saqsaywaman park lies outside the built area.'),
    'd3': dict(name='Toqokachi and the Yachaywasi', suyu='Antisuyu', pop_k=220, area_km2=10, height_m=28, use='mixed',
               storeys='6-10, terraced', note='University quarter and weaving courts on the north-east slope; the Yachaywasi halls of square pillars climb the terraces; embassy compounds on the lower slope toward Wanchaq.'),
    'd4': dict(name='Karmenqa and the north-west rim', suyu='Chinchaysuyu', pop_k=300, area_km2=12, height_m=30, use='mixed',
               storeys='6-12, carved terraces', note='Rack-railway terminus and the exit of the Chinchaysuyu road; carved terrace districts climb toward the rim, below the 3,750 m line; altitude clinic beside the terminus.'),
    'd5': dict(name='Kayaukachi and Chakillchaka', suyu='Kuntisuyu', pop_k=330, area_km2=12, height_m=40, use='housing',
               storeys='8-14', note='Middle-income towers on the south-west slope, among the oldest suburbs of the Inca city.'),
    'd6': dict(name='Wanchaq', suyu='Qullasuyu', pop_k=260, area_km2=10, height_m=66, use='civic',
               storeys='18-20 (tallest in the city)', note='State houses and the main interchange where the four trunk lines meet; the tallest towers (18-20 storeys), much of their floor space work space; embassy quarter on its northern slope; Defence House on the low spur to the south.'),
    'd7': dict(name='Rimaqpampa and the Huatanay channel', suyu='Qullasuyu', pop_k=330, area_km2=11, height_m=42, use='mixed',
               storeys='10-14', note='Market district from the Rimaqpampa square down the stone-lined Huatanay channel; middle-income waterfront towers on stepped banks, flat stone footbridges, chicha-house streets.'),
    'd8': dict(name='Larapa', suyu='Antisuyu', pop_k=620, area_km2=16, height_m=64, use='housing',
               storeys='18-20', note='Working towers of the north bank, built in the 1990s and 2010s for puna and Antisuyu arrivals; the densest district (38,750 per km2, 22 m2 a person); chasqui relay stadium.'),
    'd9': dict(name='Qayra', suyu='Qullasuyu', pop_k=330, area_km2=18, height_m=30, use='industry',
               storeys='6-12 among yards', note='Freight yards where the trunk lines meet the valley line, the cable freight line to the qollqa terraces (heritage rows thatched, new rows bronze), and the hall of the Great Quipu cut into the lesser hill at the valley edge.'),
    'd10': dict(name='Huancaro and Ch\'oqo', suyu='Kuntisuyu', pop_k=400, area_km2=14, height_m=40, use='housing',
                storeys='8-14', note='Two side valleys to the south-west filled with working and middle towers along the tram spurs.'),
    'd11': dict(name='Tipón and Saylla', suyu='Qullasuyu', pop_k=480, area_km2=16, height_m=44, use='housing',
                storeys='10-14', note='Down-valley towers round the protected Tipón water gardens, which their ayllu still farm; the valley narrows at Saylla.'),
    'd12': dict(name='Huacarpay and the Rumiqolqa edge', suyu='Qullasuyu', pop_k=530, area_km2=26, height_m=34, use='mixed',
                storeys='6-14, clusters among fields', note='The newest ring at the valley neck: tower clusters with ayllu fields between them, ending at the reed lake and the Rumiqolqa gate wall; farmland here cannot be built on.'),
}


def tile(weights=None):
    pts = [(p, d) for d, ps in SEEDS.items() for p in ps]
    vor = voronoi_diagram(MultiPoint([p for p, _ in pts]), envelope=ENV.buffer(0.05))
    rest = ENV.difference(CORE)
    cells = {d: [] for d in SEEDS}
    for cell in vor.geoms:
        for p, d in pts:
            if cell.contains(Point(p)):
                cells[d].append(cell)
                break
    out = {'d1': CORE}
    for d, cs in cells.items():
        g = unary_union(cs).intersection(rest)
        if g.geom_type == 'MultiPolygon':
            g = max(g.geoms, key=lambda q: q.area)   # drop slivers
        out[d] = g.simplify(0.00015)
    return out


def ring(g, nd=5):
    c = [(round(x, nd), round(y, nd)) for x, y in g.exterior.coords]
    if c[0] != c[-1]:
        c.append(c[0])
    return [list(p) for p in c]


def buffer_ring(coords, w_m):
    g = LineString(coords).buffer(w_m / 1000 / KY, cap_style=2, join_style=2).simplify(0.00005)
    return ring(g, 6)


# ---------------------------------------------------------------- water
HUATANAY = [(-71.9705, -13.5245), (-71.9655, -13.5302), (-71.9575, -13.5348), (-71.9460, -13.5392), (-71.9310, -13.5418),
            (-71.9160, -13.5440), (-71.9010, -13.5468), (-71.8860, -13.5500), (-71.8710, -13.5538), (-71.8560, -13.5588),
            (-71.8410, -13.5640), (-71.8260, -13.5700), (-71.8110, -13.5768), (-71.7960, -13.5845), (-71.7810, -13.5918),
            (-71.7660, -13.5975), (-71.7510, -13.6015), (-71.7300, -13.6030), (-71.7100, -13.6000), (-71.6950, -13.5950)]
SAPHY = [(-71.9842, -13.5098), (-71.9815, -13.5138), (-71.9790, -13.5180), (-71.9760, -13.5222), (-71.9720, -13.5242)]
TULLUMAYU = [(-71.9718, -13.5122), (-71.9712, -13.5165), (-71.9710, -13.5205), (-71.9706, -13.5240)]
LAKE = [(-71.7445, -13.6105), (-71.7410, -13.6085), (-71.7355, -13.6082), (-71.7300, -13.6095), (-71.7272, -13.6125),
        (-71.7285, -13.6160), (-71.7335, -13.6182), (-71.7395, -13.6180), (-71.7440, -13.6155), (-71.7455, -13.6128), (-71.7445, -13.6105)]

# ---------------------------------------------------------------- sacred zone: the Qorikancha precinct and its maize garden
QORIKANCHA = [[-71.9762, -13.5186], [-71.9744, -13.5186], [-71.9738, -13.5196], [-71.9739, -13.5212], [-71.9750, -13.5219],
              [-71.9763, -13.5214], [-71.9767, -13.5200], [-71.9762, -13.5186]]

LANDMARKS = [
    ('Qorikancha', -71.9752, -13.5197, 9, 'sacred zone: the only temple precinct; fitted ashlar chambers, curved west wall, matte bronze roofs with one thin gold band', 'A'),
    ('Haukaypata', -71.9787, -13.5167, 0, 'great plaza, city datum 3,399 m; Inti Raymi libation', 'A'),
    ('Haukaypata ushnu', -71.9785, -13.5165, 2, 'ushnu: stepped stone dais with a libation basin (not a temple)', 'A'),
    ('Kusipata', -71.9808, -13.5172, 0, 'second plaza, west of the Saphy; crier\'s stone', 'A'),
    ('Kasana audience hall', -71.9796, -13.5160, 8, 'Sapa Inca audience hall (trapezoid hall, cloth screen)', 'I'),
    ('Hatunkancha: Council of the Four Quarters', -71.9772, -13.5176, 10, 'Council chamber with hanan and hurin banks and the Law Cord', 'I'),
    ('Hatun Rumiyoq', -71.9757, -13.5157, 4, 'lane of the twelve-angled stone', 'A'),
    ('Pumaqchupan', -71.9712, -13.5252, 0, 'the puma\'s tail, confluence of the Saphy and the Tullumayu', 'A'),
    ('Rimaqpampa', -71.9712, -13.5212, 0, 'market square where decrees were cried', 'A'),
    ('Saqsaywaman', -71.9822, -13.5094, 9, 'three zigzag terrace walls; the lawn is the Inti Raymi dawn stage; state ceremony, not a temple', 'A'),
    ('Q\'enqo huaca', -71.9675, -13.5105, 6, 'carved rock huaca on a ceque, protected', 'A'),
    ('Panaca Council house', -71.9805, -13.5124, 12, 'royal descent houses keep the mallqui here, Qolqampata', 'I'),
    ('Yachaywasi', -71.9700, -13.5135, 24, 'national university, halls of square pillars on terraces', 'AD'),
    ('Karmenqa terminus and altitude clinic', -71.9868, -13.5122, 18, 'rack-railway terminus, oxygen clinic beside it', 'I'),
    ('Wanchaq interchange', -71.9495, -13.5335, 18, 'one long low andesite hall open at both ends; four trunk lines; gondola station on its roof', 'I'),
    ('Embassy quarter', -71.9545, -13.5205, 12, 'forty embassies in kancha compounds, woven hangings at the gates, no flags', 'I'),
    ('Defence House', -71.9580, -13.5462, 15, 'on a low spur above Wanchaq behind three zigzag walls; clay relief models', 'I'),
    ('Hall of the Great Quipu', -71.8960, -13.5620, 20, 'hall cut into a lesser hill at the valley edge; glowing main cord; free-air cooled', 'I'),
    ('Qayra qollqa terraces', -71.8790, -13.5615, 6, 'storehouse rows on the hill (heritage rows thatched, new rows bronze)', 'AD'),
    ('Qayra freight yards', -71.8820, -13.5520, 12, 'trunk lines meet the valley line', 'I'),
    ('Larapa relay stadium', -71.9080, -13.5240, 30, 'chasqui relay stadium, city league', 'I'),
    ('Tipón water gardens', -71.7830, -13.5705, 0, 'Inca terraces and channels, farmed by their ayllu; protected', 'A'),
    ('Rumiqolqa gate', -71.6885, -13.6100, 12, 'Wari aqueduct rebuilt by the Inca as the gate of the valley', 'A'),
    ('Piquillaqta', -71.7085, -13.6155, 4, 'Wari walled city, protected', 'A'),
    ('Epidemic memorial wall', -71.9820, -13.5185, 6, 'long andesite wall hung with cream cords, one per province and epidemic', 'I'),
]
OUTSIDE = [
    ('Wanakawri', -71.9340, -13.5780, 3900, 'huaca hill of the founding myth on the southern rim; protected, unlit (elevation, not a building)', 'A'),
    ('Pachatusan', -71.8000, -13.4880, 4842, 'apu above the down-valley districts; untouched (elevation)', 'A'),
    ('Airship mast, Anta plain', -72.1450, -13.4720, 60, 'stone mast with bare bronze tip; airships never cross a snow peak', 'I'),
    ('Ausangate', -71.2290, -13.7880, 6384, 'great glacier apu on the south-east horizon (elevation)', 'A'),
    ('Salkantay', -72.5450, -13.3330, 6271, 'glacier apu on the north-west horizon (elevation)', 'A'),
]

# ---------------------------------------------------------------- transit
def st(*rows):
    return [dict(name=n, lon=x, lat=y) for n, x, y in rows]


VALLEY = st(('Karmenqa', -71.9868, -13.5122), ('Kayaukachi', -71.9895, -13.5297), ('Pumaqchupan', -71.9708, -13.5258),
            ('Huatanay', -71.9600, -13.5338), ('Wanchaq', -71.9495, -13.5335), ('Ttio', -71.9370, -13.5395),
            ('Kachipampa', -71.9230, -13.5425), ('Larapa', -71.9070, -13.5440), ('Sucsu', -71.8905, -13.5480),
            ('Qayra', -71.8740, -13.5525), ('Aucaylli', -71.8570, -13.5582), ('Saylla', -71.8400, -13.5640),
            ('Saylla Bridge', -71.8230, -13.5705), ('Tipón', -71.8050, -13.5785), ('Huasao', -71.7870, -13.5870),
            ('Kispikancha', -71.7660, -13.5950), ('Huacarpay', -71.7470, -13.6025), ('Rumiqolqa', -71.6935, -13.6085))
NAVY = st(('Wanchaq', -71.9495, -13.5335), ('Pumaqchupan', -71.9708, -13.5258), ('Karmenqa', -71.9868, -13.5122),
          ('Rim halt', -72.0230, -13.5005), ('Chinchaysuyu portal', -72.0420, -13.4985))
NAVY_PATH = [(-71.9495, -13.5335), (-71.9600, -13.5338), (-71.9708, -13.5258), (-71.9800, -13.5300), (-71.9895, -13.5297),
             (-71.9868, -13.5122), (-72.0000, -13.5085), (-72.0100, -13.5060), (-72.0180, -13.5030), (-72.0230, -13.5005),
             (-72.0320, -13.4995), (-72.0420, -13.4985)]
GREEN = st(('Wanchaq', -71.9495, -13.5335), ('Embassy quarter', -71.9545, -13.5205), ('Larapa North', -71.9050, -13.5200),
           ('Antisuyu portal', -71.8880, -13.5180))
RED = st(('Wanchaq', -71.9495, -13.5335), ('Qayra', -71.8740, -13.5525), ('Saylla', -71.8400, -13.5640),
         ('Tipón', -71.8050, -13.5785), ('Huacarpay', -71.7470, -13.6025), ('Rumiqolqa', -71.6935, -13.6085))
OCHRE = st(('Wanchaq', -71.9495, -13.5335), ('Chakillchaka', -71.9800, -13.5390), ('Huancaro', -71.9890, -13.5480),
           ('Ch\'oqo', -71.9930, -13.5600), ('Kuntisuyu portal', -72.0000, -13.5700))

TRAMS = [
    ('T1', 'Valley avenue tram', '#b5523b', st(('Rimaqpampa', -71.9712, -13.5212), ('Pumaqchupan', -71.9708, -13.5258),
                                               ('Wanchaq', -71.9495, -13.5335), ('Ttio', -71.9370, -13.5395), ('Kachipampa', -71.9230, -13.5425),
                                               ('Larapa', -71.9070, -13.5440), ('Sucsu', -71.8905, -13.5480), ('Qayra', -71.8740, -13.5525),
                                               ('Aucaylli', -71.8570, -13.5582), ('Saylla', -71.8400, -13.5640))),
    ('T2', 'North bank tram', '#8c3a2b', st(('Toqokachi foot', -71.9640, -13.5160), ('Embassy quarter', -71.9545, -13.5205),
                                            ('Wanchaq North', -71.9450, -13.5250), ('Kachipampa North', -71.9280, -13.5280),
                                            ('Larapa stadium', -71.9080, -13.5260), ('Larapa East', -71.8900, -13.5330))),
    ('T3', 'Huancaro spur', '#c4703a', st(('Pumaqchupan', -71.9708, -13.5258), ('Chakillchaka', -71.9800, -13.5390),
                                          ('Huancaro', -71.9890, -13.5480), ('Huancaro Head', -71.9990, -13.5560))),
    ('T4', 'Ch\'oqo spur', '#a45a2f', st(('Wanchaq', -71.9495, -13.5335), ('Defence House gate', -71.9580, -13.5430),
                                        ('Ch\'oqo', -71.9750, -13.5560), ('Ch\'oqo Upper', -71.9850, -13.5660))),
    ('T5', 'South bank tram', '#7d4a2a', st(('Ttio', -71.9370, -13.5395), ('Kachipampa South', -71.9250, -13.5500),
                                           ('Qayra West', -71.9050, -13.5560), ('Great Quipu gate', -71.8960, -13.5600),
                                           ('Qayra yards', -71.8820, -13.5560))),
    ('T6', 'Down-valley tram', '#9a4d35', st(('Saylla', -71.8400, -13.5640), ('Saylla Bridge', -71.8230, -13.5705),
                                            ('Tipón', -71.8050, -13.5785), ('Huasao', -71.7870, -13.5870), ('Kispikancha', -71.7660, -13.5950),
                                            ('Huacarpay', -71.7470, -13.6025), ('Piquillaqta', -71.7120, -13.6130))),
]
CABLES = [  # one per carved terrace district; valley station first; top stations stay below 3,750 m
    ('C1', 'Karmenqa cable', '#6f86b5', st(('Karmenqa', -71.9868, -13.5122), ('Picchu terraces', -72.0040, -13.5155),
                                          ('North-west rim terraces', -72.0170, -13.5130), ('Rim terraces', -72.0300, -13.5120))),
    ('C2', 'Qolqampata cable', '#6f86b5', st(('Karmenqa', -71.9868, -13.5122), ('Qolqampata', -71.9880, -13.5095),
                                            ('Panaca terraces', -71.9980, -13.5010), ('Sapantiana terraces', -72.0080, -13.4965))),
    ('C3', 'Toqokachi cable', '#7fae7a', st(('Wanchaq', -71.9495, -13.5335), ('Embassy quarter', -71.9545, -13.5205),
                                           ('Toqokachi', -71.9640, -13.5135), ('Yachaywasi terraces', -71.9560, -13.5108),
                                           ('Upper Toqokachi', -71.9440, -13.5110))),
    ('C4', 'Larapa cable', '#7fae7a', st(('Larapa', -71.9070, -13.5440), ('Larapa stadium', -71.9080, -13.5260),
                                        ('North-bank terraces', -71.9050, -13.5150), ('Larapa East terraces', -71.8920, -13.5215))),
    ('C5', 'Kachipampa cable', '#d77b6b', st(('Kachipampa', -71.9230, -13.5425), ('Kachipampa North', -71.9280, -13.5280),
                                            ('Kachipampa terraces', -71.9300, -13.5135), ('Q\'enqo foot', -71.9400, -13.5110))),
    ('C6', 'Kayaukachi cable', '#e0b45a', st(('Kayaukachi', -71.9925, -13.5315), ('Kayaukachi slope', -72.0020, -13.5280),
                                            ('South-west terraces', -72.0120, -13.5300), ('Arcopata rim terraces', -72.0230, -13.5220))),
    ('C7', 'Ch\'oqo cable', '#e0b45a', st(('Huancaro', -71.9890, -13.5480), ('Ch\'oqo', -71.9930, -13.5600),
                                         ('Ch\'oqo terraces', -71.9840, -13.5700), ('Wanakawri foot', -71.9700, -13.5640))),
    ('C8', 'Qayra cable', '#d77b6b', st(('Qayra', -71.8740, -13.5525), ('Qollqa terraces', -71.8790, -13.5615),
                                       ('Great Quipu terraces', -71.8960, -13.5630), ('Qayra rim terraces', -71.9120, -13.5610))),
    ('C9', 'Tipón cable', '#d77b6b', st(('Saylla', -71.8400, -13.5640), ('Saylla terraces', -71.8380, -13.5560),
                                       ('Tipón east terraces', -71.8180, -13.5600), ('Huasao terraces', -71.8000, -13.5695))),
]
FREIGHT = ('F1', 'Qollqa freight ropeway', '#7a2638', st(('Qayra yards', -71.8820, -13.5520), ('Qollqa terraces', -71.8790, -13.5615)))


def lm(n, x, y, h, k, t, outside=False):
    d = dict(name=n, lon=x, lat=y, height_m=h, kind=k, tag=t)
    if h > 1000:      # a mountain: height_m is for structures (3D view); its elevation goes in elevation_m
        d['height_m'] = 0
        d['elevation_m'] = h
    if outside or n in ('Q\'enqo huaca', 'Tipón water gardens', 'Piquillaqta', 'Saqsaywaman'):
        d['outside_plan'] = True
    d['elev_m'] = round(elev(x, y)) if h < 1000 else None
    return d


def lower_stops(lines, limit=3720.0):
    """Canon: stations stay below the 3,750 m terrace line. Move any stop above `limit` toward the line's valley station."""
    moved = []
    for line in lines:
        if not line['stations']:
            continue
        v = line['stations'][0]
        for st_ in line['stations'][1:]:
            if 'portal' in st_['name'].lower():
                continue
            e0 = elev(st_['lon'], st_['lat'])
            t = 0.0
            while elev(st_['lon'], st_['lat']) > limit and t < 0.95:
                t += 0.05
                st_['lon'] = round(st_['lon'] + (v['lon'] - st_['lon']) * 0.05, 5)
                st_['lat'] = round(st_['lat'] + (v['lat'] - st_['lat']) * 0.05, 5)
            if t:
                moved.append((line['id'], st_['name'], round(e0), round(elev(st_['lon'], st_['lat']))))
        for st_ in line['stations']:
            st_['elev_m'] = round(elev(st_['lon'], st_['lat']))
    return moved


# districts whose fact-board (statistical) area includes unbuilt terrace gardens above the building line (ruling 31 Oct,
# made explicit 1 Nov 2026: area_km2 = drawn_km2 + terrace_km2)
TERRACED = ('d1', 'd2', 'd5')


def build():
    tiles = tile()
    districts = []
    for d in ['d1', 'd2', 'd3', 'd4', 'd5', 'd6', 'd7', 'd8', 'd9', 'd10', 'd11', 'd12']:
        meta = DIST[d]
        districts.append(dict(id=d, name=meta['name'], suyu=meta['suyu'], ring=ring(tiles[d]), pop_k=meta['pop_k'],
                              area_km2=meta['area_km2'], drawn_km2=round(km2(tiles[d]), 1), height_m=meta['height_m'], storeys=meta['storeys'], use=meta['use'],
                              note=meta['note']))
        if d in TERRACED:   # statistical area = built footprint + unbuilt terrace gardens above the 3,750 m line
            districts[-1]['terrace_km2'] = round(meta['area_km2'] - districts[-1]['drawn_km2'], 1)
    lines = [
        dict(id='valley', name='Valley line', mode='rail', colour='#7a2638', overhead_wire=False,
             power='batteries and a flush ground contact strip; no masts, catenary or pantographs',
             note='The city spine, Karmenqa to Rumiqolqa on the valley floor (35 km, 18 stations; corrected from 32 km, ruling 31 Oct 2026); runs in cut-and-cover under the west edge of the puma core. Wine is the quipu colour for transit.',
             stations=VALLEY),
        dict(id='navy', name='Chinchaysuyu line (navy)', mode='rail', colour='#1f3a6b', overhead_wire=False, rack=True,
             rack_section=['Karmenqa', 'Chinchaysuyu portal'],
             power='batteries and a flush ground contact strip', path=[list(p) for p in NAVY_PATH],
             note='Trunk line to Rimaq and the north. Leaves Wanchaq beside the valley line; from the Karmenqa terminus it climbs on a toothed rack along a stone ledge beside the Qhapaq Ñan, stops at the mid-slope rim halt (stepped carriages) and enters a trapezoid portal below the pass.',
             stations=NAVY),
        dict(id='green', name='Antisuyu line (green)', mode='rail', colour='#2f6b3a', overhead_wire=False,
             power='batteries and a flush ground contact strip',
             note='Trunk line to the Willkamayu and the Antisuyu slope; tunnels under the north rim from Larapa North (never crossing a ridgeline on the surface).',
             stations=GREEN),
        dict(id='red', name='Qullasuyu line (red)', mode='rail', colour='#a3322a', overhead_wire=False,
             power='batteries and a flush ground contact strip',
             note='Trunk line to Chukiwitu and Lake Titicaca; express down the valley beside the royal road, out through the Rumiqolqa gate.',
             stations=RED),
        dict(id='ochre', name='Kuntisuyu line (ochre)', mode='rail', colour='#c08a1e', overhead_wire=False,
             power='batteries and a flush ground contact strip',
             note='Trunk line to Arikipa and the southern coast; up the Huancaro side valley and into a tunnel under the south-west rim.',
             stations=OCHRE),
    ]
    for tid, nm, col, sts in TRAMS:
        lines.append(dict(id=tid, name=nm, mode='tram', colour=col, overhead_wire=False,
                          power='stop-charged batteries from a bronze charging post; no overhead wire or pantograph',
                          note='Principal tram route on a sightline avenue, terracotta-red paved lane edged by a low andesite kerb; principal stops only.',
                          stations=sts))
    for cid, nm, col, sts in CABLES:
        lines.append(dict(id=cid, name=nm, mode='cable', colour=col, system='monocable detachable gondola; cabins hang below the sagging rope; sheave wheels in stations; pylons, never on a ridgeline',
                          note='Terrace-district gondola; ends at a terrace station below the 3,750 m line.', stations=sts))
    fid, fnm, fcol, fsts = FREIGHT
    lines.append(dict(id=fid, name=fnm, mode='cable', colour=fcol, freight=True,
                      note='Lifts staples from the Qayra yards to the qollqa terraces (150 of every 1,000 tonnes); not a passenger line.', stations=fsts))
    for _m in lower_stops(lines):
        print('moved below the line:', _m)
    plan = dict(
        city='Qosqo', world='inca', year=2035, centre=dict(lon=-71.9787, lat=-13.5167),
        datum='Haukaypata 3,399 m (canon 3,400 m)',
        notes='Coordinates on the real Huatanay valley (WGS84). District rings tile the built-up area (160 km2 canon) without overlaps; the protected apu slopes, Saqsaywaman park, Q\'enqo, the Tipón terraces and Huacarpay lake lie outside it. Building rule: nothing above the 3,750 m terrace line or on a ridgeline; the core keeps its 1532 heights; towers 6-20 storeys. Rings are drawn by the keeper on the valley floor and lower slopes without a terrain model: treat edges as +/- 200 m. Colonial place names (San Sebastián, San Jerónimo, Santiago, Belén, Santa Ana, San Blas) never existed here; Inca and ayllu names are used.',
        districts=districts,
        water=[dict(name='Huatanay channel', kind='river in a stepped stone channel', ring=buffer_ring(HUATANAY, 40)),
               dict(name='Saphy channel', kind='stone-lined stream (Inca)', ring=buffer_ring(SAPHY, 8)),
               dict(name='Tullumayu channel', kind='stone-lined stream (Inca)', ring=buffer_ring(TULLUMAYU, 8)),
               dict(name='Huacarpay lake', kind='reed lake, 3,030 m', ring=[list(p) for p in LAKE])],
        sacred_zone=dict(name='Qorikancha', ring=QORIKANCHA,
                         note='The one sacred zone: the temple precinct and its terraced maize garden, matte bronze with one thin gold band. Huacas, ancestor rooms, burial niches and the ushnu are not temples. The 41 ceque lines start here as bronze stud lines; nothing is built across them.'),
        landmarks=[lm(n, x, y, h, k, t) for n, x, y, h, k, t in LANDMARKS] +
                  [lm(n, x, y, h, k, t, True) for n, x, y, h, k, t in OUTSIDE],
        transit=dict(lines=lines,
                     note='Transit is part of the floor allotment (no fares; guests ride on the guest cord). Four trunk lines in the suyu colours meet at Wanchaq; the valley line (35 km, 18 stations) is the spine; 140 km of wireless trams of which the six principal routes are drawn; nine gondola lines (42 km); a freight ropeway to the qollqa. No overhead wires on any rail; no private cars.'),
        area_note='area_km2 is the district\'s statistical area, the figure on the fact board and in the atlas; drawn_km2 is the built footprint as drawn, clipped to terrain below the 3,750 m building line (Terrarium DEM, maps/cache/dem, z14). In the steep head of the valley the core (d1), Qolqampata (d2) and Kayaukachi-Chakillchaka (d5) count their unbuilt terrace gardens and parkland above the line as district land (terraces are allowed there, buildings are not): for those three area_km2 = drawn_km2 + terrace_km2 (1.5, 5.2 and 2.8 km2). Keeper rulings 31 Oct and 1 Nov 2026: populations and the statistical areas stand; the built footprint is about 150 km2, and with the 9.5 km2 of terrace gardens the districts make the canon 160 km2 of city land (the fact board\'s "built-up area" and "built-up city" are this statistical figure).',
        canon_checks=dict(total_pop_k=4000, built_km2=160, footprint_km2=150, max_station_elev_m=3750, max_height_m=75, district_height_caps={'d1': 8, 'd2': 18},
                          lines={'valley': dict(stations=18, length_km=35)}, mode_counts={'cable': 10}, cable_km=42),
    )
    return plan, tiles


if __name__ == '__main__':
    plan, tiles = build()
    tot = 0
    for d in plan['districts']:
        a = km2(Polygon(d['ring']))
        tot += a
        print(f"{d['id']:>4} {a:6.1f} km2 (canon {d['area_km2']})  {d['name']}")
    print('total', round(tot, 1), 'envelope', round(km2(ENV), 1))
    with open(ROOT + '/canon/inca/city_plan.json', 'w', encoding='utf-8') as f:
        json.dump(plan, f, ensure_ascii=False, indent=1)
