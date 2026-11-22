# Ichkaansiho' code-drawn reference layouts (22 Nov 2026, Maya keeper)

These are matte layouts of masses and heights for the Maya League capital. No image model was used: renders are paused. They
are made by `build_layout.py` (numpy + Pillow; `python build_layout.py [view ...] [--ss 2]`, about 3 minutes for all
three). Each one is a real pinhole camera with a true horizon. They use a z-buffer, one sun per view with cast shadows,
and haze by distance. They were rendered at 2x and shrunk to 3840 x 2160. There are no outlines, no text, no people, no
vehicles and no facade detail.

All sizes come from one dimension table in the script's docstring. The districts, landmarks, cenotes and metro lines are
read from `canon/maya/city_plan.json`. The numbers canon had left open were ruled on 22 Nov 2026 and written into
`canon/maya/city_kit.md` section 11.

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

## Known weaknesses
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
