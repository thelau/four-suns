"""Haudenosaunee atlas leftovers (Onondaga): health, rural, defence, leisure. python3 -I build_jobs.py [--write]"""
import json, re, sys
R = "/Users/laurentthevenet/Documents/four-suns/"
M = json.load(open(R + "renders/manifest.json"))
URLS = [M["references"]["hau_everyday_sheet_v2"],   # corrected everyday wardrobe sheet (no tree/scene prints)
        "https://app-uploads.krea.ai/abe41024-3231-495a-9044-e48d99c94a02/1792732546232-723d9d1b-3e61-45e3-bf24-83ffd029b4e7-ornament_ref.png"]


def head(topic):
    return ("Hyper-realistic documentary photography plate: one image, 3x3 grid of nine equal panels, thin white gutters, no captions. "
            "True colour, ARRI Alexa 35 look. Onondaga 2035, " + topic + ". "
            "Reference image 1 is the wardrobe sheet: dress people from it, copy clothing only. "
            "Reference image 2 is the ornament sheet: every pattern, border and livery uses only these motifs and colours. "
            "NO TEXT RULE: no letters, numbers, glyphs, logos or flags. ")


# Verbatim rule string required by the orchestrator for every Haudenosaunee prompt (r112).
RULES = ("CLOTHING RULE: no tree, pine, conifer or fir shape and no scene print on any garment or bag; no turtle or animal medallions "
         "on clothing; plackets carry only small round sun discs, crescent moons and five-point stars in plain bead dots; sweaters plain "
         "dark wool with beaded diamond hems. EMBLEM RULE: the white-pine emblem appears only as one small rigid plaque on the OUTSIDE "
         "body of a vehicle; no tree emblem on walls, vaults, interiors, signs or garments; plaques show a plain turtle never antlers. "
         "NO TEXT: hulls, boards, screens and windscreens plain dark glass or solid colour. ")
WORLD = ("WORLD: 3-5 storey barrel-roofed longhouse blocks, ridge skylights, deck galleries; at most one slender timber lookout; "
         "green-and-oxblood liveries; no cars; ornament only purple-and-white bead rows and diamonds; nothing sacred. ")
PEOPLE = ("PEOPLE: women in charcoal placket jackets or floral-beaded tunics over ribbon skirts, bun or braids; men in charcoal wrap "
          "jackets, short hair; youth in quilted bombers; elders in black velvet beadwork; moccasin boots; every face different. ")
WINTER = "WINTER: olive or navy quilted parkas, beaded-band knit caps. "
SCALE = "Wide panels: people under 1/5 frame height. "
NEV = "feathers, pitched or flat roofs, over five storeys, cars, flags, Greek key, masks"

CH = {}
# ---------- Health and education
CH["hau_lea_health"] = dict(
    title="Atlas 8: Health and education",
    topic="health and education, autumn",
    blocks=RULES + WORLD + PEOPLE +
    "CARE: midwives and nurses in navy wrap tunics with a beaded collar; no scrubs, white coats, cross or plus marks. Rooms: glulam "
    "ribs, elm, stone, benches. Only 5, 6 are close-ups. " + SCALE,
    panels=[
        'Clinic aisle, wide: paired doors off a central aisle under glulam ribs; a midwife walks with a grandmother holding a newborn in a cradleboard and the young mother.',
        'Herbal pharmacy garden: raised beds of bee balm, boneset and yarrow by a long barrel-roofed hall; an herbalist and apprentice fill plain cream packets.',
        'Hospital ward, wide: low elm-sided beds in pairs across a central aisle under a vault, a relative at every bed; a nurse at a plain glowing panel.',
        'Language house: a grandmother teaches adopted adults and children round an elm table, holding up corn, beans and a squash; no boards or books.',
        'Close: university lab: a woman professor and two students study trays of elm seedlings under grow lights; a plain microscope.',
        'Close: vaccination day in a hearth hall: a nurse presses a skin patch on a boy of six held by his grandmother; children wait on benches.',
        "Elders' day house: elders in black velvet shell beans at a sunny gallery table beside toddlers; a carer pours tea.",
        'Seventh-generation lesson: teenagers on two benches face each other across a small open stone hearth; small children on a front bench.',
        'Mobile clinic tram: a green tram at an edge stop, door open, a nurse takes an elder\'s pulse; rails and wire run both ways to the horizon past fields.',
    ],
    never="cross or plus signs, white coats, needles, blackboards, books, laptops, " + NEV)

# ---------- Rural life and Three Sisters farming at scale
CH["hau_lea_rural"] = dict(
    title="Atlas 9: Rural life and Three Sisters farming at scale",
    topic="its cooperative farms, October unless stated",
    blocks=RULES + WORLD + PEOPLE +
    "FARM: women in quilted tan jackets or olive parkas, bare head, rubber boots. Robots: low four-wheeled solar robots with soft "
    "grippers, no cab, boom or tracks. Three Sisters only as knee-high hills a pace apart. Only 5, 8 are close-ups. " + SCALE,
    panels=[
        'Cooperative at dawn: women of every age at a barrel-roofed field house; their field matron, sixty, points to the hills; robots charge under a solar canopy.',
        'Three Sisters at scale, high view, August: thousands of hills of corn, beans and squash to the horizon, cut by hedgerows; robots and women among them.',
        'Sugarhouse, March: a long steaming evaporator pan under the ridge vent, steel concentrator tubes; two women draw amber syrup.',
        'Beekeeping: low barrel-roofed hives in a meadow; a bare-headed woman with a smoker lifts a comb; hollow-stem blocks for wild bees by the squash.',
        'Close: seed house, a cool stone vault: a keeper and a girl sort beans of many colours; white, red and blue corn braids hang by variety.',
        'Orchard harvest: apple and peach trees in lines; women and teens pick from low electric platforms into black-ash baskets.',
        'Greenhouse, January, Onguiaahra: a long glass barrel vault under snow, flats of corn seedlings; heat pipes from low timber data halls.',
        'Close: braiding on a deck gallery: three generations\' hands braid white flint corn by the husks.',
        'Farm market at a rail halt: barrel pavilions, stalls of squash, corn, beans, apples, maple sugar; cargo trikes; rail on to the horizon.',
    ],
    never="tractors, excavators, crop rows, hard hats, straw hats, bee veils, " + NEV)

# ---------- Defence and law
CH["hau_lea_defence"] = dict(
    title="Atlas 10: Defence and law",
    topic="its peacekeepers and civil defence, no army",
    blocks=RULES + WORLD + PEOPLE +
    "RUNNERS (peacekeepers), women and men: charcoal quilted wrap jackets, bare head, a white finger-woven sash with purple diamonds "
    "over one shoulder, hands empty. Crews on site only: oxblood quilted jackets, helmets. Only 5, 7 are close-ups. " + SCALE,
    panels=[
        'Treaty Zone border post, October: a low barrel-roofed post by a river bridge in autumn hills; two runners greet a Seneca trader; rail and road run on; no gate.',
        'Corridor ice storm: a crew lifts a fallen limb off the overhead wire from a green rail car; wires run on both ways to the horizon.',
        'Flood crew, April, wide: residents and crew bolt grey barrier panels along the high brown creek on the greenway; blocks behind.',
        'Lake rescue: a green electric rescue boat with a stern ramp lifts a capsized dinghy sailor; crew in navy quilted jackets and oxblood lifejackets.',
        'Close: two runners, a woman of fifty and a young man, stand at the council ground\'s low kerb facing outward; dark pines far behind.',
        'Civil defence drill, wide: on a snowy greenway field residents of every age practise stretcher carries, coached by runners; a tram waits.',
        'Close: on a market street a runner pair calms two cargo-trike riders after a collision, palms open; spilt squash.',
        'Restitution: a young man fits new elm rails to the gallery of the household he wronged, as its clan mother and a runner look on.',
        "Runners' house: a hearth hall with benches and an open stone hearth, no cells; a runner hears an old woman's report.",
    ],
    never="weapons, batons, handcuffs, armour, shields, badges, hi-vis, uniforms, cells, " + NEV)

# ---------- Sport, music and everyday objects
CH["hau_lea_leisure"] = dict(
    title="Atlas 11: Sport, music and everyday objects",
    topic="its sport, music and everyday things, winter",
    blocks=RULES + WORLD + PEOPLE + WINTER +
    "Panels 4, 5, 6, 9 in January snow. Water drums are small wooden cups with a hide head. Visitors: Québec people in plain "
    "wool coats. Only 7, 8 are close-ups. " + SCALE,
    panels=[
        'Box lacrosse practice: a timber barrel-vaulted rink with low elm boards; young men with wooden sticks and caged helmets drill passes.',
        'Fiddle and water drum on a hearth-hall gallery: an old fiddler, a young man singing over a water drum; neighbours on benches.',
        'Family social dance in a hearth hall, afternoon: a long line of grandmothers, fathers and children circles slowly.',
        'Ice fishing, wide: small sled-mounted barrel-roofed shelters on the frozen lake; a grandfather and granddaughter jig at a hole; snowy shore rows.',
        'Snowshoeing in the sugar bush: a file on bent-ash snowshoes between bare maples; a mother pulls a toddler on a toboggan.',
        'Snow snake, wide: children and two fathers slide long polished wooden snakes down an iced trough in a snowbank; grandmothers watch.',
        'Close: recording studio under glulam ribs: a young woman sings at a plain microphone; a young man at unmarked faders.',
        'Close: flat-lay on elm from above: a dark-glass device in an undyed hide pouch with a bead edge, a beadwork kit, a steel maple tap, a quilted school bag, a faceless corn-husk doll.',
        'Winter market at dusk, wide: barrel pavilions on the greenway, corn soup kettles, maple poured on snow; skaters on the creek; a Québec family.',
    ],
    never="rattles, tobacco, regalia, jeans, hoodies, backpacks, jersey numbers, " + NEV)

LABELS = {
    "hau_lea_health": ["The clan clinic", "Herbal garden pharmacy", "A hospital ward", "Language house for adopted families",
                       "University lab: the elm lines", "Vaccination day", "Elders' day house",
                       "The seventh-generation lesson", "Mobile clinic tram"],
    "hau_lea_rural": ["A women's cooperative at dawn", "Three Sisters at scale", "Inside the sugarhouse", "Beekeeping",
                      "The seed house", "Orchard harvest", "Greenhouse on data-hall heat", "Braiding the harvest",
                      "Farm market at a corridor halt"],
    "hau_lea_defence": ["Border post, Treaty Zone", "Corridor emergency team", "Flood-control crew", "Lake rescue",
                        "Runners at the council ground", "Civil defence drill", "Runners keep the peace", "Restitution",
                        "A runners' house"],
    "hau_lea_leisure": ["Box lacrosse practice", "Fiddle and water drum", "A family social dance", "Ice fishing",
                        "Snowshoeing in the sugar bush", "Snow snake", "Recording studio", "Everyday objects",
                        "Winter market"],
}

out, cap = [], {}
for k, c in CH.items():
    body = " ".join(f"{i} {t}" for i, t in enumerate(c["panels"], 1))
    p = head(c["topic"]) + c["blocks"] + "PANELS: " + body + " NEVER: " + c["never"] + "."
    print(k, len(p))
    assert len(p) <= 3200, (k, len(p))
    for clause in (RULES, "Reference image 1 is the wardrobe sheet", "Reference image 2 is the ornament sheet"):
        assert clause in p, (k, clause[:40])
    b = p[p.index('PANELS'):p.index('NEVER:')]; b = b[b.index(':') + 1:].strip()
    parts = re.split(r'(?:(?<=\.)|(?<=^))\s*(?=[1-9] [A-Z])', b)
    n = [int(re.match(r'([1-9]) ', s.strip()).group(1)) for s in parts if re.match(r'([1-9]) ', s.strip())]
    assert n == list(range(1, 10)), (k, n)
    assert len(LABELS[k]) == 9
    out.append({"key": k, "rows": 3, "cols": 3, "labels": LABELS[k], "section": "atlas", "title": c["title"], "replaces_url": None,
                "input": {"prompt": p, "aspect_ratio": "16:9", "resolution": "4K", "quality": "max", "background": "opaque",
                          "image_urls": URLS}})
    cap[k] = {"src": f"work/r112/{k}.jpg", "dst": f"work/r112/{k}_captioned.jpg", "rows": 3, "cols": 3, "labels": LABELS[k]}
if '--write' in sys.argv:
    json.dump(out, open(R + 'work/r112/jobs.json', 'w'), indent=1, ensure_ascii=False)
    json.dump(cap, open(R + 'work/r112/caption.json', 'w'), indent=1, ensure_ascii=False)
    print('written')
