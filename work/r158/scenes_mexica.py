#!/usr/bin/env python3
"""r158 (18 Nov 2026, Mexica keeper): rewrite the three r157 retries in their registers (rulings in
reviews/qa_r157_mexica_rulings.json). Same job ids; adds r158_note. work/r158/build.py then builds the batch."""
import json, os
os.chdir('/Users/laurentthevenet/Documents/four-suns')

# Far-view tower sentence (city kit s.7, added 18 Nov 2026): "broad square block ... a third as wide as it is tall"
# drew squat windowless cubes wider than tall at 6-8 km (r157). Lead with height and the window grid; never "broad", "block".
FAR_TOWER = ("Each tower is 25 to 35 storeys, about three times as tall as it is wide, a straight square prism with walls "
             "straight to the ground: red tezontle, a few cream or turquoise; every face a regular grid of small square "
             "windows with bronze louvres, a thin white band every six floors, only the lowest two floors darker rough "
             "stone, a flat roof garden; heights, tones and weathering differ, no two towers alike.")

SOLDIER = ("Documentary photograph at a jaguar-order lookout post in the pine forest high on the slopes of Ajusco, south "
   "of the city, looking north-north-east over the Valley; 35 mm lens at f/5.6, eye height, clear dry-season morning, "
   "low sun from the right, never in frame, crisp shadows, pale blue sky, neutral colour, mild grain, unretouched. "
   "Left third, from the knees up among grey rocks and pines: a jaguar-order soldier, "
   "a woman of about 30, Indigenous Mexican face, looking out over the valley, field glasses in one hand. She wears a "
   "thick quilted cotton armour vest with diamond stitching, printed all over in an irregular broken camouflage of "
   "ochre, tan and dark-brown patches, closed to the collar, with no trim, border, badge or patch; a long-sleeved "
   "dark-brown field shirt; field trousers in the same camouflage; a smooth matte dark-brown brimless helmet shaped "
   "like a rounded cap with a short chin strap; hair in a low knot at the nape; a round palm mirror on a cord; worn "
   "boots. No weapon in view. ")

JOBS = {
 ('r147', 'atlas_defence_p2'): dict(
  scene=(SOLDIER + "Right two thirds: past the falling pine slope, the city fills the valley floor to the horizon, seen "
   "through a thin brown haze that thickens steadily with distance, contrast and colour fading as it goes, the farthest "
   "districts a pale grey-blue blur under the sierra. The ground is an unbroken carpet of flat-roofed perimeter "
   "courtyard blocks eight window rows tall, each as wide as a city block and wrapped round a planted court, continuous "
   "street walls with deep square windows, red ochre, cream and turquoise stucco, roof gardens and solar panels; no "
   "detached houses, no small buildings. Rising out of that carpet stand separate clusters of six to ten tall square "
   "towers, one cluster every kilometre or so with low fabric between them, the nearest cluster about 6 km away. "
   + FAR_TOWER + " No open water in this view; the low blue sierra on the far horizon."),
  ref1='none', ornament=False, core=False,
  r158_note=("r157 kept the soldier (A) but drew squat windowless red cubes wider than tall, evenly spaced singletons, "
   "over a suburb of 2-5 storey houses on a painted-looking backplate. Far-view tower sentence (height first, window "
   "grid, no 'broad'/'block'), clusters with gaps, T2 carpet counted in window rows, graded haze.")),
 ('r146', 'lake_water_p1'): dict(
  scene=("Documentary drone photograph from 120 m up, hovering over the lake about 150 m east of the Texcoco dike and "
   "looking north along it, 30 degrees down, 35 mm equivalent; flat overcast morning in the rains, soft shadowless "
   "light, haze thickening with distance, neutral colour, mild grain, unretouched. The dike is the subject: a straight "
   "stone-faced wall about 50 m wide at the top, running from the lower left corner dead straight into the haze; on "
   "its flat crest a cycleway with a few cyclists in jackets of different colours and dike workers in plain reed-green "
   "and indigo quilted coveralls with nothing printed on them, small but readable, and one row of tall narrow columnar "
   "ahuejote trees, branches swept straight upward like poplars, never drooping. Left of the dike, the city side: a "
   "straight canal of still brown-green fresh water along the dike's inner foot, and right up to its quay a continuous "
   "wall of eight-storey courtyard blocks, flat stucco walls in red ochre, cream and turquoise with deep square windows "
   "and no balconies, flat roof gardens, solar panels, laundry; further back, clusters of tall square red towers, each "
   "about three times as tall as it is wide, every face a regular grid of small square windows, thin white bands, roof "
   "gardens, rise out of the blocks and fade into the haze before the bare brown-green Tepeyacac hills. Right of the "
   "dike: the saline Lake Texcoco, calm, milky grey-green and opaque, its surface about two metres lower than the "
   "canal, lapping the plain grey stone lake face, a dry pale salt stain on the stone just above the waterline, no "
   "surf. Built into the dike further along: long low straight-walled red tezontle halls, two storeys, flat roofs with "
   "solar panels laid flat and bronze louvre vents; beside them on the lake side, shallow rectangular spirulina "
   "raceways of bright blue-green water with slow paddle wheels. In the lower third of the frame, near the camera, a "
   "stone lock chamber cuts straight ACROSS the dike from side to side, at right angles to the crest: its upper gate "
   "opens into the city canal on the left, its lower gate opens onto the lake on the right; a flat steel lift bridge "
   "carries the cycleway over it. Inside the chamber one barge under a plain canvas cover points across the dike from "
   "the canal toward the lake, a small electric tug behind it; the chamber water stands between the canal level and "
   "the lake level. Wet stone, puddles on the cycleway, a few gulls."),
  ref1='none', ornament=False, core=False,
  r158_note=("r157 drew the lock ALONG the crest, joining neither water (critical), weeping willows (the word 'willows'), "
   "slab towers with blank walls, balconied 3-5 storey fabric, surf for the salt band and a pseudo-text print on a "
   "worker's back. Lock across the dike at right angles with gates named to each water and a lift bridge for the "
   "cycleway; 'ahuejote ... like poplars' with no 'willow'; far-tower and T2 wording; calm lake with a dry salt stain.")),
 ('r145', 'display_2_p8'): dict(
  scene=("Documentary photograph at eye height, 35 mm lens at f/5.6, a little off-axis, late morning in the dry season, "
   "hard sun through dusty haze, short crisp shadows; unretouched raw photograph at ISO 400, neutral white balance, no "
   "sepia or warm cast, no painterly finish, no clarity or HDR, real grain, focus falling off softly toward the back. "
   "A lawful seated dark-mirror protest on the paved plaza of a Tlacopan district council hall: about eighty people of "
   "all ages in eight loose uneven rows on mats and low stools, worn paving showing between groups. They dress plainly "
   "in undyed cream and black only, no other colour and no ornament on anyone: cropped quilted jackets and wrap-front "
   "jackets, every one with a low standing collar and a straight front edge closing at one side with cord loops, "
   "narrow set-in sleeves, nothing tied at the waist; square-neck cream huipil tunics, wrap skirts and wide straight "
   "wrap trousers to the ankle; hair pinned up in high buns or two raised twists, men with short crops, a few small "
   "topknots; Indigenous Mexican faces, one in eight East Asian or mixed. Most hold up round matte black discs the size "
   "of a dinner plate, each in a visible hand; some rest them on their knees; the back rows soft with distance but "
   "whole, separate people. At the front two drummers at upright wooden drums and one conch player; water gourds, "
   "folded mats. At the right edge two bare-headed constables standing differently, a heavy-set older woman with a "
   "high bun and a slim young man with a short crop, each in a short red-ochre quilted vest over a charcoal wrap-front "
   "jacket with a standing collar and wide straight charcoal trousers to the ankle, a short plain black staff the "
   "length of a forearm held low in one hand. Behind the crowd: the long plain two-storey council hall, one straight "
   "facade running past both edges of the frame, a deep portico of square red tezontle piers carrying flat stone "
   "lintels, a row of square upper windows, cream stucco wall, one thin plain cream band, a dead-level flat roof line "
   "with roof-garden trees showing above it. Above the roof line only empty pale hazy sky. Worn paving, patched "
   "stucco, dust."),
  ref1='none', ornament=False, core=False,
  r158_note=("r157 drew crossed-V-collar wraps with obi-like sashes (Japanese read), clone constables with long canes, "
   "an unrequested train on a beamless deck, end blocks taller than the hall, colour on sceptics and a sepia painted "
   "grade. Core block dropped: its train and tower lines put a train and towers in a frame that wants neither, and its "
   "turquoise/red palette contradicts the sceptics' cream and black; the crowd is dressed in words (standing collars, "
   "no waist ties), constables cast as two different people, facade runs past both frame edges, raw-photo grade.")),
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
