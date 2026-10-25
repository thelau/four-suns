"""Haudenosaunee city atlas, chapters 1-4 (Onondaga). python3 -I build_jobs.py [--write]"""
import json,re,sys
R="/Users/laurentthevenet/Documents/four-suns/"
M=json.load(open(R+"renders/manifest.json"))
URLS=[M["references"]["hau_everyday_sheet_v2"],   # corrected everyday wardrobe sheet (no tree/scene prints)
"https://app-uploads.krea.ai/abe41024-3231-495a-9044-e48d99c94a02/1792732546232-723d9d1b-3e61-45e3-bf24-83ffd029b4e7-ornament_ref.png"]
def head(topic):
    return ("Hyper-realistic documentary photography plate: one image, 3x3 grid of nine equal panels, thin white gutters, no captions. "
    "True colour, ARRI Alexa 35 look. Onondaga 2035, "+topic+". "
    "Reference image 1 is the wardrobe sheet: dress people from it, copy clothing only. "
    "Reference image 2 is the ornament sheet: every pattern, border and livery uses only these motifs and colours. "
    "NO TEXT RULE: no letters, numbers, glyphs, logos or flags; signs and screens plain glow. ")
CLOTH=("CLOTHING: no tree, pine, conifer or fir shape and no landscape or skyline scene print on any garment or bag; plackets carry only small "
"round sun discs, crescent moons and five-point stars in plain bead dots; sweaters plain dark wool with beaded diamond hems; plaques show a plain turtle never antlers. ")
WORLD=("WORLD: long 3-5 storey longhouse blocks under continuous dark-shingle barrel roofs, ridge skylights, timber gables with a wampum band, "
"deck galleries; nothing taller but one slender timber lookout; tram streets and greenways; forest-green and oxblood liveries; no cars; "
"one sacred zone, the white-pine grove; ornament only wampum bead rows and linked diamonds. ")
TRANS="Rail and tram lines run on to a station or the horizon. "
SCALE=("SCALE: 1.6 million; large through extent, never height: parallel barrel-roof rows repeat to the hazy horizon; wide-panel people under 1/5 frame height. ")
PEOPLE=("PEOPLE: women in charcoal jackets with navy beaded plackets or floral-beaded tunics over ribbon skirts, bun or braids; men in charcoal "
"wrap jackets with woven borders, short hair; youth in olive or black quilted bombers with floral beadwork; elders in black velvet beaded "
"overdresses; children in red-ribbon quilted tunics; moccasin boots; every face different. ")
NEV="NEVER: pitched or flat roofs, over five storeys, cars, flags, banners, Greek key, masks"

jobs=[]
# ---------- Chapter 1
p1=[
"Straight-down satellite view, early autumn: small narrow Onondaga Lake, no islands, the city a fine-ribbed grey band of parallel rows running 30 km east-west along its south shore, rail lines, forests, fields, larger Oneida Lake top right.",
"January at 400 m: snow on hundreds of parallel barrel roofs to the horizon, steam from heat plants, the lake edge frozen.",
"July evening at 400 m: green trees in every greenway between the rows, Three Sisters plots, the small lake glittering, rows fading into haze.",
"Drone at roof height: solar strips and ridge skylights in long lines, deck galleries, a tram street below, roofs repeating to the vanishing point.",
"Approach by corridor rail from the east: a forest-green train on a concrete box-girder viaduct over a floodplain, the track receding behind and reaching the first rows ahead.",
"From the lake ferry: a forest-green and oxblood electric catamaran; the close shore lined edge to edge with low waterfront rows, the one timber lookout, the dark pine grove.",
"Main hub from above at noon: a long barrel-vaulted glulam hall where the corridor rail, two tram lines and the ferry piers meet, tracks running out both ways, crowds.",
"The sacred zone from 300 m: a grove of tall old white pines above the roofs, a one-storey grey elm-bark longhouse in its clearing; outside it the open council ground and the long low Grand Council hall; rows all round.",
"Night from the southern hills: thousands of glowing ridge-skylight lines down to the dark lake, lit tram streets, a lit train on its viaduct.",
]
pr1=(head("the city from above and afar")+CLOTH+WORLD+TRANS+SCALE+
 "No foreground people. PANELS: "+" ".join(f"{i+1} {t}" for i,t in enumerate(p1))+
 " "+NEV+", skyscrapers, islands, steel trusses, map labels.")
L1=["Onondaga Lake and the corridor from orbit","Winter: snow on the rows","Summer: the greenways in leaf","At roof height","Approach by corridor rail","From the lake ferry","Lake End interchange from above","The pine grove and the council ground","Night skyline from the southern hills"]
jobs.append(("hau_atl_above","Atlas 1: From above and afar",L1,pr1))
# ---------- Chapter 2
p2=[
"Council ground edge: a wide mown ground with low stone kerbs, the timber gable of the long Grand Council hall, the pine grove behind; staff in charcoal long coats with beaded collars.",
"Treaty quarter, business district: 5-storey cooperative halls with deep timber galleries round a paved square; staff in charcoal long coats meet foreign envoys in grey and navy coats.",
"Clan-house rows: a tram street of 4-storey blocks, a rigid clan plaque by each door, children on the galleries, a grandmother on a bench.",
"University on the south hill: long barrel-roofed halls round a lawn quad, students on stone steps.",
"Harbour quarter at Lake End: forest-green electric ferries at timber piers, a quay promenade, waterfront rows with gallery cafes.",
"Mass-timber works, west shore: long glulam barrel sheds, a gantry crane over a freight siding, workers in tan quilted jackets and beaded-band hard hats.",
"Market street: a long covered gallery street, stalls of corn-flour sacks, squash, beans, maple sugar, beadwork; dense shoppers.",
"Onondaga Creek greenway: the creek running free through a broad green band, a glulam footbridge, walkers and cyclists, rows on both sides.",
"Edge of the corridor: the last rows end at a maple sugar bush and harvested fields; the rail viaduct and the greenway run on east to the horizon.",
]
pr2=(head("its districts, late September")+CLOTH+WORLD+TRANS+PEOPLE+SCALE+
 "Panels 2, 5, 7, 9 are wide. PANELS: "+" ".join(f"{i+1} {t}" for i,t in enumerate(p2))+
 " "+NEV+", feathers.")
L2=["Council ground edge","Salt Springs treaty quarter","Clan-house rows","University on the south hill","Harbour and ferry quarter, Lake End","Mass-timber works, west shore","Market street","Onondaga Creek greenway","Edge of the corridor"]
jobs.append(("hau_atl_districts","Atlas 2: Districts",L2,pr2))
# ---------- Chapter 3
p3=[
"A clan house at its door: the women of one family line before their block, a clan mother of seventy in black velvet beadwork, daughters in placket jackets, granddaughters in olive bombers, small children, two husbands at the side; a plain turtle plaque by the door.",
"Morning tram stop, wide: dozens of commuters of every age, a tram arriving, rows behind.",
"Close: two elders on a greenway bench, a woman of ninety in black velvet with a cane and her brother of eighty-five in a charcoal wrap coat, laughing.",
"University steps: students between classes in bombers and beaded tunics, a young man in a plain dark wool sweater.",
"Shift change at the timber works: women and men in tan quilted jackets, harness and beaded-band hard hats leave a glulam shed, an apprentice beside a grey-haired forewoman.",
"Treaty quarter: an Abenaki family, the mother's dark coat with white-and-blue double-curve beadwork at cuffs and collar, beside a Mahican family in dark wool coats with rows of small silver brooches.",
"Greenway: a Quebec family and a New England family in plain grey and navy wool coats and scarves, bare-headed, undyed pouches, with an Onondaga guide.",
"Close, ginseng grading hall: a Chinese buyer of fifty in a grey high-collar jacket and a young colleague in a dark padded jacket examine a dried forked root on an elm tray with an Onondaga grader.",
"Close, ferry pier: an Anishinaabe father with a floral-beaded shoulder bag over a grey wool coat, his Onondaga wife in a placket jacket, their two children.",
]
pr3=(head("the people of the city, early October")+CLOTH+"WORLD: 3-5 storey barrel-roofed longhouse blocks, timber galleries, tram streets, greenways; no cars. "+PEOPLE+
 "Only panels 3, 8, 9 are close-ups; the rest show many people. PANELS: "+" ".join(f"{i+1} {t}" for i,t in enumerate(p3))+
 " NEVER: cloned faces, feathers on women, headdresses, suits and ties, brimmed hats, buckskin fringe, pitched roofs, flags, Greek key, masks.")
L3=["A clan house at its door","Morning tram stop, eastern rows","Elders","University students","Shift change at the timber works","Abenaki and Mahican families","Quebec and New England households","Chinese ginseng buyers","An Anishinaabe-Onondaga family"]
jobs.append(("hau_atl_people","Atlas 3: People of the city",L3,pr3))
# ---------- Chapter 4
p4=[
"Pre-dawn, wide: the market loading dock under warm work lamps, a freight tram unloading crates of greens and plain corn-flour sacks; porters in tan quilted jackets.",
"Sunrise: mist on the small lake, the first ferry leaving a timber pier, waterfront rows catching pink light, tiny early walkers.",
"School morning: children of six to ten stand in a ring in a schoolyard while a young teacher speaks the morning thanks, their devices face-down in a black-ash basket.",
"Midday: a ground-floor hearth hall, workers and elders on long benches eat corn soup and cornbread from wooden bowls, a low stone hearth.",
"Afternoon: young men practise lacrosse with wooden sticks by a greenway, grandmothers watching from a bank, new spring leaves.",
"Evening rush, wide: a forest-green corridor train at a crowded barrel-vaulted platform, trams in sequence outside, crowds on stairs to the ferry piers; tracks run on both ways.",
"Dusk, wide: blue hour over the rows, ridge skylights lighting in long dotted lines to the horizon, lit tram streets.",
"Night out: a social dance in a barrel-vaulted hall, young women in short black beaded overdresses, platform boots and braids, young men in black frock coats, a water-drum singer.",
"Late night: an empty tram street, one night tram at a lit stop, two night-shift workers walking home, a red fox under a lamp.",
]
pr4=(head("a spring weekday in May, pre-dawn to late night")+CLOTH+WORLD+TRANS+PEOPLE+SCALE+
 "PANELS: "+" ".join(f"{i+1} {t}" for i,t in enumerate(p4))+
 " "+NEV+", neon, feathers, rattles.")
L4=["3:50 Pre-dawn at the market dock","4:50 Sunrise on the lake","7:40 School morning","12:10 Midday in the hearth hall","15:30 Lacrosse practice","17:10 Evening rush, Lake End","19:30 Dusk over the rows","21:30 Night out: a social dance","1:30 Late night"]
jobs.append(("hau_atl_daynight","Atlas 4: Day and night",L4,pr4))

out=[];cap={}
for k,t,L,p in jobs:
    print(k,len(p))
    assert len(p)<=3200,(k,len(p))
    body=p[p.index('PANELS'):p.index('NEVER:')]; body=body[body.index(':')+1:].strip()
    parts=re.split(r'(?:(?<=\.)|(?<=^))\s*(?=[1-9] [A-Z])',body)
    n=[int(re.match(r'([1-9]) ',s.strip()).group(1)) for s in parts if re.match(r'([1-9]) ',s.strip())]
    assert n==list(range(1,10)),(k,n)
    assert len(L)==9
    out.append({"key":k,"rows":3,"cols":3,"labels":L,"section":"atlas","title":t,"replaces_url":None,
      "input":{"prompt":p,"aspect_ratio":"16:9","resolution":"4K","quality":"max","background":"opaque","image_urls":URLS}})
    cap[k]={"src":f"work/r89/{k}.jpg","dst":f"work/r89/{k}_captioned.jpg","rows":3,"cols":3,"labels":L}
if '--write' in sys.argv:
    json.dump(out,open(R+'work/r89/jobs.json','w'),indent=1,ensure_ascii=False)
    json.dump(cap,open(R+'work/r89/caption.json','w'),indent=1,ensure_ascii=False)
    print('written')
