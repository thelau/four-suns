import json,re,sys
# Mexica city atlas, chapters 5-7 (atlas panel, 25 Oct 2026). Brief: reviews/briefs/atlas_brief.md. Prose: canon/mexica/atlas_ch5-7.md
R="/Users/laurentthevenet/Documents/four-suns/"
URLS=["https://app-uploads.krea.ai/abe41024-3231-495a-9044-e48d99c94a02/30fa30e0-821e-49e0-b376-2aa9244e76c5-image.png",
"https://app-uploads.krea.ai/abe41024-3231-495a-9044-e48d99c94a02/1792732610501-ce2aab81-2620-4dc2-bf6b-5f030ff7f213-ornament_ref.png"]
def head(topic):
    return ("Hyper-realistic documentary photography plate: one image, 3x3 grid of nine equal panels, thin white gutters, no captions. "
    "Natural light, true colour, ARRI Alexa 35 look. Tenochtitlan 2035, "+topic+". "
    "Reference image 1 is the wardrobe sheet: dress people from it, copy clothing only. "
    "Reference image 2 is the ornament sheet: every pattern, border and livery uses only these motifs and colours. "
    "NO TEXT RULE: no letters, numbers, glyphs, logos or flags; signs and screens are plain glowing panels. ")
jobs=[]
WORLD=("WORLD: stepped talud-based stacks of red tezontle and ochre, cream or turquoise stucco, bronze louvres, planted setbacks, even far away (never glass, brick or slabs); stone canals; no cars. ")
ORN="ORNAMENT: only xicalcoliuhqui bands ending in a ROUND SPIRAL HOOK, chevrons, eye bands. "
PEOPLE=("PEOPLE: men short hair or small topknot, wrap jackets, quilted vests; women high bun or two raised twists, never braids, cropped quilted jackets or huipils; "
"elders cream huipils, ear spools; workers indigo coveralls; all ages, every face different. ")
# ---------- Chapter 5: Inside the transport
p5=[
"Maglev interior, quilted benches; through wide windows the open lake and the twin-track stone causeway running back to the far shore and ahead to the island towers.",
"Elevated platform over a canal: a turquoise train under a tezontle canopy, jade quake-assembly lines; both tracks run out past the platform ends across the city to the horizon.",
"Cable-car cabin: riders on facing benches; ahead the one cable runs over two slender towers to a station on a tower setback where the line ends; its parallel return span carries cabins back.",
"Solar water-bus cabin: side benches, open windows, a crew member in indigo at the bow; the stone canal runs ahead between towers to the next pier.",
"Serpent incline: inside the stepped-floor funicular car on a tower's stepped flank; through the window its twin rails run down to a canal station and up to a station on a high setback.",
"Vertical bus: inside a single-deck bus on a spiral ramp in a stack's planted atrium; ahead the ramp curves upward, below its turns descend to the ground stop; seated elders, a schoolgirl.",
"Cargo trike: pedal tricycle, two front wheels under a low rounded pale box with one hook band, slim tyres; a bare-headed rider in a red-ochre coverall on a canal cycleway; a low delivery robot.",
"Port hall, Acapolco: a long louvred tezontle hall open to a quay where a white ship with tall rigid wing sails is moored; travellers with luggage, a Chinese family, a Maynila couple.",
"Night tram: a short battery tram, plain front, two lamps, at a lit stop on a wet stone avenue; flush rails run ahead to the next stop and back into the distance, no wires; nurses in pale jade board.",
]
pr5=(head("inside the transport")+WORLD+ORN+
 "VEHICLES: battery-electric composite bodies, turquoise or red liveries, plain fronts with lamps only. "
 "TRANSPORT: every track and cable continues both ways to a station, portal or the horizon; nothing emerges from a wall; each cable-car line is ONE cable loop on slender towers, two parallel spans never crossing, every cabin hung from it. "
 +PEOPLE+"No close-ups. PANELS in order: "+" ".join(f"{i+1} {t}" for i,t in enumerate(p5))+
 " NEVER: text, lines ending in the air, crossing cables, wire webs, cars, double-deckers, Western subway kit, Greek key, braids.")
L5=["Causeway maglev, over the lake","Elevated rail platform","Cable-car cabin and its station","Water-bus cabin","Serpent incline","Vertical bus","Cargo trike","Silver Route port hall, Acapolco","Night tram, Tlacopan causeway"]
jobs.append(("mex_atl_transport","Atlas 5: Inside the transport",L5,pr5))
# ---------- Chapter 6: Seasons
p6=[
"January dawn: thin hoarfrost on the bed edges, steam-mist off the canal, both volcanoes snow-white in a clear pink sky; farmers in quilted hoods, breath visible.",
"Toxcatl, January sun: a canal procession, dancers in garlands of white popped maize over quilted jackets, a youth in a knotted cream mantle playing a clay flute, elders with censers.",
"May heat: the lake at its lowest, water four steps below the stain, a pale salt crust; heat haze, dusty yellow sky, towers behind the dike; people in awning shade.",
"First rains, June: big first drops darken the dusty paving, vendors pull covers over stalls, children look up laughing; a towering storm cloud over the corner tower.",
"August storm: lush tall maize and greens; a black cloud with a grey curtain of rain and hail over the city beyond, volcanoes hidden; farmers in clear rubber capes hurry a barge.",
"Late September: beds of orange marigolds and red amaranth being cut, washed blue sky, both volcanoes freshly white.",
"October: the lake at its highest, water one step below the stain, sluice gates open; clear air, towers sharp behind; families on the steps.",
"Izcalli night: in a calpolli hall courtyard an elder drills fire on a board laid on a stone hearth; families light small clay lamps from it to carry home; lit windows above.",
"Nemontemi: the canal street empty on a bright morning, shutters closed, stalls covered, water-buses moored in a row, canal brim-full; one elder in a doorway, grackles.",
]
pr6=(head("a year of seasons at 2,240 m")+WORLD+ORN+PEOPLE+
 "CLIMATE: dry November to May; rains late May to mid-October, afternoon storms with visible rain. "
 "FESTIVE (2, 8): knotted cream mantles with black xicalcoliuhqui borders, elders' long-handled clay censers smoking from the bowl. "
 "SAME PLACES: 1, 5, 6 one chinampa view east to the two volcanoes; 3, 7 the same stone stairs of the Texcoco dike, a dark high-water stain; 2, 4, 9 one Island canal street, a turquoise corner tower. "
 "Wide panels 3, 5, 7: city to the hazy horizon, people under 1/5 frame height; no close-ups. PANELS in order: "+" ".join(f"{i+1} {t}" for i,t in enumerate(p6))+
 " NEVER: snow on streets, autumn leaf colours, Christmas or Day of the Dead decor, umbrellas, pyramids, domes, weeping willows, Greek key, braids.")
L6=["January dawn: the dry cold","Toxcatl in the cold season","May heat: the lake at its lowest","First rains","Peak rains: an afternoon storm","End of the rains: the flower harvest","October: the lake at its highest","Izcalli: the yearly fire","Nemontemi: the empty days"]
jobs.append(("mex_atl_seasons","Atlas 6: Seasons",L6,pr6))
# ---------- Chapter 7: Tourists and visitors
p7=[
"Templo Mayor west plaza, wide: visitors lay marigolds at the stair foot, Tlaxcaltecs and Maya women look up; only priests in black tunics on the stairs; stacks to the horizon.",
"Xochimilco: Purepecha and Atlantic Republic visitors walk a chinampa bed with a farmer, buying seedlings; upright ahuejotes, a flat electric barge.",
"Cholollan, wide: pilgrims, Maya and Andean among them, climb a path up the vast low grassy terraced mound to a small round white temple with conical thatch; snowy Popocatepetl beyond.",
"Acapolco quay: a Maynila family and a few Chinese travellers come down a gangway from a white ship with tall rigid wing sails; green bay hills.",
"Guest house, close: in a calpolli guest-house courtyard an elder host greets an Andean family; quilted stucco benches, a quake bag by each door.",
"Tlatelolco market: a Mexica woman guide raises a short staff topped with a turquoise disc; her Atlantic Republic group follows between maize and chilli stalls.",
"Featherwork stall, close: an amanteca woman shows small turquoise, red and green feather-mosaic discs to a Maynila couple and a Chinese woman.",
"Nonoalco arrival hall: a serpent-nosed train at the platform, tracks running out into daylight; relatives hang flower garlands on arriving Tlaxcaltec and Maya guests.",
"Tour boat, golden hour: an open solar-roofed launch on a broad canal between towers, a guide with the turquoise-disc staff, northern Mexica and Andean visitors.",
]
pr7=(head("tourists and visitors")+WORLD+ORN+
 "TEMPLO MAYOR: ONE white stepped pyramid, TWO parallel stairs, blue-white Tlaloc shrine left, red-white Huitzilopochtli right, serpent wall, small round Ehecatl temple with a conical roof. "
 "HOSTS: Mexica, women's hair in a high bun or two raised twists. "
 "VISITORS, all of this world: Tlaxcaltecs in cream mantles with broad red-and-white borders; Purepecha in dark indigo, copper ear ornaments; Maya women in white ipils with an embroidered yoke, low bun; Andeans in wrap jackets with separate tocapu squares, women's hair under a folded cloth; Atlantic Republic people in plain coats plus one local piece; Maynila women in loose headscarves and long tunics over sarongs, men in brimless caps; Chinese in plain modern jackets. "
 "Only 5 and 7 are close-ups; every face different. PANELS in order: "+" ".join(f"{i+1} {t}" for i,t in enumerate(p7))+
 " NEVER: phones, cameras, brimmed hats, sombreros, ponchos, feather headdresses, churches, painted boat arches, extra pyramids, lines ending in the air, braids, Greek key.")
L7=["Visitors at the Templo Mayor","Chinampa visit, Xochimilco","Pilgrims at Cholollan","Arriving at Acapolco","A calpolli guest house","A guide and her group, Tlatelolco","Featherwork stalls, Amantlan","Arrival hall, Nonoalco","Tour boat on the Island canals"]
jobs.append(("mex_atl_tourists","Atlas 7: Tourists and visitors",L7,pr7))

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
    cap[k]={"src":f"work/r90/{k}.jpg","dst":f"work/r90/{k}_captioned.jpg","rows":3,"cols":3,"labels":L}
if '--write' in sys.argv:
    json.dump(out,open(R+'work/r90/jobs.json','w'),indent=1,ensure_ascii=False)
    json.dump(cap,open(R+'work/r90/caption.json','w'),indent=1,ensure_ascii=False)
    print('written')
