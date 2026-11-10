"""worldkit: the Four Suns map set, one kit for the four universes.

    python3 -I maps/src/worldkit.py inca                 # all six maps
    python3 -I maps/src/worldkit.py inca world region     # some of them

Reads canon/<f>/world_states.json and canon/<f>/city_plan.json (docs/16-world-gazetteer-spec.md) and writes
3840x2160 JPEGs (q92) to renders/current/<f>/: map_world, map_region, map_trade, map_politics, map_city, map_transit.
Per-world choices (projection centre, insets, region frame, provisional subdivisions, ocean names) live in CFG below;
everything else comes from the gazetteer. Labels are placed by wklabel.Placer, which refuses overlaps; whatever it
cannot place is printed at the end of each map (QC)."""
import json, math, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import shapely
from shapely.geometry import Polygon, MultiPolygon, Point, LineString, box
from shapely.ops import unary_union
from matplotlib.patches import Rectangle, Circle, FancyBboxPatch, PathPatch, RegularPolygon
from matplotlib.path import Path
import matplotlib.patheffects as pe
import wkgeo as G
from wklabel import (W, H, PT, Style, Placer, Label, new_canvas, save, fill, lines, polyline, text, geom_path,
                     SANS, SANS_C, SERIF, MONO, draw_path_text, splits)

OUT_DIR = lambda f: os.path.join(G.ROOT, 'renders', 'current', f)

# ------------------------------------------------------------------ house style (shared by the four worlds)
PAPER = '#f3f0e8'
OCEAN = '#d7e3ea'
OCEAN_DEEP = '#c3d4df'
GRAT = '#c4d3dc'
COAST = '#7f98a8'
BORDER = '#ffffff'
INK = '#2e2c28'
INK2 = '#5d5a53'
INK3 = '#8b877e'
WATER_INK = '#557489'
CHINA = '#c8452c'           # decided 24 Oct: China vermilion on every map
PALETTE = ['#efe0c4', '#d9e5c9', '#efd7ce', '#dcd9ea', '#cfe5df', '#ece6bd', '#e3d6e6']
STATELESS = '#eef0ef'
REL_COL = {'self': None, 'ally': '#3f7d4e', 'partner': '#8fbf86', 'neutral': '#dcd8cf', 'rival': '#e0904f',
           'hostile': '#b8322a'}
REL_LABEL = {'ally': 'Ally (treaty cord)', 'partner': 'Partner', 'neutral': 'Neutral', 'rival': 'Rival',
             'hostile': 'Hostile'}

S_TITLE = Style(family=SERIF, weight=700, px=84, color=INK, track=0.0, halo_w=0)
S_KICKER = Style(weight=700, px=31, color='#9a7420', caps=True, track=0.14, halo_w=0)
S_DEK = Style(family=SERIF, weight=400, px=34, color=INK2, halo_w=0)
S_FOOT = Style(family=MONO, weight=400, px=23, color=INK3, halo_w=0, floor=22)
S_KEYH = Style(weight=800, px=29, color=INK, caps=True, track=0.12, halo_w=0)
S_KEY = Style(weight=500, px=31, color=INK, halo_w=0)
S_KEYS = Style(weight=400, px=29, color=INK2, halo_w=0)
S_STATE = Style(weight=700, px=36, min_px=30, color='#3d3a34', caps=True, track=0.10, halo='#ffffff', halo_w=0)
S_GREAT = Style(weight=800, px=50, min_px=32, color='#2c2a26', caps=True, track=0.12, halo_w=0)
S_STATELESS = Style(weight=500, style='italic', px=32, min_px=29, color='#6f6c66', caps=False, track=0.02, halo_w=0)
S_CAP = Style(weight=500, px=30, color='#2f2d29', halo='#ffffff', halo_w=4.0)
S_CITY = Style(weight=400, px=29, color='#3a3833', halo='#ffffff', halo_w=4.0)
S_OCEAN = Style(family=SERIF, style='italic', weight=400, px=46, color=WATER_INK, track=0.18, caps=True, halo_w=0)
S_SEA = Style(family=SERIF, style='italic', weight=400, px=32, color=WATER_INK, track=0.04, halo_w=0)
S_INSET_T = Style(weight=800, px=29, color=INK, caps=True, track=0.12, halo_w=0)
S_NUM = Style(family=MONO, weight=500, px=24, color=INK2, halo_w=0, floor=22)

SEAS = [('Caribbean Sea', -75, 14.5), ('Gulf of Mexico', -90.5, 25.0), ('Coral Sea', 156, -17),
        ('South China Sea', 114.0, 13.0, None, 55), ('Arabian Sea', 63, 13), ('Bay of Bengal', 88.5, 13.5),
        ('Mediterranean Sea', 18, 34.2), ('Tasman Sea', 161, -38), ('Philippine Sea', 134, 15),
        ('Sea of Japan', 134.5, 40.5, None, 40), ('Hudson Bay', -86, 59.0), ('Gulf of Guinea', 2, 0.5),
        ('Black Sea', 34, 43.3), ('Caspian Sea', 50.8, 42.0, None, -75), ('Red Sea', 38.4, 20.0, None, -62),
        ('Persian Gulf', 51.0, 27.2, None, -32), ('Bering Sea', -178, 57.5), ('Labrador Sea', -54, 58),
        ('North Sea', 3.5, 56), ('Baltic Sea', 19.5, 57.5), ('Gulf of Alaska', -145, 55), ('Sargasso Sea', -60, 28)]


def default_oceans(lon0, pacific_alt=None):
    """ocean names placed for a given central meridian"""
    def ok(lon):
        rel = (lon - lon0 + 180) % 360 - 180
        return abs(rel) < 170
    cands = [('Pacific Ocean', -150, 8, pacific_alt), ('Pacific Ocean', 168, 28, None), ('Pacific Ocean', -125, -30, None),
             ('Atlantic Ocean', -35, 25, None), ('Atlantic Ocean', -18, -30, None), ('Indian Ocean', 78, -24, None),
             ('Arctic Ocean', lon0 + 0.1, 81, None), ('Southern Ocean', lon0 + 0.1, -56, None)]
    return [c for c in cands if ok(c[1])]


# ------------------------------------------------------------------ per-world configuration
CFG = {
    'inca': dict(
        universe='Tawantinsuyu universe', focus='tawantinsuyu',
        focus_fill='#c9a23a', focus_edge='#7c5f14', focus_ink='#3d2d06',
        world=dict(lon0=150.0, lat=(-58.5, 84.0)),
        focus_label_side='west', focus_label_gap=46,
        oceans=[('Pacific Ocean', -150, 8, 'Mama Qocha'), ('Pacific Ocean', 168, 30, None),
                ('Atlantic Ocean', -32, 22, None), ('Atlantic Ocean', -18, -33, None), ('Indian Ocean', 78, -24, None),
                ('Arctic Ocean', 150, 81, None), ('Southern Ocean', 150, -56, None)],
        seas=[('Caribbean Sea', -75, 14.5), ('Gulf of Mexico', -90.5, 25.0), ('Coral Sea', 156, -17),
              ('South China Sea', 114.0, 13.0, None, 55), ('Arabian Sea', 63, 13), ('Bay of Bengal', 88.5, 13.5),
              ('Mediterranean Sea', 18, 34.2), ('Tasman Sea', 161, -38), ('Philippine Sea', 134, 15),
              ('Sea of Japan', 134.5, 40.5, None, 40), ('Hudson Bay', -86, 59.0), ('Gulf of Guinea', 2, 0.5),
              ('Black Sea', 34, 43.3), ('Caspian Sea', 50.8, 42.0, None, -75), ('Red Sea', 38.4, 20.0, None, -62),
              ('Persian Gulf', 51.0, 27.2, None, -32),
              ('Bering Sea', -178, 57.5), ('Labrador Sea', -54, 58), ('North Sea', 3.5, 56), ('Baltic Sea', 19.5, 57.5)],
        insets=[
            dict(id='europe', title='Europe and the Mediterranean', ll=(-11.0, 34.8, 50.5, 60.2), proj=('laea', 19, 48),
                 frame=(30, 34, 1170, 800), label_scale=0.9),
            dict(id='caribbean', title='The isthmus and the Antilles', ll=(-93.5, 7.0, -59.0, 23.8),
                 proj=('laea', -76, 15), frame=(2800, 34, 1010, 510)),
        ],
        world_key_x=1250, world_key_w=720,
        short={'east_african_federation': 'East African Fed.', 'west_african_federation': 'West African Fed.',
               'equatorial_federation': 'Equatorial Fed.', 'melanesian_federation': 'Melanesian Fed.',
               'micronesian_federation': 'Micronesian Fed.', 'caucasus_federation': 'Transcaucasia',
               'antillean_confederation': 'Antillean Conf.', 'west_indies': 'West Indies Fed.',
               'northern_nations': 'Nations of the North', 'galapagos_reserve': 'Galápagos Reserve',
               'spratly_reserve': 'Spratly Reserve', 'ottoman_commonwealth': 'Ottoman Commonw.',
               'united_netherlands': 'United Netherl.', 'cape_verde_guinea': 'Cape Verde & Guinea',
               'czechoslovakia': 'Czecho-\nslovakia', 'south_slav_union': 'South Slav\nUnion'},
        world_note=('One change: in November 1532 Atahualpa does not walk into the plaza at Cajamarca. Andean silver '
                    'still reaches China, but by weight and on Inca terms; Spain is the poorer power of Europe from '
                    'the 1550s, so the Low Countries, Catalonia and Portugal stay free, the Ottoman sea frontier holds, '
                    'and the Pacific becomes the Compact\'s sea.'),
        region=dict(ll=(-92.0, -56.5, -34.0, 13.0), proj=('laea', -64, -22), title='South America in 2035',
                    dek='Tawantinsuyu holds the Andes from the Angasmayo to the Maule; treaty nations hold the '
                        'lowlands and the south.',
                    heart=dict(ll=(-79.6, -20.6, -64.6, -10.6), frame=(2760, 1100, 1040, 920),
                               title='The heartland: Qosqo, Titicaca and Putuqsi',
                               places=[('Lake Titicaca', -69.35, -15.75), ('Ausangate', -71.23, -13.95),
                                       ('Salar de Uyuni', -67.5, -20.25), ('Altiplano', -68.2, -18.3)]),
                    river_names=['Amazonas', 'Paraná', 'Madeira', 'Orinoco', 'Ucayali', 'Marañón', 'Paraguay',
                                 'São Francisco', 'Negro', 'Purus', 'Juruá', 'Magdalena', 'Tocantins', 'Xingu'],
                    oceans=[('Pacific Ocean', -86, -24, 'Mama Qocha'), ('Atlantic Ocean', -36, -32, None)],
                    seas=[('Caribbean Sea', -73.5, 13.5)],
                    subdiv_key='The four suyu (quarters), tinted in their quarter colours',
                    subdiv_line='Suyu boundary', key_note=''),
        capital_pop_m=4.0,
        city_terrace_m=3750,
        city_dek='Four million people on the Huatanay valley floor, from the Karmenqa rim to the Rumiqolqa gate. '
                 'The puma core keeps its 1532 heights; nothing is built above the 3,750 m terrace line.',
        transit_dek='No fares and no private cars: rail, wireless trams and gondolas are part of the floor '
                    'allotment. Four trunk lines in the suyu colours meet the valley line at Wanchaq.',
        schematic_title='Rail network, schematic',
        city_core=dict(ll=(-71.9905, -13.5285, -71.9625, -13.5055), size=(1020, 880),
                       title='The puma core and Saqsaywaman'),
        bloc_colours={'pacific_compact': '#e9cf86', 'atlantic_concert': '#b8cbe0', 'canton_circle': '#f0b9a6',
                      'monsoon_concord': '#bfdcc5'},
        china_id='china',
        overland_routes=['maule_road', 'chiquitania_line', 'northern_rail', 'amazon_river'],
        region_sea_routes=['silver_route', 'acapulco_route', 'te_ara_moana'],
        # Provisional cartographic split of the four suyu (the gazetteer has no suyu units yet): adm1 units plus
        # sectors of Cusco department radiating from Qosqo. World expert to confirm or replace.
        subdivisions={'tawantinsuyu': [
            dict(name='Chinchaysuyu', colour='#1f3a6b',
                 adm1=['ECU-1335', 'ECU-1409', 'ECU-1411', 'ECU-1285', 'ECU-1269', 'ECU-1268', 'ECU-1267', 'ECU-1280',
                       'ECU-5507', 'ECU-1282', 'ECU-1266', 'ECU-1278', 'ECU-1289', 'ECU-1290', 'ECU-1284', 'ECU-1277',
                       'ECU-1410', 'ECU-1279', 'ECU-1281', 'ECU-1287', 'ECU-5508', 'COL-1406', 'PER-568', 'PER-567',
                       'PER-566', 'PER-578', 'PER-584', 'PER-580', 'PER-582', 'PER-577', 'PER-579', 'PER-581', 'PER-590',
                       'PER-591', 'PER-587', 'PER-3505', 'PER-588', 'PER-589', 'PER-586', 'PER-569'],
                 sector=dict(unit='PER-571', centre=[-71.9787, -13.5167], b0=250, b1=330)),
            dict(name='Antisuyu', colour='#2f6b3a', adm1=[],
                 sector=dict(unit='PER-571', centre=[-71.9787, -13.5167], b0=330, b1=460)),
            dict(name='Qullasuyu', colour='#a3322a',
                 adm1=['PER-573', 'BOL-1936', 'BOL-1937', 'BOL-1939', 'BOL-1291', 'BOL-1292', 'BOL-1941',
                       'CHL-2694', 'CHL-2693', 'CHL-2695', 'CHL-2696', 'CHL-2697', 'CHL-2698', 'CHL-2699', 'CHL-2705',
                       'CHL-2703', 'ARG-1301', 'ARG-1303', 'ARG-1305', 'ARG-1300', 'ARG-1302', 'ARG-1273', 'ARG-1275'],
                 sector=dict(unit='PER-571', centre=[-71.9787, -13.5167], b0=100, b1=185)),
            dict(name='Kuntisuyu', colour='#c08a1e', adm1=['PER-570', 'PER-574', 'PER-575'],
                 sector=dict(unit='PER-571', centre=[-71.9787, -13.5167], b0=185, b1=250)),
        ]},
        landmark_key='Landmark · huaca or protected site · peak',
        trade_note='Partner shares of Tawantinsuyu trade, per cent (factbook). The state is moneyless: trade clears by weight on the Compact ledger.',
        cord_label='Treaty cord (renewed by knot)',
    ),
    'mexica': dict(
        universe='Cemanahuac universe', focus_fill='#3f8f6f', focus_edge='#22543f', focus_ink='#1d4433',
        china_id='china',
        world=dict(lon0=150.0, lat=(-58.5, 84.0)), focus_label_side=None, focus_label_gap=40,
        oceans=default_oceans(150.0), seas=SEAS,
        insets=[
            dict(id='europe', title='Europe and the Mediterranean', ll=(-11.0, 34.8, 50.5, 60.2), proj=('laea', 19, 48),
                 frame=(30, 34, 1170, 800), label_scale=0.9),
            dict(id='meso', title='Mesoamerica and the Antilles', ll=(-106.0, 7.0, -59.0, 24.5),
                 proj=('laea', -84, 16), frame=(2800, 34, 1010, 510), label_scale=0.9),
        ],
        world_key_x=1250, world_key_w=720,
        world_note=('One change: on 7 July 1520 Cortés dies at Otumba and the smallpox burns out on the coast. '
                    'No New Spain: the silver of the Americas still flows, but westward and by weight, from '
                    'Zacatecco to China; Spain keeps only the islands and Panama and leaves by about 1640.'),
        short={'excan_tlatoloyan': 'Mexica Federation'},
        region=dict(ll=(-121.0, 12.0, -84.0, 37.5), proj=('laea', -102, 25), title='Cemanahuac in 2035',
                    dek='The Mexica Federation from the Gulf to the Pacific shore, among the nations of the north '
                        'and the kingdoms of the south.',
                    heart=dict(ll=(-104.5, 16.0, -94.0, 22.6), frame=(2760, 1100, 1040, 920),
                               title='The heartland: the Valley and the four directions',
                               places=[('Lake Texcoco', -99.0, 19.5)]),
                    title_panel=True,
                    # in-world names only (10 Nov 2026): no post-1520 Spanish river names where Spain never ruled;
                    # rivers with no attested Indigenous name stay unlabelled (Rio Bravo, Colorado, Pecos, Fuerte,
                    # Conchos, Nazas, Lerma, Grijalva: listed for a Nahua adviser in reviews/mexica_place_names_r1.md)
                    river_names=['Balsas', 'Usumacinta', 'Gila', 'Yaqui', 'Pánuco', 'Papaloapan'],
                    river_display={'Balsas': 'Mezcala', 'Yaqui': 'Hiak Vatwe', 'Pánuco': 'Panuco'},
                    oceans=[('Pacific Ocean', -112, 17, None), ('Gulf of Mexico', -91.5, 25.5, None)],
                    seas=[('Caribbean Sea', -84.5, 15.5), ('Western Gulf', -110.5, 26.5, None, -55)],
                    key_note=''),
        overland_routes=['northern_rail', 'tehuantepec_bridge'],
        region_sea_routes=['silver_route', 'two_suns_route', 'hawaii_lane', 'gulf_route', 'atlantic_lane', 'maya_coast'],
        blocs=[('concord', '#b9dccb'), ('atlantic_bloc', '#b8cbe0'), ('european_concert', '#cdd8e8'),
               ('straits_council', '#f0c8b6'), ('delhi_council', '#d7e6c0'), ('arabian_sea_league', '#ecdcb4'),
               ('southeastern_council', '#d9d2e8')],
        trade_note='Partner shares of the Federation\'s trade, per cent. Silver moves by weight on the Silver Route.',
        city_dek='Thirty million people around the lake: the island city of 1519 at the centre, the four causeways, '
                 'the dike and the chinampa shore, between the volcanoes and the water forest.',
        transit_dek='Four rail lines, the Tetzcoco causeway maglev, causeway trams, the water routes and the Ehecatl '
                    'cable line.',
        city_core=dict(size=(1020, 880), title='The island core and the Templo Mayor'),
        transit_core_late=['Great Temple quay'],
    ),
    'maya': dict(
        universe='Maya League universe', focus_fill='#3f7fae', focus_edge='#22506f', focus_ink='#1d3f58',
        china_id='china',
        world=dict(lon0=-25.0, lat=(-58.5, 84.0)), focus_label_side=None,
        oceans=default_oceans(-25.0), seas=SEAS,
        insets=[
            dict(id='europe', title='Europe and the Mediterranean', ll=(-11.0, 34.8, 50.5, 60.2), proj=('laea', 19, 48),
                 frame=(2640, 34, 1170, 800), label_scale=0.9),
            dict(id='meso', title='The League, the isthmus and the Antilles', ll=(-100.0, 7.0, -59.0, 24.5),
                 proj=('laea', -80, 16), frame=(30, 34, 1010, 510), label_scale=0.9),
        ],
        world_key_x=1080, world_key_w=720,
        world_note=('One change: in 1546 the Xiu and the Pech change side and the eastern revolt holds; Spain falls '
                    'back to Campeche, then Tabasco, and the lords seat the multepal at Ichkaansiho\'. Silver still '
                    'flows, but past a hostile shore and a free port of interlopers at Kusamil.'),
        short={},
        region=dict(ll=(-99.0, 8.5, -72.0, 27.0), proj=('laea', -86, 18), title='The League and its seas in 2035',
                    dek='Ten member kingdoms from the Grijalva to Kusamil, between the Gulf, the Caribbean and the '
                        'isthmus.',
                    heart=dict(ll=(-93.4, 13.6, -86.4, 21.9), frame=(2760, 1100, 1040, 920),
                               title='The League: its ten kingdoms', places=[]),
                    subdiv_key='The ten member kingdoms of the League', subdiv_line='Kingdom boundary', title_panel=True,
                    river_names=['Usumacinta', 'Grijalva', 'Motagua', 'Hondo', 'Belize', 'Coco', 'Patuca',
                                 'Ulúa', 'San Juan', 'Papaloapan', 'Coatzacoalcos', 'Lempa'],
                    oceans=[('Pacific Ocean', -94, 11, None), ('Caribbean Sea', -78.5, 15, None)],
                    seas=[('Gulf of Mexico', -91, 24.5)],
                    key_note=''),
        overland_routes=['grijalva_overland', 'isthmian_coach_road'],
        region_sea_routes=['atlantic_route', 'pacific_route', 'grain_route', 'gulf_coaster', 'brazil_route',
                           'caribbean_route', 'st_lawrence_route'],
        blocs=[('treaty_of_kusamil', '#bfe0e6'), ('atlantic_pact', '#b8cbe0'), ('atlantic_europe', '#d4deea'),
               ('southern_compact', '#d7e6c0'), ('asean', '#f0c8b6'), ('african_union', '#ece2c4')],
        trade_note='Partner shares of League trade, per cent.',
        city_dek='Six million people in a garden city on the limestone plain: tower clusters among forest corridors '
                 'and cenote parks, round the T\'Hó platform. 2035 is a drought year.',
        transit_dek='Seven sacbe metro lines on white viaducts twelve metres up, and the regional trains that share '
                    'their decks.',
        city_core=dict(size=(1020, 880), title="The T'Hó platform and the core"),
    ),
    'haudenosaunee': dict(
        universe='Longhouse Confederacy universe', focus_fill='#2f6b4f', focus_edge='#1d4533', focus_ink='#173a2a',
        china_id='southern_sea_republic',
        world=dict(lon0=-25.0, lat=(-58.5, 84.0)), focus_label_side=None,
        oceans=default_oceans(-25.0), seas=SEAS,
        insets=[
            dict(id='europe', title='Europe and the Mediterranean', ll=(-11.0, 34.8, 50.5, 60.2), proj=('laea', 19, 48),
                 frame=(2640, 34, 1170, 800), label_scale=0.9),
            dict(id='lakes', title='The Great Lakes and the northeast', ll=(-93.0, 36.0, -60.0, 50.5),
                 proj=('laea', -77, 43), frame=(30, 34, 1010, 510), label_scale=0.9),
        ],
        world_key_x=1080, world_key_w=720,
        world_note=('One change: the epidemics of the 1600s never come and the colonies stay coastal. No Beaver '
                    'Wars, no continental United States, no Raj and no Opium Wars: three poles and no superpower, '
                    'and the Confederacy holds the doors.'),
        short={},
        region=dict(ll=(-96.0, 35.0, -57.0, 52.5), proj=('laea', -77, 43), title='The Longhouse and its neighbours',
                    dek='The Confederacy holds the doors between the Atlantic coast, the Great Lakes and the St '
                        'Lawrence.',
                    heart=dict(ll=(-80.6, 41.4, -72.6, 45.7), frame=(2760, 1100, 1040, 920),
                               title='The Longhouse: the Mohawk to the Niagara', places=[]),
                    title_panel=True,
                    river_names=['St. Lawrence', 'Hudson', 'Ohio', 'Susquehanna', 'Mohawk', 'Delaware', 'Ottawa',
                                 'Allegheny', 'Connecticut', 'Mississippi', 'Niagara'],
                    oceans=[('Atlantic Ocean', -64, 38, None)], seas=[('Gulf of St Lawrence', -62.5, 48.2)],
                    key_note='',
                    # Tkaronto is its own entity in the gazetteer (shared treaty port, held with the Wendat and the
                    # Anishinaabe) but is counted in the Confederacy's ten million and is its second city (factbook)
                    chart_title='Cities of the Haudenosaunee Confederacy, 2035',
                    chart_extra=[dict(state='tkaronto', label='Tkaronto (shared treaty port)', shared=True)],
                    chart_notes=['Hatched: held jointly with the Wendat and the Anishinaabe.'],
                    chart_label_w=370, big_city_m=2.0, index_states=['susquehannock']),
        overland_routes=['eastern_door_rail', 'niagara_power'],
        region_sea_routes=['lakes_route', 'oswego_laker', 'atlantic_route', 'mississippi_route', 'hudson_bay_route'],
        blocs=[('atlantic_concord', '#b8cbe0'), ('indian_ocean_league', '#d7e6c0'),
               ('southern_sea_partners', '#f0c8b6'), ('pacific_rim', '#ece2c4')],
        trade_note='Partner shares of Confederacy trade, per cent.',
        city_dek='A linear city of 1.6 million on the shore of a small Onondaga Lake: longhouse blocks three to five '
                 'storeys high, about 32 km end to end.',
        transit_dek='The corridor line, two trams and the lake ferries.',
        city_core=dict(size=(1020, 880), title='The Council ground and the lake end'),
    ),
}


# ------------------------------------------------------------------ world model
class World:
    def __init__(self, f):
        self.f = f
        self.cfg = CFG[f]
        self.W, self.C = G.load_world(f)
        has_data_subs = any(s.get('subdivisions') for s in self.W['states']) or \
            any(s.get('kind') == 'member kingdom' for s in self.W['states'])
        extra = {}
        if not has_data_subs:
            for sid, divs in self.cfg.get('subdivisions', {}).items():
                extra[sid] = [dict(name=d['name'], colour=d.get('colour'), adm1=d.get('adm1', []),
                                   ring=_sector_ring(d['sector']) if d.get('sector') else d.get('ring'))
                              for d in divs]
        R = G.state_geoms(f, extra)
        A1 = G.load_admin1()
        if not has_data_subs:     # provisional sectors apply only inside their unit
            for sid, divs in self.cfg.get('subdivisions', {}).items():
                for d, out in zip(divs, R['subdivisions'].get(sid, [])):
                    if d.get('sector'):
                        unit = A1[d['sector']['unit']][2]
                        base = unary_union([A1[c][2] for c in d.get('adm1', [])]) if d.get('adm1') else Polygon()
                        sec = Polygon(_sector_ring(d['sector'])).intersection(unit)
                        out['geom'] = G._mp(unary_union([base, sec]).intersection(R['states'][sid]).buffer(0))
        self.geoms = {k: _clean(v) for k, v in R['states'].items()}
        self.subdiv = R['subdivisions']
        self.provisional_subdiv = not has_data_subs
        self.states = {s['id']: s for s in self.W['states'] if s.get('kind') != 'member kingdom'}
        self.kingdoms = {s['id']: s for s in self.W['states'] if s.get('kind') == 'member kingdom'}
        self.order = [s['id'] for s in self.W['states'] if s.get('kind') != 'member kingdom']
        self.focus = [s['id'] for s in self.W['states'] if s['kind'] == 'focus'][0]
        self.adj = G.adjacency(self.geoms)
        self.colour = self._colour()
        ROUTE_STATES.clear(); ROUTE_STATES.update(self.states)

    def _colour(self):
        col = {}
        for sid, s in self.states.items():
            if sid == self.focus:
                col[sid] = self.cfg['focus_fill']
            elif sid == self.cfg.get('china_id', 'china'):
                col[sid] = CHINA
            elif s['kind'] == 'stateless region':
                col[sid] = STATELESS
        # DSatur greedy colouring for the rest
        todo = [k for k in self.order if k not in col and not self.geoms[k].is_empty]
        pal = PALETTE
        while todo:
            def sat(k):
                return (len({col[n] for n in self.adj.get(k, ()) if n in col}), len(self.adj.get(k, ())),
                        self.geoms[k].area)
            k = max(todo, key=sat)
            used = {col[n] for n in self.adj.get(k, ()) if n in col}
            # also avoid colours of near neighbours across narrow seas (within 1.5 deg)
            for c in pal:
                if c not in used:
                    col[k] = c; break
            else:
                col[k] = pal[0]
            todo.remove(k)
        return col

    def name(self, sid):
        return self.states[sid]['name']

    def cities(self, sid):
        s = self.states[sid]
        out = []
        if s.get('capital'):
            c = s['capital']
            out.append(dict(name=c['name'], lon=c['lon'], lat=c['lat'], cap=True, sid=sid,
                            pop=c.get('pop_m') or 0, state_pop=s.get('population_m', 0)))
        for c in s.get('other_cities', []):
            out.append(dict(name=c['name'], lon=c['lon'], lat=c['lat'], cap=False, sid=sid, pop=c.get('pop_m') or 0))
        return out


def _clean(g, min_area=1e-5):
    ps = [p for p in getattr(g, 'geoms', [g]) if p.area > min_area]
    return MultiPolygon(ps) if ps else MultiPolygon()


def _sector_ring(sec, r=9.0, n=48):
    cx, cy = sec['centre']
    b0, b1 = sec['b0'], sec['b1']
    pts = [(cx, cy)]
    for b in np.linspace(b0, b1, n):
        t = math.radians(b)
        pts.append((cx + r * math.sin(t), cy + r * math.cos(t)))
    pts.append((cx, cy))
    return pts


# ------------------------------------------------------------------ shared drawing blocks
def make_view(spec, frame, ll=None, bounds=None, scale=None):
    kind = spec[0]
    if kind == 'ee':
        proj = G.EqualEarth(spec[1])
    elif kind == 'laea':
        proj = G.LAEA(spec[1], spec[2])
    elif kind == 'tm':
        proj = G.LocalTM(spec[1], spec[2])
    else:
        raise ValueError(kind)
    if bounds is None:
        lo0, la0, lo1, la1 = ll
        lon = np.concatenate([np.linspace(lo0, lo1, 60), np.full(60, lo1), np.linspace(lo1, lo0, 60), np.full(60, lo0)])
        lat = np.concatenate([np.full(60, la0), np.linspace(la0, la1, 60), np.full(60, la1), np.linspace(la1, la0, 60)])
        X, Y = proj.fwd(lon, lat)
        if kind == 'ee':
            X, Y = proj.fwd_rel(np.clip(proj.rel(lon), -180, 180), lat)
        bounds = (X.min(), Y.min(), X.max(), Y.max())
    v = G.View(proj, frame, bounds, scale)
    if kind in ('laea', 'tm') and ll is not None:
        v.clip_ll = _ll_clip(ll)
    return v


def _ll_clip(ll, k=0.9):
    lo0, la0, lo1, la1 = ll
    dx, dy = (lo1 - lo0) * k + 8, (la1 - la0) * k + 8
    return box(max(-180, lo0 - dx), max(-90, la0 - dy), min(180, lo1 + dx), min(90, la1 + dy))


def clip_rect(ax, frame):
    x0, y0, w, h = frame
    r = Rectangle((x0, y0), w, h, transform=ax.transData, fc='none', ec='none')
    ax.add_patch(r)
    return r


def draw_relief(ax, view, z, exag, alpha_dark=0.45, alpha_light=0.25, step=2, clipper=None, ocean=True,
                land_mask_geom=None, frame=None, zorder=1.5, sea_level=0.0):
    """hillshade over land (+ optional depth tint over the sea) as two RGBA overlays."""
    el, ok, ext = G.dem_grid(view, z, step=step, frame=frame)
    km = view.km_per_px()
    hs = G.hillshade(np.where(el > sea_level, el, sea_level), km * 1000 * step, exag=exag)
    flat = math.sin(math.radians(45))
    dark = np.clip((flat - hs) / flat, 0, 1) ** 0.9
    light = np.clip((hs - flat) / (1 - flat), 0, 1)
    rgba = np.zeros(el.shape + (4,), np.float32)
    rgba[..., :3] = np.array([0.20, 0.18, 0.15])
    rgba[..., 3] = dark * alpha_dark * ok
    im = ax.imshow(rgba, extent=ext, origin='lower', zorder=zorder, interpolation='bilinear')
    rgbl = np.zeros(el.shape + (4,), np.float32)
    rgbl[..., :3] = 1.0
    rgbl[..., 3] = light * alpha_light * ok
    im2 = ax.imshow(rgbl, extent=ext, origin='lower', zorder=zorder, interpolation='bilinear')
    if clipper is not None:
        im.set_clip_path(clipper); im2.set_clip_path(clipper)
    return el, ok, ext


def draw_bathymetry(ax, el, ok, ext, clipper=None, zorder=0.6):
    depth = np.clip(-el, 0, 6000)
    t = np.clip((depth - 150) / 3500, 0, 1) ** 0.7
    c0 = np.array([int(OCEAN[i:i + 2], 16) for i in (1, 3, 5)]) / 255
    c1 = np.array([int(OCEAN_DEEP[i:i + 2], 16) for i in (1, 3, 5)]) / 255
    rgba = np.zeros(el.shape + (4,), np.float32)
    rgba[..., :3] = c0 + (c1 - c0) * t[..., None]
    rgba[..., 3] = ok * 1.0
    im = ax.imshow(rgba, extent=ext, origin='lower', zorder=zorder, interpolation='bilinear')
    if clipper is not None:
        im.set_clip_path(clipper)


def land_patch_clip(ax, land_px):
    p = geom_path(land_px)
    pp = PathPatch(p, transform=ax.transData, fc='none', ec='none')
    ax.add_patch(pp)
    return pp


def scale_bar(ax, x, y, km_per_px, max_px=420, style=S_NUM, label_units='km', P=None):
    nice = [1, 2, 5]
    target = km_per_px * max_px
    mag = 10 ** math.floor(math.log10(target))
    best = mag
    for m in (1, 2, 5, 10):
        if m * mag <= target:
            best = m * mag
    length_km = best
    L = length_km / km_per_px
    n = 4 if str(int(length_km))[0] in '12' else 5
    seg = L / n
    for i in range(n):
        ax.add_patch(Rectangle((x + i * seg, y), seg, 9, fc=INK if i % 2 == 0 else '#ffffff', ec=INK, lw=1.2 * PT,
                               zorder=98))
    metres = length_km < 1
    if metres and label_units == 'km':
        label_units = 'm'
    for i in (0, n // 2, n):
        v = length_km * i / n * (1000 if metres else 1)
        s = f'{v:,.0f}' if (length_km >= 5 or metres) else f'{v:g}'
        text(ax, x + i * seg, y + 20, s, style, ha='center', z=99)
    text(ax, x + L + 16, y - 2, label_units, style, ha='left', z=99)
    if P:
        P.add_rect(x - 20, y - 12, x + L + 80, y + 52, 'scalebar')
    return L


def title_block(ax, P, x, y, kicker, title, dek=None, width=1500, panel=False):
    lab, g1 = text(ax, x, y, kicker, S_KICKER, ha='left', va='top', z=96)
    _, g2 = text(ax, x, y - 52, title, S_TITLE, ha='left', va='top', z=96)
    gs = [g1, g2]
    yy = y - 52 - S_TITLE.px * 1.1
    if dek:
        for ln in _wrap(dek, S_DEK, width):
            _, g = text(ax, x, yy - 18, ln, S_DEK, ha='left', va='top', z=96)
            gs.append(g)
            yy -= S_DEK.px * 1.3
    u = unary_union(gs).envelope.buffer(18)
    if panel:
        b = u.bounds
        ax.add_patch(FancyBboxPatch((b[0] - 10, b[1] - 6), b[2] - b[0] + 20, b[3] - b[1] + 12,
                                    boxstyle='round,pad=0,rounding_size=14', fc='#ffffff', ec='#d6d1c6',
                                    lw=1.5 * PT, zorder=95, alpha=0.93))
        u = u.buffer(14)
    P.add(u, 'title')
    return u


def _wrap(s, style, width):
    words, out, cur = s.split(' '), [], ''
    for w_ in words:
        t = (cur + ' ' + w_).strip()
        if style.label(t).w > width and cur:
            out.append(cur); cur = w_
        else:
            cur = t
    if cur:
        out.append(cur)
    return out


def footer(ax, P, lines_, x=W - 40, y=26, ha='right', halo=None, width=None):
    gs = []
    st = S_FOOT(halo=halo, halo_w=4, color=INK2) if halo else S_FOOT
    if width:
        wrapped = []
        for ln in lines_:
            wrapped += _wrap(ln, st, width)
        lines_ = wrapped
    for i, ln in enumerate(lines_[::-1]):
        _, g = text(ax, x, y + i * 32, ln, st, ha=ha, z=90)
        gs.append(g)
    P.add(unary_union(gs).envelope.buffer(10), 'footer')


class Key:
    """A key panel built from rows; draws itself at (x, y_top) with a fixed width."""

    def __init__(self, title='Key', width=560, cols=1):
        self.rows, self.title, self.width, self.cols = [], title, width, cols

    def head(self, t):
        self.rows.append(('head', t)); return self

    def add(self, kind, label, **kw):
        self.rows.append((kind, label, kw)); return self

    def note(self, t):
        self.rows.append(('note', t)); return self

    def _colw(self):
        return (self.width - 56) / self.cols

    def _split(self):
        items = [r for r in self.rows if r[0] not in ('note',)]
        notes = [r for r in self.rows if r[0] == 'note']
        if self.cols == 1:
            return [items], notes
        hs = [self._row_h(r) for r in items]
        tot, acc, cut = sum(hs), 0, len(items)
        for i, h_ in enumerate(hs):
            acc += h_
            if acc >= tot / 2:
                cut = i + 1
                break
        return [items[:cut], items[cut:]], notes

    def _row_h(self, r):
        if r[0] == 'head':
            return 50
        return 44 * max(1, len(_wrap(r[1], S_KEY, self._colw() - 122)))

    def height(self):
        cols, notes = self._split()
        h = 70 + max(sum(self._row_h(r) for r in c) for c in cols)
        for r in notes:
            h += 36 * len(_wrap(r[1], S_KEYS, self.width - 60)) + 6
        return h + 16

    def draw(self, ax, P, x, y_top, bg='#ffffff', alpha=0.94):
        h = self.height()
        y0 = y_top - h
        ax.add_patch(FancyBboxPatch((x, y0), self.width, h, boxstyle='round,pad=0,rounding_size=14', fc=bg,
                                    ec='#d6d1c6', lw=1.5 * PT, zorder=85, alpha=alpha))
        P.add_rect(x - 6, y0 - 6, x + self.width + 6, y_top + 6, 'key')
        text(ax, x + 28, y_top - 30, self.title, S_KEYH, ha='left', va='top', z=86)
        cols, notes = self._split()
        cw = self._colw()
        ymin = y_top
        for ci, col in enumerate(cols):
            yy = y_top - 82
            cx = x + 28 + ci * cw
            for r in col:
                if r[0] == 'head':
                    yy -= 8
                    text(ax, cx, yy, r[1], S_KEYH(px=23, color=INK2), ha='left', va='top', z=86)
                    yy -= 42
                    continue
                kind, label, kw = r
                _swatch(ax, kind, cx, yy - 16, **kw)
                lns = _wrap(label, S_KEY, cw - 122)
                for i, ln in enumerate(lns):
                    text(ax, cx + 100, yy - 2 - i * 44, ln, S_KEY, ha='left', va='top', z=86)
                yy -= 44 * len(lns)
            ymin = min(ymin, yy)
        yy = ymin - 4
        for r in notes:
            for ln in _wrap(r[1], S_KEYS, self.width - 60):
                text(ax, x + 28, yy, ln, S_KEYS, ha='left', va='top', z=86)
                yy -= 36
            yy -= 6
        return y0


def _swatch(ax, kind, x, y, **kw):
    z = 87
    if kind == 'fill':
        ax.add_patch(Rectangle((x, y - 13), 80, 28, fc=kw.get('fc'), ec=kw.get('ec', '#b9b3a6'),
                               lw=kw.get('lw', 1.2) * PT, hatch=kw.get('hatch'), zorder=z))
    elif kind == 'fills':
        n = len(kw['fcs'])
        wd = 80 / n
        for i, c in enumerate(kw['fcs']):
            ax.add_patch(Rectangle((x + i * wd, y - 13), wd, 28, fc=c, ec='#ffffff', lw=1.5 * PT, zorder=z))
    elif kind == 'line':
        polyline(ax, [(x, y), (x + 80, y)], kw.get('color', INK), kw.get('lw', 4), z=z, dashes=kw.get('dashes'))
    elif kind == 'lines':
        for i, (c, lw_) in enumerate(kw['items']):
            polyline(ax, [(x + i * 30, y - 8 + i * 0), (x + i * 30 + 22, y + 8)], c, lw_, z=z)
    elif kind == 'symbol':
        kw.get('fn')(ax, x + 40, y, z=z)
    elif kind == 'width':
        for i, lw_ in enumerate(kw['lws']):
            polyline(ax, [(x + i * 28, y - 10), (x + i * 28 + 18, y + 12)], kw.get('color', INK), lw_, z=z)


# ------------------------------------------------------------------ symbols
def sym_capital(ax, x, y, z=70, r=8.5, fc='#ffffff', ec='#2a2825'):
    ax.add_patch(Circle((x, y), r, fc=fc, ec=ec, lw=2.6 * PT, zorder=z))
    ax.add_patch(Circle((x, y), r * 0.42, fc=ec, ec='none', zorder=z + 0.1))


def sym_focus_capital(ax, x, y, z=70, r=13):
    ax.add_patch(RegularPolygon((x, y), 4, radius=r * 1.25, orientation=math.pi / 4 * 0, fc='#ffffff', ec='#2a2825',
                                lw=2.8 * PT, zorder=z))
    ax.add_patch(Circle((x, y), r * 0.45, fc='#2a2825', ec='none', zorder=z + 0.1))


def sym_city(ax, x, y, z=70, r=6.0):
    ax.add_patch(Circle((x, y), r, fc='#2f2d29', ec='#ffffff', lw=1.6 * PT, zorder=z))


def sym_flash(ax, x, y, z=72, r=17, n=None, fc='#b8322a'):
    ax.add_patch(Circle((x, y), r, fc=fc, ec='#ffffff', lw=2.6 * PT, zorder=z))
    ax.add_patch(Circle((x, y), r + 5, fc='none', ec=fc, lw=1.6 * PT, zorder=z, alpha=0.7))
    if n is not None:
        text(ax, x, y, str(n), Style(weight=800, px=r * 1.3, color='#ffffff', halo_w=0, floor=0), ha='center',
             va='center', z=z + 1)


def sym_base(ax, x, y, z=71, r=7.5, fc='#2a2825'):
    ax.add_patch(Rectangle((x - r, y - r), 2 * r, 2 * r, fc=fc, ec='#ffffff', lw=1.6 * PT, zorder=z))


# ------------------------------------------------------------------ political base map (used by several maps)
def political_layers(ax, view, wd, fills, simplify_deg=0.03, simplify_px=0.35, border_lw=1.3, coast_lw=1.0,
                     z=2, focus_edge=True, clipper=None, lakes='50m', small_island_px=14.0, subdiv=False,
                     hatch=None):
    """fills: {sid: colour}. Returns {sid: pixel geometry} for labelling."""
    pxg = {}
    land = []
    for sid in wd.order:
        g = wd.geoms[sid]
        if g.is_empty:
            continue
        gs = g.simplify(simplify_deg, preserve_topology=True) if simplify_deg else g
        pg = view.geom(gs, simplify_px=simplify_px)
        if pg.is_empty:
            continue
        pxg[sid] = pg
        land.append(pg)
        fc = fills.get(sid, '#e6e1d6')
        h = (hatch or {}).get(sid)
        fill(ax, pg, fc, ec=fc, lw=0.6, z=z, clip=clipper)
        if h:
            fill(ax, pg, 'none', ec=h[1], lw=0.0, z=z + 0.05, hatch=h[0], hatch_color=h[1], clip=clipper)
        # tiny islands: give them a visible rim in their own colour
        for p in getattr(pg, 'geoms', [pg]):
            if p.geom_type == 'Polygon' and p.area < small_island_px ** 2 / 4:
                fill(ax, p, fc, ec=_darker(fc, 0.78), lw=1.6, z=z + 0.2, clip=clipper)
    # borders: every state outline in white, then the coast on top
    for sid, pg in pxg.items():
        lines(ax, pg.boundary, BORDER, border_lw, z=z + 0.3, clip=clipper)
    land_u = unary_union([p.buffer(0.4) for p in land]).buffer(-0.4)
    if lakes:
        for name, rank, lk in G.load_lakes(lakes, min_area=0.25 if lakes == '50m' else 0.002):
            lp = view.geom(lk, simplify_px=simplify_px)
            if not lp.is_empty and lp.area > 6:
                fill(ax, lp, OCEAN, ec=COAST, lw=0.7, z=z + 0.4, clip=clipper)
    lines(ax, land_u.boundary, COAST, coast_lw, z=z + 0.5, clip=clipper)
    if focus_edge and wd.focus in pxg:
        lines(ax, pxg[wd.focus].boundary, wd.cfg['focus_edge'], 2.6, z=z + 0.6, clip=clipper)
    return pxg, land_u


def _darker(hexc, k):
    r, g, b = (int(hexc[i:i + 2], 16) for i in (1, 3, 5))
    return '#%02x%02x%02x' % (int(r * k), int(g * k), int(b * k))


def _lighter(hexc, k):
    r, g, b = (int(hexc[i:i + 2], 16) for i in (1, 3, 5))
    return '#%02x%02x%02x' % (int(r + (255 - r) * k), int(g + (255 - g) * k), int(b + (255 - b) * k))


def graticule(ax, view, step=30, clipper=None, color=GRAT, lw=1.0, lat=(-90, 90)):
    for lon in np.arange(-180, 181, step):
        rel = lon
        lats = np.linspace(max(-89.9, lat[0]), min(89.9, lat[1]), 120)
        if isinstance(view.proj, G.EqualEarth):
            X, Y = view.proj.fwd_rel(np.full_like(lats, rel), lats)
        else:
            X, Y = view.proj.fwd(np.full_like(lats, lon), lats)
        x, y = view.px(X, Y)
        polyline(ax, np.column_stack([x, y]), color, lw, z=0.8, clip=clipper)
    for la in np.arange(-90 + step, 90, step):
        if not (lat[0] <= la <= lat[1]):
            continue
        rels = np.linspace(-180, 180, 200)
        if isinstance(view.proj, G.EqualEarth):
            X, Y = view.proj.fwd_rel(rels, np.full_like(rels, la))
        else:
            X, Y = view.proj.fwd(rels, np.full_like(rels, la))
        x, y = view.px(X, Y)
        polyline(ax, np.column_stack([x, y]), color, lw, z=0.8, clip=clipper)


def label_states(P, wd, pxg, view, ids=None, scale=1.0, focus_px=72, outside=True, only_inside=False,
                 region_clip=None, tag_prefix='', fills=None, ink=None, min_px=None, land=None, full=None,
                 dists=(0, 12, 24, 40, 60, 85, 120, 160, 210, 270), out_sizes=(28, 25), overseas_ids=(), avoid=None,
                 max_angle=70, coast_first=False, small_first=False, spill_ids=None, pair_caps=False):
    """Name every state in `ids` (default: all): inside its shape if it fits, else a rotated label beside an
    elongated shape, else outside with a leader (preferring sea). Returns the ids that could not be placed."""
    ids = ids or list(pxg)
    fills = fills or wd.colour

    def prio(sid):
        s = wd.states[sid]
        a = pxg[sid].area if sid in pxg else 0
        # small shapes choose first (they have few places that fit); great powers and the focus lead
        if small_first:   # big shapes first (largest first), then small ones (smallest first, they have few spots)
            big_ = a > 12000
            return (0 if sid == wd.focus else 1 if s['kind'] == 'great power' else 2 if big_ else 3,
                    -a if big_ else a)
        return (0 if sid == wd.focus else 1 if s['kind'] == 'great power' else 2, -a)

    def style_for(sid, pg):
        s = wd.states[sid]
        a = math.sqrt(max(1.0, max(p.area for p in getattr(pg, 'geoms', [pg]) if p.geom_type == 'Polygon')))
        if sid == wd.focus:
            st = S_GREAT(px=focus_px * scale, min_px=34 * scale, color=wd.cfg['focus_ink'], track=0.16)
        elif s['kind'] == 'great power':
            st = S_GREAT(px=min(46, max(32, a * 0.11)) * scale, min_px=30 * scale)
        elif s['kind'] == 'stateless region':
            st = S_STATELESS(px=30 * scale, min_px=27 * scale)
        else:
            st = S_STATE(px=min(40, max(29, a * 0.09)) * scale, min_px=(min_px or 28) * scale)
        fc = fills.get(sid, '#e6e1d6')
        if ink and sid in ink:
            st = st(color=ink[sid])
        elif _lum(fc) < 0.52:
            st = st(color='#ffffff')
        return st

    failed = []
    geo = {}
    for sid in sorted([i for i in ids if i in pxg], key=prio):
        pg = pxg[sid]
        if region_clip is not None:
            pg = pg.intersection(region_clip)
            if pg.is_empty:
                continue
        geo[sid] = pg
        nm = map_name(wd, sid)
        st = style_for(sid, pg)
        if sid in overseas_ids:
            failed.append(sid)       # overseas pieces: small italic label outside
            continue
        if coast_first and sid == wd.focus and land is not None and wd.cfg.get('focus_label_side'):
            if coast_label(P, pg, land, nm, st(halo_w=0), tag_prefix + sid, wd.cfg['focus_label_side'],
                           gap=wd.cfg.get('focus_label_gap', 34)):
                continue
        r = P.area(pg, nm, st, tag_prefix + sid, max_lines=3 if len(nm) > 14 else 2,
                   max_angle=90 if sid == wd.focus else max_angle)
        short = wd.cfg.get('short', {}).get(sid)
        if r is None and short:
            r = P.area(pg, short, st, tag_prefix + sid, max_lines=2, max_angle=max_angle)
        if r is None and sid != wd.focus:
            r = P.area(pg, short or nm, st(px=st.min_px), tag_prefix + sid, max_lines=3, max_angle=max_angle,
                       need=0.93)
        cap_ = wd.states[sid].get('capital')
        if r is None and (small_first or sid == wd.focus) and (sid == wd.focus or pg.area >= 9000) and cap_ and \
                any(t_ == tag_prefix + 'sym:' + sid for g_, t_ in P.obs) and \
                not any(r_['tag'] == f"{tag_prefix}cap:{sid}:{cap_['name']}" for r_ in P.log):
            # a big state whose capital sits where its name would go: STATE over Capital beside the symbol
            cx_, cy_ = view.xy(cap_['lon'], cap_['lat'])

            if pg.buffer(4).contains(Point(cx_, cy_)):
                st_pair = st(px=max(st.min_px, 28 * scale))
                if st_pair.color == '#ffffff':   # the pair may sit off the dark fill: dark ink with a halo reads on both
                    st_pair = st_pair(color=wd.cfg['focus_ink'] if sid == wd.focus else INK, halo='#ffffff', halo_w=4.0)
                if P.point_pair(cx_, cy_, nm, st_pair, cap_['name'], S_CAP(px=28 * scale),
                                tag_prefix + sid, r=10 * scale,
                                dists=(0, 8, 16, 30, 45, 60, 80) if sid == wd.focus else (0, 8, 16),
                                ignore=(tag_prefix + 'sym:' + sid,),
                                penalty=(land.difference(pg.buffer(1)) if land is not None else None), pen_w=900,
                                tag2=f"{tag_prefix}cap:{sid}:{cap_['name']}"):
                    r = True
        if r is None and small_first and sid != wd.focus and pg.area < 9000 and \
                (spill_ids is None or sid in spill_ids):
            for txt_ in [t_ for t_ in (short, nm) if t_]:
                cpt = shapely.ops.polylabel(max(_parts_poly(pg), key=lambda p_: p_.area), tolerance=1)
                for buf_, need_ in ((10, 0.6), (36, 0.45)):
                    r = P.area(pg.buffer(buf_), txt_, st(px=st.min_px, halo='#ffffff', halo_w=4.5), tag_prefix + sid,
                               max_lines=2, need=need_, rotate=False, max_off=45, centre=(cpt.x, cpt.y),
                               forbid=pxg[wd.focus].buffer(-3) if wd.focus in pxg else None)
                    if r is not None:
                        break
                if r is not None:
                    break
        if r is None:
            failed.append(sid)
    focus_forbid = None
    if wd.focus in pxg and wd.focus in geo:
        focus_forbid = geo[wd.focus].buffer(-2)
    elif wd.focus in pxg:
        focus_forbid = pxg[wd.focus].buffer(-2)
    if outside and not only_inside:
        still = []
        for sid in sorted(failed, key=lambda k: (k != wd.focus, geo[k].area <= 12000,
                                                 -geo[k].area if geo[k].area > 12000 else geo[k].area)):
            s = wd.states[sid]
            pg = geo[sid]
            others = land.difference(pg.buffer(2)) if land is not None else None
            if avoid is not None and others is not None:
                others = unary_union([others, avoid])
            st = style_for(sid, pg)
            # elongated: rotated label alongside
            overseas = sid in overseas_ids
            if sid == wd.focus and land is not None and wd.cfg.get('focus_label_side'):
                if coast_label(P, pg, land, s['name'], st(halo_w=0), tag_prefix + sid, wd.cfg['focus_label_side'],
                               gap=wd.cfg.get('focus_label_gap', 34)):
                    continue
            if sid == wd.focus and land is not None:
                w_ = math.sqrt(pg.area / max(1.0, _long_len(pg)))
                offs = [d * k for d in (w_ * 0.6 + 34, w_ * 0.6 + 60, w_ * 0.6 + 90) for k in (1, -1)]
                r = P.beside(pg, s['name'], st(halo_w=0), tag_prefix + sid, penalty=land, offsets=offs,
                             min_aspect=2.0, max_len_frac=1.5, pen_w=3000)
                if r is not None:
                    continue
            nm_out = map_name(wd, sid)
            main = max([p for p in getattr(pg, 'geoms', [pg]) if p.geom_type == 'Polygon'], key=lambda p: p.area)
            c = shapely.ops.polylabel(main, tolerance=1.0) if main.area > 30 else main.centroid
            rr = max(3.0, min(14.0, math.sqrt(main.area) / 3))
            # small state with a drawn capital: one block, STATE over Capital, at the capital
            cap_ = s.get('capital')
            if pair_caps and cap_ and not overseas and any(t_ == tag_prefix + 'sym:' + sid for g_, t_ in P.obs) \
                    and not any(r_['tag'] == f"{tag_prefix}cap:{sid}:{cap_['name']}" for r_ in P.log):
                cx_, cy_ = view.xy(cap_['lon'], cap_['lat'])
                if pg.buffer(6).contains(Point(cx_, cy_)):
                    stn = S_STATE(px=28 * scale, halo='#ffffff', halo_w=4.0)
                    stc = S_CAP(px=28 * scale)
                    okp = P.point_pair(cx_, cy_, map_name(wd, sid), stn, cap_['name'], stc, tag_prefix + sid,
                                       forbid=None if sid == wd.focus else focus_forbid,
                                       r=10 * scale, ignore=(tag_prefix + sid, tag_prefix + 'sym:' + sid),
                                       penalty=others, tag2=f"{tag_prefix}cap:{sid}:{cap_['name']}",
                                       leader_ignore=(tag_prefix + 'sym:' + sid,))
                    if okp:
                        continue
            sto = S_STATE(px=28 * scale, halo='#ffffff', halo_w=4.0) if s['kind'] != 'stateless region' else \
                S_STATELESS(px=27 * scale, halo='#ffffff', halo_w=4.0)
            if overseas:
                nm_out = map_name(wd, sid)
                sto = S_STATELESS(px=26 * scale, color=INK2, halo='#ffffff', halo_w=4.0)
            r = P.point(c.x, c.y, nm_out, sto, tag_prefix + sid, r=rr, dists=list(dists),
                        forbid=None if sid == wd.focus else focus_forbid,
                        ignore=(tag_prefix + sid,), max_lines=2, penalty=others,
                        anchor_dot=main.area < 400, sizes=[p_ * scale for p_ in out_sizes], dist_w=2.2, pen_w=420,
                        leader_ignore=[t_ for g_, t_ in P.obs if t_.startswith(tag_prefix + 'sym:' + sid)])
            sh_ = wd.cfg.get('short', {}).get(sid)
            if r is None and sh_ and sh_ != nm_out:
                r = P.point(c.x, c.y, sh_, sto, tag_prefix + sid, r=rr, dists=list(dists),
                            ignore=(tag_prefix + sid,), max_lines=2, penalty=others,
                            anchor_dot=main.area < 400, sizes=[p_ * scale for p_ in out_sizes], dist_w=2.2, pen_w=420,
                            leader_ignore=[t_ for g_, t_ in P.obs if t_.startswith(tag_prefix + 'sym:' + sid)])
            if r is None:   # last resort: centred on the shape, spilling over its borders, with a halo
                stl = sto(halo='#ffffff', halo_w=4.5)
                for txt_ in [t_ for t_ in (sh_, map_name(wd, sid)) if t_]:
                    r = P.area(pg.buffer(max(8.0, sto.px)), txt_, stl(px=sto.px * scale, min_px=25 * scale),
                               tag_prefix + sid, max_lines=2, need=0.6, rotate=False, prefer=(c.x, c.y))
                    if r is not None:
                        break
            if r is None:
                still.append(sid)
                if os.environ.get('WK_DEBUG'):
                    lab = sto.label(nm_out)
                    print('  DEBUG obs', [(t_, [round(v) for v in g_.bounds]) for g_, t_ in P.obs if t_ == 'tawantinsuyu'],
                          'anchor', round(c.x), round(c.y))
                    for pos in ('r', 'l', 't', 'b'):
                        from wklabel import _offset
                        cx, cy, hal = _offset(pos, c.x, c.y, rr + 6, lab)
                        print('  DEBUG', sid, pos, P.hits(lab.boxes(cx, cy, 0, halign=hal)),
                              P.frame.contains(lab.boxes(cx, cy, 0, halign=hal)))
        failed = still
    return failed


def coast_label(P, pg, land, name, style, tag, side='west', gap=34, sizes=None):
    """Curved label following the coast of a shape on one side, in the sea, at `gap` px from the shore."""
    main = max([p for p in getattr(pg, 'geoms', [pg]) if p.geom_type == 'Polygon'], key=lambda p: p.area)
    combos = [(px_, g_) for px_ in (sizes or [style.px, style.px * 0.85, style.px * 0.72, style.px * 0.6])
              for g_ in (gap, gap * 0.7)]
    for px, gap_ in combos:
        st = style(px=px)
        off = gap_ + st.px * 0.5
        ring = main.buffer(off, join_style='round').simplify(off * 0.5).buffer(off * 0.6).buffer(-off * 0.6)
        ring = max([p for p in getattr(ring, 'geoms', [ring])], key=lambda p: p.area) if ring.geom_type != 'Polygon' else ring
        xy = np.asarray(ring.exterior.coords)
        # keep the chosen side: points west (or east) of the shape's centre line
        # a ring point is on the chosen side if the shape lies right behind it (east of it for 'west')
        sgn = 1 if side == 'west' else -1
        shapely.prepare(main)
        keep = [i for i, (x_, y_) in enumerate(xy)
                if main.intersects(LineString([(x_, y_), (x_ + sgn * off * 1.7, y_)]))]
        idx = np.array(keep, int)
        if len(idx) < 4:
            continue
        # longest contiguous run on that side
        runs, cur = [], [idx[0]]
        for a_, b_ in zip(idx[:-1], idx[1:]):
            if b_ == a_ + 1:
                cur.append(b_)
            else:
                runs.append(cur); cur = [b_]
        runs.append(cur)
        if len(runs) > 1 and runs[0][0] == 0 and runs[-1][-1] == len(xy) - 1:
            runs[0] = runs[-1] + runs[0]; runs.pop()
        run = max(runs, key=len)
        line = xy[run]
        if line[0][1] > line[-1][1]:
            line = line[::-1]          # bottom -> top: reads upward, letter tops face the sea
        line = G.chaikin(line, 3)
        k = 22
        if len(line) > 2 * k:
            sm = np.vstack([line[:k], np.array([line[i - k:i + k].mean(axis=0) for i in range(k, len(line) - k)]),
                            line[-k:]])
        else:
            sm = line
        soft = tuple({t_ for g_, t_ in P.obs if t_.split(':')[0] in ('route', 'cord', 'badge')})
        r = P.along(sm, name, st, tag, offset=0, max_turn=60, keep_dir=False,
                    starts=list(np.linspace(0.3, 0.7, 9)), ignore=soft)
        if r is not None:
            return r
    return None


def ll_box_ring(lo0, la0, lo1, la1, n=80):
    """lon/lat rectangle as a polygon densified along parallels and meridians (not great circles)."""
    a = np.linspace(0, 1, n)
    xs = np.concatenate([lo0 + (lo1 - lo0) * a, np.full(n, lo1), lo1 - (lo1 - lo0) * a, np.full(n, lo0)])
    ys = np.concatenate([np.full(n, la0), la0 + (la1 - la0) * a, np.full(n, la1), la1 - (la1 - la0) * a])
    return Polygon(np.column_stack([xs, ys]))


def _parts_poly(g):
    return [p for p in getattr(g, 'geoms', [g]) if p.geom_type == 'Polygon']


def _long_len(g):
    main = max([p for p in getattr(g, 'geoms', [g]) if p.geom_type == 'Polygon'], key=lambda p: p.area)
    cc = list(main.minimum_rotated_rectangle.exterior.coords)
    return max(math.hypot(cc[1][0] - cc[0][0], cc[1][1] - cc[0][1]), math.hypot(cc[2][0] - cc[1][0], cc[2][1] - cc[1][1]))


def map_name(wd, sid):
    """the name as printed on a map: the keeper's full name, shortened only where it carries a gloss
    (a parenthesis, or ' and the ...' in a long name). Config `short` overrides. The atlas keeps full names."""
    s = wd.states[sid]
    nm = s['name']
    if sid in wd.cfg.get('map_names', {}):
        return wd.cfg['map_names'][sid]
    if '(' in nm and not nm.startswith('('):
        base = nm.split(' (')[0].strip()
        if len(base) >= 4:
            nm = base
    if len(nm) > 24 and ' and the ' in nm:
        nm = nm.split(' and the ')[0]
    return nm


def _lum(hexc):
    r, g, b = (int(hexc[i:i + 2], 16) / 255 for i in (1, 3, 5))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def place_capitals(ax, P, wd, view, ids, labels=True, min_pop=0.0, scale=1.0, clip_geom=None, always=(),
                   others=False, tag_prefix='', other_min_pop=1.0, symbols=True, land_px=None, retry_leader=False):
    """capital symbols for `ids`; labels (largest first) for those with population >= min_pop or in `always`."""
    z = 70 + P.zoff
    pts = []
    for sid in ids:
        for c in wd.cities(sid):
            if not c['cap'] and not (others and c['pop'] >= other_min_pop):
                continue
            x, y = view.xy(c['lon'], c['lat'])
            if clip_geom is not None and not clip_geom.contains(Point(x, y)):
                continue
            pts.append((sid, c, x, y))
    pts = [t for t in pts if not any(h.split(':')[0] in ('title', 'key', 'inset', 'band', 'footer')
                                     for h in P.hits(Point(t[2], t[3]).buffer(10)))]
    if symbols:
        for sid, c, x, y in pts:
            if c['cap'] and sid == wd.focus:
                sym_focus_capital(ax, x, y, z=z, r=12 * scale)
                P.add(Point(x, y).buffer(17 * scale), f'{tag_prefix}sym:{sid}')
            elif c['cap']:
                sym_capital(ax, x, y, z=z, r=7.5 * scale)
                P.add(Point(x, y).buffer(10 * scale), f'{tag_prefix}sym:{sid}')
            else:
                sym_city(ax, x, y, z=z, r=5.5 * scale)
                P.add(Point(x, y).buffer(8 * scale), f'{tag_prefix}sym:{sid}:{c["name"]}')
    if not labels:
        return []
    miss = []
    rel_rank = {'self': 0, 'ally': 1, 'partner': 1, 'rival': 1, 'hostile': 1}
    for sid, c, x, y in sorted(pts, key=lambda t: (t[0] != wd.focus, not t[1]['cap'],
                                                     rel_rank.get(wd.states[t[0]].get('relation'), 2),
                                                     -(wd.states[t[0]].get('population_m') or 0))):
        if c['cap'] and not (wd.states[sid].get('population_m', 0) >= min_pop or sid in always):
            continue
        if not c['cap'] and not (others and c['pop'] >= other_min_pop):
            continue
        if any(r_['tag'] == f'{tag_prefix}cap:{sid}:{c["name"]}' for r_ in P.log):
            continue
        st = S_CAP(px=(31 if sid == wd.focus else 28) * scale, weight=700 if sid == wd.focus else 500) if c['cap'] \
            else S_CITY(px=26 * scale)
        pen = None
        if land_px is not None and sid in land_px:
            pen = land_px['_all'].difference(land_px[sid].buffer(1))
        r = P.point(x, y, c['name'], st, f'{tag_prefix}cap:{sid}:{c["name"]}', r=(13 if sid == wd.focus else 9) * scale,
                    ignore=(f'{tag_prefix}sym:{sid}', f'{tag_prefix}sym:{sid}:{c["name"]}'), max_lines=1, z=72,
                    dists=[0, 8, 16], penalty=pen)
        if r is None and retry_leader:
            r = P.point(x, y, c['name'], st, f'{tag_prefix}cap:{sid}:{c["name"]}', r=(13 if sid == wd.focus else 9) * scale,
                        ignore=(f'{tag_prefix}sym:{sid}', f'{tag_prefix}sym:{sid}:{c["name"]}'), max_lines=1, z=72,
                        dists=[30, 45, 60, 80, 105], penalty=pen, leader_ignore=[f'{tag_prefix}sym:{sid}'],
                        dist_w=1.5, pen_w=300)
        if r is None:
            miss.append(c['name'])
    return miss


def ocean_labels(P, view, items, style=S_OCEAN, sub=None, land=None, max_land=0.02):
    miss = []
    for it in items:
        name, lon, lat = it[0], it[1], it[2]
        alt = it[3] if len(it) > 3 else None
        ang = it[4] if len(it) > 4 else 0.0
        x, y = view.xy(lon, lat)
        lines_ = [style.label(name).runs[0].text]
        ok = False
        radii = (30, 60, 95, 135, 180) if style.px >= 36 else (25, 50, 75, 100, 130)
        offs = [(0, 0)] + [(r_ * math.cos(t_), r_ * math.sin(t_)) for r_ in radii
                           for t_ in np.linspace(0, 2 * math.pi, 12, endpoint=False)]
        for dx, dy in offs:
            lab = style.label(name)
            g = lab.boxes(x + dx, y + dy, ang, pad=10)
            if land is not None and lab.boxes(x + dx, y + dy, ang).intersection(land).area > max_land * g.area:
                continue
            if P.free(g):
                P.put(lab, x + dx, y + dy, ang, style, 'ocean:' + name, z=40, kind='ocean')
                if alt:
                    st2 = Style(family=SERIF, style='italic', px=style.px * 0.62, color=WATER_INK, track=0.04,
                                halo_w=0)
                    l2 = st2.label(alt)
                    g2 = l2.boxes(x + dx, y + dy - style.px * 0.95, 0, pad=6)
                    if P.free(g2):
                        P.put(l2, x + dx, y + dy - style.px * 0.95, 0, st2, 'ocean2:' + alt, z=40, kind='ocean')
                ok = True
                break
        if not ok:
            miss.append(name)
    return miss


def inset_frame(ax, P, frame, title, fc=OCEAN):
    x0, y0, w, h = frame
    ax.add_patch(Rectangle((x0 - 4, y0 - 4), w + 8, h + 8 + 52, fc='#ffffff', ec='#cfc9bc', lw=1.4 * PT, zorder=88))
    ax.add_patch(Rectangle((x0, y0), w, h, fc=fc, ec='none', zorder=88.5))
    text(ax, x0 + 4, y0 + h + 18, title, S_INSET_T, ha='left', z=95)
    P.add_rect(x0 - 8, y0 - 8, x0 + w + 8, y0 + h + 60, 'inset:' + title)


def qc_report(P, name):
    probs = []
    lg = [r for r in P.log]
    for i in range(len(lg)):
        for j in range(i + 1, len(lg)):
            if lg[i]['geom'].intersects(lg[j]['geom']):
                probs.append(f"overlap {lg[i]['text']!r} x {lg[j]['text']!r}")
    small = [r['text'] for r in lg if r['px'] < 26]
    print(f'QC {name}: {len(lg)} labels, {len(probs)} overlaps, {len(small)} under 26 px')
    for p in probs[:30]:
        print('   ', p)
    return probs


# ================================================================== MAP 1: world political
def world_view(wd, frame_w=3440, top=2132, x_centre=330 + 1720):
    wc = wd.cfg['world']
    proj = G.EqualEarth(wc['lon0'])
    la0, la1 = wc['lat']
    X, Y = proj.fwd_rel(np.array([-180, 180, 0, 0]), np.array([0, 0, la0, la1]))
    s = frame_w / (X[1] - X[0])
    hgt = (Y[3] - Y[2]) * s
    frame = (x_centre - frame_w / 2, top - hgt, frame_w, hgt)
    return G.View(proj, frame, (X[0], Y[2], X[1], Y[3]))


def globe_px(view, lat=None):
    la0, la1 = lat
    lats = np.linspace(la0, la1, 200)
    X1, Y1 = view.proj.fwd_rel(np.full_like(lats, 180.0), lats)
    X2, Y2 = view.proj.fwd_rel(np.full_like(lats, -180.0), lats[::-1])
    x, y = view.px(np.concatenate([X1, X2]), np.concatenate([Y1, Y2]))
    return Polygon(np.column_stack([x, y]))


def world_base(ax, P, wd, view, fills, relief=True, hatch=None, labels=True, focus_edge=True, border_lw=1.4):
    """Paper surround, globe with sea depth, graticule, states, relief. Returns (pxg, land, globe patch)."""
    la = wd.cfg['world']['lat']
    gp = globe_px(view, la)
    ax.add_patch(Rectangle((0, 0), W, H, fc=PAPER, ec='none', zorder=0.1))
    gpatch = PathPatch(geom_path(gp), fc=OCEAN, ec='none', zorder=0.3)
    ax.add_patch(gpatch)
    if relief:
        el, ok, ext = G.dem_grid(view, 3, step=3)
        draw_bathymetry(ax, el, ok, ext, clipper=gpatch, zorder=0.6)
    graticule(ax, view, 30, clipper=gpatch, lat=la)
    lines(ax, gp.boundary, '#b8c6cf', 1.4, z=0.9)
    pxg, land = political_layers(ax, view, wd, fills, border_lw=border_lw, hatch=hatch, focus_edge=focus_edge)
    if relief:
        lp = land_patch_clip(ax, land)
        draw_relief(ax, view, 3, exag=26, alpha_dark=0.30, alpha_light=0.18, step=2, clipper=lp, zorder=2.25)
    return pxg, land, gp


def draw_inset(ax, wd, ins, fills, hatch=None, relief=True, z=89):
    fr = ins['frame']
    inset_frame_only(ax, fr, ins['title'], z=z - 1)
    iv = make_view(('laea',) + tuple(ins['proj'][1:]), fr, ins['ll'])
    cl = clip_rect(ax, fr)
    if relief:
        el, ok, ext = G.dem_grid(iv, 5, step=3)
        draw_bathymetry(ax, el, ok, ext, clipper=cl, zorder=z - 0.5)
    ipx, iland = political_layers(ax, iv, wd, fills, simplify_deg=0.005, simplify_px=0.4, z=z, clipper=cl,
                                  border_lw=1.6, lakes='10m', focus_edge=True, hatch=hatch)
    if relief:
        lp = land_patch_clip(ax, iland)
        lp.set_clip_path(cl)
        draw_relief(ax, iv, 5, exag=6, alpha_dark=0.30, alpha_light=0.18, step=2, clipper=lp, zorder=z + 0.25)
    frame_box = box(fr[0], fr[1], fr[0] + fr[2], fr[1] + fr[3])
    return iv, ipx, iland.intersection(frame_box), frame_box


def inset_frame_only(ax, frame, title, z=88):
    x0, y0, w, h = frame
    ax.add_patch(Rectangle((x0, y0), w, h, fc=OCEAN, ec='#9aa7ae', lw=1.6 * PT, zorder=z))
    ax.add_patch(Rectangle((x0, y0), w, h, fc='none', ec='#9aa7ae', lw=1.6 * PT, zorder=z + 30))
    text(ax, x0, y0 + h + 16, title, S_INSET_T, ha='left', z=z + 31)


def label_inset(ax, P_main, wd, iv, ipx, iland, frame_box, ins, scale=0.92, caps=True, cap_min_pop=0):
    P2 = Placer(ax, frame=frame_box.buffer(-8), zoff=40)
    ids_in = [k for k, g in ipx.items() if g.intersection(frame_box).area > 30]
    clipped = {k: ipx[k].intersection(frame_box) for k in ids_in}
    if caps:
        place_capitals(ax, P2, wd, iv, ids_in, labels=False, clip_geom=frame_box.buffer(-10))
    bx = box(*ins['ll'])
    overseas = set()
    skip = set()
    for k in ids_in:
        g = wd.geoms[k]
        big = max(g.geoms, key=lambda p: p.area)
        if not big.intersects(bx):
            if any(bx.contains(p) for p in g.geoms):
                overseas.add(k)      # islands of a state whose home is elsewhere: small italic name
            else:
                skip.add(k)          # only the edge of a state named on the main map
    ids_in = [k for k in ids_in if k not in skip]
    f_in = label_states(P2, wd, clipped, iv, ids=ids_in, scale=scale, outside=True, min_px=27, land=iland,
                        overseas_ids=overseas, max_angle=40, small_first=True, pair_caps=True)
    if f_in:   # last resort for the crowded ones: smaller type, farther out
        f_in = label_states(P2, wd, clipped, iv, ids=f_in, scale=scale, outside=True, min_px=26, land=iland,
                            overseas_ids=overseas, max_angle=60, out_sizes=(26,),
                            dists=(0, 12, 24, 40, 60, 85, 120, 160, 210, 270, 340))
    if caps:
        lpx2 = dict(clipped); lpx2['_all'] = iland
        place_capitals(ax, P2, wd, iv, ids_in, labels=True, min_pop=cap_min_pop, clip_geom=frame_box.buffer(-10),
                       symbols=False, scale=0.95, land_px=lpx2, retry_leader=True)
    ocean_labels(P2, iv, [s_ for s_ in wd.cfg['seas'] if _in_ll(s_, ins['ll'])], style=S_SEA(px=26), land=iland)
    P_main.log.extend([dict(r, tag='inset:' + r['tag']) for r in P2.log])
    return f_in, ids_in, P2, clipped


def map_world(wd, out):
    cfg = wd.cfg
    fig, ax = new_canvas(PAPER)
    P = Placer(ax)
    view = world_view(wd)
    pxg, land, gp = world_base(ax, P, wd, view, wd.colour)
    # furniture (obstacles first)
    title_block(ax, P, 46, H - 40, f"{cfg['universe']} · political map", 'The World in 2035', None)
    insets = cfg.get('insets', [])
    in_views = []
    for ins in insets:
        lo0, la0_, lo1, la1_ = ins['ll']
        ring = ll_box_ring(lo0, la0_, lo1, la1_)
        rp = view.geom(ring, clip=False)
        lines(ax, rp.boundary, '#5d5a53', 1.6, z=30, dashes=(4, 3))
        in_views.append((ins, rp))
    P.add_rect(0, 0, W, view.frame[1] - 2, 'band')
    for ins in insets:
        x0, y0, w_, h_ = ins['frame']
        P.add_rect(x0 - 10, y0 - 10, x0 + w_ + 10, y0 + h_ + 64, 'inset')
    # main labels
    inset_cover = unary_union([rp for _, rp in in_views])
    ids_all = list(pxg)

    def covered(sid):
        g_ = pxg[sid]
        return inset_cover.contains(g_.representative_point()) or \
            g_.intersection(inset_cover).area > 0.3 * g_.area

    vis = box(0, view.frame[1], W, H).difference(inset_cover)
    place_capitals(ax, P, wd, view, [s_ for s_ in ids_all if not covered(s_)], labels=False, clip_geom=vis)
    lpx = dict(pxg); lpx['_all'] = land
    place_capitals(ax, P, wd, view, [wd.focus], labels=True, clip_geom=vis, symbols=False)
    focus_done = []
    if cfg.get('focus_label_side'):
        st_f = S_GREAT(px=72, min_px=40, color=cfg['focus_ink'], track=0.16, halo_w=0)
        if coast_label(P, pxg[wd.focus], land, wd.name(wd.focus), st_f, wd.focus, cfg['focus_label_side'],
                       gap=cfg.get('focus_label_gap', 34)):
            focus_done = [wd.focus]
    failed = label_states(P, wd, pxg, view, ids=[k for k in ids_all if k not in focus_done], outside=False,
                          small_first=True, spill_ids={k for k in ids_all if not covered(k)}, land=land)
    miss_oc = ocean_labels(P, view, cfg['oceans'], land=land)
    miss_sea = ocean_labels(P, view, [s_ for s_ in cfg['seas'] if not inset_cover.contains(Point(*view.xy(s_[1], s_[2])))],
                            style=S_SEA, land=land)
    key_ids = [s_ for s_ in ids_all if not covered(s_) and wd.states[s_].get('relation') != 'neutral']
    vip = [k for k in key_ids if k not in failed or (wd.states[k].get('trade_share_pct') or 0) >= 5
           or wd.states[k]['kind'] == 'great power']
    place_capitals(ax, P, wd, view, vip, labels=True, clip_geom=vis, symbols=False, land_px=lpx, retry_leader=True)
    later = [s_ for s_ in failed if not covered(s_)]
    f2 = label_states(P, wd, pxg, view, ids=later, outside=True, land=land, avoid=inset_cover,
                      dists=(0, 12, 24, 40, 60, 85), pair_caps=True) if later else []
    if f2:
        f2 = label_states(P, wd, pxg, view, ids=f2, outside=True, land=land, avoid=inset_cover,
                          dists=(0, 12, 24, 40, 60, 85, 120, 160, 210, 260))
    key_ids = [s_ for s_ in ids_all if not covered(s_) and wd.states[s_].get('relation') != 'neutral']
    place_capitals(ax, P, wd, view, key_ids, labels=True, clip_geom=vis, symbols=False, land_px=lpx, retry_leader=True)
    miss_cap = place_capitals(ax, P, wd, view, [s_ for s_ in ids_all if not covered(s_)], labels=True, min_pop=0,
                              always=(wd.focus,), clip_geom=vis, symbols=False, land_px=lpx, retry_leader=True)
    # bottom band: insets + key
    inset_missing = []
    index = []
    index += index_marks(ax, P, wd, pxg, f2, len(index) + 1, z=75)
    for ins, rp in in_views:
        iv, ipx, iland, fb = draw_inset(ax, wd, ins, wd.colour)
        f_in, _, P2, clipped_ = label_inset(ax, P, wd, iv, ipx, iland, fb, ins, scale=ins.get('label_scale', 0.92))
        inset_missing += f_in
        index += index_marks(ax, P2, wd, clipped_, f_in, len(index) + 1, z=75)
    key = Key('Key', width=cfg.get('world_key_w', 800))
    key.add('fill', wd.name(wd.focus) + ', the focus state', fc=cfg['focus_fill'], ec=cfg['focus_edge'], lw=2.4)
    key.add('fill', china_key(wd), fc=CHINA)
    key.add('fills', 'Other states, federations, confederacies', fcs=PALETTE[:5])
    key.add('fill', 'Stateless region or treaty reserve', fc=STATELESS)
    key.add('symbol', 'Capital (' + wd.states[wd.focus]['capital']['name'] + ': square)',
            fn=lambda a, x, y, z: (sym_capital(a, x - 22, y, z), sym_focus_capital(a, x + 22, y, z, r=11)))
    key.add('line', 'Area of an inset', color='#5d5a53', lw=1.6, dashes=(4, 3))
    left_edge = max([i_['frame'][0] + i_['frame'][2] for i_ in cfg['insets'] if i_['frame'][0] < W / 2] + [0]) + 50
    right_edge = min([i_['frame'][0] for i_ in cfg['insets'] if i_['frame'][0] >= W / 2] + [W]) - 50
    kx = left_edge
    ybot = key.draw(ax, P, kx, view.frame[1] - 20)
    nx = kx + key.width + 40
    nw = right_edge - nx
    yy = view.frame[1] - 34
    if len(index) <= 12:
        text(ax, nx, yy, 'This universe', S_KEYH, ha='left', va='top', z=86)
        yy -= 50
        for ln in _wrap(cfg.get('world_note', ''), S_KEYS(px=28), nw):
            text(ax, nx, yy, ln, S_KEYS(px=28), ha='left', va='top', z=86)
            yy -= 36
        yy -= 30
    if index:
        text(ax, nx, yy, 'Numbered on the map', S_KEYH(px=23, color=INK2), ha='left', va='top', z=86)
        yy -= 44
        rows_fit = max(1, int((yy - 96) // 34))
        ncol = max(1, math.ceil(len(index) / rows_fit))
        if ncol > 3:
            rows_fit = math.ceil(len(index) / 3); ncol = 3
        colw = nw / ncol
        for i, (n_, sid_) in enumerate(index):
            cx_ = nx + (i // rows_fit) * colw
            cy_ = yy - (i % rows_fit) * 34
            cap_ = (wd.states[sid_].get('capital') or {}).get('name')
            t_ = f"{n_}  {map_name(wd, sid_)}" + (f" · {cap_.split(' (')[0]}" if cap_ else '')
            text(ax, cx_, cy_, _fit(t_, S_KEYS(px=28, color=INK), colw - 16), S_KEYS(px=28, color=INK), ha='left',
                 va='top', z=86)
    else:
        text(ax, nx, yy, 'Most populous', S_KEYH(px=23, color=INK2), ha='left', va='top', z=86)
        yy -= 44
        top = sorted(wd.states.values(), key=lambda s_: -s_['population_m'])[:6]
        colw = nw / 2
        for i, s_ in enumerate(top):
            cx_ = nx + (i // 3) * colw
            cy_ = yy - (i % 3) * 36
            nm_ = map_name(wd, s_['id'])
            text(ax, cx_, cy_, nm_, S_KEYS(px=28, color=INK), ha='left', va='top', z=86)
            text(ax, cx_ + colw - 30, cy_, f"{s_['population_m']:,.0f} M", S_KEYS(px=28), ha='right', va='top', z=86)
    sb_y = ybot - 6 if ybot - 6 > 120 else 120
    scale_bar(ax, kx + 30, 150, 6371.0 / view.s, max_px=420, label_units='km (equator)')
    footer(ax, P, [f"Equal Earth, {abs(wc_lon0(wd)):.0f}°{'E' if wc_lon0(wd) >= 0 else 'W'}, 84°N to 58°S · Antarctic Treaty Zone below the frame",
                   "Base: Natural Earth (public domain); relief from public elevation data; data: the Four Suns world gazetteer"],
           x=kx, y=14, ha='left', width=right_edge - kx)
    print('world: unplaced main', f2, 'inset', inset_missing, 'cap', miss_cap, 'ocean', miss_oc + miss_sea)
    qc_report(P, 'world')
    save(fig, out)


def wc_lon0(wd):
    return wd.cfg['world']['lon0']


def index_size(idx, w=760):
    ncol = 1 if len(idx) <= 8 else 2
    w = w if ncol == 1 else 1100
    rows = math.ceil(len(idx) / ncol)
    return ncol, w, rows, 70 + 36 * rows


def index_spot(P, idx, w=760):
    """first free spot for the index panel along the bottom or the sides of the map, or None"""
    if not idx:
        return None
    ncol, w, rows, h = index_size(idx, w)
    cands = [(600, 40), (900, 40), (1400, 40), (2000, 40), (40, H - h - 300), (W - w - 40, H - h - 60)]
    cands += [(x_, y_) for y_ in range(40, H - h - 40, 60) for x_ in range(40, W - w - 40, 80)]
    land_ = getattr(P, 'land_px', None)
    best = None
    for x0, y0 in cands:
        r = box(x0, y0, x0 + w, y0 + h)
        if P.free(r):
            cov = r.intersection(land_).area / r.area if land_ is not None else 0
            if best is None or cov < best[0]:
                best = (cov, x0, y0)
            if cov < 0.02:
                break
    return (best[1], best[2]) if best else None


def index_fit(wd, idx, h):
    """columns and width an index panel needs to fit a given height (for a panel in the band)"""
    rows = max(1, int((h - 70) // 36))
    ncol = math.ceil(len(idx) / rows)
    rows = math.ceil(len(idx) / ncol)
    cw = max(S_KEYS(px=28).label(f"{n_}  {map_name(wd, s_)}").w for n_, s_ in idx) + 24
    return ncol, rows, int(56 + ncol * min(cw, 460))


def index_panel(ax, P, wd, idx, w=760, frame=None):
    """small panel listing numbered states, placed in the first free spot along the bottom or the sides
    (or in `frame` = (x0, y0, w, h) when the caller has reserved one)"""
    if not idx:
        return
    if frame is not None:
        x0, y0, w, h = frame
        ncol, rows, _ = index_fit(wd, idx, h)
    else:
        ncol, w, rows, h = index_size(idx, w)
        x0, y0 = index_spot(P, idx, w) or (600, 40)
    ax.add_patch(FancyBboxPatch((x0, y0), w, h, boxstyle='round,pad=0,rounding_size=14', fc='#ffffff', ec='#d6d1c6',
                                lw=1.5 * PT, zorder=85, alpha=0.95))
    P.add_rect(x0 - 6, y0 - 6, x0 + w + 6, y0 + h + 6, 'key')
    text(ax, x0 + 28, y0 + h - 26, 'Marked on the map' if any(not str(n_).isdigit() for n_, _ in idx) else 'Numbered on the map', S_KEYH(px=23, color=INK2), ha='left', va='top', z=86)
    cw = (w - 56) / ncol
    for i, (n_, sid_) in enumerate(idx):
        c_, r_ = divmod(i, rows)
        t_ = f"{n_}  {map_name(wd, sid_)}"
        text(ax, x0 + 28 + c_ * cw, y0 + h - 70 - r_ * 36, _fit(t_, S_KEYS(px=28, color=INK), cw - 16),
             S_KEYS(px=28, color=INK), ha='left', va='top', z=86)


def _mark(n, alpha):
    if not alpha:
        return str(n)
    s_ = ''
    n -= 1
    while True:
        s_ = chr(65 + n % 26) + s_
        n = n // 26 - 1
        if n < 0:
            return s_


def index_marks(ax, P, wd, pxg, ids, start, z=75, alpha=False, strict_leaders=False):
    """numbered marks for states with no room for a name; returns [(n, sid)] for the index"""
    out = []
    n = start
    for sid in ids:
        if sid not in pxg or pxg[sid].is_empty:
            continue
        main = max(_parts_poly(pxg[sid]), key=lambda p_: p_.area)
        c = shapely.ops.polylabel(main, tolerance=1.0) if main.area > 30 else main.centroid
        placed = None
        for strict in ((True, False) if strict_leaders else (False,)):   # strict: leaders cross no label
            for rr in (0, 18, 30, 44, 60, 80, 100, 125):
                for t_ in (np.linspace(0, 2 * math.pi, 12, endpoint=False) if rr else [0]):
                    x, y = c.x + rr * math.cos(t_), c.y + rr * math.sin(t_)
                    if P.free(Point(x, y).buffer(17)) and (not strict or not rr or
                                                           P.free(LineString([(c.x, c.y), (x, y)]).buffer(1.5))):
                        placed = (x, y, rr)
                        break
                if placed:
                    break
            if placed:
                break
        if not placed:
            continue
        x, y, rr = placed
        if rr:
            polyline(ax, [(c.x, c.y), (x, y)], '#2a2825', 1.6, z=z + P.zoff - 0.1)
        ax.add_patch(Circle((x, y), 15, fc='#ffffff', ec='#2a2825', lw=2.2 * PT, zorder=z + P.zoff))
        mk = _mark(n, alpha)
        text(ax, x, y, mk, Style(weight=800, px=20 if len(mk) < 2 else 17, color=INK, halo_w=0, floor=0),
             ha='center', va='center', z=z + P.zoff + 0.1)
        P.add(Point(x, y).buffer(17), f'idx:{sid}')
        out.append((mk, sid))
        n += 1
    return out


def china_key(wd):
    cid = wd.cfg.get('china_id', 'china')
    nm = wd.name(cid) if cid in wd.states else 'China'
    return nm   # one world per map: plain name, no cross-map legend text


def _in_ll(item, ll):
    return ll[0] <= item[1] <= ll[2] and ll[1] <= item[2] <= ll[3]



# ================================================================== MAP 2: home region
RIVER = '#6f97b3'
RAIL = '#3a3631'


def draw_rivers(ax, view, ll, max_rank=6, clipper=None, z=2.45, scale=1.0, names=None, P=None, label_style=None):
    bx = box(*ll)
    out = []
    for nm, rank, cla, g in G.load_rivers('10m'):
        if rank > max_rank or not g.intersects(bx):
            continue
        pg = view.geom(g.intersection(bx), simplify_px=0.6, clip=True)
        if pg.is_empty:
            continue
        lw = {0: 3.2, 1: 3.0, 2: 2.6, 3: 2.2, 4: 1.8, 5: 1.4, 6: 1.1}.get(rank, 1.0) * scale
        lines(ax, pg, RIVER, lw, z=z, clip=clipper)
        out.append((nm, rank, pg))
    return out


def label_lakes(P, view, ll, min_px_area=2500):
    st = Style(family=SERIF, style='italic', px=32, min_px=28, color='#3f6f93', halo_w=0, track=0.02)
    bx = box(*ll)
    for name, rank, lk in G.load_lakes('10m'):
        if not name or not lk.intersects(bx):
            continue
        g = view.geom(lk, simplify_px=0.5)
        if g.is_empty or g.area < min_px_area:
            continue
        nm = name if name.lower().startswith(('lake', 'lac', 'laguna', 'lago')) else name
        P.area(g, nm, st, 'lake:' + name, max_lines=2, need=0.97, max_angle=45)


def label_rivers(P, rivers, names, style, display=None):
    """name a few rivers along their longest pixel run (display: Natural Earth name -> in-world label)"""
    got = []
    display = display or {}
    for want in names:
        segs = []
        for nm, rank, pg in rivers:
            if nm == want:
                for l in getattr(pg, 'geoms', [pg]):
                    if l.geom_type == 'LineString':
                        segs.append(l)
        if not segs:
            continue
        merged = shapely.ops.linemerge(segs)
        parts = sorted(getattr(merged, 'geoms', [merged]), key=lambda l: -l.length)
        for l in parts[:3]:
            xy = G.chaikin(np.asarray(l.simplify(4).coords), 3)
            if P.along(xy, display.get(want, want), style, 'river:' + want, offset=style.px * 0.55, max_turn=35):
                got.append(want); break
    return got


def overland_routes(wd):
    """trade routes that run overland inside the home region (both ends on land)."""
    out = []
    for r in wd.W.get('trade_routes', []):
        if r['id'] in wd.cfg.get('overland_routes', []):
            out.append(r)
    return out


ROUTE_STATES = {}


def route_ll(r, states=None):
    """route waypoints: from (point, or the state's from_point / capital), via, to (point or state)."""
    states = states if states is not None else ROUTE_STATES

    def end(k, pk):
        if r.get(pk):
            return [tuple(r[pk])]
        v = r.get(k)
        if isinstance(v, (list, tuple)) and len(v) == 2 and isinstance(v[0], (int, float)):
            return [tuple(v)]
        if isinstance(v, str) and v in states and states[v].get('capital'):
            c = states[v]['capital']
            return [(c['lon'], c['lat'])]
        return []
    pts = end('from', 'from_point') + [tuple(p) for p in r.get('via', [])] + end('to', 'to_point')
    out = []
    for p in pts:
        if not out or (abs(out[-1][0] - p[0]) > 1e-6 or abs(out[-1][1] - p[1]) > 1e-6):
            out.append(p)
    return out


def is_focus_route(wd, r):
    if wd.focus in (r.get('from'), r.get('to')):
        return True
    pts = route_ll(r, wd.states)
    if not pts:
        return False
    fg = wd.geoms[wd.focus].buffer(0.6)
    return fg.contains(Point(*pts[0])) or fg.contains(Point(*pts[-1]))


def sym_scaled_city(ax, x, y, pop, z=70):
    r = 4.5 + 3.2 * math.sqrt(max(0.05, pop))
    ax.add_patch(Circle((x, y), r, fc='#2f2d29', ec='#ffffff', lw=1.8 * PT, zorder=z))
    return r


def map_region(wd, out):
    cfg = wd.cfg
    rc = cfg['region']
    fig, ax = new_canvas(OCEAN)
    P = Placer(ax)
    view = make_view(rc['proj'], (0, 0, W, H), rc['ll'])
    # nudge: fit the continent's height with margins
    view = G.View(view.proj, (0, 0, W, H), _bounds_of(view.proj, rc['ll']), scale=view.s * rc.get('zoom', 0.97))
    view.clip_ll = _ll_clip(rc['ll'], 0.6)
    el, ok, ext = G.dem_grid(view, 6, step=3)
    draw_bathymetry(ax, el, ok, ext, zorder=0.6)
    fills = dict(wd.colour)
    pxg, land = political_layers(ax, view, wd, fills, simplify_deg=0.004, simplify_px=0.5, lakes='10m',
                                 border_lw=1.8, coast_lw=1.2)
    lp = land_patch_clip(ax, land)
    sub_px = draw_subdivisions(ax, view, wd, lp, z=2.2)
    draw_relief(ax, view, 6, exag=5.5, alpha_dark=0.42, alpha_light=0.22, step=2, clipper=lp, zorder=2.25)
    rivers = draw_rivers(ax, view, rc['ll'], max_rank=rc.get('river_rank', 5), clipper=lp)
    for d, g in sub_px:
        lines(ax, g.boundary, '#4a3608', 2.4, z=2.55, dashes=(3.2, 2.2), clip=lp)
    lines(ax, pxg[wd.focus].boundary, wd.cfg['focus_edge'], 3.0, z=2.6)
    # overland corridors and sea lanes (labelled later, after the cities)
    route_px = []
    for r in overland_routes(wd):
        for xy in line_px_ll(view, route_ll(r)):
            draw_corridor(ax, xy, river='river' in r['id'])
            P.add(LineString(xy).buffer(5), 'route:' + r['id'])
            route_px.append((r, xy))
    for r in wd.W.get('trade_routes', []):
        if r['id'] in cfg.get('region_sea_routes', []):
            for xy in line_px_ll(view, route_ll(r), step=0.5):
                polyline(ax, xy, '#a8862c', 4.0, z=3.0, dashes=(6, 4))
                route_px.append((r, xy))
    # furniture
    tb = title_block(ax, P, 52, H - 46, f"{cfg['universe']} · regional map", rc['title'], rc.get('dek'), width=1050,
                     panel=bool(rc.get('title_panel', False)))
    hz = rc['heart']
    inset_w, inset_h = hz['frame'][2], hz['frame'][3]
    P.add_rect(hz['frame'][0] - 12, hz['frame'][1] - 12, hz['frame'][0] + inset_w + 12, hz['frame'][1] + inset_h + 66, 'inset')
    # heartland inset (+ its outline on the main map)
    rp = view.geom(ll_box_ring(*hz['ll']), clip=False)
    lines(ax, rp.boundary, '#4a4640', 1.8, z=30, dashes=(4, 3))
    draw_heart_inset(ax, P, wd, hz, sub_px)
    n_c = len(chart_rows(wd))
    ch_h = min(660, 150 + 46 * n_c + (48 * len(rc.get('chart_notes', [])) if rc.get('chart_notes') else 0))
    city_chart(ax, P, wd, rc.get('chart_frame', (2760, 110, 1040, ch_h)))
    # key
    key = Key('Key', width=720)
    key.add('fill', wd.name(wd.focus), fc=cfg['focus_fill'], ec=cfg['focus_edge'], lw=2.4)
    if wd.subdiv.get(wd.focus):
        key.add('fills', rc.get('subdiv_key', 'Subdivisions of ' + wd.name(wd.focus)),
                fcs=[subdiv_fill(wd, i, d) for i, d in enumerate(wd.subdiv.get(wd.focus, []))][:6])
        key.add('line', rc.get('subdiv_line', 'Internal boundary'), color='#4a3608', lw=2.4, dashes=(3.2, 2.2))
    key.add('fills', 'Neighbouring states', fcs=PALETTE[:5])
    key.add('symbol', f"Capital ({wd.states[wd.focus]['capital']['name']}: square) · city by size",
            fn=lambda a, x, y, z: (sym_focus_capital(a, x - 30, y, z, r=11), sym_capital(a, x + 6, y, z),
                                   sym_scaled_city(a, x + 36, y, 1.0, z=z)))
    key.add('symbol', 'Trunk rail and road corridor', fn=lambda a, x, y, z: draw_corridor(a, [(x - 40, y), (x + 40, y)], z=z))
    if any('river' in r['id'] for r in overland_routes(wd)):
        key.add('symbol', 'River freight road', fn=lambda a, x, y, z: draw_corridor(a, [(x - 40, y), (x + 40, y)], river=True, z=z))
    key.add('line', 'Sea lane', color='#a8862c', lw=4, dashes=(6, 4))
    key.add('line', 'River', color=RIVER, lw=2.4)
    if wd.provisional_subdiv and wd.subdiv.get(wd.focus):
        key.note('Internal boundaries are provisional until the gazetteer fixes them.')
    elif rc.get('key_note'):
        key.note(rc['key_note'])
    ky = key.height() + 120
    key.draw(ax, P, 46, ky)
    scale_bar(ax, 76, 70, view.km_per_px(), max_px=480, label_units='km', P=P)
    footer(ax, P, [f"{view.proj.name}. Relief: public elevation data (SRTM, GMTED) · base: Natural Earth.",
                   f"Data: the Four Suns world gazetteer. Natural Earth is public domain. {rc.get('foot', '')}"],
           halo='#ffffff', y=14)
    # cities: only states that belong to the region (main body in the frame) or overseas islands in it
    bx = box(*rc['ll'])
    ids = [k for k, g in pxg.items() if not g.intersection(box(0, 0, W, H)).is_empty
           and max(wd.geoms[k].geoms, key=lambda p: p.area).intersects(bx)]
    cities = []
    for sid in ids:
        for c in wd.cities(sid):
            x, y = view.xy(c['lon'], c['lat'])
            if 0 < x < W and 0 < y < H and not any(t_.split(':')[0] in ('title', 'inset', 'key', 'footer')
                                                     for t_ in P.hits(Point(x, y).buffer(4))):
                cities.append((sid, c, x, y))
    for sid, c, x, y in cities:
        if c['cap'] and sid == wd.focus:
            sym_focus_capital(ax, x, y, r=15)
            P.add(Point(x, y).buffer(20), f'sym:{sid}')
        elif c['cap']:
            sym_capital(ax, x, y, r=9.5)
            P.add(Point(x, y).buffer(12), f'sym:{sid}')
        else:
            rr = sym_scaled_city(ax, x, y, c['pop'])
            P.add(Point(x, y).buffer(rr + 2), f'sym:{sid}:{c["name"]}')
    def label_cities(sel):
        done = {r_['tag'] for r_ in P.log}
        for sid, c, x, y in sorted([t for t in cities if sel(t) and f'cap:{t[0]}:{t[1]["name"]}' not in done],
                                   key=lambda t: (t[0] != wd.focus, not t[1]['cap'], -(t[1]['pop'] or 0))):
            big = sid == wd.focus and c['cap']
            st = S_CAP(px=38 if big else 32 if c['cap'] else 30, weight=700 if big else 600 if c['cap'] else 500)
            r_ = P.point(x, y, c['name'], st, f'cap:{sid}:{c["name"]}', r=15 if big else 11,
                         order=['r', 'tr', 'br', 'l', 'tl', 'bl', 't', 'b'] if big else None,
                         ignore=(f'sym:{sid}', f'sym:{sid}:{c["name"]}'), max_lines=1,
                         dists=[0, 8, 16, 30, 45, 60] if sid == wd.focus else [0, 8, 16, 30],
                         leader_ignore=[f'sym:{sid}:{c["name"]}'])
            if r_ is None and os.environ.get('WK_DEBUG'):
                print('  DEBUG city', c['name'], P.hits(Point(x + 60, y).buffer(20)))
    # focus label before the city names, along its coast
    if cfg.get('focus_label_side'):
        coast_label(P, pxg[wd.focus], land, wd.name(wd.focus), S_GREAT(px=58, min_px=40, color=cfg['focus_ink'], track=0.16, halo_w=0), wd.focus, cfg['focus_label_side'], gap=cfg.get('focus_label_gap', 34))
    label_cities(lambda t: t[0] == wd.focus and t[1]['cap'])
    for d, g in sub_px:      # quarter names first: they are the point of this map
        st = Style(weight=700, style='italic', px=32, min_px=26, color=_darker(d.get('colour') or INK, 0.62),
                   track=0.12, caps=True, halo_w=0)
        if P.area(g, d['name'], st, 'suyu:' + d['name'], max_lines=1, need=0.95, max_angle=80) is None:
            # small quarters are named in the heartland inset instead
            P.area(g, d['name'], st(px=26, min_px=24), 'suyu:' + d['name'], max_lines=1, need=0.9, max_angle=80)
    label_cities(lambda t: (t[0] == wd.focus or t[1]['cap']) and not (t[0] == wd.focus and t[1]['cap']))
    # the region's largest cities (e.g. New York) are named before the state names can crowd them out
    big_m = rc.get('big_city_m')
    if big_m:
        label_cities(lambda t: not (t[0] == wd.focus or t[1]['cap']) and (t[1]['pop'] or 0) >= big_m)
    # states
    vis = box(0, 0, W, H)
    allc = {k: pxg[k].intersection(vis) for k in pxg if pxg[k].intersection(vis).area > 50}
    overseas = set()
    for k in allc:
        g = wd.geoms[k]
        if not max(g.geoms, key=lambda p: p.area).intersects(bx) and any(bx.contains(p) for p in g.geoms):
            overseas.add(k)
    lab_ids = [k for k in allc if (k in ids and allc[k].area > 0.15 * pxg[k].area) or k in overseas]
    lab_ids = [k for k in lab_ids if not any(r_['tag'] == k for r_ in P.log)]
    # small states named by number in the index panel rather than by a long leader across their neighbours
    by_num = [k for k in rc.get('index_states', []) if k in lab_ids]
    failed = label_states(P, wd, allc, view, ids=[k for k in lab_ids if k not in by_num], scale=1.15, outside=True,
                          land=land, overseas_ids=overseas, focus_px=50, max_angle=75, min_px=29) + by_num
    label_cities(lambda t: not (t[0] == wd.focus or t[1]['cap']))
    idx = []
    if failed:
        P.land_px = land
        idx = index_marks(ax, P, wd, allc, failed, 1, z=75, strict_leaders=bool(rc.get('index_states')))
    for r, xy in route_px:
        nm = r['name'].split(' (')[0]
        river = 'river' in r['id']
        st = Style(weight=700, px=25, color='#3f6f93' if river else '#7a5d16' if r['id'] in cfg.get('region_sea_routes', []) else RAIL,
                   halo='#ffffff' if not r['id'] in cfg.get('region_sea_routes', []) else OCEAN, halo_w=3.5,
                   style='italic' if r['id'] in cfg.get('region_sea_routes', []) else 'normal')
        P.along(xy, nm, st, 'rlabel:' + r['id'], offset=18, max_turn=30)
    label_rivers(P, rivers, rc.get('river_names', []), Style(family=SERIF, style='italic', px=26, color='#3f6f93',
                                                             halo=OCEAN, halo_w=3), display=rc.get('river_display'))
    label_lakes(P, view, rc['ll'])
    ocean_labels(P, view, rc.get('oceans', []), style=S_OCEAN(px=48), land=land)
    ocean_labels(P, view, rc.get('seas', []), style=S_SEA(px=32), land=land)
    index_panel(ax, P, wd, idx)    # last, so it takes a free spot and does not push out the ocean names
    print('region: unplaced', failed)
    qc_report(P, 'region')
    save(fig, out)


def _bounds_of(proj, ll):
    lo0, la0, lo1, la1 = ll
    lon = np.concatenate([np.linspace(lo0, lo1, 60), np.full(60, lo1), np.linspace(lo1, lo0, 60), np.full(60, lo0)])
    lat = np.concatenate([np.full(60, la0), np.linspace(la0, la1, 60), np.full(60, la1), np.linspace(la1, la0, 60)])
    X, Y = proj.fwd(lon, lat)
    return (X.min(), Y.min(), X.max(), Y.max())


def line_px_ll(view, pts, step=0.25):
    return G.line_px(view, pts, step=step, smooth=2)


def city_population_m(wd):
    C = wd.C or {}
    v = (C.get('canon_checks') or {}).get('total_pop_k')
    if v:
        return v / 1000
    v = (C.get('totals') or {}).get('population') or (C.get('figures') or {}).get('population_city')
    if v:
        return v / 1e6
    return sum(d.get('pop_k', 0) for d in C.get('districts', [])) / 1000 or None


def chart_rows(wd):
    """(label, millions, shared) rows of the city chart: the focus state's cities, plus the cities of any entity the
    world counts inside the focus (cfg region.chart_extra, e.g. the Haudenosaunee shared treaty port Tkaronto), sorted
    by population."""
    cs = wd.cities(wd.focus)
    cap = wd.states[wd.focus]['capital']['name']
    cpop = wd.states[wd.focus]['capital'].get('pop_m') or wd.cfg.get('capital_pop_m') or city_population_m(wd)
    rows = [(c['name'], c['pop'] if c['name'] != cap else (cpop or c['pop']), False) for c in cs
            if c['pop'] or c['name'] == cap]
    for ex in wd.cfg.get('region', {}).get('chart_extra', []):
        for c in wd.cities(ex['state']):
            if c['pop'] and (c['cap'] or not ex.get('capital_only', True)):
                rows.append((ex.get('label', c['name']), c['pop'], bool(ex.get('shared'))))
    return sorted(rows, key=lambda r: -r[1])


def city_chart(ax, P, wd, frame):
    """bar chart: the focus state's cities by population (largest first)."""
    x0, y0, w, h = frame
    cap = wd.states[wd.focus]['capital']['name']
    rows = chart_rows(wd)
    rc = wd.cfg.get('region', {})
    notes = rc.get('chart_notes', [])
    ax.add_patch(FancyBboxPatch((x0, y0), w, h, boxstyle='round,pad=0,rounding_size=14', fc='#ffffff', ec='#d6d1c6',
                                lw=1.5 * PT, zorder=85, alpha=0.94))
    P.add_rect(x0 - 6, y0 - 6, x0 + w + 6, y0 + h + 6, 'key')
    text(ax, x0 + 28, y0 + h - 30, rc.get('chart_title') or f"Cities of {wd.name(wd.focus)}, 2035", S_KEYH, ha='left',
         va='top', z=86)
    text(ax, x0 + 28, y0 + h - 72, 'Population, millions (city proper)', S_KEYS, ha='left', va='top', z=86)
    n = len(rows)
    note_h = 48 * len(notes)
    top = y0 + h - 130
    rh = min(54, (h - 160 - note_h) / max(1, n))
    vmax = max(r[1] for r in rows)
    lab_w = rc.get('chart_label_w', 290)
    bx0 = x0 + lab_w
    bw = w - lab_w - 110
    for i, (nm, v, shared) in enumerate(rows):
        yy = top - i * rh
        text(ax, bx0 - 16, yy - rh * 0.5, nm, S_KEY(px=27, weight=700 if nm == cap else 500), ha='right', va='center', z=86)
        L = bw * v / vmax
        fc = wd.cfg['focus_fill'] if nm != cap else wd.cfg['focus_edge']
        if shared:   # held with partners: hatched bar in the focus colour
            ax.add_patch(Rectangle((bx0, yy - rh * 0.78), L, rh * 0.56, fc='#ffffff', ec=fc, lw=1.6 * PT, hatch='////',
                                   zorder=86))
        else:
            ax.add_patch(Rectangle((bx0, yy - rh * 0.78), L, rh * 0.56, fc=fc, ec='none', zorder=86))
        text(ax, bx0 + L + 12, yy - rh * 0.5, f'{v:g}', S_KEYS(px=25), ha='left', va='center', z=86)
    for j, nt in enumerate(notes):
        text(ax, x0 + 28, y0 + 26 + (len(notes) - 1 - j) * 40, nt, S_KEYS(px=24), ha='left', va='bottom', z=86)


def draw_corridor(ax, xy, river=False, z=3.1, clip=None):
    if river:
        polyline(ax, xy, '#ffffff', 6.0, z=z, clip=clip)
        polyline(ax, xy, '#3f6f93', 3.4, z=z + 0.05, dashes=(2.6, 1.6), clip=clip)
    else:
        polyline(ax, xy, '#ffffff', 7.5, z=z, clip=clip)
        polyline(ax, xy, RAIL, 4.4, z=z + 0.05, clip=clip)
        polyline(ax, xy, '#ffffff', 1.6, z=z + 0.1, dashes=(4, 4), clip=clip)


def subdiv_fill(wd, i, d, mix=0.13):
    base = wd.cfg['focus_fill']
    if d.get('colour'):
        return _mix(base, d['colour'], mix)
    tints = [('#ffffff', 0.0), ('#ffffff', 0.22), ('#000000', 0.12), ('#ffffff', 0.4), ('#000000', 0.22)]
    c, t = tints[d.get('_tint', i) % len(tints)]
    return _mix(base, c, t)


def assign_tints(wd):
    divs = wd.subdiv.get(wd.focus, [])
    if not divs or all(d.get('colour') for d in divs):
        return
    gs = [d['geom'].buffer(0.02) for d in divs]
    for i, d in enumerate(divs):
        used = {divs[j].get('_tint') for j in range(len(divs)) if j != i and gs[i].intersects(gs[j])}
        d['_tint'] = next(k for k in range(10) if k not in used)


def draw_subdivisions(ax, view, wd, clipper, z=2.2, mix=0.13):
    out = []
    assign_tints(wd)
    for i, d in enumerate(wd.subdiv.get(wd.focus, [])):
        g = view.geom(d['geom'].simplify(0.003, preserve_topology=True), simplify_px=0.5)
        c = subdiv_fill(wd, i, d, mix)
        fill(ax, g, c, ec=c, lw=0.6, z=z, clip=clipper)
        out.append((d, g))
    return out


def _mix(a, b, t):
    ra, ga, ba = (int(a[i:i + 2], 16) for i in (1, 3, 5))
    rb, gb, bb = (int(b[i:i + 2], 16) for i in (1, 3, 5))
    return '#%02x%02x%02x' % (int(ra + (rb - ra) * t), int(ga + (gb - ga) * t), int(ba + (bb - ba) * t))


def draw_heart_inset(ax, P, wd, hz, sub_px_main):
    fr = hz['frame']
    z = 89
    inset_frame_only(ax, fr, hz['title'], z=z - 1)
    iv = make_view(('laea', (hz['ll'][0] + hz['ll'][2]) / 2, (hz['ll'][1] + hz['ll'][3]) / 2), fr, hz['ll'])
    cl = clip_rect(ax, fr)
    el, ok, ext = G.dem_grid(iv, 8, step=2)
    draw_bathymetry(ax, el, ok, ext, clipper=cl, zorder=z - 0.5)
    ipx, iland = political_layers(ax, iv, wd, wd.colour, simplify_deg=0.002, simplify_px=0.5, z=z, clipper=cl,
                                  border_lw=1.8, lakes='10m', focus_edge=True)
    lp = land_patch_clip(ax, iland)
    lp.set_clip_path(cl)
    draw_subdivisions(ax, iv, wd, lp, z=z + 0.15)
    # elevation tint for the high Andes (above 3,500 m) on the focus state
    hi = np.where((el > 3500) & ok, np.clip((el - 3500) / 2500, 0, 1), 0)
    rgba = np.zeros(el.shape + (4,), np.float32)
    rgba[..., :3] = np.array([1.0, 0.97, 0.88])
    rgba[..., 3] = hi * 0.28
    im = ax.imshow(rgba, extent=ext, origin='lower', zorder=z + 0.2, interpolation='bilinear')
    im.set_clip_path(lp)
    draw_relief(ax, iv, 8, exag=2.2, alpha_dark=0.45, alpha_light=0.25, step=2, clipper=lp, zorder=z + 0.25)
    rv = draw_rivers(ax, iv, hz['ll'], max_rank=8, clipper=lp, z=z + 0.3, scale=1.2)
    for d in wd.subdiv.get(wd.focus, []):
        g = iv.geom(d['geom'].simplify(0.002, preserve_topology=True), simplify_px=0.5)
        lines(ax, g.boundary, '#4a3608', 2.6, z=z + 0.4, dashes=(3.2, 2.2), clip=lp)
    frame_box = box(fr[0], fr[1], fr[0] + fr[2], fr[1] + fr[3])
    P2 = Placer(ax, frame=frame_box.buffer(-8), zoff=40)
    for r in overland_routes(wd):
        for xy in line_px_ll(iv, route_ll(r)):
            draw_corridor(ax, xy, river='river' in r['id'], z=z + 0.5, clip=cl)
    cities = []
    for sid in ipx:
        for c in wd.cities(sid):
            x, y = iv.xy(c['lon'], c['lat'])
            if frame_box.buffer(-14).contains(Point(x, y)):
                cities.append((sid, c, x, y))
    for sid, c, x, y in cities:
        if c['cap'] and sid == wd.focus:
            sym_focus_capital(ax, x, y, z=z + 40, r=15)
            P2.add(Point(x, y).buffer(20), f'sym:{sid}')
        elif c['cap']:
            sym_capital(ax, x, y, z=z + 40, r=9.5)
            P2.add(Point(x, y).buffer(12), f'sym:{sid}')
        else:
            rr = sym_scaled_city(ax, x, y, c['pop'], z=z + 40)
            P2.add(Point(x, y).buffer(rr + 2), f'sym:{sid}:{c["name"]}')
    for sid, c, x, y in sorted(cities, key=lambda t: (not t[1]['cap'], -(t[1]['pop'] or 0))):
        big = sid == wd.focus and c['cap']
        st = S_CAP(px=38 if big else 30, weight=700 if big else 500)
        P2.point(x, y, c['name'], st, f'cap:{sid}:{c["name"]}', r=20 if big else 12, max_lines=1,
                 ignore=(f'sym:{sid}', f'sym:{sid}:{c["name"]}'), dists=[0, 8, 16])
    for nm, lon, lat in hz.get('places', []):
        x, y = iv.xy(lon, lat)
        st = Style(family=SERIF, style='italic', px=28, color='#3f6f93' if 'Lake' in nm or 'Titicaca' in nm else INK2,
                   halo='#ffffff', halo_w=3)
        lab = st.label(nm)
        if P2.free(lab.boxes(x, y, 0, pad=4)):
            P2.put(lab, x, y, 0, st, 'place:' + nm)
    for d in wd.subdiv.get(wd.focus, []):
        g = iv.geom(d['geom'], simplify_px=0.5).intersection(frame_box)
        st = Style(weight=700, style='italic', px=36, min_px=26, color=_darker(d.get('colour') or INK, 0.62),
                   track=0.14, caps=True, halo_w=0)
        if P2.area(g, d['name'], st, 'suyu:' + d['name'], max_lines=1, need=0.93) is None and not g.is_empty:
            c_ = shapely.ops.polylabel(max(_parts_poly(g), key=lambda p_: p_.area), tolerance=1)
            P2.point(c_.x, c_.y, d['name'], st(px=28, halo='#ffffff', halo_w=4), 'suyu:' + d['name'], r=4,
                     dists=[0, 20, 40, 70, 100], anchor_dot=True)
    clipped = {k: ipx[k].intersection(frame_box) for k in ipx if ipx[k].intersection(frame_box).area > 400
               and k != wd.focus}
    label_states(P2, wd, clipped, iv, ids=list(clipped), scale=1.1, outside=False)
    ocean_labels(P2, iv, [('Pacific Ocean', hz['ll'][0] + 2.5, hz['ll'][1] + 2.2)], style=S_OCEAN(px=34), land=iland)
    scale_bar(ax, fr[0] + 24, fr[1] + 22, iv.km_per_px(), max_px=260, label_units='km')
    P.log.extend([dict(r, tag='inset:' + r['tag']) for r in P2.log])


# ================================================================== MAP 3: trade
NEUTRAL_LAND = '#e9e4d8'
TEAL = ['#d7ebe6', '#a9d3c9', '#74b5a8', '#3f8f82', '#1f6b60']
VOL_W = {'high': 10.0, 'medium': 6.5, 'low': 3.6}


def share_colour(v, vmax):
    if not v:
        return NEUTRAL_LAND
    t = math.sqrt(v / vmax)
    return TEAL[min(len(TEAL) - 1, int(t * (len(TEAL) - 0.01)))]


def world_band(view):
    """the free band under the world map: (x0, y0, x1, y1)"""
    return (0, 0, W, view.frame[1] - 4)


def label_selected(P, wd, pxg, view, ids, text_fn, style_fn, land, inside_only=False):
    miss = []
    for sid in ids:
        if sid not in pxg:
            continue
        txt = text_fn(sid)
        st = style_fn(sid)
        pg = pxg[sid]
        r = None
        if sid == wd.focus and wd.cfg.get('focus_label_side'):
            r = coast_label(P, pg, land, wd.name(sid), st(halo_w=0), sid, wd.cfg['focus_label_side'],
                            gap=wd.cfg.get('focus_label_gap', 34))
        if r is None:
            r = P.area(pg, txt, st, sid, max_lines=3, need=0.97)
        if r is None and not inside_only:
            main = max(_parts_poly(pg), key=lambda p_: p_.area)
            c = shapely.ops.polylabel(main, tolerance=1.0) if main.area > 30 else main.centroid
            r = P.point(c.x, c.y, txt, st(halo='#ffffff', halo_w=4, color=INK if _lum(st.color) > 0.6 else st.color),
                        sid, r=max(3.0, min(12.0, math.sqrt(main.area) / 3)),
                        dists=[0, 12, 24, 40, 60, 85, 120, 160, 210], penalty=land.difference(pg.buffer(2)),
                        anchor_dot=main.area < 400, max_lines=2)
        if r is None:
            miss.append(sid)
    return miss


def route_badge(ax, P, x, y, n, fc, z=75):
    ax.add_patch(Circle((x, y), 21, fc=fc, ec='#ffffff', lw=2.4 * PT, zorder=z))
    text(ax, x, y, str(n), Style(weight=800, px=27, color='#ffffff', halo_w=0, floor=0), ha='center', va='center', z=z + 1)
    P.add(Point(x, y).buffer(24), f'badge:{n}')


def map_trade(wd, out):
    cfg = wd.cfg
    fig, ax = new_canvas(PAPER)
    P = Placer(ax)
    view = world_view(wd)
    shares = {k: s_.get('trade_share_pct') for k, s_ in wd.states.items() if s_.get('trade_share_pct')}
    vmax = max(shares.values())
    fills = {}
    for k in wd.states:
        if k == wd.focus:
            fills[k] = cfg['focus_fill']
        elif k == cfg.get('china_id', 'china'):
            fills[k] = CHINA
        elif wd.states[k]['kind'] == 'stateless region':
            fills[k] = STATELESS
        else:
            fills[k] = share_colour(shares.get(k), vmax)
    pxg, land, gp = world_base(ax, P, wd, view, fills, border_lw=1.2)
    title_block(ax, P, 46, H - 40, f"{cfg['universe']} · economy", 'Trade lanes in 2035', None)
    P.add_rect(0, 0, W, view.frame[1] - 2, 'band')
    place_capitals(ax, P, wd, view, [wd.focus], labels=False)
    label_selected(P, wd, pxg, view, [wd.focus], lambda k: map_name(wd, k),
                   lambda k: S_GREAT(px=40, min_px=30, color=cfg['focus_ink']), land)
    # routes
    focus_routes = [r for r in wd.W['trade_routes'] if is_focus_route(wd, r)]
    other = [r for r in wd.W['trade_routes'] if r not in focus_routes]
    ordered = focus_routes + other
    rpx = []
    for i, r in enumerate(ordered, 1):
        col = '#8a6714' if r in focus_routes else '#5f6f7c'
        for xy in G.line_px(view, route_ll(r), step=1.0, smooth=2):
            polyline(ax, xy, '#ffffff', VOL_W[r['volume']] + 4, z=20, alpha=0.9)
            polyline(ax, xy, col, VOL_W[r['volume']], z=20.1)
            rpx.append((i, r, xy, col))
            P.add(LineString(xy).buffer(VOL_W[r['volume']] / 2 + 2), f'route:{r["id"]}')
    # end points
    for i, r, xy, col in rpx:
        for pt in (xy[0], xy[-1]):
            ax.add_patch(Circle(pt, 7, fc='#ffffff', ec=col, lw=2.6 * PT, zorder=21))
    # badges at the middle of each route's longest piece
    done = set()
    for i, r, xy, col in sorted(rpx, key=lambda t: -len(t[2])):
        if i in done:
            continue
        L = G_cum = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(xy, axis=0).T))])
        for frac in (0.5, 0.4, 0.6, 0.3, 0.7, 0.2, 0.8):
            j = int(np.searchsorted(L, L[-1] * frac))
            x, y = xy[min(j, len(xy) - 1)]
            if P.free(Point(x, y).buffer(22), ignore=tuple(f'route:{q["id"]}' for q in wd.W['trade_routes'])):
                route_badge(ax, P, x, y, i, col)
                done.add(i)
                break
    # capital symbols of partners and the focus
    ids_lab = sorted(shares, key=lambda k: -shares[k])
    ends = {r['to'] for r in other if isinstance(r['to'], str)} | {r['from'] for r in other if isinstance(r['from'], str)}
    ids_lab += [k for k in ends if k not in ids_lab and isinstance(k, str)]
    place_capitals(ax, P, wd, view, [k for k in ids_lab if k in pxg], labels=False)
    miss = label_selected(P, wd, pxg, view, ids_lab,
                          lambda k: map_name(wd, k) + (f"\n{shares[k]:g} %" if k in shares else ''),
                          lambda k: (S_GREAT(px=40, min_px=28, color=cfg['focus_ink']) if k == wd.focus else
                                     S_STATE(px=32, min_px=27, color='#ffffff' if _lum(fills[k]) < 0.5 else INK)),
                          land)
    ocean_labels(P, view, cfg['oceans'], land=land)
    # band: partner chart | key | lanes table
    by, bh = 84, view.frame[1] - 104
    ch_w = 1000
    partner_chart(ax, P, wd, shares, (40, by, ch_w, bh), fills)
    key = Key('Key', width=640)
    key.add('fill', wd.name(wd.focus), fc=cfg['focus_fill'], ec=cfg['focus_edge'], lw=2.4)
    key.add('fills', f"Partner's share of trade, {min(shares.values()):g} to {vmax:g} %", fcs=TEAL)
    key.add('fill', china_key(wd), fc=CHINA)
    key.add('width', 'Lane volume: low, medium, high', lws=[VOL_W['low'], VOL_W['medium'], VOL_W['high']],
            color='#8a6714')
    key.add('line', 'Lane of ' + wd.name(wd.focus), color='#8a6714', lw=6)
    key.add('line', 'Lane between other powers', color='#5f6f7c', lw=6)
    key.draw(ax, P, 40 + ch_w + 40, view.frame[1] - 20)
    footer(ax, P, [f"{view.proj.name}. Lanes follow the gazetteer's waypoints; widths show the gazetteer's volume class.",
                   "Data: the Four Suns world gazetteer: trade routes and partner shares."],
           x=40, y=12, ha='left')
    P.land_px = land
    idx = index_marks(ax, P, wd, pxg, miss, 1, z=75, alpha=True)
    lt_x = 40 + ch_w + 40 + 640 + 40
    lt_w = W - lt_x - 40
    if idx and index_spot(P, idx) is None:
        # no room on the map: the index shares the band with the lanes table
        _, _, iw = index_fit(wd, idx, bh)
        lt_w = max(lanes_table_width(wd, ordered), lt_w - iw - 40)
        iw = W - 40 - (lt_x + lt_w + 40)
        lanes_table(ax, P, wd, ordered, focus_routes, (lt_x, by, lt_w, bh))
        index_panel(ax, P, wd, idx, frame=(lt_x + lt_w + 40, by, iw, bh))
    else:
        lanes_table(ax, P, wd, ordered, focus_routes, (lt_x, by, lt_w, bh))
        index_panel(ax, P, wd, idx)
    print('trade: unplaced', miss)
    qc_report(P, 'trade')
    save(fig, out)


def partner_chart(ax, P, wd, shares, frame, fills):
    x0, y0, w, h = frame
    ax.add_patch(FancyBboxPatch((x0, y0), w, h, boxstyle='round,pad=0,rounding_size=14', fc='#ffffff', ec='#d6d1c6',
                                lw=1.5 * PT, zorder=85, alpha=0.95))
    P.add_rect(x0 - 6, y0 - 6, x0 + w + 6, y0 + h + 6, 'key')
    text(ax, x0 + 28, y0 + h - 28, f"Who {wd.name(wd.focus)} trades with", S_KEYH, ha='left', va='top', z=86)
    note = wd.cfg.get('trade_note', 'Partner shares of trade, per cent.')
    yy = y0 + h - 70
    for ln in _wrap(note, S_KEYS(px=23), w - 56):
        text(ax, x0 + 28, yy, ln, S_KEYS(px=23), ha='left', va='top', z=86)
        yy -= 30
    rows = sorted(shares.items(), key=lambda kv: -kv[1])
    top = yy - 14
    max_rows = 2 * max(1, int((top - y0 - 20) // 34))     # two columns at no less than 34 px a row
    if len(rows) > max_rows:
        # long tail: the largest partners one by one, the rest as one summed row (the map labels them all)
        keep = rows[:max_rows - 1]
        tail = rows[max_rows - 1:]
        rows = keep + [(('_others', len(tail)), round(sum(v for _, v in tail), 1))]
    n = len(rows)
    cols = 2 if n > 8 else 1
    per = math.ceil(n / cols)
    rh = min(46, (top - y0 - 20) / per)
    cw = (w - 56) / cols
    vmax = max(v for _, v in rows)
    st_n = S_KEY(px=24)

    def name_of(k):
        if isinstance(k, tuple):
            return f"Other partners ({k[1]})"
        return map_name(wd, k)
    # label column sized to the longest name in each column; bars share one scale across columns
    lws = []
    for c in range(cols):
        names = [name_of(k) for k, _ in rows[c * per:(c + 1) * per]]
        lws.append(min(300, max(140, max((st_n.label(t_).w for t_ in names), default=0) + 20)))
    bar_max = min(cw - lw_ - 70 for lw_ in lws)
    for i, (k, v) in enumerate(rows):
        c, r = divmod(i, per)
        cx = x0 + 28 + c * cw
        cy = top - r * rh
        lw_ = lws[c]
        nm_ = name_of(k)
        if st_n.label(nm_).w > lw_ - 10:
            nm_ = _fit(nm_, st_n, lw_ - 10)
        text(ax, cx + lw_ - 10, cy - rh * 0.5, nm_, st_n, ha='right', va='center', z=86)
        bw = bar_max * v / vmax
        fc_ = '#c9c4b8' if isinstance(k, tuple) else fills.get(k, TEAL[2])
        ax.add_patch(Rectangle((cx + lw_, cy - rh * 0.8), bw, rh * 0.6, fc=fc_, ec='#9aa7ae' if fc_ == TEAL[0] else 'none',
                               lw=1 * PT, zorder=86))
        text(ax, cx + lw_ + bw + 8, cy - rh * 0.5, f'{v:g}', S_KEYS(px=24), ha='left', va='center', z=86)


def lanes_table_width(wd, ordered):
    """width the lanes table needs to print every lane line in full"""
    st_n, st_g = S_KEY(px=23, weight=700), S_KEYS(px=22)
    w_ = 0
    for r in ordered:
        nm = r['name'].split(' (')[0]
        head = f"{nm} ({r['volume']}):"
        w_ = max(w_, st_n.label(head).w + 8 + st_g.label(', '.join(r.get('goods', [])[:5])).w)
    return int(w_ + 74 + 40)


def lanes_table(ax, P, wd, ordered, focus_routes, frame):
    x0, y0, w, h = frame
    ax.add_patch(FancyBboxPatch((x0, y0), w, h, boxstyle='round,pad=0,rounding_size=14', fc='#ffffff', ec='#d6d1c6',
                                lw=1.5 * PT, zorder=85, alpha=0.95))
    P.add_rect(x0 - 6, y0 - 6, x0 + w + 6, y0 + h + 6, 'key')
    text(ax, x0 + 28, y0 + h - 28, 'The lanes and what they carry', S_KEYH, ha='left', va='top', z=86)
    yy = y0 + h - 76
    st_n = S_KEY(px=23, weight=700)
    st_g = S_KEYS(px=22)
    n = len(ordered)
    rh = (yy - y0 - 16) / n
    for i, r in enumerate(ordered, 1):
        cy = yy - (i - 1) * rh
        col = '#8a6714' if r in focus_routes else '#5f6f7c'
        ax.add_patch(Circle((x0 + 44, cy - rh * 0.45), 14, fc=col, ec='none', zorder=86))
        text(ax, x0 + 44, cy - rh * 0.45, str(i), Style(weight=800, px=21, color='#ffffff', halo_w=0, floor=0), ha='center',
             va='center', z=87)
        nm = r['name'].split(' (')[0]
        goods = ', '.join(r.get('goods', [])[:5])
        line_ = f"{nm} ({r['volume']}): {goods}"
        lab = st_g.label(line_)
        while lab.w > w - 100 and len(line_) > 20:
            line_ = line_[:-4].rsplit(',', 1)[0] + '…' if ',' in line_[:-4] else line_[:-4] + '…'
            lab = st_g.label(line_)
        head, _, rest = line_.partition(':')
        lh, _ = text(ax, x0 + 74, cy - rh * 0.45, head + ':', st_n, ha='left', va='center', z=86)
        text(ax, x0 + 74 + lh.w + 8, cy - rh * 0.45, rest.strip(), st_g, ha='left', va='center', z=86)


# ================================================================== MAP 4: geopolitics
BLOC_COL = {}


def map_politics(wd, out):
    cfg = wd.cfg
    fig, ax = new_canvas(PAPER)
    P = Placer(ax)
    view = world_view(wd)
    cid = cfg.get('china_id', 'china')
    if cfg.get('blocs'):
        pal = dict(cfg['blocs'])
        byid = {a['id']: a for a in wd.W['alliances']}
        blocs = [byid[i] for i, _ in cfg['blocs'] if i in byid]
    else:
        blocs = [a for a in wd.W['alliances'] if a['kind'] in ('trade', 'defence') and len(a['members']) < 40]
        pal = cfg.get('bloc_colours', {})
    member, assoc = {}, {}
    for a in blocs:
        for m in a['members']:
            member.setdefault(m, a['id'])
        for k in ('associates', 'observers', 'dialogue_partners'):
            for m in a.get(k, []):
                assoc.setdefault(m, a['id'])
    fills, hatch = {}, {}
    for k, s_ in wd.states.items():
        if k == wd.focus:
            fills[k] = cfg['focus_fill']
        elif k == cid:
            fills[k] = CHINA
        elif s_['kind'] == 'stateless region':
            fills[k] = STATELESS
        elif k in member:
            fills[k] = pal.get(member[k], '#cccccc')
        else:
            fills[k] = NEUTRAL_LAND
        if k in assoc and k not in member and k != cid:
            hatch[k] = ('////', _darker(pal.get(assoc[k], '#999999'), 0.85))
        elif k in assoc and k == cid:
            hatch[k] = ('////', '#f0c6a8')
    pxg, land, gp = world_base(ax, P, wd, view, fills, hatch=hatch, border_lw=1.2)
    # relation outlines (inner)
    for k, s_ in wd.states.items():
        rc_ = REL_COL.get(s_.get('relation'))
        if rc_ and k in pxg and s_.get('relation') not in ('neutral',):
            inner = pxg[k].buffer(-2.2)
            lines(ax, inner.boundary if not inner.is_empty else pxg[k].boundary, rc_, 4.2, z=2.7)
    title_block(ax, P, 46, H - 40, f"{cfg['universe']} · geopolitics", 'Blocs, treaties and flashpoints', None)
    P.add_rect(0, 0, W, view.frame[1] - 2, 'band')
    place_capitals(ax, P, wd, view, [wd.focus], labels=False)
    label_selected(P, wd, pxg, view, [wd.focus], lambda k: map_name(wd, k),
                   lambda k: S_GREAT(px=40, min_px=30, color=cfg['focus_ink']), land)
    focus_lab = unary_union([g_ for g_, t_ in P.obs if t_ == wd.focus] or [Point(-99, -99)]).buffer(4)
    # treaty cords of the focus state
    qx, qy = view.xy(wd.states[wd.focus]['capital']['lon'], wd.states[wd.focus]['capital']['lat'])
    for a in wd.W['alliances']:
      if a['kind'] == 'treaty' and 2 <= len(a['members']) <= 8 and wd.focus in a['members']:
        for other in [m for m in a['members'] if m != wd.focus and m in wd.states and wd.states[m].get('capital')]:
                c = wd.states[other]['capital']
                xy = G.line_px(view, [(wd.states[wd.focus]['capital']['lon'], wd.states[wd.focus]['capital']['lat']),
                                      (c['lon'], c['lat'])], step=0.5, smooth=0)[0]
                # bow the cord
                p0, p1 = xy[0], xy[-1]
                mid = (p0 + p1) / 2 + np.array([-(p1 - p0)[1], (p1 - p0)[0]]) * 0.18
                t = np.linspace(0, 1, 40)[:, None]
                curve = (1 - t) ** 2 * p0 + 2 * (1 - t) * t * mid + t ** 2 * p1
                polyline(ax, curve, '#ffffff', 7, z=22)
                polyline(ax, curve, '#3f7d4e', 3.6, z=22.1, dashes=(1.2, 1.6))
                P.add(LineString(curve).buffer(4), 'cord:' + a['id'])
    # flashpoints
    fl = wd.W.get('flashpoints', [])
    fl_pts = []
    for i, f in enumerate(fl, 1):
        x0_, y0_ = view.xy(f['lon'], f['lat'])
        x, y = x0_, y0_
        # nudge away from earlier markers and off the focus name (rings of candidates), keep a tick to the true spot
        def ok_(px_, py_):
            return all(math.hypot(px_ - a, py_ - b) > 44 for a, b, _ in fl_pts) and \
                not focus_lab.intersects(Point(px_, py_).buffer(19))
        if not ok_(x, y):
            done_ = False
            for rr_ in (44, 60, 76, 92, 110, 130):
                for t_ in np.linspace(0, 2 * math.pi, 16, endpoint=False):
                    cx_, cy_ = x0_ + rr_ * math.cos(t_), y0_ + rr_ * math.sin(t_)
                    if ok_(cx_, cy_):
                        x, y, done_ = cx_, cy_, True
                        break
                if done_:
                    break
            polyline(ax, [(x0_, y0_), (x, y)], '#b8322a', 2.0, z=71)
            ax.add_patch(Circle((x0_, y0_), 4, fc='#b8322a', ec='none', zorder=71))
        fl_pts.append((x, y, i))
    # military bases
    for m in wd.W.get('military', []):
        rc_ = '#2a2825' if m['state'] == wd.focus else REL_COL.get(wd.states[m['state']].get('relation'), '#555555')
        if m['state'] == wd.focus:
            rc_ = cfg['focus_edge']
        for b in m.get('bases', []):
            x, y = view.xy(b['lon'], b['lat'])
            if any(math.hypot(x - a, y - c) < 22 for a, c, _ in fl_pts):
                continue
            sym_base(ax, x, y, r=6.5, fc=rc_)
            P.add(Point(x, y).buffer(9), 'base')
    for x, y, i in fl_pts:
        sym_flash(ax, x, y, r=17, n=i)
        P.add(Point(x, y).buffer(23), f'flash:{i}')
    place_capitals(ax, P, wd, view, [wd.focus], labels=True)
    # labels: blocs' members and every state with a relation
    rel_ids = [k for k, s_ in wd.states.items() if s_.get('relation') not in ('neutral', 'self', None) and k in pxg]
    big = [k for k, s_ in wd.states.items() if s_['kind'] == 'great power' and k in pxg and k not in rel_ids]
    rel_word = {'ally': 'ally', 'partner': 'partner', 'rival': 'rival', 'hostile': 'hostile', 'self': ''}

    def txt(k):
        r_ = wd.states[k].get('relation')
        return map_name(wd, k) + (f"\n{rel_word.get(r_, '')}" if r_ and r_ not in ('self', 'neutral') else '')

    def sty(k):
        if k == wd.focus:
            return S_GREAT(px=40, min_px=28, color=cfg['focus_ink'])
        c_ = '#ffffff' if _lum(fills[k]) < 0.5 else INK
        return S_STATE(px=30, min_px=26, color=c_)
    miss = label_selected(P, wd, pxg, view, rel_ids + big, txt, sty, land)
    others = [k for k in pxg if k not in rel_ids + big + [wd.focus] and k in member]
    label_selected(P, wd, pxg, view, sorted(others, key=lambda k: -pxg[k].area), lambda k: map_name(wd, k),
                   lambda k: S_STATE(px=27, min_px=26, color='#ffffff' if _lum(fills[k]) < 0.5 else INK2), land,
                   inside_only=True)
    ocean_labels(P, view, cfg['oceans'], land=land)
    # band: flashpoints | key | postures
    by, bh = 84, view.frame[1] - 104
    fw = 1380
    flash_list(ax, P, fl, (40, by, fw, bh))
    key = Key('Key', width=1060, cols=2)
    key.add('fill', wd.name(wd.focus), fc=cfg['focus_fill'], ec=cfg['focus_edge'], lw=2.4)
    for a in blocs:
        if a['id'] in pal:
            key.add('fill', a['name'].split(' (')[0] + f" ({len(a['members'])})", fc=pal[a['id']])
    key.add('fill', 'Associate, observer or dialogue partner', fc='#ffffff', ec='#8a8a8a', hatch='////')
    key.add('fill', china_key(wd), fc=CHINA)
    key.add('symbol', 'Relation to ' + wd.name(wd.focus) + ': ally, partner, rival',
            fn=lambda a_, x, y, z: [a_.add_patch(Rectangle((x - 40 + i * 28, y - 11), 22, 22, fc='none', ec=c_,
                                                        lw=4 * PT, zorder=z)) for i, c_ in
                                    enumerate([REL_COL['ally'], REL_COL['partner'], REL_COL['rival']])])
    key.add('symbol', cfg.get('cord_label', 'Treaty with ' + map_name(wd, wd.focus)),
            fn=lambda a_, x, y, z: polyline(a_, [(x - 40, y), (x + 40, y)], '#3f7d4e', 3.6, z=z, dashes=(1.2, 1.6)))
    key.add('symbol', 'Flashpoint (numbered) · military base',
            fn=lambda a_, x, y, z: (sym_flash(a_, x - 18, y, z=z, r=13, n=1), sym_base(a_, x + 28, y, z=z, r=7)))
    key.draw(ax, P, 40 + fw + 40, view.frame[1] - 20)
    posture_list(ax, P, wd, (40 + fw + 40 + 1060 + 40, by, W - (40 + fw + 40 + 1060 + 40) - 40, bh))
    big_tr = [a['name'].split(' (')[0] for a in wd.W['alliances'] if len(a['members']) >= 40]
    footer(ax, P, [f"{view.proj.name}." + (f" Not shown: {', '.join(big_tr)} ({'seats every state' if any(len(a['members']) >= len(wd.states) - 5 for a in wd.W['alliances']) else 'a continental body'})." if big_tr else ''),
                   "Data: the Four Suns world gazetteer: alliances, flashpoints, military."],
           x=40, y=12, ha='left')
    P.land_px = land
    idx = index_marks(ax, P, wd, pxg, miss, 1, z=75, alpha=True)
    index_panel(ax, P, wd, idx)
    print('politics: unplaced', miss)
    qc_report(P, 'politics')
    save(fig, out)


def _gloss_free(t):
    """one-line legend text: drop parenthetical glosses (editorial notes, asides) and a dangling '('"""
    import re
    t = re.sub(r'\s*\([^()]*\)', '', t)
    return t.split(' (')[0].strip()


def _fit(t, st, w):
    lab = st.label(t)
    if lab.w <= w:
        return t
    while len(t) > 8 and st.label(t + '…').w > w:
        t = t[:-1]
    return t.rstrip(' ,;:(') + '…'


def flash_list(ax, P, fl, frame):
    x0, y0, w, h = frame
    ax.add_patch(FancyBboxPatch((x0, y0), w, h, boxstyle='round,pad=0,rounding_size=14', fc='#ffffff', ec='#d6d1c6',
                                lw=1.5 * PT, zorder=85, alpha=0.95))
    P.add_rect(x0 - 6, y0 - 6, x0 + w + 6, y0 + h + 6, 'key')
    text(ax, x0 + 28, y0 + h - 28, 'Flashpoints', S_KEYH, ha='left', va='top', z=86)
    n = len(fl)
    top = y0 + h - 84
    rh = 78
    per = max(1, int((top - y0 - 10) // rh))
    cols = math.ceil(n / per)
    cw = (w - 56) / cols
    for i, f in enumerate(fl, 1):
        c, r = divmod(i - 1, per)
        cx = x0 + 28 + c * cw
        cy = top - r * rh
        sym_flash(ax, cx + 16, cy - 16, z=86, r=16, n=i)
        nm = _gloss_free(f['name'].split(':')[0])
        text(ax, cx + 42, cy - 2, _fit(nm, S_KEY(px=29, weight=700), cw - 56), S_KEY(px=29, weight=700), ha='left',
             va='top', z=86)
        note = _gloss_free(f.get('note', '').split(';')[0])
        text(ax, cx + 42, cy - 38, _fit(note, S_KEYS(px=28), cw - 56), S_KEYS(px=28), ha='left', va='top', z=86)


def posture_list(ax, P, wd, frame):
    x0, y0, w, h = frame
    ax.add_patch(FancyBboxPatch((x0, y0), w, h, boxstyle='round,pad=0,rounding_size=14', fc='#ffffff', ec='#d6d1c6',
                                lw=1.5 * PT, zorder=85, alpha=0.95))
    P.add_rect(x0 - 6, y0 - 6, x0 + w + 6, y0 + h + 6, 'key')
    text(ax, x0 + 28, y0 + h - 28, 'Military posture', S_KEYH, ha='left', va='top', z=86)
    ms = wd.W.get('military', [])
    top = y0 + h - 78
    rh = (top - y0 - 10) / max(1, len(ms))
    for i, m in enumerate(ms):
        cy = top - i * rh
        nm = wd.name(m['state'])
        post = _gloss_free(m['posture'].split(';')[0].split(':')[0])
        lab, _ = text(ax, x0 + 28, cy, nm + ':', S_KEY(px=22, weight=700), ha='left', va='top', z=86)
        rest = post
        st = S_KEYS(px=21)
        avail = w - 56 - lab.w - 10
        while st.label(rest).w > avail and len(rest) > 10:
            rest = rest[:-5].rsplit(' ', 1)[0] + '…'
        text(ax, x0 + 28 + lab.w + 10, cy - 1, rest, st, ha='left', va='top', z=86)


# ================================================================== MAP 5: the capital
USE_COL = {'housing': '#eebd8f', 'mixed': '#e59a6b', 'civic': '#a58bc4', 'industry': '#a7aeb6', 'sacred': '#d9b13f',
           'park': '#a6cd92', 'farm': '#d3e2a4', 'port': '#a3bdb3'}
USE_LABEL = {'housing': 'Housing', 'mixed': 'Mixed: housing, work, markets', 'civic': 'Civic and state',
             'industry': 'Freight, stores, industry', 'sacred': 'Sacred', 'park': 'Park', 'farm': 'Farmland',
             'port': 'Port'}
WATER = '#8dbbd9'
WATER_EDGE = '#4f87ad'


def city_view(wd, frame=(0, 0, W, H), pad_km=1.6, ll=None, scale=None):
    C = wd.C
    proj = G.LocalTM(C['centre']['lon'], C['centre']['lat'])
    if ll is None:
        u = unary_union([Polygon(d['ring']) for d in C['districts']])
        pts = [(l['lon'], l['lat']) for l in C['landmarks'] if not l.get('outside_plan') or
               u.distance(Point(l['lon'], l['lat'])) < 0.08]
        xs = [u.bounds[0], u.bounds[2]] + [p[0] for p in pts]
        ys = [u.bounds[1], u.bounds[3]] + [p[1] for p in pts]
        ll = (min(xs), min(ys), max(xs), max(ys))
    X, Y = proj.fwd(np.array([ll[0], ll[2], ll[0], ll[2]]), np.array([ll[1], ll[1], ll[3], ll[3]]))
    b = (X.min() - pad_km, Y.min() - pad_km, X.max() + pad_km, Y.max() + pad_km)
    v = G.View(proj, frame, b, scale)
    return v


def terrain(ax, view, z, step=2, clip=None, zorder=0.5, contours=True, special=None, tint=True, frame=None,
            label_contours=True, P=None, alpha=1.0, valid_min=-50.0, shade=1.0):
    el, ok, ext = G.dem_grid(view, min(z, 15), step=step, frame=frame)
    el = _fill_voids(el, valid_min)
    if tint:
        lo, hi = float(np.percentile(el, 3)), float(np.percentile(el, 99.5))
        hi = max(hi, lo + 60)
        cols = [(0.925, 0.914, 0.875), (0.918, 0.902, 0.851), (0.886, 0.863, 0.800), (0.835, 0.808, 0.741),
                (0.792, 0.765, 0.706)]
        stops = [(lo + (hi - lo) * f, c) for f, c in zip((0, 0.2, 0.45, 0.7, 1.0), cols)]
        if hi > 5200:
            stops.append((max(hi, 5600), (0.95, 0.95, 0.95)))
        e = np.clip(el, stops[0][0], stops[-1][0])
        rgb = np.zeros(el.shape + (3,), np.float32)
        for (e0, c0), (e1, c1) in zip(stops[:-1], stops[1:]):
            m = (e >= e0) & (e <= e1)
            t = ((e - e0) / (e1 - e0))[m][:, None]
            rgb[m] = np.array(c0) * (1 - t) + np.array(c1) * t
        if lo < 50:      # coastal city: the sea is water, not low land
            sea = el <= 0.5
            rgb[sea] = np.array([int(OCEAN[i:i + 2], 16) / 255 for i in (1, 3, 5)])
        im = ax.imshow(np.dstack([rgb, np.full(el.shape, alpha, np.float32)]), extent=ext, origin='lower',
                       zorder=zorder, interpolation='bilinear')
        if clip is not None:
            im.set_clip_path(clip)
    km = view.km_per_px()
    rng = float(np.percentile(el, 99) - np.percentile(el, 1))
    exg = 1.0 if rng > 600 else 2.5 if rng > 150 else 6.0
    hs = G.hillshade(_smooth(el, 2), km * 1000 * step, exag=exg)
    flat = math.sin(math.radians(45))
    dark = np.clip((flat - hs) / flat, 0, 1) ** 0.9
    light = np.clip((hs - flat) / (1 - flat), 0, 1)
    for col, a_, amt in (((0.20, 0.17, 0.13), dark, 0.40 * shade), ((1, 1, 1), light, 0.26 * shade)):
        rgba = np.zeros(el.shape + (4,), np.float32)
        rgba[..., :3] = col
        rgba[..., 3] = a_ * amt
        im = ax.imshow(rgba, extent=ext, origin='lower', zorder=zorder + 0.05, interpolation='bilinear')
        if clip is not None:
            im.set_clip_path(clip)
    if contours:
        xs = np.linspace(ext[0], ext[1], el.shape[1]); ys = np.linspace(ext[2], ext[3], el.shape[0])
    return el, ext


def _fill_voids(el, lo):
    """replace DEM voids / spikes below `lo` m by the mean of valid neighbours (iterative)."""
    bad = el < lo
    if not bad.any() or bad.all():
        return el
    a = np.where(bad, np.nan, el).astype(np.float32)
    for _ in range(40):
        if not np.isnan(a).any():
            break
        p = np.pad(a, 1, mode='edge')
        nb = np.stack([p[:-2, 1:-1], p[2:, 1:-1], p[1:-1, :-2], p[1:-1, 2:]])
        m = np.nanmean(np.where(np.isnan(nb), np.nan, nb), axis=0)
        a = np.where(np.isnan(a), m, a)
    return np.where(np.isnan(a), np.nanmedian(a), a)


def _smooth(a, k=2):
    """box blur (no scipy): k passes of a 3x3 mean"""
    a = a.astype(np.float32)
    for _ in range(k):
        p = np.pad(a, 1, mode='edge')
        a = (p[:-2, :-2] + p[:-2, 1:-1] + p[:-2, 2:] + p[1:-1, :-2] + p[1:-1, 1:-1] + p[1:-1, 2:] + p[2:, :-2] +
             p[2:, 1:-1] + p[2:, 2:]) / 9.0
    return a


def draw_contours(ax, el, ext, interval=100, index=500, zorder=0.7, clip=None, special=None, color='#8c7a5f'):
    xs = np.linspace(ext[0], ext[1], el.shape[1]); ys = np.linspace(ext[2], ext[3], el.shape[0])
    sm = _smooth(el, 3)
    lo, hi = math.floor(np.nanmin(sm) / interval) * interval, math.ceil(np.nanmax(sm) / interval) * interval
    levels = [l for l in range(int(lo), int(hi) + 1, interval) if l % index]
    idx = [l for l in range(int(lo), int(hi) + 1, interval) if l % index == 0]
    c1 = ax.contour(xs, ys, sm, levels=levels, colors=color, linewidths=0.9 * PT, alpha=0.55, zorder=zorder)
    c2 = ax.contour(xs, ys, sm, levels=idx, colors=color, linewidths=1.8 * PT, alpha=0.75, zorder=zorder)
    out = [c1, c2]
    if special:
        lev, col, lw_ = special
        c3 = ax.contour(xs, ys, sm, levels=[lev], colors=col, linewidths=lw_ * PT, zorder=zorder + 0.1,
                        linestyles='--')
        out.append(c3)
    if clip is not None:
        for c in out:
            c.set_clip_path(clip)
    return sm, xs, ys, c2


def contour_paths(cs):
    """pixel polylines of a contour set, by level"""
    out = []
    for lev, segs in zip(cs.levels, cs.allsegs):
        for sg in segs:
            if len(sg) > 20:
                out.append((lev, sg))
    return out


def pick_corner(occupied, w, h, cands, avoid=None):
    """first candidate rectangle with the least overlap with `occupied` (pixel geometry)."""
    best = None
    for (x, y) in cands:
        b = box(x, y, x + w, y + h)
        ov = b.intersection(occupied).area if occupied is not None else 0
        if avoid is not None:
            ov += sum(b.intersection(a).area for a in avoid) * 10
        if best is None or ov < best[0]:
            best = (ov, x, y)
    return best[1], best[2]


def lm_symbol(ax, x, y, l, z=60, s=1.0):
    k = (l.get('kind') or '').lower()
    nm = l['name']
    if 'sacred zone' in k:
        ax.add_patch(RegularPolygon((x, y), 4, radius=11 * s, fc='#d9b13f', ec='#5a4410', lw=2 * PT, zorder=z))
    elif 'elevation' in k or 'apu' in k:
        ax.add_patch(RegularPolygon((x, y), 3, radius=12 * s, fc='#6b5a45', ec='#ffffff', lw=1.6 * PT, zorder=z))
    elif 'plaza' in k or 'square' in k:
        ax.add_patch(Rectangle((x - 8 * s, y - 8 * s), 16 * s, 16 * s, fc='#ffffff', ec='#2a2825', lw=2 * PT, zorder=z))
    elif 'terminus' in k or 'interchange' in k or 'mast' in k or 'yards' in k:
        ax.add_patch(Circle((x, y), 9 * s, fc='#ffffff', ec='#7a2638', lw=3 * PT, zorder=z))
    elif 'protected' in k or 'huaca' in k or 'wari' in k or 'terraces' in k or 'gardens' in k:
        ax.add_patch(RegularPolygon((x, y), 4, radius=9 * s, orientation=math.pi / 4, fc='#5d7f4a', ec='#ffffff',
                                    lw=1.6 * PT, zorder=z))
    else:
        ax.add_patch(Circle((x, y), 7 * s, fc='#2a2825', ec='#ffffff', lw=1.8 * PT, zorder=z))


def area_two(P, poly, name, stats, st1, st2, tag, need=0.97, z=60, sizes=None):
    """district label: a name line and a smaller stats line, kept together inside the shape."""
    poly = poly.buffer(0)
    main = max(_parts_poly(poly), key=lambda p_: p_.area)
    from wklabel import _interior_points
    pts = _interior_points(main)
    try:
        vc = shapely.ops.polylabel(main, tolerance=2)
        vc = (vc.x, vc.y)
    except Exception:
        vc = (main.centroid.x, main.centroid.y)
    for k in (sizes or [1.0, 0.9, 0.8]):
        for ls in splits(name, 2):
            l1 = st1.label(name, px=st1.px * k, lines=ls)
            l2 = st2.label(stats, px=st2.px * k)
            hh = l1.h + l2.h + 6 * k
            best = None
            for (x, y, d) in pts:
                y1 = y + hh / 2 - l1.h / 2
                y2 = y - hh / 2 + l2.h / 2
                b1 = l1.boxes(x, y1, 0); b2 = l2.boxes(x, y2, 0)
                u = unary_union([b1, b2])
                if u.difference(poly).area > (1 - need) * u.area:
                    continue
                if not P.free(u.buffer(st1.px * 0.15)):
                    continue
                sc = min(d, hh) - 0.1 * math.hypot(x - vc[0], y - vc[1]) - 8 * (len(ls) - 1)
                if best is None or sc > best[0]:
                    best = (sc, x, y1, y2)
            if best:
                _, x, y1, y2 = best
                P.put(l1, x, y1, 0, st1, tag, z=z, kind='area')
                P.put(l2, x, y2, 0, st2, tag + ':stats', z=z, kind='area')
                return True
    return False


def map_city(wd, out):
    cfg, C = wd.cfg, wd.C
    fig, ax = new_canvas(PAPER)
    P = Placer(ax)
    view = city_view(wd)
    full = Rectangle((0, 0), W, H, fc='none', ec='none'); ax.add_patch(full)
    el, ext = terrain(ax, view, 14, step=2, contours=False)
    rng = float(np.percentile(el, 99) - np.percentile(el, 1))
    ci = 5 if rng < 80 else 10 if rng < 200 else 25 if rng < 500 else 50 if rng < 1200 else 100
    cidx_every = ci * 5
    terr = cfg.get('city_terrace_m')
    sm, xs, ys, cidx = draw_contours(ax, el, ext, interval=ci, index=cidx_every, zorder=0.7,
                                     special=(terr, '#9c3b2c', 2.6) if terr else None)
    # open land, structures, greenways (when the plan has them)
    OPEN_COL = {'farm': '#dfe6b8', 'park': '#bfd9a6', 'forest': '#a9c99a', 'chinampa': '#cfe3a8', 'hills': '#e3dccb'}
    for o in C.get('open_land', []):
        u_ = (o.get('use') or '').lower()
        col = next((v for k, v in OPEN_COL.items() if k in u_), '#dde3c8')
        fill(ax, view.geom(Polygon(o['ring']), simplify_px=0.3), col, ec='#ffffff', lw=1.2, z=1.6, alpha=0.75)
    for g_ in C.get('greenways', []):
        gl = view.geom(LineString(g_['path']), clip=False)
        wpx = max(6.0, (g_.get('width_m') or 150) / 1000 / view.km_per_px())
        fill(ax, gl.buffer(wpx / 2), '#a6cd92', ec='none', z=2.15, alpha=0.9)
    # districts
    dist_px = []
    for d in C['districts']:
        g = view.geom(Polygon(d['ring']), simplify_px=0.3)
        col = USE_COL.get(d['use'], '#dddddd')
        fill(ax, g, col, ec='#ffffff', lw=2.4, z=2, alpha=0.86)
        dist_px.append((d, g))
    built = unary_union([g for _, g in dist_px])
    lines(ax, built.boundary, '#6b5b45', 2.2, z=2.3)
    # water
    for w_ in C.get('water', []):
        g = view.geom(Polygon(w_['ring']), simplify_px=0.2)
        fill(ax, g, WATER, ec=WATER_EDGE, lw=1.4, z=2.6)
    struct_px = []
    for st_ in C.get('structures', []):
        gl = view.geom(LineString(st_['path']), clip=False)
        for l_ in getattr(gl, 'geoms', [gl]):
            xy_ = np.asarray(l_.coords)
            polyline(ax, xy_, '#ffffff', 7.0, z=2.7)
            polyline(ax, xy_, '#5b544b', 3.6, z=2.72)
            struct_px.append((st_, xy_))
    # sacred zone
    sz = C['sacred_zone']
    sg = view.geom(Polygon(sz['ring']), simplify_px=0.2)
    fill(ax, sg, '#d9b13f', ec='#5a4410', lw=2.4, z=2.8)
    fill(ax, sg, 'none', ec='#5a4410', lw=0, z=2.85, hatch='xxx', hatch_color='#8a6a17')
    # panels first (obstacles)
    title_block(ax, P, 56, H - 50, f"{cfg['universe']} · the capital", f"{C['city']} in {C.get('year', 2035)}",
                cfg.get('city_dek'), width=1100, panel=True)
    core_ll = cfg['city_core'].get('ll') or auto_core_ll(C, cfg['city_core'].get('size', (1000, 860)))
    core_w, core_h = cfg['city_core'].get('size', (1000, 860))
    occ = built.buffer(20)
    cands = [(W - core_w - 40, H - core_h - 100), (40, 100), (W - core_w - 40, 100), (40, H - core_h - 330),
             (1300, 100), (2000, H - core_h - 100)]
    cx0, cy0 = pick_corner(occ, core_w, core_h + 60, cands)
    core_frame = (cx0, cy0, core_w, core_h)
    P.add_rect(cx0 - 12, cy0 - 12, cx0 + core_w + 12, cy0 + core_h + 66, 'inset')
    key = Key('Key', width=740)
    for u in sorted({d['use'] for d in C['districts']}):
        key.add('fill', USE_LABEL.get(u, u.title()), fc=USE_COL.get(u, '#ddd'), ec='#ffffff')
    key.add('fill', 'Sacred zone (' + sz['name'].split(' (')[0] + ')', fc='#d9b13f', ec='#5a4410', hatch='xxx')
    key.add('fill', 'Water channel and lake', fc=WATER, ec=WATER_EDGE)
    if C.get('open_land'):
        key.add('fills', 'Open land: farms, parks, forest', fcs=['#dfe6b8', '#cfe3a8', '#bfd9a6', '#a9c99a'])
    if C.get('greenways'):
        key.add('fill', 'Greenway', fc='#a6cd92', ec='#ffffff')
    if C.get('structures'):
        key.add('symbol', 'Dike, causeway or aqueduct',
                fn=lambda a_, x, y, z: (polyline(a_, [(x - 40, y), (x + 40, y)], '#ffffff', 7, z=z),
                                        polyline(a_, [(x - 40, y), (x + 40, y)], '#5b544b', 3.6, z=z)))
    key.add('line', f'Contour, {ci} m (index every {cidx_every} m)', color='#8c7a5f', lw=1.6)
    if terr:
        key.add('line', f"{terr:,} m terrace line: nothing built above", color='#9c3b2c', lw=2.6, dashes=(4, 3))
    key.add('symbol', cfg.get('landmark_key', 'Landmark · protected or heritage site · peak'),
            fn=lambda a_, x, y, z: (a_.add_patch(Circle((x - 30, y), 7, fc='#2a2825', ec='#ffffff', zorder=z)),
                                    a_.add_patch(RegularPolygon((x + 4, y), 4, radius=9, orientation=math.pi / 4,
                                                                fc='#5d7f4a', ec='#ffffff', zorder=z)),
                                    a_.add_patch(RegularPolygon((x + 36, y), 3, radius=11, fc='#6b5a45',
                                                                ec='#ffffff', zorder=z))))
    key.note('District labels: typical roof height and population (thousands).')
    kh = key.height()
    kx, ky = pick_corner(occ, key.width, kh + 140, [(40, 100), (40, H - kh - 470), (W - key.width - 40, 100),
                                              (1300, 100)], avoid=[box(cx0, cy0, cx0 + core_w, cy0 + core_h + 60)])
    key.draw(ax, P, kx, ky + kh)
    # heights chart
    hw, hh_ = 1000, 150 + 40 * len(C['districts'])
    hx, hy = pick_corner(occ, hw, hh_, [(W - hw - 40, 100), (40, 100), (1300, 100), (2300, 100), (W - hw - 40, H - hh_ - 100)],
                         avoid=[box(cx0, cy0, cx0 + core_w, cy0 + core_h + 60), box(kx, ky, kx + key.width, ky + kh + 140)])
    heights_chart(ax, P, C, (hx, hy, hw, hh_))
    scale_panel(ax, P, view, kx, ky + kh + 16, key.width)
    footer(ax, P, [f"{view.proj.name}. Terrain from public elevation data (SRTM 30 m), contours every {ci} m.",
                   "Plan: the Four Suns city plan."],
           halo='#ffffff', y=14)
    # labels: water, sacred zone, landmarks (not in the core), districts, contours
    in_core = box(*core_ll)
    lms = [l for l in C['landmarks'] if not l.get('outside_plan') or
           box(0, 0, W, H).contains(Point(*view.xy(l['lon'], l['lat'])))]
    pts = []
    for l in lms:
        x, y = view.xy(l['lon'], l['lat'])
        if not (0 < x < W and 0 < y < H):
            continue
        if in_core.contains(Point(l['lon'], l['lat'])):
            continue
        lm_symbol(ax, x, y, l, z=62)
        P.add(Point(x, y).buffer(12), 'lm:' + l['name'])
        pts.append((l, x, y))
    # core outline on the main map
    cp = view.geom(ll_box_ring(*core_ll), clip=False)
    lines(ax, cp.boundary, '#2a2825', 2.0, z=30, dashes=(4, 3))
    for d, g in sorted(dist_px, key=lambda t: -t[1].area):
        if in_core.contains(Point(*Polygon(d['ring']).centroid.coords[0])):
            continue
        nm = d['name'].split(' (')[0]
        stats = f"{d['height_m']} m · {d['pop_k']:,} k"
        ok_ = area_two(P, g, nm, stats, Style(weight=700, px=30, color='#2b2622', halo_w=0),
                       Style(weight=500, px=26, color='#4a443c', halo_w=0), 'd:' + d['id'], need=0.98)
        if not ok_:
            ok_ = area_two(P, g, nm, stats, Style(weight=700, px=26, color='#2b2622', halo_w=0),
                           Style(weight=500, px=24, color='#4a443c', halo_w=0), 'd:' + d['id'], need=0.95)
        if not ok_:
            c_ = shapely.ops.polylabel(max(_parts_poly(g), key=lambda p_: p_.area), tolerance=2)
            P.point(c_.x, c_.y, nm + f" ({d['height_m']} m)", Style(weight=700, px=26, color='#2b2622',
                                                                     halo='#ffffff', halo_w=4), 'd:' + d['id'],
                    r=4, dists=[0, 30, 60, 90], anchor_dot=True)
    for l, x, y in pts:
        hm = l.get('elevation_m')
        nm = l['name'] + (f" {hm:,} m" if hm else '')
        st = Style(weight=700, px=26, color='#2a2825', halo='#ffffff', halo_w=4.5) if not hm else \
            Style(family=SERIF, style='italic', px=28, color='#4a3f31', halo='#ffffff', halo_w=4)
        P.point(x, y, nm, st, 'lml:' + l['name'], r=12, ignore=('lm:' + l['name'],), dists=[0, 10, 22, 40],
                max_lines=2)
    for w_ in C.get('water', []):
        g = view.geom(Polygon(w_['ring']), simplify_px=0.2)
        stw = Style(family=SERIF, style='italic', px=26, color='#2f5f80', halo='#ffffff', halo_w=4)
        if g.area > 2000 and g.minimum_rotated_rectangle.area < 3 * g.area:
            if P.area(g, w_['name'].split(' (')[0], stw(px=34, min_px=28, halo_w=0), 'w:' + w_['name'], max_lines=2,
                      need=0.97) is None:
                P.point(*g.centroid.coords[0], w_['name'].split(' (')[0], stw, 'w:' + w_['name'], r=8,
                        dists=[0, 12, 24])
        else:
            spine = _spine(g)
            if spine is not None:
                P.along(spine, w_['name'], stw, 'w:' + w_['name'], offset=20, max_turn=30)
    # contour labels (index lines) and the terrace line label
    for lev, seg in contour_paths(cidx)[:40]:
        if len(seg) < 60:
            continue
        P.along(G.chaikin(seg[::3], 2), f'{int(lev):,}', Style(weight=500, px=22, color='#6e5f49', halo='#efe9da',
                                                               halo_w=3), f'c:{lev}:{len(seg)}', offset=0,
                max_turn=20, starts=[0.3, 0.5, 0.7])
    # outside-plan landmarks: arrows at the frame edge
    for l in C['landmarks']:
        if not l.get('outside_plan'):
            continue
        x, y = view.xy(l['lon'], l['lat'])
        if 0 < x < W and 0 < y < H:
            continue
        edge_pointer(ax, P, view, l)
    # core inset
    draw_core_inset(ax, P, wd, core_frame, core_ll)
    qc_report(P, 'city')
    save(fig, out)


def auto_core_ll(C, size):
    """the core inset: landmarks and the sacred zone within 3 km of the centre, padded to the inset's aspect."""
    c = C['centre']
    kx = 111.32 * math.cos(math.radians(c['lat'])); ky = 110.57
    pts = [(l['lon'], l['lat']) for l in C['landmarks']
           if math.hypot((l['lon'] - c['lon']) * kx, (l['lat'] - c['lat']) * ky) < 3.0]
    pts += [tuple(p) for p in C['sacred_zone']['ring']]
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    w_km = max(3.2, (max(xs) - min(xs)) * kx * 1.35); h_km = max(2.6, (max(ys) - min(ys)) * ky * 1.35)
    asp = size[0] / size[1]
    if w_km / h_km < asp:
        w_km = h_km * asp
    else:
        h_km = w_km / asp
    cx, cy = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2
    return (cx - w_km / 2 / kx, cy - h_km / 2 / ky, cx + w_km / 2 / kx, cy + h_km / 2 / ky)


def _spine(g):
    """a rough centre line of a long thin polygon: its minimum rotated rectangle's long axis, clipped."""
    main = max(_parts_poly(g), key=lambda p_: p_.area)
    xy = np.asarray(main.exterior.coords)
    if len(xy) < 6:
        return None
    # pair points across the shape: sample the boundary halves and average
    n = len(xy) // 2
    a = xy[:n]; b = xy[n:2 * n][::-1]
    m = min(len(a), len(b))
    sp = (a[:m] + b[:m]) / 2
    if len(sp) < 4:
        return None
    return G.chaikin(sp, 2)


def scale_panel(ax, P, view, x, y, w, h=120):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0,rounding_size=14', fc='#ffffff', ec='#d6d1c6',
                                lw=1.5 * PT, zorder=85, alpha=0.94))
    P.add_rect(x - 6, y - 6, x + w + 6, y + h + 6, 'key')
    L = scale_bar(ax, x + 30, y + 44, view.km_per_px(), max_px=w - 260, label_units='km')
    north_arrow(ax, x + w - 70, y + 22)


def north_arrow(ax, x, y, z=88):
    ax.add_patch(Polygon_([(x, y + 60), (x - 16, y), (x, y + 14), (x + 16, y)], fc='#2a2825', z=z))
    text(ax, x, y + 70, 'N', Style(weight=800, px=28, color=INK, halo_w=0), ha='center', z=z)


def Polygon_(pts, fc, z):
    from matplotlib.patches import Polygon as MP
    return MP(pts, closed=True, fc=fc, ec='none', zorder=z)


def edge_pointer(ax, P, view, l):
    X, Y = view.proj.fwd(np.array([l['lon']]), np.array([l['lat']]))
    tx, ty = view.px(X, Y)
    cx, cy = W / 2, H / 2
    dx, dy = float(tx[0]) - cx, float(ty[0]) - cy
    # intersection of the ray with the canvas inset by 60 px
    m = 70
    ts = []
    for bound, comp, d in ((m, cx, dx), (W - m, cx, dx)):
        if d:
            ts.append((bound - comp) / d)
    for bound, comp, d in ((m, cy, dy), (H - m, cy, dy)):
        if d:
            ts.append((bound - comp) / d)
    t = min(t_ for t_ in ts if t_ > 0)
    ex, ey = cx + dx * t, cy + dy * t
    ang = math.degrees(math.atan2(dy, dx))
    dist = view.km_per_px() * math.hypot(dx, dy) - view.km_per_px() * math.hypot(ex - cx, ey - cy)
    dkm = view.km_per_px() * math.hypot(float(tx[0]) - ex, float(ty[0]) - ey)
    ax.add_patch(RegularPolygon((ex, ey), 3, radius=16, orientation=math.radians(ang - 90), fc='#4a3f31',
                                ec='#ffffff', lw=1.6 * PT, zorder=82))
    hm = l.get('elevation_m')
    nm = f"{l['name']}{f' {hm:,} m' if hm else ''}, {dkm:,.0f} km"
    st = Style(family=SERIF, style='italic', px=27, color='#4a3f31', halo='#ffffff', halo_w=4)
    P.point(ex, ey, nm, st, 'edge:' + l['name'], r=20, dists=[0, 10, 20])


def heights_chart(ax, P, C, frame):
    x0, y0, w, h = frame
    ax.add_patch(FancyBboxPatch((x0, y0), w, h, boxstyle='round,pad=0,rounding_size=14', fc='#ffffff', ec='#d6d1c6',
                                lw=1.5 * PT, zorder=85, alpha=0.95))
    P.add_rect(x0 - 6, y0 - 6, x0 + w + 6, y0 + h + 6, 'key')
    text(ax, x0 + 28, y0 + h - 28, 'District roof heights', S_KEYH, ha='left', va='top', z=86)
    cap = (C.get('canon_checks') or {}).get('max_height_m') or (C.get('caps') or {}).get('tower_crest_m_max')
    text(ax, x0 + 28, y0 + h - 68, f"Typical roof height, metres{f' (cap {cap} m)' if cap else ''}; bar colour = main use",
         S_KEYS(px=23), ha='left', va='top', z=86)
    ds = sorted(C['districts'], key=lambda d: -d['height_m'])
    top = y0 + h - 112
    rh = (top - y0 - 16) / len(ds)
    vmax = max(cap or 0, max(d['height_m'] for d in ds))
    lx = x0 + 430
    bw = w - 430 - 90
    xx = lx + bw * cap / vmax if cap else None
    for i, d in enumerate(ds):
        cy = top - i * rh
        nm = d['name'].split(' (')[0]
        lab = S_KEY(px=22).label(nm)
        while lab.w > 400 and len(nm) > 8:
            nm = nm[:-2].rstrip() ; lab = S_KEY(px=22).label(nm + '…')
            if lab.w <= 400:
                nm = nm + '…'
        text(ax, lx - 12, cy - rh * 0.5, nm, S_KEY(px=22), ha='right', va='center', z=86)
        L = bw * d['height_m'] / vmax
        ax.add_patch(Rectangle((lx, cy - rh * 0.82), L, rh * 0.64, fc=USE_COL.get(d['use'], '#ccc'), ec='none', zorder=86))
        vx = lx + L + 8
        if xx is not None and vx - 6 < xx < vx + S_KEYS(px=22).label(f"{d['height_m']}").w + 6:
            vx = xx + 10       # keep the value clear of the cap line
        text(ax, vx, cy - rh * 0.5, f"{d['height_m']}", S_KEYS(px=22), ha='left', va='center', z=86)
    if cap:
        polyline(ax, [(xx, y0 + 12), (xx, top + 4)], '#9c3b2c', 1.6, z=87, dashes=(3, 2))


def draw_core_inset(ax, P, wd, frame, ll):
    C = wd.C
    z = 89
    fx, fy, fw, fh = frame
    inset_frame_only(ax, frame, wd.cfg['city_core'].get('title', 'The core'), z=z - 1)
    iv = city_view(wd, frame=frame, pad_km=0.0, ll=ll)
    cl = clip_rect(ax, frame)
    el, ext = terrain(ax, iv, 15, step=2, contours=False, clip=cl, zorder=z - 0.5, frame=frame, shade=0.7)
    for d in C['districts']:
        g = iv.geom(Polygon(d['ring']), simplify_px=0.3)
        fill(ax, g, USE_COL.get(d['use'], '#ddd'), ec='#ffffff', lw=2.4, z=z, alpha=0.86, clip=cl)
    for w_ in C.get('water', []):
        fill(ax, iv.geom(Polygon(w_['ring']), simplify_px=0.2), WATER, ec=WATER_EDGE, lw=1.4, z=z + 0.2, clip=cl)
    sg = iv.geom(Polygon(C['sacred_zone']['ring']), simplify_px=0.2)
    fill(ax, sg, '#d9b13f', ec='#5a4410', lw=2.6, z=z + 0.3, clip=cl)
    fill(ax, sg, 'none', ec='#5a4410', lw=0, z=z + 0.35, hatch='xxx', hatch_color='#8a6a17', clip=cl)
    fb = box(fx, fy, fx + fw, fy + fh)
    P2 = Placer(ax, frame=fb.buffer(-8), zoff=40)
    pts = []
    for l in C['landmarks']:
        x, y = iv.xy(l['lon'], l['lat'])
        if not fb.buffer(-14).contains(Point(x, y)):
            continue
        lm_symbol(ax, x, y, l, z=z + 40, s=1.1)
        P2.add(Point(x, y).buffer(13), 'lm:' + l['name'])
        pts.append((l, x, y))
    for l, x, y in sorted(pts, key=lambda t: ('sacred' not in (t[0].get('kind') or ''), -t[0].get('height_m', 0))):
        st = Style(weight=700, px=25, color='#2a2825', halo='#ffffff', halo_w=4.5)
        P2.point(x, y, l['name'], st, 'lml:' + l['name'], r=13, ignore=('lm:' + l['name'],),
                 dists=[0, 10, 22, 40, 60], max_lines=2)
    for d in C['districts']:
        g = iv.geom(Polygon(d['ring']), simplify_px=0.3).intersection(fb)
        if g.is_empty or g.area < 6000:
            continue
        P2.area(g, d['name'].split(' (')[0], Style(weight=700, px=26, min_px=22, color='#5a4a3a', halo_w=0,
                                                    style='italic'), 'd:' + d['id'], max_lines=2, need=0.97)
    ax.add_patch(Rectangle((fx + 8, fy + 8), 330, 74, fc='#ffffff', ec='none', alpha=0.85, zorder=97))
    scale_bar(ax, fx + 24, fy + 24, iv.km_per_px(), max_px=240, label_units='km')
    P.log.extend([dict(r, tag='inset:' + r['tag']) for r in P2.log])


# ================================================================== MAP 6: transit
MODE_W = {'rail': 9.0, 'maglev': 9.0, 'tram': 5.0, 'cable': 3.6, 'ferry': 4.0, 'bus': 3.0}
MODE_ORDER = {'rail': 0, 'maglev': 0, 'tram': 1, 'ferry': 2, 'bus': 3, 'cable': 4}


def line_stations_ll(l):
    return [(s_['lon'], s_['lat']) for s_ in l['stations']]


def line_geom_ll(l):
    """the line's drawn course: its path if given (stations before the path start are joined to it), else stations"""
    st = line_stations_ll(l)
    if l.get('path'):
        pth = [tuple(p) for p in l['path']]
        return pth
    return st


def assign_slots(lines_):
    """lateral slot per line so that lines sharing two or more consecutive stations run side by side."""
    def pairs(l):
        n = [s_['name'] for s_ in l['stations']]
        return {frozenset(p) for p in zip(n[:-1], n[1:])} | {frozenset((a, b)) for a in n for b in n if a != b}
    slot = {}
    placed = []
    for l in lines_:
        names = [s_['name'] for s_ in l['stations']]
        used = set()
        for o in placed:
            on = [s_['name'] for s_ in o['stations']]
            common = [n for n in names if n in on]
            if len(common) >= 2 and MODE_ORDER.get(o['mode'], 9) == MODE_ORDER.get(l['mode'], 9):
                used.add(slot[o['id']])
        for k in (0, 1, -1, 2, -2, 3, -3):
            if k not in used:
                slot[l['id']] = k
                break
        placed.append(l)
    return slot


def station_index(C, merge_m=250):
    """unique stations: name -> (lon, lat, modes, lines)"""
    out = {}
    for l in C['transit']['lines']:
        for s_ in l['stations']:
            k = s_['name']
            e = out.setdefault(k, dict(name=k, pts=[], modes=set(), lines=[]))
            e['pts'].append((s_['lon'], s_['lat']))
            e['modes'].add(l['mode'] if not l.get('freight') else 'freight')
            e['lines'].append(l['id'])
    for e in out.values():
        e['lon'] = float(np.mean([p[0] for p in e['pts']])); e['lat'] = float(np.mean([p[1] for p in e['pts']]))
    return out


def map_transit(wd, out):
    cfg, C = wd.cfg, wd.C
    fig, ax = new_canvas(PAPER)
    P = Placer(ax)
    view = city_view(wd)
    el, ext = terrain(ax, view, 14, step=2, contours=False, shade=0.55)
    ax.add_patch(Rectangle((0, 0), W, H, fc='#ffffff', ec='none', alpha=0.35, zorder=0.9))
    for d in C['districts']:
        g = view.geom(Polygon(d['ring']), simplify_px=0.3)
        fill(ax, g, '#f3efe7', ec='#d9d2c4', lw=2.0, z=1.2, alpha=0.9)
    for w_ in C.get('water', []):
        fill(ax, view.geom(Polygon(w_['ring']), simplify_px=0.2), WATER, ec=WATER_EDGE, lw=1.0, z=1.4)
    sg = view.geom(Polygon(C['sacred_zone']['ring']), simplify_px=0.2)
    fill(ax, sg, '#e7cf7d', ec='#8a6a17', lw=1.6, z=1.5)
    lines_ = sorted(C['transit']['lines'], key=lambda l: (MODE_ORDER.get(l['mode'], 9), -len(l['stations'])))
    slot = assign_slots(lines_)
    sta = station_index(C)
    # panels first
    title_block(ax, P, 56, H - 50, f"{cfg['universe']} · transport", f"Getting around {C['city']}",
                cfg.get('transit_dek'), width=1100, panel=True)
    sch_w, sch_h = cfg.get('schematic_size', (1060, 880))
    built = unary_union([view.geom(Polygon(d['ring'])) for d in C['districts']]).buffer(30)
    sx, sy = pick_corner(built, sch_w, sch_h + 60, [(W - sch_w - 40, H - sch_h - 100), (40, 40), (W - sch_w - 40, 40)])
    P.add_rect(sx - 12, sy - 12, sx + sch_w + 12, sy + sch_h + 66, 'inset')
    rail = [l for l in lines_ if l['mode'] in ('rail', 'maglev') and not l.get('freight')]
    use_schematic = network_is_tree(rail) if cfg.get('transit_inset', 'auto') == 'auto' else cfg['transit_inset'] == 'schematic'
    core_ll = None if use_schematic else transit_core_ll(C, sta, (sch_w, sch_h))
    key = Key('Key', width=740)
    MODE_TXT = {'rail': 'Rail and metro line', 'maglev': 'Maglev', 'tram': 'Tram', 'ferry': 'Water route or ferry',
                'cable': 'Cable car', 'bus': 'Bus line'}
    modes_seen = []
    for l in lines_:
        m = 'freight' if l.get('freight') else l['mode']
        if m not in modes_seen:
            modes_seen.append(m)
    for m in modes_seen:
        cols = [l.get('colour', '#555') for l in lines_ if (('freight' if l.get('freight') else l['mode']) == m)][:3]
        txt = 'Freight ropeway' if m == 'freight' else MODE_TXT.get(m, m.title())
        key.add('symbol', txt, fn=lambda a_, x, y, z, cols=cols, m=m: [line_symbol(a_, [(x - 40, y - 8 + i * 8), (x + 40, y - 8 + i * 8)], c_, m, z)
                                                                     for i, c_ in enumerate(cols)])
    key.add('symbol', 'Interchange · station · stop',
            fn=lambda a_, x, y, z: (a_.add_patch(Circle((x - 30, y), 13, fc='#ffffff', ec='#2a2825', lw=3.2 * PT, zorder=z)),
                                    a_.add_patch(Circle((x + 6, y), 8.5, fc='#ffffff', ec='#7a2638', lw=3.2 * PT, zorder=z)),
                                    a_.add_patch(Circle((x + 34, y), 5, fc='#ffffff', ec='#b5523b', lw=2.4 * PT, zorder=z))))
    key.add('fill', 'Built-up district · sacred zone', fc='#f3efe7', ec='#d9d2c4')
    note = first_sentences(C['transit'].get('note', ''), 230)
    if note:
        key.note(note)
    kh = key.height()
    kx, ky = pick_corner(built, key.width, kh + 140, [(40, 100), (W - key.width - 40, 100), (1300, 100)],
                         avoid=[box(sx, sy, sx + sch_w, sy + sch_h + 60)])
    key.draw(ax, P, kx, ky + kh)
    scale_panel(ax, P, view, kx, ky + kh + 16, key.width)
    tw = 1180
    th = 110 + 44 * math.ceil(len(lines_) / 2)
    tx, ty = pick_corner(built, tw, th, [(kx + key.width + 40, 100), (W - tw - 40, 100), (1300, 100)],
                         avoid=[box(sx, sy, sx + sch_w, sy + sch_h + 60), box(kx, ky, kx + key.width, ky + kh + 140)])
    lines_table_city(ax, P, C, lines_, (tx, ty, tw, th), view)
    footer(ax, P, [f"{view.proj.name}. Lines are drawn station to station on the real site; offsets separate lines "
                   f"sharing a corridor.", "Network: the Four Suns city plan."], halo='#ffffff',
           y=14)
    # draw lines (cable first, rail last on top)
    drawn = []
    for l in sorted(lines_, key=lambda l: -MODE_ORDER.get(l['mode'], 9)):
        mode = l['mode']
        w_ = MODE_W.get(mode, 4.0)
        ll = line_geom_ll(l)
        X, Y = view.proj.fwd(np.array([p[0] for p in ll]), np.array([p[1] for p in ll]))
        x, y = view.px(X, Y)
        xy = np.column_stack([x, y])
        if len(xy) > 2 and mode in ('rail', 'tram'):
            xy = G.chaikin(xy, 1)
        ls = LineString(xy)
        off = slot[l['id']] * (w_ + 3.5)
        if off:
            try:
                o = ls.offset_curve(off, join_style='round')
                if o.geom_type == 'LineString' and not o.is_empty:
                    ls = o
            except Exception:
                pass
        pxy = np.asarray(ls.coords)
        col = l.get('colour', '#555555')
        if l.get('freight'):
            polyline(ax, pxy, '#ffffff', 5, z=3.0)
            polyline(ax, pxy, col, 2.6, z=3.05, dashes=(1, 1.4))
        elif mode == 'ferry':
            polyline(ax, pxy, '#ffffff', w_ + 3, z=3.0)
            polyline(ax, pxy, col, w_, z=3.05, dashes=(5, 2.5))
        elif mode == 'cable':
            polyline(ax, pxy, '#ffffff', w_ + 3, z=3.0)
            polyline(ax, pxy, col, w_, z=3.05, dashes=(3, 1.6))
        else:
            casing = '#ffffff' if _lum(col) < 0.75 else '#8a857c'
            polyline(ax, pxy, casing, w_ + (5 if casing == '#ffffff' else 3), z=3.2 + (0.2 if mode == 'rail' else 0))
            polyline(ax, pxy, col, w_, z=3.25 + (0.2 if mode == 'rail' else 0))
        P.add(ls.buffer(w_ / 2 + 2), 'line:' + l['id'])
        drawn.append((l, pxy, ls))
    # stations
    st_px = {}
    for k, e in sta.items():
        x, y = view.xy(e['lon'], e['lat'])
        st_px[k] = (x, y)
        n_lines = len(set(e['lines']))
        modes = e['modes']
        if n_lines >= 2:
            ax.add_patch(Circle((x, y), 13, fc='#ffffff', ec='#2a2825', lw=3.4 * PT, zorder=6))
            P.add(Point(x, y).buffer(16), 'st:' + k)
        elif 'rail' in modes:
            l0 = next(l for l in lines_ if l['id'] == e['lines'][0])
            ax.add_patch(Circle((x, y), 8.5, fc='#ffffff', ec=l0.get('colour', '#333'), lw=3.4 * PT, zorder=6))
            P.add(Point(x, y).buffer(11), 'st:' + k)
        else:
            l0 = next(l for l in lines_ if l['id'] == e['lines'][0])
            ax.add_patch(Circle((x, y), 5.5, fc='#ffffff', ec=l0.get('colour', '#333'), lw=2.6 * PT, zorder=5.8))
            P.add(Point(x, y).buffer(8), 'st:' + k)
    # station labels: interchanges, rail, tram, cable
    def prio(k):
        e = sta[k]
        return (-(len(set(e['lines'])) >= 2), 0 if 'rail' in e['modes'] else 1 if 'tram' in e['modes'] else 2, k)
    miss = []
    core_box = box(*core_ll) if core_ll else None
    if core_ll:
        cp = view.geom(ll_box_ring(*core_ll), clip=False)
        lines(ax, cp.boundary, '#2a2825', 2.0, z=30, dashes=(4, 3))
    for k in sorted(sta, key=prio):
        e = sta[k]
        x, y = st_px[k]
        if core_box is not None and core_box.contains(Point(e['lon'], e['lat'])):
            continue
        big = len(set(e['lines'])) >= 2
        st = Style(weight=700 if big else 600 if 'rail' in e['modes'] else 500, px=27 if big else 26 if 'rail' in e['modes'] else 25,
                   color='#2a2825' if ('rail' in e['modes'] or big) else '#4a4540', halo='#ffffff', halo_w=4.5)
        soft = tuple('line:' + l_['id'] for l_ in lines_ if l_['mode'] in ('tram', 'cable'))
        r_ = P.point(x, y, k, st, 'stl:' + k, r=14 if big else 10, ignore=('st:' + k,) + soft, max_lines=2,
                     dists=[0, 6, 14, 26, 40, 60, 85, 120] if big else [0, 6, 14, 26, 40, 60, 85],
                     leader_ignore=['st:' + k] + [t_ for g_, t_ in P.obs if t_.startswith('line:')])
        if r_ is None:
            miss.append(k)
    # line name labels along the lines
    for l, pxy, ls in drawn:
        if l.get('freight') or l['mode'] not in ('rail', 'maglev', 'cable'):
            continue
        nm = l['name'].split(' (')[0]
        col = l.get('colour', '#333')
        st = Style(weight=700, px=24, color=_darker(col, 0.8), halo='#ffffff', halo_w=4, style='italic')
        P.along(pxy, nm, st, 'ln:' + l['id'], offset=MODE_W.get(l['mode'], 4) + 16, max_turn=25)
    if use_schematic:
        draw_schematic(ax, P, wd, lines_, (sx, sy, sch_w, sch_h))
    else:
        draw_transit_core(ax, P, wd, lines_, slot, sta, (sx, sy, sch_w, sch_h), core_ll)
    print('transit: unlabelled stations', miss)
    qc_report(P, 'transit')
    save(fig, out)


def line_symbol(ax, xy, col, mode, z):
    if mode == 'freight':
        polyline(ax, xy, col, 2.4, z=z, dashes=(1, 1.4))
    elif mode == 'cable':
        polyline(ax, xy, col, 3.6, z=z, dashes=(3, 1.6))
    elif mode == 'ferry':
        polyline(ax, xy, col, 4.0, z=z, dashes=(5, 2.5))
    else:
        polyline(ax, xy, col, min(6, MODE_W.get(mode, 4)), z=z)


def first_sentences(t, n):
    if not t:
        return ''
    out = ''
    for sent in t.replace('; ', '. ').split('. '):
        cand = (out + ' ' + sent.strip()).strip()
        if len(cand) > n:
            break
        out = cand if cand.endswith('.') else cand + '.'
    return out or (t[:n].rsplit(' ', 1)[0] + '…')


def network_is_tree(rail):
    """True when the rail lines form a spine with branches (each other line meets the spine and no other line
    off the spine): then a generated schematic reads well."""
    if len(rail) < 2 or len(rail) > 7:
        return False
    spine = max(rail, key=lambda l: len(l['stations']))
    sn = {s_['name'] for s_ in spine['stations']}
    others = [l for l in rail if l is not spine]
    for l in others:
        if not ({s_['name'] for s_ in l['stations']} & sn):
            return False
    for i, a in enumerate(others):
        na = {s_['name'] for s_ in a['stations']} - sn
        for b in others[i + 1:]:
            if na & ({s_['name'] for s_ in b['stations']} - sn):
                return False
    return True


def transit_core_ll(C, sta, size):
    c = C['centre']
    kx = 111.32 * math.cos(math.radians(c['lat'])); ky = 110.57
    d = sorted(((math.hypot((e['lon'] - c['lon']) * kx, (e['lat'] - c['lat']) * ky), e) for e in sta.values()), key=lambda t: t[0])
    pick = [e for r, e in d[:max(12, len(d) // 3)] if r < 6.0]
    xs = [e['lon'] for e in pick] + [c['lon']]; ys = [e['lat'] for e in pick] + [c['lat']]
    w_km = max(2.0, (max(xs) - min(xs)) * kx * 1.25); h_km = max(1.8, (max(ys) - min(ys)) * ky * 1.25)
    asp = size[0] / size[1]
    if w_km / h_km < asp:
        w_km = h_km * asp
    else:
        h_km = w_km / asp
    cx, cy = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2
    return (cx - w_km / 2 / kx, cy - h_km / 2 / ky, cx + w_km / 2 / kx, cy + h_km / 2 / ky)


def draw_transit_core(ax, P, wd, lines_, slot, sta, frame, ll):
    """zoomed real-geography inset of the dense centre, where every station is named"""
    C = wd.C
    z = 89
    fx, fy, fw, fh = frame
    inset_frame_only(ax, frame, wd.cfg.get('transit_core_title', 'The centre, every station'), z=z - 1)
    iv = city_view(wd, frame=frame, pad_km=0.0, ll=ll)
    cl = clip_rect(ax, frame)
    ax.add_patch(Rectangle((fx, fy), fw, fh, fc='#fbfaf6', ec='none', zorder=z - 0.5))
    for d in C['districts']:
        fill(ax, iv.geom(Polygon(d['ring']), simplify_px=0.3), '#f3efe7', ec='#d9d2c4', lw=2.0, z=z, clip=cl)
    for w_ in C.get('water', []):
        fill(ax, iv.geom(Polygon(w_['ring']), simplify_px=0.2), WATER, ec=WATER_EDGE, lw=1.0, z=z + 0.1, clip=cl)
    fill(ax, iv.geom(Polygon(C['sacred_zone']['ring']), simplify_px=0.2), '#e7cf7d', ec='#8a6a17', lw=1.6,
         z=z + 0.15, clip=cl)
    fb = box(fx, fy, fx + fw, fy + fh)
    P2 = Placer(ax, frame=fb.buffer(-8), zoff=40)
    for l in sorted(lines_, key=lambda l: -MODE_ORDER.get(l['mode'], 9)):
        mode = l['mode']
        w_ = MODE_W.get(mode, 4.0) * 1.2
        ll_ = line_geom_ll(l)
        X, Y = iv.proj.fwd(np.array([p[0] for p in ll_]), np.array([p[1] for p in ll_]))
        x, y = iv.px(X, Y)
        ls = LineString(np.column_stack([x, y]))
        off = slot[l['id']] * (w_ + 3.5)
        if off:
            try:
                o = ls.offset_curve(off, join_style='round')
                if o.geom_type == 'LineString' and not o.is_empty:
                    ls = o
            except Exception:
                pass
        pxy = np.asarray(ls.coords)
        m = 'freight' if l.get('freight') else mode
        polyline(ax, pxy, '#ffffff', w_ + 4, z=z + 0.3, clip=cl)
        line_symbol(ax, pxy, l.get('colour', '#555'), m, z + 0.35)
        ax.lines[-1].set_clip_path(cl)
        ax.lines[-1].set_linewidth(w_ * PT)
        P2.add(ls.buffer(w_ / 2 + 1), 'line:' + l['id'])
    pts = []
    for k, e in sta.items():
        x, y = iv.xy(e['lon'], e['lat'])
        if not fb.buffer(-12).contains(Point(x, y)):
            continue
        big = len(set(e['lines'])) >= 2
        r = 14 if big else 9
        ax.add_patch(Circle((x, y), r, fc='#ffffff', ec='#2a2825', lw=3.2 * PT, zorder=z + 40))
        P2.add(Point(x, y).buffer(r + 3), 'st:' + k)
        pts.append((k, e, x, y, big))
    soft = tuple('line:' + l['id'] for l in lines_)
    miss = []
    order = sorted(pts, key=lambda t: (not t[4], t[0]))
    late = wd.cfg.get('transit_core_late', [])    # small stops whose labels go last (they fit wherever room is left)
    if late:
        order = [o for o in order if o[0] not in late] + [o for o in order if o[0] in late]
    for k, e, x, y, big in order:
        st = Style(weight=700 if big else 500, px=29 if big else 28, color=INK, halo='#ffffff', halo_w=4.5)
        r_ = P2.point(x, y, k, st, 'stl:' + k, r=15 if big else 10, ignore=('st:' + k,) + soft, max_lines=2,
                      dists=[0, 6, 14, 26, 40, 60, 85, 110], leader_ignore=['st:' + k] + list(soft))
        if r_ is None:
            miss.append(k)
    sbx = scale_bar(ax, fx + 24, fy + 24, iv.km_per_px(), max_px=240, label_units='km')
    if miss:
        print('transit core: unlabelled', miss)
    P.log.extend([dict(r, tag='inset:' + r['tag']) for r in P2.log])


def lines_table_city(ax, P, C, lines_, frame, view):
    x0, y0, w, h = frame
    ax.add_patch(FancyBboxPatch((x0, y0), w, h, boxstyle='round,pad=0,rounding_size=14', fc='#ffffff', ec='#d6d1c6',
                                lw=1.5 * PT, zorder=85, alpha=0.95))
    P.add_rect(x0 - 6, y0 - 6, x0 + w + 6, y0 + h + 6, 'key')
    text(ax, x0 + 28, y0 + h - 28, 'The lines', S_KEYH, ha='left', va='top', z=86)
    kx_, ky_ = 111.32 * math.cos(math.radians(C['centre']['lat'])), 110.57

    def km(l):
        c = l.get('path') or [(s_['lon'], s_['lat']) for s_ in l['stations']]
        return sum(math.hypot((b[0] - a[0]) * kx_, (b[1] - a[1]) * ky_) for a, b in zip(c[:-1], c[1:]))
    n = len(lines_)
    cols = 2
    per = math.ceil(n / cols)
    top = y0 + h - 76
    rh = (top - y0 - 12) / per
    cw = (w - 56) / cols
    for i, l in enumerate(lines_):
        c_, r_ = divmod(i, per)
        cx = x0 + 28 + c_ * cw
        cy = top - r_ * rh - rh / 2
        col = l.get('colour', '#333')
        if l['mode'] == 'cable':
            polyline(ax, [(cx, cy), (cx + 44, cy)], col, 4, z=86, dashes=(3, 1.6) if not l.get('freight') else (1, 1.4))
        else:
            polyline(ax, [(cx, cy), (cx + 44, cy)], col, MODE_W.get(l['mode'], 4), z=86)
        nm = l['name'].split(' (')[0]
        txt = f"{nm} · {len(l['stations'])} st. · {km(l):.0f} km"
        st = S_KEYS(px=21, color=INK)
        lab = st.label(txt)
        while lab.w > cw - 70 and len(nm) > 6:
            nm = nm[:-2]
            txt = f"{nm}… · {len(l['stations'])} st. · {km(l):.0f} km"
            lab = st.label(txt)
        text(ax, cx + 56, cy, txt, st, ha='left', va='center', z=86)


def draw_schematic(ax, P, wd, lines_, frame):
    """octilinear diagram of the rail network, generated from the stations: the longest rail line is the spine;
    branches leave at their shared station in the 45-degree direction nearest their real bearing."""
    C = wd.C
    fx, fy, fw, fh = frame
    z = 89
    inset_frame_only(ax, frame, wd.cfg.get('schematic_title', 'Rail network, schematic'), z=z - 1)
    ax.add_patch(Rectangle((fx, fy), fw, fh, fc='#fbfaf6', ec='none', zorder=z - 0.5))
    rail = [l for l in lines_ if l['mode'] in ('rail', 'maglev')]
    if not rail:
        return
    spine = max(rail, key=lambda l: len(l['stations']))
    n = len(spine['stations'])
    m = 70
    step = (fw - 2 * m) / (n - 1)
    pos = {}
    # spine direction from real geography (first -> last station), quantised to 0 or 45 deg
    s0, s1 = spine['stations'][0], spine['stations'][-1]
    ang = math.degrees(math.atan2(s1['lat'] - s0['lat'], (s1['lon'] - s0['lon']) * math.cos(math.radians(s0['lat']))))
    ang = 0.0 if abs(ang) < 22.5 else (-22.0 if ang < 0 else 22.0)
    t = math.radians(ang)
    yb = fy + fh / 2 + (n - 1) * step * math.sin(-t) / 2
    for i, s_ in enumerate(spine['stations']):
        pos[s_['name']] = (fx + m + i * step * math.cos(t) / max(0.01, math.cos(t)) * math.cos(t),
                           yb + i * step * math.sin(t))
    # branches
    for l in rail:
        if l is spine:
            continue
        names = [s_['name'] for s_ in l['stations']]
        known = [i for i, n_ in enumerate(names) if n_ in pos]
        if not known:
            continue
        # extend forward from the last known station and backward from the first
        for direction in (1, -1):
            idxs = range(known[-1] + 1, len(names)) if direction == 1 else range(known[0] - 1, -1, -1)
            anchor = names[known[-1]] if direction == 1 else names[known[0]]
            rest = list(idxs)
            if not rest:
                continue
            a_ll = next(s_ for s_ in l['stations'] if s_['name'] == anchor)
            b_ll = l['stations'][rest[-1]]
            br = math.degrees(math.atan2(b_ll['lat'] - a_ll['lat'],
                                         (b_ll['lon'] - a_ll['lon']) * math.cos(math.radians(a_ll['lat']))))
            q = round(br / 45) * 45
            if q in (0, 180, -180):
                q = 45 if br > 0 else -45
            qt = math.radians(q)
            ax0, ay0 = pos[anchor]
            for j, i in enumerate(rest, 1):
                pos.setdefault(names[i], (ax0 + j * step * 1.9 * math.cos(qt), ay0 + j * step * 1.9 * math.sin(qt)))
    # fit the diagram into the frame (uniform scale, label margins)
    xs_ = [p_[0] for p_ in pos.values()]; ys_ = [p_[1] for p_ in pos.values()]
    mx, my = 150, 130
    sc = min((fw - 2 * mx) / max(1, max(xs_) - min(xs_)), (fh - 2 * my) / max(1, max(ys_) - min(ys_)), 1.6)
    cx_, cy_ = (max(xs_) + min(xs_)) / 2, (max(ys_) + min(ys_)) / 2
    pos = {k_: (fx + fw / 2 + (p_[0] - cx_) * sc, fy + fh / 2 + (p_[1] - cy_) * sc) for k_, p_ in pos.items()}
    slot = assign_slots(rail)
    P2 = Placer(ax, frame=box(fx + 6, fy + 6, fx + fw - 6, fy + fh - 6), zoff=40)
    for l in rail:
        pts = [pos[s_['name']] for s_ in l['stations'] if s_['name'] in pos]
        if len(pts) < 2:
            continue
        ls = LineString(pts)
        off = slot[l['id']] * 13
        if off:
            o = ls.offset_curve(off, join_style='mitre')
            if o.geom_type == 'LineString':
                ls = o
        xy = np.asarray(ls.coords)
        polyline(ax, xy, l.get('colour', '#333'), 9, z=z + 1, cap='round')
        P2.add(ls.buffer(7), 'sl:' + l['id'])
    cnt = {}
    for l in rail:
        for s_ in l['stations']:
            cnt[s_['name']] = cnt.get(s_['name'], 0) + 1
    for nm, (x, y) in pos.items():
        big = cnt.get(nm, 0) >= 2
        ax.add_patch(Circle((x, y), 12 if big else 7.5, fc='#ffffff', ec='#2a2825', lw=(3.2 if big else 2.6) * PT,
                            zorder=z + 2))
        P2.add(Point(x, y).buffer(14), 'ss:' + nm)
    for nm, (x, y) in sorted(pos.items(), key=lambda kv: -cnt.get(kv[0], 0)):
        big = cnt.get(nm, 0) >= 2
        st = Style(weight=700 if big else 500, px=25 if big else 24, color=INK, halo='#fbfaf6', halo_w=3)
        lab = st.label(nm)
        placed = False
        for a_ in (50, -50, 0, 90, -90):
            for side in (1, -1):
                d_ = 20 if big else 14
                th_ = math.radians(a_)
                cx = x + side * (d_ + lab.w / 2) * math.cos(th_)
                cy = y + side * (d_ + lab.w / 2) * math.sin(th_)
                g = lab.boxes(cx, cy, a_, pad=3)
                if P2.free(g, ignore=tuple('sl:' + l_['id'] for l_ in rail) + ('ss:' + nm,)) and \
                        not any(g.intersects(Point(*pos[o]).buffer(13)) for o in pos if o != nm):
                    P2.put(lab, cx, cy, a_, st, 'ssl:' + nm, z=z + 3)
                    placed = True
                    break
            if placed:
                break
    P.log.extend([dict(r, tag='inset:' + r['tag']) for r in P2.log])


# ------------------------------------------------------------------ CLI
MAPS = {'world': map_world, 'region': map_region, 'trade': map_trade, 'politics': map_politics, 'city': map_city, 'transit': map_transit}

if __name__ == '__main__':
    f = sys.argv[1] if len(sys.argv) > 1 else 'inca'
    which = sys.argv[2:] or list(MAPS)
    wd = World(f)
    os.makedirs(OUT_DIR(f), exist_ok=True)
    for m in which:
        t = time.time()
        out = os.path.join(OUT_DIR(f), f'map_{m}.jpg')
        MAPS[m](wd, out)
        print(f'{m}: {out} ({time.time() - t:.0f} s)')
