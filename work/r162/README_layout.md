# Lock layout for lake_water_p1 (Texcoco dike lock), code-drawn

`build_lock_layout.py` draws the lock across the dike's northern stretch, seen from the lake: 50 m up, 110 m out,
looking due west, 13 degrees down, 35 mm. It uses numpy and Pillow only and takes about 20 s for v1 and 50 s for v2.

| File | Command | Use |
|---|---|---|
| `lock_layout_v2.png` | `python build_lock_layout.py --v2` | **Prefer this one.** Attach it LAST: "The last reference image is a layout of masses and heights only; paint it as a real photograph, never copy its look." |
| `lock_layout.png` | `python build_lock_layout.py` | v1, kept unchanged and rebuilt byte for byte. Use it only if a v2 try copies the marks as toys. |

**Why v2.** v1 is precise but sterile: one carpet height to the horizon, square tiled roofs, no life. A render model
copies a reference's look as well as its layout (r154, r156). v1 also puts a mixed-colour T1 tower cluster 1.2 km out.
That is inside Tlatelolco, whose only towers are the plain T3 merchant cluster round the market (city kit section 3).

**What v2 keeps exact.** The camera, the lake, the 6 m lake face, the crest at +6, the canal at +2 and the quays at +4.
The near gate pair is CLOSED in its notch with tops at +3; the far pair is open in its recesses. The fixed through truss
has its deck at the crest and its top chord at +9, on stone piers. The barge sits under the truss, the work boat at
the face, the cyclists and the four workers on the crest. The ahuejote row keeps its uneven spacing and its one gap,
and the two crest halls stay. Every quay-front block has EIGHT window rows over the arcade at one cornice height. All
roofs are flat, and no tower is stepped.

**What v2 adds.**
- **City layers** (canon/mexica/city_kit.md section 9, table A):
  - the 1720s **Lock Canal**, 14 m of water, running straight inland on the lock's axis to the old 1519 shore canal
    1.4 km in, with flat stone lintel bridges and steps at the street crossings and over its mouth on the quay;
  - the **Lock-keepers' Hall**, a 1720s two-storey T4 bar in cream lime stucco with a portico and a planted roof. It is
    the one heritage building in the quay front, beside the canal mouth, with a 4-storey Dike Quarter court behind it;
  - **Dike Quarter pockets**: 4-storey courts on 6-8 m lanes in faded lime-wash, always enclosed by full-height blocks,
    along the Lock Canal, the shore canal and a few pockets;
  - **Federation Deco infill** at 6-7 window rows with taller windows, the bulk of the carpet;
  - the **planned Quay Front** at 8 rows;
  - **replacements after the 2017 quake** at 9-10 rows, crisper and with more turquoise;
  - Tlatelolco's ONE T3 cluster: 13 plain dark red-brown towers with no bands, about 3.1 km out, left of centre;
  - T1 clusters only beyond 5.5 km, in haze.
- **Small jitter**: block widths ±3 %, streets 10-16 m, each block's colour ±3 % within the palette, and bays, window
  heights and court depths set per block. Roof-garden beds differ cell by cell, some running on into the next.
- **Life layer** (name these in the prompt):
  - a solar water-bus at its quay stop with people waiting;
  - two flat electric barges under canvas, a barge in the Lock Canal, two canoes and mooring bollards;
  - a small tianguis of undyed awnings with trade bands (ochre, red, jade, cream, indigo) on the quay north of the hall,
    and one more pair far south;
  - a lacquer-red Canton delivery trike, an ochre calpolli trike and a cream trike with an indigo stripe;
  - low dark bins, people in uneven clusters at the stalls, the water-bus, the bridge and the canal mouth, and a few
    at the street mouths;
  - on the crest, the dike workers' green trike, cream sacks and a bench;
  - on the near roofs, stucco cisterns, laundry lines, pergolas, roof trees and two people.
- **Weather and wear, as tone only**: faint wet patches on the paving, cycleway, quay and streets (a rainy-season
  morning; none on the grass); a damp line at the lake face; a salt stain whose top edge wanders and thins out; coping
  stones of mixed ages; mown and dry patches in the crest grass; the 1860s halls in an older red; and stucco age on
  every facade. There are no streaks or specks inside a facade (docs/08, r153c).

**The prompt must change with v2.** The job's skyline sentence ("clusters ... a cluster every kilometre or so; ... mostly
red, a few cream or turquoise") no longer matches. Replace it with the sentence in city kit section 9 (A): "Behind the
eight-row quay front ... one tight cluster of twelve plain dark red-brown towers with no bands rises round the market;
far beyond, clusters of tall square red, cream and turquoise towers fade into the haze." Add the Lock Canal and the
Lock-keepers' Hall in one sentence each, and the life layer in words.

**Honest limits.**
- The figures, awnings and trikes are flat matte billboards and boxes; give the people and the wardrobe in words.
- The court trees are flat ovals, and a big old crown shows as a half-disc above a 4-storey roof.
- Beyond about 1.5 km the carpet is solid boxes, so the eras read there only as height and colour.
- The old shore canal is hidden by the roofs from this camera.
- The Deco era shows only in row count and window shape, with no ornament of its own; the kit gives it none.
