import json, re, sys
# Maya city atlas, chapters 5-7 (atlas panel, 25 Oct 2026). Brief: reviews/briefs/atlas_brief.md. Prose: canon/maya/atlas_ch5-7.md
R = "/Users/laurentthevenet/Documents/four-suns/"
# same refs as the Maya model jobs (work/r87): everyday wardrobe sheet ba333ec5 + Maya ornament sheet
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
PEOPLE = ("PEOPLE: women in white square-neck ipiles embroidered turquoise, red, indigo or maize; one in five K'iche' in red-purple "
          "brocade huipil and ikat corte; men in white shirts and wide white trousers; teens add jeans; workers in mesh heat capes or "
          "reflective jackets, bare heads; all ages, every face different. ")


def panels(ps):
    return "PANELS: " + " ".join(f"{i + 1} {t}" for i, t in enumerate(ps))


jobs = []
# ---------- Chapter 5: Inside the transport
p5 = [
    "Metro carriage: woven-seat benches, cord grab loops, doors open to a shaded raised platform, an elder and a schoolboy stepping in; through far windows the other track runs straight to the horizon.",
    "Concourse: a long low hall of banded pillars, lattice clerestories, wide stairs up to platforms, a crowd; at both open hall ends the viaduct decks run out in daylight to the horizon; no train.",
    "Tricycle taxi, from the seat: a driver in white pedals under a turquoise canopy down a colonnaded street; a woman with market baskets beside; tricycles ahead.",
    "Tanker cab before dawn: a driver in a reflective jacket, a plain dash with one blank glowing leaf; ahead a convoy of white tankers on a straight road beside a lit viaduct to the horizon.",
    "Hydrofoil cabin: woven seats, wide windows on a blue-green strait, a low flat island ahead; island women with indigo borders and red shell beads, pilgrims holding folded woven cloths.",
    "Coaster deck: two tall rigid wing sails banded turquoise and red, solar deck panels, bales of cord, crew in reflective jackets; astern a white pier runs kilometres back to a flat coast.",
    "Highland coach, the only hilly panel: an electric coach climbing through dry pine slopes; K'iche' women in brocade and an elder in a short black wool jacket and red head cloth.",
    "Festival canoe: a long white carbon canoe under a plumeria-garlanded solar canopy on open sea, crew standing in white mantles with painted borders, one office holder in a green quetzal collar; a flat island ahead.",
    "Night train: the last train at a lit raised platform, nurses and night builders boarding; the deck runs on past both platform ends as lines of turquoise lamps to the horizon.",
]
pr5 = (head("inside the transport") + WORLD +
       "VEHICLES: electric composite bodies, white with turquoise and red stepped-triangle bands, plain fronts, lamps only. "
       "TRANSPORT: every viaduct is one continuous deck on piers running on to a station or the horizon at both ends; two rails, one straight contact wire on slim masts; nothing emerges from a wall. "
       + "PEOPLE: women in white ipiles embroidered turquoise, red, indigo or maize, one in five K'iche' in brocade huipil and ikat corte; men in white; all ages, every face different. No close-ups. " + panels(p5) +
       " NEVER: lines ending in the air, trains in walls, wire webs, tunnels, cable cars, cars, glass towers, hills outside 7, lush green, paddles, brimmed hats, cobalt, Greek key, crosses.")
L5 = ["Sacbe metro carriage at a platform", "Itzimná interchange concourse", "Tricycle taxi", "Water convoy tanker cab",
      "Kusamil hydrofoil cabin", "Wing-sail coaster deck", "Highland coach to Q'umarkaj", "Festival canoe, Kusamil channel",
      "Night sacbe train"]
jobs.append(("may_atl_transport", "Atlas 5: Inside the transport", L5, pr5))

# ---------- Chapter 6: Seasons (calendar year 2035; drought year 11 Eb' from 28 Mar)
p6 = [
    "January norte: low grey overcast, a cool north wind blowing dust down the street; people in knotted woven shoulder cloths and light cotton jackets.",
    "Equinox, wide: the nine-terraced Castillo stuccoed in turquoise and red bands, its north balustrade lit as seven triangles of light down to a stone serpent head; a small seated crowd; white hazy sky.",
    "Wayeb' noon: the same street empty, every shop behind plain red shutters, one white water tanker, a nurse walking.",
    "Late dry season burn: farmers in reflective jackets burn the cleared milpa, a low line of flame, grey smoke, slash piles.",
    "May heat peak, wide: white sky, glare, heat shimmer; the water lowest, far below a very wide pale ring; families in colonnade shade.",
    "Failed rains: the same milpa in grey ash, rows of dibble holes, no sprouts; a farmer with a planting stick looks up at towering clouds that give no rain; a dust devil.",
    "First soaking rain: rain pours into the same cenote, the pale ring streaked dark, rivulets falling to the water still far down; tiny green shoots on the rim; people at the railing laughing, faces up.",
    "Hurricane season, wide: a vast dark spiral storm band rolls in from the east, wind thrashing dry trees, people lashing shade sails at the same cenote, a grey rain curtain over the towers.",
    "Harvest: in the same milpa thin short maize stalks bent over at mid-height to dry; a farming family picks small ears into cord bags.",
]
pr6 = (head("a year of seasons on the northern plain") + WORLD + PEOPLE +
       "CLIMATE: dry November to May, hottest in May; rains June to October, this year late and thin; plants dry olive, grey and straw everywhere except tiny shoots in 7. "
       "SAME PLACES: 1, 3 one old-core street ending at a long colonnade of banded pillars; 4, 6, 9 one milpa plot at the dry city edge, towers on the flat horizon; 5, 7, 8 one round railed cenote park, garden towers behind. "
       "Wide panels 2, 5, 8: people under 1/5 frame height. No close-ups. " + panels(p6) +
       " NEVER: lush green, pools, swimmers, full cenotes, umbrellas, snow, autumn colours, mountains, glass towers, crosses, candles, cobalt, Greek key.")
L6 = ["January: the cool norte", "20 March: the equinox serpent", "23-27 March: the Wayeb' empty days",
      "April: the burn, late dry season", "May: the heat peak, white sky", "June: the rains fail",
      "1 July: the first soaking rain", "September: hurricane season sky", "November: harvest of the dry milpa"]
jobs.append(("may_atl_seasons", "Atlas 6: Seasons", L6, pr6))

# ---------- Chapter 7: Tourists and visitors
p7 = [
    "Chichén, wide: Columbian traders and a Mexican family cross a plaza before the Caracol, a round two-storey stuccoed tower on a broad stepped platform; the nine-terraced Castillo far off.",
    "Kusamil shrine: a small flat-roofed white shrine with a red band and one narrow door on a low stepped base in dry scrub; a Caribbean woman and a Brazilian couple wait at a stone rim as an islander guide speaks.",
    "Ferry quay: a white solar hydrofoil banded turquoise and red at a long low limestone quay; K'iche' visitors and an islander family step ashore; low colonnades.",
    "Cenote park, wide: a railed gallery on the rim of a deep round sinkhole, dark water far below a broad pale ring; a guide, a few Chinese visitors, a Mexican couple.",
    "Guesthouse, close: in a limestone courtyard a Yucatec grandmother in a long flower-hem ipil pours saka' into painted gourds for a Columbian couple on low stools; hammocks behind.",
    "Guide and group: a young guide lifts a short staff topped by a small plain turquoise woven-mat square; Brazilian holidaymakers follow her down an old-core street to a long colonnade.",
    "Stalls, close: a weaver at a backstrap loom by folded brocades; a honey seller with small lidded clay pots and a horizontal log hive; a K'iche' woman feels cloth, a Caribbean woman tastes honey.",
    "Arrival hall: a long low open-sided limestone hall, a regional train at the raised platform, the viaduct running on out of both hall ends to the horizon; relatives greet arriving islanders; a cargo tricycle.",
    "Hammock-boat, golden hour: a low wide electric boat, hammocks slung under its solar canopy, a Brazilian family and K'iche' visitors in them; flat estuary, dusty mangroves, pink flamingos.",
]
pr7 = (head("tourists and visitors") + WORLD +
       "HOSTS: Yucatec, women in white square-neck ipiles embroidered turquoise, red or maize, men in white. "
       "VISITORS, all of this world: K'iche' in red-purple brocade huipil and ikat corte; Kusamil islanders with indigo borders and red shell beads; Mexicans in guayaberas and striped rebozos; Columbians in pale suits; Brazilians in bright summer clothes; Caribbeans in madras head ties; Chinese in plain jackets. "
       "Rebozo, guayabera and madras only on foreigners. Only 5 and 7 are close-ups; every face different. " + panels(p7) +
       " NEVER: cameras, phones, brimmed hats, feathers, swimmers, pools, other pyramids, lines ending in the air, glass towers, lush green, crosses, cobalt, Greek key.")
L7 = ["Visitors at Chichén: the Caracol and the Castillo", "The Ix Chel shrine, Kusamil", "The Kusamil ferry quay",
      "A cenote park on the Ring", "A courtyard guesthouse", "A guide and her group, T'Hó",
      "Textile and honey stalls", "Arrival hall, Chichén", "Tour hammock-boat, Celestún"]
jobs.append(("may_atl_tourists", "Atlas 7: Tourists and visitors", L7, pr7))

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
        cap[k] = {"src": f"work/r95/{k}.jpg", "dst": f"work/r95/{k}_captioned.jpg", "rows": 3, "cols": 3, "labels": L}
    if '--write' in sys.argv:
        json.dump(out, open(R + 'work/r95/jobs.json', 'w'), indent=1, ensure_ascii=False)
        json.dump(cap, open(R + 'work/r95/caption.json', 'w'), indent=1, ensure_ascii=False)
