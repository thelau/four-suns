"""Build the three Qosqo atlas grid jobs, chapters 5-7 (r94). Run: python3 -I work/r94/build_jobs.py"""
import json
R = "/Users/laurentthevenet/Documents/four-suns/"
URLS = ["https://app-uploads.krea.ai/abe41024-3231-495a-9044-e48d99c94a02/a44add20-da70-4697-9f75-9ff3272e9498-image.png",
        "https://app-uploads.krea.ai/abe41024-3231-495a-9044-e48d99c94a02/1792732545391-415a2e03-50ac-42f2-a697-432157919d23-ornament_ref.png"]


def head(topic):
    return ("Hyper-realistic documentary photography plate: one image, 3x3 grid of nine equal panels, thin white gutters, no captions. "
            "ARRI Alexa 35 look. Tawantinsuyu 2035, " + topic + ". "
            "Reference image 1 is the wardrobe sheet: dress people from it, copy clothing only. "
            "Reference image 2 is the ornament sheet: every pattern, border and livery uses only these motifs and colours. "
            "NO TEXT RULE: no letters, numbers, glyphs, logos or flags; signs and screens are plain glowing panels. ")


# r86 QA: "low thatch-shaped roofs" still rendered steep hipped caps, so roofs are now written flat or very low.
WORLD = ("WORLD: peaks untouched; stacked kancha towers of polygonal andesite, battered walls, trapezoidal openings, "
         "flat roof gardens or very low dark bronze roofs; coast adobe, flat roofs; no arches. ")
# r86 QA: tocapu bands on clothes rendered as letter strings.
TOC = "Tocapu: a few LARGE separate square cells, never letter-like marks. "
PEOPLE = ("PEOPLE (Andean, all ages, every face different): men short hair, asymmetric wrap jackets, tapered trousers, "
          "striped chullo in the cold; women mid-calf anacu, lliclla with one silver tupu, braids; elders deep red; crews navy, soft caps. ")
NEV_BASE = "glass walls, gold roofs, spires, hipped or tiled roofs, crosses, cars, brimmed hats, hoodies, Greek key"

CH = {}
CH["inc_atl_transport"] = dict(
    topic="inside the transport",
    blocks=WORLD + TOC +
    "VEHICLES: battery-electric, charcoal-and-bronze, plain fronts with lamps; wool-cushioned benches. "
    "TRANSPORT: every track and cable runs on both ways to a station, a portal or the horizon; nothing emerges from a wall; "
    "each cable line: two parallel spans of ONE cable on single towers, cabins hung from it. "
    + PEOPLE + "No close-ups. ",
    panels=[
        "Rack halt on the rim: a carriage at a stone platform, doors open, stepped floor inside; the toothed rail climbs to a trapezoidal tunnel portal and runs down to the city.",
        "Gondola cabin: riders on two facing benches; ahead the cable runs over single towers to a station cut into a terrace where the line ends; the return span carries cabins down.",
        "Cable freight: a stone loading hall by storehouse rows; pale pods arrive on the cable; keepers in indigo tunics unload sacks; the cable runs downhill tower to tower to a rail yard.",
        "Chasqui relay hall: parcels with cord tags in trapezoidal niches; two couriers in cream knit tops hand a parcel over a stone counter; outside a small pale drone lands on a stone pad.",
        "Titicaca catamaran: deck under a solar roof, white composite twin hulls with upswept reed-boat prows; Aymara riders in striped carrying cloths; a grey stone lakeside town, stone burial towers, far snow range.",
        "Airship cabin: a passenger gondola, wide windows, far below dry valleys and a terraced town, snow peaks far off; crew in navy; a Kichwa man with one long braid.",
        "Rimaq port hall: a long adobe hall, diamond-lattice reliefs, shade canopies, open to a quay, a white five-hull ship with three rigid wing sails; a Filipino couple, a Chinese trader, clerks in undyed cotton.",
        "Night tram at a stop, from the platform: inside under amber lamps a nurse in pale green, a warden with a hand lamp, a dozing boy; flush rails run ahead to the next lit stop and back into the distance; no wires.",
        "Wanchaq concourse: a long andesite hall on square piers, both ends wide open; navy, green, red and ochre trains at four platforms; tracks leave both ends along the valley; crowds.",
    ],
    never="lines ending in the air, extra or crossing cables, wire webs, subway kit, neon, " + NEV_BASE)

CH["inc_atl_seasons"] = dict(
    topic="the seasons of the Cusco highlands, June to May",
    blocks=WORLD.replace("coast adobe, flat roofs; ", "") + TOC + PEOPLE +
    "FESTIVE (2, 8): red tapestry uncu, bronze sun disc, llautu headband, no crown; long anacu, twin tupu, flower garlands. "
    "SAME PLACES: 3, 7, 9 one farm of stone terraces, a stone channel, a row of long rectangular storehouses, towers down the valley; "
    "2, 5 one lawn below Saqsaywaman's zigzag walls above the city. "
    "Wide panels 1, 2, 3, 5, 6, 7, 9: people under 1/5 frame height. No close-ups. ",
    panels=[
        "Early June, before dawn, stars: thousands of pilgrims camp in a stony valley below a great glacier; dancers in shaggy dark fringe robes guard a line of stone cairns at the ice foot; nobody on the ice.",
        "June solstice dawn, hard frost: the white lawn crowded with thousands in llicllas and chullos, breath steaming, rows of celebrants in red; first sun on the eastern ridge, the city below in blue shadow.",
        "July, dry season, frosty dawn: brown stubble white with frost, alpacas grazing, the channel a trickle, cloudless deep blue sky, dust haze over the city.",
        "September sowing: on steep potato fields men drive foot ploughs into dark soil, women drop seed potatoes from cloth bundles, a child carries seed; a small pale electric carrier.",
        "October, first rain: a dark storm with grey rain shafts sweeps up the valley over the towers; drops darken the dust; people pull llicllas over their heads.",
        "December melt: a grey retreating glacier above a turquoise lake; its stream fills stone channels to a reservoir; a water keeper in navy reads a bronze gauge post; nobody on the ice.",
        "January rains: terraces deep green with tall maize, the channel spilling over, a black afternoon storm with hail over the ridges, mist, farmers hurrying.",
        "February, Pukllay: on the stepped banks of a full brown river channel in town, young people in festive dress dance in light rain, throwing water and petals; panpipers.",
        "May harvest: golden maize, families cutting and bundling it, women carrying cobs in striped cloths to the storehouses; clear sky, fresh snow on the far peak.",
    ],
    never="snow in the city, autumn leaves, umbrellas, eucalyptus, masks, whips, round huts, tractors, " + NEV_BASE)

CH["inc_atl_tourists"] = dict(
    topic="visitors from its regions and partner nations",
    blocks=WORLD + TOC + PEOPLE +
    "VISITORS, each group distinct: Aymara (striped carrying cloth, tasselled braids, ear-flap chullo); "
    "Mapuche (black wrap dress, big silver chest ornament, headband); "
    "Kichwa (men one long braid, white trousers; women white blouse, black wrap skirt); "
    "coast (undyed cotton, red shell necklaces); Amazonian (long brown robes, red face lines); "
    "foreigners in plain global clothes, wine-red cord bracelets. Only 5, 6, 7 are close-ups. ",
    panels=[
        "Saqsaywaman: an Aymara family and a Mapuche couple at the giant zigzag walls of fitted boulders, a child touching a stone; groups on the terraces; the city filling the valley.",
        "Qorikancha from outside: a curved dark ashlar wall over terraced gardens, low bronze roofs, one thin gold band; Kichwa pilgrims and a coastal family at the garden edge; a priest in a cream robe.",
        "Moray: deep concentric circular terraces, rings planted in green and gold strips; young Brazilian and New Granadan visitors follow an Inca crop keeper on the rim.",
        "Rimaq summer: a grey pebble beach under ochre cliffs topped by adobe terraces; highland families paddling, a Polynesian family; a white wing-sail ship nears the port.",
        "Close: a stone guest house court; an elder host in deep red pours herb tea into clay cups for a Mexican family with luggage.",
        "Close: in an old-core lane a young woman guide with a short staff hung with a cream knotted cord shows a huge many-angled fitted stone to an elderly Chinese couple and a Kichwa family.",
        "Close: textile stalls, weavers at backstrap looms, folded cloth; a Brazilian woman presses her wine-red cord bracelet to a weaver's wrist; an Amazonian woman looks on.",
        "Arrival hall at the rack terminus: trains at platforms, tracks leaving its open end up the slope to a portal; Mapuche students, an Amazonian family, coastal pilgrims meet relatives.",
        "Rack railway tour: an open-sided car on a toothed rack track down a cliff ledge into a green terraced valley; Aymara schoolchildren at the rail; the track runs down to a river station and up to a portal.",
    ],
    never="selfie sticks, raised flags, ponchos on Inca men, round huts, " + NEV_BASE)

LABELS = {
    "inc_atl_transport": ["Rack railway: carriage and rim halt", "Gondola cabin and its station", "Cable freight to the qollqa",
                          "Chasqui relay hall", "Titicaca catamaran, Chukiwitu", "High airship cabin",
                          "Rimaq port hall", "Night tram", "Wanchaq interchange concourse"],
    "inc_atl_seasons": ["Early June: Qoyllur Rit'i", "June solstice: Inti Raymi frost", "July: the dry terraces",
                        "September: potato sowing", "October: the first rain", "December: the glacier melt",
                        "January: height of the rains", "February: Pukllay, the rain play", "May: the maize harvest"],
    "inc_atl_tourists": ["Visitors at Saqsaywaman", "The Qorikancha from outside", "Moray terraces",
                         "Rimaq beach and port", "An ayllu guest house", "A guide and her group",
                         "Textile stalls, Chinchero", "Arrival hall, Karmenqa", "Rack-railway tour to Pisaq"],
}
TITLES = {"inc_atl_transport": "Atlas 5: Inside the transport", "inc_atl_seasons": "Atlas 6: Seasons",
          "inc_atl_tourists": "Atlas 7: Tourists and visitors"}

jobs, caps = [], {}
for k, c in CH.items():
    body = " ".join(f"{i} {t}" for i, t in enumerate(c["panels"], 1))
    p = head(c["topic"]) + c["blocks"] + "PANELS in order: " + body + " NEVER: " + c["never"] + "."
    assert len(c["panels"]) == 9 and len(LABELS[k]) == 9
    print(k, len(p))
    jobs.append(dict(key=k, rows=3, cols=3, labels=LABELS[k], section="atlas", title=TITLES[k], replaces_url=None,
                     input=dict(prompt=p, aspect_ratio="16:9", resolution="4K", quality="max", background="opaque",
                                image_urls=URLS)))
    caps[k] = dict(src=f"work/r94/{k}.jpg", dst=f"work/r94/{k}_captioned.jpg", rows=3, cols=3, labels=LABELS[k])
json.dump(jobs, open(R + "work/r94/jobs.json", "w"), indent=1, ensure_ascii=False)
json.dump(caps, open(R + "work/r94/caption.json", "w"), indent=1, ensure_ascii=False)
