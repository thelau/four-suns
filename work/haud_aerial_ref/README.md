# Longhouse Confederacy code-drawn reference: Onondaga from the South Hill (22 Nov 2026)

## File
`haud_v2_south_hill.png` (3840 x 2160) is made by `build_layout.py` (numpy and Pillow only; `python build_layout.py
[--ss 2] [--scale 1]`, about 95 s). It is a matte layout of masses and heights, drawn with:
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
