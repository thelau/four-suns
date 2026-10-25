import json,re,sys
# Mexica atlas, leftover grids (expert panel, 25 Oct 2026): health and education, rural life, defence, sport/music/objects.
# Brief: reviews/briefs/atlas_brief.md. Prose: canon/mexica/leftovers.md. Usage: python3 -I build_jobs.py [--write]
R="/Users/laurentthevenet/Documents/four-suns/"
URLS=["https://app-uploads.krea.ai/abe41024-3231-495a-9044-e48d99c94a02/30fa30e0-821e-49e0-b376-2aa9244e76c5-image.png",
"https://app-uploads.krea.ai/abe41024-3231-495a-9044-e48d99c94a02/1792732610501-ce2aab81-2620-4dc2-bf6b-5f030ff7f213-ornament_ref.png"]
def head(place):
    return ("Hyper-realistic documentary photography plate: one image, 3x3 grid of nine equal panels, thin white gutters, no captions. "
    "Natural light, true colour, ARRI Alexa 35 look. "+place+". "
    "Reference image 1 is the wardrobe sheet: dress people from it, copy clothing only. "
    "Reference image 2 is the ornament sheet: every pattern, border and livery uses only these motifs and colours. "
    "NO TEXT RULE: no letters, numbers, glyphs, logos or flags; signs and screens are plain glowing panels. ")
WORLD=("WORLD: stepped talud-based stacks of red tezontle and ochre, cream or turquoise stucco, bronze louvres, planted setbacks, even far away (never glass, brick or slabs); stone canals; no cars. ")
ORN="ORNAMENT: only xicalcoliuhqui bands ending in a ROUND SPIRAL HOOK, chevrons, eye bands. "
PEOPLE=("PEOPLE: men short hair or small topknot, wrap jackets, quilted vests; women high bun or two raised twists, never braids, cropped quilted jackets or huipils; "
"elders cream huipils, ear spools; workers indigo coveralls; all ages, every face different. ")
jobs=[]
# ---------- 1 Health, medicine and education
p1=[
"Hospital water gate, wide: a white electric composite ambulance boat, pale jade band, green lamp, enters the covered canal gate of a broad six-storey tezontle hospital with herb roof gardens; medics lift a stretcher; stacks to the horizon.",
"Isolation court: single rooms open off a planted courtyard, each with its own louvred door to the air; a masked doctor talks with a patient across a half-door; bronze air vents.",
"Vaccination day, children's clinic: children in cream quilted jackets queue with parents; a nurse vaccinates a girl's arm; an elder woman tells a story; each vaccinated child gets a cord with one jade bead at the wrist.",
"Birth clinic: a row of low vaulted stucco sweat rooms in a garden court; a midwife in pale jade helps a new mother in a cream wrap, baby in her arms, out of a low door; herb bundles.",
"Herbal pharmacy: a long carved counter, wall niches of lidded glazed jars and dried herb bundles; a pharmacist scoops dried leaves into an amate packet for an elder man.",
"Epidemic memorial, Tepetzinco island, wide: a low stone terrace on the lake shore; a long tezontle wall set with thousands of small plain clay discs; a school group lays marigolds; the city across the water.",
"Telpochcalli: in a colonnaded tower-base courtyard, teen teams practise a stretcher carry while others study on mats with a teacher.",
"Calmecac at dawn: on a stepped roof terrace older students and a woman teacher sight the sunrise behind the two volcanoes through a slot in a low stone wall, laying knotted cords on a bench.",
"University lab, Coyohuacan: researchers in pale gowns at carved stone benches with cream ceramic instruments with black obsidian-glass faces, one shimmering smoke-grey; racks of vials; louvres onto black lava gardens.",
]
pr1=(head("Tenochtitlan 2035, health, medicine and education")+WORLD+ORN+PEOPLE+
 "CARE: nurses and medics in pale jade wrap tunics or coveralls, hair pinned up; doctors in cream wrap coats with a turquoise collar band; clinic signs only a green herb sprig on a round plaque. "
 "Close-ups only 3 and 5. PANELS in order: "+" ".join(f"{i+1} {t}" for i,t in enumerate(p1))+
 " NEVER: text, crosses or plus marks, red-cross signs, Western hospital or lab kit, laptops, upright monitors, swivel chairs, domes, Greek key, braids.")
L1=["Hospital water gate and ambulance boat","Isolation court","Vaccination day at a children's clinic","Temazcal birth clinic","Herbal pharmacy","Epidemic memorial, Tepetzinco","Telpochcalli: the calpolli school","Calmecac: dawn sky lesson","Vaccine laboratory, Coyohuacan"]
jobs.append(("mex_lea_health","Atlas 8: Health, medicine and education",L1,pr1))
# ---------- 2 Rural life and farming
p2=[
"Milpa, Toluca valley, July, wide: tall maize with climbing beans and squash between the stalks; three small pale rounded drones hover low; a farmer couple walks the rows; the broad Xinantecatl volcano under rain clouds.",
"Maguey plantation, Apan plain, wide: rows of huge blue-grey agaves to the horizon; an Otomi man draws sap from a cut agave heart with a long gourd siphon; a solar-roofed fibre shed.",
"Amaranth harvest, December: hillside fields of tall crimson-purple amaranth heads; workers cut sheaves by hand; a low pale cabless harvester on slim wheels; snowy Iztaccihuatl beyond.",
"Cacao, Xoconochco: humid shade forest; red and yellow pods on cacao trunks under tall shade trees; a woman cuts pods with a hooked pole; beans ferment in wooden boxes and dry on raised mats.",
"Cochineal, Mixteca: rows of nopal cactus under an open shade hall; women brush white cochineal off the pads into gourds; crimson dried insects on cloths; red skeins drying.",
"Turkey farm: a flock of bronze-black heritage turkeys ranges among nopal and capulin trees around low tezontle roost houses with solar roofs; a teenage girl scatters maize.",
"Terraced village, Tlaxcallan, wide: hill terraces edged by rows of maguey, low flat-roofed stucco houses with solar roofs, a rail halt with tracks running out both ways; the long Matlalcueye volcano behind; people small.",
"Agri-station: in a low talud-walled hall, wall niches of clay jars and many-coloured maize ears; an agronomist and an elder woman day-reader face seated farmers; plain glowing panels.",
"Market day, Otompan, wide: a five-day market in a town square, rows of cream awnings, piles of maize, chillies, nopales, turkeys in baskets; people pay with cord mirrors over round pay-discs; cargo trikes; a train at the halt.",
]
pr2=(head("The Mexica Federation 2035, rural life and farming beyond the chinampas")+
 "WORLD: low flat-roofed houses of tezontle and lime stucco in red ochre, cream or turquoise, talud bases, solar roofs; electric rail halts, cargo trikes, low pale rounded field machines with no cab, no caterpillar tracks, no emblem; no cars or trucks. "+ORN+
 "PEOPLE: farmers bare-headed or in a folded cotton head cloth; men short hair or small topknot, quilted vests or indigo coveralls; women high bun or two raised twists, never braids, huipils, Otomi women in quechquemitl capes; elders cream huipils, ear spools; Tlaxcaltecs in red-and-white bordered mantles; all ages, every face different. "
 "Close-ups only 5 and 8. PANELS in order: "+" ".join(f"{i+1} {t}" for i,t in enumerate(p2))+
 " NEVER: text, tractors with cabs, pickups, red barns, wheat, cattle, horses, sheep, white turkeys, straw or brimmed hats, sombreros, ponchos, churches, Greek key, braids.")
L2=["Milpa with drones, Toluca valley","Maguey plantation, Apan plain","Amaranth harvest","Cacao, Xoconochco","Cochineal farm, Mixteca","Turkey farm","Terraced village, Tlaxcallan","Agri-station: the seed bank","Market day, Otompan"]
jobs.append(("mex_lea_rural","Atlas 9: Rural life and farming",L2,pr2))
# ---------- 3 Defence and civil protection
p3=[
"Earthquake rescue: an eagle-order team on a half-collapsed old stucco block, dust in the air; one listens with an acoustic probe, two pass a stretcher over rubble; intact tezontle stacks behind.",
"Jaguar-order soldier, close: a young woman at a pine-forest mountain post at dawn, compact rifle slung muzzle-down, breath visible, calm face.",
"Lake patrol, wide: a grey-white composite patrol catamaran, one tall rigid wing sail, electric drive, small radar dome, indigo-jacketed crew, on the open lake by the stone dike; stacks beyond.",
"Volcano drill, Amecameca, wide: Popocatepetl smoking above a low town in ash haze; residents with quake bags and cloth masks walk in calm lines to a train at a halt, tracks running out both ways; wardens guide them.",
"Watch room: a talud-walled hall; operators in charcoal wrap jackets at carved tables with inlaid black obsidian mirrors; plain glowing turquoise and red wall panels; a carved relief model of the Valley.",
"Cuauhcalli veterans' house: long low stucco benches carved with red and blue hook bands; elderly veterans drink pulque from clay cups, talking with a young rescuer holding atole.",
"Parade, wide: before a long talud-tablero palace, eagle-order officers in red quilted coats with eagle-feather crests march in blocks; colour guards carry tall staffs topped with round feather-mosaic discs; drummers; dense crowds.",
"Rescue school: cadets of varied ages in red-ochre quilted suits crawl into and shore up a mock collapsed block; an instructor watches; a low pale rounded robot carries a lamp.",
"Isolator gallery: in a low basement under a tower, quake wardens in indigo coveralls with lamps inspect rows of large round rubber-and-steel base isolators.",
]
pr3=(head("Tenochtitlan and the Federation 2035, defence and civil protection")+WORLD+ORN+PEOPLE+
 "ORDERS: eagle order = civil defence and rescue, quilted red-ochre suits, plain reflective stripes, smooth brimless red helmets; jaguar order = army, quilted armour vests in an ochre and dark-brown broken pattern, brimless helmets. "
 "Close-ups only 2 and 6. PANELS in order: "+" ".join(f"{i+1} {t}" for i,t in enumerate(p3))+
 " NEVER: text, flags, banners, insignia, badges, green camouflage, Western helmets, tanks, aimed guns, blood, gore, injured bodies, Greek key, braids.")
L3=["Eagle order: earthquake rescue","Jaguar order: a mountain post","Lake patrol by the dike","Volcano drill, Amecameca","Seismic and network watch room","Cuauhcalli: a veterans' house","The orders on parade","Rescue school","Inspecting the base isolators"]
jobs.append(("mex_lea_defence","Atlas 10: Defence and civil protection",L3,pr3))
# ---------- 4 Sport, music and everyday objects
p4=[
"Ulama match, wide: stepped tezontle stands round a long I-shaped court; a player drops to hip the heavy black rubber ball off the sloping wall; packed crowds, stacks beyond.",
"Fans, close: supporters in turquoise or red-ochre quilted jackets shake gourd rattles and blow conches, a child on a father's shoulders, an elder woman laughing.",
"Patolli hall: players kneel on mats at low tables over X-shaped patolli tracks of squares, throwing five marked beans; spectators on tiers.",
"Volador, Chapoltepec, wide: four flyers in cream-and-red quilted bird suits spin down on ropes from a tall slender pole, a flute-and-drum player on the top frame; a crowd under old ahuehuete cypresses.",
"Canoe racing, Xochimilco, wide: four sleek composite racing canoes, turquoise and red, kneeling crews paddling in time on a long straight canal lined with upright ahuejotes and spectators.",
"Night concert: on an open-air stage a woman beats a carved teponaztli slit drum, a man a tall huehuetl, beside a musician at a carved console with inlaid black mirrors; coloured light, dancers.",
"Flat-lay on a reed mat: an obsidian knife in a carved wooden sheath, a painted gourd cup on a ring stand, a quilted cotton wallet with two folded cloth notes, red-bordered and black-bordered.",
"Flat-lay on cream stucco: three palm mirrors of black obsidian glass in ceramic or wood rims on woven cords, one shimmering smoke-grey; an amate box tied with maguey twine, a maize-husk parcel, a stoppered clay jar.",
"Flat-lay on turquoise tiles: an open child's cream quilted satchel, turquoise chevron trim; a tray of cacao beans, a blank screenfold notebook, a brush and ink cake, a clay whistle, a folded clear rain cape, a dark palm mirror.",
]
pr4=(head("Tenochtitlan 2035, sport, music and everyday objects")+WORLD+ORN+PEOPLE+
 "BALLGAME: I-shaped alley court, two sloping walls, one vertical stone ring high on each; players barefoot in leather hip yoke and deerskin hip guard. NIGHT (6): black wrapped column dresses, red lacquered rubber tops. "
 "Close-up only 2; 7-9 top-view objects, no people. PANELS in order: "+" ".join(f"{i+1} {t}" for i,t in enumerate(p4))+
 " NEVER: text, labels, logos, flags, face paint, shoulder pads, nets, pitches, guitars, laptops, rectangular phones, plastic packaging, Greek key, braids.")
L4=["Ulama: a league match","Fans in the stand","Patolli hall","Volador, Chapoltepec","Canoe racing, Xochimilco","Teponaztli and electronics","Kitchen, cup and wallet","Palm mirrors and packaging","A school bag"]
jobs.append(("mex_lea_leisure","Atlas 11: Sport, music and everyday objects",L4,pr4))

out=[];cap={}
for k,t,L,p in jobs:
    print(k,len(p))
    if len(p)>3200: print("  OVER",len(p)-3200)
    body=p[p.index('PANELS'):p.index('NEVER:')]; body=body[body.index(':')+1:].strip()
    parts=re.split(r'(?:(?<=\.)|(?<=^))\s*(?=[1-9] [A-Z])',body)
    n=[int(re.match(r'([1-9]) ',s.strip()).group(1)) for s in parts if re.match(r'([1-9]) ',s.strip())]
    assert n==list(range(1,10)),(k,n)
    assert len(L)==9
    out.append({"key":k,"rows":3,"cols":3,"labels":L,"section":"atlas","title":t,"replaces_url":None,
      "input":{"prompt":p,"aspect_ratio":"16:9","resolution":"4K","quality":"max","background":"opaque","image_urls":URLS}})
    cap[k]={"src":f"work/r108/{k}.jpg","dst":f"work/r108/{k}_captioned.jpg","rows":3,"cols":3,"labels":L}
if '--write' in sys.argv:
    json.dump(out,open(R+'work/r108/jobs.json','w'),indent=1,ensure_ascii=False)
    json.dump(cap,open(R+'work/r108/caption.json','w'),indent=1,ensure_ascii=False)
    print('written')
