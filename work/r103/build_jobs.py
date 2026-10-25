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
    topic="inside its transport, October",
    blocks=CLOTH + "TEXT: " + TEXT + WORLD + PEOPLE +
    "LINES: every track runs on both ways to a station or the horizon, overhead wires on poles in continuous spans; nothing merges into a wall. "
    "Interiors: glulam ribs, elm, charcoal wool seats. Only 3, 4, 7 are close-ups. ",
    panels=[
        'Rail carriage at a platform, inside: open doors, the track running on to the horizon; an elder, a student, a mother with a cradleboard.',
        'Lake ferry cabin: elm benches at tall windows, a pilot in navy quilted jacket and knit cap at the helm; outside the lake, shore rows, a pier.',
        'Close: electric laker bridge: a woman captain and a young mate at glowing consoles; ahead a long green deck, two white rotor cylinders, open lake.',
        'Close: barge wheelhouse in a concrete lock: a woman skipper, her son at an elm table; ahead gates open on a straight canal to the horizon.',
        'Hydrofoil cabin, full: the vessel rides a cradle on a marine railway up a wooded escarpment by a gorge, rails climbing ahead and down behind.',
        'Tracked winter shuttle cabin in snow: riders in parkas, skis racked; a groomed lane runs between marker poles past snowy rows to a lit shelter.',
        'Close: freight loco cab, a woman driver and an older instructor; ahead double track on a concrete viaduct, catenary wires to the horizon.',
        'Tram interior: riders of every age, hand straps; ahead through the glass rails and overhead wire on poles run down a street to the next stop.',
        'Western Rows station, wide: a glulam barrel vault open at both ends, four tracks under wires, a green train, crowds; tracks run out both ends.',
    ],
    never="trains in walls, wires ending in air, airline seats, neon, hi-vis, brimmed hats, feathers, " + NEV)

# ---------- Chapter 6: Seasons
CH["hau_atl_seasons"] = dict(
    title="Atlas 6: Seasons",
    topic="its seasons, January to November, no ceremony",
    blocks=CLOTH + "TEXT: " + TEXT + WORLD + PEOPLE +
    "WINTER: olive or navy quilted parkas, beaded knit caps; SUMMER: ribbon shirts, calico skirts. "
    "SAME PLACES: 1, 3, 4, 5, 7, 9 one creek greenway: a glulam footbridge, a Three Sisters plot of knee-high hills a pace apart, blocks behind; "
    "2, 8 one maple sugar bush where the last row ends. " + SCALE + "No close-ups. ",
    panels=[
        'January: deep snow, the creek frozen at its edges under the footbridge, snow on the roofs, steam from vents; skiers and walkers, low sun.',
        'March sap run: old snow, bare maples linked by blue tubing down to a barrel-roofed sugarhouse steaming at its ridge; workers on snowshoes.',
        'April thaw: the creek brown and high, melting snowbanks, muddy paths, bare trees with red maple flowers, a bare plot.',
        'May planting: women of every age hoe round soil hills on the plot and drop corn seed; a small low green field robot; pale new leaves.',
        'June: children and grandmothers kneel on the sunny creek bank picking tiny wild strawberries into black-ash baskets; young corn.',
        'July at a public lake quay: swimmers in plain dark swimwear on timber stairs into the clear lake, families on grass, a green ferry.',
        'Late August: corn taller than people, beans, squash; households eat corn soup at long tables on the greenway, kettles on a stone hearth.',
        'October: the sugar bush blazing red and orange behind the last row, its galleries hung with corn braids; women braid husks at tables.',
        'November: thin first snow on the roofs and stubble hills, last yellow leaves, the dark creek, grey sky, people in parkas at a tram stop.',
    ],
    never="dancing, rattles, tobacco, feathers, " + NEV)

# ---------- Chapter 7: Tourists and visitors
CH["hau_atl_tourists"] = dict(
    title="Atlas 7: Tourists and visitors",
    topic="its visitors from this world, October",
    blocks=CLOTH + "TEXT: " + TEXT + WORLD + PEOPLE +
    "VISITORS, distinct: Quebec and New England people in plain wool coats, bare-headed, undyed pouches; Abenaki with "
    "double-curve beadwork at cuffs; Mahican with rows of small silver brooches; Anishinaabe with floral-beaded shoulder bags; "
    "Chinese in grey high-collar jackets. Guides wear a red finger-woven sash. Feathered caps on men only. Only 4, 5 are close-ups. " + SCALE,
    panels=[
        'Arrival hall, Lake End: a glulam vault open at both ends, tracks out both ends; a New England family with bags met by a host.',
        'Council ground edge, wide: visitors behind a low kerb, a Mohawk grandfather in a cap with three upright feathers; the council hall, the pines.',
        'Ferry deck: a Quebec family and an Anishinaabe couple at the rail; low rows fill the shore, one timber lookout.',
        'Close, market stall: an Abenaki woman tries a beaded bag, a Mahican man tastes maple sugar; two devices lie side by side.',
        'Close, guesthouse: an elder host serves corn soup at a low stone hearth to a Quebec couple and their teenage son.',
        'A guide and her group on the timber lookout: rows repeat to the horizon round the small lake; Mahican and New England visitors.',
        'Record house: a long low stone-and-timber barrel hall with a wampum band; two Chinese buyers and a keeper on its steps.',
        'Creek greenway in autumn, wide: visiting families on cargo trikes and bicycles, Oneida elders walking.',
        'Lacrosse match, wide: timber stands full of home and visiting Seneca fans; young men with wooden sticks on grass.',
    ],
    never="visitors from our world, raised flags, umbrellas, feathers on women, suits, brimmed caps, hoodies, " + NEV)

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
