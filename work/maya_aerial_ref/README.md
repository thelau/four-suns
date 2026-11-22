# Ichkaansiho' code-drawn reference layouts (22 Nov 2026, Maya keeper)

These are matte layouts of masses and heights for the Maya League capital. No image model was used: renders are paused. They
are made by `build_layout.py` (numpy + Pillow; `python build_layout.py [view ...] [--ss 2]`, about 3 minutes for all
three). Each one is a real pinhole camera with a true horizon. They use a z-buffer, one sun per view with cast shadows,
and haze by distance. They were rendered at 2x and shrunk to 3840 x 2160. There are no outlines, no text, no people, no
vehicles and no facade detail.

All sizes come from one dimension table in the script's docstring. The districts, landmarks, cenotes and metro lines are
read from `canon/maya/city_plan.json`. The numbers canon had left open were ruled on 22 Nov 2026 and written into
`canon/maya/city_kit.md` section 11.

## Which file to use: prefer the `_v2` files (22 Nov 2026)
Use `maya_city_v1_high_v2.png`, `maya_tho_platform_v2.png` and `maya_tho_platform_p8_v2.png` (regenerated 22 Nov with
the city layers, section "City layers" below). They have the same cameras,
canon geometry and dimension table as the originals. They are made by `python build_layout.py --v2`, which writes the
`_v2` names. Without `--v2` the script rebuilds the originals bit for bit (checked by md5). The originals stay for
comparison only. Why v2: the originals were sterile. The streets were empty, the forest was a flat texture, each cenote
was a black disc with a halo, and the colour bands were flat, so a model could copy them as a model railway or as painted
stripes. The architecture stays precise. The realism comes from wear, weather tone and a sparse life layer.

**What v2 varies (inside the ruled ranges, a few percent, no wobbly geometry).**
- Street and avenue widths vary by 4 % either way around 11 m and 20 m.
- Each side of a courtyard ring has its own depth within 12-14 m, so courts sit slightly off-centre.
- Lots in a block split unevenly.
- The one court tree stands off-centre. Its crown is 9-13 m across, a light clump of lobes, never a drum.
- Building tones vary within the canon palette.

**What v2 fixes.**
- The dry forest is now a lit canopy with crown-scale relief, grey, silver and straw mottling, darker patches, shadows
  from the next crown, and canopy shadows on the paving at its edge. It is never green.
- Cenotes: the opening is broken and its lip overhangs. The pale rock apron is broken and stays within 1.8 r, with no
  halo. The shaft walls are streaked, with roots near the top, one ledge, and a bleached band of old water levels above
  the low dark water. About half show a rubble cone. Dry cenotes have a rubble and cracked-mud floor.
- Towers: the hammock floor is a real 4 m recess, with a lit floor and a shaded back wall, so it reads as a void and not
  a stripe. A thinner band runs at each hammock floor (city kit section 2). The frieze is set 0.15 m into the wall, in
  tone (triangles on cream), and is less saturated. Near towers have colonnade pillars and shop bays, and a pierced
  roof screen where its openings are several pixels wide.
- Wear is tone only: patches a few percent strong and dust at the wall foot. Paving has low-frequency drought dust.
- Viaducts follow the new junction rule. In `maya_tho_platform` the regional line R2 now runs on the L1 deck to T'Hó
  south, so the long V of two decks and two roads is gone. Each corridor has one causeway road, and the track bed is
  pale. Each station has a stair-and-lift house at both ends.
- Forest corridors have a long meander, so the corridor that pointed at the camera now bends. Clusters did not move, and
  the 280 m clearance round each cluster centre holds.

**Life layer (v2): name these marks in the prompt so the model paints them as life, not as noise.** All are plain matte
blocks at the size the camera can see. They are uneven, and they cluster where life clusters: stations, the colonnades
of towers in clusters, water points, small squares, and the edge of the sacred zone. The time is 08:30-08:45 in May. The
pre-dawn tanker convoys and tap queues are mostly over.
- White box with a turquoise or red base band: an electric bus. These run on avenues and causeways.
- Plain white two-part box: a water tanker, with no marks. Tankers run on the causeways and stand at cenote pump houses.
- Small box under a cream, maize, red or turquoise hood: a tricycle taxi under a woven hood.
- Small box with a load (sacks, jars, crates): a cargo tricycle.
- Thin dark stroke with a dot: a bicycle and its rider.
- Wooden box with a dot behind it: a handcart.
- Cream cars with a turquoise or red base, 3-6 in a row, centred on the deck: a train. There is one about every 1.6 km
  of line, never on a shared or missing deck.
- Tiny coloured specks: people. They are drawn only where a person is at least about a pixel wide. They gather in loose
  groups at stair houses, in ragged queues at tap walls, by tower colonnades, at the foot of the south stair, on the
  platform behind the hall, and on the civic plaza. Elsewhere there are a few.
- Thin flat cloth rectangles about 2.7 m up: market awnings, mostly undyed and maize. They stand in some small squares
  and beside stations, and outside the sacred-zone paving line. None stand inside it: canon says the awnings stop at the
  line.
- Small pale box at a cenote apron, with a footpath of tanker width through the park: the pump house. The short pale
  wall at the park edge, with a queue beside it, is the metered tap wall.
- On roofs: pale cubes are water tanks, never black drums. Small grey squares are chultun cistern lids. Rows of coloured
  dots are laundry lines. A slightly paler rim round each lot is the low parapet.
- In hammock floors: coloured slivers are hung hammocks, plus red-brown water jars, dry potted shrubs and laundry.
- In some courts: a laundry line of coloured dots.
- Weather is tone only: the drought haze, warm dust patches on the paving, dust at wall feet. There are no clouds or sun
  disc.
Write in the prompt: "the small marks are buses, tricycles, bicycles, handcarts, water tankers, trains, market awnings,
water queues and people as specks; keep them small, uneven and few".

## City layers (v2, 22 Nov 2026; canon: city kit section 12)
`--v2` now also draws the city's eras (`--v2 --no-layers` rebuilds the previous v2 bit for bit, and no flag
rebuilds the originals bit for bit; both checked by md5 on 22 Nov). The irregularity comes from
the ERA of each piece of ground, not from noise: each era has its own grain, height band, palette, roof age and wear.
- **Lineage courts** round the sacred zone (within about 400 m of its paving line): separate 2-3 storey lime-white
  ranges round big courts with two or three large old bare trees.
- **Old T'Hó**, to the ring avenue at 2.8 km: lanes 5-8 m that bend and stop, blocks of small 2-4 storey courtyard
  houses of uneven frontage round small patios, one tone per house (cream, faded turquoise, faded achiote, maize,
  lime-white), a bare tree in about half the patios. About three blocks in ten are 1900s raises, 3-6 storeys.
- **The old sakbej**: ten straight pale lime streets, 12 m wide, radiating from the civic district edge, one per
  district bearing; across a forest band, a low white causeway.
- **Causeway wards** along each sakbe (a band 220-420 m wide): deep narrow plots facing it, slanting cross lanes that do
  not line up across the sakbe, 2-4 storeys, warmer older paving.
- **Absorbed villages**, one pocket about 760 m square on each sakbe: a plaza beside the sakbe with the old cenote and
  its stone well-house, the old market arcade (a long low hall of pillars, solar roof), old trees, a morning market.
- **Gas-era wards**, from the ring avenue to 4-6 km: the survey grid with each cell cut into four 4-5 storey blocks by
  service lanes; more ochre and grey.
- **Garden-city carpet** everywhere else: one courtyard ring per cell (unchanged), mostly cream.
- **Tower clusters** only in the gas-era wards and the carpet; never in old T'Hó, a causeway band or a village.
- About one survey cell in ten near a causeway band (one in twelve in the gas-era wards) is a **kept block of old patio
  houses**, ringed by newer blocks.

**Words a prompt can use (name at most two layers per frame; the layout carries the rest).**
- Old T'Hó: "lanes of small two- to four-storey courtyard houses that bend and stop, each house its own faded turquoise,
  achiote, maize or cream lime-wash, a bare tree in some patios".
- Lineage courts: "lime-white two- and three-storey courts round big courtyards with large old bare trees".
- Old sakbe and causeway wards: "a straight pale old sakbe street lined with narrow two- to four-storey old houses, the
  lanes off it slanting".
- Village: "an old village plaza on the sakbe: a dark cenote with a small stone well-house, a long low pillared market
  arcade, cloth awnings".
- Gas-era wards: "older four- and five-storey ochre, cream and grey blocks on narrow service lanes".
- Carpet: the existing wording ("a pale carpet of three- to six-storey courtyard blocks").
- Kept old block: "here and there a block of small older courtyard houses kept among the newer blocks".

## How to attach
Put the layout **LAST** in `image_urls`, after reference 1 and the ornament sheet if the job uses them. Write this
sentence in the scene: "The last reference is a layout of masses and heights only; paint it as a photograph." **Never
attach an earlier render with it.** Not even the passed Kanasín dawn aerial (e15deb25) may go with it: with a photograph
and a drawing together, the photograph wins and brings back its own layout (docs/08, r154). Attach only the layout whose
camera matches the shot. Upload it at build time (renders are paused; no URLs exist yet). Log each use in
`reviews/render_attempts.json` and in the job's note.

The layout is obeyed to the letter, including what it leaves blank (docs/08, r154c). So give facades, life and finish in
words: "maintained lime stucco, faint dust streaks, a few freshly limewashed; lived-in, never derelict". Follow the city
kit's order: light first, then the carpet, then the towers rising out of it. Use the far-identity marks of city kit
section 6. Count heights in window rows ("twenty window rows").

## Files

**Layers in each `_v2` frame (name at most two in the prompt).**
- `maya_city_v1_high_v2.png`: the garden-city carpet and its clusters from the bottom edge; about 4.4 km ahead, near
  the centre, the absorbed Kanasín village (a pocket of finer, lower, more coloured old houses at the
  viaduct junction) with its straight old sakbe running on through the forest band toward T'Hó. Name: the carpet, and
  "an old village of small courtyard houses on a straight pale old sakbe, lower and finer than the blocks round it".
  The village plaza, cenote and arcade are too small to read from here; old T'Hó and the gas-era wards are in the haze.
- `maya_tho_platform_v2.png`: lime-white lineage courts round the zone, then old T'Hó's bending lanes of coloured
  patio houses; three or four old sakbej leave the civic district as straight bands of narrow houses toward the
  north; beyond the ring avenue, the gas-era wards and the first clusters in the haze. Name: old T'Hó and the old sakbej
  (or the lineage courts, if the platform's surroundings matter most).
- `maya_tho_platform_p8_v2.png`: lineage courts in the foreground (separate ranges, passages, big old trees in the
  courts), old T'Hó beyond, a sakbe band at the top left. Name: the lineage courts and old T'Hó.

| File | Camera | What it shows | Jobs |
|---|---|---|---|
| `maya_city_v1_high.png` | **The six-million aerial.** 620 m above Kanasín, about 11 km ESE of T'Hó, looking WNW (287 degrees), 12.5 degrees down, a 60 degree field (about 31 mm). Sun from the ESE, 34 degrees up, behind the left shoulder. | A continuous pale courtyard carpet runs from the bottom edge to a flat hazy horizon. A Kanasín cluster of broad 20-25 storey blocks stands in the lower third: straight walls, one or two dark hammock stripes, a turquoise or achiote line under a pale roof screen, a dark air-court square in every roof. A cluster rises out of the carpet about every kilometre to the haze, each beside a dark cenote with a pale rim in a round park of bare forest. Winding grey-straw forest corridors run between district fingers, and white viaducts with their causeway roads cross the whole view. Nothing pokes above the 86 m cap. | Visual edition opener (STATUS 17 Nov: "most needed"); `atlas_above_p4`, `atlas_above_p3` (the carpet and clusters; state dusk in words), `scale_rush_p1`, `scale_dusk_p1`, `context_p2`, `vehicles_p1`, `scale_infra_p1` (their "SCALE" backgrounds, from a lower camera: use it for the layout of the far city only), `ai_p6` (the far clusters). A possible retry of `atlas_above_p2` if its interim is ever replaced. |
| `maya_tho_platform.png` | **The T'Hó platform with no towers over it.** A drone 430 m up, 1.13 km SSE of the platform, looking NNW, 15.5 degrees down, a 56 degree field. Sun from the east, 38 degrees up. | The sacred zone at true scale, about a quarter of the frame wide. The 600 x 440 m pale plaza has a pale line at its edge. The 300 x 260 m platform is 8 m high. The colonnaded hall of banded pillars stands on its south edge, with a broad stair in front. The ONE small stepped summit temple (21 m) is set back on top, and the ballcourt lies east. The civic plaza and its halls are behind (north). The old core is all 2-6 storey courtyard houses and blocks, with no tower for about 2.8 km on every side. The first clusters are faint in the haze near the top. | `display_2_p9`, `atlas_tourists_p6` and `arch_t2_p6` (the platform and its surroundings, from another angle), `anchor_p1` and `city_kit_p8` (the V1 old core and platform, as a scale check for the platform only), the "most needed" T'Hó picture (STATUS 17 Nov). |
| `maya_tho_platform_p8.png` | The same scene from 300 m up, 23 degrees down. No horizon. | The platform larger in the frame, the courtyard houses round it at full detail, and no tower anywhere in the frame. | `atlas_above_p8` (its "no tower anywhere in the frame"; its fault was pagoda towers two to three times the platform's height within 200 m). |

## What canon was ruled to make these (city_kit.md section 11)
- The temple roof's "30 m" is above sea level. It is 21 m above the plaza.
- G2 carpet: cell and court sizes, streets and avenues. Each district's grid runs along its radial sakbe. There is a 40 m
  ring avenue at the old-core edge.
- T'Hó courtyard houses and patios.
- Tower details: the air court is a third of the short face. The hammock floor is recessed 4 m into both long faces, and
  the end walls run through it.
- Cluster and park geometry: no corridor inside a cluster, the park at the cluster's edge, and no built islands in forest.
- Forest grows toward the edge, so the inner city has about 27 % forest and the whole footprint 36 %.
- Cenote shaft, water depth and apron. About one cenote in six is dry.
- Viaduct, causeway and station dimensions. The nearest viaduct is 713 m from the temple.
- Platform, hall, temple, ballcourt and sacred-zone sizes.
- The camera of the six-million aerial.

## Known weaknesses (originals; see the v2 notes after this list)
- **The old core is not in the main aerial.** From 620 m it sits a few degrees under the horizon at 7-13 km, so it does
  not read (city kit section 6 rule). The T'Hó views carry it. A higher camera (1,150 m, tried first) showed the band but
  shrank the towers into specks, and the city read as a low suburb.
- **The tower count is short of canon.** The city-wide generator places about 735 clusters and 5,400 towers against
  canon's 820 and 6,400. Clusters on built islands enclosed by forest were removed on purpose (failure mode d), and the
  top-up pass does not recover all of them. In the frame the density is canon (a cluster every kilometre). Do not quote
  the layout's count.
- **The grid is too regular.** Blocks are clean rings in straight rows, so the model may draw a planned estate. Write
  variety in words: "blocks of different heights and widths, a few small squares and long low halls, laundry and water
  tanks on some roofs".
- **Facades are blank.** There are no windows, no lattice screens, no frieze triangles and no colonnade pillars on the
  towers. Paste the city kit's tower sentence (section 9) and the far-identity marks (section 6). The turquoise or achiote
  line under each roof screen and the dark hammock stripes are drawn as flat colour, and a model may copy them as painted
  stripes. Say "a storey-high turquoise and achiote frieze band" and "one dark open double-height floor cut straight across
  the full width of every face like a missing slice".
- **The marks in courts and on roofs are ambiguous.** The grey octagonal drums in the courts are the ONE bare tree per court,
  not tanks. Write "one bare grey ceiba or ramón in each court". The rows of grey dashes on roofs are solar panels. The
  small white cubes are water tanks.
- **Cenotes:** the shaft is drawn as a black disc with a bright rim halo. Write "black water metres down inside a broken
  pale rock ring" (never turquoise, no pools).
- **The forest is a flat grey-straw texture with no tree heights.** Write "bare grey and straw dry forest, never green".
  Corridors can still look like broad fields from above. One corridor in `maya_tho_platform` points at the camera; its
  edges waver, but it could still be drawn as a strip park.
- **No vehicles, people or trains.** Add them in words: trains centred on their deck, both rails visible, no wires;
  tankers and tricycles on the causeways; people as specks.
- **Light:** the main aerial is morning with the sun behind the camera (as the canon V1), so the faces are front-lit and the
  cast shadows mostly hidden. The platform views are early morning from the east. `atlas_above_p8` asks for white noon, and
  dusk jobs must state their own light.
- **Small parts:** the platform's top surface is left plain, so say "the pale plastered top of the platform, empty but for
  the hall and the temple". The temple stair, hall pillars and ballcourt rings are only a few pixels, so give them in words.
  The station halls on the viaducts are simple boxes. In `maya_tho_platform` several lines meet near the right edge and can
  read as a rail yard. Crop or say "two viaducts crossing".
- These layouts are reference, never output: rule 1 and the ban on code retouches stand.

## Known limits of v2
- (Closed 22 Nov by the city layers above: the fabric is no longer one grid act. The "grid is too regular" note above
  now applies only to the garden-city carpet, which is regular by law.)
- The life layer is sparse on purpose, and in the six-million aerial a person is about one pixel. Vehicles carry the life
  there, and the avenues still look quiet: about one vehicle every 50-70 m. If more bustle is wanted, write it ("busy
  avenues of tricycles and bicycles"). The marks have no wheels, faces or livery triangles. Write those in words.
- City layers (22 Nov): the old lattices are warped rectangles, so lanes bend in steps of one block and every block is
  still a rectangle; real old lanes also narrow and widen along their length. Seams between two old lattices are cut
  back block by block, which leaves a few slightly wide lanes and small triangular squares. The village plazas, wells
  and arcades read only within about 1.5 km. The gas-era wards are only in the haze of these three frames. The 1986
  viaduct stub at T'Hó south is canon but not drawn (no frame sees it).
- The forest canopy is painted on the ground plane, so it has no silhouette or parallax at its edges. Only the cast shadow
  gives its height. The court trees are real 3D clumps.
- The meander and the junction rerouting change the forest raster and three regional routes. Tower count and forest
  share move slightly (739 clusters and about 5,500 towers; 36.1 % forest and parks; 28 % within 10 km). The camera
  and its anchor cluster are unchanged.
- Faces carry only tone, as before: no windows, lattice or frieze triangles. Give facades in words.
