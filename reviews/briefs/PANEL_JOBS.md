# Single-panel re-render jobs (one world)

A grid panel that still has a defect is fixed by rendering that ONE panel as its own image and pasting it into the grid in code
(cover-crop to the cell, gutters kept). Write `sync/<world>/panel_jobs.json`:
[ {"grid_key": "<r14 key, e.g. hau_cities>", "grid_image": "renders/<id>.png (the r14 grid it goes into)",
   "rows": n, "cols": n, "idx": <0-based panel index, row-major>, "label": "<caption label of that panel>",
   "aspect_ratio": "16:9" for 3x3 grid cells, "4:3" for 3x2 cities cells,
   "refs": ["everyday"|"ornament"] (wardrobe sheet and/or your ornament sheet),
   "prompt": "<self-contained prompt for ONE photograph, no grid, no gutters, no captions, NO TEXT RULE, <= 2,400 chars;
              match the lighting, time of day, lens and palette of the rest of that grid so the cell does not stand out>" } ]
Cover every item in your grades_r14.json "patch" entries that a code retouch cannot honestly fix (anything larger than a tiny mark).
Tiny marks (a logo, a letter-like squiggle) stay as code retouches: list those under a separate file sync/<world>/retouch.json
[{"image":"renders/<id>.png","box":[x0,y0,x1,y1],"what":"..."}] with native pixel coordinates you measured.
Panel swaps from older renders: list in sync/<world>/swaps.json
[{"grid_image","src_image","rows","cols","idx","src_rows","src_cols","src_idx","why"}].
Validate JSON. Return under 60 words.
