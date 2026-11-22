# Haudenosaunee city kit: Onondaga 2035 (LOCKED 31 Oct 2026, Haudenosaunee keeper)

Binding for every Haudenosaunee prompt that shows Onondaga's buildings, streets or skyline, from the queued waves r145,
r146 and r147 on. Supersedes the prompt words "longhouse block", "barrel-vault block/rows" used alone, "slender square
four-leg timber lookout of lashed glulam with a small cab" (docs/canon/haudenosaunee.md, rail ruling and fix register),
"one slender open-lattice timber lookout" (spec.json canon_changes), "one distant timber lookout" (r141 scenes), the TAIL
items "lattice masts, more than one lookout tower, brick, gabled or pitched roofs", the core-block clause "no building over
5 storeys, glass tower, lattice pylon or our-world skyline", and "wampum band" on gables. The ideas survive (the longhouse
form, the one tower, the bead line); the words that made the renderer draw fire towers, Quonset huts, barns and our-world
blocks do not. Source data: canon/haudenosaunee/city_plan.json. Ruling: docs/02-decisions-log.md (31 Oct 2026, Haudenosaunee
city kit). Audit: reviews/citykit_audit_haud.json.

## 1. Why Onondaga drifts (diagnosis, 31 Oct; cells read at 520-960 px)
Cells: atlas_above 2, arch35 1, arch_t2 8, atlas_tourists 6/9, atlas_people 1/3/6, display_1 7/8/9, geo_1 1/6/7/8/9,
geo_2 2/7/9, context 2/3/9, scale_rush, scale_dusk, scale_infra, anchor, digital_1 5/6/9, cities 1, economy 6,
atlas_seasons 1/3/4/8, atlas_health 2, atlas_leisure 4/9, atlas_districts 4/5, interiors 6, digital_2 2, atlas_daynight 4,
atlas_transport 1/8. Six drift forms, with the words that cause them:
1. **An open, X-braced timber fire tower in almost every outdoor frame** (four legs, cab, hipped cap; often several).
   Words: the TAIL "lattice masts, more than one lookout tower" pasted into all 262 r141-r145 prompts (it names the object
   in every frame), "one distant timber lookout" in r141 scenes, and the canon wording "slender square four-leg timber
   lookout of lashed glulam with a small cab" (four legs + cab = a forestry fire tower). "Lookout", "tower", "cab", "legs"
   and "slender" are each drawn literally.
2. **One-storey Quonset huts and domes instead of a city** (arch35 1, everyday 5, atlas_people 1/3, atlas_seasons 1/4/8,
   atlas_health 2, atlas_tourists 6/8, context 3/9, atlas_leisure 4/9). Words: "barrel-vault block", "barrel-vault rows"
   and "longhouse" with no storeys or walls named. A barrel vault alone is a hangar that starts at the ground;
   "longhouse" is the one-storey bark house of the 1600s.
3. **Barns and gambrels** (display_1 7/8, atlas_people 4): the vault drawn two to three storeys high on low walls.
   Cause: no proportion between wall and roof; "rounded barrel roofs" read as the whole building.
4. **Our-world blocks over the cap** (scale_rush, digital_1 6/9, cities 1, atlas_transport 8): 7-10 storey glazed and
   flat-roofed blocks at the vanishing point. Cause: backgrounds not described; the core's own "glass tower ... our-world
   skyline" negation names them.
5. **Wide bead friezes, floral murals and tree reliefs on facades** (nearly every exterior): the world_block line
   "gable ends carrying a purple-and-white wampum band" and scene words "Two Row bands", "Hiawatha-belt band", "beadwork".
6. **Imports that are not buildings but sit in the same frames:** heritage Pullman carriages and clerestory streetcars
   ("elm panelling", "reading lamps", "corridor carriage" with no form named), Western wall fireplaces ("hearth" with no
   position named; "sealed flame behind a low glass guard" reads as a gas fireplace), default sunset (the old
   "no golden-hour orange grade" negation in every r144 scene), wooded islands in the lake and mountains behind the city
   (shores and horizon never described).

## 2. The four building types (exact grammar)
Storeys at 3.3 m. Roof heights (ridge) per district from city_plan.json.

**H1 Row block (the clan-house block; about 90 % of everything built).**
- Plan: one long narrow block, 15-18 m wide and 120-160 m long, its long axis east-west. One floor = one clan house
  (about 60 people), so a 4-storey block holds four clan houses.
- Walls: **3 to 5 storeys of straight vertical walls**, the ground floor in grey Onondaga limestone, the floors above in
  weathered grey-brown mass timber with rows of tall windows on every floor. A continuous timber deck gallery runs along
  the long south face on every upper floor (laundry, firewood, bikes, braided corn at harvest); the north face is plainer.
- Roof: **one low rounded barrel roof springing from the top of the walls, its rise about one storey** (a quarter of
  the block's width, 4-5 m), covered in dark elm-bark-textured shingle in visible uneven weathered courses with repair
  patches; a single line of narrow smoke-hole skylights along the ridge (the hearth flues end there); solar strips on the
  flanks only. The roof is a cap: the walls are always taller than the roof. Never a vault starting at the ground or at
  the first floor, never a roof taller than the walls.
- Ends: the gable end is a flat wall of plain weathered timber whose top follows the arch, timber-louvred under the arch;
  it is a facade, never a barn end: smooth horizontal mass-timber panels (never vertical boards), windows on every floor
  like the sides, the arch a low cap much flatter than a half circle filled with horizontal louvres, never a window in the
  arch (r153b drew dairy barns from board siding, a half-circle arch and a loft window pair; 17 Nov 2026, keeper);
  a door at each end (the longhouse doors) plus stair doors along the sides; **one thin purple-and-white bead line, a hand
  wide at human scale, along the arch**, nothing else on the wall. Each clan house keeps one small rigid clan plaque and an
  elm-bark door-board by its door.
- Colour: unpainted. Grey stone, grey-brown timber, dark brown-grey shingle. No paint on walls, roofs or gables.
- Lived variety (17 Nov 2026, keeper, r154): one grammar, never one copy. Each floor is a clan house that furnishes its own
  gallery, so blocks differ: timber honey-brown to silver-grey, lighter shingle patches, solar strips on some flanks only,
  gallery life mixed (plants, firewood, bikes, braided corn), laundry on only a few bays, thin hearth smoke from a few ridge
  skylights. Laundry on every bay plus identical sections read as a gallery-access estate or dormitory (banned; for this
  world an institutional read is a sensitivity fault).
- Variants (same grammar): hearth halls on the ground floor of a block; schools (3 storeys, taller windows); the
  House of Learning (4-storey blocks round lawn quads); hospital (5 storeys); record and tally houses (3 storeys, more
  stone); Salt Springs office and envoy blocks (5 storeys, a thin Two Row line on the gable instead of the house line);
  treaty-port blocks at Tkaronto and Onguiaahra.
- Placement: blocks stand parallel in rows like furrows, about 30 m apart: an east-west street (tram on two rails in a
  grass bed, one contact wire on slim glulam poles, an elm greenway, cycle lane, low timber lantern posts) alternates with
  a garden court (knee-high Three Sisters hills, laundry, children). Narrow north-south lanes cross every 150 m. All
  ridges in a district stand at one height; from any height the city reads as long parallel lines of rounded ridges to
  the horizon.
- **ROW FIELDS: the rows do NOT fill the city (density rule; confirmed by Laurent 22 Nov 2026).** The 30 m street and
  court grammar above holds only INSIDE a row field. Rows stand in **row fields of about 6 to 9 parallel rows** (46 m
  from one row to the next: a 16 m block plus a 30 m gap), and row fields are separated by **east-west clan-field
  strips** about 3 to 6 row-pitches wide (140-280 m): orchards, garden fields, playing fields, woodlots. Everything runs
  one direction (east-west), so from any height the far city still reads as level ridges to the haze; from above, the
  strips read as long green bands between the fields, never as a patchwork or as farmland round scattered blocks.
  Numbers: 1.6 M people on 180 km2 (8,900/km2) live in about 26,000 clan houses (about 60 people each, one per
  floor above the stone ground floor; a long block of two longhouses end to end holds two per floor); with about 8,000
  more upper floors of offices, schools and workshops (about a quarter) that is **about 9,600 blocks**, about a fifth
  of them long (240-320 m), about 1,480 km of block in all (the confirmed layout count was 9,562; the drone pass of
  22 Nov closed one over-wide South Hill strip, 9,664). Rows 46 m apart over every district would mean about 22,600 blocks and over 5 M people.
  **Each district's share of its land in row fields follows its population:** Council Fire all it can hold; Long Market
  about two thirds; Lake End, Salt Springs and South Hill about 60 %; Eastern, Western and Creek Valley Rows about half;
  West Shore Works and Outlet Rows about 40 %. Never write "rows 30 m apart to the horizon" or "block after block" for
  a whole district; write "row fields of long parallel blocks between green clan-field strips, all running one way".

**H2 The Grand Council hall (the Council fire house; one building).**
- About 110 m long, 26 m wide, 14 m to the ridge, on the council ground at about +0.2, -0.2 km (section 4).
- The one building whose roof is most of its height: **low walls of dressed grey limestone about one storey high carry
  one great rounded barrel roof of dark elm-bark shingle; both ends are rounded in plan and the roof curves down over
  them** (the old longhouse enlarged); one line of smoke-hole skylights along the ridge, the council fire's own smoke hole
  at the centre. Tall plain timber doors at the east end and the west end (the Eastern and Western Doors), one thin
  Hiawatha-belt line above each door, nothing else.
- It stands alone on mown ground edged by low stone kerbs; 3-storey Council Fire rows stand back beyond the lawn; the
  dark crowns of the pine grove rise about 0.9 km to the east. Never a station hall, never glazed, never banded.

**H3 Glulam halls (Lake End interchange, the 14 corridor stations, the Long Market vault, works sheds).**
- Lake End interchange: one long hall about 300 m by 60 m, 22 m high; **one tall rounded barrel vault on exposed curved
  glulam arches every few metres, open at both ends**; dark elm-bark shingle outside with a glazed strip along the ridge
  and solar strips on the flanks; four corridor tracks with level platforms at the centre, tram loops of lines 1 and 2 on
  both sides; a covered walk to the timber ferry piers 0.5 km north-east on the quay; one thin bead line follows the arch
  at each open end.
- Through stations: the same vault, about 150 m by 30 m, 14 m high, over four tracks, open at both ends.
- The Long Market: 3.5 km of covered street, a glulam vault with ridge skylights spanning the street between the deck
  galleries of two rows of 3-storey blocks.
- Works sheds (West Shore Works, freight yards, sugarhouses, seed houses): long glulam sheds under rounded roofs, up to
  3 storeys. Utility halls (heat plant, lock-houses, turbine halls, workshops) may have a flat or very low roof, 3
  storeys at most, always beside vault housing (r144 rule); the heat plant's flue ends at its ridge, no chimney stack
  above the roofs.

**H4 The tower (the 2030 "first timber tower"; the city's only tall structure).**
- On the Lake End quay at about -2.8, +1.7 km (section 4), 70 m high, about 1.5 times the grove pines and about four
  times the rows.
- **A closed square tower of solid mass timber about 10 m a side (about seven times as tall as it is wide), its walls
  clad in grey shingle straight from the ground to the top with a few narrow vertical window slits; at its head a
  two-storey glazed room under a small rounded roof that echoes the city's roofs.** No legs, no open frame, no bracing
  or X, no balconies, no outside stair, no antenna, beacon or flag. The warning speaker sits hidden under the roof; at
  night only the glazed room is dimly lit (dark-sky rule).
- It appears only in frames that look toward Lake End and only where the kit names it (V3, the anchor, the 2030
  opening, the tower reference panel; not V2, see below); at most 2 of 9 panels in a grid; never as boilerplate, never "in the distance" as
  a filler. Frames taken FROM it (V1, the guide's tour) do not show it.

**H5 Venues (added 1 Nov 2026, keeper; Laurent: arenas were too small and looked antique).** Full list, capacities and
positions: docs/canon/haudenosaunee.md 'Sport venues'; city_plan.json landmarks of kind "sport".
- Large through span and length, never height: **the bowl or floor is sunk into the ground** (Great Field 15 m, Lake End
  Arena 16 m, Long Ice 6 m), so no venue roof stands more than 22 m above the street and never more than a storey above
  the ridges round it.
- Halls (Lake End Arena 21,000; the Old Box 9,000; the Long Ice 8,000; South Hill Field House 5,000, ridge 18 m): one long
  rounded barrel vault on **exposed paired glulam arches spanning the whole hall** (60-110 m), dark elm-bark shingle outside
  with a glazed ridge strip and solar strips on the flanks, **glazed arched ends with timber louvres**, one thin bead line
  along each arch; long axis east-west, doors at both ends. Not the Grand Council hall: the ends are flat arched walls, not
  rounded.
- Field bowls (the Great Field 76,000; Ganondagan 38,000): a long rounded rectangle in plan (straight long sides, rounded
  east and west ends), dug so that from outside it reads as a **planted grass bank with a dark canopy rim about four
  storeys high**; every seat under one continuous canopy of dark shingle on curved glulam ribs (each rib a quarter arc, so
  the canopy is half a barrel vault folded round the bowl), the field open to the sky, a line of lamps along the canopy's
  inner edge. Tkaronto's Harbour Field: six nested barrel-vault shells that telescope east and west to open the field.
- Around every venue: rows, tram stops, a corridor station or covered walk; no car parks, roads of cars, masts, video
  walls, ads or signs.

**The ceremonial longhouse** (inside the sacred zone only): one-storey grey elm-bark longhouse with a bent-pole rounded
roof, a door at each end, smoke holes; seen from outside the grove, small among the trunks. The only one-storey bark
longhouse in 2035 Onondaga.

## 3. Height bands by district (city_plan.json; ridge height)
| District | What stands there |
|---|---|
| d1 Council Fire (60k) | H1 at 3 storeys (14 m); the Grand Council hall (H2) alone on the council ground; record and tally houses; the grove (sacred zone) east of the ground; Onondaga Creek greenway on its west side. |
| d2 Lake End (110k) | H1 at 5 storeys (20 m); the interchange (H3) and ferry piers; the tower (H4) on the quay; the lake rescue station. |
| d3 Salt Springs treaty quarter (90k) | H1 office and envoy blocks at 5 storeys (22 m), Two Row lines; the stone well-house of the salt spring; the third exchange desk. |
| d4 Long Market (140k) | The covered market street (H3) between 3-storey galleries; H1 at 4 storeys (18 m) either side. |
| d5 South Hill (120k) | House of Learning blocks round lawn quads (4 storeys, 16 m), the 5-storey hospital; the hill top at 185 m (the council ground is at 125 m, the lake at 111 m). |
| d6 Eastern Rows (330k) | H1 at 4 storeys (18 m), the largest residential district, ends at Limestone Creek and the sugar bush. |
| d7 Creek Valley Rows (220k) | H1 at 4 storeys (17 m) on both banks of the free Onondaga Creek greenway. |
| d8 Western Rows (300k) | H1 at 4 storeys (18 m) along the lake's south-west shore to Nine Mile Creek; Western Rows station (H3). |
| d9 West Shore Works (80k) | Utility halls and glulam sheds up to 3 storeys (14 m), freight yards, the heat plant; vault housing beside them. |
| d10 Outlet Rows (150k) | H1 at 4 storeys (16 m), the newest rows, lake parks between them, the Seneca River barge quay. |
City rules: nothing but the tower and the grove pines rises above the ridges; no block over 5 storeys anywhere; the band
ends abruptly at cooperative fields, orchards and sugar bush (no sprawl, no single houses); the lake shore is a public
park strip with timber piers, rows behind it on every side; Onondaga Lake has open water from shore to shore and no
islands; the horizon is low: gentle wooded hills to the south, flat lowland to the north, never mountains or snow peaks.

## 4. Landmarks (km from the council fire at 43.05 N, 76.15 W; x east, y north)
| # | Landmark | Position | Form |
|---|---|---|---|
| L1 | White-pine grove and ceremonial longhouse (the ONE sacred zone, 40 ha) | +1.0, -0.7 | Old eastern white pines 45-50 m, twice to three times the rows, long level branch tiers; a dark unlit mass at night; the one-storey bark longhouse in its clearing. Never entered by visitors. |
| L2 | Council ground | +0.1, -0.7 | Mown open ground edged by low stone kerbs; visitors keep to the kerb. |
| L3 | Grand Council hall (H2) | +0.2, -0.2 | Section 2. Outside the grove. |
| L4 | Record house, tally house | -0.3, +0.3 / -0.3, +0.7 | H1 variants, 3 storeys, more stone. |
| L5 | Onondaga Creek greenway | from the south through d7 and d1 to the lake mouth at about -1.9, +1.7 | 300 m park, free-running creek, footbridges, lacrosse fields at -1.6, -3.8. |
| L6 | Lake End interchange (H3) | -2.4, +1.3 | Section 2. |
| L7 | Lake End ferry piers | -2.3, +1.9 | Long timber piers; catamaran ferries to the north shore and the outlet. |
| L8 | The tower (H4) | -2.8, +1.7 | Section 2. On the quay. |
| L9 | Onondaga Lake | from Lake End north-west to the outlet at about -7.4, +6.6 | 7.6 x 1.6 km, no islands, the whole shore public. |
| L10 | Salt Springs quarter, envoy houses, third exchange desk | -3.8, +5.3 / -2.6, +4.6 / -1.4, +3.5 | 5-storey H1 office and envoy blocks on the east shore; the old salt-spring well-house. |
| L11 | Long Market | from +0.5 to +4.0, +0.6 | The covered market street (H3). |
| L12 | South Hill: House of Learning, hospital, hill top | +1.6, -2.3 / +2.6, -2.0 / +2.2, -3.4 | 4-storey blocks round lawn quads; hill top 185 m. |
| L13 | Corridor line | west-east through the whole band, Lake End and Council Fire stations near the lake end | Pale concrete viaducts or grade track, one contact wire per track; 14 glulam stations. |
| L14 | West Shore Works and heat plant | -9.2, +3.6 / -10.2, +2.6 | Glulam sheds, 3-storey utility hall. |
| L15 | Edges | Nine Mile Creek valley (about -14) to Limestone Creek (about +17.4) | The rows stop at fields and sugar bush. |
| L16 | Sport venues (H5) | Great Field -5.7, -0.35; Lake End Arena -3.0, +0.5; Old Box +1.9, 0.0; Long Ice +6.2, +2.4; Field House +1.0, -1.6; Snow Snake Course +14.6 to +16.2, +3.1; Greenway Fields -1.6, -3.8 | H5 above; Greenway Fields are school and club pitches with timber stands. |

## 5. The skyline from three fixed viewpoints
Every skyline frame of Onondaga is one of these or lies between two of them; elements keep their order. Dusk and night
skylines look east or north, so no sun disc enters.

**V1 From the tower's glazed room on the Lake End quay (65 m up), looking east-south-east (about 115 deg).**
The tower itself is not in frame. Right below and right of centre (0.6 km), the long rounded glulam vault of the
interchange with tram loops and the corridor tracks running east; just left, the mouth of Onondaga Creek and its greenway
curving away right toward the South Hill. Beyond, across the whole width, thousands of long blocks in parallel east-west
rows, ridges level: 5 storeys near Lake End, 3 storeys in Council Fire. In the middle distance at the centre (3.5 km)
the long low Grand Council hall on its open lawn, and directly behind it (4.4 km) the dark crowns of the pine grove, the
only thing rising above the roofs. Left of centre the Long Market vault running east (6 km); far left the Eastern Rows
along the corridor to the horizon (15 km). Right: the South Hill rising to 185 m with its campus blocks (6-7 km). Horizon:
low wooded hills. The lake is behind the camera. This is the dusk and night view.

**V2 From the South Hill top (185 m), looking north-west (about 320 deg); the day panorama.**
Foreground: the House of Learning's 4-storey blocks round lawn quads (1.3 km). Right of centre and nearer (3 km) the dark
crowns of the grove rising above 3-storey rows, the Grand Council hall's long low roof on its lawn just left of it
(3.8 km). Centre (7 km), seen over the roofs: the lake as a wide flat band of bright water low in the haze, about a fifth of the
frame wide and far wider than it is tall, stretching away north-west to the outlet (14 km), 5-storey Salt Springs blocks on its right shore (8 km), the rows along its left shore. Left: the Western
Rows running west along the corridor into haze (10 km). Horizon: flat lowland beyond the lake, low wooded hills left.
Morning light from behind the camera.
*V2 try 3 geometry (17 Nov 2026, keeper, r153b):* from 75 m up the city cannot fill "the lower two thirds" with its
nearest roofs at 1.3 km; it fills a thin band. Write the true frame: under the rock the wooded hill crown falls away, the
South Hill rows begin about 0.6 km out (the nearest whole block about a fifth of the frame wide), long lens. Turn the
camera to about 330 deg (north-north-west): the east-west rows then run nearly across the frame with their galleried
south faces to the camera and the gable ends as narrow slanted slivers (at 320 deg the gables faced the camera and read
as barns); the grove is just right of centre, the hall just left of it, the lake left of centre; sun behind the right
shoulder. The House of Learning quads are not named (their courtyards drew cross blocks).
*V2 try 4 (17 Nov 2026, keeper, r153c):* "4-storey blocks" drew 2 storeys (stone ground plus one timber floor) with no
galleries, and the rows read as barracks. State storeys as stacked window rows plus one gallery rail per timber floor, and
give far landmarks a frame share too (the hall no wider than one near gable end, the grove about a tenth of the frame).
*V2 try 5 (17 Nov 2026, keeper, r154):* try 4 drew 4 storeys and true depth but an estate (see H1 lived variety); the
grove grew to 6-7x the rows because it was sized by width ('as wide as the nearest block'). Size the grove by height only
("a small clump ... only two to three times as tall as the blocks beside them"); every block at the frame edges lies the
same way; trams only on the east-west streets, never on the north-south lanes (a north-south tram street laid huts across it).
*V2 try 6 (17 Nov 2026, keeper, r154b):* try 5 read as a lived city, but a tram avenue ran toward the camera with its block (the north-south lane direction: no block fronts, no trams), so write every block, the nearest too, 'nearly straight across the frame' and 'no street runs toward the camera'. 'Oval' still drew one flat hall end: write 'shaped like a capsule', the roof curving down over the east end as over the west. 'Dark clump ... blue-green needles in level tiers' drew spruce: name white pines by bare grey trunks and open ragged flat-topped crowns with sky between the branch arms, never by colour. Water by positive wording only ('a single sheet of open water from shore to shore'). Low smoke-hole hoods on the ridge (the bark smoke-hole cover in timber, under about a metre) are allowed; chimney stacks stay banned.
*V2 try 7 (17 Nov 2026, keeper, r154c):* the hood allowance above is withdrawn for distant views: 'low smoke-hole hoods on the ridge, thin smoke from a few' drew 3 m louvred cupolas with smoke and pitched the roofs under them (a 19th-century estate). In any view where a block is under a fifth of the frame, draw smooth unbroken barrel ridges, no hoods, no smoke; write 'roofs are low rounded barrels like halved logs, no chimneys, no cupolas'. Hoods belong to close street views only. Blocks may lie up to about 20 deg off square to the frame (the view is 330 deg) so their curved caps show; dead-across rows flatten the barrels.
*V2 at true scale (17 Nov 2026, keeper, r153):* from 74 m above the water the lake runs straight away from the camera,
so it is a flat band near the horizon, partly hidden by the Lake End roofs; never a "narrow strip" or "a tenth of the frame"
(drawn as a 200 m river with a bridge). The tower (70 m at 7 km, about 1/60 of the frame height) and the interchange
(a 4 px sliver) are too small to read and are left unnamed; named, they were drawn ten times too big (a stone lighthouse
on a pier). Name only what is at least about 1/30 of the frame at its true distance.

**V3 From a ferry in mid-lake, 2 km off Lake End, looking south-east (about 140 deg); the arrival view.**
Centre (2.1 km): the tower on the quay, with the interchange vault just behind and right of it; left of centre the long
timber piers with ferries (2.3 km) and the creek mouth; across the whole shore, a park strip and behind it 5-storey
blocks with level ridges, rising gently toward the South Hill on the horizon (9 km, centre); left of centre and far
(5.5-6.4 km) the dark crowns of the grove above the roofs; far left the edge of the Long Market rows; right, the Western
Rows along the south-west shore. Open water everywhere in the foreground. Overcast, or afternoon light from the right.

**V4 Drone length view (22 Nov 2026, keeper; confirmed viewpoint request by Laurent 22 Nov): 300 m over the South
Hill rows at about +2.6, -2.05 km, looking west-north-west (293 deg), 11 deg down, 52 deg horizontal field (about a
35 mm lens), level horizon about 17 % down the frame; the Visual edition opener candidate.** It looks ALONG the
one-direction rows, so the length shows: the nearest row field fills the lower left and the bottom, its rows (about
0.6-1 km out) showing the stone ground floor, three timber window rows and three gallery rails; the rows run away to a
vanishing point left of centre and on to the haze, row fields and green clan-field strips alternating to the horizon.
Right of centre at about 2.1 km the white-pine grove: a dark closed mass of under-canopy with old pines standing out of
it in uneven groups; just beyond it and above it in the frame the Grand Council hall alone on the mown council ground
(about 3 km, a long low capsule roof, about a fortieth of the frame wide); top right the lake band (4.6-12 km) with rows
on both shores and no island; the corridor greenway crossing the frame in the middle distance. The tower is NOT in
frame and is never named; no ridge hoods, smoke or chimneys at this distance (V2 try 7 rule). Sun from about 125 deg
behind the camera's left shoulder. Sensitivity: the drone keeps off the grove and the council ground (at least about
1.7 km from the grove's edge here), never flies over them and never looks down into the clearing; the grove's own
crowns close the clearing off from this height (a camera nearer than about 1.4 km from the grove centre at 300 m would
see into it: not allowed). Layout: work/haud_aerial_ref/haud_drone_length.png.

**Street level (S): an east-west tram street.** Blocks run lengthwise along the street, their long walls and galleries
facing it; the street recedes to a vanishing point of the same blocks and ridges; trees of the greenway, the tram on its
rails, lantern posts. From a cross lane the rounded gable ends repeat in a rhythm, one bead line each.

## 6. BAN list (skyline and buildings)
Open, X-braced, four-legged or lattice towers of any material; more than one tower; any building over 5 storeys; glass
towers, glass boxes, glass domes or bubbles; flat-roofed slab blocks (utility halls excepted); pitched, gabled, hipped,
gambrel, mansard, pyramid or domed roofs; barns and A-frames; vaults that start at the ground or roofs taller than the
walls on housing; one-storey huts, domes or bark houses in 2035 frames (except the ceremonial longhouse); brick; paint
on roofs, walls or gables (green, oxblood, red, blue); wide bead friezes, floral murals, tree reliefs, banners, pennants
or flags on buildings; church, clock, minaret or spire shapes; chimney stacks above the roofs; steel trestles and lattice
pylons; heritage clerestory streetcars, Pullman or brass-fitted carriages; Western wall fireplaces, chimney breasts and
woodstoves; wooded islands in the lake; mountains or snow peaks behind the city; our-world Syracuse (red-brick
downtown, highways, parking, stadium dome); small antique-looking sport grounds (open bleachers, bark-roofed stands, gym halls) for
league games, and floodlight masts, video walls or ad boards at any venue (H5); default sunset or golden-hour grade.

## 7. Prompt wording (paste, do not paraphrase)
- **Core block buildings line** (canon/haudenosaunee/core_block.txt): "Buildings: long parallel blocks of 3 to 5 storeys,
  straight timber walls on a grey stone ground floor, rows of windows and deck galleries, each capped by one low rounded
  barrel roof of dark elm-bark shingle with ridge skylights; all ridges level; one thin bead line on each arched gable
  end."
- **Rows sentence** (any frame where blocks are prominent, about 280 chars): "4-storey blocks with straight timber walls
  over a grey stone ground floor, rows of windows and deck galleries, each capped by a low rounded barrel roof of dark
  elm-bark shingle with ridge skylights, every ridge at one height to the horizon".
- **Short form** in passing: "4-storey rows under low rounded roofs" (or 3/5 by district). Never "barrel-vault blocks"
  or "barrel-vault rows" without storeys, never "longhouse block", "hut", "village", "pavilion".
- **Tower** (only where section 2 allows): "one tall closed square timber tower clad in grey shingle from the ground to
  the top, a glazed room under a small rounded roof at its head". Never "lookout", "cab", "legs", "slender", "lashed",
  "observation tower".
- **Grand Council hall**: "one long low building whose single great rounded roof of dark elm-bark shingle rises from low
  grey stone walls, both ends rounded with the roof curving down over them, ridge skylights, tall timber doors at each
  end".
- **Interchange and stations**: "one long tall rounded vault on exposed curved glulam arches, open at both ends, dark
  shingle outside with a glazed ridge strip".
- **Gable end** (when gables are near enough to read): "a flat end wall of smooth horizontal timber panels with windows on
  every floor, under a low arch much flatter than a half circle, filled with horizontal louvres". Never "board", "plank",
  "loft", "round-roof"; prefer a camera that shows the galleried long sides.
- **Bead ornament on buildings**: "one thin purple-and-white bead line" (Two Row line, Hiawatha-belt line); never "band",
  "frieze", "beadwork" or "wampum band" for anything on a building.
- **Hearth**: "a low square stone hearth set in the floor on the room's centre line, a small flame under a slim steel
  hood whose flue rises straight to the ridge skylight". Never a hearth "in the wall", never "glass guard".
- **Carriages and trams**: "a modern low-floor tram with flush forest-green sides and wide dark windows" (wide views add
  "under one thin contact wire on slim poles"; the TAIL ban alone drew clerestory streetcars, r153); corridor carriage interior:
  "an open modern carriage: pale elm-veneer walls, wide windows, grey felt seats in pairs, a flat lit ceiling strip,
  aluminium grab poles". Never "panelling", "reading lamps", "heritage", "vintage".
- **Venue hall** (H5): "one long low rounded vault on exposed paired glulam arches spanning the whole hall, its floor sunk
  well below the street so the roof stays at the height of the rows around it, glazed arched ends with timber louvres, dark
  shingle outside with a glazed ridge strip; inside, steep continuous stands round a bright floor".
- **Field bowl** (H5): "a vast sunken bowl with straight long sides and rounded east and west ends, dug into the ground so
  its rim stands only about four storeys above a planted grass bank, every seat under one continuous canopy of dark shingle
  on curved glulam ribs, the grass field open to the sky, a thin line of lamps along the canopy's inner edge". Never
  "stadium", "dome", "oval roof", "floodlight", "scoreboard", "jumbotron"; score = "a row of light-beads".
- **Lake**: "one unbroken sheet of open grey water, the far shore 1.6 km away lined with the same rows behind a park".
  Far view along the lake (V2): "a wide flat band of bright open water lying low in the haze, far wider than it is tall,
  unbroken from shore to shore".
- **Edge and horizon**: "the rows end abruptly at cooperative fields; low wooded hills on the horizon".
- **Light**: name the weather positively (flat overcast, rain, snow squall, lake mist, harsh noon, blue dusk under low
  cloud); dusk and night skylines look east or north.
- **Words banned from Haudenosaunee 2035 building text**: lookout, tower (except the tower sentence and the 2030 panel),
  cab, legs, slender, lattice, mast, pylon, longhouse (except the ceremonial longhouse, period panels and a model),
  hut, village, pavilion, dome, frieze, band (on buildings), heritage, vintage, golden, sunset, fireplace, panelling,
  skyline. Bans go once in the TAIL (work/fixjobs_tool.py), never as "no towers" in a scene.

## 8. Reference sheet
`city_kit` (9 panels, r147, new image, section Architecture, title "City kit"; work/new_grids_haud.json): H1 row block
whole, H1 ground floor and tram street, H1 roofs and gable line from roof height, H2 Grand Council hall on the council
ground with the grove, H3 Lake End interchange, H4 the tower, V1 east from the tower at dusk, V2 north-west from the South
Hill, V3 Lake End from the ferry. Once rendered and approved, attach it as an extra reference image to every Onondaga
skyline prompt.

## 9. Rulings from the V2 reference layout (22 Nov 2026, Haudenosaunee keeper)
Found while building the code-drawn layout for arch_t2_p9 (work/haud_aerial_ref/build_layout.py, whose docstring holds
the full dimension table). Binding for pictures; city_plan.json numbers are unchanged.
- **Storeys and ridges.** Stone ground floor 3.6 m, each timber floor 3.3 m; walls 10.2 / 13.5 / 16.8 m for 3 / 4 / 5
  storeys; roof rise 4.0 m over the 16 m width; ridges 14.2 / 17.5 / 20.8 m. Every 4-storey row ridges at about 17.5 m:
  city_plan's 16-17 m for South Hill, Creek Valley and Outlet Rows are rounded map values (a 4-storey wall with a 4 m
  rise cannot ridge at 16 m). Window rows: one per storey (4 storeys = four rows); gallery rails: one per timber floor
  (4 storeys = three rails over the stone floor).
- **Row fields (density)** — now the binding H1 rule above (confirmed by Laurent 22 Nov 2026). 1.6 M in 26,000 clan
  houses at 8,900/km2 on 180 km2 cannot fill every district with rows
  46 m apart (that grammar gives about 22,600 blocks, over 5 M people). Rows therefore stand in ROW FIELDS of about six
  to nine parallel rows, separated by east-west CLAN-FIELD strips (orchards, garden fields, playing fields, woodlots) of
  three to six row-pitches; everything runs one direction, so from any height the far city still reads as level
  ridges to the haze (the strips hide behind the rows in front). Share of rows by district: Council Fire all it can
  hold; Long Market about two thirds; Lake End, Salt Springs, South Hill about 60 %; the Eastern, Western and Creek
  Valley Rows about half; West Shore Works and Outlet Rows about 40 %. About a third of blocks are long blocks (two
  longhouses end to end, 240-320 m; 11 Nov ruling). Street-level grammar (section 2) is unchanged.
- **Grove pines 36-45 m** (was 45-50): about three times the 14.2 m Council Fire ridges and 2-2.6 times the 17.5 m
  rows. The 40 ha grove seen from the South Hill at 3 km is about a third of a 40-degree frame wide; that is its true
  size. Keep sizing it by height in words ("two to three times as tall as the blocks beside them"), never by width.
- **South Hill escarpment.** The hill top (185 m) is the brink of a north-facing Onondaga-limestone escarpment: a bare
  rock shelf, then about 57 m of fall over about 320 m, steepest at the top, to the lowland at about 128 m. The South
  Hill rows begin at its foot, about 0.33 km from the brink (V2 notes above said 0.6 km). The upper slope is wooded
  (maples, oaks).
- **V2 camera.** On the rock 3 m behind the brink, eye 187.6 m (about 76 m over the lake), looking 326 degrees,
  level, horizontal field 40 degrees (about a 50 mm lens; "long lens" above means "not wide"), horizon 30 % down the
  frame; sun from about 125 degrees, 26 degrees up. True geometry from there: the first rows at the escarpment foot
  show all four window rows and three rails; each row behind shows its roof and a sliver of its top floor; the hall is
  a long low rounded roof on its lawn at the centre, just left of the grove; the lake is a thin bright band low on the
  left. A clan-field strip lies south of the council ground so the hall clears the rows.
- **Corridor inside the city:** on grade (L13's "viaducts or grade track"), four tracks in a 24 m ballast bed beside
  the 60 m corridor greenway, glulam station vaults over the tracks.

## 10. City layers (22 Nov 2026, Haudenosaunee keeper; Laurent: "irregularity comes from eras, not noise")
Onondaga is a designed linear city, so its regularity is authentic and stays: every layer keeps one direction (long
axes east-west), the barrel roof with flat louvred gable ends, unpainted stone and timber, the 3-5 storey cap and the
row-field density rule (H1; confirmed by Laurent 22 Nov 2026). What varies is the ERA of each row field. The council
fire is centuries older (canon pins no date for the Great Law); the fixed city round it has grown for about 340 years.
Each row field (or a 0.6-1.2 km stretch of one) was built in one era. An era shows in block length and width, lot pattern, stone storeys, timber tone, window grid, roof tone, repair patches,
solar strips and street trees. It never shows in paint, roof shape, ornament or a second colour. Variation goes between
blocks: each block is kept up and lived in (H1 lived variety); old never means derelict. Sensitivity first: the council
ground, the Grand Council hall and the grove are never layered, dated or looked into.

**The layers** (km from the council fire, x east, y north; drawn in work/haud_aerial_ref/build_layout.py, ERA_ZONES):

| Layer | Era | Where | Plan and streets | Height | Materials and palette | Wear |
|---|---|---|---|---|---|---|
| Fire Town (heritage) | 1690s-1820s: the council fire's town stops moving and plank-on-stone clan houses replace bark ones [INVENTED on the attested practice of moving towns] | ONLY two pockets. (1) Council Fire, north-west of the council ground, between the creek greenway and the Long Market's west end (-0.5 to +0.5, +0.1 to +1.0), round the record and tally houses. (2) The creek terrace on Onondaga Creek's west bank in Creek Valley (-1.35 to -0.6, -2.4 to -1.85) | short blocks 68-106 m set anywhere in their 150 m lots, 13.8-14.4 m wide, setbacks varying by up to 1.5 m; the 46 m row pitch and one direction kept; no trams: each street gap is an old flagstone lane between grass verges; the Old Trail lane crosses the pocket | 3 storeys, one below the district in 4-5 storey districts, never below 3 | thickest coursed limestone ground floor, darker at the foot; timber re-clad board by board for three centuries, the darkest silver-grey; small windows set wide apart | darkest shingle, the most repair patches (some mossy-dark), no solar strips; wide old court trees (butternut, apple, elm) kept under the eaves |
| Canal rows | 1828-1890s: the Oswego-Seneca canal (1828), the first corridor rail (1830s), salt and limestone trade [dates ATTESTED, use INVENTED] | Council Fire outside Fire Town; Lake End's canal town round Council Fire station (-2.0 to +0.3, -0.3 to +1.5); the salt rows round the Salt Springs well-house (-4.3 to -3.3, +4.8 to +5.8); the Long Market's own rows (+1.5 to +2.6, +0.2 to +1.0; 1850s galleries); the Quarry Rows at the South Hill escarpment foot (+1.44 to +1.93, -3.2 to -2.84), where the stone of every ground floor was cut | blocks 110-126 m, 15 m wide, lanes 24-38 m; few long blocks | the district's height (3 in Council Fire; 4 at the Quarry Rows and the Long Market; 5 at Lake End and Salt Springs) | TWO storeys of coursed limestone (ground and first floor) under timber; tall narrow windows; a gallery on every upper floor, the first-floor deck on the stone | dark patched shingle, a few solar strips; stone dark at the foot |
| Tram rows | 1900s-1950s: electric trams; the row-field plan with clan-field strips was first laid out in this era | Creek Valley north of -3 km, the inner Eastern Rows to +8.5, the inner Western Rows to the Great Field (dug 1931, -5.7), most of South Hill and the House of Learning's first quads, the Long Market behind its own rows | the canon grammar (H1): 16 m blocks 116-138 m long, tram street and garden court alternating, lanes 12-34 m, about a quarter long blocks | the district's height (4) | one limestone storey; heavy old-growth timber weathered silver-grey; tall windows every 2.6 m | mid-dark shingle with patches; solar strips (2010s retrofits) on about a quarter of roofs; mature street elms |
| Concrete-age rows | 1955-1985 (the 1960s board-marked concrete long hall of the architecture timeline) | the middle Eastern Rows (+8.5 to +12), the middle Western Rows (-6 to -9.5), Creek Valley south of -3 km, West Shore Works; a few stretches inside the Tram belts | most blocks long (two longhouses end to end, 240-320 m): the long block begins here | the district's height | a pale board-marked concrete ground floor in place of limestone; sawn grey-brown timber above; wider, lower windows and wide shopfronts; the roof is still a shingled barrel (its shell is concrete) | even mid shingle; solar on about a third; concrete streaked under the decks |
| Glulam rows | 1986-2015 | Lake End's 5-storey quay rows round the interchange; the Salt Springs office and envoy blocks; the South Hill hospital side (east of +2.2); the outer Eastern (+12 to +14.5) and Western (-9.5 to -12) Rows; the Long Market vault over its 1850s street | 16.5 m wide, about a third long blocks | the district's height | crisp limestone ground floor, light grey-brown cross-laminated timber, larger windows | lighter shingle, solar on most roofs; well-grown street trees |
| New rows | 2016-2035 | the Outlet Rows (section 3: "the newest rows"); the Eastern Rows' end to Limestone Creek (beyond +14.5) and the Western Rows' end to Nine Mile Creek (beyond -12); the South Hill field built on a former clan field (-1.77 to -1.53); vault housing at West Shore Works; and REBUILT blocks: about one in eleven in the Tram and Concrete-age fields, fewer in the Canal rows (one in seventeen), the Glulam rows (one in twenty) and Fire Town (one in twenty-five) | 17 m wide, nearly half long blocks; a rebuilt block keeps its field's storeys and lot | the district's height | fresh honey-brown timber, crisp pale limestone, the tallest windows | new shingle a shade warmer and lighter (it darkens in about fifteen years), no patches, a solar strip along the whole south flank; young street trees |

**Kept and re-used** (old among new):
- **The Old Station**: the 1870s timber railway hall of the architecture timeline (part 1, panel 8), kept beside Council Fire
  station at about -0.52, +1.34: about 120 x 24 m, limestone walls 5 m high under a shingled timber vault 12.5 m to the ridge,
  open louvred ends. Now a covered produce and bicycle hall; the corridor runs through the newer station vault beside it.
- **The Long Market**: 1850s galleries on the line of the Old Trail, roofed with the glulam vault in the 1990s (H3).
- **The Old Trail lane** [ADAPTED; the attested Great Trail ran east-west through Onondaga country]: the trail of the
  moving-town centuries, kept as a 7 m flagstone lane under old trees through Fire Town, from the creek ford (about
  -0.47, +0.15) to the Long Market's west end (+0.48, +0.56). It is the one line in the city that does not run with the rows
  (it crosses them at up to about 30 degrees), and the blocks it crosses are cut by it. It is a public street, not a sacred way.
- **The record house and the tally house** (L4) are Fire Town houses: 3 storeys, more stone.
- **Venues of their eras** (already canon): Greenway Fields (1890s), the Great Field (dug 1931, rebuilt 2024-27), the Old
  Box (1954), the Lake End Arena (2021), the Long Ice (2031).
- **Old town sites** of the moving-town centuries (before the 1690s) are never built on. They lie inside woodlots and
  orchards of the clan-field strips, which is why a few strips are wider or uneven. Pictures show only the trees: no
  marker, mound, rebuilt palisade, dig or label, and no frame names them (burials may lie there).
- **No colonial building survives or is rebuilt.** The 1656-58 mission at the salt springs is a site only: the stone
  well-house of the salt spring is the one structure shown there. No church, chapel, fort or blockhouse.

**Rules for every layered frame.**
- A row field (or a 0.6-1.2 km stretch of one) is one era. Ridges are level within a field. This refines H1 "all ridges in a
  district stand at one height": each district is level except its Fire Town pockets, which stand one storey lower. Far
  views still read as level ridges, because a pocket hides behind the rows in front of it.
- Heritage pockets are ENCLOSED: Fire Town is ringed by later rows, the council lawn or the creek greenway. It never lies at
  the city's edge and is never a village between fields. It never holds a one-storey or bark house: the ceremonial longhouse in the grove stays the only one-storey bark longhouse, and the "kept
  old longhouse" of any scene is a 3-storey Fire Town clan house.
- Rebuilt blocks are scattered (about one in eleven in the Tram and Concrete-age fields, fewer in older ones); they keep
  the field's height and lot. A whole field is never cleared.
- Old is lived in: Fire Town and the Canal rows have the same gallery life, laundry rule and clean windows as new rows.
- The concrete age is only a ground-floor material under the same timber and barrel roof, never a concrete slab block.
  Nothing from our world's post-divergence history appears: no church, terrace house, red brick, brownstone, mill chimney or
  steel tower.
- In words, name at most two layers per frame; the layout drawing carries the rest. Words: Tram rows "older rows of
  silver-grey timber with dark, patched roofs"; Fire Town "a pocket of the oldest three-storey rows, shorter and darker,
  set unevenly along flagstone lanes under wide old trees, ringed by later rows"; Canal rows "older rows with two storeys of
  dark weathered limestone under the timber floors"; Concrete-age rows "long rows on a pale concrete ground floor"; Glulam
  rows "lighter grey-brown rows with solar strips on most roofs"; New rows "a newer row field of honey-brown timber and
  crisp pale stone, rows of solar panels along every roof" (never "solar strip" or "sheet": docs/08, a dark sheet
  reads as a pool from the air); a rebuilt block "one new honey-brown block rebuilt among them".

**Layers in the two reference layouts** (work/haud_aerial_ref, the `_v2` files; README "City layers"):
- V2 (South Hill): the nearest row at the escarpment foot shows three eras side by side. On the left are the Quarry Rows
  (Canal), with two storeys of stone. At the centre are the Tram rows, silver-grey: the hero block. On the right edge is one
  rebuilt New block, honey-brown, solar panels along its whole south flank. Beyond them the South Hill Tram rows run on, with the New field on
  the former clan field at about 1.6 km. Fire Town lies far off, beyond the hall. Name two layers: the Quarry Rows and the
  rebuilt block.
- V4 (drone): the nearest row field is Tram rows. Across the middle right lies the New field (honey timber, rows of solar
  panels on every roof). Beyond the council lawn, above the grove, lies the Fire Town pocket: short, dark blocks among wide old
  trees. The Old Station is far off and small. Name two layers: the New field and Fire Town.
