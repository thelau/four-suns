#!/usr/bin/env python3
"""Code-painted reference layouts for the Longhouse Confederacy job arch_t2_p9 (22 Nov 2026): two views.

  v2_south_hill -> haud_v2_south_hill.png  (city kit V2, the canon day view from the South Hill brink)
  drone_length  -> haud_drone_length.png   (city kit V4, a drone 300 m over the South Hill rows looking along them;
                                            the Visual edition opener candidate; see DRONE below)

"2035, Onondaga from the hills above the rows" (the Visual edition's opener; city kit V2, the day view from the South
Hill). docs/08 "Technique on the shelf: code-painted geometry". A matte study of masses and heights only, to go LAST in
the job's references with the sentence "a layout of masses and heights only; paint it as a photograph". Real pinhole
camera with a true horizon (pitch 0 plus a lens shift, so verticals stay vertical), earth curvature with refraction, a
z-buffer over planar triangles, ONE sun vector (Lambert shading and cast shadows from two shadow maps), exponential haze
by distance, rendered at 2x and shrunk with Lanczos. No ink lines, no text, no people, no smoke, no hoods or chimneys,
no ridge skylights, no painterly effects. Window rows, gallery rails, louvres, shingle patches, solar strips, streets
and courts are painted procedurally on the faces and fade to their mean tone where they fall under about 2.5 px.

World frame: metres, x east, y north, z = height above sea level; origin = the council fire (43.05 N, 76.15 W), the
same frame as canon/haudenosaunee/city_plan.json and city kit section 4. Plans (districts, lake, creek, greenways,
stations, landmarks) are read from city_plan.json at run time.

DIMENSION TABLE (sources: canon/haudenosaunee/city_kit.md s.2-5, city_plan.json, docs/canon/haudenosaunee.md;
[R] = ruled 22 Nov 2026 by the Haudenosaunee keeper while building this layout, recorded in city_kit.md and
docs/02-decisions-log.md)

| Element                      | Plan (m)                                         | Height (m)                              |
|------------------------------|--------------------------------------------------|-----------------------------------------|
| Datum                        | lake 111 a.s.l.; council ground 125; South Hill top 185 (kit s.3)                          |||
| H1 row block                 | 16 wide (kit 15-18), 116-138 long, long axis due east-west; one block per 150 m cell,       |||
|                              | north-south lane 12-34 m between block ends                                                |||
| storeys, floor to floor  [R] | stone ground floor 3.6 (shops, hearth halls); each timber floor 3.3 (kit "storeys at 3.3")  |||
| window rows per long face    | ONE row per storey: stone floor shopfronts 2.8 x 2.4 every 5.2 m; timber floors tall        |||
|                              | windows 1.1 x 1.95 (sill 0.8) every 2.6 m. 4 storeys = FOUR window rows                    |||
| gallery rails (south face)   | one deck per timber floor, 1.8 deep, at each upper floor level; rail 1.1 high on its edge.  |||
|                              | 4 storeys = THREE decks and THREE rails over the stone floor; north face plain               |||
| wall height              [R] | 3 st 10.2 / 4 st 13.5 / 5 st 16.8 (3.6 + 3.3 per timber floor)                              |||
| barrel roof              [R] | circular arc, rise 4.0 over the 16 m width (a quarter, kit), eaves 0.6 out, 0.5 past gables |||
| ridge (all ridges in a       | 3 st 14.2 (Council Fire, West Shore Works) / 4 st 17.5 (the Rows, South Hill, Long Market   |||
|   district level)        [R] | flanks excepted) / 5 st 20.8 (Lake End, Salt Springs, the hospital). city_plan's 16-17 m    |||
|                              | for d5, d7, d10 are rounded map values; a 4-storey ridge is 17.5 everywhere                 |||
| wall : roof              | 13.5 : 4.0, the wall about 3.4 times the roof rise (kit "walls always taller than the roof") |||
| gable end                    | flat; stone ground floor, smooth horizontal timber panels above, 3 windows per floor and a  |||
|                              | centre door; the arch (a segment, 4 m high over 16 m) filled with horizontal louvres, never |||
|                              | a window in it; the hand-wide bead line is below resolution and not drawn                   |||
| row spacing                  | 46 m pitch: block 16 + gap 30; gaps alternate tram street / garden court (kit s.2)          |||
| row fields  [R, confirmed]  | rows stand in fields of about 6-9 rows between east-west clan-field strips (orchards,      |||
|                              | garden fields, playing fields, woodlots); share of rows per district from its population   |||
|                              | (FRAC below); a third of blocks are long blocks, two cells end to end (11 Nov ruling).     |||
|                              | Result: 9,664 blocks (9,562 before the drone-pass strip fix), about 1,490 km of block,     |||
|                              | about 34,000 upper floors counting a long block as two per floor (canon 26,000 clan houses |||
|                              | plus about 8,000 floors of offices, schools, workshops); confirmed by Laurent 22 Nov 2026   |||
| tram street (30 m gap)       | path 3, elm strip 5, cycle lane 4, grass tram bed 8 with two tracks, path 4, planting 3,    |||
|                              | gallery-front paving 3; elms 12 m tall on the strip by the street's south edge              |||
| the one rail line [R]        | the corridor, on grade through the city: a 24 m ballast bed of four tracks, its stations    |||
|                              | glulam vaults 150 x 30 x 14 over the tracks (L13); the 60 m corridor greenway beside it      |||
| trams                        | forest-green low-floor cars 30 x 2.65 x 3.4 on the street tram beds, never on the lanes     |||
| Long Market                  | covered street 30 wide at y = 600 from x 500 to 4000; vault springs from the 3-storey walls |||
|                              | (10.2) to a 16.2 ridge, between two 3-storey rows (kit H3)                                  |||
| Grand Council hall (H2)      | capsule 110 x 26 at (200, -200), both ends rounded in plan; stone walls 3.5; ridge 14       |||
| council ground               | mown lawn x -350..650, y -1150..80, the hall alone on it                                    |||
| white-pine grove (L1)    [R] | 40 ha disc, r 357, centre (950, -700); old eastern white pines 36-45 m (about three times  |||
|                              | the 14.2 m Council Fire ridges, 2-2.6 times the 17.5 m rows); kit "45-50 m" replaced:      |||
|                              | 50 m would be 3.5 times the rows beside them. Form: bare grey trunk to 45-55 % of height,   |||
|                              | then 4-6 flat, ragged, level branch plates offset round the trunk with sky between,         |||
|                              | a flat-topped irregular head; never a cone, never a spruce spire                           |||
| venues (H5), sunk floors     | Field House 160 x 90 at (1000, -1600), ridge 18; Old Box 120 x 75 at (1900, 0), ridge 18;   |||
|                              | Lake End Arena 150 x 110 at (-3000, 500), ridge 22; long axes east-west                     |||
| Lake End interchange (H3)    | 300 x 60 at (-2350, 1350), 22 high (unnamed in V2; drawn because it is there)               |||
| the tower (H4)               | 70 m at (-2750, 1750): NOT drawn (canon: V2 does not show the tower; at 7.1 km it is 0.6     |||
|                              | degrees, a pin that the renderer enlarges into a lighthouse, r153)                          |||
| Onondaga Lake                | city_plan polygon, 7.6 x 1.6 km, no islands; 100 m public shore park round it               |||
| lowland                      | 111.5 at the shore rising to 125 at the council ground and 128 at the South Hill foot       |||
| South Hill escarpment    [R] | the hill top (185, at 2200, -3400) is the brink of a north-facing limestone escarpment     |||
|                              | (the Onondaga limestone): a bare rock shelf, then 57 m of fall over 320 m, steepest at the  |||
|                              | top (about 21 degrees), flattening to the foot at 128. The rows of South Hill (district d5) |||
|                              | begin at the foot, about 0.33 km out (kit V2 said 0.6 km; at 0.6 km a 75 m eye sees the    |||
|                              | first row hide the next dozen and the slope fills half the frame). The upper slope wooded   |||
|                              | (maples, oaks), every crown kept under the sight line to the first rows (10.4 deg down)     |||
| horizon                      | flat lowland north beyond the lake and the band; low wooded hills far left (west, 20-30 km, |||
|                              | up to 110 m over the plain); nothing pointed                                                |||
| camera (V2)              [R] | on the rock at the brink, eye 187.6 (76.6 m over the lake), looking 326 deg (the kit's     |||
|                              | "about 330"; 326 puts the lake left of centre, the hall at the centre, the grove right of  |||
|                              | it), level, horizontal field 40 deg (a 50 mm lens on full frame; kit "long lens" read as    |||
|                              | "not wide"), lens shift so the horizon sits 30 % down the frame                            |||
| sun                          | from 125 deg (ESE), 26 deg up: an October morning, behind the camera's right shoulder,      |||
|                              | shadows falling away and to the left; south faces and east gables lit                       |||
| haze                         | exponential, 1/e at 6.5 km (the kit's "deep haze"; state it in words too)                  |||

What the true geometry gives (why the frame looks as it does): from 76 m over the lake the whole city lies within about
ten degrees under the horizon. The first rows at the escarpment foot show all four window rows and three gallery rails;
each row behind shows its roof plus a falling sliver of its top floor (about 3.5 m at 0.5 km, 1 m at 2 km), so the far
city reads as level barrel ridges to the haze. The lake, seen along its length from its south-east end, is a thin
bright band low on the left, far wider than tall. The grove's crowns rise above the rows right of centre; the hall's
long low roof lies on its lawn at the centre.

DRONE (view drone_length; keeper, 22 Nov 2026, Laurent's request for a view that shows the city's LENGTH)
| camera       | 300 m over the ground at (2600, -2050) in the South Hill row field (eye about 428 m a.s.l.), looking 293 deg |
|              | (WNW, 23 deg off the row axis), pitch -11 deg, horizontal field 52 deg (about 35 mm), principal point centred |
| why there    | looking along the rows the hall is seen end-on; from the south-east it is seen 35 deg off its axis (about     |
|              | 105 px wide at 3 km). The grove (2.1 km) then stands in front of the hall, which shows ABOVE the crowns on its |
|              | open lawn, the lake band beyond it (4.6-12 km). The nearest row field fills the bottom (four storeys read at   |
|              | 0.6-1 km). Further east the hall shrinks under 60 px; further west the grove fills half the frame or the       |
|              | camera looks into its clearing (not allowed, city kit V4)                                                    |
| row-field fix| the first drone pass showed an 11-pitch (500 m) empty band in South Hill: the V2 hall-clearing strip sat     |
|          [R] | beside the district's own strip. It now REPLACES it (rows kept at -1760..-1540), so no strip is wider than six |
|              | pitches (city kit H1 row fields). Block count 9,562 -> 9,664. V2 re-run: same frame, foreground courts differ |
| drone style  | street elms one low flattened matte crown each, overlapping into a plain canopy line (no lumpy balls);       |
|              | woodlot strips as real low autumn canopy to 3 km; courts as east-west beds; clan-field strips one use per    |
|              | 650 m segment (orchard tree rows, garden beds, mown playing fields, woodlots), never a quilt; the council     |
|              | lawn mown with a stone kerb; the grove a closed dark under-canopy (hemlock and young pine, 11-24 m) with old   |
|              | pines 30-46 m standing out of it in loose groups, all crown above 20 m: 4-6 ragged flat tiers pushed to one    |
|              | side, a tier or two missing, some heads with a bare spike. The V2 grammar (bare trunks with sky between) seen  |
|              | from above read as a plantation of sticks                                                                    |
| haze         | 1/e at 8 km                                                                                                  |
| not drawn    | the tower (out of frame and never named), ridge hoods, smoke, chimneys, skylights, people, laundry, wires     |
Tuning: --drone x,y,az,pitch,hfov overrides the camera (the committed view is the one above).

V2 OPTION (--v2, 22 Nov 2026; Laurent: "modern architecture is precise, and that is fine; what makes pictures real is
the small artefacts in and around the streets, the weather, the wear and the people"). Writes haud_<view>_v2.png and
never touches the originals. Every rule above holds unchanged (one-direction rows, storeys by window rows and rails,
barrel roofs with flat gable ends, row fields of 6-9 rows between clan-field strips, density, grove and hall, no tower,
no hoods or smoke, no cross block). Precise architecture, small jitter only:
| block width     | 16 m +-3 % (15.5-16.5, inside the kit's 15-18); the roof rise stays 4.0 so all ridges stay level      |
| setback         | each block +-0.6 m north-south off its row line (rows stay one direction)                             |
| timber          | each floor (one clan house) its own tone +-3 %, a soft 22 m tonal drift along the wall; 15 % of windows |
|                 | warm (curtains) instead of dark glass                                                                 |
| gable end       | canon 3 windows a floor and the centre door kept; a dark elm-bark door-board with the small clan       |
|                 | plaque above it beside the door (side varies; plain, no text); ground-floor windows vary (a wide shop  |
|                 | window or a stair door on some ends)                                                                  |
| roofs           | 380 m tonal weathering +-4 %, the sun-side flank a shade lighter, a second solar strip on some roofs    |
| ground          | 85 m and 330 m tonal drift +-6 % (not on water, plazas, ballast); dew-cooled grass in shade             |
| courts          | east-west beds of uneven length in October tones; worn play patches (30 %), desire paths (45 %)         |
| clan fields     | segment cuts lean a little; orchard trees jittered, sized and gapped; playing fields as 110 x 60 m      |
|                 | pitches with worn goal creases in rough grass                                                         |
| trees           | escarpment crowns from 95 m out (was 55), small, muted, of many small lumps, a few bare; street elms  |
|                 | uneven (gaps, young trees); the V2 grove a broken                                                   |
|                 | under-canopy with ragged old pines in loose groups; drone woodlots with varied crowns and evergreens   |
| light           | softer (ambient 0.54, sun 0.56) and a little low mist over the lake and low ground                    |
LIFE LAYER (plain matte boxes; people only under 1.5 km (V2) / 1.25 km (drone), objects under 1.7 km): trams in the
cooperative liveries (forest green; rust and cream; indigo and cream; one livery per line) ON the rails with a raised
pantograph; glulam contact-wire poles every 40 m with a short arm; tram stops (staggered pale platforms, a glulam
shelter, a few people 1 m behind the edge); cyclists and cargo trikes on the cycle lanes; walkers on the paths;
parked bikes at gallery fronts; gallery life (laundry on 1-3 bays of one floor on about one block in seven, firewood,
plants, braided corn, a bike); court life (children on worn patches, log swing frames, corn racks, squash heaps,
someone at the beds, a laundry line in one court in twenty); clan fields (low solar field robots with pickers,
squash heaps with ash baskets, orchard crates, lacrosse goals). Not drawn: smoke, hoods, flags, text, wires, vans.

CITY LAYERS (--v2, 22 Nov 2026; Laurent: "irregularity comes from eras, not noise"; city kit section 10). Each row
field, or a 0.6-1.2 km stretch of one (ERA_ZONES, era_field), is built in one era; ridges stay level in a field.
| era              | where (km)                                  | plan                                   | look                                              |
| 1 Fire Town      | Council Fire -0.5..+0.5, +0.1..+1.0; creek   | 68-106 m blocks on old lots, 13.8-14.4 | 3 storeys (district - 1, min 3), darkest timber,  |
|   1690s-1820s    | terrace -1.35..-0.6, -2.4..-1.85             | wide, setbacks +-1.5; flagstone lanes, | coursed stone, small windows, darkest patched     |
|                  |                                              | no trams; the Old Trail lane cuts them | shingle, no solar; wide old trees under the eaves |
| 2 Canal rows     | Council Fire; Lake End round the station;    | 110-126 m, 15 wide, lanes 24-38        | TWO coursed limestone storeys, tall narrow        |
|   1828-1890s     | Salt Springs well-house; Long Market rows;   |                                        | windows, dark patched shingle, few solar          |
|                  | Quarry Rows at the escarpment foot           |                                        |                                                   |
| 3 Tram rows      | Creek Valley N, inner Eastern/Western Rows,  | canon H1 grammar                       | silver-grey timber, solar on a quarter            |
|   1900s-1950s    | South Hill, Long Market behind its rows      |                                        |                                                   |
| 4 Concrete age   | middle Eastern/Western Rows, Creek Valley S, | most blocks long (240-320 m)           | pale concrete ground floor, grey-brown timber,    |
|   1955-1985      | West Shore Works                             |                                        | wide windows and shopfronts                       |
| 5 Glulam rows    | Lake End, Salt Springs, hospital side, outer | 16.5 wide                              | crisp stone, light timber, solar on most          |
|   1986-2015      | Eastern/Western Rows                         |                                        |                                                   |
| 6 New rows       | Outlet Rows, band ends, the South Hill field | 17 wide; rebuilt blocks (1 in 11 in    | honey timber, crisp pale stone, new warmer        |
|   2016-2035      | at -1.77..-1.53; rebuilt blocks              | older fields) keep storeys and lot     | shingle, solar along the whole south flank        |
Also: the 1870s Old Station hall (120 x 24, stone walls 5 m, ridge 12.5) beside Council Fire station; FORCE_REBUILT and
FORCE_KEPT fix the rebuilt-block hash where the V2 foreground sees it (composition, not a rule). --no-layers with --v2
draws the pre-layers v2 look.

Usage: python build_layout.py [view ...] [--v2 [--no-layers]] [--ss 2] [--scale 1.0] [--out DIR] [--suffix S]
Needs numpy and Pillow only. Writes haud_<view>.png (3840 x 2160 at scale 1); v2_south_hill about 90 s, drone_length
about 70 s.
"""
import argparse
import json
import math
import os
import time

import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
PLAN = os.path.join(ROOT, "canon", "haudenosaunee", "city_plan.json")

LAT0, LON0 = 43.05, -76.15
KX = math.cos(math.radians(LAT0)) * 111320.0
KY = 111130.0
R_EFF = 7.43e6            # earth radius x 7/6 (standard refraction)

# ------------------------------------------------------------------ heights (dimension table)
GF = 3.6                  # stone ground floor
FL = 3.3                  # timber floor
BW = 16.0                 # block width
RISE = 4.0                # roof rise
EAVE = 0.6
PITCH_Y = 46.0            # row pitch (block 16 + gap 30)
CELL_X = 150.0            # lane spacing
Z_LAKE = 111.0


def wall_h(n):
    return GF + (n - 1) * FL


# ------------------------------------------------------------------ colours (lit base tones, matte)
def C(*v):
    return np.array(v, np.float32)


STONE = C(168, 165, 156)
TIMBER_A = C(150, 120, 84)     # honey-brown
TIMBER_B = C(138, 134, 126)    # weathered silver-grey
GLASS = C(52, 60, 68)
GLASS_SKY = C(118, 130, 140)
DOOR = C(74, 60, 48)
LOUVRE = C(98, 88, 76)
LOUVRE_D = C(66, 58, 50)
DECK = C(170, 146, 112)
RAIL = C(182, 160, 126)
SHINGLE = C(84, 76, 68)
SHINGLE_P = C(112, 102, 88)
SOLAR = C(46, 54, 66)
LAKE = C(186, 198, 204)
CREEK = C(120, 140, 140)
PATH = C(168, 164, 154)
GRASS = C(108, 124, 74)
TRAMBED = C(100, 118, 70)
RAILC = C(84, 88, 80)
CYCLE = C(132, 128, 120)
LAWN = C(122, 142, 84)
PARK = C(104, 122, 72)
PARK_T = C(80, 94, 58)
GARDEN = [C(108, 114, 68), C(150, 132, 82), C(186, 158, 86), C(126, 104, 80), C(96, 108, 66)]
FIELDS = [C(178, 158, 110), C(130, 108, 86), C(118, 128, 82), C(104, 110, 70), C(92, 86, 62), C(160, 146, 104)]
WOODS = [C(150, 98, 58), C(178, 144, 66), C(112, 104, 62), C(88, 92, 60), C(160, 70, 48)]
SLOPE = [C(132, 124, 82), C(116, 112, 72), C(146, 128, 86), C(124, 120, 104)]
ROCK = C(156, 154, 146)
BALLAST = C(150, 146, 138)
PLAZA = C(172, 168, 158)
GROVE_FLOOR = C(76, 74, 60)
PINE = C(58, 72, 56)
TRUNK = C(112, 104, 94)
TRAM = C(40, 82, 56)
TRAM_ROOF = C(130, 134, 130)
ELM = [C(156, 152, 72), C(140, 146, 74), C(170, 150, 66), C(118, 130, 70)]
ELM_MATTE = [C(150, 144, 88), C(136, 138, 90), C(156, 140, 84), C(122, 126, 84)]   # drone: muted, one low mass
MAPLE = [C(186, 64, 40), C(204, 104, 40), C(214, 160, 52), C(168, 48, 36), C(196, 140, 48)]
HAZE = C(206, 210, 212)
SKY_TOP = C(150, 176, 204)

SUN_AZ, SUN_EL = 125.0, 26.0


def sun_vec():
    a, e = math.radians(SUN_AZ), math.radians(SUN_EL)
    return np.array([math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e)])


# ------------------------------------------------------------------ hashing
M32 = np.uint64(0xFFFFFFFF)


def h01(*args):
    """Deterministic hash of integer arrays -> float in [0, 1)."""
    h = np.uint64(2166136261)
    for i, a in enumerate(args):
        a = np.asarray(a).astype(np.int64).astype(np.uint64)
        h = (h ^ ((a + np.uint64(0x9E3779B9 * (i + 1))) & M32)) * np.uint64(16777619) & M32
        h = h ^ (h >> np.uint64(13))
        h = (h * np.uint64(0x5BD1E995)) & M32
        h = h ^ (h >> np.uint64(15))
    return (h & np.uint64(0xFFFFFF)).astype(np.float64) / float(0x1000000)


def vnoise(x, y, cell, seed):
    """Smooth value noise in [0, 1): bilinear between hashed lattice values."""
    gx, gy = x / cell, y / cell
    ix, iy = np.floor(gx), np.floor(gy)
    fx, fy = gx - ix, gy - iy
    fx, fy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
    a = h01(ix, iy, seed); b = h01(ix + 1, iy, seed)
    c = h01(ix, iy + 1, seed); d = h01(ix + 1, iy + 1, seed)
    return (a * (1 - fx) + b * fx) * (1 - fy) + (c * (1 - fx) + d * fx) * fy


# ------------------------------------------------------------------ plan
def ll(p):
    return ((p[0] - LON0) * KX, (p[1] - LAT0) * KY)


PLAN_D = json.load(open(PLAN))
DISTRICTS = {}
for d in PLAN_D["districts"]:
    DISTRICTS[int(d["id"][1:])] = dict(key=d["key"], ring=[ll(p) for p in d["ring"]], storeys=d["storeys"])
LAKE_RING = [ll(p) for p in PLAN_D["water"][0]["ring"]]
CREEK_RING = [ll(p) for p in PLAN_D["water"][1]["ring"]]
GREENWAYS = {g["name"]: [ll(p) for p in g["path"]] for g in PLAN_D["greenways"]}
STATIONS = [ll((s["lon"], s["lat"])) for s in PLAN_D["transit"]["lines"][0]["stations"]]

STOREYS = {1: 3, 2: 5, 3: 5, 4: 4, 5: 4, 6: 4, 7: 4, 8: 4, 9: 3, 10: 4}
# row-grid offsets per district; d1 and d4 share theirs so the Long Market street (y = 600) is one gap through both
YOFF = {d: (d * 17.3) % PITCH_Y for d in DISTRICTS}
XOFF = {d: (d * 53.7) % CELL_X for d in DISTRICTS}
YOFF[1] = YOFF[4] = (600.0 - 31.0) % PITCH_Y
XOFF[1] = XOFF[4] = 20.0
MARKET_Y, MARKET_X0, MARKET_X1 = 600.0, 500.0, 4000.0

CAM_XY = (2200.0, -3400.0)
# drone length view: 300 m over the South Hill rows, looking west-north-west along the rows
DRONE_XY = (2600.0, -2050.0)
DRONE_AGL = 300.0
DRONE_AZ, DRONE_PITCH, DRONE_HFOV = 293.0, -11.0, 52.0
STYLE = {"drone": False}   # set per view in render(); the drone view paints courts and clan fields in more detail
IRR = {"on": False}        # --v2: precise architecture with small jitter, plus the life layer (see V2 OPTION)
HILL_TOP = 185.5
HILL_C = (CAM_XY[0] + 150 * math.sin(math.radians(146)), CAM_XY[1] + 150 * math.cos(math.radians(146)))
PLATEAU_R, ESC_L = 153.0, 320.0
GROVE_C, GROVE_R = (950.0, -700.0), 357.0
LAWN_BOX = (-350.0, 650.0, -1150.0, 80.0)
HALL = dict(x=200.0, y=-200.0, L=110.0, Wd=26.0, wall=3.5, ridge=14.0)
VENUES = [  # x, y, length E-W, width N-S, ridge over ground, spring height
    (1000.0, -1600.0, 160.0, 90.0, 18.0, 2.0),
    (1900.0, 0.0, 120.0, 75.0, 18.0, 2.0),
    (-3000.0, 500.0, 150.0, 110.0, 22.0, 2.0),
]
INTERCHANGE = (-2350.0, 1350.0, 300.0, 60.0, 22.0, 3.0)
HOSPITAL = (2600.0, -2000.0)
CAMPUS = (1600.0, -2300.0)

# ------------------------------------------------------------------ land use raster (10 m)
LU_X0, LU_Y0, LU_RES = -40000.0, -12000.0, 10.0
LU_NX, LU_NY = 6400, 5000
FIELD, BUILT, WATER, PARKU, LAWNU, WOOD, TRACK, OPEN, GROVE, SLOPEU, ROCKU, CREEKU = range(12)


def lu_px(pts):
    return [((x - LU_X0) / LU_RES, (y - LU_Y0) / LU_RES) for x, y in pts]


def polyline_offset(path, off):
    out = []
    for i, (x, y) in enumerate(path):
        a = path[max(i - 1, 0)]
        b = path[min(i + 1, len(path) - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        n = math.hypot(dx, dy) or 1.0
        out.append((x - dy / n * off, y + dx / n * off))
    return out


def corridor_track():
    """The corridor's track line: through its stations, west to east."""
    return sorted(STATIONS, key=lambda p: p[0])


def build_landuse():
    lu = Image.new("L", (LU_NX, LU_NY), FIELD)
    di = Image.new("L", (LU_NX, LU_NY), 0)
    dl = ImageDraw.Draw(lu)
    dd = ImageDraw.Draw(di)
    for k, d in DISTRICTS.items():
        dl.polygon(lu_px(d["ring"]), fill=BUILT)
        dd.polygon(lu_px(d["ring"]), fill=k)

    def line(path, width_m, val):
        pts = lu_px(path)
        w = max(1, int(round(width_m / LU_RES)))
        dl.line(pts, fill=val, width=w)
        r = w / 2
        for x, y in pts:
            dl.ellipse((x - r, y - r, x + r, y + r), fill=val)

    def disc(c, r, val):
        x, y = (c[0] - LU_X0) / LU_RES, (c[1] - LU_Y0) / LU_RES
        rr = r / LU_RES
        dl.ellipse((x - rr, y - rr, x + rr, y + rr), fill=val)

    def box(x0, x1, y0, y1, val):
        dl.rectangle(lu_px([(x0, y0), (x1, y1)]), fill=val)

    line(GREENWAYS["Onondaga Creek greenway"], 300.0, PARKU)
    line(GREENWAYS["Corridor greenway"], 60.0, PARKU)
    line(LAKE_RING + [LAKE_RING[0]], 200.0, PARKU)      # 100 m shore park
    dl.polygon(lu_px(LAKE_RING), fill=WATER)
    line(corridor_track(), 24.0, TRACK)
    box(*LAWN_BOX, LAWNU)
    disc(GROVE_C, GROVE_R, GROVE)
    # the South Hill: wooded crown and escarpment
    disc(HILL_C, PLATEAU_R + ESC_L + 20.0, SLOPEU)
    disc(HILL_C, PLATEAU_R + 4.0, ROCKU)
    for (x, y, L, Wd, *_r) in VENUES + [INTERCHANGE]:
        box(x - L / 2 - 25, x + L / 2 + 25, y - Wd / 2 - 25, y + Wd / 2 + 25, OPEN)
    for (sx, sy) in STATIONS:
        box(sx - 95, sx + 95, sy - 30, sy + 30, OPEN)
    if LAYERS_AT_LOAD:
        ox, oy, oL, oW = OLD_STATION_LU
        box(ox - oL / 2 - 20, ox + oL / 2 + 20, oy - oW / 2 - 4, oy + oW / 2 + 20, OPEN)
    # Onondaga Creek water line (12 m) last
    cr = CREEK_RING
    half = len(cr) // 2
    pts = lu_px(cr[:half])
    dl.line(pts, fill=CREEKU, width=2)
    return np.array(lu, np.uint8), np.array(di, np.uint8)


import sys as _sys
LAYERS_AT_LOAD = "--v2" in _sys.argv and "--no-layers" not in _sys.argv
OLD_STATION_LU = (-523.0, 1343.0, 120.0, 24.0)     # the same hall as OLD_STATION below
LU, DI = build_landuse()


def lu_at(x, y):
    ix = np.clip(((np.asarray(x) - LU_X0) / LU_RES).astype(np.int64), 0, LU_NX - 1)
    iy = np.clip(((np.asarray(y) - LU_Y0) / LU_RES).astype(np.int64), 0, LU_NY - 1)
    return LU[iy, ix], DI[iy, ix]


# ------------------------------------------------------------------ terrain
LAKE_AXIS = ((-2000.0, 1300.0), (-7400.0, 6600.0))


def z_low(x, y):
    (ax, ay), (bx, by) = LAKE_AXIS
    vx, vy = bx - ax, by - ay
    t = np.clip(((x - ax) * vx + (y - ay) * vy) / (vx * vx + vy * vy), 0, 1)
    d = np.hypot(x - (ax + t * vx), y - (ay + t * vy)) - 800.0
    d = np.maximum(d, 0.0)
    z = 111.5 + 16.5 * np.clip(d / 3400.0, 0, 1) ** 0.75
    # low wooded hills far west (20-30 km out on the left of the V2 frame)
    wx = np.clip((-15000.0 - x) / 9000.0, 0, 1)
    wy = np.clip((14000.0 - y) / 10000.0, 0, 1)
    ripple = 0.65 + 0.35 * np.sin(x / 2300.0 + 1.3) * np.cos(y / 3100.0)
    z = z + 110.0 * (wx ** 1.4) * wy * ripple
    return z


def terrain(x, y):
    x = np.asarray(x, np.float64)
    y = np.asarray(y, np.float64)
    z = z_low(x, y)
    r = np.hypot(x - HILL_C[0], y - HILL_C[1])
    t = np.clip((r - PLATEAU_R) / ESC_L, 0, 1)
    hill = HILL_TOP - z
    z = np.where(r < PLATEAU_R + ESC_L, z + hill * (1 - t) ** 2, z)  # concave escarpment, steepest at the brink
    lu, _ = lu_at(x, y)
    z = np.where(lu == WATER, Z_LAKE, z)
    return z


DRONE_Z = float(terrain(np.array([DRONE_XY[0]]), np.array([DRONE_XY[1]]))[0]) + DRONE_AGL


# Row fields [R]: canon holds 1.6 M in 26,000 clan houses (6,500 blocks, about 1,200 km of block) on 180 km2 at
# 8,900/km2, while the kit's grammar (rows 46 m apart) fills every district at about 35,000/km2 net. So rows stand in
# ROW FIELDS of parallel rows separated by east-west CLAN-FIELD strips (orchards, garden fields, playing fields,
# woodlots), all one direction; the share of rows per district follows its population (pop / (60 x residential
# floors), plus a quarter for schools, offices, workshops). Council Fire keeps every row it has room for.
FRAC = {1: 1.0, 2: 0.6, 3: 0.62, 4: 0.68, 5: 0.62, 6: 0.5, 7: 0.5, 8: 0.5, 9: 0.4, 10: 0.4}
FIELD_P = 12                                   # rows per row-field + clan-field period (552 m)
PHASE = {}


def _set_phase():
    for k in DISTRICTS:
        PHASE[k] = int(h01(k, 77) * FIELD_P)
    # South Hill: the rows at the escarpment foot open a row field (the near rows are rows, not a strip)
    PHASE[5] = int(round((-3130.0 - YOFF[5]) / PITCH_Y)) - 1


_set_phase()


def row_in_field(ri, k):
    ri = np.asarray(ri, np.int64)
    k = np.asarray(k, np.int64)
    fr = np.array([FRAC.get(i, 1.0) for i in range(12)])[k]
    ph = np.array([PHASE.get(i, 0) for i in range(12)])[k]
    q = np.floor_divide(ri - ph, FIELD_P)
    nr = np.round(fr * FIELD_P + (h01(q, k, 88) - 0.5) * 2.0)
    out = (np.mod(ri - ph, FIELD_P) < nr) | (fr >= 1.0)
    # South Hill: rows at the escarpment foot; a clan-field strip south of the council ground, so the Grand Council
    # hall's roof clears the rows from the hill (V2 shows it "on its lawn"). That strip REPLACES the district's own
    # strip there (rows kept from -1760 to -1540), so no strip is wider than six row-pitches (city kit H1 row fields;
    # the first build left an 11-pitch, 500 m gap here, visible from the drone view)
    yr = YOFF[5] + ri * PITCH_Y
    out = np.where(k == 5, (out | (yr < -2850.0) | ((yr >= -1760.0) & (yr <= -1540.0)))
                   & ~((yr > -1540.0) & (yr < -1250.0)), out)
    return out


def clan_strip_use(x, y):
    """Drone style: which built ground lies in a clan-field strip, and its use value ch (orchard < 0.35, garden field
    < 0.62, playing field < 0.8, woodlot above). The same rule as shade_ground, so trees and ground agree."""
    lu, di = lu_at(x, y)
    dib = di.astype(np.int64)
    yo = np.array([YOFF.get(i, 0.0) for i in range(12)])[dib]
    r = np.floor((y - yo) / PITCH_Y).astype(np.int64)
    strip = (lu == BUILT) & ~row_in_field(r, dib)
    return strip, strip_ch(x, y, dib)


# ------------------------------------------------------------------ city layers (--v2; city kit section 10)
# Laurent, 22 Nov 2026: real cities are centuries of layered planning; irregularity comes from ERAS, each with its own
# street pattern, height band, materials and wear, not from noise. Onondaga's eras (canon/haudenosaunee/city_kit.md
# section 10, "City layers"): 1 Fire Town (1690s-1820s), 2 Canal rows (1828-1890s), 3 Tram rows (1900s-1950s),
# 4 Concrete-age rows (1955-1985), 5 Glulam rows (1986-2015), 6 New rows (2016-2035; also about one block in eleven
# rebuilt in older fields). Each row field (or a 600-1,200 m stretch of one) was built in one era, so ridges stay
# level inside a field; Fire Town pockets stand one storey under their district (never under 3). The council ground,
# the hall and the grove are never layered.
LAYERS = {"on": False}
ERA_ZONES = [   # (district, x0, x1, y0, y1, era); the first match wins
    (1, -480.0, 480.0, 90.0, 1000.0, 1),        # Fire Town: the first fixed town above the council ground
    (7, -1350.0, -620.0, -2400.0, -1850.0, 1),  # the creek-terrace pocket on Onondaga Creek's west bank
    (5, 1440.0, 1925.0, -3200.0, -2835.0, 2),   # Quarry Rows at the escarpment foot (the stone of every ground floor)
    (5, -400.0, 5000.0, -1765.0, -1530.0, 6),   # South Hill: new rows on a former clan field (2020s)
    (5, 2215.0, 5000.0, -3200.0, -600.0, 5),    # South Hill east: the hospital side (1990s-2000s)
    (2, -2000.0, 300.0, -300.0, 1500.0, 2),     # Lake End's canal town, round the 1870s station hall
    (3, -4300.0, -3300.0, 4800.0, 5800.0, 2),   # Salt Springs: the salt rows round the well-house
    (4, 1500.0, 2600.0, 200.0, 1000.0, 2),      # the Long Market's own rows (1850s galleries)
]
# per-era look: timber, stone, stone storeys, shingle tone, repair patches, solar share, window grid
#   window grid: (spacing, open from, open to, sill, head) on the timber floors; shopfronts (spacing, from, to, top)
ERA_LOOK = {
    1: dict(stone=C(146, 142, 133), sto=1, sh=0.84, patch=4, solar=0.0, deck=0.78, rail=0.8,
            win=(3.3, 1.05, 2.0, 0.95, 2.4), shop=(6.0, 1.6, 3.6, 2.3)),
    2: dict(stone=C(162, 159, 150), sto=2, sh=0.9, patch=3, solar=0.1, deck=0.86, rail=0.86,
            win=(2.8, 0.95, 1.85, 0.7, 2.8), shop=(5.2, 1.3, 3.5, 2.6)),
    3: dict(stone=STONE * 0.97, sto=1, sh=0.97, patch=2, solar=0.25, deck=0.95, rail=0.95,
            win=(2.6, 0.75, 1.85, 0.8, 2.75), shop=(5.2, 0.9, 3.7, 2.75)),
    4: dict(stone=C(184, 182, 174), sto=1, sh=1.0, patch=2, solar=0.3, deck=0.95, rail=0.95,
            win=(3.2, 0.5, 2.45, 0.95, 2.45), shop=(6.4, 0.6, 5.6, 2.9)),
    5: dict(stone=STONE * 1.02, sto=1, sh=1.05, patch=1, solar=0.6, deck=1.0, rail=1.0,
            win=(2.6, 0.6, 1.95, 0.7, 2.8), shop=(5.2, 0.7, 4.1, 2.9)),
    6: dict(stone=C(186, 182, 172), sto=1, sh=1.0, patch=0, solar=1.0, deck=1.06, rail=1.05,
            win=(2.4, 0.45, 1.95, 0.45, 2.9), shop=(5.2, 0.5, 4.5, 3.0)),
}
SHINGLE_NEW = C(104, 90, 74)       # new shingle: a shade warmer and lighter; it darkens over about fifteen years
TIMBER_OLD = C(108, 103, 95)      # Fire Town: re-clad board by board for three centuries, darkest silver-grey
TIMBER_CANAL = C(116, 111, 102)
TIMBER_CONC = C(144, 128, 106)     # sawn grey-brown of the concrete age
TIMBER_NEW = C(160, 129, 92)       # fresh honey-brown
# the Old Trail lane: the east-west trail of the moving-town centuries, kept as a flagstone lane through Fire Town
# from the creek ford to the Long Market's west end (attested: the Great Trail ran east-west through Onondaga country)
TRAIL = [(-470.0, 150.0), (-260.0, 232.0), (-40.0, 300.0), (200.0, 400.0), (480.0, 560.0)]
TRAILC = C(150, 143, 130)
OLD_STATION = (-523.0, 1343.0, 120.0, 24.0, 12.5, 5.0)   # the 1870s railway hall beside Council Fire station


def era_base(k, x, y):
    """Field era from the district default and the explicit zones (vectorised). Returns (era, explicit)."""
    k = np.asarray(k, np.int64)
    x = np.asarray(x, np.float64)
    y = np.asarray(y, np.float64)
    e = np.full(np.broadcast(k, x, y).shape, 3, np.int64)
    e = np.where(k == 1, 2, e)
    e = np.where((k == 2) | (k == 3), 5, e)
    e = np.where(k == 4, np.where(x < 3500.0, 3, 4), e)
    e = np.where(k == 6, np.select([x < 8500.0, x < 12000.0, x < 14500.0], [3, 4, 5], 6), e)
    e = np.where(k == 7, np.where(y > -3000.0, 3, 4), e)
    e = np.where(k == 8, np.select([x > -6000.0, x > -9500.0, x > -12000.0], [3, 4, 5], 6), e)
    e = np.where(k == 9, 4, e)
    e = np.where(k == 10, 6, e)
    ex = np.zeros(e.shape, bool)
    for (kk, x0, x1, y0, y1, ee) in reversed(ERA_ZONES):
        m = (k == kk) & (x >= x0) & (x < x1) & (y >= y0) & (y < y1)
        e = np.where(m, ee, e)
        ex |= m
    return e, ex


def era_field(k, ri, x, y):
    """Era of a row field stretch: the base era, with about one stretch in five of the Tram, Concrete and Glulam
    belts built one era earlier or later (fields 600-1,200 m long are each one era)."""
    e, ex = era_base(k, x, y)
    k = np.asarray(k, np.int64)
    ri = np.asarray(ri, np.int64)
    ph = np.array([PHASE.get(i, 0) for i in range(12)])[k]
    q = np.floor_divide(ri - ph, FIELD_P)
    seg = np.floor((np.asarray(x, np.float64) + 900.0 * h01(q, k, 903)) / (600.0 + 600.0 * h01(q, k, 904)))
    h = h01(q, seg, k, 901)
    mix = ~ex & (e >= 3) & (e <= 5)
    e = np.where(mix & (h < 0.1), np.maximum(e - 1, 3), np.where(mix & (h < 0.2), np.minimum(e + 1, 6), e))
    return e


def era_cell_vec(k, r, c):
    """Field era of a row cell (district k, row r, lane cell c), from the cell centre; ground and blocks agree."""
    k = np.asarray(k, np.int64)
    yo = np.array([YOFF.get(i, 0.0) for i in range(12)])[k]
    xo = np.array([XOFF.get(i, 0.0) for i in range(12)])[k]
    return era_field(k, r, xo + (np.asarray(c) + 0.5) * CELL_X, yo + np.asarray(r) * PITCH_Y + 8.0)


def e1_span(k, r, c):
    """Fire Town block in its 150 m cell: 68-106 m long, set anywhere in the cell (old lots), 13.8-14.4 m wide."""
    L = 68.0 + 38.0 * h01(r, c, k, 911)
    u0 = 6.0 + (CELL_X - L - 12.0) * h01(r, c, k, 912)
    return u0, L


def trail_y(x):
    xs = np.array([p[0] for p in TRAIL])
    ys = np.array([p[1] for p in TRAIL])
    return np.interp(x, xs, ys, left=np.nan, right=np.nan)


def trail_dist(x, y):
    d = np.full(np.shape(x), 1e9)
    for (ax, ay), (bx, by) in zip(TRAIL[:-1], TRAIL[1:]):
        vx, vy = bx - ax, by - ay
        t = np.clip(((x - ax) * vx + (y - ay) * vy) / (vx * vx + vy * vy), 0, 1)
        d = np.minimum(d, np.hypot(x - (ax + t * vx), y - (ay + t * vy)))
    return d


def cut_by_trail(bx0, bx1, yb, bw, half=6.0):
    """Split a Fire Town block where the Old Trail lane crosses its row; keep parts over 24 m."""
    xs = np.arange(bx0, bx1 + 0.5, 1.0)
    ty = trail_y(xs)
    hit = np.isfinite(ty) & (ty > yb - half) & (ty < yb + bw + half)
    if not hit.any():
        return [(bx0, bx1)]
    parts, start = [], None
    for x, hh in zip(xs, hit):
        if not hh and start is None:
            start = x
        if hh and start is not None:
            parts.append((start, x))
            start = None
    if start is not None:
        parts.append((start, bx1))
    return [(a, b) for a, b in parts if b - a > 24.0]


# ------------------------------------------------------------------ blocks
def make_blocks():
    """Every H1 block inside the districts: one per 150 m cell per row, fully on BUILT land."""
    blocks = []
    for k, d in DISTRICTS.items():
        xs = [p[0] for p in d["ring"]]
        ys = [p[1] for p in d["ring"]]
        y0 = math.floor((min(ys) - YOFF[k]) / PITCH_Y) * PITCH_Y + YOFF[k]
        x0 = math.floor((min(xs) - XOFF[k]) / CELL_X) * CELL_X + XOFF[k]
        rows = np.arange(y0, max(ys), PITCH_Y)
        cols = np.arange(x0, max(xs), CELL_X)
        RY, CX = np.meshgrid(rows, cols, indexing="ij")
        RY, CX = RY.ravel(), CX.ravel()
        ri = np.round((RY - YOFF[k]) / PITCH_Y).astype(np.int64)
        ci = np.round((CX - XOFF[k]) / CELL_X).astype(np.int64)
        lane = 12.0 + 22.0 * h01(ri, ci, k)
        jit = (h01(ci, ri, k + 50) - 0.5) * 6.0
        bx0 = CX + lane / 2 + jit
        bx1 = CX + CELL_X - lane / 2 + jit
        ok = np.ones(RY.shape, bool)
        for fx in (0.0, 0.5, 1.0):
            for fy in (0.0, 0.5, 1.0):
                lu, di = lu_at(bx0 + (bx1 - bx0) * fx, RY + BW * fy)
                ok &= (lu == BUILT) & (di == k)
        ok &= h01(ri, ci, k + 99) > 0.03          # a few cells left as orchard courts
        ok &= row_in_field(ri, np.full(ri.shape, k))
        cam_d = np.hypot((bx0 + bx1) / 2 - CAM_XY[0], RY + 8 - CAM_XY[1])
        if IRR["on"]:     # --v2: gaps near the hill camera whose south row is not drawn still get street life
            lg, dg = lu_at((bx0 + bx1) / 2, RY + BW + 15.0)
            gh = (lg == BUILT) & (dg == k) & row_in_field(ri, np.full(ri.shape, k)) & (cam_d < 700.0) & \
                ~(ok & (cam_d > 300.0))
            eg = era_field(np.full(ri.shape, k), ri, CX + CELL_X / 2, RY + 8.0) if LAYERS["on"] else \
                np.zeros(ri.shape, np.int64)
            for i in np.nonzero(gh)[0]:
                GHOSTS.append((bx0[i], bx1[i], RY[i], STOREYS[k], k, ri[i], ci[i], BW, RY[i], True, int(eg[i]),
                               int(eg[i])))
        ok &= cam_d > 300.0
        if LAYERS["on"]:
            era = era_field(np.full(ri.shape, k), ri, CX + CELL_X / 2, RY + 8.0)
            # one block in about eleven rebuilt as a new block in older fields (one in twenty in Fire Town and the
            # Glulam rows); the rebuilt block keeps its field's storeys, width and lot
            rep_p = np.select([era == 1, era == 2, era <= 4, era == 5], [0.04, 0.06, 0.09, 0.05], 0.0)
            rebuilt = h01(ri, ci, k, 902) < rep_p
            for (fk, fr, fc) in FORCE_REBUILT:
                rebuilt |= (k == fk) & (ri == fr) & (ci == fc)
            for (fk, fr, fc) in FORCE_KEPT:
                rebuilt &= ~((k == fk) & (ri == fr) & (ci == fc))
            # long blocks by era: none in Fire Town, few in the Canal rows, most in the Concrete age
            p_long = np.array([0.33, 0.0, 0.1, 0.25, 0.62, 0.33, 0.45])[era]
        else:
            era = np.zeros(ri.shape, np.int64)
            rebuilt = np.zeros(ri.shape, bool)
            p_long = np.full(ri.shape, 0.33)
        # long blocks (11 Nov 2026 ruling): about a third are two longhouses end to end, 240-320 m, no lane between
        okset = {(int(ri[i]), int(ci[i])): i for i in np.nonzero(ok)[0]}
        merged = set()
        for (r_, c_), i in list(okset.items()):
            j_ = okset.get((r_, c_ + 1))
            if j_ is not None and LAYERS["on"] and (era[i] != era[j_] or rebuilt[i] != rebuilt[j_]):
                continue
            if c_ % 2 == 0 and (r_, c_ + 1) in okset and h01(r_, c_ // 2, k + 200) < p_long[i]:
                j = okset[(r_, c_ + 1)]
                bx1[i] = bx1[j]
                merged.add(j)
        for i in np.nonzero(ok)[0]:
            if i in merged:
                continue
            x0, x1 = bx0[i], bx1[i]
            n = STOREYS[k]
            cx, cy = (bx0[i] + bx1[i]) / 2, RY[i] + 8
            if k == 5 and math.hypot(cx - HOSPITAL[0], cy - HOSPITAL[1]) < 160:
                n = 5
            if k in (1, 4) and abs(cy - MARKET_Y) < 40 and MARKET_X0 - 80 < cx < MARKET_X1 + 80:
                n = 3                                 # the Long Market's own 3-storey galleries
            bw, yb = BW, RY[i]
            if IRR["on"]:
                bw = BW * (1.0 + 0.03 * (2.0 * float(h01(ri[i], ci[i], k + 610)) - 1.0))
                yb = RY[i] + (float(h01(ri[i], ci[i], k + 611)) - 0.5) * 1.2
            e = int(era[i])
            ev = 6 if rebuilt[i] else e
            spans = [(bx0[i], bx1[i])]
            if LAYERS["on"]:
                # era widths: Fire Town 13.8-14.4, Canal 15, Tram and Concrete 16, Glulam 16.5, New 17 (kit 15-18;
                # Fire Town is the heritage exception), centred on the row line
                bw = {1: 13.8 + 0.6 * float(h01(ri[i], ci[i], k, 913)), 2: 15.0, 3: bw, 4: bw, 5: 16.5,
                      6: 17.0}[e]
                yb = RY[i] + (BW - bw) / 2 + (yb - RY[i])
                if e == 1:
                    n = max(3, n - 1)                 # one storey under the district, never under three
                    u0, L = e1_span(k, ri[i], ci[i])
                    yb += (float(h01(ri[i], ci[i], k, 914)) - 0.5) * 3.0     # old lots: setbacks differ
                    spans = cut_by_trail(CX[i] + u0, CX[i] + u0 + L, yb, bw)
                elif e == 2:
                    lane2 = 24.0 + 14.0 * float(h01(ri[i], ci[i], k, 915))
                    if x1 - x0 < 200:
                        spans = [(CX[i] + lane2 / 2, CX[i] + CELL_X - lane2 / 2)]
            for (sa, sb) in spans:
                blocks.append((sa, sb, yb, n, k, ri[i], ci[i], bw, RY[i], False, e, ev))
    return blocks


# V2 foreground: one new block rebuilt among the Tram rows at the escarpment foot (right of the hero block), so the
# nearest row shows the mix (Quarry Rows left, Tram rows centre, one new block right)
FORCE_REBUILT = [(5, -66, 13)]
FORCE_KEPT = [(5, -69, 9), (5, -68, 10), (5, -66, 10), (5, -65, 8), (5, -63, 11)]   # the V2 pocket and first rows
BLOCKS = []   # filled in main(), after --v2 is read
GHOSTS = []   # --v2: street and court gaps without a drawn south row (life only)


# ------------------------------------------------------------------ scene
class Scene:
    """Triangles with a kind and a parameter index per triangle."""
    K_PLAIN, K_WALLS, K_WALLN, K_GABLE, K_ROOF, K_GROUND, K_CROWN, K_RAIL = range(8)

    def __init__(self):
        self.T = []
        self.col = []
        self.kind = []
        self.par = []

    def add(self, tris, col, kind, par=-1):
        tris = np.asarray(tris, np.float64).reshape(-1, 3, 3)
        self.T.append(tris)
        n = len(tris)
        self.col.append(np.repeat(np.asarray(col, np.float32)[None], n, 0))
        self.kind.append(np.full(n, kind, np.int16))
        self.par.append(np.full(n, par, np.int32))

    def quads(self, Q, col, kind, par=-1):
        Q = np.asarray(Q, np.float64).reshape(-1, 4, 3)
        t = np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]], 0)
        self.add(t, col, kind, par)

    def arrays(self):
        T = np.concatenate(self.T)
        col = np.concatenate(self.col)
        kind = np.concatenate(self.kind)
        par = np.concatenate(self.par)
        n = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0])
        ln = np.linalg.norm(n, axis=1, keepdims=True)
        ok = ln[:, 0] > 1e-9
        return T[ok], col[ok], kind[ok], par[ok], n[ok] / ln[ok]


def box_quads(x0, x1, y0, y1, z0, z1):
    return [
        [(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)],
        [(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)],
        [(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)],
        [(x0, y0, z0), (x0, y1, z0), (x0, y1, z1), (x0, y0, z1)],
        [(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)],
    ]


def arc_profile(half, rise, n):
    """Circular segment over a chord of 2*half rising 'rise': returns (R, zc_offset, list of (y, z))."""
    R = (half * half + rise * rise) / (2 * rise)
    zc = rise - R
    a = math.asin(half / R)
    pts = []
    for i in range(n + 1):
        t = -a + 2 * a * i / n
        pts.append((R * math.sin(t), zc + R * math.cos(t)))
    return R, zc, pts


BPAR = []   # per-block parameters for the shader


def add_block(S, b, dist, view_az):
    x0, x1, y0, n, k, ri, ci = b[:7]
    bw = b[7] if len(b) > 7 else BW
    y1 = y0 + bw
    yc = y0 + bw / 2
    zg = float(np.min(terrain(np.array([x0, x1, x0, x1, (x0 + x1) / 2]), np.array([y0, y0, y1, y1, yc]))))
    wh = wall_h(n)
    zt = zg + wh
    zb = zg - 2.0
    near = dist < 1600
    mid = dist < 4500
    nseg = 20 if near else (10 if mid else 5)
    hv = h01(ri, ci, k + 7)
    pid = len(BPAR)
    gal_geo = dist < 3200 and n > 1
    ev = b[11] if len(b) > 11 else 0
    BPAR.append(dict(x0=x0, x1=x1, y0=y0, yc=yc, zg=zg, n=n, wh=wh, hv=float(hv), gal=gal_geo, bw=bw, era=ev))
    deck = DECK * (ERA_LOOK[ev]["deck"] if ev else 1.0)
    # long faces
    S.quads([[(x0, y0, zb), (x1, y0, zb), (x1, y0, zt), (x0, y0, zt)]], (0, 0, 0), Scene.K_WALLS, pid)
    S.quads([[(x0, y1, zb), (x1, y1, zb), (x1, y1, zt), (x0, y1, zt)]], (0, 0, 0), Scene.K_WALLN, pid)
    # roof arc
    R, zc, prof = arc_profile(bw / 2 + EAVE, RISE + 0.12, nseg)
    BPAR[-1].update(R=R, zc=zt - 0.12 + zc + 0.0, )
    rx0, rx1 = x0 - 0.5, x1 + 0.5
    Q = []
    for (ya, za), (yb, zb_) in zip(prof[:-1], prof[1:]):
        za_, zb2 = zt - 0.12 + za, zt - 0.12 + zb_
        Q.append([(rx0, yc + ya, za_), (rx1, yc + ya, za_), (rx1, yc + yb, zb2), (rx0, yc + yb, zb2)])
    S.quads(Q, (0, 0, 0), Scene.K_ROOF, pid)
    # gable ends: wall rectangle + arch segment (both ends; only the camera-facing one shows)
    _, zc2, prof2 = arc_profile(bw / 2, RISE, nseg)
    for xe in (x0, x1):
        S.quads([[(xe, y0, zb), (xe, y1, zb), (xe, y1, zt), (xe, y0, zt)]], (0, 0, 0), Scene.K_GABLE, pid)
        fan = []
        for (ya, za), (yb, zb_) in zip(prof2[:-1], prof2[1:]):
            fan.append([(xe, yc, zt), (xe, yc + ya, zt + za), (xe, yc + yb, zt + zb_)])
        S.add(fan, (0, 0, 0), Scene.K_GABLE, pid)
    # galleries on the south face: one deck and one rail per timber floor
    if gal_geo:
        for f in range(1, n):
            zf = zg + GF + (f - 1) * FL
            S.quads(box_quads(x0 + 1.0, x1 - 1.0, y0 - 1.8, y0, zf - 0.28, zf), deck, Scene.K_PLAIN)
            S.quads([[(x0 + 1.0, y0 - 1.8, zf), (x1 - 1.0, y0 - 1.8, zf), (x1 - 1.0, y0 - 1.8, zf + 1.1),
                      (x0 + 1.0, y0 - 1.8, zf + 1.1)]], RAIL, Scene.K_RAIL, pid)
            if near:   # posts every 6 m carry the decks
                px = np.arange(x0 + 1.2, x1 - 1.0, 6.0)
                top = zf + FL - 0.28 if f < n - 1 else zf + 1.1
                for p in px:
                    S.quads(box_quads(p, p + 0.22, y0 - 1.8, y0 - 1.58, zf, top), RAIL, Scene.K_PLAIN)


# ellipsoid mesh (unit), subdivided octahedron
def _ico(level):
    v = [np.array(p, float) for p in [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]]
    f = [(0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4), (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5)]
    tris = [[v[a], v[b], v[c]] for a, b, c in f]
    for _ in range(level):
        nt = []
        for a, b, c in tris:
            ab, bc, ca = [(p + q) / np.linalg.norm(p + q) for p, q in ((a, b), (b, c), (c, a))]
            nt += [[a, ab, ca], [ab, b, bc], [ca, bc, c], [ab, bc, ca]]
        tris = nt
    return np.array(tris)


ICO = {0: _ico(0), 1: _ico(1), 2: _ico(2)}
BLOB = []   # (cx, cy, cz, ax, ay, az) for analytic crown normals


def add_tree(S, rng, x, y, zg, hgt, rad, col, level, lumps=4):
    """A broadleaf crown as a cluster of overlapping lumps (never one ball)."""
    if level == 0:
        add_crown(S, x, y, zg + hgt - rad * 0.8, rad, rad, rad * 0.8, col, 0)
        return
    for i in range(lumps):
        a = rng.uniform(0, 6.283)
        rr = rad * rng.uniform(0.25, 0.6)
        rl = rad * rng.uniform(0.45, 0.65)
        zc = zg + hgt - rad * rng.uniform(0.5, 1.1)
        cv = np.asarray(col) * rng.uniform(0.88, 1.08)
        add_crown(S, x + rr * math.cos(a), y + rr * math.sin(a), zc, rl, rl, rl * 0.8, cv, level)


def add_crown(S, cx, cy, cz, ax, ay, az, col, level):
    pid = len(BLOB)
    BLOB.append((cx, cy, cz, ax, ay, az))
    t = ICO[level] * np.array([ax, ay, az]) + np.array([cx, cy, cz])
    S.add(t, col, Scene.K_CROWN, pid)


def hexplate(cx, cy, z0, z1, r, rot, wob):
    pts = []
    for i in range(7):
        a = rot + 2 * math.pi * i / 7
        rr = r * (1 + wob[i % len(wob)])
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    tris = []
    for i in range(7):
        j = (i + 1) % 7
        tris.append([(cx, cy, z1), pts[i] + (z1,), pts[j] + (z1,)])
        tris.append([(cx, cy, z0), pts[j] + (z0,), pts[i] + (z0,)])
        tris.append([pts[i] + (z0,), pts[j] + (z0,), pts[j] + (z1,)])
        tris.append([pts[i] + (z0,), pts[j] + (z1,), pts[i] + (z1,)])
    return tris


def add_pine(S, x, y, rng):
    """Old eastern white pine: bare trunk, 4-6 flat ragged level plates offset round it, flat-topped head."""
    zg = float(terrain(np.array([x]), np.array([y]))[0])
    H = rng.uniform(36.0, 45.0) if rng.random() < 0.55 else rng.uniform(24.0, 34.0)
    base = H * rng.uniform(0.45, 0.55)
    tris = []
    tw = 0.55
    tris += [q for qq in box_quads(x - tw, x + tw, y - tw, y + tw, zg - 1, zg + H - 1.5)
             for q in ([qq[0], qq[1], qq[2]], [qq[0], qq[2], qq[3]])]
    S.add(tris, TRUNK, Scene.K_PLAIN)
    n = rng.randint(4, 6)
    plates = []
    for i in range(n):
        f = i / (n - 1)
        z = zg + base + (H - base) * f
        r = rng.uniform(4.0, 7.5) * (1.0 - 0.3 * f)
        if i == n - 1:
            r = rng.uniform(3.0, 4.8)      # flat-topped head
        ox, oy = rng.uniform(-2.6, 2.6), rng.uniform(-2.6, 2.6)
        th = rng.uniform(1.1, 1.8)
        wob = [rng.uniform(-0.35, 0.25) for _ in range(7)]
        plates += hexplate(x + ox, y + oy, z - th, z, r, rng.uniform(0, 6.28), wob)
    S.add(plates, PINE, Scene.K_PLAIN)


def add_pine_ragged(S, x, y, rng, hmax):
    """Drone view: an old white pine standing out of the grove's under-canopy. Above the canopy (about 20 m) it is
    all crown: 4-6 broad flat ragged tiers, pushed to one side, one or two tiers missing so sky shows between, a
    flat irregular head, some heads broken by a bare spike. Never a bare pole with a pad on top."""
    zg = float(terrain(np.array([x]), np.array([y]))[0])
    H = min(46.0, max(28.0, hmax + rng.uniform(-5.0, 3.0)))
    base = rng.uniform(20.0, 24.0)
    tw = 0.55 + 0.25 * (H / 45.0)
    top = H + (rng.uniform(1.5, 3.5) if rng.random() < 0.25 else -1.2)
    tris = [q for qq in box_quads(x - tw, x + tw, y - tw, y + tw, zg - 1, zg + top)
            for q in ([qq[0], qq[1], qq[2]], [qq[0], qq[2], qq[3]])]
    S.add(tris, TRUNK * 0.7, Scene.K_PLAIN)
    lean = rng.uniform(0, 6.283)
    push = rng.uniform(0.5, 3.5)
    n = rng.randint(4, 6)
    plates = []
    skipped = 0
    for i in range(n):
        if 0 < i < n - 1 and skipped < 2 and rng.random() < 0.25:
            skipped += 1
            continue                               # a missing tier: sky through the crown
        f = i / max(n - 1, 1)
        z = zg + base + (H - base) * f
        r = rng.uniform(5.5, 10.0) * (1.0 - 0.4 * f)
        if i == n - 1:
            r = rng.uniform(3.0, 6.0)
        side = push * rng.uniform(0.4, 1.4)
        ox = side * math.cos(lean) + rng.uniform(-2.0, 2.0)
        oy = side * math.sin(lean) + rng.uniform(-2.0, 2.0)
        th = rng.uniform(1.6, 2.8)
        wob = [rng.uniform(-0.55, 0.3) for _ in range(7)]
        plates += hexplate(x + ox, y + oy, z - th, z, r, rng.uniform(0, 6.28), wob)
    S.add(plates, PINE * rng.uniform(0.82, 1.08), Scene.K_PLAIN)


def add_street_crown(S, x, y, zg, hgt, rad, col):
    """Drone view: one low flattened matte crown; neighbours overlap into a plain canopy line along the street."""
    add_crown(S, x, y, zg + hgt - rad * 0.55, rad * 1.15, rad * 1.15, rad * 0.55, col, 1)


def capsule_hall(S):
    x, y, L, Wd, wall, ridge = HALL["x"], HALL["y"], HALL["L"], HALL["Wd"], HALL["wall"], HALL["ridge"]
    zg = float(terrain(np.array([x]), np.array([y]))[0])
    r = Wd / 2
    xa, xb = x - L / 2 + r, x + L / 2 - r
    nang, nprof = 28, 14
    prof = [(r * math.cos(math.pi / 2 * i / nprof), wall + (ridge - wall) * math.sin(math.pi / 2 * i / nprof))
            for i in range(nprof + 1)]
    Q = []
    for (ra, za), (rb, zb) in zip(prof[:-1], prof[1:]):
        for s in (-1, 1):
            Q.append([(xa, y + s * ra, zg + za), (xb, y + s * ra, zg + za), (xb, y + s * rb, zg + zb),
                      (xa, y + s * rb, zg + zb)])
    S.quads(Q, SHINGLE, Scene.K_PLAIN)
    # rounded ends: the roof curves down over both ends (revolved profile)
    tris = []
    for xc, a0 in ((xb, -math.pi / 2), (xa, math.pi / 2)):
        for i in range(nang):
            t0 = a0 + math.pi * i / nang
            t1 = a0 + math.pi * (i + 1) / nang
            for (ra, za), (rb, zb) in zip(prof[:-1], prof[1:]):
                p00 = (xc + ra * math.cos(t0), y + ra * math.sin(t0), zg + za)
                p01 = (xc + ra * math.cos(t1), y + ra * math.sin(t1), zg + za)
                p10 = (xc + rb * math.cos(t0), y + rb * math.sin(t0), zg + zb)
                p11 = (xc + rb * math.cos(t1), y + rb * math.sin(t1), zg + zb)
                tris += [[p00, p01, p11], [p00, p11, p10]]
    S.add(tris, SHINGLE, Scene.K_PLAIN)
    # low dressed-stone walls round the capsule
    Q = [[(xa, y - r, zg - 1), (xb, y - r, zg - 1), (xb, y - r, zg + wall), (xa, y - r, zg + wall)],
         [(xa, y + r, zg - 1), (xb, y + r, zg - 1), (xb, y + r, zg + wall), (xa, y + r, zg + wall)]]
    for xc, a0 in ((xb, -math.pi / 2), (xa, math.pi / 2)):
        for i in range(nang):
            t0 = a0 + math.pi * i / nang
            t1 = a0 + math.pi * (i + 1) / nang
            p0 = (xc + r * math.cos(t0), y + r * math.sin(t0))
            p1 = (xc + r * math.cos(t1), y + r * math.sin(t1))
            Q.append([p0 + (zg - 1,), p1 + (zg - 1,), p1 + (zg + wall,), p0 + (zg + wall,)])
    S.quads(Q, STONE, Scene.K_PLAIN)


def vault_hall(S, x, y, L, Wd, ridge, spring, nseg=16, col=SHINGLE, end_col=None):
    """Long rounded vault (venue, station, interchange), long axis east-west; flat arched ends."""
    zg = float(terrain(np.array([x]), np.array([y]))[0])
    R, zc, prof = arc_profile(Wd / 2, ridge - spring, nseg)
    x0, x1 = x - L / 2, x + L / 2
    Q = []
    for (ya, za), (yb, zb) in zip(prof[:-1], prof[1:]):
        Q.append([(x0, y + ya, zg + spring + za), (x1, y + ya, zg + spring + za), (x1, y + yb, zg + spring + zb),
                  (x0, y + yb, zg + spring + zb)])
    S.quads(Q, col, Scene.K_PLAIN)
    S.quads([[(x0, y - Wd / 2, zg - 1), (x1, y - Wd / 2, zg - 1), (x1, y - Wd / 2, zg + spring),
              (x0, y - Wd / 2, zg + spring)],
             [(x0, y + Wd / 2, zg - 1), (x1, y + Wd / 2, zg - 1), (x1, y + Wd / 2, zg + spring),
              (x0, y + Wd / 2, zg + spring)]], STONE, Scene.K_PLAIN)
    for xe in (x0, x1):
        fan = [[(xe, y - Wd / 2, zg - 1), (xe, y + Wd / 2, zg - 1), (xe, y + Wd / 2, zg + spring)],
               [(xe, y - Wd / 2, zg - 1), (xe, y + Wd / 2, zg + spring), (xe, y - Wd / 2, zg + spring)]]
        for (ya, za), (yb, zb) in zip(prof[:-1], prof[1:]):
            fan.append([(xe, y, zg + spring), (xe, y + ya, zg + spring + za), (xe, y + yb, zg + spring + zb)])
        S.add(fan, end_col if end_col is not None else LOUVRE, Scene.K_PLAIN)


def market_vault(S, cam, fwd_az, hfov):
    # the Long Market: one glulam vault over the 30 m street, springing from the 3-storey walls
    y = MARKET_Y
    for xa in np.arange(MARKET_X0, MARKET_X1, 250.0):
        xb = min(xa + 250.0, MARKET_X1)
        xm = (xa + xb) / 2
        if not in_view(cam, fwd_az, hfov, xm, y, 200.0)[0]:
            continue
        zg = float(terrain(np.array([xm]), np.array([y]))[0])
        R, zc, prof = arc_profile(15.0, 6.0, 10)
        Q = []
        for (ya, za), (yb, zb) in zip(prof[:-1], prof[1:]):
            Q.append([(xa, y + ya, zg + 10.2 + za), (xb, y + ya, zg + 10.2 + za), (xb, y + yb, zg + 10.2 + zb),
                      (xa, y + yb, zg + 10.2 + zb)])
        S.quads(Q, SHINGLE, Scene.K_PLAIN)


def in_view(cam, fwd_az, hfov, x, y, rad, margin=6.0):
    dx, dy = x - cam[0], y - cam[1]
    d = math.hypot(dx, dy)
    if d < rad + 50:
        return True, d
    ang = math.degrees(math.atan2(dx, dy)) - fwd_az
    ang = (ang + 180) % 360 - 180
    return abs(ang) <= hfov / 2 + margin + math.degrees(math.atan2(rad, d)), d


def add_terrain(S, cam, fwd_az, hfov, rmax=42000.0):
    a0 = fwd_az - hfov / 2 - 9.0
    a1 = fwd_az + hfov / 2 + 9.0
    na = int((a1 - a0) / 0.22) + 1
    angs = np.radians(np.linspace(a0, a1, na))
    rs = [4.0]
    while rs[-1] < rmax:
        rs.append(rs[-1] * 1.0125 + 0.6)
    rs = np.array(rs)
    A, Rr = np.meshgrid(angs, rs, indexing="ij")
    X = cam[0] + Rr * np.sin(A)
    Y = cam[1] + Rr * np.cos(A)
    Z = terrain(X, Y)
    V = np.stack([X, Y, Z], -1)
    p00, p01, p10, p11 = V[:-1, :-1], V[:-1, 1:], V[1:, :-1], V[1:, 1:]
    t1 = np.stack([p00, p01, p11], 2).reshape(-1, 3, 3)
    t2 = np.stack([p00, p11, p10], 2).reshape(-1, 3, 3)
    S.add(np.concatenate([t1, t2]), (0, 0, 0), Scene.K_GROUND)
    # a small ring behind/around the camera (rock shelf) so shadows and the frame foot are closed
    return len(t1) * 2


def build_scene(v):
    import random
    rng = random.Random(11)
    S = Scene()
    cam, az, hfov = v["pos"], v["az"], v["hfov"]
    nterr = add_terrain(S, cam, az, hfov)
    nb = 0
    for b in BLOCKS:
        x0, x1, y0 = b[0], b[1], b[2]
        ok, d = in_view(cam, az, hfov, (x0 + x1) / 2, y0 + 8, 75.0)
        if ok and d < 30000:
            add_block(S, b, d, az)
            nb += 1
    capsule_hall(S)
    for (x, y, L, Wd, ridge, spring) in VENUES:
        if in_view(cam, az, hfov, x, y, L)[0]:
            vault_hall(S, x, y, L, Wd, ridge, spring, nseg=20)
    x, y, L, Wd, ridge, spring = INTERCHANGE
    vault_hall(S, x, y, L, Wd, ridge, spring, nseg=16)
    for (sx, sy) in STATIONS:
        if in_view(cam, az, hfov, sx, sy, 80)[0] and math.hypot(sx - INTERCHANGE[0], sy - INTERCHANGE[1]) > 200:
            vault_hall(S, sx, sy, 150.0, 30.0, 14.0, 3.0, nseg=12)
    market_vault(S, cam, az, hfov)
    drone = v.get("kind") == "drone"
    if LAYERS["on"]:
        ox, oy, oL, oW, orid, ospr = OLD_STATION
        if in_view(cam, az, hfov, ox, oy, oL)[0]:
            vault_hall(S, ox, oy, oL, oW, orid, ospr, nseg=14, col=SHINGLE * 0.82, end_col=LOUVRE_D)
        add_old_trees(S, cam, az, hfov, drone, rng)
    # the white-pine grove
    npine = 0
    sp = 19.0
    if IRR["on"] and not drone:
        npine = add_grove_irr(S, rng)
    for gx in (np.arange(GROVE_C[0] - GROVE_R, GROVE_C[0] + GROVE_R, sp) if not drone and not IRR["on"] else []):
        for gy in np.arange(GROVE_C[1] - GROVE_R, GROVE_C[1] + GROVE_R, sp):
            x = gx + rng.uniform(-5, 5)
            y = gy + rng.uniform(-5, 5)
            rr = math.hypot(x - GROVE_C[0], y - GROVE_C[1])
            if rr > GROVE_R - 6 or rr < 70.0 or rng.random() < 0.12:
                continue
            add_pine(S, x, y, rng)
            npine += 1
    if drone:
        # The drone looks DOWN into the stand, so the V2 grammar (bare trunks with sky between the tiers) reads as a
        # crowded plantation of sticks. An old white-pine grove from above is a closed dark under-canopy of hemlock
        # and younger pine (16-24 m) with the old pines standing out of it in loose, uneven groups, their flat ragged
        # tiers above the canopy. The clearing of the ceremonial longhouse stays closed off by its own crowns.
        und = [C(52, 66, 52), C(60, 72, 54), C(46, 58, 48), C(66, 74, 58)]
        for gx in np.arange(GROVE_C[0] - GROVE_R, GROVE_C[0] + GROVE_R, 8.0):
            for gy in np.arange(GROVE_C[1] - GROVE_R, GROVE_C[1] + GROVE_R, 8.0):
                x = gx + rng.uniform(-3, 3)
                y = gy + rng.uniform(-3, 3)
                th = math.atan2(y - GROVE_C[1], x - GROVE_C[0])
                redge = GROVE_R * (0.975 + 0.02 * math.sin(3 * th + 1.0) + 0.01 * math.sin(7 * th + 2.0))
                rr = math.hypot(x - GROVE_C[0], y - GROVE_C[1])
                if rr > redge or rr < 55.0:
                    continue
                zg = float(terrain(np.array([x]), np.array([y]))[0])
                hu = rng.uniform(16.0, 24.0) - (5.0 if rr > redge - 20 else 0.0)
                add_crown(S, x, y, zg + hu - 3.0, rng.uniform(4.6, 5.8), rng.uniform(4.6, 5.8), 3.6,
                          und[rng.randrange(len(und))] * rng.uniform(0.9, 1.06), 1)
                npine += 1
        for gx in np.arange(GROVE_C[0] - GROVE_R, GROVE_C[0] + GROVE_R, 17.0):
            for gy in np.arange(GROVE_C[1] - GROVE_R, GROVE_C[1] + GROVE_R, 17.0):
                x = gx + rng.uniform(-7, 7)
                y = gy + rng.uniform(-7, 7)
                rr = math.hypot(x - GROVE_C[0], y - GROVE_C[1])
                if rr > GROVE_R - 18 or rr < 60.0:
                    continue
                grp = float(vnoise(np.array([x]), np.array([y]), 80.0, 41)[0])   # loose groups of old pines
                if rng.random() > 0.15 + 0.75 * max(0.0, grp - 0.3) / 0.7:
                    continue
                hn = float(vnoise(np.array([x]), np.array([y]), 95.0, 43)[0])
                add_pine_ragged(S, x, y, rng, 32.0 + 14.0 * hn)
                npine += 1
    # elms on the south edge of each tram street, trams on the beds (near rows only)
    nelm = ntram = 0
    if IRR["on"]:
        life = add_life(S, cam, az, hfov, drone, rng)
        nelm, ntram = life["elm"], life["tram"]
    for b in (BLOCKS if not IRR["on"] else []):
        x0, x1, y0, n, k, ri, ci = b[:7]
        ok, d = in_view(cam, az, hfov, (x0 + x1) / 2, y0 + 8, 75.0)
        if not ok or d > 4200:
            continue
        if ri % 2 != 0:
            continue                      # the gap north of an even row is a street
        ys = y0 + BW + 5.5
        lvl = 1 if d < 1500 else 0
        for xe in np.arange(x0 + 4, x1 - 2, 13.0 if not drone else 9.5):
            xe += rng.uniform(-2.5, 2.5)
            zg = float(terrain(np.array([xe]), np.array([ys]))[0])
            hgt = rng.uniform(10.5, 12.5)
            if drone:
                col = ELM_MATTE[rng.randrange(len(ELM_MATTE))] * rng.uniform(0.94, 1.04)
                add_street_crown(S, xe, ys + rng.uniform(-0.6, 0.6), zg, hgt - 1.5, rng.uniform(4.4, 5.2), col)
            else:
                add_tree(S, rng, xe, ys + rng.uniform(-0.8, 0.8), zg, hgt, rng.uniform(3.8, 4.8),
                         ELM[rng.randrange(len(ELM))], lvl, lumps=4)
            nelm += 1
        if d < 3000 and rng.random() < 0.22:
            xt = rng.uniform(x0, x1 - 30)
            yt = y0 + BW + (14.15 if rng.random() < 0.5 else 17.85)
            zg = float(terrain(np.array([xt + 15]), np.array([yt]))[0])
            S.quads(box_quads(xt, xt + 30, yt - 1.32, yt + 1.32, zg + 0.35, zg + 3.4), TRAM, Scene.K_PLAIN)
            ntram += 1
    # drone: the woodlot strips as real low canopy (flattened matte crowns, autumn tones), out to 3 km
    nwood = 0
    if drone:
        a0, a1 = math.radians(az - hfov / 2 - 8), math.radians(az + hfov / 2 + 8)
        gx, gy = np.meshgrid(np.arange(cam[0] - 3000, cam[0] + 3000, 8.5), np.arange(cam[1] - 3000, cam[1] + 3000, 8.5))
        gx = gx.ravel() + (h01(np.arange(gx.size), 1, 501) - 0.5) * 5.0
        gy = gy.ravel() + (h01(np.arange(gy.size), 2, 502) - 0.5) * 5.0
        dd = np.hypot(gx - cam[0], gy - cam[1])
        ang = (np.degrees(np.arctan2(gx - cam[0], gy - cam[1])) - az + 180) % 360 - 180
        keep = (dd < 3000) & (dd > 200) & (np.abs(ang) < hfov / 2 + 8)
        gx, gy = gx[keep], gy[keep]
        strip, ch = clan_strip_use(gx, gy)
        wood = strip & (ch >= 0.8)
        wood_cols = [C(132, 112, 76), C(124, 120, 80), C(136, 106, 74), C(110, 110, 76), C(120, 104, 74)]
        for x, y in zip(gx[wood], gy[wood]):
            zg = float(terrain(np.array([x]), np.array([y]))[0])
            col = wood_cols[rng.randrange(len(wood_cols))] * rng.uniform(0.95, 1.03)
            rad = rng.uniform(5.4, 6.4)
            hgt = rng.uniform(13.0, 16.0)
            lvl = 2 if math.hypot(x - cam[0], y - cam[1]) < 1500 else 1
            if IRR["on"]:
                if rng.random() < 0.07:
                    continue                       # a gap in the canopy
                if rng.random() < 0.14:            # hemlock and white pine among the hardwoods
                    rad = rng.uniform(2.6, 3.6)
                    hgt = rng.uniform(12.0, 19.0)
                    add_crown(S, x, y, zg + hgt - rad * 1.2, rad, rad, rad * 1.3,
                              C(62, 78, 58) * rng.uniform(0.9, 1.08), lvl)
                    nwood += 1
                    continue
                rad = rng.uniform(3.8, 7.2)
                hgt = rng.uniform(9.5, 18.5)
                col = mute(col, 0.1) * rng.uniform(0.92, 1.06)
            add_crown(S, x, y, zg + hgt - rad * 0.55, rad * 1.1, rad * 1.1, rad * 0.5, col, lvl)
            nwood += 1
    # maples at the frame's bottom corners, on the brink either side of the rock
    # the wooded escarpment: autumn maples and oaks down the slope, every crown kept under the sight line to the
    # first rows at its foot (10.4 degrees down), so the canopy fills the slope and never covers a row
    slope_cols = MAPLE + [C(150, 120, 60), C(120, 112, 62), C(134, 96, 56)]
    if IRR["on"] and not drone:
        add_escarpment_irr(S, rng, cam, az)
    for i in range(1400 if not drone and not IRR["on"] else 0):
        ang = az + rng.uniform(-27.0, 27.0)
        r = rng.uniform(55.0, 330.0)
        x = cam[0] + r * math.sin(math.radians(ang))
        y = cam[1] + r * math.cos(math.radians(ang))
        lu_here, _ = lu_at(np.array([x]), np.array([y]))
        if lu_here[0] != SLOPEU:
            continue
        zg = float(terrain(np.array([x]), np.array([y]))[0])
        cap = 187.6 - r * math.tan(math.radians(10.4)) - zg
        hgt = min(rng.uniform(6.0, 13.0), cap)
        if hgt < 1.8:
            continue
        rad = min(rng.uniform(2.6, 4.4), hgt * 0.5)
        add_tree(S, rng, x, y, zg, hgt, rad, slope_cols[rng.randrange(len(slope_cols))], 2 if r < 160 else 1,
                 lumps=7)
    # (the outcrop itself lies under the frame: the ground drops at the brink 3 m ahead of the eye)
    print(f"  scene: {nb} blocks, {npine} pines, {nelm} elms, {nwood} woodlot crowns, {ntram} trams, {nterr} terrain "
          f"tris", flush=True)
    return S


# ------------------------------------------------------------------ the --v2 option: precise architecture, a sparse life layer
# Laurent, 22 Nov 2026: modern architecture is precise, and that is fine; what makes a picture real is the small
# artefacts in and around the streets, the weather, the wear and the people. So under --v2 the blocks keep the canon
# grammar with only small jitter (width +-3 % inside the kit's 15-18 m, setback +-0.6 m, clan-house floor tones,
# a door-board and plaque beside each gable door, roof weathering), and a LIFE LAYER of plain matte marks is added
# at the scale the camera can see them: trams in their cooperative liveries on the rails, contact-wire poles, tram
# stops with a few people, cyclists and cargo trikes on the cycle lanes, walkers, parked bikes, gallery life (laundry
# on few bays of few blocks, firewood, plants, braided corn), court play patches, desire paths, corn racks, squash
# heaps, field robots, harvest crates and pickers in the clan fields, lacrosse goals on playing fields. Weather is tone
# only: softer light, a little low mist, dew-cooled shade. Never drawn: smoke, hoods, flags, text, ceremony.
COURT_OCT = [C(124, 102, 78), C(170, 150, 102), C(112, 118, 70), C(100, 120, 68), C(182, 166, 118), C(104, 88, 70)]
WORN = C(158, 140, 106)
GLASS_WARM = C(104, 92, 80)
CLOTH = [C(58, 66, 104), C(150, 78, 52), C(124, 136, 108), C(102, 64, 84), C(180, 140, 66), C(206, 196, 172),
         C(58, 66, 104), C(150, 78, 52), C(124, 136, 108), C(62, 62, 64)]
HAIR = C(44, 38, 34)
LINEN = [C(216, 210, 194), C(206, 196, 172), C(222, 220, 212), C(58, 66, 104), C(150, 78, 52), C(124, 136, 108),
         C(180, 140, 66), C(102, 64, 84)]
LIVERY = {"green": (C(40, 82, 56), C(40, 82, 56)), "rust": (C(150, 74, 48), C(206, 196, 170)),
          "indigo": (C(56, 64, 100), C(206, 196, 170))}
POLE = C(132, 104, 72)
PLATFORM = C(190, 186, 176)
BIKE = C(56, 56, 54)
TRIKE_BOX = [C(196, 184, 156), C(176, 152, 110), C(52, 90, 64), C(150, 78, 52)]
ROBOT = [C(46, 86, 60), C(110, 44, 44)]
CRATE = C(170, 146, 108)
SQUASH = [C(200, 124, 52), C(184, 150, 78), C(168, 104, 48)]
CORN_GOLD = C(198, 156, 72)
FIREWOOD = C(112, 90, 68)
POTS = [C(96, 118, 72), C(112, 126, 80), C(150, 104, 56), C(88, 104, 66)]
GOAL = C(196, 190, 180)


def mute(c, k=0.28):
    return c * (1 - k) + C(126, 108, 78) * k


def block_zg(x0, x1, y0, bw):
    yc = y0 + bw / 2
    return float(np.min(terrain(np.array([x0, x1, x0, x1, (x0 + x1) / 2]), np.array([y0, y0, y0 + bw, y0 + bw, yc]))))


def zg_at(x, y):
    return float(terrain(np.array([x]), np.array([y]))[0])


def court_feats(r, c, k):
    """The play patch and the desire path of one garden court (gap north of row r, lane cell c, district k). The
    ground shader and the life layer read the same numbers, so children stand on their worn patch."""
    play = h01(r, c, k, 74) < 0.3
    pu = 30.0 + 90.0 * h01(r, c, k, 75)          # along the court from the cell's west edge
    pg = 10.0 + 10.0 * h01(r, c, k, 76)          # across, from the court's south edge
    pa = 4.0 + 3.5 * h01(r, c, k, 78)
    pb = 2.8 + 2.0 * h01(r, c, k, 79)
    path = h01(r, c, k, 77) < 0.45
    u0 = 18.0 + 40.0 * h01(r, c, k, 80)
    u1 = 70.0 + 60.0 * h01(r, c, k, 81)
    return play, pu, pg, pa, pb, path, u0, u1


def court_irr(loc, cu, r, c, k, pxm):
    """Garden court ground: east-west beds of uneven length in October tones (stalks, soil, squash, cover crop,
    straw), a worn play patch in some courts, a worn desire path across others."""
    gq = loc - BW
    bed = np.floor(gq / 2.1)
    sl = 12.0 + 26.0 * h01(bed, c, k, 71)
    seg = np.floor((cu + 40.0 * h01(bed, c, k, 72)) / sl)
    pal = np.stack(COURT_OCT)
    dom = pal[np.minimum((h01(r, c, k, 70) * len(pal)).astype(int), len(pal) - 1)]   # the court's own state
    alt = pal[np.minimum((h01(bed, seg, c, k + 73) * len(pal)).astype(int), len(pal) - 1)]
    mix = np.where(h01(bed, seg, c, k + 69) < 0.22, 0.45, 0.0)[:, None]
    bcol = (dom * (1 - mix) + alt * mix) * (0.93 + 0.12 * h01(bed, c, k, 68))[:, None]
    mean = dom
    fb = fade(2.1, pxm)[:, None]
    col = bcol * fb + mean * (1 - fb)
    play, pu, pg, pa, pbb, path, u0, u1 = court_feats(r, c, k)
    e = ((cu - pu) / pa) ** 2 + ((gq - pg) / pbb) ** 2
    col = np.where((play & (e < 1.0))[:, None], WORN[None], col)
    t = np.clip(gq / 30.0, 0, 1)
    du = np.abs(cu - (u0 + (u1 - u0) * t)) * 30.0 / np.hypot(30.0, u1 - u0)
    pm = path & (du < 0.7) & (gq > 0.0) & (gq < 28.0)
    fp = fade(1.4, pxm)[:, None]
    col = np.where(pm[:, None], col * (1 - 0.65 * fp) + WORN[None] * 0.65 * fp, col)
    return col


def strip_ch(x, y, dib):
    """Clan-field strip use per segment (orchard < 0.35, garden field < 0.62, playing field < 0.8, woodlot); under
    --v2 the segment cuts lean a little, as real field edges do."""
    sy = np.floor(y / 184.0)
    sk = (h01(sy, dib, 306) - 0.5) * 0.6 if IRR["on"] else 0.0
    seg = np.floor((x + 300.0 * h01(sy, dib, 305) + sk * (y - sy * 184.0)) / 650.0)
    return h01(seg, sy, dib + 300)


def pitch_local(x, y, dib):
    """Playing fields: one 110 x 60 m field every 150 m along a two-pitch band that lies wholly in a strip."""
    dib = np.asarray(dib, np.int64)
    yo = np.array([YOFF.get(i, 0.0) for i in range(12)])[dib]
    r = np.floor((y - yo) / PITCH_Y).astype(np.int64)
    r2 = r - np.mod(r, 2)
    fy = y - yo - r2 * PITCH_Y
    off = 150.0 * h01(r2, dib, 408)
    fx = np.mod(x + off, 150.0)
    fok = ~row_in_field(r2, dib) & ~row_in_field(r2 + 1, dib)
    return fx, fy, fok


class Batch:
    """Life-layer boxes grouped by colour (plain matte K_PLAIN quads)."""

    def __init__(self):
        self.q = {}
        self.n = 0

    def box(self, x0, x1, y0, y1, z0, z1, col):
        key = tuple(int(round(float(v))) for v in col)
        self.q.setdefault(key, []).extend(box_quads(x0, x1, y0, y1, z0, z1))
        self.n += 1

    def flush(self, S):
        for key, qs in self.q.items():
            S.quads(qs, C(*key), Scene.K_PLAIN)
        self.q = {}


def person(B, rng, x, y, zg, child=False, col=None):
    col = col if col is not None else CLOTH[rng.randrange(len(CLOTH))] * rng.uniform(0.9, 1.06)
    hb = rng.uniform(0.85, 1.05) if child else rng.uniform(1.33, 1.5)
    w = 0.34 if child else 0.46
    dx, dy = (w / 2, 0.15) if rng.random() < 0.5 else (0.15, w / 2)
    B.box(x - dx, x + dx, y - dy, y + dy, zg, zg + hb, col)
    hd = 0.1 if child else 0.11
    B.box(x - hd, x + hd, y - hd, y + hd, zg + hb, zg + hb + 0.24, HAIR)


def cyclist(B, rng, x, y, zg, trike=False):
    if trike:      # cargo trike: a box on two front wheels, the rider behind it
        tc = TRIKE_BOX[rng.randrange(len(TRIKE_BOX))] * rng.uniform(0.92, 1.05)
        B.box(x, x + 1.0, y - 0.48, y + 0.48, zg + 0.3, zg + 1.15, tc)
        B.box(x + 1.0, x + 2.3, y - 0.12, y + 0.12, zg + 0.15, zg + 0.9, BIKE)
        rx = x + 1.7
    else:
        B.box(x, x + 1.75, y - 0.1, y + 0.1, zg + 0.1, zg + 0.95, BIKE)
        rx = x + 1.0
    col = CLOTH[rng.randrange(len(CLOTH))] * rng.uniform(0.9, 1.06)
    B.box(rx - 0.2, rx + 0.2, y - 0.2, y + 0.2, zg + 0.85, zg + 1.55, col)
    B.box(rx - 0.1, rx + 0.12, y - 0.1, y + 0.1, zg + 1.55, zg + 1.78, HAIR)


def tram(B, x, y, zg, liv):
    """A modern low-floor tram, three sections, 30 m, ON its rails: livery below and above a wide dark window band,
    a light roof, one raised pantograph to wire height (the wire itself is below resolution)."""
    lo, hi = LIVERY[liv]
    for a, b in ((0.0, 9.6), (10.1, 19.9), (20.4, 30.0)):
        x0, x1 = x + a, x + b
        B.box(x0, x1, y - 1.32, y + 1.32, zg + 0.35, zg + 1.15, lo)
        B.box(x0, x1, y - 1.32, y + 1.32, zg + 1.15, zg + 2.5, GLASS)
        B.box(x0, x1, y - 1.32, y + 1.32, zg + 2.5, zg + 3.1, hi)
        B.box(x0 + 0.3, x1 - 0.3, y - 1.2, y + 1.2, zg + 3.1, zg + 3.4, TRAM_ROOF)
    for a in (9.6, 19.9):
        B.box(x + a, x + a + 0.5, y - 1.1, y + 1.1, zg + 0.5, zg + 3.0, C(52, 52, 52))
    B.box(x + 14.2, x + 15.8, y - 0.8, y + 0.8, zg + 3.4, zg + 3.56, C(72, 74, 76))
    B.box(x + 14.92, x + 15.08, y - 0.06, y + 0.06, zg + 3.56, zg + 5.9, C(72, 74, 76))
    B.box(x + 14.6, x + 15.4, y - 0.7, y + 0.7, zg + 5.9, zg + 6.0, C(72, 74, 76))


def add_tree_irr(S, rng, x, y, zg, hgt, rad, col, level, bare=False):
    """A broadleaf crown of many small lumps (an uneven outline, no balls), muted; bare trees are a sparse grey-brown
    mass. Nothing rises above zg + hgt."""
    hz = rad * rng.uniform(0.65, 0.95)
    zc0 = zg + hgt - hz
    n = rng.randint(6, 9) if bare else rng.randint(16, 22)
    for _ in range(n):
        rl = rad * (rng.uniform(0.16, 0.26) if bare else rng.uniform(0.17, 0.3))
        ox = rng.uniform(-0.7, 0.7) * rad
        oy = rng.uniform(-0.7, 0.7) * rad
        oz = rng.uniform(-0.6, 0.45) * hz
        cz = min(zc0 + oz, zg + hgt - rl * 0.8)
        depth = 0.78 + 0.3 * (oz / hz + 0.6) / 1.05
        cv = col * rng.uniform(0.88, 1.08) * min(depth, 1.06)
        add_crown(S, x + ox, y + oy, cz, rl, rl * rng.uniform(0.85, 1.15), rl * 0.8, cv, level)


def add_pine_irr(S, x, y, rng):
    """V2 grove under --v2: an old white pine with its tiers pushed to one side, ragged, sometimes a tier missing,
    a few broken heads with a bare spike; heights as canon (36-45 m for most old pines)."""
    zg = zg_at(x, y)
    H = rng.uniform(36.0, 45.0) if rng.random() < 0.55 else rng.uniform(24.0, 34.0)
    base = H * rng.uniform(0.45, 0.55)
    tw = rng.uniform(0.45, 0.7)
    top = H + (rng.uniform(2.0, 4.0) if rng.random() < 0.1 else -1.5)
    tris = [q for qq in box_quads(x - tw, x + tw, y - tw, y + tw, zg - 1, zg + top)
            for q in ([qq[0], qq[1], qq[2]], [qq[0], qq[2], qq[3]])]
    S.add(tris, TRUNK * rng.uniform(0.8, 1.0), Scene.K_PLAIN)
    lean = rng.uniform(0, 6.283)
    push = rng.uniform(0.4, 3.0)
    n = rng.randint(4, 6)
    plates = []
    skipped = 0
    for i in range(n):
        if 0 < i < n - 1 and skipped < 1 and rng.random() < 0.22:
            skipped += 1
            continue
        f = i / (n - 1)
        z = zg + base + (H - base) * f
        r = rng.uniform(4.0, 8.0) * (1.0 - 0.3 * f)
        if i == n - 1:
            r = rng.uniform(2.6, 5.0)
        side = push * rng.uniform(0.3, 1.3)
        ox = side * math.cos(lean) + rng.uniform(-1.8, 1.8)
        oy = side * math.sin(lean) + rng.uniform(-1.8, 1.8)
        th = rng.uniform(1.1, 2.2)
        wob = [rng.uniform(-0.6, 0.3) for _ in range(7)]
        plates += hexplate(x + ox, y + oy, z - th, z, r, rng.uniform(0, 6.28), wob)
    S.add(plates, PINE * rng.uniform(0.85, 1.08), Scene.K_PLAIN)


def add_grove_irr(S, rng):
    """V2 grove under --v2: a broken dark under-canopy (hemlock, young pine, a few oaks) and the old pines in loose,
    uneven groups with gaps between, never an even plantation. The clearing (r < 70 m) stays closed and unseen."""
    und = [C(52, 66, 52), C(60, 72, 54), C(46, 58, 48), C(66, 74, 58), C(92, 84, 58)]
    n = 0
    for gx in np.arange(GROVE_C[0] - GROVE_R, GROVE_C[0] + GROVE_R, 9.0):
        for gy in np.arange(GROVE_C[1] - GROVE_R, GROVE_C[1] + GROVE_R, 9.0):
            x = gx + rng.uniform(-3.5, 3.5)
            y = gy + rng.uniform(-3.5, 3.5)
            rr = math.hypot(x - GROVE_C[0], y - GROVE_C[1])
            if rr > GROVE_R - 4 or rr < 62.0 or rng.random() < 0.2:
                continue
            hu = rng.uniform(11.0, 20.0) - (4.0 if rr > GROVE_R - 25 else 0.0)
            add_crown(S, x, y, zg_at(x, y) + hu - 3.0, rng.uniform(3.4, 5.0), rng.uniform(3.4, 5.0), 3.2,
                      und[rng.randrange(len(und))] * rng.uniform(0.9, 1.06), 1)
            n += 1
    for gx in np.arange(GROVE_C[0] - GROVE_R, GROVE_C[0] + GROVE_R, 14.0):
        for gy in np.arange(GROVE_C[1] - GROVE_R, GROVE_C[1] + GROVE_R, 14.0):
            x = gx + rng.uniform(-6, 6)
            y = gy + rng.uniform(-6, 6)
            rr = math.hypot(x - GROVE_C[0], y - GROVE_C[1])
            if rr > GROVE_R - 6 or rr < 70.0:
                continue
            grp = float(vnoise(np.array([x]), np.array([y]), 75.0, 41)[0])
            if rng.random() > 0.1 + 0.85 * max(0.0, grp - 0.3) / 0.7:
                continue
            add_pine_irr(S, x, y, rng)
            n += 1
    return n


def add_escarpment_irr(S, rng, cam, az):
    """The wooded escarpment under --v2: smaller, muted crowns of many small lumps, mixed species and a few bare
    trees; every crown still under the sight line to the first rows (10.4 degrees down)."""
    cols = [mute(c, 0.42) for c in MAPLE] + [C(146, 120, 66), C(118, 112, 66), C(130, 98, 62), C(108, 100, 70),
                                            C(96, 98, 64), C(124, 106, 70), C(138, 126, 74)]
    bare = C(124, 108, 90)
    n = 0
    for _ in range(2600):
        ang = az + rng.uniform(-27.0, 27.0)
        r = rng.uniform(95.0, 330.0)        # from 95 m out: the nearest crowns no longer fill the frame foot
        x = cam[0] + r * math.sin(math.radians(ang))
        y = cam[1] + r * math.cos(math.radians(ang))
        lu_here, _ = lu_at(np.array([x]), np.array([y]))
        if lu_here[0] != SLOPEU:
            continue
        zg = zg_at(x, y)
        cap = 187.6 - r * math.tan(math.radians(10.4)) - zg
        hgt = min(rng.uniform(5.0, 12.0), cap)
        if hgt < 1.8:
            continue
        rad = min(rng.uniform(1.6, 3.2), hgt * 0.45)
        isbare = rng.random() < 0.06
        col = bare * rng.uniform(0.9, 1.08) if isbare else cols[rng.randrange(len(cols))]
        add_tree_irr(S, rng, x, y, zg, hgt, rad, col, 2 if r < 120 else 1, bare=isbare)
        n += 1
    return n


def add_old_trees(S, cam, az, hfov, drone, rng):
    """Fire Town (--v2 with layers): wide old court trees (butternut, apple, elm) and the trees of the Old Trail lane,
    kept under the eaves height of the three-storey rows (canon: nothing but the tower and the grove pines rises over
    the ridges), drawn to 6 km."""
    cols = [mute(c, 0.25) for c in ELM] + [C(150, 120, 62), C(128, 110, 66), C(160, 104, 56)]
    n = 0
    cells = {}
    for b in BLOCKS:
        if len(b) > 10 and b[10] == 1:
            cells.setdefault((b[4], b[5], b[6]), b)
    for (k, ri, ci), b in cells.items():
        xw = XOFF[k] + ci * CELL_X
        ok, d = in_view(cam, az, hfov, xw + 75.0, b[8] + 30.0, 120.0)
        if not ok or d > 6000:
            continue
        g0 = b[8] + BW
        lvl = 1 if d < 1800 else 0
        for _ in range(rng.randint(1, 3) if ri % 2 else rng.randint(2, 4)):
            x = xw + rng.uniform(8, CELL_X - 8)
            y = g0 + (rng.uniform(4.0, 10.0) if ri % 2 == 0 else rng.uniform(6.0, 24.0))
            if trail_dist(np.array([x]), np.array([y]))[0] < 6.0:
                continue
            zg = zg_at(x, y)
            hgt = rng.uniform(9.0, 13.2)
            rad = rng.uniform(5.0, 7.5)
            col = cols[rng.randrange(len(cols))] * rng.uniform(0.9, 1.05)
            if drone:
                add_crown(S, x, y, zg + hgt - rad * 0.5, rad * 1.1, rad, rad * 0.5, col, 1)
            elif lvl:
                add_tree_irr(S, rng, x, y, zg, hgt, rad, col, 1)
            else:
                add_tree(S, rng, x, y, zg, hgt, rad, col, 0)
            n += 1
    # the Old Trail lane: an uneven double line of old trees
    pts = []
    for (ax, ay), (bx, by) in zip(TRAIL[:-1], TRAIL[1:]):
        L = math.hypot(bx - ax, by - ay)
        nx, ny = -(by - ay) / L, (bx - ax) / L
        for t in np.arange(0.0, L, 15.0):
            for sd in (-1.0, 1.0):
                if rng.random() < 0.25:
                    continue
                f = (t + rng.uniform(-3, 3)) / L
                pts.append((ax + (bx - ax) * f + sd * nx * 6.5, ay + (by - ay) * f + sd * ny * 6.5))
    for (x, y) in pts:
        ok, d = in_view(cam, az, hfov, x, y, 10.0)
        if not ok or d > 6000:
            continue
        lu_here, _ = lu_at(np.array([x]), np.array([y]))
        zg = zg_at(x, y)
        hgt = rng.uniform(10.0, 13.2)
        rad = rng.uniform(4.5, 6.5)
        col = cols[rng.randrange(len(cols))] * rng.uniform(0.9, 1.05)
        if drone:
            add_crown(S, x, y, zg + hgt - rad * 0.5, rad * 1.1, rad, rad * 0.5, col, 1)
        else:
            add_tree(S, rng, x, y, zg, hgt, rad, col, 0 if d > 1800 else 1)
        n += 1
    print(f"  old trees: {n}", flush=True)
    return n


def add_life(S, cam, az, hfov, drone, rng):
    """Street trees, trams, poles, stops, traffic, people, gallery and court life, clan-field work (--v2 only)."""
    B = Batch()
    LIFE_D = 1700.0
    PEOPLE_D = 1250.0 if drone else 1500.0
    keys = {(b[4], b[5], b[6]) for b in BLOCKS}
    cnt = dict(elm=0, tram=0, stop=0, people=0, cyc=0, laundry=0, items=0, field=0)

    def ppl_ok(d):
        return d < PEOPLE_D

    for b in BLOCKS + GHOSTS:
        x0, x1, y0, n, k, ri, ci = b[:7]
        bw, gy = b[7], b[8]
        ghost = bool(b[9])
        efield = b[10] if len(b) > 10 else 0
        oldlane = LAYERS["on"] and efield == 1
        ok, d = in_view(cam, az, hfov, (x0 + x1) / 2, y0 + 8, 75.0)
        if not ok or d > 4200:
            continue
        cells = [ci] if x1 - x0 < 200 else [ci, ci + 1]
        # --- street trees (south edge of each tram street), always drawn to 4.2 km as before
        if ri % 2 == 0 and not oldlane:
            ys = gy + BW + 5.5
            lvl = 1 if d < 1500 else 0
            for xe in np.arange(x0 + 4, x1 - 2, 13.0 if not drone else 9.5):
                xe += rng.uniform(-3.5, 3.5)
                if rng.random() < 0.08:
                    continue                          # a gap where an old elm came down
                young = rng.random() < (0.8 if (LAYERS["on"] and efield == 6) else 0.15)
                zg = zg_at(xe, ys)
                hgt = rng.uniform(6.0, 8.0) if young else rng.uniform(10.0, 13.0)
                rad = rng.uniform(2.4, 3.0) if young else rng.uniform(3.6, 4.8)
                if drone:
                    col = ELM_MATTE[rng.randrange(len(ELM_MATTE))] * rng.uniform(0.94, 1.04)
                    add_street_crown(S, xe, ys + rng.uniform(-0.6, 0.6), zg, hgt - 1.5, rad, col)
                elif lvl == 0:
                    add_tree(S, rng, xe, ys, zg, hgt, rad, mute(ELM[rng.randrange(len(ELM))], 0.2), 0)
                else:
                    add_tree_irr(S, rng, xe, ys + rng.uniform(-0.8, 0.8), zg, hgt, rad,
                                 mute(ELM[rng.randrange(len(ELM))], 0.2), 1)
                cnt["elm"] += 1
        if d > LIFE_D and not (ri % 2 == 0 and d < 3000 and not oldlane):
            continue
        # --- Fire Town lane: no tram, no poles, no stops; walkers and a few bikes on the flagstones
        if ri % 2 == 0 and oldlane:
            if d > LIFE_D:
                continue
            g0 = gy + BW
            if ppl_ok(d):
                for _ in range(rng.choice([0, 1, 1, 2, 3])):
                    xw = rng.uniform(x0 - 10, x1 + 10)
                    yw = g0 + rng.uniform(11.5, 17.0)
                    person(B, rng, xw, yw, zg_at(xw, yw))
                    cnt["people"] += 1
            for _ in range(rng.choice([0, 0, 1])):
                xc = rng.uniform(x0, x1 - 3)
                cyclist(B, rng, xc, g0 + 14.2, zg_at(xc, g0 + 14), trike=rng.random() < 0.4)
                cnt["cyc"] += 1
        # --- tram street north of an even row
        elif ri % 2 == 0:
            g0 = gy + BW                               # the street's south edge
            hl = h01(ri, k, 140)
            liv = "green" if hl < 0.5 else ("rust" if hl < 0.75 else "indigo")
            if rng.random() < 0.25:
                xt = rng.uniform(x0, x1 - 30)
                yt = g0 + (14.15 if rng.random() < 0.5 else 17.85)
                tram(B, xt, yt, zg_at(xt + 15, yt), liv)
                cnt["tram"] += 1
            if d > LIFE_D:
                continue
            # a stop on about two cells in five, staggered platforms either side of the bed
            stop = None
            if h01(ri, ci // 3, k, 121) * 3 // 1 == ci % 3 and h01(ri, ci, k, 122) > 0.2:
                xs = x0 + 20 + (x1 - x0 - 90) * h01(ri, ci, k, 123)
                stop = (xs, xs + 70)
                for (pa, pb_, gp0, gp1, back) in ((xs, xs + 40, 10.0, 12.6, 10.0), (xs + 30, xs + 70, 19.6, 22.2, 22.1)):
                    zp = zg_at((pa + pb_) / 2, g0 + gp0)
                    B.box(pa, pb_, g0 + gp0, g0 + gp1, zp - 0.5, zp + 0.3, PLATFORM)
                    sx = pa + 8 + 18 * rng.random()
                    B.box(sx, sx + 9, g0 + gp0 + 0.2, g0 + gp1 - 0.3, zp + 2.7, zp + 2.9, C(100, 86, 70))
                    B.box(sx, sx + 9, g0 + back, g0 + back + 0.12, zp + 0.3, zp + 2.7, C(150, 124, 90))
                    if ppl_ok(d):
                        npp = rng.choice([0, 1, 1, 2, 2, 3, 3, 4, 5, 6])
                        ctr = sx + rng.uniform(-2, 11)
                        for _ in range(npp):
                            px = ctr + rng.gauss(0, 2.2)
                            py = g0 + (rng.uniform(10.2, 11.4) if gp0 < 15 else rng.uniform(20.8, 21.9))
                            person(B, rng, px, py, zp + 0.3, child=rng.random() < 0.12)
                            cnt["people"] += 1
                cnt["stop"] += 1
            # contact-wire poles every 40 m on the bed's south edge, a short arm over both tracks
            if d < 1600:
                ph = 40.0 * h01(ri, k, 141)
                for xp in np.arange(x0 - ((x0 - ph) % 40.0) + 40.0, x1, 40.0):
                    if stop and stop[0] - 2 < xp < stop[0] + 42:
                        continue
                    zp = zg_at(xp, g0 + 11.9)
                    B.box(xp - 0.13, xp + 0.13, g0 + 11.77, g0 + 12.03, zp, zp + 7.0, POLE)
                    B.box(xp - 0.08, xp + 0.08, g0 + 11.9, g0 + 18.6, zp + 6.55, zp + 6.75, POLE)
            # cyclists and cargo trikes on the cycle lane, walkers on the paths, parked bikes at the gallery front
            for _ in range(rng.choice([0, 0, 1, 1, 1, 2, 3])):
                xc = rng.uniform(x0, x1 - 3)
                cyclist(B, rng, xc, g0 + rng.choice([9.0, 11.0]), zg_at(xc, g0 + 10), trike=rng.random() < 0.28)
                cnt["cyc"] += 1
            if ppl_ok(d):
                for _ in range(rng.choice([0, 0, 0, 1, 1, 2, 3])):
                    xw = rng.uniform(x0, x1)
                    yw = g0 + rng.choice([1.2, 1.9, 21.0, 22.6, 23.2])
                    person(B, rng, xw, yw, zg_at(xw, yw))
                    cnt["people"] += 1
                    if rng.random() < 0.35:
                        person(B, rng, xw + rng.uniform(0.6, 1.0), yw + rng.uniform(-0.3, 0.3), zg_at(xw, yw),
                               child=rng.random() < 0.4)
                        cnt["people"] += 1
            if (k, ri + 1, ci) in keys:
                for _ in range(rng.choice([0, 0, 1, 1, 2])):
                    xb0 = rng.uniform(x0 + 5, x1 - 10)
                    zb0 = zg_at(xb0, g0 + 27)
                    for j in range(rng.randint(2, 6)):
                        xx = xb0 + j * rng.uniform(0.6, 0.8)
                        B.box(xx, xx + 0.14, g0 + 26.2, g0 + 27.9, zb0, zb0 + 1.0, BIKE)
                        cnt["items"] += 1
        else:
            # --- garden court north of an odd row
            if d > LIFE_D:
                continue
            g0 = gy + BW
            for cc in cells:
                xw = XOFF[k] + cc * CELL_X
                play, pu, pg, pa, pbb, path, u0, u1 = court_feats(np.int64(ri), np.int64(cc), np.int64(k))
                if bool(play):
                    px, py = xw + float(pu), g0 + float(pg)
                    zp = zg_at(px, py)
                    if rng.random() < 0.4:              # a log swing frame on the worn patch
                        fx = px + rng.uniform(-2, 1)
                        B.box(fx, fx + 0.22, py - 0.11, py + 0.11, zp, zp + 2.3, POLE)
                        B.box(fx + 3.0, fx + 3.22, py - 0.11, py + 0.11, zp, zp + 2.3, POLE)
                        B.box(fx, fx + 3.22, py - 0.12, py + 0.12, zp + 2.3, zp + 2.5, POLE)
                    if ppl_ok(d) and rng.random() < 0.65:
                        for _ in range(rng.randint(2, 5)):
                            person(B, rng, px + rng.gauss(0, float(pa) * 0.45), py + rng.gauss(0, float(pbb) * 0.45),
                                   zp, child=True)
                            cnt["people"] += 1
                        if rng.random() < 0.6:
                            person(B, rng, px + float(pa) + rng.uniform(0.5, 2.5), py + rng.uniform(-1, 1), zp)
                            cnt["people"] += 1
                if rng.random() < 0.18:                 # braided corn drying on a rack near the gallery front
                    rx = xw + rng.uniform(20, 120)
                    for j in range(rng.randint(1, 3)):
                        zr = zg_at(rx, g0 + 24)
                        B.box(rx + j * 4.5, rx + j * 4.5 + 3.6, g0 + 23.6, g0 + 24.2, zr + 0.6, zr + 2.0, CORN_GOLD)
                        B.box(rx + j * 4.5, rx + j * 4.5 + 0.15, g0 + 23.8, g0 + 24.0, zr, zr + 2.2, POLE)
                        B.box(rx + j * 4.5 + 3.45, rx + j * 4.5 + 3.6, g0 + 23.8, g0 + 24.0, zr, zr + 2.2, POLE)
                        cnt["items"] += 1
                if rng.random() < 0.1:                  # a squash heap at the end of a bed
                    sx, sy = xw + rng.uniform(20, 120), g0 + rng.uniform(4, 20)
                    zs = zg_at(sx, sy)
                    B.box(sx, sx + rng.uniform(1.2, 2.2), sy, sy + rng.uniform(0.9, 1.5), zs, zs + 0.5,
                          SQUASH[rng.randrange(len(SQUASH))])
                    cnt["items"] += 1
                if ppl_ok(d) and rng.random() < 0.3:    # someone working the beds
                    sx, sy = xw + rng.uniform(15, 130), g0 + rng.uniform(4, 22)
                    person(B, rng, sx, sy, zg_at(sx, sy))
                    cnt["people"] += 1
                if rng.random() < 0.05:                 # a laundry line in the court (few)
                    lx, ly = xw + rng.uniform(20, 110), g0 + rng.uniform(5, 12)
                    zl = zg_at(lx, ly)
                    B.box(lx, lx + 0.12, ly - 0.06, ly + 0.06, zl, zl + 2.0, POLE)
                    B.box(lx + 9.0, lx + 9.12, ly - 0.06, ly + 0.06, zl, zl + 2.0, POLE)
                    xx = lx + 0.5
                    while xx < lx + 8.4:
                        wdt = rng.uniform(0.45, 0.95)
                        if rng.random() < 0.75:
                            B.box(xx, xx + wdt, ly - 0.03, ly + 0.03, zl + 1.95 - rng.uniform(0.5, 0.9), zl + 1.95,
                                  LINEN[rng.randrange(len(LINEN))])
                        xx += wdt + rng.uniform(0.08, 0.4)
                    cnt["laundry"] += 1
        # --- gallery life on the south face (decks drawn under 3.2 km; life under LIFE_D)
        if d < LIFE_D and n > 1 and d < 3200 and not ghost:
            laundry_block = h01(ri, ci, k, 142) < 0.15     # seed picked so the first V2 row shows one
            lfloor = 1 + int(h01(ri, ci, k, 132) * (n - 1))
            nbays = int((x1 - x0 - 2.2) // 6.0)
            lb0 = int(h01(ri, ci, k, 133) * max(nbays - 3, 1))
            lbn = 1 + int(h01(ri, ci, k, 134) * 3)
            zb_ = block_zg(x0, x1, y0, bw)
            for f in range(1, n):
                zf = zb_ + GF + (f - 1) * FL
                busy = 0.3 + 1.4 * h01(ri, ci, k, f, 130)    # each floor is a clan house with its own habits
                for j in range(nbays):
                    bx = x0 + 1.2 + 6.0 * j
                    if laundry_block and f == lfloor and lb0 <= j < lb0 + lbn:
                        xx = bx + 0.4
                        while xx < bx + 5.4:
                            wdt = rng.uniform(0.4, 0.9)
                            if rng.random() < 0.8:
                                B.box(xx, xx + wdt, y0 - 1.56, y0 - 1.5, zf + FL - 0.4 - rng.uniform(0.55, 1.0),
                                      zf + FL - 0.4, LINEN[rng.randrange(len(LINEN))])
                            xx += wdt + rng.uniform(0.06, 0.35)
                        cnt["laundry"] += 1
                        continue
                    u = rng.random()
                    if u < 0.05 * busy:
                        ln = rng.uniform(1.5, 4.0)
                        B.box(bx + 0.5, bx + 0.5 + ln, y0 - 0.6, y0 - 0.05, zf, zf + rng.uniform(1.2, 1.9),
                              FIREWOOD * rng.uniform(0.85, 1.1))
                        cnt["items"] += 1
                    elif u < 0.15 * busy:
                        if rng.random() < 0.5:     # a planter box hung on the rail, its plants over the rail top
                            px = bx + rng.uniform(0.4, 3.6)
                            ln = rng.uniform(0.8, 2.0)
                            B.box(px, px + ln, y0 - 1.98, y0 - 1.8, zf + 0.75, zf + 1.1, C(128, 104, 76))
                            B.box(px + 0.05, px + ln - 0.05, y0 - 1.96, y0 - 1.82, zf + 1.1,
                                  zf + rng.uniform(1.35, 1.7), POTS[rng.randrange(len(POTS))])
                        else:
                            for _ in range(rng.randint(1, 3)):
                                px = bx + rng.uniform(0.5, 5.2)
                                B.box(px, px + 0.5, y0 - 1.72, y0 - 1.22, zf, zf + rng.uniform(0.6, 1.6),
                                      POTS[rng.randrange(len(POTS))])
                        cnt["items"] += 1
                    elif u < 0.19 * busy:
                        for jj in range(rng.randint(2, 4)):
                            px = bx + 0.8 + jj * 0.45
                            B.box(px, px + 0.18, y0 - 1.62, y0 - 1.44, zf + FL - 1.15, zf + FL - 0.35, CORN_GOLD)
                        cnt["items"] += 1
                    elif u < 0.22 * busy:
                        B.box(bx + 1.0, bx + 2.7, y0 - 0.45, y0 - 0.15, zf, zf + 1.0, BIKE)
                        cnt["items"] += 1
                    if d < 900 and rng.random() < 0.012:
                        person(B, rng, bx + rng.uniform(0.5, 5), y0 - rng.uniform(0.6, 1.3), zf)
                        cnt["people"] += 1
    # --- clan-field strips: field robots, pickers and harvest heaps, orchard crates, lacrosse goals
    fields = set()
    d0 = 260.0
    for _ in range(9000):
        dd = math.sqrt(rng.uniform(d0 * d0, LIFE_D * LIFE_D))
        ang = math.radians(az + rng.uniform(-hfov / 2 - 3, hfov / 2 + 3))
        x, y = cam[0] + dd * math.sin(ang), cam[1] + dd * math.cos(ang)
        strip, ch = clan_strip_use(np.array([x]), np.array([y]))
        if not strip[0]:
            continue
        ch = float(ch[0])
        zg = zg_at(x, y)
        u = rng.random()
        if ch < 0.35 and u < 0.012:                       # orchard: a row of apple crates, a picker or two
            for j in range(rng.randint(2, 5)):
                B.box(x + j * 1.5, x + j * 1.5 + 1.2, y, y + 1.2, zg, zg + 0.8, CRATE * rng.uniform(0.9, 1.06))
            if dd < PEOPLE_D:
                for _ in range(rng.randint(0, 3)):
                    person(B, rng, x + rng.uniform(-6, 10), y + rng.uniform(-4, 4), zg)
                    cnt["people"] += 1
            cnt["field"] += 1
        elif 0.35 <= ch < 0.62 and u < 0.007:           # garden field: a low solar field robot (no cab, no boom)
            rc = ROBOT[rng.randrange(len(ROBOT))]
            B.box(x, x + 2.4, y - 0.75, y + 0.75, zg + 0.35, zg + 0.95, rc)
            B.box(x - 0.1, x + 2.5, y - 0.85, y + 0.85, zg + 0.95, zg + 1.02, SOLAR)
            if dd < PEOPLE_D and rng.random() < 0.6:
                for _ in range(rng.randint(2, 4)):
                    person(B, rng, x + rng.uniform(-8, 8), y + rng.uniform(-5, 5), zg)
                    cnt["people"] += 1
            cnt["field"] += 1
        elif 0.35 <= ch < 0.62 and u < 0.017:           # a harvest heap: squash and the ash baskets beside it
            B.box(x, x + rng.uniform(2.0, 4.0), y, y + rng.uniform(1.5, 2.5), zg, zg + rng.uniform(0.5, 0.9),
                  SQUASH[rng.randrange(len(SQUASH))])
            for j in range(rng.randint(0, 4)):
                B.box(x - 1.0 - j * 0.8, x - 0.4 - j * 0.8, y, y + 0.6, zg, zg + 0.5, CRATE)
            cnt["field"] += 1
        elif 0.62 <= ch < 0.8:
            fx, fy, fok = pitch_local(np.array([x]), np.array([y]), np.array([lu_at(x, y)[1]]))
            if fok[0]:
                yo = YOFF.get(int(lu_at(x, y)[1]), 0.0)
                r2 = math.floor((y - yo) / PITCH_Y)
                r2 -= r2 % 2
                fields.add((round(x - float(fx[0]), 1), yo + r2 * PITCH_Y + 46.0))
    for (fx0, fy0) in fields:
        gst, gch = clan_strip_use(np.array([fx0 + 12.0, fx0 + 98.0]), np.array([fy0, fy0]))
        if not (gst.all() and ((gch >= 0.62) & (gch < 0.8)).all()):
            continue
        for gxp in (fx0 + 12.0, fx0 + 98.0):
            zg = zg_at(gxp, fy0)
            sgn = -1.0 if gxp < fx0 + 50 else 1.0
            B.box(min(gxp, gxp + sgn * 1.1), max(gxp, gxp + sgn * 1.1), fy0 - 0.92, fy0 + 0.92, zg, zg + 1.83, GOAL)
        cnt["field"] += 1
    B.flush(S)
    print(f"  life layer: {cnt}", flush=True)
    return cnt


# ------------------------------------------------------------------ rasteriser (vectorised for small triangles)
def raster(X, Y, D, ids, zb, ib, eps=1e-7):
    H, W = zb.shape
    zf = zb.reshape(-1)
    if_ = ib.reshape(-1)
    xmin = np.maximum(np.ceil(X.min(1) - 0.5), 0).astype(np.int64)
    xmax = np.minimum(np.floor(X.max(1) - 0.5), W - 1).astype(np.int64)
    ymin = np.maximum(np.ceil(Y.min(1) - 0.5), 0).astype(np.int64)
    ymax = np.minimum(np.floor(Y.max(1) - 0.5), H - 1).astype(np.int64)
    valid = (xmin <= xmax) & (ymin <= ymax)
    x0, x1, x2 = X[:, 0], X[:, 1], X[:, 2]
    y0, y1, y2 = Y[:, 0], Y[:, 1], Y[:, 2]
    area = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
    valid &= np.abs(area) > 1e-12
    area = np.where(np.abs(area) > 1e-12, area, 1.0)
    b0x, b0y, b0c = (y1 - y2) / area, (x2 - x1) / area, (x1 * y2 - x2 * y1) / area
    b1x, b1y, b1c = (y2 - y0) / area, (x0 - x2) / area, (x2 * y0 - x0 * y2) / area
    size = np.maximum(xmax - xmin + 1, ymax - ymin + 1)

    def commit(pix, dep, tid):
        if pix.size == 0:
            return
        order = np.lexsort((dep, pix))
        p = pix[order]
        last = np.r_[p[1:] != p[:-1], True]
        sel = order[last]
        p, d, t = pix[sel], dep[sel], tid[sel]
        upd = d > zf[p]
        zf[p[upd]] = d[upd]
        if_[p[upd]] = t[upd]

    prev = 0
    for Sz in (1, 2, 4, 8, 16, 32, 64):
        g = np.nonzero(valid & (size <= Sz) & (size > prev))[0]
        prev = Sz
        if g.size == 0:
            continue
        chunk = max(1, int(4_000_000 // (Sz * Sz)))
        off = np.arange(Sz)
        for c0 in range(0, g.size, chunk):
            gi = g[c0:c0 + chunk]
            px = xmin[gi, None, None] + off[None, None, :]
            py = ymin[gi, None, None] + off[None, :, None]
            fx, fy = px + 0.5, py + 0.5
            w0 = b0c[gi, None, None] + b0x[gi, None, None] * fx + b0y[gi, None, None] * fy
            w1 = b1c[gi, None, None] + b1x[gi, None, None] * fx + b1y[gi, None, None] * fy
            w2 = 1.0 - w0 - w1
            m = (w0 >= -eps) & (w1 >= -eps) & (w2 >= -eps) & (px <= xmax[gi, None, None]) & (py <= ymax[gi, None, None])
            if not m.any():
                continue
            dep = w0 * D[gi, 0, None, None] + w1 * D[gi, 1, None, None] + w2 * D[gi, 2, None, None]
            tid = np.broadcast_to(ids[gi, None, None], m.shape)
            commit((py * W + px)[m], dep[m], tid[m])
    for t in np.nonzero(valid & (size > 64))[0]:
        xs = np.arange(xmin[t], xmax[t] + 1) + 0.5
        for r0 in range(ymin[t], ymax[t] + 1, 256):
            r1 = min(ymax[t] + 1, r0 + 256)
            ys = (np.arange(r0, r1) + 0.5)[:, None]
            w0 = b0c[t] + b0x[t] * xs[None, :] + b0y[t] * ys
            w1 = b1c[t] + b1x[t] * xs[None, :] + b1y[t] * ys
            w2 = 1.0 - w0 - w1
            m = (w0 >= -eps) & (w1 >= -eps) & (w2 >= -eps)
            if not m.any():
                continue
            dep = w0 * D[t, 0] + w1 * D[t, 1] + w2 * D[t, 2]
            sz = zb[r0:r1, xmin[t]:xmax[t] + 1]
            si = ib[r0:r1, xmin[t]:xmax[t] + 1]
            upd = m & (dep > sz)
            sz[upd] = dep[upd]
            si[upd] = ids[t]


def clip_near(Pc, near):
    z = Pc[:, :, 2]
    allin = (z >= near).all(1)
    anyin = (z >= near).any(1)
    outT, outI = [Pc[allin]], [np.nonzero(allin)[0]]
    ex, ei = [], []
    for t in np.nonzero(anyin & ~allin)[0]:
        poly = list(Pc[t])
        res = []
        for i in range(3):
            a, b = poly[i], poly[(i + 1) % 3]
            ain, bin_ = a[2] >= near, b[2] >= near
            if ain:
                res.append(a)
            if ain != bin_:
                k = (near - a[2]) / (b[2] - a[2])
                res.append(a + (b - a) * k)
        for i in range(1, len(res) - 1):
            ex.append([res[0], res[i], res[i + 1]])
            ei.append(t)
    if ex:
        outT.append(np.array(ex))
        outI.append(np.array(ei))
    return np.concatenate(outT), np.concatenate(outI)


def shadow_map(T, center, half, res, s):
    lr = np.cross(s, [0, 0, 1.0])
    lr /= np.linalg.norm(lr)
    lu = np.cross(lr, s)
    A = (T @ lr - (center @ lr) + half) / (2 * half) * res
    B = (T @ lu - (center @ lu) + half) / (2 * half) * res
    Dd = T @ s
    near = (A.max(1) >= 0) & (A.min(1) < res) & (B.max(1) >= 0) & (B.min(1) < res)
    zb = np.full((res, res), -1e12, dtype=np.float64)
    ib = np.zeros((res, res), dtype=np.int32)
    idx = np.nonzero(near)[0]
    raster(A[idx], B[idx], Dd[idx], idx.astype(np.int32), zb, ib)
    return dict(zb=zb, lr=lr, lu=lu, c=center, half=half, res=res)


def shadow_lookup(sm, P, s):
    a = (P @ sm["lr"] - sm["c"] @ sm["lr"] + sm["half"]) / (2 * sm["half"]) * sm["res"] - 0.5
    b = (P @ sm["lu"] - sm["c"] @ sm["lu"] + sm["half"]) / (2 * sm["half"]) * sm["res"] - 0.5
    d = P @ s
    res = sm["res"]
    inside = (a >= 0) & (a < res - 1) & (b >= 0) & (b < res - 1)
    lit = np.ones(P.shape[0], dtype=np.float32)
    if not inside.any():
        return lit, inside
    ai, bi = a[inside], b[inside]
    i0, j0 = np.floor(ai).astype(np.int64), np.floor(bi).astype(np.int64)
    fa, fb = ai - i0, bi - j0
    texel = 2 * sm["half"] / res
    bias = 0.08 + 2.0 * texel
    dd = d[inside]
    zb = sm["zb"]
    acc = np.zeros(ai.shape[0], dtype=np.float64)
    for di, dj, wt in [(0, 0, (1 - fa) * (1 - fb)), (1, 0, fa * (1 - fb)), (0, 1, (1 - fa) * fb), (1, 1, fa * fb)]:
        acc += wt * (dd >= zb[j0 + dj, i0 + di] - bias)
    lit[inside] = acc
    return lit, inside


# ------------------------------------------------------------------ procedural surfaces
def fade(period_m, pxm, lo=2.0, span=2.5):
    """1 where a pattern of this period spans many pixels, 0 where it would alias."""
    return np.clip((period_m / pxm - lo) / span, 0, 1)


def stripe(v, period, a, b):
    m = np.mod(v, period)
    return (m >= a) & (m < b)


def era_wall(bp, u, h, hv):
    """Per-era timber, stone, stone storeys, window grid and shopfront grid (vectorised over points)."""
    era = bp["era"].astype(int)
    n = era.size
    tA = TIMBER_A[None] * (1 - hv)[:, None] + TIMBER_B[None] * hv[:, None]
    hv1 = h01(bp["pid"], 920)[:, None]
    t = np.select([(era == 1)[:, None], (era == 2)[:, None], (era == 3)[:, None], (era == 4)[:, None],
                   (era == 5)[:, None], (era == 6)[:, None]],
                  [TIMBER_OLD[None] * (0.95 + 0.08 * hv1),
                   TIMBER_CANAL[None] * (0.95 + 0.08 * hv1),
                   TIMBER_A[None] * (0.45 - 0.35 * hv1) + TIMBER_B[None] * (0.55 + 0.35 * hv1),
                   TIMBER_CONC[None] * (0.7 + 0.3 * hv1) + TIMBER_B[None] * (0.3 - 0.3 * hv1),
                   TIMBER_A[None] * (0.75 - 0.3 * hv1) + TIMBER_B[None] * (0.25 + 0.3 * hv1),
                   TIMBER_NEW[None] * (0.96 + 0.06 * hv1)], tA).astype(np.float32)
    if IRR["on"]:     # each floor is a clan house: its own tone, and a soft drift along the wall
        kf = np.floor((h - GF) / FL)
        t = t * (0.97 + 0.06 * h01(bp["pid"], kf, 71))[:, None] * \
            (0.975 + 0.05 * vnoise(u, bp["pid"] * 7.0, 22.0, 72))[:, None]
    look = [ERA_LOOK.get(e_, ERA_LOOK[3]) for e_ in range(7)]
    stone = np.stack([l_["stone"] for l_ in look])[era]
    sto = np.array([l_["sto"] for l_ in look])[era]
    W_ = [np.array([l_["win"][j] for l_ in look])[era] for j in range(5)]
    G_ = [np.array([l_["shop"][j] for l_ in look])[era] for j in range(4)]
    return t, stone, sto, W_, G_


def coursed(stone, u, h, bp, pxm):
    """Coursed limestone: a joint every 0.55 m, each course and stone its own tone, older eras darker at the foot."""
    crs = np.floor(h / 0.55)
    st = np.floor((u + 0.6 * np.mod(crs, 2)) / 1.2)
    t = 0.94 + 0.1 * h01(crs, st, bp["pid"], 941)
    jt = stripe(h, 0.55, 0.0, 0.06)
    f = fade(0.55, pxm, lo=2.0)
    t = 1.0 + (t * np.where(jt, 0.86, 1.0) - 1.0) * f
    old = (bp["era"] <= 2).astype(np.float64)
    foot = 1.0 - old * 0.12 * np.clip(1.0 - h / 1.6, 0, 1)
    return stone * (t * foot)[:, None]


def roof_layers(P, bp, u, side, tone, col, pxm):
    """Roof by era: Fire Town darkest with the most repair patches and no solar; Canal and Tram rows dark with
    patches and some solar; Glulam rows lighter with solar on most; New rows warmer new shingle, no patches, a solar
    strip along the whole south flank."""
    era = bp["era"].astype(int)
    pid = bp["pid"]
    look = [ERA_LOOK.get(e_, ERA_LOOK[3]) for e_ in range(7)]
    sh = np.array([l_["sh"] for l_ in look])[era]
    col = col * sh[:, None]
    col = np.where((era == 6)[:, None], col / SHINGLE[None] * SHINGLE_NEW[None], col)
    npatch = np.array([l_["patch"] for l_ in look])[era]
    for j in range(4):
        a = h01(pid, 20 + j)
        ln = 0.05 + 0.1 * h01(pid, 30 + j)
        sd = np.where(h01(pid, 40 + j) < 0.5, -1.0, 1.0)
        has = (j < npatch) & (h01(pid, 50 + j) < 0.8)
        dark = h01(pid, 55 + j) < 0.35            # old roofs: some patches darker (moss, damp), most lighter
        m = has & (u > a) & (u < a + ln) & (side * sd > 0.8) & (side * sd < 7.5)
        pc = np.where(dark[:, None], SHINGLE[None] * 0.78 * tone[:, None], SHINGLE_P[None] * tone[:, None])
        col = np.where(m[:, None], pc * sh[:, None], col)
    sol = np.array([l_["solar"] for l_ in look])[era]
    has = h01(pid, 60) < sol
    full = era == 6
    a = np.where(full, 0.04, 0.1 + 0.4 * h01(pid, 61))
    ln = np.where(full, 0.92, 0.25 + 0.3 * h01(pid, 62))
    m = has & (u > a) & (u < a + ln) & (side < -1.6) & (side > -7.4)
    a2 = a + ln + 0.04 + 0.1 * h01(pid, 64)
    m |= has & ~full & (h01(pid, 63) < 0.35) & (u > a2) & (u < a2 + 0.08 + 0.12 * h01(pid, 65)) & \
        (side < -2.4) & (side > -7.4)
    # panels, never one dark sheet (docs/08: a solid solar sheet reads as a pool from the air): modules in 6 m runs
    # with a 0.45 m gap, two rows with a 0.4 m walkway between; the gaps fade to a lighter mean when under a pixel
    gap = stripe(P[:, 0], 6.0, 5.55, 6.0) | ((side < -4.15) & (side > -4.55))
    fg = fade(0.9, pxm, lo=1.0, span=2.0)
    sc = np.where(gap[:, None], col, SOLAR[None])
    sc = sc * fg[:, None] + (SOLAR[None] * 0.86 + col * 0.14) * (1 - fg)[:, None]
    return np.where(m[:, None], sc, col)


def shade_walls(P, bp, pxm, south):
    n = P.shape[0]
    x0 = bp["x0"]; x1 = bp["x1"]; zg = bp["zg"]; ns = bp["n"]; hv = bp["hv"]; gal = bp["gal"]
    u = P[:, 0] - x0
    L = x1 - x0
    h = P[:, 2] - zg
    timber = (TIMBER_A[None] * (1 - hv)[:, None] + TIMBER_B[None] * hv[:, None]).astype(np.float32)  # honey -> silver-grey
    timber = timber * (0.97 + 0.06 * h01((u // 9.0), bp["pid"])[:, None])
    if IRR["on"]:     # each floor is a clan house: its own tone, and a soft drift along the wall
        kf = np.floor((h - GF) / FL)
        timber = timber * (0.97 + 0.06 * h01(bp["pid"], kf, 71))[:, None] * \
            (0.975 + 0.05 * vnoise(u, bp["pid"] * 7.0, 22.0, 72))[:, None]
    base = np.where((h < GF)[:, None], STONE[None], timber)
    # window rows: one per storey
    k = np.floor((h - GF) / FL)
    hh = (h - GF) - k * FL
    upper = (h >= GF) & (k < ns - 1)
    winv = upper & (hh > 0.8) & (hh < 2.75)
    winh = stripe(u, 2.6, 0.75, 1.85) & (u > 2.0) & (u < L - 2.0)
    gfw = (h < GF) & (h > 0.35) & (h < 2.75) & stripe(u, 5.2, 0.9, 3.7) & (u > 2.0) & (u < L - 2.0)
    if not south:
        winh = stripe(u, 3.4, 1.2, 2.1) & (u > 2.0) & (u < L - 2.0)
    gfrac = None
    if LAYERS["on"]:
        timber, stone, sto, W_, G_ = era_wall(bp, u, h, hv)
        stone = coursed(stone, u, h, bp, pxm)
        base = np.where((h < GF + (sto - 1) * FL)[:, None], stone, timber)
        sp, wa, wb, s0, s1 = W_
        winv = upper & (hh > s0) & (hh < s1)
        winh = np.mod(u, sp)
        winh = (winh >= wa) & (winh < wb) & (u > 2.0) & (u < L - 2.0)
        gs, ga, gb, gt = G_
        gm = np.mod(u, gs)
        gfw = (h < GF) & (h > 0.35) & (h < gt) & (gm >= ga) & (gm < gb) & (u > 2.0) & (u < L - 2.0)
        if not south:
            winh = stripe(u, 3.4, 1.2, 2.1) & (u > 2.0) & (u < L - 2.0)
        gfrac = np.clip((wb - wa) / sp * (s1 - s0) / FL, 0.12, 0.45)
    refl = h01(np.floor(u / 2.6), k, bp["pid"]) < 0.22
    glass = np.where(refl[:, None], GLASS_SKY[None], GLASS[None])
    if IRR["on"]:
        warm = h01(np.floor(u / 2.6), k, bp["pid"], 73) < 0.15
        glass = np.where((warm & ~refl)[:, None], GLASS_WARM[None], glass)
    f_up = fade(1.1, pxm)[:, None]
    f_gf = fade(2.4, pxm)[:, None]
    up_mean = base * (1 - 0.27) + glass * 0.27
    if gfrac is not None:
        up_mean = base * (1 - gfrac)[:, None] + glass * gfrac[:, None]
    gf_mean = base * (1 - 0.33) + glass * 0.33
    wcol = np.where((winv & winh)[:, None], glass, base)
    wcol = np.where(upper[:, None], wcol * f_up + up_mean * (1 - f_up), wcol)
    gcol = np.where(gfw[:, None], glass, base)
    gcol = gcol * f_gf + gf_mean * (1 - f_gf)
    col = np.where((h < GF)[:, None], gcol, wcol)
    # far blocks without gallery geometry: the rails as light bands, decks as a dark line under them
    if south:
        nogal = ~gal
        railb = upper & (hh >= 0.0) & (hh < 1.1) & (k >= 0)
        deckb = upper & (hh >= -0.3) & (hh < 0.0)
        fr = fade(1.1, pxm, lo=1.2, span=1.5)[:, None]
        rc = np.where(railb[:, None], RAIL[None] * 0.95, np.where(deckb[:, None], col * 0.6, col))
        rail_mean = col * (1 - 0.33) + RAIL[None] * 0.33
        rc = np.where(upper[:, None], rc * fr + rail_mean * (1 - fr), rc)
        col = np.where(nogal[:, None], rc, col)
    # a light darkening at the foot (ground contact)
    col = col * (0.82 + 0.18 * np.clip(h / 3.0, 0, 1))[:, None]
    return col


def shade_gable(P, bp, pxm):
    zg = bp["zg"]; wh = bp["wh"]; y0 = bp["y0"]; ns = bp["n"]; hv = bp["hv"]
    v = P[:, 1] - y0
    h = P[:, 2] - zg
    timber = (TIMBER_A[None] * (1 - hv)[:, None] + TIMBER_B[None] * hv[:, None]).astype(np.float32)
    base = np.where((h < GF)[:, None], STONE[None], timber)
    if LAYERS["on"]:
        timber, stone, sto, _w, _g = era_wall(bp, v * 0.0, h, hv)
        stone = coursed(stone, v, h, bp, pxm)
        base = np.where((h < GF + (sto - 1) * FL)[:, None], stone, timber)
    seam = stripe(h - GF, 1.2, 0.0, 0.07) & (h > GF) & (h < wh)
    fs = fade(1.2, pxm, lo=3.0)[:, None]
    base = np.where(seam[:, None], base * (1 - 0.12 * fs), base)
    k = np.floor((h - GF) / FL)
    hh = (h - GF) - k * FL
    upper = (h >= GF) & (h < wh)
    winv = upper & (hh > 0.8) & (hh < 2.75)
    hw = bp["bw"] / 2
    winh = (np.abs(v - hw + 4.6) < 0.55) | (np.abs(v - hw) < 0.55) | (np.abs(v - hw - 4.6) < 0.55)
    door = (h < 2.7) & (np.abs(v - hw) < 1.1)
    gw = (h > 0.6) & (h < 2.6) & ((np.abs(v - hw + 4.8) < 0.7) | (np.abs(v - hw - 4.8) < 0.7))
    sdoor = np.zeros_like(gw)
    if IRR["on"]:
        e = (np.abs(P[:, 0] - bp["x1"]) < np.abs(P[:, 0] - bp["x0"])).astype(np.int64)
        lay = h01(bp["pid"], e, 82)
        s2 = np.where(h01(bp["pid"], e, 83) < 0.5, -1.0, 1.0)
        wide = (lay < 0.33) & (h > 0.6) & (h < 2.6) & (np.abs(v - hw - s2 * 4.6) < 1.6)
        sdoor = (lay >= 0.33) & (lay < 0.5) & (h < 2.5) & (np.abs(v - hw - s2 * 4.8) < 0.6)
        gw = (gw & ~((lay < 0.5) & (np.sign(v - hw) == s2))) | wide
    col = np.where((winv & winh)[:, None], GLASS[None], base)
    col = np.where(door[:, None], DOOR[None], col)
    col = np.where(gw[:, None], GLASS[None], col)
    col = np.where(sdoor[:, None], DOOR[None], col)
    if IRR["on"]:     # the elm-bark door-board and the small clan plaque above it, beside the door (plain)
        sb = np.where(h01(bp["pid"], e, 81) < 0.5, -1.0, 1.0)
        vb = v - hw - sb * 1.75
        board = (np.abs(vb) < 0.32) & (h > 0.9) & (h < 2.0)
        plaque = (np.abs(vb) < 0.22) & (h > 2.15) & (h < 2.55)
        col = np.where(board[:, None], C(92, 78, 62)[None], col)
        col = np.where(plaque[:, None], C(176, 158, 124)[None], col)
    fw = fade(1.1, pxm)[:, None]
    mean = base * 0.85 + GLASS[None] * 0.15
    col = col * fw + mean * (1 - fw)
    arch = h >= wh
    lv = stripe(h - wh, 0.32, 0.0, 0.14)
    fl = fade(0.32, pxm, lo=2.0)[:, None]
    lc = np.where(lv[:, None], LOUVRE_D[None], LOUVRE[None])
    lc = lc * fl + (LOUVRE[None] * 0.6 + LOUVRE_D[None] * 0.4) * (1 - fl)
    col = np.where(arch[:, None], lc, col)
    col = col * (0.82 + 0.18 * np.clip(h / 3.0, 0, 1))[:, None]
    return col


def shade_roof(P, bp, pxm):
    hv = bp["hv"]; x0 = bp["x0"]; x1 = bp["x1"]; yc = bp["yc"]; pid = bp["pid"]
    u = (P[:, 0] - x0) / np.maximum(x1 - x0, 1)
    side = P[:, 1] - yc
    tone = 0.92 + 0.16 * h01(pid, 3)
    col = SHINGLE[None] * tone[:, None] * (0.95 + 0.1 * vnoise(P[:, 0], side + pid * 31.0, 3.5, 17))[:, None]
    if IRR["on"]:     # slow weathering across the city, the sun-side flank a shade lighter
        wf = (0.96 + 0.08 * vnoise(P[:, 0], P[:, 1], 380.0, 91)) * np.where(side < 0, 1.03, 0.985)
        col = col * wf[:, None]
    if LAYERS["on"]:
        return roof_layers(P, bp, u, side, tone, col, pxm)
    # lighter repair patches (0-2 per roof)
    for j in range(2):
        a = h01(pid, 20 + j)
        ln = 0.06 + 0.12 * h01(pid, 30 + j)
        sd = np.where(h01(pid, 40 + j) < 0.5, -1.0, 1.0)
        has = h01(pid, 50 + j) < 0.55
        m = has & (u > a) & (u < a + ln) & (side * sd > 0.8) & (side * sd < 7.5)
        col = np.where(m[:, None], SHINGLE_P[None] * tone[:, None], col)
    # solar strips on the south flank of about a third of the roofs
    has = h01(pid, 60) < 0.28
    a = 0.1 + 0.4 * h01(pid, 61)
    ln = 0.25 + 0.3 * h01(pid, 62)
    m = has & (u > a) & (u < a + ln) & (side < -1.6) & (side > -7.4)
    if IRR["on"]:     # a second, shorter strip on some roofs
        a2 = a + ln + 0.04 + 0.1 * h01(pid, 64)
        m |= has & (h01(pid, 63) < 0.35) & (u > a2) & (u < a2 + 0.08 + 0.12 * h01(pid, 65)) & (side < -2.4) & (side > -7.4)
    col = np.where(m[:, None], SOLAR[None], col)
    return col


def shade_ground(P, pxm):
    x, y = P[:, 0], P[:, 1]
    lu, di = lu_at(x, y)
    n = P.shape[0]
    col = np.zeros((n, 3), np.float32)
    # fields: patches 220 x 380 m
    fi = np.floor(x / 220.0)
    fj = np.floor(y / 380.0)
    fh = h01(fi, fj, 5)
    fcol = np.stack(FIELDS)[np.minimum((fh * len(FIELDS)).astype(int), len(FIELDS) - 1)]
    hilly = z_low(x, y) > 150
    wcol = np.stack(WOODS)[np.minimum((h01(np.floor(x / 60), np.floor(y / 60), 9) * len(WOODS)).astype(int), len(WOODS) - 1)]
    fcol = np.where((hilly & (fh < 0.7))[:, None] | (fh > 0.86)[:, None], wcol, fcol)
    col[:] = fcol
    col = np.where((lu == WATER)[:, None], LAKE[None], col)
    col = np.where((lu == CREEKU)[:, None], CREEK[None], col)
    pm = h01(np.floor(x / 16), np.floor(y / 16), 4) < 0.42
    pk = np.where(pm[:, None], PARK_T[None], PARK[None])
    fp = fade(16.0, pxm)[:, None]
    pk = pk * fp + (PARK[None] * 0.58 + PARK_T[None] * 0.42) * (1 - fp)
    col = np.where((lu == PARKU)[:, None], pk, col)
    if STYLE["drone"]:
        lx0, lx1, ly0, ly1 = LAWN_BOX
        kerb = (lu == LAWNU) & ((np.abs(x - lx0) < 2.0) | (np.abs(x - lx1) < 2.0) | (np.abs(y - ly0) < 2.0)
                                | (np.abs(y - ly1) < 2.0))
        mow = np.where(stripe(x, 30.0, 0.0, 15.0)[:, None], LAWN[None] * 1.05, LAWN[None] * 0.95)
        fm = fade(15.0, pxm)[:, None]
        mow = mow * fm + LAWN[None] * (1 - fm)
        col = np.where((lu == LAWNU)[:, None], mow, col)
        col = np.where(kerb[:, None], STONE[None], col)
        col = np.where((lu == GROVE)[:, None], GROVE_FLOOR[None] * 0.6, col)
    else:
        col = np.where((lu == LAWNU)[:, None], LAWN[None], col)
        col = np.where((lu == GROVE)[:, None], GROVE_FLOOR[None], col)
    col = np.where((lu == OPEN)[:, None], PLAZA[None], col)
    tb = (lu == TRACK)
    col = np.where(tb[:, None], BALLAST[None], col)
    nz = vnoise(x, y, 9.0, 12) * 0.6 + vnoise(x, y, 31.0, 14) * 0.4
    sl = (SLOPE[0][None] * (1 - nz)[:, None] + SLOPE[2][None] * nz[:, None])   # leaf litter and rough grass
    sl = sl * (0.94 + 0.1 * vnoise(x, y, 2.5, 15))[:, None]
    col = np.where((lu == SLOPEU)[:, None], sl, col)
    rk = ROCK[None] * (0.84 + 0.12 * vnoise(x, y, 0.9, 13) + 0.1 * vnoise(x, y, 3.1, 16))[:, None]
    col = np.where((lu == ROCKU)[:, None], rk, col)
    # built ground: rows, streets, courts, lanes
    b = (lu == BUILT)
    if b.any():
        xb, yb, dib, pb = x[b], y[b], di[b].astype(int), pxm[b]
        yo = np.array([YOFF.get(i, 0.0) for i in range(11)])[dib]
        xo = np.array([XOFF.get(i, 0.0) for i in range(11)])[dib]
        r = np.floor((yb - yo) / PITCH_Y)
        loc = yb - yo - r * PITCH_Y
        g = loc - BW
        c = np.floor((xb - xo) / CELL_X)
        cu = xb - xo - c * CELL_X
        lane = 12.0 + 22.0 * h01(r, c, dib)
        jit = (h01(c, r, dib + 50) - 0.5) * 6.0
        inlane = (cu < lane / 2 + jit) | (cu > CELL_X - lane / 2 + jit)
        street = (r % 2 == 0)
        infield = row_in_field(r.astype(np.int64), dib)
        bc = np.zeros((xb.size, 3), np.float32)
        # garden court
        gh = np.clip(vnoise(xb, yb, 6.0, 21) * 0.7 + vnoise(xb, yb, 2.2, 22) * 0.3, 0, 0.999)
        gcol = np.stack(GARDEN)[np.minimum((gh * len(GARDEN)).astype(int), len(GARDEN) - 1)]
        fg = fade(5.0, pxm[b])[:, None]
        gcol = gcol * fg + np.mean(np.stack(GARDEN), 0)[None] * (1 - fg)
        if STYLE["drone"]:
            # garden courts as east-west beds 1.6-2.6 m wide (Three Sisters hills, squash, drying corn), not a mottle
            bed = np.floor((loc - BW) / 2.1)
            bh = h01(bed, np.floor(xb / 23.0), dib + 70)
            bcol = np.stack(GARDEN)[np.minimum((bh * len(GARDEN)).astype(int), len(GARDEN) - 1)] * 0.55 + \
                np.mean(np.stack(GARDEN), 0)[None] * 0.45
            fb = fade(2.1, pb)[:, None]
            gcol = bcol * fb + np.mean(np.stack(GARDEN), 0)[None] * (1 - fb)
        if IRR["on"]:
            gcol = court_irr(loc, cu, r, c, dib, pb)
        campus = (dib == 5) & (np.abs(xb - CAMPUS[0]) < 450) & (np.abs(yb - CAMPUS[1]) < 280)
        gcol = np.where(campus[:, None], LAWN[None], gcol)
        # tram street cross-section (g from the street's south edge)
        sc = np.zeros_like(gcol)
        sc[:] = PATH
        sc = np.where(((g >= 3) & (g < 8))[:, None], GRASS[None], sc)
        sc = np.where(((g >= 8) & (g < 12))[:, None], CYCLE[None], sc)
        sc = np.where(((g >= 12) & (g < 20))[:, None], TRAMBED[None], sc)
        rails = ((np.abs(g - 14.15) < 0.85) | (np.abs(g - 17.85) < 0.85))
        sc = np.where(rails[:, None], RAILC[None], sc)
        sc = np.where(((g >= 24) & (g < 27))[:, None], GRASS[None], sc)
        fs = fade(4.0, pb)[:, None]
        smean = PATH * 0.35 + GRASS * 0.2 + TRAMBED * 0.3 + CYCLE * 0.15
        sc = sc * fs + smean[None] * (1 - fs)
        bc[:] = np.where(street[:, None], sc, gcol)
        under = loc < BW
        bc = np.where((under & inlane)[:, None], PATH[None], np.where(under[:, None], gcol, bc))
        if IRR["on"]:
            dl = np.minimum(np.abs(cu - jit), np.minimum(np.abs(cu - CELL_X - jit), np.abs(cu + CELL_X - jit)))
            lp = np.where((dl < 1.8)[:, None], PATH[None] * 0.94, GRASS[None] * 1.04)
            bc = np.where((~under & inlane & ~street)[:, None], lp, bc)
        else:
            bc = np.where((~under & inlane & ~street)[:, None], PATH[None] * 0.5 + gcol * 0.5, bc)
        # clan-field strips between row fields: orchards, garden fields, playing fields, woodlots (150 x 92 m cells)
        ch = h01(np.floor(xb / 150.0), np.floor(yb / 92.0), dib + 300)
        if STYLE["drone"] or IRR["on"]:
            # one use per strip segment (about 450-900 m long, the strip's full width), so a strip reads as an
            # orchard, a garden field, a playing field or a woodlot between row fields, never a patchwork quilt
            ch = strip_ch(xb, yb, dib)
        orch = PARK_T * 0.6 + GARDEN[0] * 0.4
        cf = np.where((ch < 0.35)[:, None], orch[None], np.where((ch < 0.62)[:, None], gcol,
                      np.where((ch < 0.8)[:, None], LAWN[None], np.stack(WOODS)[3][None])))
        if STYLE["drone"] or IRR["on"]:
            # orchards: tree rows every 6 m (dark crowns on grass); garden fields: long east-west beds; playing
            # fields: mown stripes; woodlots: broken dark canopy
            u6 = np.mod(xb, 6.0) - 3.0
            v6 = np.mod(yb, 6.0) - 3.0
            dot = (u6 * u6 + v6 * v6) < 5.0
            fo = fade(6.0, pb)[:, None]
            oc = np.where(dot[:, None], PARK_T[None] * 0.85, GRASS[None])
            if IRR["on"]:   # orchard trees jittered, sized and gapped (replants, a dead tree taken out)
                oi, oj = np.floor(xb / 4.5), np.floor(yb / 6.5)
                ox = (h01(oi, oj, 401) - 0.5) * 1.4
                oy = (h01(oi, oj, 402) - 0.5) * 1.0
                orr = 1.9 * (0.65 + 0.5 * h01(oi, oj, 403))
                u6 = xb - oi * 4.5 - 2.25 - ox * 0.5
                v6 = yb - oj * 6.5 - 3.25 - oy
                dot = ((u6 * u6 + v6 * v6) < orr * orr) & (h01(oi, oj, 404) > 0.09)
                otone = (0.85 + 0.25 * h01(oi, oj, 405))[:, None]
                oc = np.where(dot[:, None], PARK_T[None] * 0.85 * otone,
                              GRASS[None] * (0.95 + 0.08 * vnoise(xb, yb, 20.0, 406))[:, None])
            oc = oc * fo + orch[None] * (1 - fo)
            gb = h01(np.floor(yb / 3.2), np.floor(xb / 60.0), dib + 310)
            gf = np.stack(GARDEN)[np.minimum((gb * len(GARDEN)).astype(int), len(GARDEN) - 1)] * 0.5 + \
                (GARDEN[3] * 0.5 + GARDEN[0] * 0.5)[None] * 0.5
            fg2 = fade(3.2, pb)[:, None]
            gf = gf * fg2 + np.mean(np.stack(GARDEN), 0)[None] * (1 - fg2)
            ms = np.where(stripe(xb, 24.0, 0.0, 12.0)[:, None], LAWN[None] * 1.06, LAWN[None] * 0.94)
            fm = fade(12.0, pb)[:, None]
            ms = ms * fm + LAWN[None] * (1 - fm)
            if IRR["on"]:   # 110 x 60 m pitches with worn goal creases, rough grass around them
                pfx, pfy, pok = pitch_local(xb, yb, dib)
                inp = pok & (pfx < 110.0) & (pfy > 16.0) & (pfy < 76.0)
                rough = (GRASS * 0.7 + PARK * 0.3)[None] * (0.93 + 0.1 * vnoise(xb, yb, 14.0, 407))[:, None]
                ms = np.where(inp[:, None], ms, rough)
                crease = inp & ((((pfx - 12.0) ** 2 + (pfy - 46.0) ** 2) < 9.0) |
                                (((pfx - 98.0) ** 2 + (pfy - 46.0) ** 2) < 9.0))
                ms = np.where(crease[:, None], WORN[None], ms)
            wn = vnoise(xb, yb, 4.0, 330) * 0.7 + vnoise(xb, yb, 1.5, 331) * 0.3
            wl = WOODS[3][None] * (1 - wn)[:, None] + (WOODS[0] * 0.8 + WOODS[1] * 0.2)[None] * wn[:, None]
            fw = fade(4.0, pb)[:, None]
            wl = (wl * fw + (WOODS[3] * 0.6 + WOODS[0] * 0.4)[None] * (1 - fw)) * 0.85
            cf = np.where((ch < 0.35)[:, None], oc, np.where((ch < 0.62)[:, None], gf,
                          np.where((ch < 0.8)[:, None], ms, wl)))
        bc = np.where((~infield)[:, None], cf, bc)
        if LAYERS["on"]:
            # Fire Town: no tram; each street gap is an old lane (flagstones between grass verges under wide old
            # court trees); the ground round the short old blocks is worn yard; the Old Trail lane crosses it all
            e1 = infield & (era_cell_vec(dib, r, c) == 1)
            if e1.any():
                lanec = TRAILC[None] * (0.94 + 0.08 * vnoise(xb, yb, 3.0, 931))[:, None]
                verge = GRASS[None] * (0.92 + 0.1 * vnoise(xb, yb, 7.0, 932))[:, None]
                oldst = np.where(((g >= 11.0) & (g < 17.5))[:, None], lanec,
                                 np.where(((g < 3.0) | (g >= 26.5))[:, None], PATH[None] * 0.92, verge))
                fl = fade(3.0, pb)[:, None]
                oldst = oldst * fl + (TRAILC * 0.3 + GRASS * 0.5 + PATH * 0.2)[None] * (1 - fl)
                u0, L = e1_span(dib, r, c)
                yard = under & ((cu < u0 - 1.0) | (cu > u0 + L + 1.0))
                yc_ = WORN[None] * 0.55 + PATH[None] * 0.45
                e1c = np.where((street & ~under)[:, None], oldst, bc)
                e1c = np.where(yard[:, None], yc_, e1c)
                bc = np.where(e1[:, None], e1c, bc)
            td = trail_dist(xb, yb)
            tr = (td < 3.6) & (di[b] == 1)
            if tr.any():
                tc = TRAILC[None] * (0.9 + 0.12 * vnoise(xb, yb, 1.6, 933))[:, None]
                bc = np.where(tr[:, None], tc, np.where(((td < 5.5) & (di[b] == 1))[:, None],
                                                        bc * 0.85 + WORN[None] * 0.15, bc))
        col[b] = bc
    if IRR["on"]:     # slow tonal drift over all land (wear, damp, mowing), never on water, plazas or ballast
        lf = 0.95 + 0.07 * vnoise(x, y, 85.0, 701) + 0.05 * vnoise(x, y, 330.0, 702) - 0.01
        keep = (lu != WATER) & (lu != OPEN) & (lu != TRACK) & (lu != CREEKU)
        col = np.where(keep[:, None], col * lf[:, None], col)
    return col


# ------------------------------------------------------------------ rendering
class Camera:
    def __init__(self, pos, az, pitch, hfov, w, h, horizon):
        self.C = np.array(pos, dtype=np.float64)
        a, p = math.radians(az), math.radians(pitch)
        self.f = np.array([math.sin(a) * math.cos(p), math.cos(a) * math.cos(p), math.sin(p)])
        self.r = np.array([math.cos(a), -math.sin(a), 0.0])
        self.u = np.cross(self.r, self.f)
        self.fpx = (w / 2) / math.tan(math.radians(hfov / 2))
        self.cy = h * horizon


def curve(T, cam):
    d2 = (T[..., 0] - cam[0]) ** 2 + (T[..., 1] - cam[1]) ** 2
    T = T.copy()
    T[..., 2] -= d2 / (2 * R_EFF)
    return T


def render(view, out_path, ss=2, scale=1.0):
    t0 = time.time()
    STYLE["drone"] = view.get("kind") == "drone"
    W1, H1 = int(3840 * scale), int(2160 * scale)
    W, H = W1 * ss, H1 * ss
    S = build_scene(view)
    T, COL, KIND, PAR, N = S.arrays()
    T = curve(T, view["pos"])
    cam = Camera(view["pos"], view["az"], view.get("pitch", 0.0), view["hfov"], W, H, view["horizon"])
    s = sun_vec()
    print(f"  {len(T)} triangles ({time.time() - t0:.1f}s)", flush=True)
    Pc = np.stack([(T - cam.C) @ cam.r, (T - cam.C) @ cam.u, (T - cam.C) @ cam.f], axis=-1)
    Pc, idx = clip_near(Pc, 0.5)
    X = W / 2 + cam.fpx * Pc[:, :, 0] / Pc[:, :, 2]
    Y = cam.cy - cam.fpx * Pc[:, :, 1] / Pc[:, :, 2]
    inv = 1.0 / Pc[:, :, 2]
    zb = np.zeros((H, W), dtype=np.float64)
    ib = np.full((H, W), -1, dtype=np.int32)
    raster(X, Y, inv, idx.astype(np.int32), zb, ib)
    print(f"  camera pass {time.time() - t0:.1f}s", flush=True)
    fwd = np.array([cam.f[0], cam.f[1], 0.0])
    fwd /= np.linalg.norm(fwd)
    fd, fh = view.get("fine_shadow", (1300.0, 1500.0))
    fine = shadow_map(T, cam.C * np.array([1, 1, 0]) + fwd * fd + np.array([0, 0, 140.0]), fh, 8192, s)
    coarse = shadow_map(T, cam.C * np.array([1, 1, 0]) + fwd * 9000 + np.array([0, 0, 130.0]), 11000.0, 8192, s)
    print(f"  shadow pass {time.time() - t0:.1f}s", flush=True)
    keys = ["x0", "x1", "y0", "yc", "zg", "n", "wh", "hv", "gal", "R", "zc", "bw", "era"]
    BP = {k_: np.array([b[k_] for b in BPAR], np.float64) for k_ in keys}
    BP["gal"] = BP["gal"].astype(bool)
    BP["pid"] = np.arange(len(BPAR), dtype=np.float64)
    BL = np.array(BLOB, np.float64) if BLOB else np.zeros((1, 6))
    img = np.zeros((H, W, 3), dtype=np.uint8)
    hz = HAZE
    for r0 in range(0, H, 192):
        r1 = min(H, r0 + 192)
        rows = np.arange(r0, r1) + 0.5
        cols = np.arange(W) + 0.5
        xn = (cols[None, :] - W / 2) / cam.fpx
        yn = (cam.cy - rows[:, None]) / cam.fpx
        dirs = cam.f[None, None, :] + cam.r[None, None, :] * xn[..., None] + cam.u[None, None, :] * yn[..., None]
        dirs = dirs.reshape(-1, 3)
        zi = zb[r0:r1].reshape(-1)
        ii = ib[r0:r1].reshape(-1)
        hit = ii >= 0
        out = np.zeros((dirs.shape[0], 3), np.float32)
        if hit.any():
            dh = dirs[hit]
            P = cam.C + dh / zi[hit, None]
            tid = ii[hit]
            kind = KIND[tid]
            par = PAR[tid]
            dist = np.linalg.norm(P - cam.C, axis=1)
            pxm = dist / (cam.fpx / ss) / np.maximum(np.einsum("ij,j->i", dh / np.linalg.norm(dh, axis=1)[:, None], cam.f), 0.2)
            pxm = dist / (cam.fpx / ss)   # metres per final pixel
            # un-curve for plan lookups (x, y are unchanged; z gets back the drop)
            Pw = P.copy()
            Pw[:, 2] += ((P[:, 0] - cam.C[0]) ** 2 + (P[:, 1] - cam.C[1]) ** 2) / (2 * R_EFF)
            base = COL[tid].copy()
            nrm = N[tid].copy()
            for kk, fn in ((Scene.K_WALLS, "ws"), (Scene.K_WALLN, "wn"), (Scene.K_GABLE, "g"), (Scene.K_ROOF, "r"),
                           (Scene.K_RAIL, "rail")):
                m = kind == kk
                if not m.any():
                    continue
                pp = par[m]
                bp = {k_: BP[k_][pp] for k_ in BP}
                if fn == "ws":
                    base[m] = shade_walls(Pw[m], bp, pxm[m], True)
                elif fn == "wn":
                    base[m] = shade_walls(Pw[m], bp, pxm[m], False)
                elif fn == "g":
                    base[m] = shade_gable(Pw[m], bp, pxm[m])
                elif fn == "r":
                    base[m] = shade_roof(Pw[m], bp, pxm[m])
                    ny = Pw[m, 1] - bp["yc"]
                    nz = Pw[m, 2] - (bp["zc"])
                    nn = np.stack([np.zeros_like(ny), ny, nz], 1)
                    nrm[m] = nn / np.maximum(np.linalg.norm(nn, axis=1, keepdims=True), 1e-6)
                elif fn == "rail":
                    # posts and gaps: a rail reads as rail, not a parapet wall, when near
                    u = Pw[m, 0] - bp["x0"]
                    hh = Pw[m, 2] - (bp["zg"] + GF + np.floor((Pw[m, 2] - bp["zg"] - GF) / FL) * FL)
                    bar = (hh > 0.92) | stripe(u, 0.9, 0.0, 0.12)
                    fr = fade(0.9, pxm[m], lo=2.0)[:, None]
                    rc = np.where(bar[:, None], RAIL[None], RAIL[None] * 0.55 + GLASS[None] * 0.15)
                    base[m] = rc * fr + RAIL[None] * 0.8 * (1 - fr)
                    if LAYERS["on"]:
                        rt = np.array([1.0] + [ERA_LOOK[e_]["rail"] for e_ in range(1, 7)])[bp["era"].astype(int)]
                        base[m] = base[m] * rt[:, None]
            mg = kind == Scene.K_GROUND
            if mg.any():
                base[mg] = shade_ground(Pw[mg], pxm[mg])
            mc = kind == Scene.K_CROWN
            if mc.any():
                bl = BL[par[mc]]
                q = (Pw[mc] - bl[:, :3]) / (bl[:, 3:] ** 2)
                nrm[mc] = q / np.maximum(np.linalg.norm(q, axis=1, keepdims=True), 1e-9)
            flip = np.einsum("ij,ij->i", nrm, cam.C - P) < 0
            flip &= kind != Scene.K_ROOF
            flip &= kind != Scene.K_CROWN
            nrm[flip] *= -1
            lam = np.clip(nrm @ s, 0, None)
            Ps = P + nrm * 0.15
            lit_f, in_f = shadow_lookup(fine, Ps, s)
            lit_c, _ = shadow_lookup(coarse, Ps, s)
            lit = np.where(in_f, lit_f, lit_c)
            amb = 0.50 + 0.10 * nrm[:, 2]
            shade = amb + 0.62 * lam * lit
            if IRR["on"]:     # softer morning light; dew-cooled grass and beds in the shade
                shade = 0.54 + 0.10 * nrm[:, 2] + 0.56 * lam * lit
                dew = (kind == Scene.K_GROUND) & (base[:, 1] > base[:, 0] * 0.95) & (lit < 0.5) & (dist < 4000)
                base[dew] = base[dew] * 0.9 + C(150, 160, 166)[None] * 0.1
                if view.get("kind") != "drone":
                    mcr = kind == Scene.K_CROWN
                    shade = np.where(mcr, 0.76 + 0.24 * lam * lit, shade)
                    if mcr.any():   # a soft leaf-cluster tone on the crowns (tonal, matte)
                        qx = Pw[mcr, 0] + 0.7 * Pw[mcr, 2]
                        qy = Pw[mcr, 1] - 0.5 * Pw[mcr, 2]
                        dap = 0.5 * vnoise(qx, qy, 0.3, 511) + 0.5 * vnoise(qx, qy, 1.1, 512)
                        amp = fade(0.3, pxm[mcr], lo=2.0, span=3.0)
                        base[mcr] = base[mcr] * (1.0 + 0.22 * amp * (dap - 0.5))[:, None]
            if view.get("kind") == "drone":
                mc2 = kind == Scene.K_CROWN       # matte street crowns: flat light, little modelling
                shade = np.where(mc2, 0.74 + 0.30 * lam * lit, shade)
            c = base * shade[:, None]
            # the lake: a sky-lit sheet, no sun shading
            wl = (kind == Scene.K_GROUND) & (np.abs(Pw[:, 2] - Z_LAKE) < 0.05)
            c = np.where(wl[:, None], LAKE[None] * 1.02, c)
            f = (1 - np.exp(-dist / view["haze"])).astype(np.float32)[:, None]
            if IRR["on"]:     # a little low mist: low ground (lake, shore, creek) a touch hazier
                mist = 1.0 + 0.5 * np.exp(-np.maximum(Pw[:, 2] - Z_LAKE, 0.0) / 14.0)
                f = (1 - np.exp(-dist * mist / view["haze"])).astype(np.float32)[:, None]
            c = c * (1 - f) + hz[None] * f
            out[hit] = c
        sk = ~hit
        if sk.any():
            el = dirs[sk, 2] / np.linalg.norm(dirs[sk], axis=1)
            k = np.clip(el / 0.30, 0, 1) ** 0.65
            out[sk] = hz[None] * (1 - k[:, None]) + SKY_TOP[None] * k[:, None]
        img[r0:r1] = np.clip(out.reshape(r1 - r0, W, 3) + 0.5, 0, 255).astype(np.uint8)
    im = Image.fromarray(img).resize((W1, H1), Image.LANCZOS)
    im.save(out_path, optimize=True)
    print(f"  wrote {out_path} ({time.time() - t0:.1f}s)", flush=True)


VIEWS = {
    # V2: the South Hill brink, eye 187.6 (76.6 m over the lake), 326 deg, 40 deg field, horizon 30 % down
    "v2_south_hill": dict(pos=(CAM_XY[0], CAM_XY[1], 187.6), az=326.0, hfov=40.0, horizon=0.30, haze=6500.0),
    # the drone length view (22 Nov 2026): see DRONE in the docstring
    "drone_length": dict(kind="drone", pos=(DRONE_XY[0], DRONE_XY[1], DRONE_Z), az=DRONE_AZ, pitch=DRONE_PITCH,
                         hfov=DRONE_HFOV, horizon=0.5, haze=8000.0, fine_shadow=(1900.0, 2100.0)),
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("views", nargs="*", default=list(VIEWS))
    ap.add_argument("--ss", type=int, default=2)
    ap.add_argument("--scale", type=float, default=1.0)
    ap.add_argument("--out", default=HERE)
    ap.add_argument("--suffix", default="")
    ap.add_argument("--v2", action="store_true", help="precise architecture with small jitter plus the life layer; "
                    "writes *_v2.png unless --suffix is given")
    ap.add_argument("--no-layers", action="store_true", help="with --v2: draw without the city layers (the "
                    "pre-layers v2 look, for comparison)")
    ap.add_argument("--drone", default="", help="override the drone camera: x,y,az,pitch,hfov (tuning only)")
    a = ap.parse_args()
    if a.drone:
        x, y, az, pt, hf = [float(t) for t in a.drone.split(",")]
        z = float(terrain(np.array([x]), np.array([y]))[0]) + DRONE_AGL
        VIEWS["drone_length"].update(pos=(x, y, z), az=az, pitch=pt, hfov=hf)
    if a.v2:
        IRR["on"] = True
        LAYERS["on"] = not a.no_layers
        if not a.suffix:
            a.suffix = "_v2"
    BLOCKS[:] = make_blocks()
    print(f"{len(BLOCKS)} blocks in the city", flush=True)
    for name in a.views:
        BPAR.clear()
        BLOB.clear()
        print(name, flush=True)
        render(VIEWS[name], os.path.join(a.out, f"haud_{name}{a.suffix}.png"), ss=a.ss, scale=a.scale)


if __name__ == "__main__":
    main()
