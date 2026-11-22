# Templo Mayor code-drawn references

## Version 2 layouts (22 Nov 2026): prefer the `_v2` files
`python build_layout.py --v2 [view ...]` writes `tm_<view>_v2.png` next to each v1 file, about 2.5 minutes for all six.
The v1 files are unchanged, and the script without `--v2` still rebuilds them byte for byte. **Attach the `_v2` file of
the job's camera**, with the same rules as below (last reference, "a layout of masses and heights only; paint it as a
photograph"). Why: the v1 layouts are a sterile model-railway city (one height per ring, empty plaza, bare roofs, no
trees), and a render model copies a reference's look as well as its layout (r154, r156).

What v2 keeps exact: the temple, its four stages turning every corner, the two stairs with all 100 treads, the
balustrades, the shrines, the Ehecatl, the serpent wall, the precinct wall, the gates, the colonnades and every height
in the dimension table. These surfaces carry no tone at all; the temple pixels are identical to v1 except where a
visitor stands in front of the stair foot. Flat roofs everywhere, no towers on the Island, and one sacred zone.

What v2 adds, all plain and matte (no outlines, no text, no flags):
- **Eras** (canon/mexica/city_kit.md section 9, table B). The heritage courts face the ring street and fill the band
  beside the precinct (within about 150 m of the wall): 2-3 storeys, lime-white, pale cream and pale ochre, 3-4 lots
  per side, big old court trees. Beyond them come the 1700s-1800s courtyard houses at 3-4 storeys in red ochre, cream
  and turquoise. Scattered 1923-2035 rebuilds are whole-block 5-storey courts, crisper and with more turquoise, about
  one in eight near the precinct and one in four beyond 600 m. Tlatelolco and the mainland keep their v1 bands.
- **Small jitter**: block widths ±3 %, street widths 9.5-11.5 m (the precinct ring edges stay exact), the band cuts
  beside the precinct ±1.5 m, and each block's colour ±3 % within the canon palette.
- **Life layer** (name these in the prompt, so the painter turns the marks into real things):
  - visitors in small uneven groups: offering at the foot of each stair, at the Ehecatl's east door, walking in from
    the west gate, a guided group, a few under the colonnades and in the ring street. Nobody stands on the stairs,
    because visitors offer at the foot and never climb (canon);
  - flower offerings on the paving at the stair foot: small marigold, yellow, red and cream patches;
  - cargo trikes on the ring street, and undyed stall awnings with one trade band at the heritage porticoes either
    side of the west gate;
  - canoes, flat electric barges and the odd water-bus moored along the Island canals;
  - court trees, roof-garden beds of different sizes, stucco cisterns, solar rows and laundry lines on the near roofs.
  People are drawn only beyond 60 m of an eye-level camera, where they are specks. There are none in `north_far`,
  where a viewer 2 km away sees no people.
- **Tone only**: soft low-frequency variation on the paving, a faintly lighter worn path from the west gate past the
  Ehecatl to the stair foot, damp-dark wall feet, stucco age on the facades, and variation in the water and the greens.
  The light is the same dry SSW sun as v1, with no wet ground.

Per view: `drone_wsw_v2` shows the eras best (the pale heritage ring round the wall). `plaza_sw_v2`, `plaza_nw_v2` and
`roof_wsw_v2` show the visitors at the stair foot and the Ehecatl. `stair_foot_v2` shows only the flower offerings,
because the people there would be within 60 m of the camera; give them in words. `north_far_v2` shows the pale heritage
patch round the white temple and the varied Island roofs.

Honest limits of v2:
- The people are plain two-tone prisms, and the trees are low-poly crowns. Up close they could be copied as bollards,
  mannequins or toy trees, so write "real people in the wardrobe" and name the tree species in the scene. If a first
  try copies them, go back to the v1 file.
- The canals are still flush strips at street level, so the boats on them sit at street level. Write "canal water
  about two metres below the quays".
- There is no paving-slab pattern: slab tones without joint lines read as faceted ground at eye level, so the slabs
  must be given in words.
- The 1519 causeway avenues (Tlacopan, Tepeyacac, Iztapalapa) and the Huey Tecpan palace south-east of the precinct
  are not drawn. Their exact lines near the precinct are not ruled finely enough in city_plan.json.
- The stair treads keep v1's moire at a distance.

## Version 1 layouts
## Camera layouts (22 Nov 2026), for the 13 Templo Mayor family jobs

Six matte layouts of masses, stairs and heights, made by `build_layout.py` (numpy + Pillow; `python build_layout.py
[view ...]`, about 2 minutes for all six). Each one is a real pinhole camera in a job's own viewpoint. They use a z-buffer,
heights in metres from one dimension table (the script's docstring), one sun (from the SSW, 48 degrees up) with cast
shadows, and haze by distance. They have no outlines, no text, no people and no facade detail. All are 3840 x 2160. Every
stage of the platform is a closed body, so **each of the four stages turns every corner, stepped on all sides**; the two
stairs sit only in front of the west face.

**How to attach.** Put the layout LAST in `image_urls`, after reference 1 and after the family key (atlas_above_p5,
81ce1b7d), and write in the scene: "The last reference is a layout of masses and heights only; paint it as a
photograph." Attach only the layout whose camera matches the shot. Upload it at build time (renders are paused; no URLs
exist yet). Log each use in reviews/render_attempts.json and in the job's note (docs/08, "Technique on the shelf").

| File | Camera | What it shows | Jobs |
|---|---|---|---|
| `tm_plaza_sw.png` | Eye level (1.6 m) in the west plaza, three-quarter from the south-west, 160 m from the stair foot, about a 36 mm lens | The whole platform. Both stepped silhouettes and the SW corner stepping between the lit south faces and the mid-tone west faces. Two stairs with treads, three balustrades. Tlaloc (blue) left, Huitzilopochtli (red) right. The Ehecatl to one side (left), the serpent wall low at both ends, and low roofs only behind. | religion_p1, context_p8, display_2_p9, arch_t1_p1, arch_t1_p5, arch_t1_p7, arch_t2_p8 |
| `tm_stair_foot.png` | Eye level, 33 m from the stair foot, looking up, about a 24 mm lens | The two stairs climbing side by side from the paving to the two shrine doors, and the stepped stage edges either side. | atlas_tourists_p1 (also display_2_p9 if framed close) |
| `tm_plaza_nw.png` | Eye level at the plaza edge of the north colonnade, three-quarter from the north-west | The NW corner, the one the key got wrong, stepping at every stage: the shaded north faces meet the lit west faces. The stairs are seen obliquely and the serpent wall stands in front. | ai_p8 (the colonnade piers stand just behind this camera); a second angle for any family job |
| `tm_roof_wsw.png` | A 5-storey roof garden across the west ring street, eye 19.5 m, 250 m west of the platform centre | Looking over the precinct wall: the Ehecatl on the axis in front of the stairs, the platform with both corners stepping, the serpent wall, and the low Island roofs on every side. | cities_p1 |
| `tm_north_far.png` | A high roof garden in Tlatelolco, 105 m up, 2.15 km north and 260 m west, looking south, about a 50 mm lens | True scale from the north: the temple is a small white stepped mass among the 3-5 storey Island roofs, Tlaloc's shrine nearest, and the far tower clusters faint on the horizon. | scale_dusk_p1 (its fault was a "huge truncated pyramid") |
| `tm_drone_wsw.png` | The key's own camera: 500 m up, 600 m back to the WSW, 40 degrees down | The walled 350 m precinct in true perspective, with four terraces on every side and the cast shadow lying on the terraces as stepped bands (no skirt). | A retry of atlas_above_p5 only; for the family, the passed key does this job |

Not served, and why:
- **atlas_above_p7** (a low launch on Lake Texcoco at dusk). Within about 2 km of the dike, the first row of 17 m Island
  roofs hides the 45 m temple completely from 2 m over the water. From the canon V1 distance (about 6 km) it is about
  0.3 degrees tall and lower than the far tower clusters behind it. No layout can show it, so the scene should either
  drop the temple or say "too small to make out". This is the Mexica keeper's call.
- **vehicles_p9** (a 1520s canoe). The model is the 2035 Island. A 1520 layout (low white houses, the open lake west of the
  island) would be a new drawing.

## Known weaknesses
- The layouts are plain. Facades are windowless, there are no people, the paving is plain, there are no trees, and the
  canals are flush strips (the 2 m quay drop is below resolution here). Give facades, life and canals in words (r154c:
  what a layout leaves blank comes back as holes and weeds). The far towers in `tm_north_far` are bare prisms, so paste
  the city kit's far-view tower sentence.
- The light is early afternoon from the SSW. The dawn, dusk and overcast jobs must state their own light. Shaded faces
  are grey, so write "lime-white plaster on every face".
- The treads carry a baked darker band at the foot of each riser (the shade under the nosing) so they read from below.
  At a distance the 100 treads are close to moiré, and `tm_stair_foot` shows a faint ripple near the top. Keep the words
  "fine, dead-straight, even treads".
- `tm_stair_foot` is tilted 9 degrees up, so its verticals converge.
- `tm_north_far` is only a scale reference. The temple is about 4% of the frame width, its lowest stage is hidden
  behind the Island roofs, and its stepping is small. The job's "dark lake at left" is not in frame: with this lens the
  dike, 3 km east, is beyond the left edge. The job needs a wider frame or loses the lake.
- The following are not drawn: the serpent heads at the stair foot; the scaffolds and earth ramps (arch_t1_p5,
  arch_t2_p8); the 1519 and 1760s surroundings (arch_t1_p1, arch_t1_p7 show 2035 roofs behind the wall; keep those
  low and flat in words); the colonnade's inner details. The Ehecatl's door is on its far (east) side, so it is
  correctly invisible from the west.
- The temple numbers are the 16 Nov drawings' numbers (below). Canon fixes the count and the order (four stages, two
  stairs, a 45 m top, about 100 m wide), but not every metre.
- Open point for the Mexica keeper: canon attaches the passed key AND the drawings, while docs/08 (r154) warns that a
  photograph plus a drawing lets the photograph re-impose its own layout. For the eye-level jobs the key's camera is
  very different. My recommendation is to keep the canon order (key first as the look, layout last) and drop the key
  if a first try copies its aerial framing.

## Earlier drawings (16 Nov 2026), kept for atlas_above_p5
`draw_refs.py` made `tm_west_elevation.png` (flat elevation, 18 px per metre, with small people and dark outlines) and
`tm_precinct_oblique.png` (orthographic oblique). They went LAST in atlas_above_p5, which passed in r152c (A-,
81ce1b7d). For the family jobs, use the camera layouts above. The flat elevation has outlines and no perspective, and the
key's north-west "skirt" slipped past it. Canon form (metres), the same in both sets:
- **Platform.** 100 m N-S by 90 m E-W at the foot. Four stages of 8.25 m, battered 3.5 m in, with 4 m terraces. The
  summit is 48 x 38 m at 33 m.
- **Stairs.** Two stairs, 14 m wide each, with balustrades 2 + 3 + 2 m, at 45 degrees. The foot is 7 m out from the base.
- **Shrines.** 16 m square; walls to 39 m; striped leaning roofs; the top at 45 m.
- **Ehecatl.** Centred 63 m in front of the stair foot; round steps 14 and 11.2 m across; a white drum 7.2 m across;
  a smooth red-ochre cone; 13 m tall.
- **Walls.** The precinct wall is 350 m square and 5 m high. The serpent wall is 2.4 m high and runs along the north,
  east and south sides only.
