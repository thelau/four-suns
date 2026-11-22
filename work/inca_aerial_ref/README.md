# Qosqo valley aerial: code-painted layout (22 Nov 2026, Inca keeper)

For Tawantinsuyu **atlas_above_p1**, "The Huatanay valley from the air" (register reviews/fixjobs_r147_inca.json; six
tries so far, best try 2 = 386e92fe, B+, interim). Made by `build_layout.py` (numpy + Pillow; venv with both, then
`python build_layout.py aerial facades --ss 2`, about 4 minutes). Real pinhole cameras, a z-buffer, one sun (June, 14:00,
azimuth 321, 43 degrees up, behind the camera's left shoulder) with cast shadows, haze that thickens with distance and
thins with height, rendered at 2x and shrunk. Matte: no outlines, text, people or painterly effects. Every number comes
from the dimension table in the script's docstring (summary: canon/inca/city_kit.md s.7 "Valley aerial dimension table").
This replaces work/qosqo_core_refs/qosqo_valley_layout_t6.png for this job.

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
