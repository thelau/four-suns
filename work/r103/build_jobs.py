"""Haudenosaunee city atlas, chapters 5-7 (Onondaga). python3 -I build_jobs.py [--write]"""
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
            "NO TEXT RULE: no letters, numbers, glyphs, logos or flags; signs and screens plain glow. ")


CLOTH = ("CLOTHING: no tree, pine, conifer or fir shape and no landscape or skyline scene print on any garment or bag; plackets carry only "
         "small round sun discs, crescent moons and five-point stars in plain bead dots; sweaters plain dark wool with beaded diamond hems; "
         "no turtle or animal medallions on clothing; plaques show a plain turtle never antlers. ")
TEXT = ("ferry, tram and ship hulls plain solid colour with only a small rigid white-pine plaque; gantry signboards, destination boards and "
        "windscreen headers plain dark glass or solid colour with no letters or numerals. ")
WORLD = ("WORLD: 3-5 storey barrel-roofed longhouse blocks, ridge skylights, deck galleries; forest-green and oxblood liveries; no cars; "
         "ornament only purple-and-white bead rows and linked diamonds. ")
PEOPLE = ("PEOPLE: women in charcoal placket jackets or floral-beaded tunics over ribbon skirts, bun or braids; men in charcoal wrap jackets, "
          "short hair; youth in quilted bombers; elders in black velvet beadwork; moccasin boots; every face different. ")
SCALE = "Wide panels: people under 1/5 frame height, rows repeating beyond. "
NEV = "pitched or flat roofs, over five storeys, cars, flags, Greek key, masks"

CH = {}
# ---------- Chapter 5: Inside the transport
CH["hau_atl_transport"] = dict(
    title="Atlas 5: Inside the transport",
    topic="inside its transport, early October",
    blocks=CLOTH + "TEXT: " + TEXT + WORLD + PEOPLE +
    "LINES: every track runs on both ways to a station or the horizon; electric tracks carry overhead wires hung from poles in continuous spans; "
    "no vehicle or track merges into a wall or pillar. Interiors: glulam ribs, elm, charcoal wool seats with a diamond band. "
    "Only 3, 4, 7 are close-ups; other panels show many distinct passengers. ",
    panels=[
        "Corridor rail carriage at a platform, from inside: open doors onto a platform under a timber barrel canopy, the track running on ahead to the horizon; an elder in black velvet, a man of fifty, a student with a lacrosse stick, a young mother with a cradleboard.",
        "Lake ferry cabin: elm benches facing tall windows, the pilot in a navy quilted wrap jacket and beaded knit cap at the forward helm, a girl and her grandmother at the glass; outside the small lake, low rows along the shore, the next timber pier.",
        "Close: bridge of an electric laker on Lake Ontario: a woman captain of fifty and a young mate in navy quilted jackets at a console of plain glowing panels; ahead a long forest-green deck with two tall white rotor cylinders, open water to the horizon.",
        "Close: canal barge wheelhouse in a concrete-and-timber lock: a skipper of forty at the helm, her son at a fold-down elm table; ahead covered holds and the lock gates opening on a straight canal running to the horizon.",
        "Portage hydrofoil cabin: rows of passengers by big curved windows; the vessel rides in its cradle on a marine railway up a wooded escarpment beside a white-water gorge, the rails climbing ahead to an upper basin and running down behind to the river.",
        "Winter shuttle cabin in falling snow: passengers in olive quilted parkas and beaded knit caps, skis in a rack, a boy wiping the fogged window; outside a groomed snow lane runs between marker poles past snowy rows to a lit shelter ahead.",
        "Close: freight loco cab: a woman driver of thirty-five and a grey-haired instructor in navy quilted jackets; through the windscreen double track runs straight over a concrete viaduct, catenary poles and wires receding to the horizon, autumn forest.",
        "Tram interior: seated and standing passengers of every age, hand straps, elm floor; through the front glass the rails and the overhead wire on poles run down a tram street of blocks to the next stop, another tram far off.",
        "Western Rows station, wide: a long barrel-vaulted glulam through-station, both ends open, four tracks under catenary, a forest-green train at one platform, crowds; the tracks leave both open ends and run into the distance.",
    ],
    never="tracks or trains ending in walls or in the air, tangled wires, airline seats, subway tiles, neon, hi-vis vests, brimmed hats, " + NEV + ", feathers")

# ---------- Chapter 6: Seasons
CH["hau_atl_seasons"] = dict(
    title="Atlas 6: Seasons",
    topic="its four seasons, January to November, everyday public life only, no ceremony",
    blocks=CLOTH + "TEXT: " + TEXT + WORLD + PEOPLE +
    "WINTER DRESS: olive or navy quilted parkas with floral beadwork, beaded-band knit caps, mittens; SUMMER: ribbon shirts, light calico skirts. "
    "SAME PLACES: 1, 3, 4, 5, 7, 9 one Onondaga Creek greenway: the free creek, a glulam footbridge, a cooperative Three Sisters plot of knee-high hills "
    "a pace apart, a row of four-storey blocks behind; 2 and 8 one maple sugar bush where the last row ends. " + SCALE + "No close-ups. ",
    panels=[
        "January, deep cold: deep snow on the greenway, the creek frozen at its edges under the footbridge, snow along the barrel roofs, steam from heat vents; skiers and walkers in parkas, low sun, hard blue sky.",
        "March sap run: old snow, bare maples linked by blue sap tubing running tree to tree down to a barrel-roofed timber sugarhouse pouring steam from its ridge vent; workers on snowshoes check the lines; the last row behind.",
        "April thaw: the creek brown and high under the footbridge, grey snowbanks melting, muddy paths, bare trees with red maple flowers, the plot bare dark soil; walkers in rubber boots.",
        "May planting: women of every age hoe round soil hills a pace apart on the plot and drop corn seed; a small low forest-green field robot; pale new leaves on the trees.",
        "June strawberries: on the sunny creek-bank meadow children and grandmothers kneel picking tiny wild strawberries into black-ash baskets; young corn and bean shoots on the plot.",
        "July high summer at a public lake quay: swimmers in plain dark swimwear step from timber stairs into the clear lake, families on the grass, a forest-green ferry passing, thunderheads over the far-shore rows.",
        "Late August, Green Corn: corn taller than people on the plot, bean vines, broad squash leaves; the households of the row eat corn soup at long timber tables on the greenway, kettles on a low stone hearth; everyday dress.",
        "October: the sugar bush blazing red and orange behind the last row, its deck galleries hung with white, red and blue flint-corn braids; women braid husks at long tables; corn stubble in the field.",
        "November first snow: a thin snow on the barrel roofs and on the plot's stubble hills with dried husks, last yellow leaves, the creek dark under a grey sky, people in parkas walking to a tram stop.",
    ],
    never="ceremonial dancing, rattles, tobacco, feathers, palm trees, " + NEV)

# ---------- Chapter 7: Tourists and visitors
CH["hau_atl_tourists"] = dict(
    title="Atlas 7: Tourists and visitors",
    topic="visitors from its nations and neighbours, early October",
    blocks=CLOTH + "TEXT: " + TEXT + WORLD + PEOPLE +
    "VISITORS, each group distinct, all of this world: Quebec and New England families in plain grey, navy or camel wool coats, bare-headed, undyed pouches; "
    "Abenaki with white-and-blue double-curve beadwork at cuffs and collar; Mahican in dark wool coats with rows of small silver brooches; "
    "Anishinaabe with floral-beaded shoulder bags; Chinese buyers in grey high-collar jackets. Guides wear a red finger-woven sash over one shoulder. "
    "Feathered caps on men only: only the grandfather in 2. Only 4 and 5 are close-ups. " + SCALE,
    panels=[
        "Lake End arrival hall: a long glulam barrel hall, both ends open, a forest-green train at a platform, tracks running out of both ends; a New England family with luggage greeted by an Onondaga host, Abenaki students, a Mohawk family.",
        "Council ground edge, wide: visitors stand quietly behind a low stone kerb at the empty mown ground; a Mohawk grandfather in a fitted cap with three upright feathers, his granddaughter, a Seneca couple; the long low Grand Council hall and the dark pine grove beyond.",
        "Lake ferry upper deck: a Quebec family and an Anishinaabe couple at the rail; low waterfront rows fill the shore edge to edge, one slender timber lookout; the wake behind.",
        "Close, market stall: an Abenaki woman tries a beaded bag, a Mahican man tastes maple sugar candy, an Onondaga stallholder; two devices lie side by side on the counter; maple sugar cakes, beadwork.",
        "Close, clan guesthouse floor: an elder host serves corn soup in wooden bowls at a low stone hearth to a Quebec couple and their teenage son; elm-bark screens, corn braids on the ribs.",
        "Guide and group on the timber lookout's top deck: a young guide points over barrel-roof rows repeating to the horizon and the small lake; Mahican, Anishinaabe and New England visitors at the rail.",
        "Record house exterior: a long low stone-and-timber barrel hall with a wampum band on its gable; two Chinese buyers and their Onondaga contract keeper on the steps; a Cayuga school group on the lawn.",
        "Onondaga Creek greenway in autumn colour, wide: visiting families on cargo trikes and bicycles, an Anishinaabe family, Oneida grandparents walking; rows on both sides.",
        "Lacrosse match, wide: timber stands packed with home fans and visiting Seneca and Mohawk fans; young men play with wooden sticks on a grass field; rows behind.",
    ],
    never="visitors from our world, cameras, selfie sticks, raised flags or umbrellas, feathers on women, suits and ties, brimmed or baseball caps, hoodies, " + NEV)

LABELS = {
    "hau_atl_transport": ["Corridor rail: carriage and platform", "Lake ferry cabin", "Bridge of an electric laker",
                          "Canal barge wheelhouse", "Portage hydrofoil on the marine railway", "Winter shuttle",
                          "Freight locomotive cab", "Tram interior", "Western Rows station"],
    "hau_atl_seasons": ["January: deep cold on the greenway", "March: the sap run", "April: the thaw",
                        "May: planting", "June: wild strawberries", "July: high summer at the lake",
                        "Late August: Green Corn soup", "October: harvest colours", "November: first snow"],
    "hau_atl_tourists": ["Arrival hall, Lake End", "At the council ground's edge", "On the lake ferry",
                         "Beadwork and maple stalls", "A clan guesthouse", "A guide and her group on the lookout",
                         "The record house from outside", "Visitors on the greenway", "Visiting fans at a lacrosse match"],
}

out, cap = [], {}
for k, c in CH.items():
    body = " ".join(f"{i} {t}" for i, t in enumerate(c["panels"], 1))
    p = head(c["topic"]) + c["blocks"] + "PANELS: " + body + " NEVER: " + c["never"] + "."
    print(k, len(p))
    assert len(p) <= 3200, (k, len(p))
    for clause in (CLOTH, TEXT, "Reference image 1 is the wardrobe sheet", "Reference image 2 is the ornament sheet"):
        assert clause in p, (k, clause[:40])
    b = p[p.index('PANELS'):p.index('NEVER:')]; b = b[b.index(':') + 1:].strip()
    parts = re.split(r'(?:(?<=\.)|(?<=^))\s*(?=[1-9] [A-Z])', b)
    n = [int(re.match(r'([1-9]) ', s.strip()).group(1)) for s in parts if re.match(r'([1-9]) ', s.strip())]
    assert n == list(range(1, 10)), (k, n)
    assert len(LABELS[k]) == 9
    out.append({"key": k, "rows": 3, "cols": 3, "labels": LABELS[k], "section": "atlas", "title": c["title"], "replaces_url": None,
                "input": {"prompt": p, "aspect_ratio": "16:9", "resolution": "4K", "quality": "max", "background": "opaque",
                          "image_urls": URLS}})
    cap[k] = {"src": f"work/r103/{k}.jpg", "dst": f"work/r103/{k}_captioned.jpg", "rows": 3, "cols": 3, "labels": LABELS[k]}
if '--write' in sys.argv:
    json.dump(out, open(R + 'work/r103/jobs.json', 'w'), indent=1, ensure_ascii=False)
    json.dump(cap, open(R + 'work/r103/caption.json', 'w'), indent=1, ensure_ascii=False)
    print('written')
