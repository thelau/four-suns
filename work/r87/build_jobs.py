import json
R = "/Users/laurentthevenet/Documents/four-suns/"
# same refs as the Maya model jobs (work/r62, work/r83): everyday wardrobe sheet ba333ec5 + Maya ornament sheet
URLS = ["https://app-uploads.krea.ai/abe41024-3231-495a-9044-e48d99c94a02/ba333ec5-801c-4edb-9c3c-b071375a33ca-image.png",
        "https://app-uploads.krea.ai/abe41024-3231-495a-9044-e48d99c94a02/1792732546726-10e4537e-41ec-435d-b6f6-9c9c338a04e6-ornament_ref.png"]


def head(topic):
    return ("Hyper-realistic documentary photography plate: one image, 3x3 grid of nine equal panels, thin white gutters, no captions. "
            "Natural light, Alexa 35 look. Ichkaansiho', capital of the Maya League, 2035, a drought year: " + topic + ". "
            "Reference image 1 is the wardrobe sheet: dress people from it, copy clothing only. "
            "Reference image 2 is the ornament sheet: every pattern, border and livery uses only these motifs and colours. "
            "NO TEXT RULE: no letters, numbers, glyphs, logos or flags; signs and screens are plain glowing panels. ")


WORLD = ("WORLD: pale limestone, turquoise and achiote-red stucco, banded square pillars, stepped corbel arches, friezes of solid "
         "stepped triangles; terraced garden towers of 10-25 storeys with hammocks and solar lattice crests, never glass; white sacbe "
         "viaducts; dead-flat plain; drought: bare grey and straw forest, cenotes with water far down in wide pale rings; no cars. ")
TRANS = "TRANSPORT: every viaduct is one continuous deck on piers running on to a station or the horizon at both ends; trains on two rails. "
SCALE = ("SCALE: 6 million; tower clusters every few hundred metres to the hazy horizon, ringed by 3-6 storey colonnaded blocks, "
         "grey forest between; wide-panel people under 1/5 frame height. ")
PEOPLE_S = ("PEOPLE: women in white square-neck ipil embroidered turquoise, red, indigo or maize over white underskirt, linen trousers "
            "or indigo wrap skirt; one in five K'iche' in red-purple brocade huipil and ikat corte; men in white shirts with woven bands, "
            "wide white trousers; workers in white mesh heat capes, bare heads; every face differs. ")
PEOPLE_D = ("PEOPLE: women in white square-neck ipiles embroidered turquoise, red, indigo or maize, one in five K'iche' in red-purple brocade huipil and ikat corte; men in white shirts and wide white trousers; workers in white mesh heat capes, bare heads; every face differs. ")
PEOPLE_F = ("PEOPLE: women in white square-neck ipil embroidered turquoise, red, indigo or maize over white underskirt, linen trousers "
            "or indigo wrap skirt, hair in a low bun or one braid; one in five K'iche' in red-purple brocade huipil and ikat corte; men "
            "short-haired in white shirts with woven bands, wide white trousers; teens mix ipil tops with "
            "jeans; jade and brocade mark wealth; elders long flower-hem ipil, coral beads; all ages, every face different. ")


def panels(ps):
    return "PANELS: " + " ".join(f"{i + 1} {t}" for i, t in enumerate(ps))


jobs = []
# ---------- Chapter 1: from above and afar
p1 = [
    'Straight-down satellite view, dry season: a straw-grey limestone plain, the city a pale grey fabric of clusters with olive forest between, the straight north coast with a thin lagoon and pink salt pans, a faint arc of tiny dark sinkhole dots curving round the south of the city from coast to coast.',
    'Dawn at 400 m looking east: low red sun on the flat horizon, haze over endless tower clusters, solar crests catching light.',
    'Dusk at 300 m looking west: orange sky over the flat plain, terraces lit warm, viaducts as lines of lamps.',
    'Drone at 70 m between 20-25 storey garden towers: terraces with hammocks and dry potted shrubs, solar crests, a viaduct far below, towers to the horizon.',
    'Approach from the east over grey forest: a ruler-straight viaduct with a white train banded turquoise and red runs to the towers on the horizon; beside it a straight white road with electric buses, water tankers and cargo tricycles.',
    'From the dry plain, telephoto at 15 km: dead straw maize and burnt stubble in front, grey forest, then hundreds of terraced towers across the whole horizon in heat shimmer.',
    'Night from a tower roof: warm windows in clusters to the horizon, dark forest between, viaducts as lines of turquoise lamps with lit trains.',
    'The sacred zone at 250 m: ONE broad low stepped platform with a long colonnade of banded square pillars along its front and ONE small temple on a stepped base at its back, a ballcourt with two sloping benches beside it, a plaza; old flat-roofed blocks around, towers beyond.',
    'Main interchange at noon from above: a long low limestone hall with lattice clerestories and a solar roof; three viaducts cross the frame edge to edge through its platforms; a bus court under shade sails, tricycle taxi ranks.',
]
pr1 = (head("the city from above and afar") + WORLD + TRANS + SCALE +
       "No foreground people; tiny white-clad figures only. " + panels(p1) +
       " NEVER: mountains, hills, glass or slab towers, towers over 25 storeys, other pyramids or temples, lush green, pools, cobalt, Greek key, cars, labels, borders.")
L1 = ["The northern plain from orbit", "Aerial dawn", "Aerial dusk over the western plain", "At skyline height",
      "Approach by sacbe and road", "Skyline from the dry plain", "Night skyline", "The sacred zone from the air",
      "Itzimná interchange from above"]
jobs.append(("may_atl_above", "Atlas 1: From above and afar", L1, pr1))

# ---------- Chapter 2: districts
p2 = [
    'Old core: a straight street of 2-4 storey courtyard houses in turquoise and red stucco, frieze bands, stepped corbel doorways, water meters by doors; at the street end the long colonnade of the one sacred platform.',
    'Market district at dawn: an open hall of banded pillars under a flat beam roof; stalls of maize, chiles, honey, cacao, gourds and pots; dense shoppers.',
    'Business district: the tallest 20-25 storey garden towers round a shaded plaza; office staff in linen jackets under shade sails.',
    'University quarter: 3-5 storey colonnaded halls with lattice screens round a court with one huge leafless ceiba; students on stone benches.',
    'Coast harbour and water works: a white pier running kilometres out to sea, a two-wing-sail cargo ship at its head; on shore long low solar-roofed desalination halls, lidded round tanks, salt pans.',
    'Low-income towers: close-set 20-25 storey towers with narrow terraces, laundry and hammocks; at their feet a queue at a wall of metered taps, cargo tricycles.',
    'Middle-income towers round a cenote park: a round open sinkhole, dark water far down below a wide pale ring, railings, dry olive trees, families on the rim; 12-18 storey towers around.',
    'High-income garden courts: 10-14 storey towers with deep terraces and walled courts of bare shade trees, a lidded private cistern, residents in fine brocade and jade.',
    'The dry edge: the last towers end at a road; beyond, dead maize, burnt stubble and bare grey forest to the horizon; low solar-roofed data halls ring a deep cenote; a viaduct runs out to the horizon.',
]
pr2 = (head("its districts") + WORLD + TRANS + PEOPLE_D + SCALE +
       "Panels 5, 6, 7 and 9 are wide. " + panels(p2) +
       " NEVER: mountains, glass towers, other temples, slums, lush green, pools, cobalt, Greek key, Roman arches, crosses, cars.")
L2 = ["Old core: T'Hó", "Market district: K'iwik", "Business district: Chuburná", "University quarter: Cholul",
      "Harbour and water works: Chicxulub", "Low-income towers: Kanasín", "Middle-income towers and cenote park: Caucel",
      "High-income garden courts: Temozón", "The dry edge: Tecoh"]
jobs.append(("may_atl_districts", "Atlas 2: Districts", L2, pr2))

# ---------- Chapter 3: people of the city
p3 = [
    'Dawn shift: workers in heat capes and reflective jackets stream out of a tower courtyard; a mother with a small child, a teenager in an ipil top and jeans, an older man with a cloth knotted across his chest.',
    'Trading-house family on a tower terrace: a merchant in a linen jacket with a jade pendant, his wife in a fine brocade ipil with jade beads, their son in an embroidered shirt; cacao in red-slip cups.',
    'Four generations, close: on a hammock terrace a great-grandmother in a long deep-hem ipil with coral beads, her son, a granddaughter in a turquoise-yoked ipil holding a baby.',
    "Students on wide stone steps: Yucatec students in ipil tops with jeans and embroidered shirts, a K'iche' student in brocade huipil, laughing over a folded cream leaf.",
    "K'iche' family, close: a woman in a red-purple brocade huipil, ikat corte and woven belt, hair wrapped in a woven ribbon; her father in a short black wool jacket with red embroidery and a red head cloth; a small daughter.",
    'Mexican residents at a cafe table: a Mexican engineer in a pleated pale guayabera, his Maya wife in a yellow-yoked ipil, his mother in a striped rebozo and plain dress, a child.',
    'Caribbean dockworkers at dawn on a white quay: Afro-Cuban and Jamaican men and women in reflective jackets off a night shift, one woman in a madras-check head tie; cranes banded turquoise and red.',
    'Kusamil islanders, close: a young couple, she in a short white ipil with indigo borders and red shell beads, he in a white shirt with an indigo band and a shell earring; an older island woman behind.',
    'Visitors at the sacred zone gate: grain traders from Columbia in pale open-collar suits and a Brazilian family in bright summer clothes take woven turquoise wristbands from a guide in white ipil.',
]
pr3 = (head("the people of the city") +
       "WORLD: pale limestone, turquoise and achiote-red stucco, banded pillars, friezes of solid stepped triangles, garden towers of 10-25 storeys, flat dry plain, bare grey trees; no glass, no cars. " +
       PEOPLE_F + "Foreigners wear their own dress. Only panels 3, 5 and 8 are close-ups; the rest are medium shots with several people. " + panels(p3) +
       " NEVER: cloned faces, ties, brimmed hats, feathers, lace, roses, Greek key, cobalt, crosses, mountains, lush green.")
L3 = ["Dawn shift: Kanasín", "Trading-house family: Chuburná", "Four generations", "Students: Cholul",
      "K'iche' family from Q'umarkaj", "Mexican residents", "Caribbean dockworkers: Chicxulub", "Kusamil islanders",
      "Visitors from Columbia and Brazil"]
jobs.append(("may_atl_people", "Atlas 3: People of the city", L3, pr3))

# ---------- Chapter 4: day and night (Wednesday 16 May 2035 = 13.1.2.13.1, 8 Imix 9 Sip; heat hours in force)
p4 = [
    'Pre-dawn, dark sky, warm lamps: a long line of residents with jerrycans at a wall of metered taps, each tapping a woven wristband on a small round stone reader; a white tanker at a lidded tank.',
    'Sunrise: a low red sun on the flat horizon behind an open market hall of banded pillars; vendors lay out maize, honey and cacao.',
    'School run, early morning: children in small embroidered tops and shorts walk in a line along a shaded colonnade parents cycling beside.',
    'Heat-hours rush, late morning, wide: a viaduct station packed with dawn-shift workers in heat capes going home before eleven, trains both ways, the deck running on to the horizon, crowds on wide stairs.',
    'Heat hours, noon, wide: a broad street empty in white glare and heat shimmer, shutters shut, shade sails taut; in an open colonnade people rest in hammocks.',
    'The second morning, late afternoon: shutters roll up on a colonnade street; cafes set out low stools; children play hip-ball with a dark rubber ball in the shade.',
    'Dusk, wide: from a tower terrace, the sun sets on the flat western horizon over endless towers lighting up.',
    'Night out in a lamplit courtyard: women in short black ipil dresses with square neck, brocade yoke and a hem of solid turquoise stepped triangles; men in black embroidered shirts; a slit-drum and synth band.',
    'Late night, wide: a convoy of white electric water tankers on a quiet road beside a viaduct with one late train; far off, builders under work lamps on a tower terrace.',
]
pr4 = (head("one day in the hottest weeks, heat hours in force, pre-dawn to late night") + WORLD + TRANS + PEOPLE_D + SCALE + panels(p4) +
       " NEVER: neon, umbrellas, cars, mountains, glass towers, pools, swimmers, lush green, cobalt, Greek key, crosses, candles, brimmed hats, feathers.")
L4 = ["4:30 Pre-dawn water queue", "5:20 Sunrise market", "6:15 School run", "10:40 Heat-hours rush",
      "13:00 Heat hours", "16:15 The second morning", "18:30 Dusk", "21:30 Night out", "1:30 Late night"]
jobs.append(("may_atl_daynight", "Atlas 4: Day and night", L4, pr4))

if __name__ == '__main__':
    out, cap = [], {}
    for k, t, L, p in jobs:
        assert len(p) <= 3200, (k, len(p))
        assert len(L) == 9
        out.append({"key": k, "rows": 3, "cols": 3, "labels": L, "section": "atlas", "title": t, "replaces_url": None,
                    "input": {"prompt": p, "aspect_ratio": "16:9", "resolution": "4K", "quality": "max",
                              "background": "opaque", "image_urls": URLS}})
        cap[k] = {"src": f"work/r87/{k}.jpg", "dst": f"work/r87/{k}_captioned.jpg", "rows": 3, "cols": 3, "labels": L}
        print(k, len(p))
    json.dump(out, open(R + 'work/r87/jobs.json', 'w'), indent=1, ensure_ascii=False)
    json.dump(cap, open(R + 'work/r87/caption.json', 'w'), indent=1, ensure_ascii=False)
