import json
R='/Users/laurentthevenet/Documents/four-suns/'
ref=json.load(open(R+'work/r50/jobs.json'))[0]['input']
HEAD=("Hyper-realistic documentary photography plate: one image, 3x3 grid of nine equal panels, thin white gutters, no captions. "
"Natural light, Alexa 35 look. Haudenosaunee Confederacy 2035. Reference image 1 is the wardrobe sheet: dress people from it, copy clothing only. "
"Reference image 2 is the ornament sheet: every pattern, border and livery uses only these motifs and colours. ")
PEOPLE=("PEOPLE: women in charcoal jackets with navy beaded plackets or floral-beaded tunics over ribbon skirts, braids or low bun; "
"men in charcoal wrap jackets with woven border bands, short hair; youth in quilted olive or black bombers with floral beadwork; "
"elders in black velvet floral-beaded overdresses; children in quilted tunics with red ribbon bands; 45% heritage, 40% mixed, 15% basics plus one beaded piece; every face differs. ")
eco=(HEAD+
"NO TEXT RULE: no letters, numbers, glyphs, logos or flags; screens, signs, sacks, containers plain. "
"WORLD: longhouse blocks of 3-5 storeys under dark-shingle barrel roofs, ridge skylights, deck galleries; never pitched or flat roofs, nothing taller; trams, no cars. "
+PEOPLE+
"Site workers: tan quilted jackets, harness, beaded-band hard hats. Devices: dark glass slabs with elm backs, plain glow, a row of white light-dots. No emblems on clothing. "
"Wide panels 6, 7: ten-million confederacy, halls to the horizon, people small. "
"PANELS: 1 Gallery market stall: a young man lays his device by an old woman's on the elm counter, side by side, not touching, light-dots along both; kraft corn-flour sacks with a small turtle silhouette. "
"2 Tkaronto exchange hall, timber vault: Chinese buyers in foreign coats grade dried ginseng on elm trays; a charcoal-coated clerk seals a foreign phone in a clear pouch; a two-lane purple-on-white band on the end wall. "
"3 September maple woods: ginseng in leaf-litter beds, five-part leaves, red berries; a crew lifts forked roots; a grandmother sorts them in black-ash baskets. "
"4 Barrel-roofed timber works: a pale gantry mill shapes a curved glulam rib; stacked CLT panels; sawdust in skylight beams. "
"5 Onguiaahra turbine hall, glulam vault: a row of big round forest-green generators in a concrete floor; two engineers walk the line. "
"6 Tkaronto: an electric freight train of plain cream, oxblood and green containers passes a timber toll gantry with one bead-row panel; small white-pine emblem on the locomotive; harbour spit, low halls, no towers. "
"7 May dawn, bare earth hills a pace apart: three clan mothers in black velvet walk a field boundary with cooperative women; one sets a short oxblood stake; Onondaga rows on the horizon. "
"8 Record house: across an elm table, coastal-state envoys in dark foreign suits face Confederacy staff in charcoal long coats, beaded collars, silver brooches; between them on cream cloth a new purple-and-white diamond belt; the envoys' closed leather folder; a keeper by a bead loom. "
"9 Abroad, foggy coastal city: four Haudenosaunee ironworkers bolt a steel beam high on a tower frame; foreign towers grey below. "
"NEVER: banknotes, coins, card terminals, price tags, trading screens, monitors, laptops, swivel chairs, blazers on locals, brimmed hats, feathers, flags, banners, masks, cords in hands, letter-like marks, Greek key.")
inte=(HEAD+
"NO TEXT RULE: no letters, numbers, glyphs, logos or flags; screens and plaques plain glow or bead rows. "
+PEOPLE+
"Bare heads indoors; no emblems on clothing. "
"INTERIORS: inside long barrel-roofed clan houses of 3-5 storeys: glulam ribs, grey elm-bark panels, low stone hearths, black-ash baskets, built-in sleeping platforms with an upper shelf, low elm tables, white, red and blue corn braids hung from ribs, ridge skylights; a rigid clan-animal plaque by each door. Devices: dark glass slabs, elm backs, plain glow. Windows show barrel-roofed rows to the horizon. "
"PANELS: 1 Clan-house top floor, down the central aisle under the vault: square stone hearths on the centre line every few metres, small flames behind low glass guards, slim flues into ridge skylights; family doorways face in pairs across each hearth; children run. "
"2 Family compartment: a sleeping platform with ribbonwork quilts and a deer hide; two children asleep on the upper shelf; a grandmother below sews floral beadwork on velvet; an elm-bark sliding screen half open. "
"3 Shared hearth, evening: two families cook corn soup in a kettle on an induction ring set in the hearth stone; a tall wooden corn mortar and pestle; children set bowls. "
"4 Store room at the house end: timber racks of hundreds of corn braids, bark-lidded bean barrels, squash on shelves; a clan mother and a granddaughter check stores. "
"5 Teenager's alcove: a girl of sixteen on an upper shelf with a glowing device; a wooden lacrosse stick and an olive bomber on pegs; elm-bark walls. "
"6 Cooperative office: staff on benches at long elm tables, devices flat; a baby in a cradleboard leans beside its working mother. "
"7 Clinic under a glulam vault: a midwife in a navy wrap tunic with a beaded collar holds a small pale scanner to a pregnant woman on a low platform bed; her mother and grandmother on a bench beside. "
"8 Immersion class: children of eight fit bent saplings into a board to frame a small model longhouse; an elder kneels with them. "
"9 Ground-floor hearth hall, evening: residents on benches along two sides of a small stone hearth; clan mothers on the end bench; a young father with a cradleboard stands to speak. "
"NEVER: sofas, armchairs, beds with headboards, wardrobes, TVs, monitors, laptops, swivel chairs, blazers, posters, dreamcatchers, masks, rattles, cords in hands, crosses or plus shapes, feathers, Greek key, letter-like marks.")
LE=["Paying side by side, in tallies","Exchange desk, Tkaronto port","Woods-grown ginseng","Mass-timber works","Turbine hall, Onguiaahra","Carrying-place freight toll","Clan mothers allot the fields","Export contract woven as a belt","Mohawk ironworkers abroad"]
LI=["Clan house: the hearth line","Grandmother's compartment","Two families, one hearth","Store room: corn and beans","Teenager's alcove","Cooperative office, cradleboard","Clinic: three generations","Immersion class, model longhouse","House council, hearth hall"]
def job(k,labels,title,p):
    inp={"prompt":p}
    for x in ["aspect_ratio","resolution","quality","background","image_urls"]: inp[x]=ref[x]
    return {"key":k,"rows":3,"cols":3,"labels":labels,"section":"life","title":title,"replaces_url":None,"input":inp}
J=[job("hau_eco_grid",LE,"Economy and money: tallies, treaty ports and clan-held land",eco),
   job("hau_int_grid",LI,"Interiors: home, office, clan longhouse apartment",inte)]
for j in J: print(j['key'],len(j['input']['prompt']))
json.dump(J,open(R+'work/r63/jobs.json','w'),indent=1,ensure_ascii=False)
cap={j['key']:{"src":f"work/r63/{j['key']}.jpg","dst":f"work/r63/{j['key']}_captioned.jpg","rows":3,"cols":3,"labels":j['labels']} for j in J}
json.dump(cap,open(R+'work/r63/caption.json','w'),ensure_ascii=False)
