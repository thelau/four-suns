#!/usr/bin/env python3
"""r159 (18 Nov 2026, Mexica keeper): rewrite the two r158 retries in their registers (rulings in
reviews/qa_r158_mexica_rulings.json). Same job ids; adds r159_note. work/r159/build.py then builds the batch.
atlas_defence_p2 was approved in r158 (A-) and is not touched."""
import json, os
os.chdir('/Users/laurentthevenet/Documents/four-suns')

JOBS = {
 ('r146', 'lake_water_p1'): dict(
  scene=("Documentary drone photograph from 90 m up, over Lake Texcoco about 200 m east of the dike's northern "
   "stretch, looking due WEST straight across the dike, 25 degrees down, 35 mm; flat overcast morning in the rains, "
   "soft light, haze thickening with distance, neutral colour, mild grain. Bottom of the frame: the saline lake, calm, "
   "milky grey-green, against the grey stone lake face, a dry pale salt stain just above the waterline, no surf. "
   "Across the middle, edge to edge: the straight dike, 50 m wide on top; on its crest a cycleway with "
   "a few cyclists, four dike workers of different builds in plain reed-green or indigo quilted coveralls, and one "
   "row of tall narrow columnar ahuejote trees, branches swept upward like poplars. In the centre one stone lock runs "
   "straight AWAY from the camera THROUGH the dike: a long narrow chamber, its near steel gates standing in the lake "
   "face, its far gates in the inland wall opening onto the city canal, whose water is visibly a step higher than the "
   "lake. In the chamber a barge under plain canvas points away toward the city, a small electric tug behind it. A "
   "steel bascule bridge carries the cycleway left to right over the chamber. Left on "
   "the dike: long low red tezontle halls, flat solar roofs, bronze louvres, spirulina raceways with paddle wheels "
   "before them. Beyond the dike: the canal along its inner foot, a "
   "straight stone quay with an arcade of square piers, and a continuous wall of courtyard blocks eight window rows "
   "tall, each as wide as a city block and one colour of stucco, red ochre, cream or turquoise, roof gardens, solar "
   "panels, laundry. Behind them two or three separate clusters of tall square towers fade into the haze, each three "
   "times as tall as wide, every face a grid of small square windows, thin white bands, one tone per tower, mostly "
   "red; low flat roofs between clusters; every roof on the skyline flat. Bare brown-green Tepeyacac hills on the "
   "right horizon. Wet stone, gulls."),
  ref1='none', ornament=False, core=False,
  r159_note=("r158 fixed the towers, ahuejotes and salt stain, but with the camera looking north ALONG the dike the "
   "lock chamber was drawn along the crest again (third time), joining neither water; church spires and a dome stood in "
   "the far haze; the canal front was narrow painted 4-5 storey rowhouses (harbour-town read). Camera turned to look "
   "west ACROSS the dike so the chamber runs away from it; gates named to each water; bascule bridge; quay and "
   "city-block-wide courtyard blocks; clusters with low gaps; 'every roof flat' and churches in the NEVER line.")),
 ('r145', 'display_2_p8'): dict(
  scene=("Documentary photograph at eye height, 35 mm lens at f/5.6, late dry-season morning, "
   "hard sun through dusty haze, short crisp shadows; unretouched raw photograph, neutral white balance, no sepia, no "
   "painterly finish, real grain, focus falling off toward the back. A seated dark-mirror protest on the paved "
   "plaza of a Tlacopan council hall: about eighty people of all ages in loose uneven rows on mats and low "
   "stools, worn paving between groups. Undyed cream and black only, no other colour, no ornament. Most black jackets "
   "are wrap-front: the edge runs straight down from a low standing collar and overlaps to the wearer's right, tied at "
   "the side with two plain cords; only a few close down the centre with knotted frog toggles. Cropped cream quilted "
   "jackets, square-neck cream huipil tunics, wrap skirts, wide straight trousers; narrow set-in sleeves, nothing tied "
   "at the waist; hair in high buns or two raised twists, men with short crops; Indigenous Mexican faces, one in eight "
   "East Asian or mixed. Most hold up round matte black discs, plate-sized, each in a visible hand. At "
   "the front two drummers STAND at tall upright wooden huehuetl drums on three carved feet, the skin head at chest "
   "height, struck with bare palms, no sticks; a seated conch player; water gourds. At the right edge two bare-headed "
   "constables standing differently, a heavy-set older woman with a high bun and a slim young man with a short crop, "
   "each in a short red-ochre quilted vest tied at the side over a charcoal wrap-front jacket, wide charcoal trousers "
   "clearly split between the legs, ending above black cloth shoes, a forearm-length black staff held low. Behind: the "
   "long two-storey council hall, its facade running past both frame edges, a deep portico of square piers in smooth "
   "red-ochre lime stucco with no visible courses, carrying flat stone lintels, square upper windows, cream stucco "
   "wall, a dead-level flat roof line with roof-garden trees above it, then empty hazy sky. Patched stucco, dust."),
  ref1='none', ornament=False, core=False,
  r159_note=("r158 fixed kimono drift, the train, clones and the sepia grade, but the portico piers read as fired brick "
   "('red tezontle piers' at eye height draws regular courses), every black jacket was a centre-front frog-toggle "
   "mandarin jacket (the closure wording applied to the whole uniform crowd: Chinese read), and 'upright wooden drums' "
   "drew low barrel drums struck with sticks. Piers in smooth red-ochre stucco; wrap-front majority with a few frog "
   "toggles; standing huehuetl played with the palms; constables' trousers visibly split.")),
}

for (wave, jid), upd in JOBS.items():
    f = f'reviews/fixjobs_{wave}_mexica.json'
    s = open(f).read(); d = json.loads(s)
    hit = [x for x in d['jobs'] if x.get('id') == jid]
    assert len(hit) == 1, (wave, jid, len(hit))
    x = hit[0]
    x.update(upd)
    out = json.dumps(d, indent=1, ensure_ascii=False) + ('\n' if s.endswith('\n') else '')
    open(f, 'w').write(out)
    print(wave, jid, len(x['scene']))
