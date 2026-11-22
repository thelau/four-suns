# Maya city kit: Ichkaansiho' 2035 (LOCKED 31 Oct 2026, Maya keeper)

Binding for every Maya prompt from wave r145 on (r145, r146, r147 rebuilt to it). It supersedes the tower wording
"slender terraced garden tower", "straight-shafted", "stacked hammock terraces", "setbacks on two or three sides",
"lattice (solar) crest" and "colonnaded podium" in docs/canon/maya.md (Tower kit, Far skyline, Scale rule), spec.json
world_block and docs/08-prompt-lessons.md. The ideas survive (hammocks, Puuc lattice, the roof comb, the colonnade); the
words that made the renderer draw pagodas, wedding cakes and needles do not. Districts, heights, landmarks and transit
come from canon/maya/city_plan.json; this file turns them into forms and views. Ruling: docs/02-decisions-log.md, 31 Oct.

## 1. Why the towers drift (diagnosis, 31 Oct)
- Cells checked at 800 px (crops of bible/full/maya_*.jpg): anchor, scale_dusk, scale_rush, scale_infra, arch35 p1/p3/p4/p7,
  atlas_above p2/p7/p8, ai p6, atlas_transport p9, digital_1 p8, cities p1, atlas_districts p3/p7. One family of forms:
  (a) PAGODA: a narrow core wrapped in 6-12 projecting planted rings or ledges, each a storey or two apart, narrowing
  upward, topped by a lattice box or lantern; (b) WEDDING CAKE / ziggurat: each floor group stepped back, so the tower is
  a stepped pyramid with planters; (c) NEEDLES: clusters of pencil spires 6-10x taller than wide ("Emerald City"), or
  striped smokestacks; (d) ISOLATION: 5-20 identical towers standing alone in unbroken grey forest, no streets between;
  (e) ORANGE DUSK: a low sun disc in a saturated orange sky behind the skyline.
- Trigger words, in order of weight (all in core_block.txt, the r147 skyline sentence pasted in 15 scenes, the TAIL and
  the template WORLD lines of the old grids):
  1. **"terraced" / "stacked hammock terraces" / "terrace depths" / "setbacks"**: a terrace outside the wall line is a
     ledge; stacked ledges are a pagoda; set back, they are a wedding cake. With "Maya" the model adds the step profile.
  2. **"slender", "straight-shafted"**: read as height-to-width 8:1 and more: needles, chimneys, smokestacks.
  3. **"lattice (solar) crest", "crest"**: drawn as a tall openwork crown, lantern, finial or spire on every tower.
  4. **"pyramid-shaped", "tiered", "spiky", "wedding-cake" in negations** (core block and TAIL, so in all 467 r14x
     prompts): the banned shape is named in every prompt and gets drawn.
  5. **"garden tower" + "dry forest" with nothing about the streets between**: the model plants each tower alone in forest.
     "Garden" also hangs planters on every ledge.
  6. **"podium"**: a base wider than the tower, the first step of the cake.
  7. **"dusk", "evening" skylines with no sun direction**: the model puts the sun in frame.

## 2. The three building types (exact grammar)
Storeys at 3.3 m. Colour shares are across a view, not per building. Heritage source in brackets.

**G1 Garden tower (the only tall type).** About 6,400 in about 820 clusters.
- Plan: a broad rectangle 30-45 m long and 22-30 m deep, round a central open air-court that runs from the first floor to
  the roof (stack ventilation through the heat hours: the courtyard house stood on end; from above, a square dark hole in
  the roof). Height 10-25 storeys (33-83 m). The tower is never more than about twice as tall as its long face is wide,
  never more than three times its short face. Broad, never slender.
- Walls: straight and vertical from the street to the roof on every face. No ledge, ring, step, set-back, overhang or
  planter outside the wall line. Smooth lime stucco: cream (about 60 % of towers), pale grey limestone (20 %), faded
  maize ochre (10 %), faded achiote pink-red (10 %); never a solid turquoise block.
- Ornament (Puuc): one frieze band of solid stepped triangles in turquoise and achiote on cream, about one storey high,
  under the roof; thinner bands at every hammock floor. Deep square window openings in regular rows; on the east and west
  faces pierced stone lattice screens (Puuc lattice) close most openings. No projecting balconies.
- Hammock floors: one or two double-height floors recessed INTO the block across a full face, a dark shaded void with
  hung hammocks, dry potted shrubs, laundry and water jars; the block continues above at the same width. This is where
  people sit in the heat hours; it is the whole of the old "terrace".
- Ground: the tower's own lowest one or two floors are a colonnade of square pillars painted in turquoise and achiote bands
  (Mayapán pillar hall), inside the footprint, flush with the walls above; shop bays with cloth lintel strips, a water
  lamp on the colonnade cornice. Never a base wider than the tower.
- Roof (the roof comb, lowered): flat; a one-storey pierced lattice screen wall around the roof edge, solar panels tilted
  behind it, water tanks, chultun cistern lids, laundry lines; red storm lamps on its corners. Nothing above the screen
  (never above 7 m, Chuburná's trading houses only). No spire, finial, lantern, dome, cupola, pitched roof or roof comb
  standing up like a temple's.
- Wear: dust and rain streaks, patched brighter stucco, faded bands, mixed ages, air-court laundry.

**G2 Courtyard block (the fabric, about 64 % of the built city by area).**
- T'Hó old core: 2-4 storey courtyard houses; everywhere else 3-6 storey perimeter blocks round a shaded court with
  galleries (hammocks on the galleries), a bare ceiba or ramón in the court in the drought.
- Street walls continuous; street fronts are colonnades of banded square pillars; flat roofs with solar panels, cistern
  lids, laundry and a low pierced parapet; cream stucco with turquoise or achiote dado bands and a Puuc frieze at the
  parapet; entrances under stepped triangular corbel arches. No pitched roofs, no round arches, no setbacks.

**G3 Colonnaded hall (every civic, market, transit and works building).**
- 1-3 storeys (up to 14 m), long and low: rows of square pillars painted in bands carry a flat beam roof (Mayapán type);
  a Puuc frieze in the upper wall; pierced lattice clerestory; flat solar roof behind a low pierced parapet; open sides.
- Covers: the platform's colonnaded hall, League council hall (round a sunken square), water court, draw-rights exchange,
  Aquifer Commission house, bean house, K'iwik market halls, Cholul university, wards and clinics, the Itzimná
  interchange (three viaducts pass through it), Tecoh data halls (round the deep cenote), Umán works, Chicxulub
  desalination halls. Never a glass box, dome, drum or stepped mass.

**G4 Arena (stadiums and arenas; added 1 Nov 2026, Maya keeper).** The G3 hall at stadium scale; positions and capacities
in docs/canon/maya.md, "Sport venues".
- Plan: long rectangles, chamfered at the corners if needed (football), or the I-shaped plan of the pitz alley (the Great
  Court: 290 x 200 m, alley 146 x 36 m between sloped stucco side walls 8 m high, one carved stone ring set vertically
  about 6 m up in the middle of each). Never round, oval or a drum.
- Height 34-52 m to the roof edge: always under the 83 m tower cap, lower than the towers round it, never within 500 m of
  the summit temple.
- Outside: two to four storeys of square pillars painted in turquoise and achiote bands (9 m bays) carrying open
  concourses, then pierced Puuc lattice screens to a one-storey stepped-triangle frieze at the roof edge, a low pierced
  roof screen, solar panels on the flat roof. Walls straight; nothing steps back.
- Roof: flat, cantilevered over every seat on steel trusses, or a flat retractable roof of two sliding solar leaves
  (League Stadium); the underside a woven mat of white and turquoise fabric strips. Never a dome, arch, saddle, crown,
  glass skin or tensile mast.
- Inside: steep rectangular stands that fill the frame; LED floodlights in the roof edge; hinged picture-only screens
  under the roof; pitz floor of polished cream lime plaster; grass (football only) straw-coloured in the drought.
- Ground: every forecourt is a metro station on its viaduct; plazas of pale paving; no car parks.

**Viaducts** (transport canon): white lime-stucco deck 12 m up on plain square piers, low parapet with the stepped-triangle
collar band; never round arches. Below the 21 m summit-temple roof, so they may pass the core beyond 500 m.

## 3. Height bands by district (city_plan.json)
| District | What stands there |
|---|---|
| d01 T'Hó (old core, 25 km²) | G2 courtyard houses 2-4 and blocks 3-6, G3 civic halls; NO towers. The summit temple (21 m above the plaza) is the tallest thing; the nearest towers are about 3 km away. |
| d02 K'iwik (markets) | 4-6 storey G2 blocks over G3 market halls; no towers. |
| d03 Chuburná (business) | The tallest G1 clusters, mostly at the 25-storey cap (roof screens about 86 m above the street: 83 m of tower plus the one-storey screen); trading houses in the plainest pale-grey stucco. |
| d04 Itzimná (interchange) | G1 averaging 17 storeys clustered on the stations; the long low Itzimná hall with three viaducts through it. |
| d05 Cholul (university) | G3 halls and 4-6 storey G2 student blocks; the ceiba court; no towers. |
| d06 Temozón (high income, envoy courts) | G1 10-14 storeys spaced wide in walled garden courts; private cisterns. |
| d07 Caucel (middle income) | G1 12-18 in clusters round the cenote parks. |
| d08 Kanasín (densest, low income) | G1 20-25, close-set (40-60 m apart), laundry in every hammock floor, tap walls below. |
| d09 Umán (industry) | Long low G3 works halls under G1 10-18 clusters; the aguada; the freight gate. |
| d10 Tecoh (dry edge) | The last G1, 10-14, then milpa; data halls round the deep cenote. |
| d11 Komchén-Dzibilchaltún | G1 10-18 strung along the north sakbej; the Dzibilchaltún mounds are a forest park, never a temple. |
| d12 Chicxulub (harbour) | Low G3 harbour and desalination halls, G1 6-8 clusters; the 6 km pier; salt pans. |

## 4. How the city meets the dry forest (the garden-city rule)
- 36 % of the 1,000 km² stays forest or cenote park; 64 % is built. Forest lies in three places only: (1) corridors
  300-800 m wide between district fingers and some clusters; (2) a cenote park that every cluster faces; (3) the milpa,
  henequen and Chaak-share forest beyond the edge (Tecoh, the north corridor).
- A cluster is 6-10 towers, 50-120 m apart, round a station or a cenote park, with G2 courtyard blocks filling every gap
  between them; clusters about 0.8-1 km apart. Towers ALWAYS rise out of continuous low courtyard streets; never out of
  forest, scrub or open plain; never one alone.
- From a roof or a drone: a pale carpet of flat roofs, laundry and solar panels; tower clusters of mixed heights rising
  from it every kilometre to the horizon; bands of bare grey and straw forest and dark round cenote holes with pale rings
  between them; white viaducts across all of it. In the drought the forest is bare grey and straw, never green.

## 5. Landmarks (fixed positions; km from the T'Hó platform, x east, y north; from city_plan.json)
| # | Landmark | Position | Form |
|---|---|---|---|
| L1 | T'Hó sacred zone (the ONE sacred zone) | 0, 0 | Broad stucco platform 8 m high; the long colonnaded hall of banded square pillars along its SOUTH front; ONE small summit temple on a 9 m stepped base, set back on top, painted turquoise and achiote (roof 21 m above the plaza); a pale paving line at its edge where awnings and posts stop. The only stepped form in the city. |
| L2 | Ballcourt of the rain match | +0.15, -0.15 | Two parallel sloped stucco walls with two stone rings, east of the platform. |
| L3 | Civic plaza and civic halls | 0, +0.5 | Plaza for state receptions north of the platform; council hall, water court, draw-rights exchange, Commission house, bean house round it (all G3, 10-15 m). |
| L4 | T'Hó pump-gallery cenote | -0.9, +0.4 | Round shaft, water dark 8 m down, pale ring; pump house. |
| L5 | K'iwik market halls | +4, -0.7 | Long low G3 halls under 4-6 storey blocks. |
| L6 | Itzimná interchange | +0.9, +4.2 | Long low limestone hall, lattice clerestories, solar roof; three viaducts pass through it, open at both ends; G1 clusters (~17 storeys) round it. |
| L7 | Chuburná trading-house cluster | -3.6, +5.2 | The tallest cluster (25 storeys), pale grey. |
| L8 | Caucel great cenote park | -10.3, +2.6 | 120 m cenote, evening rim terrace, G1 12-18 round it. |
| L9 | Kanasín tap walls and towers | +8, -4.5 | Close-set G1 20-25. |
| L10 | Umán works and aguada | -10, -7 | Long low halls; the lime-lined aguada basin. |
| L11 | Tecoh data halls | +15, -24 | Low halls round a deep cenote; the city edge. |
| L12 | Chicxulub harbour and desalination | +2, +36 | Pier 6 km out; desalination and wastewater halls; salt pans. Never in a capital skyline (35 km). |
| L13 | The Great Court (pitz, 80,000) | +3.4, +5.9 | G4, I-shaped, 46 m; Sodzil station on its forecourt. |
| L14 | The League Stadium (football and athletics, 64,000) | -7.6, -4.9 | G4, retractable flat roof, 52 m; Umán north station. |
| L15 | The Mat Arena (indoor, 20,000) | +6.8, -2.6 | G4 hall, 34 m; Kanasín north station. |
| L16 | Xoclán velodrome (6,500) | -6.0, +2.0 | Long low G3 hall. |
| L17 | Chicxulub race grandstand and ball ground | coast | Low covered stands on the shore; never in a capital skyline. |
The horizon is dead flat in every direction (Puuc hills are 90 km south, never in view).

## 6. The skyline from three fixed viewpoints
Every skyline frame of the capital is one of these or lies between two of them; elements keep their order.

**V1 Anchor view: from a market-hall roof about 1 km east of the platform, looking west, morning (sun behind the
camera), pale haze or dust-brown overcast.** Foreground: the market roof, a tap wall, stalls. Mid-ground: the low flat
roofs of the old core (2-6 storeys, laundry, solar panels, cistern lids) with the broad pale platform, its colonnade and
the small summit temple near the centre, the tallest thing in the near city. About 2 km off, a white viaduct crosses the
view on square piers. Beyond, from about 3 km: on the LEFT the Umán clusters (10-18) over long low works halls; in the
CENTRE the Caucel clusters (12-18) round their cenote parks; on the RIGHT the tallest pale Chuburná cluster (25); grey
forest bands between; dead-flat horizon. No tower stands between the camera and the platform.

**V2 Dusk and night skyline: from the rim of the Caucel great cenote park looking east.** The sun sets behind the camera,
so the towers are lit warm-grey on their west faces under a cool blue sky with a thin pale amber band low; the sun is
never in frame. Foreground: the cenote rim and the Caucel cluster (12-18). Left of centre, about 7 km off: the tallest
Chuburná cluster. Centre: the Itzimná clusters (about 17) with the L2 viaduct running from near the camera towards them,
and the Yax ring viaduct crossing the whole view about 3.5 km out. Centre-right: a long LOW gap (the old core; the platform
is too small to read at 10 km and is not drawn). Right, far on the horizon: the dense Kanasín belt (20-25). At night:
scattered warm windows to the horizon, lit trains on the viaducts, forest bands and cenote parks dark, red storm lamps
on the roof screens only on storm nights.

**V3 Sacred-zone view: from the south forecourt at the pale paving line, looking north, morning.** The platform fills the
centre: the long colonnaded hall of banded square pillars along its front, the small summit temple on its stepped base
set back on top; the ballcourt on the right; low courtyard houses and civic colonnades on the left and behind. Behind the
temple only low flat roofs and pale sky; no tower in this frame (the civic halls 500 m behind hide the Itzimná clusters
4 km off).

**Far identity (17 Nov 2026, Maya keeper, r153).** "Every tower near or far" plus "fading into haze" renders the far city
as an anonymous beige slab suburb: the renderer gets nothing it can draw at rice-grain size. Ichkaansiho' is recognised
from a drone or a high roof by these marks; name them in every aerial or skyline scene: (1) broad squat blocks forming an
even low skyline (the 86 m ceiling; nothing pokes up); (2) a dark horizontal stripe across the middle of each block (the
hammock floor); (3) a turquoise line under a pale pierced roof screen; (4) from above, a dark square air-court hole in every
roof; (5) cream, pale grey and ochre with one tower in ten faded achiote pink. The fabric between is hollow-square courtyard
blocks round shaded courts with one bare tree each; a dark cenote with a pale rim lies by every cluster; the old core is a
tower-free low band. Near towers get plan, storeys and ratio together ("a broad oblong block about 40 m long, 28 m deep,
20 storeys, only twice as tall as its long face"); "roof 40 m across" alone rendered 20 m square shafts at 3.5:1. Ground
under a viaduct is open ("paths passing under it"), or the renderer runs a footpath onto the deck.

**Aerial order and distance (17 Nov 2026, Maya keeper, r153b).** A scene that describes a near cluster first and the
fabric as "round them" renders tower estates on pads in scrub (failure mode d). In every aerial, write the light first,
then the continuous courtyard carpet ("covers two thirds of the ground from the bottom edge to the horizon"), and only then
the near towers "rising out of that carpet". If the sun is behind the camera, also write "out of frame: no sun disc, no
flare". Detail by distance: beyond about 150 m the Puuc frieze is "a storey-high turquoise and achiote frieze band"
(asking for triangles there gives nested sawtooth pyramids), and the hammock floor is "one dark open double-height floor
cut straight across the full width of every face like a missing slice" (two floors were drawn as vertical slot stacks).
Write height as "twenty window rows" and the viaduct deck as "four storeys up". Add "no murals, graffiti or banners" to
poor districts: they are worn but kept, never derelict.
The tower-free old-core band reads only when the camera is within about 4 km of T'Hó or above about 1 km; from
450 m over Kanasín (9 km out) it sits 3 degrees under the horizon, a few pixels of haze, so leave it out of such frames
(r153c, passed A-).

## 7. Other cities (same grammar, lower)
- Chichén: low town of 2-6 storey G2 and G3; a few G1 of at most 12 storeys only outside the sacred zone's sightlines.
- Kusamil: low island town of 3-6 storey stuccoed blocks; at most a few G1 of 8-12 storeys inland, never on the shrine
  promontory or the free-port quays; port halls are G3.
- Nojpetén: dense island temples and 2-5 storey blocks; no towers on the island; G1 only on the lake shore beyond.
- Q'umarkaj (highlands): G1 at most 10 storeys in grey stone and pale stucco among pines and hills (core_block drops the
  flat horizon here); the Tohil temple stands free, nothing on its platform.

## 8. BAN list (skyline and buildings)
Towers wrapped in rings, ledges or planted terraces; towers that taper, step back or narrow upward (pagoda, wedding cake,
ziggurat); towers on a wider base; needle, pencil, spire, chimney or smokestack towers; round, oval or drum towers;
crowns with spires, lanterns, lattice boxes, finials, domes, cupolas, tall roof combs or pitched roofs; glass curtain
walls, grey glass slabs, solid turquoise blocks, brick; projecting balconies; round Roman arches anywhere; towers alone in
forest or on open plain, or clones in a row; any tower in T'Hó, K'iwik or Cholul, or anything over the summit temple within
500 m; any pyramid, stepped temple or platform outside L1 (Dzibilchaltún is forest); hills or mountains in the lowlands;
the sun disc, orange or pink sky in any skyline frame; churches, minarets, lighthouses. Stadiums: round or oval bowls, domes, arches, saddle or crown roofs, glass skins, car parks, ancient stone courts
for the 2035 league (G4 only; the rain-match court is the one ritual court).

## 9. Prompt wording (paste, do not paraphrase)
- **Core block tower line** (canon/maya/core_block.txt, 649 chars in all): "Towers: broad flat-roofed 10-25 storey blocks, walls straight to the street, cream or ochre stucco, turquoise and achiote frieze bands, lattice screens, recessed hammock floors, solar roof screens; clustered amid low courtyard streets."
- **Scene tower sentence** (any frame where towers are prominent): "Every tower in view, near or far, is a broad
  flat-roofed block about twice as tall as it is wide, walls straight from the street to the roof, cream, pale grey or
  faded ochre lime stucco with turquoise and achiote stepped-triangle frieze bands, deep windows with pierced lattice
  screens, one or two dark recessed hammock floors cut into the block, a low pierced roof screen with solar panels;
  10 to 25 storeys of mixed heights, weathered, in clusters rising out of 3-6 storey courtyard streets."
- **Medium form**: "clusters of broad flat-roofed cream stucco towers rising out of low courtyard streets".
- **Short form** in passing: "broad flat-roofed cream towers".
- **Camera on a tower**: "in the shaded recessed hammock floor of a tower" (never "hammock terrace").
- **Old core**: "the low old core of two- to six-storey courtyard houses" (never towers in it).
- **Sacred zone** only in frames about it or in V1; never as boilerplate.
- **Words banned from Maya prompt text** (bans go once in the TAIL, work/fixjobs_tool.py): terrace/terraced for buildings
  (a place is a "roof", "court", "rim", "hammock floor"), setback, stacked (for buildings), tier, slender, shaft (for
  towers; a cenote shaft is fine), crest (say "roof screen"), podium (say "colonnaded ground floor"), garden tower (say
  "tower"; "garden" hangs planters on every ledge), spire, spiky, needle, pagoda, ziggurat, wedding-cake, loggia,
  balcony, and "pyramid"/"stepped" except for Chichén's K'uk'ulkan pyramid, the summit temple's stepped base, other
  cities' sacred zones and "stepped triangles".
- **TAIL tower bans** (work/fixjobs_tool.py, once per prompt): "tapering or ledged towers, glass slabs, lone towers in
  forest, orange sky" (descriptors only; icon nouns such as pyramid, pagoda or spire are not named).
- **Length**: head + core + TAIL take about 1,440 characters; keep a Maya scene under about 960 so the prompt stays under 2,400.

## 10. Reference sheet
`city_kit` (9 panels, r147, new image, section Architecture, title "City kit"): G1 whole, G1 base, G1 hammock floor and
roof, G2 courtyard block, G3 colonnaded hall, a cluster in its fabric from the air, V3 sacred zone, V1 anchor view, V2 dusk
skyline. Once rendered and approved, attach it as an extra reference image to every capital skyline prompt.

## 11. Aerial layout dimensions (22 Nov 2026, Maya keeper; ruled while building the code-drawn layouts)
Numbers the kit left open, fixed for work/maya_aerial_ref/build_layout.py (dimension table in its docstring) and for every
aerial or skyline prompt from now on. Datum: street and plaza = 0 = 9 m above sea level (city_plan "centre").
- **Old conflict closed.** "Summit temple roof about 30 m" (atlas ch. 1-4, docs/canon/maya.md) is metres ABOVE SEA LEVEL;
  it is 21 m above the plaza (city_plan sacred_zone and landmarks). Write 21 m (or "about twice the old-core roofs") in prompts.
- **G2 carpet.** Street-grid cells of 66-96 m (Kanasín 70-90, Temozón 80-110); streets 11 m, every fifth an avenue of 20 m;
  perimeter ring 12-14 m deep round a court 30-58 m across with one bare tree; lots step at most one storey inside a block;
  about one cell in 25 is a small paved square with one tree, one in 25 a long low G3 hall. Each district's grid runs along
  its radial sakbe (the bearing of the district from T'Hó); T'Hó is cardinal. Grid seams fall in forest corridors or in a
  40 m ring avenue at the old-core edge (about 2.8 km out).
- **T'Hó.** Cells 50-68 m; seven in ten are split into four to six courtyard houses of 2-4 storeys round patios of 8-14 m,
  the rest are 3-6 storey blocks. No tower inside 2.8 km of the platform.
- **G1 tower details.** Air court square, side one third of the short face (7-10 m). Hammock floor recessed 4 m into BOTH
  long faces for their full width; the short end walls run straight through it, so the outline never narrows (a recess on all
  four faces reads as a waist, then as stacked boxes). One hammock floor at about 55 % of the height; a second at about 80 %
  from 18 storeys. Layout margin against slender reads: long face at least H/1.9, short face at least H/2.6 where the plot
  allows (canon limits 2x and 3x stand).
- **Clusters and forest.** Cluster centres on a jittered grid about 0.92 km apart; no forest corridor within 280 m of a
  cluster centre; each cluster's cenote park (disc r 100-150 m) sits 400-470 m from its centre, at the edge of the cluster,
  never inside it. A built patch under 2 km2 enclosed by forest becomes forest (no tower estate on an island). Forest bands
  grow with distance from T'Hó: about 27 % forest within 10 km, the rest of the canon 36 % in the outer districts (Tecoh and
  the Komchén corridor most). Corridors 300-800 m wide with wavering edges (a ruled strip reads as an airfield).
- **Cenotes in 2035.** Shaft radius 18-60 m; water 5-10 m below the rim (named ones from city_plan water); pale limestone
  apron to about 1.8 shaft radii; about one cluster cenote in six dry to a rubble floor. In the drought (22 Nov 2026, layout
  v2): the opening is broken, never a clean disc, and its lip may overhang the shaft; the apron is broken pale rock (1.8 r
  is its outer limit, never a smooth halo); a pale bleached band of old water levels runs 2-4 m above the low dark water;
  a rubble cone shows in about half. Each cluster cenote has a pump house at the apron edge, a footpath of tanker width
  through the park, and a metered tap wall where the path meets the street.
- **Sakbej.** Rail level 12 m, deck slab 10.3-12 m, deck 11 m wide, parapets to 13.1 m, square piers 2.6 m every 32 m;
  stations are halls 150 x 26 m on the deck, roof 19 m. The raised causeway road (white, 16 m wide, 0.9 m high) runs 22 m to
  the right of each viaduct axis; an 80 m strip along each line carries no building. Nearest viaduct to the summit temple:
  713 m (clear of the 500 m rule). Junctions (22 Nov 2026): a line that leaves a station within about 15 degrees of another
  line runs through on that line's deck to its next station and branches there (R2 runs on the L1 deck from T'Hó civic
  to T'Hó south, then turns for Tecoh gate); one causeway road serves a shared corridor. Two decks and roads side by side
  in a long V read as a rail yard. Each station has a stair-and-lift house at both ends, beside the deck
  on the side away from the causeway, 12 m high, under the hall roof line.
- **Sacred zone L1.** Paving line 600 x 440 m (city_plan polygon), a pale line 2 m wide at its edge. Platform 300 x 260 m
  (x -150..150, y -150..110 from the zone centre), 8 m, 1 m batter. Colonnaded hall ON the platform top along its south edge,
  240 x 22 m, square pillars 1.4 m every 6 m in achiote, cream and turquoise bands, roof 14 m above the plaza (the city_plan
  landmark height); a stair 30 m wide in front of it. Summit temple base set back north (centre +40, +45), three 3 m stages
  from 48 x 40 to 32 x 24 m, stair 8 m wide on its south face; temple house 18 x 8 m, achiote walls, turquoise frieze, flat
  roof at 21 m. Ballcourt east (centre +200, -100): two sloped walls 46 m long, 7 m high, alley 10 m.
- **The six-million aerial (camera ruled).** An elevated V1: 620 m above Kanasín, about 11 km east-south-east of T'Hó,
  looking WNW (287 degrees), 12.5 degrees down, 60 degree field; a Kanasín cluster 1.6 km ahead in the lower third, the
  carpet from the bottom edge, the city to the haze. Sun from 100 degrees, 34 degrees up, behind the left shoulder. From this
  height the old-core band is too low to read (section 6 rule); the T'Hó views carry it.
