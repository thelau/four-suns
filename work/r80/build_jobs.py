import json,re,sys
R='/Users/laurentthevenet/Documents/four-suns/'
URLS=["https://app-uploads.krea.ai/abe41024-3231-495a-9044-e48d99c94a02/30fa30e0-821e-49e0-b376-2aa9244e76c5-image.png",
"https://app-uploads.krea.ai/abe41024-3231-495a-9044-e48d99c94a02/1792732610501-ce2aab81-2620-4dc2-bf6b-5f030ff7f213-ornament_ref.png"]
def head(topic):
    return ("Hyper-realistic documentary photography plate: one image, 3x3 grid of nine equal panels, thin white gutters, no captions. "
    "Natural light, true colour, ARRI Alexa 35 look. Tenochtitlan 2035, "+topic+". "
    "Reference image 1 is the wardrobe sheet: dress people from it, copy clothing only. "
    "Reference image 2 is the ornament sheet: every pattern, border and livery uses only these motifs and colours. "
    "NO TEXT RULE: no letters, numbers, glyphs, logos or flags; signs and screens are plain glowing panels. ")
WORLD=("WORLD: talud-based residential stacks of porous red tezontle and lime stucco in ochre, cream and turquoise (never brick, glass or pyramid shapes), tablero bands, bronze louvres, planted setbacks, roof gardens; "
"stone canals; upright ahuejote rows; electric water-buses, elevated rail, cable cars, bicycles; no cars. ")
ORN="ORNAMENT: only xicalcoliuhqui bands whose steps end in a ROUND SPIRAL HOOK, chevrons, eye bands. "
TRANS=("TRANSPORT: rail viaducts continue both ways to a station, portal or the horizon; each cable-car line is ONE cable on towers, parallel spans never crossing, every cabin hung from it. ")
SCALE=("SCALE: 30 million; city unbroken to the hazy horizon except the open lake, 20-40 storey clusters every kilometre; wide-panel people under 1/5 frame height. ")
PEOPLE_S=("PEOPLE: men short hair or small topknot, wrap jackets, quilted vests; women high bun or two raised twists, never braids, cropped quilted turquoise or red-ochre jackets or huipils; "
"workers quilted indigo coveralls; varied ages, every face different. ")
PEOPLE_F=("PEOPLE: men short hair or a small topknot, clean-shaven, charcoal, indigo or cream wrap jackets with a jade brooch, quilted vests; "
"women high bun or two raised twists, never braids, cropped quilted turquoise or red-ochre jackets, cream wrap trousers or square-neck huipils; "
"elders long cream huipils, red wrap skirts, turquoise ear spools; children cream quilted jackets; 40/40/20 canon, mixed, plain basics; all ages, every face different. ")

jobs=[]
# ---------- Chapter 1
p1=[
"Straight-down satellite view, dry season: the Valley ringed by forested mountains, the city a red-grey fabric filling its west and north, olive Lake Texcoco east behind one straight dike, a fresh lake with a fine chinampa grid south, snowy volcanoes south-east.",
"Dawn at 600 m looking south-east: sun beside snowy Iztaccihuatl and smoking Popocatepetl, mist over endless tower clusters.",
"Approach low over Lake Texcoco looking west: a straight causeway with a rail viaduct, a white serpent-nosed train and a cycleway, crossing open water to a wall of towers.",
"Drone at 150 m between 30-40 storey stacks: setback and roof gardens with tiny figures; one cable-car line runs tower to tower into the distance; a canal far below.",
"From the west at 250 m: the walled Templo Mayor, ONE stepped pyramid with TWO parallel stairs to two small shrine houses on one summit, blue-white Tlaloc left, red-white Huitzilopochtli right, serpent wall, a small low round Ehecatl temple with a conical roof facing it; a plaza of small figures; stacks all round to the horizon.",
"Main interchange from above at noon: a long low tezontle hall with a louvred roof, three rail viaducts curving in from the frame edges, a water-bus basin with piers, a cable-car line ending on the hall roof.",
"Late afternoon from a ferry on Lake Texcoco, looking west: the long low stone dike with talud-walled solar-roofed halls, the towers behind running edge to edge in haze.",
"Dusk at 300 m over Xochimilco looking north: green chinampa beds and canals staked with upright ahuejotes in front, the lit city running to the horizon under an orange sky.",
"Night from the northern hills: millions of warm windows to the horizon, one-directional turquoise light lines on canals and viaducts, glowing cable-car cabins.",
]
pr1=(head("the city from above and afar")+WORLD+ORN+TRANS+SCALE+
 "No foreground people. PANELS in order: "+" ".join(f"{i+1} {t}" for i,t in enumerate(p1))+
 " NEVER: other pyramids, temples or domes, glass towers, brick, cars, weeping willows, map labels, Greek key.")
L1=["The Valley of Mexico from orbit","Dawn over the volcanoes","Approach: the Tetzcoco causeway","At skyline height","The sacred zone from the air","Nonoalco interchange from above","The city from Lake Texcoco","Dusk over the Xochimilco chinampas","Night skyline from the north"]
jobs.append(("mex_atl_above","Atlas 1: From above and afar",L1,pr1))
# ---------- Chapter 2
p2=[
"Old core, the Island: a canal beside a street, 3-5 storey flat-roofed courtyard houses of tezontle and cream stucco with talud bases, tablero friezes, square doorways; moored boats, residents.",
"Business district, Tlatelolco: plain 30-40 storey stacks with deep louvres round a plaza; office workers and merchants in plain dark indigo wraps with slim black staffs.",
"Market streets: rows of cream awnings by trade, maize, chillies, flowers, pots, cloth, under tower setbacks; boats unloading at the canal; dense shoppers.",
"University quarter, Coyohuacan: 4-8 storey colonnaded stucco halls round courts on black lava-rock gardens; students on wide stucco steps, bicycles in rows.",
"Freight port, Azcapotzalco: a canal basin of electric barges, gantry cranes and plain containers, freight tracks running to the horizon, solar sawtooth workshop roofs.",
"Working tower belt, Ecatepec: 20-30 storey stacks close together in plain stucco, laundry and planters on every setback, a busy quay of cargo trikes, a school yard.",
"Waterfront, Iztapalapa: 12-25 storey stacks with roof gardens along a stone quay on the open fresh lake; families, cyclists, water-buses at a pier.",
"Chapoltepec: a park of massive broad ahuehuete cypresses and lawns, picnicking families; beyond, the wealthy hillside of low 6-10 storey blocks with deep terrace gardens.",
"City edge, Cuauhtitlan: the last 10-20 storey stacks end at tall maize and rows of blue-grey maguey; a rail viaduct runs out across the fields to the horizon.",
]
pr2=(head("its districts")+WORLD+ORN+TRANS+PEOPLE_S+SCALE+
 "Panels 2, 5, 6, 7, 9 are wide. PANELS in order: "+" ".join(f"{i+1} {t}" for i,t in enumerate(p2))+
 " NEVER: pyramids, temples, domes, churches, arches, glass towers, brick, cars, shanty towns, weeping willows, Greek key, braids.")
L2=["Old core: the Island","Business district: Tlatelolco","Market streets","University quarter: Coyohuacan","Freight port: Azcapotzalco","Working tower belt: Ecatepec","Waterfront towers: Iztapalapa","Chapoltepec park and terraces","City edge: Cuauhtitlan"]
jobs.append(("mex_atl_districts","Atlas 2: Districts",L2,pr2))
# ---------- Chapter 3
p3=[
"Shift start, 7 am: a working calpolli streams down a tower quay to a water-bus: dock workers in quilted indigo and red-ochre coveralls and rubber boots, a mother and small child, a teen in basics with a jade brooch.",
"Quiet wealth, Tlacopan plaza at noon: merchants in plain dark indigo wraps with slim black staffs, a steward in a charcoal robe with a cream eye-band collar, young officials in cream.",
"Four generations, close: on a roof-garden bench a great-grandmother with turquoise ear spools, her son, and a granddaughter in a turquoise jacket holding a baby.",
"Chinampa crew, Xochimilco: men and women in quilted coveralls stake a mud bed with ahuejote saplings and load greens onto a flat electric barge.",
"Students, close: on wide stucco steps a Purepecha student in dark indigo with copper ear ornaments laughs with Mexica classmates.",
"A Tlaxcaltec family leaves a red-and-white banded doorway onto a canal street: red-and-white bordered mantles over wrap jackets, three generations.",
"Cacao hall: a Maya trader in a white square-neck ipil with a turquoise embroidered yoke, hair in a low bun, bargains with Andean buyers: a man in a charcoal wrap jacket with a band of separate tocapu squares, a woman in an indigo dress, shawl pinned with a round silver pin, hair under a folded cloth.",
"Embassy-row water-bus stop: an Atlantic Republic couple, one of African and one of European descent, in plain grey and navy coats, one quilted vest; a Maynila family, the woman in a loose headscarf and long tunic over a woven-border sarong, the man in a collarless tunic and black brimless cap.",
"Chinese quarter, close: at a red lacquered gate, a Chinese-Mexica family: grandmother in a grey high-collar jacket, father in an indigo wrap, teenage daughter in a red-ochre quilted jacket.",
]
pr3=(head("the people of the city")+"WORLD: talud-based tezontle and stucco stacks (never brick or glass), bronze louvres, setback gardens, stone canals; no cars. "+ORN+PEOPLE_F+
 "Only panels 3, 5, 9 are close-ups; the rest are medium shots with many people. PANELS in order: "+" ".join(f"{i+1} {t}" for i,t in enumerate(p3))+
 " NEVER: cloned faces, suits and ties, brimmed hats, feather headdresses, Qing costume, Spanish colonial dress, pyramids, Greek key, braids.")
L3=["Shift start: a working calpolli","Quiet wealth: Tlacopan","Four generations","Chinampa crew, Xochimilco","Students: a Purepecha classmate","Tlaxcaltec family","Maya and Andean traders","Atlantic Republic and Maynila residents","Chinese-Mexica family"]
jobs.append(("mex_atl_people","Atlas 3: People of the city",L3,pr3))
# ---------- Chapter 4
p4=[
"Pre-dawn, wide: a wholesale canal basin under warm work lamps; electric chinampa barges unload maize, greens and marigolds; porters in coveralls; a lit train passes on its viaduct behind.",
"Dawn: a tower roof garden; an elder woman sweeps, grackles on the parapet; beyond, sunrise over the volcanoes and endless towers in mist.",
"School run: children in cream quilted jackets with turquoise chevron trim walk in a line along a canal path, parents cycling beside.",
"Midday meal: a market eating court; workers on long benches eat tamales and blue tortillas with turkey; women at clay comals; atole in gourd cups.",
"Afternoon downpour: people in clear rubber rain capes cross a footbridge, rain pours off bronze louvres into the canal.",
"Evening rush, wide: an elevated interchange over a canal basin; a white train at a crowded platform, its viaduct continuing both ways to the horizon; crowds on wide stairs to water-bus piers.",
"Dusk, wide: a broad canal at blue hour; thousands of windows lighting up, families on quays, one turquoise one-directional light line, pink volcanoes far off.",
"Night out: a canal street of chocolate houses under warm lamps; women in black wrapped column dresses with turquoise eye-band collars or one-shoulder red lacquered rubber tops with quilted skirts, men in long cream wrap coats; a slit-drum player; elders drink pulque at a low table.",
"Late night: an empty wet quay, one night water-bus at a lit pier, two unarmed constables in short red-ochre quilted vests with black staffs, a low rounded delivery robot.",
]
pr4=(head("one rainy-season day, pre-dawn to late night")+WORLD+ORN+TRANS+PEOPLE_S+SCALE+
 "PANELS in order: "+" ".join(f"{i+1} {t}" for i,t in enumerate(p4))+
 " NEVER: neon, umbrellas, cars, pyramids, glass towers, brick, brimmed hats, pigeons, Greek key, braids.")
L4=["5:00 Pre-dawn barges","7:15 Dawn on the roof garden","8:00 School run","13:30 Midday meal","16:30 Afternoon downpour","18:30 Evening rush","19:45 Dusk","22:30 Night out","2:30 Late night"]
jobs.append(("mex_atl_daynight","Atlas 4: Day and night",L4,pr4))

out=[];cap={}
for k,t,L,p in jobs:
    print(k,len(p))
    body=p[p.index('PANELS'):p.index('NEVER:')]; body=body[body.index(':')+1:].strip()
    parts=re.split(r'(?:(?<=\.)|(?<=^))\s*(?=[1-9] [A-Z])',body)
    n=[int(re.match(r'([1-9]) ',s.strip()).group(1)) for s in parts if re.match(r'([1-9]) ',s.strip())]
    assert n==list(range(1,10)),(k,n)
    assert len(L)==9
    out.append({"key":k,"rows":3,"cols":3,"labels":L,"section":"atlas","title":t,"replaces_url":None,
      "input":{"prompt":p,"aspect_ratio":"16:9","resolution":"4K","quality":"max","background":"opaque","image_urls":URLS}})
    cap[k]={"src":f"work/r80/{k}.jpg","dst":f"work/r80/{k}_captioned.jpg","rows":3,"cols":3,"labels":L}
if '--write' in sys.argv:
    json.dump(out,open(R+'work/r80/jobs.json','w'),indent=1,ensure_ascii=False)
    json.dump(cap,open(R+'work/r80/caption.json','w'),indent=1,ensure_ascii=False)
    print('written')
