"""Build the four Qosqo atlas grid jobs (r86). Run: python3 -I work/r86/build_jobs.py"""
import json, os
R = "/Users/laurentthevenet/Documents/four-suns/"
URLS = ["https://app-uploads.krea.ai/abe41024-3231-495a-9044-e48d99c94a02/a44add20-da70-4697-9f75-9ff3272e9498-image.png",
        "https://app-uploads.krea.ai/abe41024-3231-495a-9044-e48d99c94a02/1792732545391-415a2e03-50ac-42f2-a697-432157919d23-ornament_ref.png"]


def head(topic):
    return ("Hyper-realistic documentary photography plate: one image, 3x3 grid of nine equal panels, thin white gutters, no captions. "
            "Natural light, true colour, ARRI Alexa 35 look. Qosqo 2035, " + topic + ". "
            "Reference image 1 is the wardrobe sheet: dress people from it, copy clothing only. "
            "Reference image 2 is the ornament sheet: every pattern, border and livery uses only these motifs and colours. "
            "NO TEXT RULE: no letters, numbers, glyphs, logos or flags; signs are plain glowing panels. ")


WORLD = ("WORLD: snow peaks and ridges untouched; stacked kancha towers 6-20 storeys of pillowed polygonal andesite, battered walls, "
         "trapezoidal windows, lintels, terrace gardens, low thatch-shaped dark bronze roofs; no glass walls, gold or arches; no cars. "
         "Tocapu: separate square cells, never a meander. ")
TRANS = ("TRANSPORT: rail and tram lines run both ways to a station, a portal or the horizon; "
         "each gondola line is ONE cable loop on single towers, two parallel spans never crossing, every cabin hung from it. ")
SCALE = ("SCALE: 4 million; the valley floor filled wall to wall for 30 km, fading into haze; wide-panel people under 1/5 frame height. ")
PEOPLE = ("PEOPLE (Andean faces, all ages, every face different): men short-haired, asymmetric charcoal, indigo or ochre wrap jackets, "
          "tocapu chest band, tapered trousers, chullo in the cold; women mid-calf indigo, maroon or black anacu, "
          "lliclla with one silver tupu, flat head cloth, braids; elders deep red; crews navy workwear, soft caps. ")
NEV_BASE = "spires, domes, gold roofs, steep or pyramid roofs, crosses, cars, brimmed hats, Greek key"

CH = {}
CH["inc_atl_above"] = dict(
    topic="the city from above and afar, dry season",
    blocks=WORLD + TRANS + SCALE + "No foreground people. ",
    panels=[
        "Straight-down satellite view: a narrow valley running upper left to lower right between brown ridges, filled for 30 km by a grey-ochre city ending at a small lake; a farm plain upper left, a river canyon at the top.",
        "Aerial at 800 m: the old core, a long body of low stone blocks tapering to a tail where two stone-lined channels meet, its head the zigzag walls of Saqsaywaman on the hill; a vast plaza mid-body; towers all round; no animal figure.",
        "Aerial dusk at 400 m down the valley: towers lighting up, straight lit avenues, a lit train running to the horizon, a far snow peak pink.",
        "Drone at 70 m among 16-20 storey towers: open stone courts inside each, terrace gardens, tiny figures; one gondola line runs into the distance; a tram avenue below.",
        "Approach over the north-west rim: a rack railway with a toothed centre rail leaves a trapezoidal tunnel portal and curves down a stone ledge, a charcoal-and-bronze train on it, the track running on to a station; beside it a stone road with a long low electric coach and cyclists.",
        "Telephoto from the southern rim, clear noon: towers across the whole valley floor, Saqsaywaman hill opposite, terraced slopes, bare ridges, a great snow peak far behind.",
        "Night from the rim: millions of warm windows to the horizon, lit rail lines, glowing gondola cabins; above black ridges a glacier lit only by the full moon.",
        "From 250 m: the Qorikancha, the only temple: fitted dark ashlar chambers round a court, a curved ashlar wall over terraced gardens, low bronze roofs, one thin gold band; straight lines of bronze studs radiate from it.",
        "Main interchange from above, noon: a long low andesite hall, low bronze roof; four rail tracks enter from one frame edge and leave from the other; trams on its avenue; a gondola line ends at a station on its roof.",
    ],
    never="other temples, castles, glass towers, lights on peaks, map labels, " + NEV_BASE)

CH["inc_atl_districts"] = dict(
    topic="its districts, dry season",
    blocks=WORLD + TRANS + PEOPLE + SCALE + "Panels 4, 6, 7, 8, 9 are wide. ",
    panels=[
        "Old core: a straight narrow lane between massive polygonal andesite walls, trapezoidal doorways, two-storey houses, a stone water channel down the middle; residents, a courier.",
        "Business district: an avenue of the tallest 20-storey towers, bronze louvres; staff in charcoal wrap jackets and black anacu with palm slabs; a tram.",
        "University quarter: stone courts terraced up a hillside, halls with square stone pillars, students on wide steps.",
        "Rail and storehouses: freight trains on tracks to the horizon; a cable freight line up to a terraced hill with straight rows of long rectangular stone storehouses, old rows straw-thatched, new rows dark bronze.",
        "Market district: a covered stone hall open to a plaza; heaps of potatoes, oca, maize, chillies, coca, cloth; dense shoppers.",
        "Working towers: tightly packed plain 18-20 storey towers of rough stone and clay plaster, laundry on every terrace, a crowded tram stop.",
        "Waterfront: 10-14 storey towers along a broad stone-lined river channel with stepped banks, flat stone footbridges, families, cyclists.",
        "Park and the wealthy hillside: families picnic on a great lawn below the zigzag walls of Saqsaywaman; beyond, low 3-5 storey stone compounds in deep terrace gardens and native trees.",
        "City edge: the last 8-12 storey towers stop at a great stone gateway wall across the valley neck; beyond, maize and quinoa terraces, a small reed lake, a rail line and road running out beside the wall to the horizon.",
    ],
    never="round storehouses, other temples, shanty towns, glass towers, " + NEV_BASE)

CH["inc_atl_people"] = dict(
    topic="the people of the city, dry season",
    blocks=("WORLD: polygonal andesite, trapezoidal doors, lintels, low dark bronze roofs; no glass walls, gold, arches or spires. "
            "Tocapu: separate square cells, never a meander. " + PEOPLE +
            "Everyone wears a braided cord bracelet; visitors' bracelets are wine red. Only panels 3, 4, 9 are close-ups; the rest are medium shots with many people. "),
    panels=[
        "Shift change at the rail yards, cold dawn: crews in navy workwear, storehouse keepers in indigo tunics with quipu cords, a young woman driver, a grey foreman; a freight train behind.",
        "A royal-descent family on a garden terrace: a grey-haired man with large round earspools in a black wrap tunic-coat, his wife in deep red with a patterned lliclla, a grown daughter in black anacu, a small grandson in ochre.",
        "Close: four generations on a stone bench in a tower courtyard: a great-grandmother in deep red, her son in an indigo wrap jacket, a granddaughter in maroon anacu holding a baby in a striped cloth.",
        "Close: on stone steps an Inca student in indigo anacu laughs with a Mapuche classmate in a black wrap dress with a large silver chest ornament and a woven headband, and a northern Kichwa man with one long braid, white trousers and a dark blue wrap.",
        "A coastal family from Rimaq on a tram platform: light undyed brown and cream cotton with one tocapu band, red shell necklaces, a cream head cloth.",
        "Aymara traders at the market: a woman with a bright striped carrying cloth knotted on her back, two braids joined by black wool tassels, dark green anacu; a man in an ear-flap chullo and short brown wool jacket; bales of alpaca fibre.",
        "Amazonian families in a tower courtyard: women and men in long plain brown cotton robes, thin red face lines, seed necklaces; children in ochre tops; a neighbour helps carry a sack.",
        "Visitors at the interchange: a Chinese silver buyer, a woman in a plain dark jacket, with a colleague; a Filipino family, the father in a sheer cream embroidered shirt, the mother in a light print dress, their daughter; a young Inca guide in a cream knit top.",
        "Close: three elders, two women in deep red and a man in a grey chullo, play dice on a stone board in a plaza; a teenage grandchild watches.",
    ],
    never="cloned faces, suits, ponchos on Inca men, feather headdresses, bowler hats, colonial dress, " + NEV_BASE)

CH["inc_atl_daynight"] = dict(
    topic="one dry-season day in August, pre-dawn to late night",
    blocks=WORLD + TRANS + PEOPLE +
           "NIGHT OUT (panel 8): black knit tunic-dresses with metallic tocapu squares, short capes; men in long black tunic-coats, red yacolla on one shoulder. " + SCALE,
    panels=[
        "Pre-dawn, frost: a wholesale yard under warm lamps; a freight tram unloads potato sacks and coca bales; porters in chullos, breath steaming.",
        "Dawn: on a tower terrace an elder woman blows three coca leaves toward the first sun on a snow peak; frost on potted plants; towers below in cold blue mist.",
        "Morning: neighbours sweep a straight line of bronze studs in an avenue's paving; children in ochre wrap tops walk past with a teacher; long shadows.",
        "Midday, harsh high sun: workers on a terrace bench eat from clay bowls; a woman pours chicha from a small jug into a pair of wooden cups; black shadows.",
        "Afternoon, dry wind: in a courtyard women weave on backstrap looms tied to posts; dust haze over the valley; folded cloth in wall niches.",
        "Evening rush, wide: a gondola station carved into a terrace, long queues on wide stone stairs, cabins close together on ONE cable loop whose two parallel spans run downhill on single towers to a station on the valley floor.",
        "Dusk, wide: a stone-lined river channel at blue hour, thousands of windows lighting up, families on the stepped banks, a far snow peak pink.",
        "Night out: a street of chicha houses under warm bronze lamps; young people dressed for the night; skewers on a grill; a panpipe trio.",
        "Late night, freezing, wide: an empty avenue under dim amber lamps, frost, one lit night tram, two night wardens in navy with hand lamps; the Milky Way above the ridges.",
    ],
    never="neon, bottles, umbrellas, eucalyptus, " + NEV_BASE)

LABELS = {
    "inc_atl_above": ["The Qosqo valley from orbit", "The puma plan from the air", "Aerial dusk down the valley",
                      "At skyline height: Wanchaq", "Approach: rack railway and royal road", "Skyline from the southern rim",
                      "Night skyline, moonlit glacier", "The Qorikancha from the air", "Wanchaq interchange from above"],
    "inc_atl_districts": ["Old core: Hanan Qosqo", "Business district: Wanchaq", "University quarter: Toqokachi",
                          "Rail and storehouses: Qayra", "Market district: Rimaqpampa", "Working towers: Larapa",
                          "Waterfront: the Huatanay channel", "Saqsaywaman park and panaca terraces", "City edge: Rumiqolqa gate"],
    "inc_atl_people": ["Shift change at Qayra", "A royal-descent family", "Four generations",
                       "Students: Mapuche and Kitu classmates", "A coastal family from Rimaq", "Aymara traders",
                       "Amazonian families in Larapa", "Visitors: China and the Philippines", "Retired elders at dice"],
    "inc_atl_daynight": ["4:45 Pre-dawn freight", "6:15 Dawn: k'intu to the apu", "7:40 Sweeping the ceque line",
                         "12:45 Midday on the terrace", "15:30 Afternoon looms, dry wind", "17:45 Evening rush: the gondola",
                         "18:20 Dusk on the Huatanay", "22:00 Night out: chicha street", "2:30 Late night, frost"],
}
TITLES = {"inc_atl_above": "Atlas 1: From above and afar", "inc_atl_districts": "Atlas 2: Districts",
          "inc_atl_people": "Atlas 3: People of the city", "inc_atl_daynight": "Atlas 4: Day and night"}

jobs, caps = [], {}
for k, c in CH.items():
    body = " ".join(f"{i} {t}" for i, t in enumerate(c["panels"], 1))
    p = head(c["topic"]) + c["blocks"] + "PANELS in order: " + body + " NEVER: " + c["never"] + "."
    assert len(c["panels"]) == 9 and len(LABELS[k]) == 9
    print(k, len(p))
    jobs.append(dict(key=k, rows=3, cols=3, labels=LABELS[k], section="atlas", title=TITLES[k], replaces_url=None,
                     input=dict(prompt=p, aspect_ratio="16:9", resolution="4K", quality="max", background="opaque",
                                image_urls=URLS)))
    caps[k] = dict(src=f"work/r86/{k}.jpg", dst=f"work/r86/{k}_captioned.jpg", rows=3, cols=3, labels=LABELS[k])
json.dump(jobs, open(R + "work/r86/jobs.json", "w"), indent=1, ensure_ascii=False)
json.dump(caps, open(R + "work/r86/caption.json", "w"), indent=1, ensure_ascii=False)
