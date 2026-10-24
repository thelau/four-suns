#!/usr/bin/env python3
"""Builds reviews/urban_scale_r19.json (urban-scale review, r19). Prompts asserted <= 3000 chars."""
import json, pathlib

ROOT = pathlib.Path('/Users/laurentthevenet/Documents/four-suns')

HEAD = ("Hyper-realistic documentary photograph, one single {ar} frame, no caption, ARRI Alexa 35 look, true colour, "
        "real weathering. Reference image 1 is the wardrobe sheet: dress people from it, copy clothing only. Reference "
        "image 2 is the ornament sheet: every pattern, border and livery uses only these motifs and colours. NO TEXT RULE: "
        "no letters, numbers, characters, logos or flags anywhere; signs are {signs}. ")
PANEL = "Single panel to be pasted into a grid: match its {light}. "

W = {
 'mexica': dict(
  signs="plain glowing panels",
  orn="Ornament: xicalcoliuhqui (stepped band ending in a round spiral hook), chevron and eye bands; never a Greek-key meander. ",
  world=("WORLD: towers are residential stacks, never pyramids: talud base, shaft of porous red tezontle and lime stucco "
         "(never brick), tablero bands, bronze louvres, planted setbacks, roof gardens, no shrines on top, seismic base "
         "isolators. Stone-banked canals; chinampas are anchored mud beds staked with rows of tall upright ahuejote trees "
         "(never weeping willows). Solar electric water-buses, elevated rail, cable cars hung from visible towers, bicycles, "
         "cargo trikes; no private cars. Grackles, never pigeons. "),
  people=("PEOPLE, small in frame: men short hair or small topknot, asymmetric wrap jackets, quilted vests; women hair in a "
          "high bun or two raised twists, never braids, cropped quilted turquoise or red-ochre jackets, cream wrap trousers "
          "or square-neck huipil tunics; workers in quilted indigo coveralls; 40% full canon, 40% mixed, 20% plain basics "
          "with one local piece, some Chinese and Andean residents. "),
  tm=("the walled Templo Mayor, the one sacred zone: one broad white platform with TWO parallel stairs, blue-and-white "
      "Tlaloc shrine left (north), red-and-white Huitzilopochtli shrine right (south), serpent wall, small round Ehecatl temple"),
  rule=("SCALE: Tenochtitlan holds 30 million. Continuous 6-12 storey tezontle-and-stucco blocks run unbroken to the "
        "horizon on every side but the open lake, with clusters of 20-40 storey residential stacks every kilometre, fading "
        "into haze; canals, causeways, elevated rail and cable-car lines all visible at once; rush-hour crowds; people "
        "under one fifth of frame height and never in front of the city view; never a lone tower against sky, water or park."),
 ),
 'inca': dict(
  signs="plain glowing panels or tocapu squares",
  orn="Ornament: tocapu are separate square cells, each a different motif, in bands of 6 to 8; never a meander or spiral. ",
  world=("WORLD: guests of the mountain: snow peaks and ridgelines untouched; the city fills the valley floor, lesser hills "
         "carry terraces and carved districts. Towers: kancha compounds stacked 6 to 20 storeys, battered walls of "
         "polygonal pillowed andesite, trapezoidal doors and window heads, glass infill, terrace gardens, steep "
         "thatch-shaped roofs in matte bronze or dark metal. Lintels and corbels, never round arches; never gold roofs, "
         "clay tiles, domes, spires, crosses, castles or crenellations. Trams, gondolas on pylons, rack railway. "),
  people=("PEOPLE, small in frame, Andean faces, varied ages: men in asymmetric charcoal, indigo or ochre wool wrap "
          "jackets with a tocapu chest band, tapered trousers; women in straight mid-calf anacu dresses with tocapu hem, "
          "lliclla pinned by one silver tupu, flat-folded head cloth, braids; couriers in cream knit tops with a chuspa; "
          "crews in navy workwear, soft caps; 55% heritage, 35% mixed, 10% basics with one local piece. "),
  rule=("SCALE: Qosqo holds 4 million. The valley floor is filled wall to wall for its whole length with 6-20 storey "
        "stacked kancha towers on straight sightline avenues, carved terrace districts on the lesser hills, the city "
        "fading into haze down-valley; trams, gondola lines and rack railway visible at once; rush-hour crowds; people "
        "under one fifth of frame height and never in front of the city view; never a hill town, castle, village or a "
        "few towers in an empty valley."),
 ),
 'maya': dict(
  signs="plain glowing panels",
  orn="Ornament: solid stepped triangles, Puuc lattice and colonnettes, woven-mat motif; never a Greek key. ",
  world=("WORLD: pale limestone and lime stucco in soft turquoise Maya blue and achiote red, never cobalt; Puuc friezes; "
         "square pillars or plain round columns without capitals; corbel vaults, never Roman arches. Garden towers 10 to 25 "
         "storeys: stacked planted terraces with hammocks, frieze bands, lattice roof crests carrying solar panels. White "
         "raised sacbe viaducts carrying the electric sacbe metro. Flat plain to the horizon. Drought year: bare grey "
         "dry-season forest, cenotes metres down with wide pale rings, chultun lids, water meters. "),
  people=("PEOPLE, small in frame: women in white square-neck ipil with turquoise, achiote or indigo embroidered yoke and "
          "hem, wide linen trousers or indigo wrap skirts; one in five K'iche' in red-purple brocade huipil and ikat corte; "
          "men in loose white embroidered shirts and wide white trousers; office staff in linen jackets; workers in white "
          "mesh heat capes; 55% heritage, 30% mixed, 15% basics with one local piece. "),
  rule=("SCALE: Ichkaansiho' holds 6 million. Hundreds of 10-25 storey garden towers stand in clusters every few hundred "
        "metres to the flat horizon, fading into heat haze, each cluster ringed by 3-6 storey colonnaded blocks and "
        "linked by white sacbe viaducts; grey forest only between clusters; metro, tricycle taxis, water convoys and "
        "solar crests visible at once; people under one fifth of frame height and never in front of the city view; "
        "never a handful of towers in empty forest."),
 ),
 'haudenosaunee': dict(
  signs="blank glowing panels, wampum plaques or clan-animal pictograms",
  orn="Ornament: purple-and-white wampum rows, linked diamonds, hexagons, Hiawatha-belt geometry; never a Greek key, never a skyline. ",
  world=("WORLD 2035: long narrow longhouse blocks only 3 to 5 storeys under continuous rounded barrel roofs of dark "
         "elm-bark-textured shingle, smoke-hole skylights along the ridge, timber-louvred gable ends with a wampum band, "
         "mass timber, stone, glass, deck galleries; every roof a barrel vault, never pitched, hipped or flat; east-west "
         "streets with tram and greenway; one grove of old white pines per city; bridges concrete or glulam; forest-green "
         "and oxblood liveries with a white-pine emblem; small Onondaga Lake with a close far shore, no islands. "),
  people=("PEOPLE, small in frame: women in charcoal jackets with a navy beaded placket or floral-beaded tunics over "
          "ribbon-hemmed skirts, low bun or braids; men in asymmetric charcoal wrap jackets with a woven border; youth in "
          "olive or black quilted bombers with floral beadwork; elders in black velvet beaded overdresses; tan moccasin "
          "boots; 45% heritage, 40% mixed, 15% basics with one beaded piece. "),
  rule=("SCALE: Onondaga is a confederacy capital capped at 3-5 storeys, so it reads large through extent, never height: "
        "dozens of parallel barrel-roofed longhouse rows repeat block after block to the horizon like furrows, ridge "
        "skylights in long lines, a tram and greenway in every east-west street, cross streets, rail yards, ports, power "
        "and heat lines, crowds at rush hour; people under one fifth of frame height and never in front of the city "
        "view; never a single row of halls, a village or a lone building in forest."),
 ),
}

def P(w, ar, scene, never, panel_light=None, extra=''):
    d = W[w]
    s = HEAD.format(ar=ar, signs=d['signs'])
    if panel_light:
        s += PANEL.format(light=panel_light)
    s += d['orn'] + d['world'] + d['people'] + extra + d['rule'] + ' SCENE: ' + scene + ' NEVER: ' + never
    assert len(s) <= 3000, (w, len(s), scene[:40])
    return s

def refs(w):
    return [f"image 1 wardrobe sheet: renders/current/{w}/everyday.jpg",
            f"image 2 ornament sheet: canon/{w}/ornament_ref.png (hosted: prompts/ornament_ref_urls.json['{w}'])"]

def sc(image, idx, label, scale, urb, shot, note):
    return dict(image=image, idx=idx, label=label, scale=scale, urbanity=urb, shot=shot, note=note)

out = {"_meta": {
  "round": "r19", "date": "2026-10-25", "reviewer": "urban-scale (urban planner + cinematographer)",
  "method": "each image read once at 1280 px (work/r19/urban/), zooms only on suspects; scores 1-5",
  "panel_aspect_note": "3x3 grid panels are 16:9; 3x2 cities panels are ~1.19:1, render 4:3 and cover-crop with scripts/assemble.py",
  "root_cause": "previous city prompts asked for 'a few readable people on a terrace' and 'towers' without a count or extent, so the renderer produced onlookers in front of a handful of isolated towers; context and building-type grids are people-led by design, so their backgrounds read suburban",
  "qa_findings_from_zooms": [
    "haudenosaunee arch_t2 idx9: the gable band shows a beaded SKYSCRAPER SKYLINE, the retired 'skyline relief band' (canon violation) -> re-render",
    "maya arch_t2 idx9: a diesel-style truck with pseudo-lettering on grille and plate (NO TEXT + no combustion trucks) -> re-render"
  ]}}

# ---------------- MEXICA ----------------
m = 'mexica'
out[m] = {"scores": [
  sc('anchor', 1, 'Tenochtitlan, 2035', 3, 4, 3, 'great canal-quay street life and transit layers, but only two rows of 10-15 storey stacks then mountains; reads ~2 M, not 30 M'),
  sc('cities', 1, 'Tenochtitlan, capital', 1, 2, 3, 'WEAKEST: a dozen towers among water and cypress rows, precinct dominates; reads like a lagoon resort of 200k'),
  sc('cities', 2, 'Acapolco, Pacific port', 4, 4, 4, 'convincing working port, hill fabric, cable car'),
  sc('cities', 3, 'Cholollan, federated city', 3, 3, 4, 'campus town around the mound; acceptable for a secondary city'),
  sc('cities', 4, 'Coatzacualco, Gulf industry', 3, 3, 4, 'industrial islands read well; no city fabric'),
  sc('cities', 5, 'Zacatecco, northern silver city', 2, 2, 3, 'a handful of terraced houses; reads as a mining camp'),
  sc('cities', 6, 'Tenochtitlan at night', 3, 3, 2, 'mid-rise skyline across water, two seated figures in foreground shrink it'),
  sc('context', 1, 'Dawn chinampas', 2, 2, 2, 'isolated towers in mist, people-led'),
  sc('context', 2, 'Morning commute', 3, 3, 3, 'elevated rail, cable cars, water-bus; towers spaced apart'),
  sc('context', 3, 'Tlatelolco market', 3, 4, 3, 'dense, close-up'),
  sc('context', 4, 'School run', 2, 2, 2, 'park-and-tower suburb feel'),
  sc('context', 5, 'Office terrace', 3, 3, 2, 'skyline behind seated group; towers thin and spaced'),
  sc('context', 6, 'Rain on the causeway', 3, 3, 3, 'good depth and crowd'),
  sc('context', 7, 'Ballcourt', 2, 2, 3, 'empty stands, sparse towers'),
  sc('context', 8, 'Templo Mayor plaza', 2, 2, 1, 'posed line-up in an empty plaza: zero city life at the heart of a 30 M capital'),
  sc('context', 9, 'Night market', 3, 4, 3, 'good street life'),
  sc('arch35', 1, '2035, housing', 2, 2, 2, 'one tower alone on the water, foreground man; sparse skyline'),
  sc('arch35', 2, '2035, workplace', 3, 3, 3, 'interior, busy'),
  sc('arch35', 3, '2035, council', 4, 4, 4, 'big plaza crowd, towers behind: best civic scale'),
  sc('arch35', 4, '2035, household altar', 3, 3, 3, 'interior; skyline through window'),
  sc('arch35', 5, '2035, market', 3, 4, 3, 'canal market, good'),
  sc('arch35', 6, '2035, telpochcalli school', 2, 3, 3, 'enclosed'),
  sc('arch35', 7, '2035, transit hub', 3, 4, 3, 'water-bus, cable car, incline, crowd'),
  sc('arch35', 8, '2035, chinampas', 2, 2, 3, 'thin tower row on horizon'),
  sc('arch35', 9, '2035, night', 3, 3, 3, 'wet quay, towers, crowd'),
  sc('arch_t2', 9, '2035, calpolli tower', 2, 2, 2, 'one tower on a lake edge, generic slab towers and empty hills behind, two onlookers'),
  sc('keyframe', 1, 'Arrival in the Templo Mayor plaza', 3, 4, 3, 'character-led by design; crowd and towers fine, but depth stops at the precinct'),
 ]}
mx_night_occ = "A few night-out figures in black wrapped column dresses with turquoise eye-band collars. "
out[m]["scale_shots"] = [
 dict(key='mex_scale_dusk', label='Tenochtitlan from Chapultepec at dusk', refs=refs(m), prompt=P(m, '16:9',
  "Blue hour, 300 m high from the Chapultepec hill terrace looking east, 50mm. The whole lake city spreads to the horizon: "
  "tens of thousands of lit windows in tezontle-red and turquoise blocks, dozens of tower clusters with planted setbacks, "
  "glowing canal grid, three elevated rail lines and cable-car lines on towers crossing the frame, causeway light ribbons; "
  "at the centre, small and distant, " + W[m]['tm'] + "; beyond, the dark saline Texcoco lake behind a long lit stone dike; "
  "volcano silhouettes far right. No foreground people; a sliver of terrace planting bottom edge.",
  "brick, pyramid towers, glass high-rises, empty land, Greek key, weeping willows.")),
 dict(key='mex_scale_rush', label='Rush hour on the Tlatelolco grand canal', refs=refs(m), prompt=P(m, '16:9',
  "Weekday 8 am, 200mm long lens from a footbridge down a 1 km straight grand canal: water-buses nose to tail, cargo "
  "barges, quays packed with commuters, cyclists and cargo trikes on both banks, an elevated rail viaduct with a train above "
  "the left quay, cable cars overhead, continuous 10-30 storey stacks on both sides compressed into a canyon, ground-floor "
  "shops and stalls, ahuejote rows, morning haze closing the vista. Hundreds of people, all small.",
  "empty quays, sparse towers, cars, pigeons, brick, Greek key.")),
 dict(key='mex_scale_infra', label='Eastern dike, locks and causeway interchange', refs=refs(m), prompt=P(m, '16:9',
  "Golden hour aerial, 150 m, over the stone dike between saline Texcoco (right, open water) and the city (left): a lock "
  "with a tug and barge train, a talud-walled pumping station, a causeway carrying a maglev and a cycleway, a water-bus "
  "depot, spirulina ponds, solar canopies on the quays; behind, the city wall of tezontle stacks and tower clusters runs "
  "unbroken to the hazy horizon with cable-car lines. Tiny figures on the dike.",
  "steel-truss Western bridges, cars, brick, pyramids, Greek key.")),
]
out[m]["panel_rerenders"] = [
 dict(grid_slot='cities', idx=1, aspect_ratio='4:3', label='Tenochtitlan, capital', refs=refs(m), prompt=P(m, '4:3',
  "Bright midday aerial, 400 m, looking north-east over the city centre: " + W[m]['tm'] + " in a walled precinct, "
  "occupying under a tenth of the frame; around it, unbroken tezontle-red, white and turquoise blocks with roof gardens, "
  "canals full of water-buses, elevated rail and cable-car lines, tower clusters on every side to the horizon in haze; "
  "a strip of open lake and the long stone dike only at the far right edge. No onlookers.",
  "a dozen towers in water, empty lagoon, steep pyramids, glass high-rises, brick, weeping willows.",
  panel_light="bright morning light and high aerial angle")),
 dict(grid_slot='cities', idx=6, aspect_ratio='4:3', label='Tenochtitlan at night', refs=refs(m), prompt=P(m, '4:3',
  "Rainy night, from a 20th-floor roof garden edge, 35mm: a wide canal avenue below with lit water-buses, an elevated "
  "train crossing, cable-car cabins glowing, endless lit tower clusters with tablero light bands receding into rain haze, "
  "one turquoise one-directional light line along the quay, crowds under clear rain capes on the quays far below.",
  "seated foreground figures, sparse skyline, neon text, Greek key, brick.",
  panel_light="rainy night palette and reflections", extra=mx_night_occ)),
 dict(grid_slot='arch_t2', idx=9, aspect_ratio='16:9', label='2035, calpolli tower', refs=refs(m), prompt=P(m, '16:9',
  "One 30-storey calpolli residential stack as the hero, talud base on seismic isolators, tablero bands, bronze louvres, "
  "planted setbacks, seen from a canal bridge at 50mm; it stands within a continuous field of similar stacks and 8-storey "
  "blocks receding to the horizon, a water-bus below, cable car on its tower beside it, busy quay of small figures.",
  "lone tower, generic glass or slab towers, empty hills, large foreground onlookers, brick.",
  panel_light="clear late-morning light of the timeline sheet")),
 dict(grid_slot='context', idx=8, aspect_ratio='16:9', label='Templo Mayor plaza', refs=refs(m), prompt=P(m, '16:9',
  "Weekday noon in the great west plaza, 35mm from shoulder height: " + W[m]['tm'] + " behind; the plaza teems with "
  "hundreds of small figures crossing, office workers, school groups, an elder with a clay ladle censer, vendors at the "
  "edges; residential stacks rise beyond the precinct wall on both sides; a cable car crosses far behind.",
  "posed line-up, empty plaza, tower-top shrines, Greek key, braids.",
  panel_light="bright noon light of the street grid")),
 dict(grid_slot='arch35', idx=1, aspect_ratio='16:9', label='2035, housing', refs=refs(m), prompt=P(m, '16:9',
  "A residential calpolli block seen from a footbridge, 35mm: three 20-storey stacks on talud bases around a canal basin, "
  "laundry and planting on setbacks, a water-bus stop, cargo trikes, a dense quay of small residents, more stacks filling "
  "the background to the horizon, cable car overhead.",
  "one isolated tower, large foreground person, sparse skyline, brick, Greek key.",
  panel_light="daylight of the building-type grid")),
]
out[m]["rule"] = W[m]['rule']

# ---------------- INCA ----------------
i = 'inca'
SZ = "the one sacred zone, the Qorikancha, matte bronze with one thin gold band"
out[i] = {"scores": [
  sc('anchor', 1, 'Qosqo, 2035', 2, 3, 3, 'lively tram street, but 3-6 storey buildings, terraces and qollqa on the hills; reads as a 200k mountain town'),
  sc('cities', 1, 'Qosqo, capital', 2, 1, 2, 'WEAKEST: medieval stone hill town with castle keeps; couple occupies a third of frame'),
  sc('cities', 2, 'Kitu, northern capital', 1, 1, 2, 'castle ruins in jungle; no city'),
  sc('cities', 3, 'Rimaq, Pacific megaport', 1, 2, 2, 'adobe village with junk sails; a megaport needs cranes, ships, fabric'),
  sc('cities', 4, 'Chukiwitu, Lake Titicaca', 2, 2, 2, 'village of chullpa towers; onlookers'),
  sc('cities', 5, 'Putuqsi, negotiated mine', 2, 2, 2, 'mining town; two tunnellers foreground'),
  sc('cities', 6, 'Qhapaq Ñan viaduct', 3, 3, 3, 'good infrastructure piece'),
  sc('context', 1, 'Morning tram', 3, 3, 3, 'tram, bridge, street'),
  sc('context', 2, 'Gondola', 3, 2, 2, 'city below reads as castle keeps; woman foreground'),
  sc('context', 3, 'Barter market', 2, 3, 3, 'close-up'),
  sc('context', 4, 'Terrace lunch', 2, 2, 2, 'castle-like towers behind seated family'),
  sc('context', 5, 'Courier', 2, 3, 3, 'street depth OK'),
  sc('context', 6, 'Storehouse', 2, 2, 3, 'village lane'),
  sc('context', 7, 'School', 1, 2, 1, 'posed line of children'),
  sc('context', 8, 'Dusk', 2, 3, 3, 'plaza with crowd, low buildings'),
  sc('context', 9, 'Cavern club', 3, 3, 3, 'interior'),
  sc('arch35', 1, 'Housing', 3, 2, 3, 'good tower, sparse city beyond'),
  sc('arch35', 2, 'Workplace', 3, 3, 3, 'terraced offices'),
  sc('arch35', 3, 'Council', 3, 3, 3, 'interior'),
  sc('arch35', 4, 'Storehouse', 2, 3, 3, 'logistics OK'),
  sc('arch35', 5, 'Market', 3, 4, 3, 'busy hall'),
  sc('arch35', 6, 'School', 2, 3, 3, 'courtyard'),
  sc('arch35', 7, 'Transit hub', 3, 4, 3, 'gondola + rail, city below'),
  sc('arch35', 8, 'Ushnu', 3, 3, 3, 'crowd and towers'),
  sc('arch35', 9, 'Night', 3, 3, 3, 'carved street'),
  sc('arch_t2', 9, '2035, stacked kancha towers', 2, 2, 1, 'three onlookers cover 40% of frame; four towers then empty valley'),
 ]}
out[i]["scale_shots"] = [
 dict(key='inc_scale_dusk', label='The Qosqo valley at dusk', refs=refs(i), prompt=P(i, '16:9',
  "Blue hour from a carved terrace on a lesser hill above the north-west of the city, 40mm, looking south-east down the "
  "whole Huatanay valley: the valley floor packed wall to wall with thousands of lit kancha towers, straight sightline "
  "avenues of light radiating from the great Haukaypata plaza, " + SZ + ", gondola lines on pylons, a rack railway "
  "climbing, lit terrace districts on the lesser hills, the city fading into evening haze 30 km away; above, snow peaks "
  "and ridgelines dark and untouched. No foreground people.",
  "castles, crenellations, medieval town, domes, spires, gold roofs, Greek key.")),
 dict(key='inc_scale_rush', label='Morning rush on a sightline avenue', refs=refs(i), prompt=P(i, '16:9',
  "Weekday 8 am, 200mm from a footbridge down a straight sightline avenue: 12-20 storey kancha towers compressed into a "
  "canyon of pillowed andesite and trapezoidal windows, two trams, couriers, cyclists, hundreds of small commuters on wide "
  "pavements, ground-floor shops, gondola cabins crossing overhead, a snow peak closing the axis far away in haze.",
  "empty street, low buildings, cars, round arches, brimmed hats, meanders.")),
 dict(key='inc_scale_infra', label='Valley-mouth freight and storehouse interchange', refs=refs(i), prompt=P(i, '16:9',
  "Late-afternoon aerial, 150 m, over the south-east valley mouth: a rail yard with electric freight trains, a cable "
  "freight line, rows of new qollqa storehouses with matte bronze roofs and automated loaders, stone-lined water "
  "channels, a substation in andesite, solar canopies on terraces; behind, the dense tower city fills the valley to the "
  "hazy horizon. Tiny workers.",
  "gold roofs, clay tiles, cables on the snow peak, castles, text.")),
]
out[i]["panel_rerenders"] = [
 dict(grid_slot='cities', idx=1, aspect_ratio='4:3', label='Qosqo, capital', refs=refs(i), prompt=P(i, '4:3',
  "High oblique aerial, 400 m, over the puma-shaped core with Saqsaywaman's zigzag walls as its head, " + SZ + " small in "
  "the centre, then thousands of kancha towers filling the valley floor to the far end in haze, sightline avenues, gondola "
  "lines, terraces on lesser hills, untouched snow peaks above. No onlookers.",
  "medieval hill town, castles, foreground couple, gold roofs, meanders.", panel_light="morning light and aerial angle")),
 dict(grid_slot='cities', idx=2, aspect_ratio='4:3', label='Kitu, northern capital', refs=refs(i), prompt=P(i, '4:3',
  "High aerial over a long green equatorial volcanic valley: a dense city of kancha towers with Cañari stepped stonework "
  "runs north-south for kilometres, wet green terraces, a tram line, a gondola up a lesser hill, cloud on the volcano, "
  "untouched summit. No onlookers.",
  "castle ruins, jungle wilderness, onlookers, gold roofs, meanders.", panel_light="morning light and aerial angle")),
 dict(grid_slot='cities', idx=3, aspect_ratio='4:3', label='Rimaq, Pacific megaport', refs=refs(i), prompt=P(i, '4:3',
  "Aerial over a coastal desert plain below bluffs: a megaport with gantry cranes, container stacks and pentamaran "
  "freighters to scale, rail yards, then kilometres of stepped adobe and rammed-earth towers with Chimú friezes to the "
  "hazy horizon; a few junk-sail China traders among the freighters. Dock crews tiny.",
  "village, sails only, large foreground crew, round arches, meanders.", panel_light="morning light and aerial angle")),
 dict(grid_slot='arch_t2', idx=9, aspect_ratio='16:9', label='2035, stacked kancha towers', refs=refs(i), prompt=P(i, '16:9',
  "From a terrace on a lesser hill, 50mm: a district of 6-20 storey stacked kancha towers, battered andesite walls, "
  "terrace gardens and steep matte bronze roofs, repeating densely down the valley floor into haze, a tram avenue, gondola "
  "line, crowds in a plaza below as tiny figures; untouched peaks above.",
  "foreground onlookers, four towers in an empty valley, tiered wedding-cake towers, gold, meanders.",
  panel_light="clear midday light of the timeline sheet")),
 dict(grid_slot='context', idx=2, aspect_ratio='16:9', label='Gondola', refs=refs(i), prompt=P(i, '16:9',
  "Inside a gondola cabin, a woman in an indigo anacu seen from behind at the left edge, under one fifth of the frame; "
  "through the glass the valley floor dense with stacked kancha towers and sightline avenues to the horizon, other cabins "
  "on the line, terraces on the lesser hills.",
  "castle keeps, medieval town, crenellations, gold roofs, meanders.", panel_light="morning light of the context grid")),
]
out[i]["grid_note"] = ("cities: most panels fail scale and the grid also has banding (inca_qa2), so render idx 1-3 as single panels "
  "first; if idx 4-5 still look like villages next to them, re-render them with the same SCALE line (Chukiwitu: dense Aymara "
  "stone city on the lake; Putuqsi: dense mining city below the untouched red mountain). Anchor kept; inc_scale_dusk serves as the "
  "establishing image.")
out[i]["rule"] = W[i]['rule']

# ---------------- MAYA ----------------
y = 'maya'
SZY = "the one sacred zone, a broad platform with a colonnaded hall and a small summit temple"
out[y] = {"scores": [
  sc('anchor', 1, "Ichkaansiho', a drought morning", 2, 3, 3, 'excellent sacbe street life, cenote, metro; but five towers in open forest: reads as a resort, not 6 M'),
  sc('cities', 1, "Ichkaansiho', capital", 2, 2, 2, 'WEAKEST capital: couple on terrace, scattered towers'),
  sc('cities', 2, 'Kusamil, shrine and port', 3, 3, 3, 'hydrofoil, cranes; onlookers'),
  sc('cities', 3, 'Chichén, observatory city', 2, 2, 2, 'tour group foreground'),
  sc('cities', 4, 'Nojpetén, island city', 2, 2, 2, 'family onlookers, low island'),
  sc('cities', 5, "Q'umarkaj, highland city", 1, 1, 1, 'WEAKEST: two women fill half the frame, a temple in forest, no city'),
  sc('cities', 6, 'Sacbe at night', 3, 3, 3, 'crowded lit sacbe with towers'),
  sc('context', 1, 'Water queue', 2, 3, 3, 'people-led'),
  sc('context', 2, 'Sacbe train', 2, 3, 4, 'good shot, towers too few and too spaced'),
  sc('context', 3, 'Hammock afternoon', 2, 2, 2, 'people-led'),
  sc('context', 4, 'Market', 3, 4, 3, 'busy colonnade'),
  sc('context', 5, 'Library', 3, 3, 3, 'interior'),
  sc('context', 6, 'Dry cenote', 2, 2, 3, 'drought story, no city'),
  sc('context', 7, 'Ballgame', 3, 3, 3, 'stands half empty'),
  sc('context', 8, 'Dusk', 2, 2, 2, 'seated group, few towers'),
  sc('context', 9, 'Night', 2, 2, 2, 'three women on empty walk'),
  sc('arch35', 1, '2035, housing', 2, 2, 2, 'woman foreground, three towers in forest'),
  sc('arch35', 2, '2035, workplace', 3, 3, 3, 'colonnade'),
  sc('arch35', 3, '2035, League council', 3, 3, 3, 'interior'),
  sc('arch35', 4, '2035, library', 3, 3, 3, 'interior'),
  sc('arch35', 5, '2035, market', 3, 4, 3, 'busy'),
  sc('arch35', 6, '2035, school', 3, 3, 3, 'courtyard'),
  sc('arch35', 7, '2035, transit', 2, 2, 3, 'metro over bare forest, six distant towers'),
  sc('arch35', 8, '2035, cenote', 2, 3, 3, 'water meters, queue'),
  sc('arch35', 9, '2035, night', 1, 1, 2, 'WEAKEST: two figures on an empty walk, one lone tower in empty land'),
  sc('arch_t2', 9, '2035, garden towers', 4, 4, 4, 'best Maya urban canyon; but a diesel-style truck with pseudo-lettering (QA)'),
 ]}
out[y]["scale_shots"] = [
 dict(key='may_scale_dusk', label="Ichkaansiho' from a tower crest at dusk", refs=refs(y), prompt=P(y, '16:9',
  "Blue hour from the lattice crest of a 25-storey garden tower, 35mm, looking over the flat plain: hundreds of lit "
  "garden towers in clusters to the horizon, warm windows and hammock terraces, white sacbe viaducts as lit lines with "
  "metro trains, colonnaded blocks along each sacbe, grey drought forest only between clusters, pale cenote rings, "
  + SZY + " small in the middle distance, heat haze turning violet. No foreground people.",
  "a handful of towers, hills, cobalt, Roman arches, Castillo clones, Greek key.")),
 dict(key='may_scale_rush', label='Rush hour under the sacbe', refs=refs(y), prompt=P(y, '16:9',
  "Weekday 7 am before the heat, 200mm along a street canyon under a white sacbe viaduct with a metro train above: garden "
  "towers on both sides, ground-floor colonnades with stalls and cafés, tricycle taxis, cyclists, a water convoy, hundreds "
  "of small commuters in white ipil and heat capes, shade sails, water meters, haze closing the vista with more towers.",
  "empty street, cars, trucks, Roman arches, cobalt, Greek key.")),
 dict(key='may_scale_infra', label='Water in a drought: the coastal pipeline arrives', refs=refs(y), prompt=P(y, '16:9',
  "Late-afternoon aerial, 150 m: a water main and a sacbe viaduct run side by side from the coast into the city, a "
  "pumping station in pale limestone with Puuc frieze, rows of electric water-tank convoys, chultun cisterns, rain "
  "catchment roofs, solar crests, a metro depot; behind, tower clusters fill the flat plain to the hazy horizon over grey "
  "forest. Tiny workers in heat capes.",
  "green rainforest, full cenotes, hills, cars, cobalt, text.")),
]
out[y]["panel_rerenders"] = [
 dict(grid_slot='cities', idx=1, aspect_ratio='4:3', label="Ichkaansiho', capital", refs=refs(y), prompt=P(y, '4:3',
  "High aerial, 400 m, morning: " + SZY + " at the centre of a white sacbe hub, tower clusters and colonnaded blocks "
  "filling the flat plain in every direction into heat haze, metro trains on the sacbes, pale cenote rings, grey forest "
  "between clusters. No onlookers.",
  "couple on terrace, scattered towers, hills, Castillo clones, cobalt.", panel_light="warm morning light and aerial angle")),
 dict(grid_slot='cities', idx=5, aspect_ratio='4:3', label="Q'umarkaj, highland city", refs=refs(y), prompt=P(y, '4:3',
  "Aerial over a highland plateau cut by ravines, pine hills: a dense K'iche' city of 6-12 storey limestone and stucco "
  "blocks with red and turquoise friezes covers the plateau, the steep narrow Tohil temple as the one sacred zone at its "
  "centre, a highland bus line, terraced milpa beyond. Tiny figures in brocade huipils.",
  "foreground women, temple in empty forest, Castillo clone, flat plain, cobalt.", panel_light="morning light and aerial angle")),
 dict(grid_slot='arch35', idx=9, aspect_ratio='16:9', label='2035, night', refs=refs(y), prompt=P(y, '16:9',
  "Warm night, 35mm from a sacbe deck: a lit avenue of garden towers receding into the distance, lit terraces and "
  "hammocks, a metro train on the viaduct, night market under colonnades below, crowds as small figures.",
  "empty walkway, lone tower, empty land, neon text, cobalt.", panel_light="night palette of the building-type grid",
  extra="A few night-out figures in short black ipil dresses with brocade yokes. ")),
 dict(grid_slot='arch35', idx=7, aspect_ratio='16:9', label='2035, transit', refs=refs(y), prompt=P(y, '16:9',
  "A sacbe metro station on a white viaduct between tower clusters, 35mm: a train arriving, platforms full of small "
  "commuters, a second sacbe crossing behind, towers repeating to the horizon, tricycle taxis below.",
  "train over empty forest, six distant towers, cobalt, Roman arches.", panel_light="daylight of the building-type grid")),
 dict(grid_slot='arch_t2', idx=9, aspect_ratio='16:9', label='2035, garden towers', refs=refs(y), prompt=P(y, '16:9',
  "Keep the approved composition: a market street canyon between 20-storey garden towers with turquoise and red stepped "
  "triangle friezes, a pedestrian sacbe bridge across, stalls under shade sails, more towers receding in haze; traffic "
  "only electric tricycle taxis, cyclists and a small electric water cart.",
  "trucks, diesel vehicles, plates, lettering, cobalt, Roman arches.", panel_light="hard noon light of the timeline sheet")),
]
out[y]["rule"] = W[y]['rule']

# ---------------- HAUDENOSAUNEE ----------------
h = 'haudenosaunee'
GC = "the Grand Council longhouse beside the one old white-pine grove"
out[h] = {"scores": [
  sc('anchor', 1, 'Onondaga, 2035', 2, 3, 3, 'lovely street, tram, people; one row of halls then lake and forest: reads as a 20k town'),
  sc('cities', 1, 'Onondaga, capital', 2, 3, 2, 'WEAKEST capital: couple foreground, one row of halls on the shore'),
  sc('cities', 2, 'Tkaronto, treaty port', 3, 3, 3, 'dock life, few ships'),
  sc('cities', 3, 'Skahnéhtati, Eastern Door', 2, 3, 2, 'cyclists foreground, one row'),
  sc('cities', 4, 'Ganondagan, Western Door', 1, 1, 2, 'farmers in corn, one hall: rural'),
  sc('cities', 5, 'Onguiaahra, treaty city', 2, 2, 2, 'two halls by the falls, onlookers'),
  sc('cities', 6, 'The corridor at night', 3, 3, 3, 'continuous street, trams'),
  sc('context', 1, 'Tram', 2, 3, 3, 'platform close-up'),
  sc('context', 2, 'Ferry', 2, 2, 2, 'people-led'),
  sc('context', 3, 'Harvest', 1, 1, 3, 'rural'),
  sc('context', 4, 'Ironworkers', 2, 2, 3, 'low roofs below read as a small town'),
  sc('context', 5, 'Market hall', 3, 4, 3, 'busy'),
  sc('context', 6, 'Lacrosse arena', 3, 3, 3, 'full stands'),
  sc('context', 7, 'School garden', 1, 2, 2, 'people-led'),
  sc('context', 8, 'Pine grove', 1, 1, 2, 'forest only'),
  sc('context', 9, 'Winter street', 2, 2, 2, 'two women, empty street'),
  sc('arch35', 1, '2035, Housing', 2, 2, 2, 'woman and child foreground, one row on a lake shore'),
  sc('arch35', 2, '2035, Workplace', 2, 3, 2, 'three figures foreground'),
  sc('arch35', 3, '2035, Grand Council', 2, 2, 2, 'one hall in a field, seated foreground group'),
  sc('arch35', 4, '2035, Clan house', 2, 2, 2, 'entrance close-up'),
  sc('arch35', 5, '2035, Market', 3, 4, 3, 'busy hall'),
  sc('arch35', 6, '2035, School', 2, 2, 2, 'garden close-up'),
  sc('arch35', 7, '2035, Transit', 3, 3, 3, 'tram and ferry interchange'),
  sc('arch35', 8, '2035, White pine grove', 1, 1, 2, 'forest only (by design)'),
  sc('arch35', 9, '2035, Night', 3, 3, 3, 'continuous lit waterfront'),
  sc('arch_t2', 9, '2035, Onondaga', 1, 2, 1, 'WEAKEST: two big onlookers, one hall, lake; gable band is a beaded skyscraper SKYLINE (retired motif)'),
 ]}
out[h]["scale_shots"] = [
 dict(key='hau_scale_dusk', label='Onondaga from the timber lookout at dusk', refs=refs(h), prompt=P(h, '16:9',
  "October blue hour from the top of the one slender open-lattice timber lookout, 35mm, looking along the city: dozens "
  "of parallel barrel roofs repeat row after row to the horizon like ploughed furrows, ridge skylights glowing in long "
  "dotted lines, lit tram streets between every row, cross streets, " + GC + ", the small lake with its close far shore "
  "on one side, rail yards and a ferry port at the lake end, autumn trees in the greenways, haze. No foreground people.",
  "pitched or flat roofs, towers, skyline, islands, a single row of halls, flags, Greek key.")),
 dict(key='hau_scale_rush', label='Rush hour on the east-west spine', refs=refs(h), prompt=P(h, '16:9',
  "Weekday 8 am, 200mm down a 2 km straight east-west street: continuous 4-5 storey longhouse blocks on both sides with "
  "deck galleries and ground-floor shops, barrel roofs stacking into the distance, three forest-green trams in sequence, "
  "a greenway with cyclists, hundreds of small commuters in charcoal jackets and olive bombers, autumn trees, morning mist.",
  "empty street, cars, height above five storeys, pitched roofs, flags, Greek key.")),
 dict(key='hau_scale_infra', label='The lake-end port and rail yard', refs=refs(h), prompt=P(h, '16:9',
  "Late-afternoon aerial, 150 m, over the lake end of the city: an electric freight rail yard under barrel-roofed glulam "
  "sheds, a concrete box-girder viaduct, a ferry terminal with forest-green and oxblood electric ferries, a district-heat "
  "plant with a barrel roof, power lines, solar on long roofs, loading cranes; behind, longhouse rows repeat to the hazy "
  "horizon. Tiny workers in tan jackets.",
  "steel trusses, pitched roofs, skyscrapers, flags, islands, text.")),
]
out[h]["panel_rerenders"] = [
 dict(grid_slot='arch_t2', idx=9, aspect_ratio='16:9', label='2035, Onondaga', refs=refs(h), prompt=P(h, '16:9',
  "High view from a hillside above the lake shore, 50mm: the linear city, barrel-roofed longhouse rows running parallel "
  "along the shore and inland for kilometres, " + GC + " small in the middle, trams on the streets, a ferry on the small "
  "lake, autumn colour; gable bands are purple-and-white wampum rows only. Small figures only.",
  "foreground onlookers, skyline or building motifs on bands, single hall, pitched roofs.",
  panel_light="clear autumn light of the timeline sheet")),
 dict(grid_slot='cities', idx=1, aspect_ratio='4:3', label='Onondaga, capital', refs=refs(h), prompt=P(h, '4:3',
  "Aerial, 300 m, autumn morning: the longhouse city filling the land beside the small lake, many parallel barrel-roof "
  "rows with ridge skylights, tram streets and greenways between, " + GC + ", the timber lookout, a ferry port, rows "
  "repeating to the hazy horizon. No onlookers.",
  "foreground couple, one row of halls, islands, pitched roofs, flags.", panel_light="autumn morning light and aerial angle")),
 dict(grid_slot='cities', idx=4, aspect_ratio='4:3', label='Ganondagan, Western Door', refs=refs(h), prompt=P(h, '4:3',
  "Aerial over the Western Door city: dense barrel-roofed longhouse rows on the hill and along a light-rail line, a "
  "granary hall by white pines, Three Sisters fields as knee-high hills only at the edge, a market street busy with small "
  "figures, rows repeating to the horizon.",
  "foreground farmers, rural scene, single hall, pitched roofs, flags.", panel_light="autumn light and aerial angle")),
 dict(grid_slot='arch35', idx=3, aspect_ratio='16:9', label='2035, Grand Council', refs=refs(h), prompt=P(h, '16:9',
  "35mm from across the council ground: the long Grand Council longhouse with a Hiawatha-belt band on its gable, a large "
  "crowd of small figures gathering on the ground, longhouse rows and a tram street behind on both sides, the pine grove at "
  "one end.",
  "seated foreground group, building alone in a field, flags, banners, pitched roofs.", panel_light="dusk light of the building-type grid")),
 dict(grid_slot='arch35', idx=1, aspect_ratio='16:9', label='2035, Housing', refs=refs(h), prompt=P(h, '16:9',
  "35mm from a deck gallery: a courtyard between three parallel 5-storey longhouse housing blocks, galleries with "
  "planters, children playing and residents as small figures, more barrel-roof rows receding behind, tram at the end.",
  "large foreground people, one row on a lake shore, pitched roofs, Greek key.", panel_light="daylight of the building-type grid")),
]
out[h]["rule"] = W[h]['rule']

out["_universal_rule"] = ("SCALE (every city prompt): state the population and make it visible: built fabric unbroken to the "
  "horizon and fading into haze, at least three depth layers and three infrastructure layers (transit, utilities, freight "
  "or water), rush-hour crowds; people under one fifth of frame height and never placed in front of the city view; "
  "never a lone building against empty land, water or sky. World-specific line: see <world>.rule.")

lens = {}
for k, v in out.items():
    if k.startswith('_'): continue
    for sec in ('scale_shots', 'panel_rerenders'):
        for e in v[sec]:
            lens[f"{k}/{e.get('key', e.get('grid_slot', '') + str(e.get('idx', '')))}"] = len(e['prompt'])
out["_meta"]["prompt_lengths"] = lens
(ROOT / 'reviews/urban_scale_r19.json').write_text(json.dumps(out, indent=1, ensure_ascii=False))
print(max(lens.values()), min(lens.values()))
for k, n in lens.items(): print(n, k)
