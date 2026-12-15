# Inca city kit: Qosqo 2035 (LOCKED 31 Oct 2026, Inca keeper)

Binding for every Inca prompt that shows Qosqo's buildings or skyline, from the queued waves r145, r146 and r147 on.
It supersedes the prompt words "battered", "stacked kancha / kancha stacks / stacked courts", "terrace gardens (on the
setbacks)", "setbacks", "shafts", "stepped courts", "flat or very low bronze lid / very low matte bronze roof" and
"glass infill" wherever they describe 2035 buildings (docs/canon/inca.md world_block, scale rule and aerial rule,
canon/inca/spec.json world_block, docs/08-prompt-lessons.md Inca lines, atlas_ch1-4 entry 4). The ideas survive (the
Inca lean, the kancha court, terrace farming, bronze roofs); the words that made the renderer draw tapering towers,
fortresses and hill towns do not. Source data: canon/inca/city_plan.json (districts, heights, landmarks, transit).
Ruling logged in docs/02-decisions-log.md (31 Oct 2026, Inca city kit). Audit: reviews/citykit_audit_inca.json.

## 1. Why Qosqo drifts (diagnosis, 31 Oct, cells read at 640-1280 px)
Cells: anchor, scale_infra, scale_dusk, scale_rush, atlas_above 4/6/7/8/9 (p3, the dusk aerial, is the one cell already on the kit), atlas_districts 1/2/5/6/8, arch35 4/6/8/9,
context 1/2/4/5/6/7, interiors 1/4, vehicles 2/7/8, ai 8, religion 2/5/6/7, governance 3/7, economy 6, food 2/6,
atlas_people 6/9, atlas_daynight 2/4, atlas_defence 2/5/7/9, atlas_leisure 3/8, display_1 1/7, display_2 6/9,
digital_2 1/3/5/6/7, geo_1 7, geo_2 3. Five drift forms, with the words that cause them:
1. **Tapering, stepped and pyramid-capped towers** (truncated pyramids, obelisks, wedding cakes; the anchor, scale_infra,
   atlas_above 8, districts 2/5/6, digital_2). Words: **"battered"** (a 5-degree wall lean on a 60 m block is a taper, so
   every tower becomes an obelisk or a truncated pyramid), **"stacked kancha" / "kancha stacks" / "stacked courts"**
   (boxes piled smaller and smaller), **"terrace gardens on the setbacks", "stepped courts", "terraced"** (wedding cakes
   and hill towns), **"shafts"**, and the r145 review line "a broad squat block with three setbacks".
2. **Fortress keeps** (windowless stone towers, flat crenellated tops, people on parapets: the anchor, arch35 4, context 4,
   vehicles 8, display_1, atlas_daynight 2/4, atlas_leisure 3). Words: "fitted andesite" + "towers" with no windows named,
   "huge fitted boulders" and "zigzag" leaking from Saqsaywaman into the city, "Defence House"-style walls.
3. **Our-world Cusco brick sprawl** on the hillsides (scale_rush, context 1, interiors 1/4, vehicles 2, ai 8, religion 2,
   districts 8, atlas_people 6). Cause: the slopes are never described, so "Qosqo valley" + "hillside" paints today's
   Cusco; the negations "no brick sprawl", "no small red-brick houses" do not replace it. The slope must be stated.
4. **Glass and concrete towers** (districts 1 in the puma core, atlas_above 7 slab blocks). Words: "glass infill",
   "trapezoid glass windows", "business district", "office towers", and towers named in core scenes with no height cap.
5. **Pitched, hipped, gabled or thatched roofs and gold caps** (arch35 9, food 2/6, governance 3/7, religion 5/6/7,
   economy 6, arch_t2 8). Words: "very low (matte) bronze roof/lid" (drawn as a hipped cap), "thatched heritage halls"
   in post-1900 frames, the qollqa lesson "gabled thatch or dark-metal roofs", "one thin gold band" drifting from the
   Qorikancha onto towers. Also "stone towers" for gondola supports and bare "pylons" (lattice masts, needle spires).

## 2. The building types (exact grammar; T5 venues added 1 Nov 2026)
Storeys at 3.3 m. Shares are across a view, not per building.

**T1 Sky kancha tower (hanaq kancha).** Housing and work towers; the only tall type.
- Plan: square or slightly oblong, 30-45 m a side (one kancha's footprint). Height 6-20 storeys (20-66 m) by district
  (section 3). Height:width 1:1 to 2:1, never above 2.5:1: broad, never slim, never a needle.
- Walls: **vertical from the street to the roof**, one straight prism. The Inca lean survives only in the trapezoid
  openings and in the stone foot, whose lean is under 1 in 20 and invisible beyond the street. No taper, step, ledge or
  podium wider than the tower.
- Foot: the lowest two floors of polygonal pillowed andesite with sunken joints, flush with the walls above; a double-jamb
  trapezoid gateway with a flat stone lintel; stone benches; sometimes a flat folk-painted mural of work.
- Body: coursed grey andesite in irregular course heights (never a grid of square tiles); about one tower in three has
  its upper floors in ochre, rust or red clay plaster between thin stone bands; a few in grey-pink andesite.
- Openings: deep trapezoid windows (narrower at the top) in regular rows on **every floor**, bronze frames set deep in
  the wall; no glass walls, no balconies, no round arches. A tower always reads as inhabited (lit windows at night).
- Sky courts: the kancha made visible. Every 4-6 floors one double-height court open on one face, with queñua or q'olle
  trees, laundry and a stone parapet; the block continues above at the same width. Inside: a court well open to the sky,
  one-room houses facing it. Gondola stations sit in a sky court or on a roof.
- Crown: a flat roof garden behind a low plain parapet: trees, potato and quinoa beds, solar panels, water tanks,
  laundry; at most a flat matte bronze roof plate shading part of it. Nothing above tree height: no crenellations,
  caps, spires, masts, domes or gold.
- Ornament: one band of 6-8 separate tocapu cells at one level on about one tower in three; cumbi hangings only on bronze
  rails along the stone foot (first two floors), never down a tower face or on poles.
- Wear: light and even; Qosqo is kept up as a mit'a duty and never reads abandoned. Variation lives BETWEEN towers
  (window rhythm, plaster colour, height), never inside one facade. In prompts write "clean well-kept stone, crisp
  window rows"; never "weathered", "lichen", "uneven courses", "rain streaks" or "mixed ages" (r153c drew a
  derelict estate of square tiles, random holes and gold flecks, 17 Nov 2026).
- Placement: towers stand in continuous T2 fabric, 40-80 m apart along straight sightline avenues, with open gaps where
  a ceque line (bronze studs) passes; never alone on a slope, a ridge or in a field (except district 12 clusters).

**T2 Kancha and kallanka (the low fabric).**
- *The 1532 core (district 1, the puma):* two storeys, never above 8 m. Long kancha compounds of fitted polygonal and
  ashlar walls (Hatun Rumiyoq), trapezoid double-jamb gateways, narrow walk-only lanes with stone water channels (the
  puma body; the kancha town round it, also d1 and also two storeys, is clay plaster over a fitted base: section 9). 2035
  roofs are flat and planted behind a low parapet; steep straw thatch appears only in pre-1900 panels. No towers, glass
  or concrete anywhere in the core.
- *Court blocks (the fabric between towers):* 3-8 storeys, perimeter blocks round a planted court, continuous street
  walls of grey stone or ochre plaster, trapezoid windows, flat roof gardens, workshops and stalls on the ground floor.
- *Kallanka halls:* 1-3 storeys, long (60-200 m) and low; a row of tall trapezoid doorways or square stone pillars
  carrying flat stone lintels; a flat planted roof or a flat matte bronze roof plate behind a parapet. Council and
  court halls, markets, dining halls, schools, clinics, works and stations (Wanchaq interchange: one long low andesite
  hall open at both ends, the gondola station on its roof). Never a barn, shed, church nave or glass pavilion.

**T3 Contour rows (the carved hill districts) and rock-cut halls.**
- On the lesser hills, below the 3,750 m line only: long two- to five-storey stone rows that follow the contour lines,
  each row a separate building with a flat roof garden, the rows separated by green farm terraces, paths and q'olle.
  From afar: thin horizontal grey lines across a green lower slope, the tawny upper slope bare above. Never one stepped
  mass, never a hill town of stacked boxes, never a tower on a slope.
- Rock-cut halls: tall trapezoid portals in a clean-cut rock face with a flat stone lintel (Hall of the Great Quipu,
  cavern clubs, the 1930s carved halls); the hill above stays whole.
- Gondola upper stations: a short flat-roofed stone hall at the top row, below the terrace line.

**T4 Qollqa rows (storehouses).**
- Heritage rows (Qayra hill, pre-1900): round fieldstone storehouses with low conical straw thatch, in rows on the
  contour.
- New rows: identical small square fitted-stone storehouses in long rows along the contour, each with a flat matte
  bronze roof plate that overhangs slightly, a small trapezoid door, cord tags; a narrow freight track and the freight
  ropeway's long stone top hall. Never gabled barns or sheds, never thatch on new rows.

**T5 Venues (stadiums and arenas; ruling 1 Nov 2026, docs/canon/inca.md "Sport venues").**
- Scale: the largest 2035 class (Larapa 82,000, Wanchaq 64,000, arena 20,000; Rimaq 92,000). Height 30-45 m, always below the
  towers round them; broad and low, never a tower or a landmark spire.
- Outside: a polygonal andesite foot 8-12 m high with trapezoid gateways under flat stone lintels; above it matte bronze
  louvre plates in vertical rows with trapezoid openings; one band of a few large tocapu cells at the foot; vertical walls.
- Inside: steep steel stands of individual seats in navy, green, red and ochre sectors; tens of thousands of people.
- Roof: a spoked-wheel cable roof (bronze-clad compression ring on slim square stone-clad columns, radial steel cables, an
  inner tension ring, a woven cream glass-fibre membrane), flat or gently dished, over every seat; open over the field at
  Larapa, sliding flat panels at the Wanchaq ball stadium, a flat truss roof on the arena and velodrome; floodlights in the
  inner ring pointing down; woven-light screens hung under the roof. Never a dome.
- Rimaq: the same structure with a rammed-earth outer wall carrying Chimú-derived reliefs and a flat solar shade canopy.

**Supports.** Gondolas: cabins hang beneath one sagging haul rope carried by slim square stone-clad pylons with a bronze
sheave head, shorter than the towers, never lattice, never on a ridgeline. Rail: viaducts of flat lintel beams on
corbelled andesite piers; stations are T2 kallanka halls. Airship masts stand only outside the city (Anta plain).

## 3. Height bands by district (canon/inca/city_plan.json)
| District | What stands there |
|---|---|
| d1 Hanan and Hurin Qosqo (puma core) | T2 core at 2 storeys (cap 8 m); plazas Haukaypata and Kusipata; the Qorikancha; NO towers. |
| d2 Saqsaywaman and Qolqampata | T2 panaca courts 3-5 storeys (cap 18 m) in deep gardens below the Saqsaywaman park; no towers. |
| d3 Toqokachi and the Yachaywasi (NE slope) | T3 contour rows and Yachaywasi pillared halls 6-10 storeys; embassy compounds (T2) on the lower slope. |
| d4 Karmenqa and the north-west rim | T1 6-12 at the slope foot round the rack terminus; T3 contour rows up to the 3,750 m line. |
| d5 Kayaukachi and Chakillchaka (SW slope) | T1 8-14 among T2. |
| d6 Wanchaq | T1 18-20, the tallest cluster; Wanchaq interchange (T2 kallanka); the sports park on the Wanchaq flat (T5: ball stadium, arena, velodrome); embassy quarter on its northern slope; Defence House on the spur to the south. |
| d7 Rimaqpampa and the Huatanay channel | T1 10-14 in a continuous row on the stone channel; market square; flat stone footbridges. |
| d8 Larapa (north bank) | T1 18-20, close-set, plainest and densest (laundry in every sky court); the Larapa National Stadium (T5, 82,000). |
| d9 Qayra | T1 6-12 among freight yards; T4 qollqa rows on the hill; Hall of the Great Quipu (T3) in the lesser hill. |
| d10 Huancaro and Ch'oqo (SW side valleys) | T1 8-14 along tram spurs, T3 rows above. |
| d11 Tipón and Saylla | T1 10-14 round the protected Tipón water gardens, which stay farmland. |
| d12 Huacarpay and the Rumiqolqa edge | T1 clusters 6-14 with ayllu fields between them, ending at the reed lake and the Rumiqolqa gate wall. |
Valley rule: the floor is built wall to wall from Karmenqa to Saylla (35 km of rail); nothing above the 3,750 m line or
on a ridgeline; no light on any apu at night; status shows as floor space and garden, never height.

## 4. Landmarks (fixed positions; km from the Haukaypata ushnu, x east, y north)
| # | Landmark | Position | Form |
|---|---|---|---|
| L1 | Qorikancha (the ONE sacred zone) | +0.4, -0.3 | Walled compound about 200 m long: halls of fitted grey ashlar round an inner court, the curved west wall, flat matte bronze roofs edged by ONE thin gold band; its maize garden terraces below to the south-west. Low (9 m): never a tower, never stepped, never a pyramid. |
| L2 | Haukaypata and its ushnu | 0, 0 | Great open plaza, city datum 3,399 m; the ushnu is a knee-high square stone dais of two low steps with a libation basin. Kusipata (second plaza) just west across the Saphy channel. |
| L3 | Hatunkancha (Council of the Four Quarters), Kasana audience hall, Hatun Rumiyoq lane | +0.2,-0.1 / -0.1,+0.1 / +0.3,+0.1 | T2 core halls, 8-10 m; the twelve-angled stone lane. |
| L4 | Saqsaywaman | -0.4, +0.8 | Three zigzag walls of huge fitted boulders on the hill above the core, the open lawn north of them; a park, nothing built on it, no towers. |
| L5 | Yachaywasi | +0.9, +0.4 | Pillared kallanka halls in contour rows up the NE slope (24 m). |
| L6 | Karmenqa terminus | -1.5, +0.5 | Rack-railway terminus hall (T2) with the altitude clinic; rack line climbs NW on a stone ledge to a trapezoid portal. |
| L7 | Wanchaq interchange and towers | +3.2, -1.9 | One long low andesite hall open at both ends, four trunk lines, gondola station on its roof; the 18-20 storey cluster round it. |
| L8 | Defence House | +2.2, -3.3 | Long flat-roofed hall on a low spur behind three zigzag walls (the only Saqsaywaman echo in the city). |
| L9 | Larapa National Stadium | +7.7, -0.8 | 82,000-seat athletics bowl (T5), spoked-wheel cable roof with a woven cream membrane over every seat, open over the track; 44 m high, below the 18-20 storey north-bank towers round it. Never open stone stands. |
| L10 | Hall of the Great Quipu / Qayra qollqa | +9.0, -5.0 / +10.8, -5.0 | Rock-cut trapezoid portal in a lesser hill; T4 rows on the hill beside it; freight ropeway from the yards (+10.5, -3.9). |
| L11 | Tipón water gardens | +21.2, -6.0 | Inca terraces and channels, farmed; no buildings on them. |
| L12 | Rumiqolqa gate, Piquillaqta, Huacarpay lake | +31, -11.5 | Wari gate wall at the valley neck; reed lake; the city ends. |
| L13 | Wanakawri | +4.8, -6.8 | Bare huaca hill on the southern rim (3,900 m), unbuilt, unlit. |
| L14 | Pachatusan | +19.3, +3.2 | Apu (4,842 m) above the down-valley districts, untouched. |
| L15 | Ausangate | bearing 110 deg, 87 km | Great glacier massif on the far south-east horizon, seen down the valley from the higher slopes. |
| L16 | Salkantay | bearing 288 deg, 65 km | Glacier peak on the north-west horizon, beyond the Anta plain. |
| L17 | Airship mast | -18, +4.9 (Anta plain) | Stone mast with bare bronze tip, outside the city. |
| L18 | Wanchaq Ball Stadium | +4.4, -2.25 | 64,000 seats (T5), rectangular, four steep stands, flat bronze-clad roof frame with sliding panels; on the Wanchaq flat 1 km from the interchange. |
| L19 | Wanchaq Arena | +5.1, -2.6 | 20,000 seats (T5), broad square block 150 x 130 m, 38 m high, vertical walls, flat planted and solar roof. |
| L20 | Wanchaq Velodrome | +4.2, -2.7 | 6,000 seats (T5), low flat-roofed hall round a 250 m banked track. |
| L21 | Anta Circuit | -14.7, +5.4 (Anta plain) | 5.2 km road circuit with a 40,000-seat flat-roofed grandstand, outside the city near the airship mast. |

## 5. The skyline from three fixed viewpoints
Every skyline frame of Qosqo is one of these or lies between two of them; elements keep their order.

**V1 Down-valley: from the top of Saqsaywaman hill (~3,650 m), looking east-south-east down the Huatanay valley.**
Foreground right, close below: the low grey puma core of two-storey courts with flat planted roofs and the open
Haukaypata plaza (1 km), the Qorikancha's long flat bronze roof line with its thin gold band just beyond it (1.5 km).
From the core's edge outward the valley floor fills wall to wall with T1 towers: the 18-20 storey Wanchaq cluster right
of centre (4.5 km), then towers receding down the straight valley into haze for 20 km, Larapa's close-set towers left of
centre. Left: the north-east slope with the Yachaywasi halls and contour rows low down, bare tawny slope and ridge
above. Right horizon: the southern rim with the bare Wanakawri hill. On the horizon left of centre, down the valley
gap, the white Ausangate massif. Pachatusan just off the left edge.

**V2 Across the valley: from the southern rim above Ch'oqo (~3,700 m), looking north-north-east (the telephoto view).**
Foreground: the south slope's contour rows and green farm terraces. Left of centre: the low grey core with Saqsaywaman's
zigzag walls on the green hill directly above it and the Qorikancha's bronze roofs at the core's south edge. Centre and
right: the valley floor packed with T1 towers, the tallest Wanchaq cluster centre-right with the long interchange hall,
the Defence House spur nearer; far right, the Larapa towers and the broad cream ring of the National Stadium roof fading into haze; the Wanchaq sports park's flat roofs just beyond the interchange. Behind: the north-east
slope with contour rows below the line and the bare tawny north rim above; high on the right, Pachatusan. No snow peak
in the frame (Salkantay lies far off to the left, outside it).

**V3 Street level: from Haukaypata, looking south-east.**
Foreground: the open plaza and the knee-high ushnu; two-storey grey kancha walls with trapezoid doorways on both sides,
flat planted roofs. Ahead, over the low roofs, the Qorikancha's flat bronze roof line with one thin gold band. Beyond the
core's edge, 2-4 km away, the first T1 towers of Rimaqpampa and Wanchaq rise as a broad grey wall with rows of windows,
well below the line of the southern rim; on that rim, right of centre, the bare Wanakawri hill. No snow peaks (the rim
hides them), no towers inside the core.

## 6. BAN list (skyline and buildings)
Tapering, leaning or battered towers; truncated pyramids, obelisks, pyramid or pointed caps; stepped, tiered,
terraced or wedding-cake towers; towers with setbacks or podiums wider than the tower; slim needle towers; windowless
towers, keeps, crenellations, castle or fortress silhouettes (outside Saqsaywaman and the Defence House walls); towers in
the puma core or on any slope, ridge or field; hill towns of stacked boxes; glass curtain walls, glass pavilions and
concrete slab blocks; red-brick or unplastered hillside houses (our-world Cusco); pitched, gabled, hipped, steep or tiled
roofs and thatch on any post-1900 building (heritage qollqa rows only); domes, spires, belfries, church or colonial
shapes, round arches; gold on anything but the Qorikancha's one band; cloth hangings or banners down tower faces;
lattice pylons and masts, cranes and chimneys on the skyline; anything built or lit on an apu; venues as stone ruins,
antique amphitheatres, stepped stone tiers, colosseum arcades or domes, and small or empty venues (1 Nov 2026).

## 7. Prompt wording (paste, do not paraphrase)
- **Core block line** (canon/inca/core_block.txt, 650 chars in all): "Qosqo: broad square grey-stone blocks, vertical
  walls, trapezoid windows, flat roof gardens; bare upper slopes."
- **Tower sentence** (any frame where towers are prominent, about 330 chars): "Every tower in view is a broad square
  block of fitted grey stone about half as wide as it is tall, walls vertical from the street to a flat roof garden;
  rows of deep trapezoid windows on every floor; an open court with trees cut into one face every few floors; some
  upper floors in ochre or rust clay plaster; mixed heights; clean well-kept stone."
- **Short form** in passing: "broad square grey-stone towers with flat roof gardens" (never "battered", "stacked",
  "shafts", "lids").
- **Slopes** (any frame showing a hillside): "the lower slopes carry long low stone rows along the contours between
  green farm terraces; the upper slopes and ridges are bare tawny grass".
- **Core**: "the low puma core of two-storey grey stone courts with flat planted roofs, no towers in it".
- **Qorikancha** only in frames that contain it: "the Qorikancha, a long low walled compound of fitted grey ashlar halls
  with a curved west wall and flat matte bronze roofs edged by one thin gold band". From above (aerials, rim views) add
  the plan, kancha grammar: "four separate long rectangular halls round one open paved square court, joined by plain
  walls, a curved wall at the west end only"; never one continuous roof round the court (it renders as a velodrome or
  depot ring), never a planted or overgrown court (17 Nov 2026, r153b). The corners stay open gaps closed by plain low walls, and the curve is ONE SHORT
  wall at the west end, never a curve wrapping the compound (r154: a wrapping curve reads as a racetrack). From 600 m
  (r154b) loose halls on open paving read as market sheds round a roofed drum: write "four long halls of fitted grey ashlar
  on the four sides of one square court inside one closed outer wall; its near side bows out in one short curved wall
  with one thin gold band; flat smooth matte bronze roofs, no glass", and keep the core's courts close round it.
- **Saqsaywaman** (aerials and V1): "three walls one above another, each a continuous sawtooth of many sharp angles like
  a saw blade, of giant pale pillowed polygonal boulders, nothing built on it" ("parallel zigzag walls" drew four or five
  near-straight runs that read as farm terraces; "stacked" is banned). The zigzag is in PLAN, never in elevation: "each
  with a level top, its line bending in plan into deep V points, giant pale boulders of mixed sizes" ("sawtooth" alone
  drew battlement teeth with sloped tops, r154b).
- **Layout drawings for aerials** (r154b): a code-drawn layout in the shot's own camera is copied literally, terrain
  included. Draw the Huatanay floor 2.5-4 km wide between steep slopes (about 35 degrees at the foot) rising 800 m to
  ridges with spurs, and draw the tower field as plain windowless massing (broad blocks in varied grey, grey-pink and
  ochre-topped tones, six-storey court blocks between) from slope foot to slope foot; an empty band or a flat floor
  with gentle slopes gave a strip city on a plain. Ausangate is a long serrated ridge half hidden by nearer brown
  ranges, never a single cone. Tram lines serving the walk-only core may end in a stub at a raised platform with a
  crossover (double-ended trams); a loop is not required. Script: work/qosqo_core_refs/draw_valley_ref_t6.py.
- **Tram stops** (r154c): a long low flat bronze roof on slim square stone posts runs ALONG the rails over a raised
  platform, about one tram long; never a roof, lintel or gate across a street (a lintel across a way is a threshold form,
  and from above it reads as a triumphal gate or torii). Rails end at the platform; nothing runs past it into the core.
- **Life in aerials** (r154c): blank stone in a drawing or text comes back as holes and weeds (an overgrown, fallen
  city). Every tower and core house carries glazing and life in words: "deep trapezoid windows with bronze frames and
  glass catching the sky, curtains, a few lit panes; a clean level parapet with trimmed roof gardens held behind it;
  people, laundry and trees in the sky courts". State life positively; never write "ruins" or "abandoned".
- **Layout drawing v7** (r154c): draw Saqsaywaman's walls as continuous level-topped runs zigzagging in plan (never
  separate wedges), the Qorikancha court as open pale paving (never filled), the stop as a thin bar along the rails,
  towers as true towers on both sides of the floor, and door and window dots on core blocks.
- **Valley aerial dimension table** (22 Nov 2026, Inca keeper; ruled where canon was open or in conflict; the full
  table is the docstring of work/inca_aerial_ref/build_layout.py). Heights over the Haukaypata datum (3,399 m).
  *Floor:* falls to Pumaqchupan -79 (a 0.95 km down-valley), Wanchaq -89, Rumiqolqa -299, Huacarpay -369 (factboard
  tile H), so the core lies on a fan falling about 8 % toward Pumaqchupan and its compounds, the Qorikancha included,
  step with the ground. *Width* slope foot to slope foot: 2.55 km at the core's edge, 3.25 at Wanchaq, 4.0 at
  Larapa-Qayra, 1.4 at the Rumiqolqa neck; the foot lines run through the gazetteer points, so the valley bends about 13
  degrees left after Wanchaq (Larapa on the north bank, Qayra's lesser hill and the Defence House spur just outside the
  south foot). *Rims (conflict ruled):* the kit's "rising 800 m" is the NORTH rim (800 over the datum, 4,200 m, 880-900
  down-valley); the SOUTH rim near Qosqo is 450-470 (3,850-3,870 m) so that Wanakawri (3,900 m) stands on it as a knob,
  rising to 650-750 down-valley; profile 35 degrees at the foot, 28 degrees 600 m out, ridge about 2.3 km from the foot.
  *Saqsaywaman:* lawn 3,649 m; THREE continuous walls 360 m long, 24 m apart, each with 15 V points (pitch 24 m, depth
  12 m) pointing up-valley, level tops, heights 8, 7 and 6 m; the knob behind at 3,701 m (canon summit).
  *Qorikancha:* one outer wall 200 x 150 m, 7 m; four halls 20 m deep, 9 m high, 56 m long on the four sides of one
  72 m open court (open corners); one curved bow on the near (west) side, radius 34 m, standing 22 m out, the one gold
  band 0.8 m along its top only; the Saphy channel runs on the far (south-west) side of the maize garden, never through
  the compound. *Field grid:* the avenue, the Huatanay channel (330 m right of the avenue) and the valley rail (738 m
  right, 1,044 m after the Wanchaq interchange, passing between the venues) are parallel straight lines on one grid at
  bearing 107; lots 112 x 102 m with 12 m streets, a 36 m cross avenue every sixth row; one tower per lot on about three
  lots in four (nine in ten in Wanchaq and Larapa), the rest kallanka halls and small parks; ceque lines leave a straight
  row of tower-free lots. *Towers in valley aerials* take the upper part of their district band (Rimaqpampa 13-14,
  Wanchaq and Larapa 19-20) with sides 29-36 m (height at least 1.45 times the side) and the court blocks between them
  stay at 3-5 storeys, or the field reads as cubes on a carpet (preview, 22 Nov). *Camera V1 aerial:* 640 m over the
  datum, 1,550 m up-valley of the plaza and 300 m left of the line through it, bearing 113 (Pachatusan just off the left
  edge), 15 degrees down, 60 degree field (31 mm full frame); the walls then sit whole in the lower left, the plaza at
  two thirds across, the tower line at 45 % from the top, Ausangate on the horizon just left of centre. *Sun:* June,
  14:00 at 13.5 S: azimuth 321, 43 degrees up (behind the left shoulder). Layout: work/inca_aerial_ref/.
- **Core extent in aerials**: d1 is about 2 km deep; write "the first towers stand 1 km beyond the Qorikancha" (r153b
  drew towers 300 m from the plaza when only "1.5 km across" was given).
- **Core extent in frame terms** (r153c): the model ignores distances; write "the lower half of the frame holds only
  the low two-storey core; no building taller than two storeys below the middle of the frame". Keep V1 at about 600 m
  and 20 degrees down (a steeper tilt loses Ausangate).
- **Windows in aerials** (r153c): "each tower has one regular rhythm of deep trapezoid bronze-framed windows in straight
  rows on every floor; only the rhythm changes from tower to tower; no gold or yellow on any tower".
- **Huatanay and the valley rail** (r153c): "no open river; the Huatanay is a narrow straight stone-lined channel among
  the towers, crossed by flat stone footbridges"; "the valley rail runs down the floor on flat stone lintel beams over
  square stone piers, no arches". Placing the rail "along the slope foot" on a "low stone viaduct" drew a river gorge
  and Roman aqueducts. In whole-valley aerials the valley rail is not in the core: it runs beneath d1 and rises onto
  its low viaduct (piers about two storeys) at the core's edge, down the right of the floor (r154).
- **Ushnu**: "a knee-high square stone dais of two low steps with a basin" (never "stepped ushnu").
- **New qollqa**: "long rows of small square stone storehouses, each under a flat bronze roof plate".
- **Gondolas**: "cabins hang beneath one sagging haul rope carried by slim square stone-clad pylons".
- **Venues** (any stadium or arena; docs/canon/inca.md venue sentence): "a 2035 stadium at full modern scale: tens of
  thousands of people in steep steel stands, a spoked-wheel cable roof with a woven cream membrane, a polygonal grey andesite
  foot with trapezoid gateways and matte bronze louvre plates above; never stone tiers, ruins, arches or a dome".
- **Words banned from Inca 2035 building text**: battered/batter, stacked/stack (of buildings), shaft, setback, tier,
  terraced (of buildings), "terrace gardens", "terrace district" (say "contour-row district"), "terrace station" (say
  "upper station on a lesser hill"), lid (say "flat roof plate"), "very low roof", crown, keep, fortress, castle,
  "huge boulders" and "zigzag" outside Saqsaywaman and the Defence House, "glass infill" / "glass windows" (say "deep
  trapezoid windows"), "stepped" except the chakana, a yoke, corbels or carriages, "pyramid" anywhere. Farm terraces
  stay "farm terraces" or "maize terraces". Bans go once in the TAIL (work/fixjobs_tool.py).

## 8. Reference sheet
`city_kit` (9 panels, r147, new image, section Architecture, title "City kit"): T1 tower whole, T1 foot and street, T1
sky court and roof garden, V3 Haukaypata (the low core), T2 kallanka hall (Wanchaq interchange), T3 contour rows, T4
qollqa rows, V1 down-valley from Saqsaywaman, V2 from the southern rim. Once rendered and approved, attach it as an
extra reference image to every Qosqo skyline prompt.
Until then (17 Nov 2026): code-drawn structure references `work/qosqo_tower_refs/` (draw_refs.py: a tower district
in true oblique, three towers square-on), attached LAST as refs_last to Qosqo aerial and skyline jobs, with the line "build
the towers and court blocks to their form, proportions, sky courts and roof gardens as real well-kept stone buildings;
take nothing else from them". No tocapu drawn: at aerial distance bands become friezes on every parapet.
v2 (17 Nov 2026, r153b): try 2 copied the drawings' one window grid onto every tower (a punched-card estate read), so
each tower and block now draws its own window pitch, size and pairing, mixed panes (dark, sky-reflecting, a few lit,
red or cream curtains), stone tone, rain streaks, lichen and sky-court laundry. Whole-valley aerials attach the oblique
only; the square-on elevation is for skyline and street-level frames.
v2 RETIRED for aerials (17 Nov 2026, r153c, C+): variation inside each facade plus weathering words drew a derelict
estate. The next whole-valley try uses the best earlier try (r153b, 386e92fe) as the only refs_last, for layout, light,
finish and tower form; a v3 drawing, if needed, keeps clean stone and ONE regular window rhythm per tower, all panes
one dark bronze tone, no lit or coloured specks, no wear marks.
Layout reference for V1 aerials (17 Nov 2026, r154): try 4 used try 2 as its only reference and copied try 2's layout
faults over the text. A flawed earlier try is never the sole reference. `work/qosqo_core_refs/draw_core_ref.py` draws
the shot's own perspective (640 m up, bearing 112, 15 degrees down, 60 degree field): terrain, the three sawtooth walls,
the 2 km low core, Haukaypata, the Qorikancha (four halls, open corners, short curved west wall) and the tram loop at
the core's edge. The tower field is a plain grey band: no tower facade in any aerial reference; towers come from the
tower sentence in words. Attach it LAST with "copy its framing and the place, size and shape of everything drawn, as a
real photograph, not its flat colours; its plain grey band is the tower field, built from the words".
Layout reference v8 (22 Nov 2026): `work/inca_aerial_ref/build_layout.py` replaces draw_valley_ref_t6.py for
atlas_above_p1: a real pinhole camera, z-buffer, one sun with cast shadows and haze, built from the dimension table in
section 7. It draws the full tower massing (true towers with sky-court slots and roof gardens, court blocks, avenue,
channel, rail) and a facade-grammar study of the same district (`qosqo_tower_facades.png`, windows in one rhythm per
tower). How to attach: work/inca_aerial_ref/README.md.

## 9. City layers (22 Nov 2026, Inca keeper; Laurent: "irregularity comes from eras, not noise")
Qosqo was laid out twice, each time in one act. Pachacuti's 1438 puma is the core, Saqsaywaman, the Qorikancha and the two
plazas: authentically regular and ancient. The 1860s rail survey laid the straight field grid on the Qullasuyu road of the
Qhapaq Ñan (the avenue, channel, rail and lots of section 7). Around and after those two acts the city grew for 500 years,
from about 130,000 in 1532 to 4 M. Three things set its eras. The 1650 and 1950 earthquakes: the fitted walls stood, the
fieldstone, clay and early plaster did not, so each quake left a rebuild generation. The 1860s railway. The 1960s kancha
housing blocks, the first towers, built to the Yachaywasi shake-table rules. Every layer keeps the kit (vertical walls,
flat roofs, trapezoid openings, flat lintels) and the section 6 bans. An era shows as its plan and lane width, height band,
stone cut or plaster, tree size and age. Variation goes BETWEEN buildings: each building has one tone and is kept up as a
mit'a duty (r153c). Nothing from our world's post-divergence history: no colonial church, belfry, arcade, wooden balcony,
red tile or whitewash. Colonial Cusco never existed here, and the skyline is colonial-free.

**Rules for every layered frame.**
- The precincts are exact and never layered: Saqsaywaman's three V-point walls, the Qorikancha plan, Haukaypata with its
  ushnu, and Kusipata.
- The old stays under the new. L1 and L2 buildings stand on an older fitted-stone base course, 1.4-2.2 m high, kept from
  what stood there before. Mid-century plaster blocks stand on a grey stone ground floor, and towers on their two-storey
  polygonal foot. Read it as a darker base band under a lighter body.
- Stone tells the era. L0 is polygonal and pillowed, the darkest and smoothest. L2 is rectangular ashlar in even courses
  (steel tools). L3 and L4 are coursed grey andesite in uneven course heights (the T1 body). L4 is the palest and crispest.
  Plaster: L1 is clay plaster in buff, pale ochre or pale red clay (never white); L3 is ochre, rust or buff on about three
  blocks in ten; L4 has little.
- Heritage pockets are ENCLOSED. An old ayllu kancha fills one lot ringed by court blocks and towers: about one lot in
  sixteen within 12 km of the plaza, never two side by side, never a low suburb (the r160 lesson, Mexica city kit s.9).
- Wear is age, never decay. Older stone is darker and softer-jointed, older plaster a little paler, and old courts have
  big old molle and q'olle; dry-season dust lies on the paving. Never write "weathered", "lichen", "crumbling" or "mixed
  ages" (r153c).
- In words, name at most two layers per frame; the layout drawing carries the rest. Never call core plaster "white" or
  "whitewashed", and never write "old town" or "historic centre": those words draw our world's colonial Cusco. The
  fieldstone under L1 plaster is never named either ("fieldstone", "rubble" and "adobe" draw today's pirka walls, r155):
  write "clay plaster over a dark stone base course".

| Layer | Era | Where | Plan and streets | Height | Materials and palette | Wear and age |
|---|---|---|---|---|---|---|
| L0 Puma core (planned) | 1438-1532; re-roofed flat in the 1900s | d1 between the Saphy and the Tullumayu, from below Saqsaywaman to Pumaqchupan (their confluence, about 1 km down-valley of the plaza); Kusipata and the blocks round it; the Hatun Rumiyoq lane | long kancha compounds 50-110 m on a near-regular grid of walk-only lanes 4-5 m wide with stone water channels; double-jamb trapezoid gateways | 2 storeys (6.6-8 m, cap 8); Kasana and Hatunkancha 9-10 m | fitted polygonal and coursed grey andesite, no plaster; flat planted roofs behind a low parapet | darkest, smoothest stone, softened joints; kept clean |
| L1 Kancha town | 1533-1860; much of it rebuilt after the 1650 quake | the rest of d1: across the Saphy (the Kayaukachi side), beyond the Tullumayu (lower Toqokachi), and the fan from Pumaqchupan to the core's edge at the tram stop | larger compounds on 8 m lanes, a few 10-12 m streets, on the puma's orientation | 2 storeys (cap 8) | fieldstone under clay plaster in buff, pale ochre, pale red clay or pale grey, one tone per compound, over a fitted base course; andesite door frames; flat planted roofs | plaster faintly faded, kept even |
| L2 Rail ring and spine | 1860s-1900s | the station quarter at the core's edge (the first five grid rows, about 0.5 km deep); the lots fronting the avenue and the rail through Rimaqpampa | the straight field grid starts here: 112 x 102 m lots, 12 m streets, the 48 m avenue | court blocks 3 storeys, a few 4; halls 8-12 m | rectangular dark grey ashlar in even courses over a darker base course. The 1860s terminus and rail-works halls beside the deck are re-used as katu market halls under flat matte bronze roof plates (their thatch replaced in the 1900s) | darkest of the grid layers, kept; the biggest court trees |
| L3 Mid-century court blocks | 1920s-1970s, mostly rebuilt after the 1950 quake | the bulk of Rimaqpampa (d7) and Kayaukachi-Chakillchaka (d5) | perimeter court blocks with planted courts; 1930s carved halls with tocapu reliefs on kallanka lots | 4-5 storeys (canon 3-8; 3-5 in valley aerials) | grey coursed stone, or clay plaster (ochre, rust, buff) over a grey stone ground floor on about three blocks in ten | mid: plaster a little faded, dry-season dust |
| L4a First towers | 1960s-1990s (the kancha housing blocks) | in the L2 and L3 lots: Rimaqpampa 13-14 storeys, d5 12-14; one L2 lot in two | one tower per lot at a corner, 40-80 m apart | district band (section 3) | stone a shade darker and warmer than L4b; ochre, rust or red clay upper floors on about one tower in two | mature roof trees, even |
| L4b New valley towers | 2000s-2030s | Wanchaq (d6), Larapa (d8), Qayra (d9, beside its 1880s freight yards), the down-valley clusters (d11-d12); the Larapa stadium of 2026-2030 | a tower on nine lots in ten (Wanchaq, Larapa); court blocks on one cornice line | towers 18-20 (Wanchaq, Larapa), 10-12 (Qayra); court blocks 5 storeys | crisp pale andesite, a few grey-pink; plaster on about one tower in six; solar on most roofs | crispest; young trees |
| Heritage pockets | pre-1532 to the 1800s: the valley ayllu villages (Wanchaq, Larapa, Qayra, Kachipampa, Sucsu and Aucaylli) | single lots in L3 and L4 (see the rules) | two to four kancha compounds on 4.5-6 m lanes in one lot | 2 storeys | fitted stone, or clay plaster over a fitted base; one big old molle or q'olle | old, kept |
| Farm terraces | 1440s on, still farmed | the lower slopes up to the 3,750 m line | stone risers on the contours | - | - | a June patchwork of irrigated, stubble and fallow plots |
| T3 contour rows | first rows 1900s-1950s low on the slope; later rows 1980s-2030s up to the 3,750 m line | lesser hills, between the farm terraces | separate rows along the contours | first rows 2-3 storeys; later rows 3-4 | first rows darker, older coursed stone; later rows crisp pale stone | - |
| Carved halls | the first in the 1600s; 1930s Deco halls; the first wire-saw cut in 2027 | lesser hills | trapezoid portals in a clean rock face | - | - | - |

**In the V1 valley aerial** (atlas_above_p1, work/inca_aerial_ref/ v2 files), from near to far: Saqsaywaman and the L0
core lower right, with L1 round it (the right-hand blocks across the Saphy and the fan to the stop). Next the L2 station
quarter at the field's head: dark three-storey ashlar, the bronze-roofed halls beside the rail, fewer towers. Then L3
Rimaqpampa with its L4a towers, and the L4b Wanchaq and Larapa clusters right and left of centre. The contour rows are
darker and lower near the slope foot, paler higher up. The words name L0 and L1 only: "the low two-storey core: its
oldest courts in dark fitted stone with narrow lanes, the two-storey kancha round them in buff and pale ochre clay plaster
over a dark stone base course, flat planted roofs".
