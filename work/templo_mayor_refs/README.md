# Templo Mayor code-drawn references (16 Nov 2026)

A flat elevation and a high oblique in plain colours, with no text, numbers or letters. They are made by `draw_refs.py` in
this folder (Python + Pillow: `python3 -I draw_refs.py <out_dir>`). Upload each file and add its hosted URL BY HAND to
the job's `image_urls`, in the order below, as the LAST images of the job. Reference 1 (the wardrobe sheet) stays first.
These jobs carry `"ornament": false`, so there is no ornament sheet: the drawings take its place.

These drawings unpark the Templo Mayor family. The words alone failed again and again: two pyramids, a smooth two-slope
mass, crowds on the stairs, a thatched drum, a domed rotunda. The key job is `atlas_above_p5`
(reviews/fixjobs_r147_mexica.json). When it passes, its picture becomes a reference for the 13 jobs that wait for it
(reviews/render_queue_rules.json, "after").

| Job | image_urls after the build | What the drawing fixes |
|---|---|---|
| atlas_above_p5 | `tm_precinct_oblique.png`, then `tm_west_elevation.png` | The oblique gives the layout a drone sees. It shows the walled 350 m square, with ONE white platform on its east side facing west and a low dark serpent wall round its north, east and south sides. The round Ehecatl temple stands on the axis in the open plaza, its back to the camera, facing the stairs. There are two long colonnades on the north and south sides of the plaza, gates west, north and south, and only 3-5 storey courtyard blocks outside the wall, with no towers. The elevation gives the massing. There are FOUR stepped stages, each narrower than the one below, with battered faces. TWO stairs run side by side from the plaza to the summit, with three balustrades: one on each side and a wide shared one in the middle. There are two shrine houses on the one summit, one over the head of each stair. On the left (north) is Tlaloc's, with blue-and-white stripes. On the right (south) is Huitzilopochtli's, with red-and-white stripes. Each has a door framed in its colour. The roofs top out at 45 m, three times the house roofs. The public stand at the stair foot, and only priests in black are on the stairs. |
| the 13 "after" jobs | the passed `atlas_above_p5` render, plus `tm_west_elevation.png` where the temple is near or central | The same form at other distances and angles. |

## The canon form drawn (metres)
- Platform: 100 m north-south by 90 m east-west at the foot. Four stages of 8.25 m each, with battered faces and 4 m
  terraces. The summit is 48 by 38 m at 33 m. Four stages because the prompt lessons and the city kit p7 job already say
  four (docs/08), and because the standard reconstructions of the 1487 temple show four stepped bodies; the reshellings of 1715
  and 1767 enlarged it the Mexica way, a new shell over the old, without changing the profile.
- Stairs: 2 x 14 m, with balustrades of 2 + 3 + 2 m, at 45 degrees. The foot stands 7 m out from the base. The stair block
  is exactly as wide as the two shrines together.
- Shrines: 16 m square, walls 6 m, roof 6 m with slightly leaning sides and a flat cap, vertical stripes. Top at 45 m.
- Ehecatl: on the axis, 63 m in front of the stair foot. Two round steps 1 m high each (14 m and 11.2 m across), a low
  white drum 7.2 m across and 4 m high, its doorway and a small stair on the east side facing the platform (hidden
  behind the drum from this camera), under a tall steep pointed cone 7 m high in light red ochre with a dark outline
  (smooth, never thatch, never a dome). 13 m in all, smaller than either shrine. It is not in the elevation (it would
  hide the stairs).
- Scale: the elevation is drawn at 18 px per metre, and its people are 1.55-1.8 m tall. The oblique is a true
  orthographic view from the west-south-west, 40 degrees down, at 4.1 px per metre.

The scene names the drawings as structure only ("render real things, never a flat drawing"). The camera is a drone, so
the elevation is not copied as the composition.
