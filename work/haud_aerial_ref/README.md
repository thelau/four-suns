# Longhouse Confederacy code-drawn references: Onondaga from the South Hill, and the drone length view (22 Nov 2026)

Two layouts from one script and one city plan. `python build_layout.py [v2_south_hill] [drone_length] [--v2]
[--ss 2] [--scale 1]` (numpy and Pillow only). The drone view is described in its own section at the end.

## Which file to prefer (22 Nov 2026, the v2 pass)
**Attach the `_v2` files** (`haud_v2_south_hill_v2.png`, `haud_drone_length_v2.png`), made by
`python build_layout.py v2_south_hill drone_length --v2` (about 3 min for both). Since the layers pass (22 Nov 2026,
section "City layers" below) the `_v2` files also carry the city's eras; `--v2 --no-layers` rebuilds the earlier v2 look.
The originals stay in the folder, untouched, for comparison and as the record of the confirmed geometry.

Why: a render model copies a reference for its look as well as its layout (r154, r156). The originals are exact but
sterile: empty streets, camouflage courts, a perfect dot grid of orchard trees, and a wall of round balls along the
foot of the South Hill view. That invites a model-railway or housing-estate read. Laurent's ruling for the pass:
modern architecture is precise, and that is fine; what makes a picture real is the small artefacts in and around the
streets, the weather, the wear and the people. So `_v2` keeps the architecture precise and adds a sparse life layer.

**Unchanged (every canon rule and the dimension table):** one-direction rows; storeys read by window rows and gallery
rails (four window rows and three rails on the first rows); low barrel roofs with flat louvred gable ends, ridges level
in a district; row fields of 6-9 rows between clan-field strips, with the same block count and density; the grove, the
hall and the lake where they were; no tower, no hoods, no smoke, no cross block; no text, flags or ceremony.

**Small jitter on the architecture (never wobbly):**
- block width 16 m, plus or minus 3 %;
- each block set 0.6 m north or south of its row line at most;
- each floor (one clan house) has its own timber tone, plus or minus 3 %;
- about 15 % of windows are warm-toned (curtains);
- gable ends keep three windows a floor and the centre door, and gain a plain elm-bark door-board with the small clan
  plaque above it beside the door; some ends show a wide shop window or a stair door on the ground floor;
- roofs carry slow weathering, a lighter sun-side flank, and a second solar strip on some;
- the ground has a slow tonal drift (wear, damp, mowing).

**Weather, as tone only:** softer October morning light, a little low mist over the lake and low ground, dew-cooled
grass in the shade.

**Trees:**
- South Hill escarpment: the crowns now start 95 m out instead of 55 m, are smaller, matte and muted, built of many
  small lumps, with a few bare trees; still under the sight line to the first rows.
- The South Hill grove is a broken dark under-canopy, with the old pines in loose groups and some heads ragged or
  broken.
- Drone woodlots: crowns of varied size, about one in seven an evergreen, and gaps in the canopy.
- Street elms: uneven spacing, a gap here and there, some young trees.

**Ground:**
- Courts: each garden court has its own state (stalks, soil, squash, cover crop, straw) in east-west beds of uneven
  length, instead of a camouflage patchwork.
- Lane crossings in the courts: a paved path with grass on either side.
- Orchards: trees in rows, jittered and gapped.
- Playing fields: 110 x 60 m pitches with worn goal creases, in rough grass.

### The life layer (name these marks in the prompt; all plain matte shapes)
| Mark in the layout | What it is (words for the scene) |
|---|---|
| 30 m three-section cars on the rails, forest green, rust-and-cream or indigo-and-cream (one livery per line), a raised pantograph | "modern low-floor trams in their cooperative liveries on two rails in a grass bed, under one thin contact wire" (city kit wording; the wire is below resolution) |
| thin brown posts every 40 m on the south edge of each tram bed, a short arm over the tracks | "slim glulam contact-wire poles" |
| short pale platforms either side of the bed, staggered, with a small dark roof and a timber back panel, a few figures behind the edge | "tram stops: pale level platforms with a glulam shelter, a few people waiting" |
| dark bars with a rider on the cycle lane; a few with a coloured box in front | "cyclists and cargo trikes on the cycle lane" |
| single figures and pairs on the paths | "people walking" |
| rows of thin dark bars at the gallery fronts | "bicycles parked at the gallery fronts" |
| small light and coloured cloths between rail and deck on 1-3 bays of one floor, on about one block in seven (one on the first South Hill row) | "laundry on only a few bays" (never more: r153b, r154) |
| dark brown stacks against the wall, green planter boxes on the rails, small gold hangings | "gallery life: firewood, plants, braided corn" |
| worn bare patches in some courts, children nearby, a log swing frame | "children playing in a garden court" |
| gold racks near the gallery fronts; low orange heaps | "corn drying gold on racks; squash heaps" |
| a two-post line of cloths in one court in twenty | "a washing line in a court" |
| low green or oxblood boxes with a dark top in the garden fields, people beside them | "low solar field robots (no cab, no boom) and women picking" (canon: farm AI, women-led fields) |
| rows of light crates in orchards; orange heaps with crates in fields | "apple crates; squash heaps with ash baskets" |
| pale boxes at both ends of a pitch, worn creases | "lacrosse goals on a playing field" (no players drawn) |

People appear only where a viewer at that distance would see a speck (within 1.5 km from the hill, 1.25 km from the
drone), few and uneven, clustered at stops and in courts. They are public everyday scenes only. The ghost cells near
the hill camera (gaps whose south row is not drawn) carry street life too, so the foreground street is not empty.

**Honest limits of the v2 pass:**
- Life is small by nature. From the hill, everything north of the first row hides behind roofs, so only the first row's
  galleries, the foreground street and court, and the lanes show life. From the drone it is a scatter of specks. The
  scene must still say it in words.
- The escarpment crowns are still clusters of small rounded lumps: better than the old balls, but not leaves. Name the
  crown form in words.
- No wires, no lamps, no on-call vans: all below resolution or left out.
- The trams are boxes: no rounded cab. Say "rounded cab".
- Laundry placement uses a fixed seed, chosen so that the first South Hill row shows exactly one laundry bay group and
  the drone's near rows show a few. This is composition, not a rule.
- The `_v2` files come from the current plan, which includes the drone-pass strip fix, so `haud_v2_south_hill_v2.png`
  differs from the original V2 in its hidden rows (see the re-running note below).

## City layers (22 Nov 2026, the layers pass; city kit section 10)
Laurent's principle: real cities are centuries of layered planning, like Paris and London mixing old and new; the
irregularity must come from ERAS, each with its own street pattern, height band, materials and wear, not from noise.
`--v2` now draws Onondaga's six layers (`--v2 --no-layers` gives the earlier v2 look for comparison). The precise
architecture and the life layer above are unchanged. Every era keeps one direction, the barrel roof, the flat louvred
gable, unpainted materials and the 3-5 storey cap. Each row field, or a 0.6-1.2 km stretch of one, is one era, so ridges
stay level inside a field.

| Layer | Era | What the layout draws |
|---|---|---|
| Fire Town (heritage) | 1690s-1820s | Two enclosed pockets: north-west of the council ground, and the creek terrace (out of frame). Short blocks (68-106 m) on old lots, 14 m wide, setbacks uneven, three storeys. Darkest timber, coursed stone, small windows, the darkest patched shingle, no solar. Flagstone lanes instead of tram streets, wide old trees kept under the eaves, and the Old Trail lane crossing at up to 30 deg and cutting the blocks it meets |
| Canal rows | 1828-1890s | TWO storeys of coursed limestone, tall narrow windows, dark patched shingle, 110-126 m blocks. The Quarry Rows at the South Hill escarpment foot (V2 foreground, left); Council Fire; Lake End round the station; the Long Market's rows |
| Tram rows | 1900s-1950s | The canon H1 block: silver-grey timber, one stone storey, solar on about a quarter of roofs. The bulk of South Hill and Creek Valley |
| Concrete-age rows | 1955-1985 | Pale concrete ground floor, grey-brown timber, wide windows, mostly long blocks (far left of both frames, in haze) |
| Glulam rows | 1986-2015 | Light timber, crisp stone, solar on most roofs: Lake End, Salt Springs, the hospital side |
| New rows | 2016-2035 | Honey-brown timber, crisp pale stone, warmer new shingle with no patches, solar panels (6 m runs, a walkway between two rows) along the whole south flank, young street trees. The South Hill field on a former clan field, and about one rebuilt block in eleven in older fields |
| Old Station | 1870s | The kept railway hall beside Council Fire station: a stone-walled timber vault, 120 x 24 m (far and small in both frames) |

**Where the eras sit in each frame.**
- **V2 (South Hill).** The nearest row shows three eras side by side. On the left are the Quarry Rows, with two storeys of
  stone. At the centre is the hero block of the Tram rows, silver-grey. On the right edge is one rebuilt New block,
  honey-brown with solar panels along its whole south flank. Behind them the Tram rows run on, and the honey New field crosses at about 1.6 km.
  Fire Town is far off beyond the hall, at roof level only.
- **Drone (V4).** The nearest row field is Tram rows. Across the middle right, between the near field and the woodlot
  strip, lies the New field, rows of solar panels on every roof. Beyond the council lawn, above the grove, lies the Fire Town
  pocket of short, dark blocks among wide old trees.

**Words for the prompt (at most two layers named per frame; the drawing carries the rest).**
- V2: "the nearest rows are older: silver-grey timber with dark, patched roofs; those on the left have two storeys of dark
  weathered limestone under the timber floors; one new honey-brown block rebuilt among them on the right, rows of
  solar panels along its roof".
- Drone: "a newer row field of honey-brown timber and crisp pale stone, rows of solar panels along every roof, beside older
  silver-grey rows; beyond the council lawn a pocket of the oldest three-storey rows, shorter and darker, set unevenly
  among wide old trees and ringed by later rows".
- Never name the Old Trail, the Old Station or old town sites in these frames: they are too small to read, and old town
  sites are never named anywhere (city kit section 10).

**Honest limits of the layers pass.**
- Era shows on walls only in the first rows (V2 foreground, the drone's nearest field). Farther out, eras differ only in
  roof tone, repair patches, solar panels and block length, which is subtle by nature.
- The Fire Town pocket lies 3.6-4.5 km from both cameras. From the drone it reads as a darker, broken band of short blocks
  among old trees beyond the council lawn; from the hill, as roofs only. The Old Trail lane is not legible at that
  distance, and the Old Station is a small grey vault.
- Not in either frame: the creek-terrace pocket, the Salt Springs salt rows, Lake End's canal town walls, and the
  Concrete-age rows (far left, in haze).
- Composition by hand: FORCE_REBUILT places the one rebuilt block on the V2 right edge, and FORCE_KEPT keeps the hash from
  rebuilding blocks in the Quarry pocket. These are composition choices, not rules.
- The layers pass changes the random sequence of the life layer, so trams, people and items sit in other places than in
  the pre-layers v2. The rules and densities are unchanged; the laundry placement (hash-based) is unchanged.
- Block count 9,650 (was 9,664): Fire Town's short lots, the Old Trail cuts and the Old Station's ground.
  About a quarter of all blocks date from 2016-2035 when the rebuilt blocks are counted. That is high, but consistent
  with a capital still growing.

## File 1: the South Hill view (V2)
`haud_v2_south_hill.png` (3840 x 2160) is made by `build_layout.py v2_south_hill` (about 90 s). It is a matte layout
of masses and heights, drawn with:
- a real pinhole camera: level, with a lens shift and a true horizon;
- earth curvature with refraction;
- a z-buffer;
- one sun (from 125 deg, 26 deg up) with cast shadows;
- haze that grows with distance.

It has no outlines, no text, no people, no smoke, no ridge hoods, chimneys or skylights. The plans (districts, lake,
creek, greenways, stations, landmarks) are read from `canon/haudenosaunee/city_plan.json`. Every height comes from the
dimension table in the script's docstring.

**Camera (city kit V2, section 9):** on the limestone rock at the brink of the South Hill escarpment, eye 187.6 m (about
76 m over the lake), looking 326 deg, 40 deg horizontal field, with the horizon 30 % down the frame.

**What it shows:**
- **Upper slope.** The wooded escarpment falls away along the bottom quarter in autumn crowns. Every crown stays under
  the sight line to the first rows.
- **First rows.** They start at the escarpment foot, about 0.33 km out, and lie one direction, about 30 deg off square.
  - Each long south face shows FOUR window rows: stone shopfronts, then three timber rows. Each timber floor has its own
    deck gallery, rail and posts.
  - The roof is a low barrel: a 4 m rise over 16 m, so the wall is about 3.4 times the roof.
  - The lit east gable ends are flat: horizontal timber, three windows on each floor, a door, and horizontal louvres in a
    flat arch. There is no window in the arch.
  - Between the rows run tram streets (grass bed, two tracks) and garden courts. Narrow north-south lanes cross the rows.
    About a quarter of the roofs carry solar strips on the south flank. Roofs have lighter patches, and timber runs from
    honey-brown to silver-grey.
- **Behind the first rows.** Each row shows its barrel roof and a falling sliver of its top-floor gallery. The far city
  reads as level ridges to the haze. Row fields alternate with green clan-field strips (city kit section 9).
- **Centre, 3.8 km.** The Grand Council hall: a long low capsule roof on its lawn, both ends rounded.
- **Right of centre, 2.7-3.5 km.** The 40 ha white-pine grove, its flat-tiered crowns rising above the rows (pines
  36-45 m).
- **Left of centre, on the horizon.** Onondaga Lake, one thin bright band far wider than tall, with rows on both shores
  and no islands.
- **Horizon.** Flat lowland; low hills far left.
- **Not shown.** The tower is not drawn (canon: V2 does not show it).

## Jobs served
- **arch_t2_p9** "2035, Onondaga from the hills above the rows" (register reviews/fixjobs_r147_haud.json, try 7 and
  later). It is the Longhouse Visual edition's opener. The current interim is try 5 (17cb4fda, B+).
- Any later V2 day-panorama job from the South Hill, for example the city kit sheet's V2 panel.
- Not served:
  - V1 (from the tower) and V3 (from the ferry), which need their own cameras.
  - The night skyline "from the southern hills" (atlas chapter 1, section 9): a night pass would need lit ridge
    skylights.
  - A snow-between-the-rows view: the job notes do not ask for one, so none was made.

## How to attach
- Put it LAST in `image_urls`. The job has no reference 1: people are specks, so it takes no core block, wardrobe sheet
  or ornament sheet.
- Write in the scene: "The last reference is a layout of masses and heights only; paint it as a photograph."
- Never attach an earlier render with it. A photograph plus a drawing lets the photograph win (docs/08, r154). So do
  NOT attach try 5, even though the try 7 note suggests it.
- Upload it at build time (renders are paused; no URL exists yet). Log the use in reviews/render_attempts.json and in
  the job's note.

**Words the scene must carry (the layout leaves these blank or plain):**
- "kept-up, lived-in rows: crisp window rows, clean timber, lighter shingle patches";
- gallery life on a few bays (plants, firewood, bikes; laundry on only a few);
- forest-green trams on the tram beds, raised pantographs and slim poles (the wire is below resolution);
- corn drying gold in the courts;
- "roofs are low rounded barrels like halved logs with smooth unbroken ridges, no chimneys, no cupolas";
- pines by bare grey trunks and open, ragged, flat-topped crowns with sky between;
- the lake as "a single sheet of open water from shore to shore".

**Rewrite these phrases from the try 7 note to fit this geometry:**
- "the nearest block about a fifth of the frame" becomes "the nearest rows at the escarpment foot";
- "four storeys" applies to the FIRST rows only (docs/08, 22 Nov);
- the camera is "on the limestone rock at the brink, the wooded escarpment falling away below".

## Known weaknesses
- **The view is lower than every earlier try.** All six earlier renders drew the city from about 250 m. From the true
  76 m eye, only the first two or three rows show four storeys, and the city fills roughly the middle 40 % of the
  frame. That is honest geometry (city kit section 9), but the opener will read as a telephoto sea of ridges, not a
  bird's-eye plan. If the director wants the high bird's-eye read, it needs a new viewpoint: no hill near the band
  rises 200 m above it, so that would be a director's decision, not a layout fix.
- **The grove looks too regular.** It is a dense, even stand of flat-tiered "parasol" crowns, which risks reading as
  a stone-pine plantation. Name the eastern white pine's ragged, uneven crowns and the gaps in words. Its true width
  (about a third of the frame) is correct for 40 ha at 3 km; keep sizing it by height in words.
- **The hall is small and dark.** It is a thin rounded roof near the centre (true size at 3.8 km). The renderer may
  lose it unless the scene names it.
- **Stock crowns.** The broadleaf crowns (escarpment and street elms) are lumpy clusters of balls. Give them their
  form in words. The slope's leaf-litter texture is plain.
- **What is not drawn:**
  - ridge skylights (banned in distant views);
  - the hand-wide bead line on gables (below resolution);
  - shop and door detail, people, laundry and plants;
  - the corridor's overhead wire, and any train;
  - the Long Market vault and most venues: they fall outside the frame or sit behind the rows. The Field House at
    the centre is hidden behind the South Hill rows.
- **The rock outcrop is out of frame.** The job's "grey limestone outcrop along the bottom edge" lies just under the
  frame, because the ground drops at the brink 3 m ahead. Either drop it from the words or keep it as "the rock edge
  at the very bottom".
- **The grid is stiffer than a real city.** The row grid is one per district: lanes every 150 m with jittered widths,
  long blocks, and missing cells as orchards. Variety between blocks is in tone, patches and solar strips only.
- **The far city is less hazy than the scene asks.** The haze is a plain distance haze (1/e at 6.5 km); the scene's
  "deep haze" should be stated in words.

## File 2: the drone length view (V4; Visual edition opener candidate)
`haud_drone_length.png` (3840 x 2160) is made by `build_layout.py drone_length` (about 70 s). Same city, same plan,
same sun and haze rules as V2; the camera and a few drone-only styles differ (dimension table: the script's docstring,
section DRONE; camera canon: city kit section 5, V4).

**Why a second view.** Laurent (22 Nov 2026) kept the South Hill view as its own picture and asked for a drone view
that shows the city's LENGTH. From the hill (76 m over the lake) the city is a telephoto sea of ridges; from 300 m it
reads as row fields running one way to the haze.

**Camera.** 300 m over the ground at (+2.6, -2.05 km) in the South Hill row field (eye about 428 m a.s.l.), looking
293 deg (west-north-west, 23 deg off the row axis), 11 deg down, 52 deg horizontal field (about a 35 mm lens), horizon
about 17 % down the frame. Sun from 125 deg, 26 deg up, behind the left shoulder: south faces and east gables lit.

**What it shows.**
- **Bottom and lower left: the nearest row field** (0.6-1 km). Long 4-storey blocks run away from the camera to a
  vanishing point left of centre. Each block shows the stone ground floor, three timber window rows and three gallery
  rails on its south face, a flat timber gable end, and a low barrel roof with patches and solar strips on some. Tram
  streets with elms (one low, matte canopy line, no lumpy balls) alternate with garden courts in east-west beds.
- **Right foreground: a clan-field strip** (orchard rows, mown playing field, a woodlot as low autumn canopy).
- **Middle: row fields and green clan-field strips alternating, all one way,** out to the corridor greenway crossing the
  frame and on to the haze (the length of the band: the Western and Creek Valley Rows run to about 14 km).
- **Right of centre, 2.1 km: the white-pine grove.** A dark closed under-canopy with old pines standing out of it in
  loose uneven groups, ragged flat tiers above about 20 m. The clearing is closed off by its own crowns.
- **Just beyond the grove, above it in the frame, about 3 km: the Grand Council hall** alone on the mown council
  ground, a long low capsule roof (about 105 x 30 px; about a fortieth of the frame wide).
- **Centre left: the South Hill Field House** (H5 venue, 160 x 90 m, ridge 18 m over its sunk floor).
- **Top right: Onondaga Lake** (4.6-12 km) as one bright band seen along its length, rows on both shores, no island.
- **Not drawn:** the tower (out of frame; never name it), ridge hoods, smoke, chimneys, ridge skylights, people,
  laundry, wires, the bead lines.

**Job served.** `arch_t2_p9` "2035, Onondaga from the hills above the rows" as the Visual edition opener (register
reviews/fixjobs_r147_haud.json), if the director picks the drone view over V2; the job's wording must then change from
"from the hills" to "from a drone 300 m above the South Hill rows" (a survey drone of the House of Learning; canon
allows unarmed survey drones). Also any later Onondaga aerial that must show the length of the band.

**How to attach.**
- Put it LAST in `image_urls`. Write in the scene: "The last reference is a layout of masses and heights only; paint it
  as a photograph."
- Never attach an earlier render with it (docs/08, r154: the photograph wins); never attach the V2 layout with it.
- No core block, wardrobe or ornament sheet: people are specks.
- Upload at build time (renders are paused). Log the use in reviews/render_attempts.json and in the job's note.

**Words the scene must carry.**
- "a documentary drone photograph from 300 m, looking along the rows to the haze";
- "the nearest rows four storeys: a grey stone ground floor, three timber floors of windows, a deck gallery on each";
- "row fields of long parallel blocks between green clan-field strips (orchards, garden fields, playing fields,
  woodlots), all running one way" (city kit H1 row fields; never "block after block to the horizon");
- "roofs are low rounded barrels like halved logs with smooth unbroken ridges, no chimneys, no cupolas";
- the grove: "an old white-pine grove, a dark mass of crowns with the old pines standing out of it in uneven groups,
  ragged flat tiers with sky between, two to three times as tall as the rows beside it"; size it by height, never width;
- the hall: "just beyond the grove, alone on a wide mown lawn, the Grand Council hall: one long low building, its single
  great rounded roof curving down over both rounded ends";
- the lake: "a single sheet of open water from shore to shore, a bright band near the horizon";
- autumn trees in the woodlot strips, forest-green trams on the tram beds, corn drying gold in a few courts.

**Known weaknesses (honest).**
- **The hall is small.** About 105 x 30 px at 3 km. Looking along the rows means looking along the hall's own axis;
  the camera sits south-east so the hall shows 35 deg off its axis, which puts the grove in front of it. The hall is
  findable (the only building on a 1 km lawn, just past the pines) but it needs its sentence; a closer camera sees into
  the grove's clearing (not allowed).
- **The grove is big and central-right.** At 2.1 km the 40 ha grove is about a third of the frame wide (seen across its 714 m diameter): true size. Its
  emergent pines are still a little even in spacing; ask for "uneven groups" in words.
- **The middle distance reads part rural.** Row fields at 40-68 % of the land (the confirmed density) leave wide green
  strips; from 300 m the right half shows more strip than rows. That is the rule, not a fault, but the scene must say
  "a city of 1.6 million" and name the strips as clan fields inside the city.
- **The near rows are seen along their length**, so the south faces are oblique on the left and the flat gable ends face
  the camera in a long rhythm: the barn risk of r153b. The layout draws flat timber gables with louvred low arches;
  the scene must keep the H1 gable wording.
- **The Field House** (centre left) is a plain grey vault on a paved apron and may read as a hangar; name it "a sunken
  sports hall under one low vault" or leave it unnamed.
- **The lake** seen end-on from 300 m is an oval band; the renderer may round it into a pond. Keep "far wider than tall".
- **Plain textures:** courts and clan fields are flat painted beds and stripes; woodlot crowns are low ellipsoids.

## Re-running note (22 Nov 2026)
The drone pass changed the shared city: one South Hill clan-field strip was 11 row-pitches wide (500 m) and now keeps
its rows between y -1760 and -1540, and the House of Learning lawn is a rectangle on the row grid instead of a disc.
Re-running `v2_south_hill` therefore gives a slightly different V2 (same camera and composition, foreground courts and
hidden rows differ, about 5 % of pixels). The `haud_v2_south_hill.png` in this folder is the confirmed canon picture
from the first build and was NOT replaced; regenerate it only if the director wants the two layouts byte-consistent.
