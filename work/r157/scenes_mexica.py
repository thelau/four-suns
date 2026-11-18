#!/usr/bin/env python3
"""r157 (18 Nov 2026, Mexica keeper): rewrite five Cemanahuac fix jobs in their registers so the fault cannot recur.
Writes scene, references and flags into reviews/fixjobs_r14x_mexica.json; work/r157/build.py then builds the batch."""
import json, os
os.chdir('/Users/laurentthevenet/Documents/four-suns')

TOWER = ("Every tower in view, near or far, is a broad square block about a third as wide as it is tall, walls straight "
         "to the ground, its lowest two floors darker rough stone flush with the rest; red tezontle, a few cream or "
         "turquoise; thin white bands, bronze louvres, a flat roof garden; mixed heights and weathering; no stepped base, "
         "terraces or pyramid tiers, no spires, domes or glass slabs.")

STUDIO = ("Studio plate on a plain mid-grey seamless backdrop, full-length frontal portrait, 85 mm lens at f/8, soft even "
          "light from one large softbox, true colour, fine grain, unretouched, real cloth texture with creases and wear. ")

JOBS = {
 ('r147', 'atlas_defence_p2'): dict(
  scene=("Documentary photograph at a jaguar-order lookout post in the pine forest high on the slopes of Ajusco, south "
   "of the city, looking north-north-east over the Valley; 35 mm lens at f/5.6, eye height, clear dry-season morning, "
   "low sun from the right, never in frame, crisp shadows, thin brown haze over the valley, pale blue sky, neutral "
   "colour, mild grain, unretouched. Left third, from the knees up among grey rocks and pines: a jaguar-order soldier, "
   "a woman of about 30, Indigenous Mexican face, looking out over the valley, field glasses in one hand. She wears a "
   "thick quilted cotton armour vest with diamond stitching, printed all over in an irregular broken camouflage of "
   "ochre, tan and dark-brown patches, closed to the collar, with no trim, border, badge or patch; a long-sleeved "
   "dark-brown field shirt; field trousers in the same camouflage; a smooth matte dark-brown brimless helmet shaped "
   "like a rounded cap with a short chin strap; hair in a low knot at the nape; a round palm mirror on a cord; worn "
   "boots. No weapon in view. Right two thirds: past the falling pine slope, the city fills the valley floor to the "
   "horizon: an unbroken carpet of flat-roofed six- to ten-storey courtyard blocks in red ochre, cream and turquoise, "
   "and rising out of that carpet, clusters of broad square red towers about a kilometre apart, the nearest distinct "
   "8 km away, the farthest pale blocks in the haze. " + TOWER + " No open water in this view; the low blue sierra "
   "on the far horizon."),
  ref1='none', ornament=False, core=False,
  r157_note=("Kit from canon/mexica/leftovers.md ch.10 s.2 in words. No wardrobe sheet: the work sheet's cream banded "
   "plates put a cream civilian vest on the soldier; no ornament sheet (camouflage, no frets); no core block (its "
   "civilian garment list competes with the kit). Ajusco post, towers rise out of T2 fabric, no water (r147 cell drew "
   "towers on stepped plinths standing in a lake at a pink sunrise).")),
 ('r147', 'var_mex_var_region_p9'): dict(
  scene=(STUDIO + "A Zacatecco man of 45 from the northern silver province, Indigenous Mexican face, weathered skin, "
   "short clipped sides, bare head. A thick hip-length quilted cotton jacket in one solid drab ochre, vertical channel "
   "quilting the only texture, a standing collar, closed with three plain cord loops, a narrow edge of plain tan "
   "deerskin along the front and cuffs; quilted wrap trousers in solid dust-grey with tan deerskin patches sewn over "
   "the knees; an undyed cotton dust cloth loose at the neck; worn brown leather lace-up boots, dusty; a gourd water "
   "flask on a plain leather strap across the body. Every cloth is one solid colour from edge to edge: no band, "
   "border, print or knitted pattern anywhere. Practical, drab, mended at one elbow."),
  ref1='none', ornament=False, core=False,
  r157_note=("No references: the region sheet now carries the faulty cell and the plate must be plainer than every "
   "sheet (docs/08, r152 youth pass); every garment one solid colour, deerskin trim per canon (docs/canon/mexica.md "
   "Zacatecco).")),
 ('r147', 'var_mex_varx_school_p7'): dict(
  scene=(STUDIO + "A rail conductor, man of 41, Indigenous Mexican face, clipped sides and a small topknot, bare head. "
   "A short hip-length red-ochre quilted vest with diamond stitching, closed with plain cord loops, one plain "
   "silver-grey reflective stripe across the chest and back; the chest on both sides is plain quilting with nothing "
   "pinned, printed or sewn on it. Under it a knee-length mid-grey wrap-front tunic with a standing collar and slit "
   "sides, long sleeves ending in one narrow plain red stripe at each cuff; wide charcoal trousers; plain black "
   "leather shoes. A round palm mirror, a dark glass disc in a cream rim, hangs on a cord at the chest; a short "
   "plain steel whistle on a second cord. Calm, standing square, hands at his sides."),
  ref1='none', ornament=False, core=False,
  r157_note=("No references: the school sheet itself carries the letter-like badge on this plate. Chest written as "
   "plain quilting; cuff bands reduced to one plain stripe (separate motifs read as letters at plate scale, r152).")),
 ('r146', 'lake_water_p1'): dict(
  scene=("Documentary drone photograph from 120 m up, hovering over the lake about 150 m east of the Texcoco dike and "
   "looking north along it, 30 degrees down, 35 mm equivalent; flat overcast morning in the rains, soft shadowless "
   "light, haze thickening with distance, neutral colour, mild grain, unretouched. The dike is the subject: a straight "
   "stone-faced wall about 40 m wide at the top, running from the lower left corner dead straight into the haze; on "
   "its flat crest a cycleway with a few cyclists and dike workers in reed-green and indigo quilted coveralls, small "
   "but readable, and one row of tall slender upright willows. Left of the dike, the city side: a straight canal of "
   "still brown-green fresh water along the dike's inner foot, and right up to its quay a continuous wall of six- to "
   "ten-storey courtyard blocks in red ochre, cream and turquoise stucco, flat roof gardens, solar panels, laundry; "
   "further back, clusters of broad square red towers, straight walls to the ground, rise out of the blocks and fade "
   "into the haze before the bare brown-green Tepeyacac hills. Right of the dike: the saline Lake Texcoco, milky "
   "grey-green and opaque, its surface about two metres lower than the canal, a pale salt crust along the foot of "
   "the plain grey stone lake face. Built into the dike: long low straight-walled red tezontle halls, two storeys, "
   "flat solar roofs and bronze louvre vents; beside them on the lake side, shallow rectangular spirulina raceways "
   "of bright blue-green water with slow paddle wheels. Near the camera a stone lock chamber cuts through the dike, "
   "plain grey steel gates at both ends; inside it the water stands halfway between the two levels and a small "
   "electric tug nudges one barge under a plain canvas cover. Wet stone, puddles on the cycleway, a few gulls."),
  ref1='none', ornament=False, core=False,
  r157_note=("Geography per city kit L4 (15 Nov): the city side is an inner canal with quays and blocks up to the dike, "
   "not open fresh water with chinampas. Camera at about y +3 looking north, so the maglev crossing at y 0 is behind "
   "it; Tlatelolco/Ecatepec blocks and towers left, Tepeyacac hills ahead. People are small: no wardrobe sheet or core "
   "block (docs/08 r152); no ornament sheet (it paints friezes on dike faces, r151).")),
 ('r145', 'display_2_p8'): dict(
  scene=("Documentary photograph at eye height, 35 mm lens at f/5.6, a little off-axis, late morning in the dry season, "
   "hard sun through dusty haze, short shadows, neutral colour, mild grain, unretouched. A lawful seated dark-mirror "
   "protest on the paved plaza of a Tlacopan district council hall: about eighty people of all ages sit in loose "
   "uneven rows on mats and low stools, in plain undyed cream and black quilted jackets, wrap skirts and wrap "
   "trousers, no ornament on anyone; most hold up round matte black discs the size of a dinner plate, some rest them "
   "on their knees; at the front two drummers at upright wooden drums and one conch player; water gourds, folded "
   "mats. At the right edge two bare-headed constables in short red-ochre quilted vests stand at ease, short plain "
   "black staffs held low. Behind the crowd, filling the whole width of the frame: the long plain two-storey council "
   "hall, one straight facade from end to end, a deep portico of square red tezontle piers carrying flat stone "
   "lintels, cream stucco wall behind, one thin plain cream band, a dead-level flat roof line with roof-garden trees "
   "showing above it; at each end it meets six-storey courtyard blocks of the same roof height. Only pale hazy sky "
   "above the roofs. Worn paving, patched stucco, dust."),
  ref1='none', ornament=False,
  r157_note=("The hall facade fills the frame width with only sky above, so no backdrop is left to fill (the r145 cell "
   "drew a row of stepped platforms behind the crowd). Protesters are dark-mirror sceptics (no ornament, canon), so no "
   "wardrobe or ornament sheet: every sheet would add frets. Core block kept (crowd).")),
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
