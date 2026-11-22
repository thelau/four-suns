# Qosqo valley aerial: code-painted layout (22 Nov 2026, Inca keeper)

For Tawantinsuyu **atlas_above_p1**, "The Huatanay valley from the air" (register reviews/fixjobs_r147_inca.json; six
tries so far, best try 2 = 386e92fe, B+, interim). Made by `build_layout.py` (numpy + Pillow; venv with both, then
`python build_layout.py aerial facades --ss 2`, about 4 minutes). Real pinhole cameras, a z-buffer, one sun (June, 14:00,
azimuth 321, 43 degrees up, behind the camera's left shoulder) with cast shadows, haze that thickens with distance and
thins with height, rendered at 2x and shrunk. Matte: no outlines, text, people or painterly effects. Every number comes
from the dimension table in the script's docstring (summary: canon/inca/city_kit.md s.7 "Valley aerial dimension table").
This replaces work/qosqo_core_refs/qosqo_valley_layout_t6.png for this job.

**Prefer the `_v2` files** (`qosqo_valley_aerial_v2.png`, `qosqo_tower_facades_v2.png`): same layout, same camera, same
attachment rules, plus kept-up irregularity, a sparse life layer (section "v2" below) and the city layers, eras of
fabric from the Inca core to the newest towers (section "v2 city layers", canon/inca/city_kit.md s.9). The v1 files stay for comparison.

| File | What it is | Serves |
|---|---|---|
| `qosqo_valley_aerial.png` | The job's own camera. It is 640 m over the plaza datum, 1,550 m up-valley of Haukaypata and 300 m left of the line through it. It looks along bearing 113 (ESE), 15 degrees down, with a 60 degree field. Lower left: the open lawn and Saqsaywaman's THREE continuous walls, each with 15 V points in plan and a level top, and the knob behind them with q'olle groves. Lower right: the 2 km low core of two-storey kancha (with planted roofs and paved courts), Haukaypata with its ushnu, Kusipata and the Saphy channel. Right of centre: the Qorikancha, four separate bronze-roofed halls round one open court inside one outer wall, with one short curved bow on the near side carrying the only gold band, and the maize garden beside it. At the core's edge: the avenue ends at ONE island platform under a flat bronze roof along the rails. From there, towers stand slope foot to slope foot, as true broad towers with sky-court slots and roof gardens, among 3-5 storey court blocks. The dead-straight tram avenue, the Huatanay channel and the valley rail run parallel down the valley; the 19-20 storey Wanchaq cluster is right of centre, Larapa left. Steep slopes (35 degrees at the foot) carry farm terraces and contour rows up to the 3,750 m line, with bare tawny grass above. Ausangate is a broad glaciated massif on the horizon just left of centre, its foot hidden by nearer ranges. | atlas_above_p1 (any V1 down-valley aerial of Qosqo from about 600 m) |
| `qosqo_tower_facades.png` | A facade-grammar study of the same district (Rimaqpampa, 2.9 km down-valley, seen across the floor from a contour-row roof at the north slope foot, 62 m up, looking SSW). Every tower and court block within 1.3 km has deep trapezoid windows, narrower at the top, in bronze frames. All panes are one dark glass tone. Each tower has ONE regular rhythm: single, paired or triple windows at its own pitch. Walls are faint level stone courses, with smooth ochre, rust or red-clay plaster upper floors on some towers. Sky courts are double-height slots open on one face, with a parapet, trees and doors. Roof gardens sit behind a clean pale margin, with solar strips on some. The andesite foot has a trapezoid gateway. Nothing is weathered, holed, lit or overgrown. | atlas_above_p1 as an optional second reference, for the job's "towers read derelict" fault (try 6); also any Qosqo tower-district frame that needs facade grammar |

## How to attach (renders are paused: upload at build time, no URLs exist yet)
- `qosqo_valley_aerial.png` goes **LAST** in `image_urls`, with this sentence in the scene: "The last reference is a layout
  of masses and heights only; paint it as a photograph: copy its camera, terrain and the place, size and shape of
  everything drawn; build every facade from the words." Keep ref1 "none" and drop the core block, wardrobe and ornament
  sheets (people are specks).
- If the facade study goes in, put it immediately BEFORE the layout, with: "The reference before it shows facade grammar
  only (window shape and rhythm, sky courts, roof gardens, clean stone): take nothing else from it, not its camera or
  framing." Recommended for the first try, because try 6's towers came back derelict when no facade cue was given.
- **Never attach an earlier render with these** (r154: a photograph beside a drawing wins and re-imports its own faults;
  try 4 copied try 2 whole).
- The words must still carry what a layout cannot: glass, frames, curtains and a few lit panes in the windows; people in
  the plaza and lanes; trams pale on their pairs; "clean well-kept stone, crisp window rows"; "no gold or yellow on any
  tower"; "flat roofs only". State life positively; never write "ruins" or "abandoned" (r154c).
- Log each use in reviews/render_attempts.json and in the job's note (docs/08, "Technique on the shelf").

## Known weaknesses (honest)
- **The towers in the aerial are windowless masses**, by design (a window grid drawn at this distance was copied as one
  punched grid, r153b). Glazing and life come from the words and the facade study. Expect the model to need the full
  r154c life sentences.
- **Density:** the drawn floor area is 185 km2, about 4.6 M people at 40 m2 each. Canon is 4.0 M, and about 0.8 M of it
  lives in districts out of frame, so the drawing is about a third denser than canon. This was accepted because every
  earlier try failed by looking too thin.
- **Plaster share reads high in the facade study.** Some court blocks share the ochre tone, so warm walls cover more
  than "one tower in three". Words should hold "mostly grey stone".
- **The Saqsaywaman knob is a large smooth green mass** in the lower left, as canon's 3,701 m summit at this camera
  requires. It hides the core behind it, which is correct, so Qolqampata is not drawn. Its trees are simple faceted
  crowns. The walls' boulders are only faint tone patches, so the words must give "giant pale pillowed polygonal
  boulders".
- **The slopes are smooth**, with soft spurs, faint terrace risers and a few darker rock patches on the near tawny slope.
  Write "bare tawny puna grass", never "dunes" or "sand".
- **Ausangate is small** (about 0.9 degree tall, 15 % of the frame width). Its nearer ranges are pale in the haze, so
  name them "brown ranges" in words.
- **Not drawn or not visible:** gondolas (left out under the mechanics rule), the Defence House's three low walls (below
  resolution), venue detail. The Wanchaq venues are closed flat masses hidden by the 19-20 storey cluster; the Larapa
  ring peeks between towers. Following r153, say nothing about venues in the words. People are not drawn.
- **Stop and channel:** the stop is small at 2.7 km. Its bronze roof lies along the rails, never across, so the words
  must keep "a long low flat bronze roof along the rails". The Saphy channel kinks round the Qorikancha's garden; it is
  a narrow line, not a river.
- The camera is not the r154 drawings' camera: it is 250 m further left and turned 1 degree, so the whole walls are in
  frame and Pachatusan sits just off the left edge. Ruled in the city kit.

## v2: kept-up irregularity and a life layer (22 Nov 2026) — PREFER the _v2 files

`python build_layout.py aerial facades --ss 2 --v2` writes `qosqo_valley_aerial_v2.png` and `qosqo_tower_facades_v2.png`
(about 6 minutes). Without `--v2` the script still writes the v1 files pixel for pixel (checked), and v2 keeps the v1
layout underneath: every v2 draw has its own random stream and every placement test runs on the v1 ground and the v1
lot sizes, so the same towers, heights, blocks and lots stand in the same places (checked: same tower and lot counts,
same random state after the field, same facade camera).

**Why prefer v2.** A layout is copied for its look as well as its places (r154, r156). v1 is geometrically perfect, and a
perfect drawing invites a model-railway or blank-box render. v2 keeps the architecture precise (Laurent, 22 Nov: modern
building is precise; life comes from what is in and around the streets) and adds only what real places have, matte and
plain, never weathering or ruin. Use v1 only to compare.

**What changed (no canon number moved).** The Saqsaywaman walls, the Qorikancha, the plazas, the avenue, channel, rail
and stop, every tower height and side, the 3-5 storey court blocks, the slope-foot lines, the rim heights, the 35 degree
foot and the 3,750 m line are exactly as v1.
- Small jitter on what canon leaves open: core blocks and tower-field footprints shrink by up to 3 % and sit a little off
  centre, so lanes and streets vary by a metre or two; court rings 11-13 m deep; courts planted or paved; tower and block
  tones within the canon palette (+-3 %, a slight warm or cool lean; warm walls back to about one block in ten); pane
  height per tower; roof gardens in several kept-up layouts (one bed, two beds with a paved path, a bed with a paved
  terrace under a flat bronze shade plate, planters on a paved roof); native trees in four tones (aliso, molle, q'olle,
  queñua) with varied crown size and shape.
- Fixes: the Saqsaywaman knob has low swells, thicker q'olle groves in its hollows and a few grey diorite outcrops with
  low boulders (the polished rock behind the walls); the slopes have wandering spurs, gullies with shrub lines down the
  fall line and small rills, so they no longer read as dunes; the ichu above the terrace line is straw to grey-olive with
  small rock outcrops, never sand; the aerial towers within 6.5 km carry a faint window rhythm on the faces the camera
  sees (one pane tone a little darker than the wall, each tower its own pitch), so they stop reading as blank boxes.
- Tone: +-2.5 % low-frequency drift across buildings and paving, dry-season dust drifts on the floor paving, terrace
  fields as a patchwork of June plots (green irrigated, harvested stubble, fallow) whose walls end at the plot edges.
  Weather is tone only: thin scattered cloud in the sky and its soft shadows on the ground.

**Life layer (name these in the words; all plain matte marks, sparse, never a pattern).**
| Mark | Where | Canon |
|---|---|---|
| People specks in uneven knots | Haukaypata (by the ushnu, the Kasana side), Kusipata, the Qorikancha court, the tram island platform and forecourt, along the avenue, the street fronts of the near tower field; in the facade study as small figures in the streets, courts and sky courts | people where life clusters; none on the lawn |
| Trams (10) and three valley trains of pale cars with a dark window band | tram pairs on the avenue; the rail deck | wireless, no masts, wires or pantographs |
| State electric coaches (pale) | the 36 m cross avenues | no private cars |
| Cargo trikes and bicycles in ayllu colours | street fronts near the camera | Canton-built trikes and bicycles |
| Katu stalls: flat plain cloth over low tables, broken rows, people round them | some kallanka yards | goods on cloth, cloth over stalls; no signs |
| Laundry lines | sky courts (about one in three near the camera) and a few roofs | laundry in sky courts |
| Roof furniture | bronze shade plates, planters, solar strips | flat roofs only |
| Stone stair paths, broken and winding | down the terrace slopes | farm terraces |
| Terrace workers in knots of two to five | the terraced slopes | - |
| Camelid herds (8-28) with a herder | bare puna grass above the 3,750 m line | camelids only |

Not drawn, on purpose: chimneys or smoke, cars, overhead wires, flags, signs, text, gondolas (mechanics rule).

**Prompt words that go with v2.** Keep the v1 attachment rules above (layout LAST, facade study before it, never with
an earlier render). Add: "small people in the plaza and at the tram stop, pale wireless trams and a valley train on its
deck, a few electric coaches and cargo trikes, cloth-covered market stalls in some yards, laundry in the sky courts,
camelid herds on the high grass, thin cloud shadows; everything clean and kept up".

**v2 limits (honest).**
- The lawn in front of the walls and the near flank of the knob are still large calm green areas: canon keeps the lawn
  open and nothing built on the hill, so only swells, groves, a few outcrops and tone break them. Words must still give
  "giant pale pillowed polygonal boulders" for the walls and "q'olle groves" for the knob.
- The aerial's window rhythm is faint by design (r153b: a drawn grid gets copied as a punched grid). Towers beyond about
  6.5 km stay plain masses; glazing, frames and lit panes still come from the words and the facade study.
- People, trains, coaches and trikes are specks of a few pixels at the aerial's distances; they tell the model where life
  clusters, not what it looks like. In the facade study people are plain three-block figures (legs, torso, head).
- No market square is drawn: the only in-frame lot for one carries a facade-study tower, so katu stalls sit in kallanka
  yards. Upper slopes keep some long smooth swells far away (above the 3,750 m line the land is canon-bare).
- The near lots' rows and the tower field are still a straight grid: that is canon (straight sightline avenues), and v2
  only lets widths and tones vary by a few percent.

## v2 city layers (22 Nov 2026, later the same day): eras, not noise

Laurent's principle: real cities are centuries of layered planning, so their irregularity comes from ERAS, each with its own
street pattern, height band, materials and wear. Canon: canon/inca/city_kit.md section 9 "City layers" (table and rules).
The same `--v2` command now draws the layers on the unchanged v1 layout. Tower places, heights and sides and the lots are
the v1 ones (a lot whose era replaces its fabric runs the v1 code into a null scene, so the random stream does not move).
The v1 files still rebuild unchanged.

| Layer | How the drawing shows it | Where in the aerial | Where in the facade study |
|---|---|---|---|
| L0 puma core, 1438-1532 | two-storey kancha in mid grey fitted stone (a shade darker than before, never dark: r154c), parapets in the same stone, lanes narrowed to 4-5 m | lower right round Haukaypata, Kusipata and the Qorikancha, between the Saphy and the Tullumayu | - |
| L1 kancha town, 1533-1860 | the same two storeys in buff, pale ochre, pale red-clay or pale grey clay plaster over a darker fitted base course (1.4-2.2 m), lanes 8 m | the right-hand core blocks across the Saphy and the fan from Pumaqchupan to the tram stop | - |
| L2 rail ring and spine, 1860s-1900s | three-storey court blocks (a few four) in dark coursed ashlar over a darker base course, big court trees; the terminus and rail-works halls beside the deck under flat matte bronze plates with katu stalls in their yard; about one tower in three of the v1 towers is left out here | the first five grid rows at the field's head, and the lots along the avenue and the rail through Rimaqpampa | the lots along the avenue |
| L3 mid-century court blocks, 1920s-1970s | four and five storeys; grey coursed stone, or clay plaster (ochre, rust, buff) over a grey stone ground floor on about three blocks in ten | Rimaqpampa and the right slope foot (d5), up to Wanchaq | most of the frame up to Wanchaq |
| L4a first towers, 1960s-1990s | the v1 towers, a shade darker and warmer; plaster upper floors on a little under one in two | standing in L2 and L3 | the near and middle towers |
| L4b new towers, 2000s-2030s | the v1 towers, paler and crisper, plaster on about one in six, solar strips on most roofs; court blocks all five storeys on one cornice line | Wanchaq (right of centre), Larapa (left), Qayra, down-valley | the far side of the frame (Wanchaq) |
| Heritage pockets | one lot of two to four two-storey kancha compounds (fitted stone, or plaster over a fitted base) on 4.5-6 m lanes round courts, one big old tree; never two side by side | about one lot in sixteen in L3 and L4 within 12 km (140 lots in the drawn field) | two placed on chosen lots: one in the near foreground at the bottom centre (a grey fitted-stone compound and a buff plastered one, partly cut by the frame edge), one at the far right edge (mostly hidden by towers) |
| T3 contour rows | the first rows low on the slope are two to three storeys and darker; the later rows higher up are three to four storeys and paler | both slopes | the north slope behind |

**Words a prompt can use (name at most two layers per frame; the drawing carries the rest).**
- Aerial (atlas_above_p1): L0 + L1, because the core is the near third. "the low two-storey core: its oldest courts in
  dark fitted grey stone with narrow lanes, the two-storey kancha round them in buff and pale ochre clay plaster over a
  dark stone base course, all with flat planted roofs".
- Facade study, or any Rimaqpampa street or district frame: L3 + a heritage pocket. "four- and five-storey court blocks of
  grey coursed stone, a few in ochre or rust clay plaster over a grey stone ground floor, round planted courts; between
  them, one older two-storey kancha compound of fitted stone round a paved court with a big old molle tree".
- Station quarter (any frame at the core's edge): L2. "three-storey court blocks of dark rectangular ashlar in even
  courses; the long old rail halls beside the viaduct, now a market, under flat matte bronze roof plates".
- Wanchaq or Larapa frames: L4b. "the newest towers, crisp pale grey stone, solar panels on the roof gardens, five-storey
  court blocks on one cornice line".
- Never write "white", "whitewashed", "old town", "historic centre", "weathered", "mixed ages" or "colonial" (city kit
  s.9 and s.7).

**Layer limits (honest).**
- At the aerial's distances the eras read mainly as tone and height: L0 against L1 is a grey against a warm buff core, and
  L2 is a darker, lower band with a few bronze-roofed halls. The stone cut (polygonal, even ashlar, uneven courses) is not
  drawn at all; it must come from words, at most two layers' worth.
- The base course under L1 and L2 walls is a 1.4-3.3 m band; from 640 m it is a hairline, so it is there for the model's
  sense of the walls rather than to be read.
- Era boundaries follow canon districts and grid rows, so they are straight lines (the d7/d6 line at Wanchaq is a hard
  edge between L3 and L4b court blocks). Real cities blur such edges; here, heritage pockets and the first towers inside
  L2 do some of that work.
- Floor area: L3 and L4b blocks take the top of the 3-5 storey band, so the drawn floor area rose from 185 to 193 km2
  (4.6 to 4.8 M people at 40 m2 each; canon 4.0 M, about 0.8 M of it out of frame), although 139 towers (3.5 %) were
  left out in the L2 band and the heritage pockets. The drawing was already about a third denser than canon, and that
  was accepted.
- In the facade study the near heritage compound's court falls in deep shadow and can read as a pit; words must give
  "a paved court with a big old molle tree". Its old tree stands below the frame edge.
