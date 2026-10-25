import json, re, sys
# Maya remaining roadmap grids, atlas chapters 8-11 (expert panel, 25 Oct 2026). Brief: reviews/briefs/atlas_brief.md.
# Prose: canon/maya/leftovers.md. Same skeleton and refs as work/r95 (everyday wardrobe sheet ba333ec5 + Maya ornament sheet).
R = "/Users/laurentthevenet/Documents/four-suns/"
URLS = ["https://app-uploads.krea.ai/abe41024-3231-495a-9044-e48d99c94a02/ba333ec5-801c-4edb-9c3c-b071375a33ca-image.png",
        "https://app-uploads.krea.ai/abe41024-3231-495a-9044-e48d99c94a02/1792732546726-10e4537e-41ec-435d-b6f6-9c9c338a04e6-ornament_ref.png"]


def head(topic):
    return ("Hyper-realistic documentary photography plate: one image, 3x3 grid of nine equal panels, thin white gutters, no captions. "
            "Natural light, Alexa 35 look. The Maya League, 2035, a drought year: " + topic + ". "
            "Reference image 1 is the wardrobe sheet: dress people from it, copy clothing only. "
            "Reference image 2 is the ornament sheet: every pattern, border and livery uses only these motifs and colours. "
            "NO TEXT RULE: no letters, numbers, glyphs, logos or flags; signs and screens are plain glowing panels. ")


WORLD = ("WORLD: pale limestone, turquoise and achiote-red stucco, banded square pillars, corbel arches, friezes of solid stepped "
         "triangles; terraced garden towers of 10-25 storeys with solar lattice crests, never glass; dead-flat plain; dry grey, olive "
         "and straw forest; cenote water far down in wide pale rings; no cars. ")
PEOPLE = ("PEOPLE: women in white ipiles embroidered turquoise, red or maize, one in five K'iche' in brocade huipil and ikat corte; "
          "men in white; workers bare-headed; never a rebozo or hooded shawl. ")
FACES = "Every face different, clear eyes, five-fingered hands. "


def panels(ps):
    return "PANELS: " + " ".join(f"{i + 1} {t}" for i, t in enumerate(ps))


jobs = []
# ---------- Chapter 8: Health, medicine and education
p8 = [
    "Heat post, wide: under a long colonnade a medic kneels by a builder on a woven mat, wet cloths on his neck, an elder holds a gourd to his lips; a white electric ambulance tricycle with amber lamps waits.",
    "Ward: a long hall of banded pillars, flat beam roof, lattice screens, rows of low cream beds and drip stands; a nurse checks an old man.",
    "Healer, close: an elderly healer in white on a low stool feels a young man's wrist pulse; niches of lidded red-slip jars and dry herb bundles; copal smoke; his folded phone lies shut.",
    "Midwife, close: a pregnant woman lies in a white hammock as an older midwife massages her belly; her husband holds a gourd.",
    "Water lab: on a cenote rim a technician in an indigo-banded shirt lowers a sample bottle on a cord to dark water far below; another fills clear vials at a stone bench.",
    "Vaccination day: a nurse presses a small cream injector to a girl's arm as her mother holds her; families queue before a long limestone wall set with hundreds of small plain jade-green discs, plumeria at its foot.",
    "Scribe school, close: teenage apprentices beat pale fig bark into sheets with grooved stone beaters; a teacher brushes white gesso on a long strip; blank cream screenfolds with thin red frames dry on a rack.",
    "University, wide: a pillared hall, students on stepped stone benches; a lecturer by a tall clear tank showing a thin fresh-water layer over salt water in limestone.",
    "Library classroom: under a stepped corbel vault children on mats round a librarian holding open a long screenfold, pages blank cream; boxed codices in jade-green niches.",
]
pr8 = (head("health, medicine and education") + WORLD + PEOPLE +
       "HEALTH STAFF: white ipil or tunic with a narrow leaf-green herb-sprig band at the yoke. "
       "Only 3, 4 and 7 are close-ups. " + FACES + panels(p8) +
       " NEVER: crosses, plus signs, red-cross marks, white coats, monitors, laptops, swivel chairs, bound books, candles, glass towers, lush green, pools, cobalt, Greek key.")
L8 = ["A heat post on the street", "Hospital ward", "An h-men's consultation", "Midwife and hammock birth",
      "Cenote water safety lab", "Vaccination day at the epidemic memorial", "Scribe school: making the leaves",
      "University: the lens seminar, Cholul", "Library classroom"]
jobs.append(("may_lea_health", "Atlas 8: Health, medicine and education", L8, pr8))

# ---------- Chapter 9: Rural life, milpa and drought ecology
p9 = [
    "August milpa, wide: knee-high maize with dull olive rolled leaves, withered squash vines among limestone outcrops; a farmer and a young agronomist kneel, she pushes a slim cream probe into the dust; bare grey forest edge.",
    "House garden, close: a walled yard of drought trees, chaya, mulch, grey-water jars; under a small roof a rack of horizontal log hives; a bare-handed keeper lifts round wax honey pots from an opened log end.",
    "Rope walk, dawn: a long open shed of banded pillars; cooperative members twist pale gold henequen fibre into cord on electric wheels; hanks drying; grey-blue agave rows beyond.",
    "Cenote well team: a village team in reflective jackets lowers a solar pump hose down a steel ladder on the wide pale ring to dark water far below; a woman reads a small meter at the stone parapet.",
    "Forest survey, late afternoon: a cream drone tows a wide hoop sensor low over the bare grey canopy; on a straight track a hydrologist and the village head read a cream leaf and a turquoise leaf side by side.",
    "Village cistern: beside an open-sided town hall a broad round lidded limestone cistern fed by roof gutters; a man lowers a dip rod; women queue with clay jars at a hand pump; a dry cracked pond bed beyond.",
    "Seed house, close: a cool corbel-vaulted room; maize ears red, white, yellow and black hang in braided bunches; sealed clay jars in niches; an elderly seed keeper shows a farmer kernels in her palm.",
    "Dry forest, wide: leafless grey trees, red peeling trunks, straw leaf litter; gatherers fill cord bags with fallen nuts under one dark-leaved ramon tree; a white-tailed deer far off.",
    "Village market at dusk: vendors on mats round a great leafless ceiba: small maize ears, nut flour, honey pots, chiles; a buyer taps a wristband on a small round stone reader; cargo tricycles.",
]
pr9 = (head("rural life, milpa and drought ecology on the northern plain") + WORLD.replace("; no cars. ", "; villages of oval and flat-roofed stucco houses; no cars. ") +
       PEOPLE + "Only 2 and 7 are close-ups. " + FACES + panels(p9) +
       " NEVER: lush green, tractors, sprinklers, pickup trucks, pools, full cenotes, hills, mountains, bee suits, bananas, brimmed hats, thatch, crosses, cobalt, Greek key.")
L9 = ["The milpa in August", "House garden and meliponary", "Henequen rope walk, drought cooperative",
      "Cenote well team", "Aquifer survey over the forest", "Village cistern", "Seed house, Maní",
      "Dry forest and the ramón harvest", "Village market at dusk"]
jobs.append(("may_lea_rural", "Atlas 9: Rural life, milpa and drought ecology", L9, pr9))

# ---------- Chapter 10: Defence and security
p10 = [
    "Border post, wide: a long low limestone hall on a bridge over a low brown river, the bridge running on to the far bank across a flat wetland plain; officers check Mexican travellers in guayaberas; an electric coach waits.",
    "Water guards at night: two guards on an electric tricycle stop at a pipeline hatch beside a lit viaduct running to the horizon; a torch shows a jade-green cord seal on the valve.",
    "Hurricane shelter: a school's corbel-vaulted hall with rows of white hammocks on wall hooks; civil-protection volunteers hand water jars to families; red storm shutters closed on the lattice.",
    "Watch room at night: officers of three services on benches at a long stone table with folded leaves; a wall of tall blank glowing leaves, cream, turquoise, maize and one red; a K'iche' woman speaks into a jade ear-spool.",
    "Court door, morning: two unarmed guards open tall plain wooden doors in a pillared portico; farmers and a city delegation wait on the steps.",
    "Veterans' house, close: in a shaded courtyard old men and women in white and faded quilted vests share saka' at a stone table; an old quilted cotton armour jacket hangs in a niche.",
    "Coast-guard cutter: a white patrol cutter with one tall rigid wing sail banded turquoise and red lies beside a small electric fishing launch on a pale shallow sea; crew inspect the catch.",
    "Dawn drill, wide: recruits on a flat dust parade ground carry stretchers at a run and unroll a hose from a white tank trailer; low limestone barracks.",
    "Grain inspection, Kusamil: inspectors push long steel probes into maize in the open hold of a wing-sail cargo ship; sample cups on a stone bench.",
]
pr10 = (head("defence, civil protection and security") + WORLD + PEOPLE +
        "UNIFORMS, no badges: defence force (6, 8) in sand quilted cotton vests with one red stepped-triangle band, cloth headbands; border officers white with jade-green bands; water and court guards white with indigo bands; civil protection maize-yellow jackets; coast guard white with black bands. No weapons. "
        "Only 6 is a close-up. " + FACES + panels(p10) +
        " NEVER: flags, banners, guns, tanks, camouflage, helmets, barbed wire, blood, mountains, glass towers, lush green, crosses, cobalt, Greek key.")
L10 = ["League border post on the Grijalva", "Water guards on night patrol", "Hurricane shelter", "Night watch room: cyber, seismic, aquifer",
       "Unarmed guards at the water court", "Veterans' house", "Coast-guard wing-sail cutter", "Holkan dawn drill",
       "Grain inspection, Kusamil"]
jobs.append(("may_lea_defence", "Atlas 10: Defence and security", L10, pr10))

# ---------- Chapter 11: Sport, music and everyday objects
p11 = [
    "Ballgame, wide: a long plastered alley court between sloping benches, a stone ring high on each wall, floodlit at evening; players in black hip yokes strike a dark solid rubber ball with the hip; stepped limestone stands behind.",
    "Fans: packed limestone tiers, fans of all ages raising knotted woven cloths in turquoise or red; a grandmother with a gourd.",
    "Concert at dusk: in a colonnaded plaza four men play one long wooden marimba; a woman blows a conch; a slit log drum, a turtle-shell drum, a youth at a slim cream synth leaf; a seated crowd.",
    "Festival drums: a street procession of drummers beating slit log drums slung on cords and turtle shells with wooden beaters, long wooden trumpets raised, women in dense multicolour ipiles dancing.",
    "Hammock evening, close: on a tower terrace a grandfather in a hammock tells a story to two children in the next one; a mother knots a hammock on a frame.",
    "Night-out courtyard: a lime-washed courtyard under warm low lamps; young people at low stone tables; a barman pours from a lidded red-slip jar into gourds.",
    "Board game, close: two elders and a teenager on a mat play along a line of maize kernels, tossing four kernels blackened on one side; small carved wooden pieces.",
    "Flat-lay from above on a woven mat: a woven wristband with a jade bead; a phone folded in three, cream leaves in a jade-green casing; a red-slip water jug and gourd cup; a net school bag; a jade ear-spool; cacao beans.",
    "Kusamil festival at dusk, wide: white carbon festival canoes drawn up on a pale shore; crews in long white mantles; islanders with indigo borders and red shell beads garland them with plumeria; conch blowers; a crowd.",
]
pr11 = (head("sport, music and everyday objects") + WORLD + PEOPLE +
        "OCCASION, only 4, 6, 9: men in long white mantles with painted borders, women in long white ipil gowns, plumeria in hair; in 6 short black ipil dresses with turquoise stepped-triangle hems, men in black shirts. "
        "Only 5 and 7 are close-ups; 8 has no people. " + FACES + panels(p11) +
        " NEVER: flags, banners, team logos, soccer or inflatable balls, guitars, drum kits, sofas, TVs, neon, feathers, candles, pools, glass towers, lush green, crosses, cobalt, Greek key.")
L11 = ["The ballgame: a league match", "Fans in the stands", "Marimba and conch concert", "Festival drums",
       "Hammock evening", "Night-out courtyard: balché in gourds", "Bul, the maize-kernel race game",
       "Everyday objects", "Kusamil festival of the canoes"]
jobs.append(("may_lea_leisure", "Atlas 11: Sport, music and everyday objects", L11, pr11))

if __name__ == '__main__':
    out, cap = [], {}
    for k, t, L, p in jobs:
        print(k, len(p), "OVER" if len(p) > 3200 else "")
        body = p[p.index('PANELS'):p.index('NEVER:')]; body = body[body.index(':') + 1:].strip()
        parts = re.split(r'(?:(?<=\.)|(?<=^))\s*(?=[1-9] [A-Z])', body)
        n = [int(re.match(r'([1-9]) ', s.strip()).group(1)) for s in parts if re.match(r'([1-9]) ', s.strip())]
        assert n == list(range(1, 10)), (k, n)
        assert len(L) == 9
        out.append({"key": k, "rows": 3, "cols": 3, "labels": L, "section": "atlas", "title": t, "replaces_url": None,
                    "input": {"prompt": p, "aspect_ratio": "16:9", "resolution": "4K", "quality": "max",
                              "background": "opaque", "image_urls": URLS}})
        cap[k] = {"src": f"work/r110/{k}.jpg", "dst": f"work/r110/{k}_captioned.jpg", "rows": 3, "cols": 3, "labels": L}
    if '--write' in sys.argv:
        json.dump(out, open(R + 'work/r110/jobs.json', 'w'), indent=1, ensure_ascii=False)
        json.dump(cap, open(R + 'work/r110/caption.json', 'w'), indent=1, ensure_ascii=False)
