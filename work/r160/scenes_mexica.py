#!/usr/bin/env python3
"""r160 (18 Nov 2026, Mexica keeper): rewrite the two r159 retries in their registers (rulings in
reviews/qa_r159_mexica_rulings.json). Same job ids; adds r160_note. work/r160/build.py then builds the batch.
lake_water_p1 keeps the r159 camera and lock sentences word for word (they fixed the axis); only identity, people,
gates and composition change. display_2_p8 gets the closed band-collar construction, short staffs, legged trousers."""
import json, os
os.chdir('/Users/laurentthevenet/Documents/four-suns')

JOBS = {
 ('r146', 'lake_water_p1'): dict(
  scene=("Documentary drone photograph from 90 m up, over Lake Texcoco about 200 m east of the dike's northern "
   "stretch, looking due WEST straight across the dike, 25 degrees down, 35 mm; flat overcast morning in the rains, "
   "soft light, haze thickening with distance, neutral colour, mild grain. Bottom of the frame: the saline lake, calm, "
   "milky grey-green, against the grey stone lake face, a dry pale salt stain just above the waterline, no surf; a small "
   "work boat moored at the lake face. Across the middle, edge to edge: the straight dike, 50 m wide on top; on its "
   "crest a cycleway with a few cyclists, four bare-headed dike workers of clearly different builds in plain reed-green "
   "or indigo quilted coveralls, one kneeling at the raceway rail, two talking, one walking, and one row of tall narrow "
   "columnar ahuejote trees, branches swept upward like poplars, unevenly spaced with one gap. A little left of centre "
   "one stone lock runs straight AWAY from the camera THROUGH the dike: a long narrow chamber, its near steel gates "
   "standing in the lake face, its far steel gates standing open in recesses of the inland wall, opening onto the city "
   "canal, whose water is about two metres higher than the lake. In the chamber a barge under plain canvas points away "
   "toward the city, a small electric tug behind it. A plain steel truss bridge on square piers carries the cycleway "
   "high over the chamber. Left on the dike: long low red tezontle halls, flat solar roofs, bronze louvres, spirulina "
   "raceways with paddle wheels before them. Beyond the dike: the canal along its inner foot, a straight stone quay "
   "with an arcade of square piers, and a continuous wall of courtyard blocks eight window rows tall, each as wide as a "
   "city block: the two lowest floors dark rough red tezontle stone, the floors above one colour of lime stucco, red "
   "ochre, cream or turquoise; deep window openings with bronze louvre shutters; a thin dark band of hook-ended steps "
   "under every flat parapet; dense roof gardens with trees and maize, solar panels, laundry. Behind them separate "
   "clusters of six to ten tall square towers fade into the haze, one cluster every kilometre or so with low fabric "
   "between them; each tower 25 to 35 storeys, about three times as tall as wide, every face a grid of small square "
   "windows with bronze louvres, a thin white band every six floors, the lowest two floors darker rough stone, a flat "
   "roof garden; one tone per tower, mostly red tezontle, a few cream or turquoise; every roof on the skyline flat. "
   "Bare brown-green Tepeyacac hills on the right horizon. Wet stone, gulls."),
  ref1='none', ornament=False, core=False,
  r160_note=("r159 fixed the lock (chamber end-on through the dike, gates to each water), the spires and the rowhouses "
   "(B+). Left: plain pastel panel blocks, a poplar row at metronome spacing and capped workers walking in file read as "
   "an Eastern-bloc new town, not Tenochtitlan (identity test); towers in clusters of 2-4; a pseudo-sign on a post; "
   "upper gates unseen. Camera and lock sentences kept word for word; T2 blocks given their kit marks (dark tezontle "
   "base, bronze louvres, hook-step band, dense roof gardens); bare-headed varied workers; trees irregular; lock off "
   "centre; work boat; far gates open in recesses; fixed high truss accepted; far-view tower sentence pasted.")),
 ('r145', 'display_2_p8'): dict(
  scene=("Documentary photograph at eye height, 35 mm lens at f/5.6, late dry-season morning, "
   "hard sun through dusty haze, short crisp shadows; unretouched raw photograph, neutral white balance, no sepia, no "
   "painterly finish, real grain, focus falling off toward the back. A seated dark-mirror protest on the paved "
   "plaza of a Tlacopan council hall: about eighty people of all ages in loose uneven rows on mats and low "
   "stools, uneven gaps of worn paving between groups. Undyed cream and black only, no other colour, no ornament. "
   "More than half wear square-neck cream huipil tunics, wrist-length, over wrap skirts or wide straight trousers. "
   "The rest wear short black quilted jackets, every one cut the same way: a closed low band collar standing upright "
   "all round the neck; the front opening runs straight down the centre line from the collar to the hem, the two "
   "front edges meeting edge to edge without overlap, closed by four small round black toggles in a vertical row; "
   "narrow set-in sleeves to the wrist; the jacket hangs straight, nothing tied at the waist. Hair in high buns or two "
   "raised twists, men with short crops; Indigenous Mexican faces, one in eight East Asian or mixed. Round matte black "
   "discs, plate-sized, each in a visible hand: some raised, some resting in laps, a few people turned to talk, "
   "children leaning on parents. At the front two different drummers STAND at tall upright wooden huehuetl drums on "
   "three carved feet, the skin head at chest height: an older heavy-set man with both palms on the head, a young "
   "woman with one palm raised mid-stroke; no sticks. A seated conch player; water gourds. At the right edge two "
   "bare-headed constables standing differently, a heavy-set older woman with a high bun and a slim young man with a "
   "short crop, each in a short red-ochre quilted vest tied at the side over a charcoal jacket with the same closed "
   "band collar; charcoal trousers with two clearly separate legs, straight and only moderately wide, feet planted "
   "apart so paving shows between the legs, hems at the ankle above black cloth shoes. Each holds a short black staff "
   "no longer than a forearm, gripped at its middle at the hip, both ends far above the knee, never touching the "
   "ground. Behind: the long two-storey council hall, well kept, its facade running past both frame edges, a deep "
   "portico of square piers in smooth red-ochre lime stucco with no visible courses, carrying flat stone lintels, "
   "square upper windows with bronze louvres, cream stucco wall, one thin cream band under a dead-level flat roof "
   "line with roof-garden trees above it, then empty hazy sky. Dust on the paving."),
  ref1='none', ornament=False, core=False,
  r160_note=("r159 fixed the piers (stucco), the huehuetl (standing, palms), the frog-toggle overdose and the clone "
   "constables, but asking 'wrap-front, overlapping to the wearer's right' drew crossed-V samue fronts across the crowd, "
   "two waist sashes, ground-length canes and one-piece skirt-trousers on the constables (Japanese read, third try). "
   "Wording now gives the construction, not the style: closed band collar, opening on the centre line, edges meeting "
   "without overlap, four small round toggles; huipil tunics the majority so the crowd reads Mexica; staff length "
   "stated against the forearm and knee; trouser legs shown by the stance; two different drummers; varied disc poses; "
   "louvres and a cream band on the hall.")),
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
