import json
U=["https://app-uploads.krea.ai/abe41024-3231-495a-9044-e48d99c94a02/1792928564068-39b2e637-48d0-46e5-abf2-a5491fa80e40-hau_everyday_ref.png","https://app-uploads.krea.ai/abe41024-3231-495a-9044-e48d99c94a02/1792732546232-723d9d1b-3e61-45e3-bf24-83ffd029b4e7-ornament_ref.png"]
HEAD=("Hyper-realistic documentary photography plate: one image, 3x3 grid of nine equal panels, thin white gutters, no captions. True colour, ARRI Alexa 35 look. Onondaga and the treaty ports 2035, %s. "
"Reference image 1 is the wardrobe sheet: dress Confederacy people from it, copy clothing only. Reference image 2 is the ornament sheet: every pattern and livery uses only these motifs and colours. "
"NO TEXT: no letters, numbers, glyphs, logos or flags; screens and boards plain or one photograph. "
"CLOTHING: no hats or caps on anyone; no tree, animal or scene print and no turtle medallion on any garment or bag; every person different in nation trim, age, colour and garment (wrap vest, ribbon shirt, calico overdress, quilted parka, knit); charcoal at most 1 in 5; plackets only small sun discs, moons, stars; officials in plain charcoal long coats with a beaded collar and small silver brooch. "
"WORLD: 3-5 storey barrel-vault longhouse blocks only, ridge skylights, deck galleries, at most one slender timber lookout; no cars; the white-pine emblem only as one small rigid plaque on the OUTSIDE of a vehicle; green-and-oxblood liveries; nothing sacred. "
"FOREIGN GUESTS in own plain dress: Quebec wool coats with an arrow sash, New England plain boiled wool, Chinese silk-lined quilted jackets with high collars, Anishinaabe bandolier-style bag, Wendat plain wool with a small beaded edge. ")
G1=("Leaders and offices",
["The Council fire house at dawn","The clan mothers confer","Across the fire","The Council speaker","A port warden's desk","The envoy boards the rail","The Firekeepers' Guard","Reserve drill in the rail depot","The Runners at dusk"],
"PANELS: 1 Wide: the Council fire house, a long low barrel-vaulted hall with ridge skylights, a stone forecourt and the grove edge behind; a few small people arrive; mist. "
"2 A hearth room: five clan mothers, bare-headed, black velvet beadwork, sit in a half circle, one speaking, tea cups; no ceremony. "
"3 Wide, high view into the barrel-vaulted hall: chiefs on two facing sides of a small stone hearth, a firekeepers' bench at the end, a front gallery bench of children; people small. "
"4 The Council speaker, an older man in a charcoal long coat and beaded collar, stands and speaks to the fire, palm open. "
"5 Close: a warden's hands at an elm desk hang a short white bead slat on an elm tag beside a rigid turtle plaque; a ferry through the window. "
"6 An envoy in a charcoal long coat carrying a beaded pouch steps into a green-and-oxblood corridor rail car, a rigid pine plaque on the car side; no weapon, no guards. "
"7 Two unarmed guards in charcoal long coats stand at the fire house door, hands empty; a child runs past. "
"8 Defence is civil: a rail depot drill hall where reserve crews in tan quilted jackets and harnesses lay a pump hose and carry a stretcher; a plain sensor drone on a bench; women and men, mixed ages. "
"9 Dusk on a greenway: three unarmed Runners in quilted parkas run with beaded pouches past lit longhouse blocks. ")
G2=("State visits and embassies",
["Ferry and ship side by side","Arrival by corridor rail","Reception under the vault","The treaty read","Gifts hand to hand","The shared meal","The embassy street","The Eastern Door gate","The hydro intake"],
"PANELS: 1 Wide: the Tkaronto quay at morning, a Confederacy ferry beside a plain grey foreign ship a hand's breadth apart, not touching, no flags; a warden and a delegation in their own dress. "
"2 A delegation of Quebec and New England envoys in own dress steps from a corridor rail car onto a plain platform; a warden in charcoal greets them; porters with cargo trikes. "
"3 Wide, inside the barrel-vaulted Council fire house: hosts and guests face each other across a small stone hearth, a front bench of children; at the door a basket holds devices face-down. "
"4 A keeper in a charcoal long coat reads from a rigid wall plaque of purple-and-white bead-diamond cells; Chinese and Anishinaabe guests listen. "
"5 Close: hands pass a jar with a cream bead-diamond band, a black-ash basket and a bolt of cloth. "
"6 A long table, one shared bowl of corn soup at its centre, hosts and guests of mixed dress eat and laugh. "
"7 The embassy street at a treaty port at dusk: foreign shop fronts with bright animated screens of product photographs that stop at a bead-dot line in the paving; quiet elm and bead on the Confederacy side; door cloths, no flags. "
"8 The Eastern Door gate: freight rail wagons pass under a gantry with sensors; unarmed wardens in charcoal long coats check seals; a counter-drone mast. "
"9 Niagara hydro intake: a low barrel-roofed guard hall beside the water, two unarmed wardens, a sensor mast, a heron; calm, civil. ")
TAIL=("NEVER: words, flags, banners, seals, hats, caps, feathers, masks, belts, real belts, weapons drawn, uniforms with rank, parades, tanks, fortress towers, portraits, cars, pitched or flat roofs, over five storeys, Greek key.")
jobs=[];cap={}
for k,(t,labs,pan) in {"hau_geo_leaders":G1,"hau_geo_visits":G2}.items():
    p=HEAD%t.lower()+pan+TAIL
    assert len(p)<3200,(k,len(p))
    print(k,len(p))
    jobs.append({"key":k,"rows":3,"cols":3,"labels":labs,"section":"atlas","title":"Atlas 14: "+t if k=="hau_geo_leaders" else "Atlas 15: "+t,"replaces_url":None,
     "input":{"prompt":p,"aspect_ratio":"16:9","resolution":"4K","quality":"max","background":"opaque","image_urls":U}})
    cap[k]={"src":"work/r138/%s.jpg"%k,"dst":"work/r138/%s_captioned.jpg"%k,"rows":3,"cols":3,"labels":labs}
json.dump(jobs,open('/Users/laurentthevenet/Documents/four-suns/work/r138/haud_geo_jobs.json','w'),indent=1)
json.dump(cap,open('/Users/laurentthevenet/Documents/four-suns/work/r138/haud_geo_caption.json','w'),indent=1)
