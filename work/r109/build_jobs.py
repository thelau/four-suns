"""Build the four Inca leftover grids (atlas chapters 8-11, r109). Run: python3 -I work/r109/build_jobs.py
Skeleton, refs and wording copied from work/r94/build_jobs.py (r86/r94 QA lessons kept)."""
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


WORLD = ("WORLD: peaks untouched; stacked kancha towers of polygonal andesite, battered walls, trapezoidal openings, "
         "flat roof gardens or very low dark bronze roofs; no arches. ")
TOC = "Tocapu: a few LARGE separate square cells, never letter-like marks. "
PEOPLE = ("PEOPLE (Andean, all ages, every face different): men short hair, asymmetric wrap jackets, tapered trousers, "
          "striped chullo in the cold; women mid-calf anacu, lliclla with one silver tupu, braids; elders deep red; crews navy, soft caps. ")
NEV_BASE = "glass walls, gold roofs, spires, hipped or tiled roofs, crosses, cars, brimmed hats, jeans, hoodies, backpacks, Greek key"

CH = {}
CH["inc_lea_health"] = dict(
    topic="health, medicine and schooling",
    blocks=WORLD + TOC + PEOPLE +
    "CARE: never a cross or plus mark, no wall emblem; staff in plain pale green wrap tunics; low beds, "
    "bronze drip stands, stone benches. Only 3, 5, 8 are close-ups. ",
    panels=[
        "Children's ward: a sunlit stone ward, low beds with striped alpaca blankets; small children, one with a nasal oxygen line; mothers and a grandfather on mats; a nurse clips a pulse sensor on a boy's finger.",
        "Neurosurgery theatre, calm and bright: a team in pale green gowns and caps round a patient's head under a smooth sterile drape; a bronze robotic arm; a tumi-shaped scalpel on a tray; a glowing grey skull scan; no blood.",
        "Herbal pharmacy: a stone counter, niches of clay jars, baskets of green coca leaf, dried muña bundles, rolls of red cinchona bark; a pharmacist folds coca into a cloth packet for an elder woman in deep red.",
        "Altitude clinic at the rail terminus: coastal arrivals rest on stone benches with nasal oxygen lines from rounded bronze units; a grandfather in undyed cotton, a Brazilian woman with a wine-red cord bracelet; muña tea in clay cups.",
        "Birth house: a warm stone room, fleeces, a thick rope hangs from a beam over a low bench; a young mother, dressed, holds her newborn in a striped cloth; a midwife of fifty in maroon listens with a bronze ear horn.",
        "Epidemic memorial: on a terrace above the city a long battered andesite wall hung with thousands of cream knotted cords; red kantuta flowers at its foot; the city fills the valley to haze; people small.",
        "Ayllu school: an open stone court high on a tower; seven-year-olds in ochre wrap tops tend raised beds of potato and quinoa with a woman teacher; classroom doors round it.",
        "Cord-reading class: teenagers on stone benches at bronze rails hung with coloured cords; a girl ties a long knot on a pendant; an elder teacher in an indigo tunic lifts a cord.",
        "Earthquake lab in a hall cut into a hill: a full-size polygonal andesite wall stands on a big low grey shake table beside a cracked rubble wall; students in navy watch glowing wave-line panels.",
    ],
    never="plus marks, blood, wounds, white coats, office chairs, desks, monitors, laptops, " + NEV_BASE)

CH["inc_lea_rural"] = dict(
    topic="rural life: herding, terraces and water",
    blocks="COUNTRY: peaks and ridgelines untouched; stone terraces and channels; stone houses with flat or very low dark bronze roofs, solar panels. " + TOC + PEOPLE +
    "FESTIVE (8): long anacu, twin tupu, garlands; men in a red yacolla. Wide panels 1, 2, 4, 5, 8, 9: people under 1/5 frame height. "
    "Only 6, 7 are close-ups. ",
    panels=[
        "Alpaca herd on the high puna: hundreds of cream, brown and black alpacas with coloured wool ear tassels graze a green wetland; a herder woman with a sling and a dog; a stone corral; a far snow peak.",
        "Terrace sowing in the Willkamayu valley: on narrow curved terraces men drive foot ploughs with a small motor on the shaft; women follow dropping maize seed; a river and a rail line run along the valley to the horizon.",
        "Moray from the floor of the bowl: crop keepers and students kneel in trial strips of quinoa, potato and maize; short bronze sensor posts, cord tags on stakes; circular terrace walls rise round them ring above ring.",
        "Tipón channel: a stone channel splits into four clear jets into a basin; a water keeper in navy lifts a bronze sluice gate and ties a knot on his navy cord; green terraces step down to the valley.",
        "Waru waru by Lake Titicaca at dawn: long raised beds of potato and quinoa between straight water canals, mist off the water over frosted grass; Aymara farmers in ear-flap chullos; the lake beyond.",
        "Potato seed bank in a hillside storehouse: a cool stone room, shelves of woven trays holding hundreds of native potatoes, purple, red, yellow, black, speckled; a keeper in an indigo tunic holds up a knobbly purple tuber.",
        "Shearing in a stone shed: an alpaca lies calm on a mat; a young herder runs electric shears; an older woman sorts fleece into cream, fawn, brown, grey and black piles on a stone table.",
        "Herd-marking festival in a puna village: llamas with red and pink wool tassels in their ears; families in festive dress dance in a ring in the stone corral; panpipes and drums; chicha in paired qiru.",
        "Puna school: a one-room stone school with a very low dark roof and solar panels; a teacher and twelve children of mixed ages with palm slabs on stone benches; a small electric school coach on a gravel road to the horizon.",
    ],
    never="tractors, sheep, cattle, horses, eucalyptus, round huts, ponchos on Inca men, " + NEV_BASE)

CH["inc_lea_defence"] = dict(
    topic="defence and civil protection",
    blocks=WORLD + TOC +
    "FORCES: charcoal wool wrap jackets, red shoulder cord, tapered trousers, boots, dark caps; no badges, guns or "
    "camouflage; helmets only on rescuers. HONOUR GUARD: black-and-white checkerboard uncu, red yoke, "
    "llautu headband, bronze star-headed mace. " + PEOPLE + "Wide panels 1, 3, 4, 8, 9: people under 1/5 frame height. Only 5, 6 are close-ups. ",
    panels=[
        "Defence House on a low spur above Wanchaq: a long low complex behind three zigzag terraced walls of huge fitted boulders, flat roof gardens; the city of towers fills the valley to haze.",
        "Relief-map room: in a carved hall officers in charcoal stand round a big clay relief model of the Andes and the coast with red and navy cord markers; bronze lamps.",
        "Coast-guard foiler: a charcoal-and-bronze hydrofoil patrol craft up on its foils off Rimaq, plain hull, one tocapu band; navy crew; grey sea fog; ochre cliffs topped by flat adobe terraces.",
        "Maule border post: a stone bridge spans a broad green river bank to bank; a low stone post; an Inca warden in charcoal and a Mapuche warden in a dark striped poncho and headband check a coach; the road runs on both ways.",
        "Drone-defence unit on a tower roof at dusk: three operators in charcoal, one a woman, with palm slabs; a low rounded pale launcher of small interceptor drones; one drone lifts off; valley lights below.",
        "Honour guard in a plaza: a line of guards in the checkerboard uncu, maces upright, different ages, faces and builds.",
        "Veterans' day in the great plaza: elders in grey robes and deep red each hold a short red knotted cord; a young guard ties a new knot on an old woman's cord; the stone ushnu platform behind.",
        "Mountain rescue below the snow line: on scree at a high pass a team in red jackets and climbing helmets lowers an injured herder on a stretcher by rope; a pale drone hovers; the glacier above untouched.",
        "Earthquake drill: residents stream out of tower gates into a wide plaza and crouch; wardens in navy with hand lamps guide elders and children; one blows a conch; towers all round.",
    ],
    never="flags, banners, medals, salutes, rifles, tanks, berets, people on the ice, plus marks, " + NEV_BASE)

CH["inc_lea_leisure"] = dict(
    topic="sport, music and everyday things",
    blocks=WORLD + TOC + PEOPLE +
    "NIGHT (2): black knit tunic-dresses with metallic tocapu squares. FESTIVE (6): long anacu, twin tupu, garlands; "
    "men in a red yacolla. MUSIC: cane panpipes, quena flutes, wooden drums, conch; no guitars or brass. Only 5, 7, 8 are close-ups. ",
    panels=[
        "Siku band in a district plaza by day: thirty players in two facing rows with paired cane panpipes and big wooden drums; towers behind.",
        "Night terrace stage: a young woman plays a quena beside a producer at a long andesite console with glowing bronze pads; a dancing crowd; warm cord lines of light; city lights below, dark peaks above.",
        "Chasqui relay stadium: a long straight stone-flagged track in a sunken rectangular arena, grassy terraced stands packed; a runner in a cream knit top hands a short knotted cord to the next runner; towers beyond.",
        "Puna marathon: a long line of runners in light knit tops on a stone-paved royal road across golden puna grass; herders and children cheer; the road runs to the horizon; far snow peaks.",
        "Pichca at home: in a sky kancha room a grandmother, a father and two children kneel on a woven mat round a carved stone board; a child throws a small five-sided bone die; maize kernels as counters.",
        "Ayllu dance on a wide stepped street: rows of dancers in festive dress, women spinning in long anacu, men in red yacolla with short staffs; drummers and panpipers; neighbours on terraces.",
        "Recording studio: a stone room hung with thick undyed wool; an elder woman sings into a bronze microphone, eyes closed; a young engineer at a low andesite desk with bronze faders; flutes on stone pegs.",
        "Radio host: a woman of forty in an indigo anacu speaks into a bronze microphone in a small stone booth, headphones on; a plain amber glowing panel; a window to the city.",
        "Flat lay from above on undyed wool: a braided wool bracelet with bronze beads, a knotted cord key with a bronze tag, a woven coca bag with green leaves, a child's striped woven shoulder bag for school, a black-glass palm slab in bronze, a silver tupu.",
    ],
    never="guitars, drum kits, race bibs, trophies, neon, office chairs, laptops, " + NEV_BASE)

LABELS = {
    "inc_lea_health": ["Children's ward", "Neurosurgery, heir to trepanation", "Herbal pharmacy: coca and muña",
                       "Altitude clinic, Karmenqa", "The midwife's birth house", "Memorial of the epidemics",
                       "Ayllu school in a sky kancha", "Learning to read the cords", "Earthquake lab, Yachaywasi"],
    "inc_lea_rural": ["Alpaca herd on the puna", "Terrace sowing with the chakitaqlla", "Moray crop station",
                      "Tipón: the water keeper", "Waru waru raised fields", "Potato seed bank",
                      "Alpaca shearing", "Herd-marking festival", "A puna school"],
    "inc_lea_defence": ["Defence House, Wanchaq", "The relief-map room", "Coast-guard foiler, Rimaq",
                        "Maule border post", "Drone-defence unit", "Checkerboard honour guard",
                        "Veterans' day, Haukaypata", "Mountain rescue below the snow line", "Earthquake drill"],
    "inc_lea_leisure": ["Siku band", "Night act: quena and electronics", "Chasqui relay stadium",
                        "Puna marathon, La Raya", "Pichca at home", "Ayllu dance",
                        "Recording studio", "Runa Simi radio", "Everyday objects"],
}
TITLES = {"inc_lea_health": "Atlas 8: Health, medicine and education",
          "inc_lea_rural": "Atlas 9: Rural life: herding, terraces and water",
          "inc_lea_defence": "Atlas 10: Defence and civil protection",
          "inc_lea_leisure": "Atlas 11: Sport, music and everyday objects"}

jobs, caps = [], {}
for k, c in CH.items():
    body = " ".join(f"{i} {t}" for i, t in enumerate(c["panels"], 1))
    p = head(c["topic"]) + c["blocks"] + "PANELS in order: " + body + " NEVER: " + c["never"] + "."
    assert len(c["panels"]) == 9 and len(LABELS[k]) == 9
    print(k, len(p))
    jobs.append(dict(key=k, rows=3, cols=3, labels=LABELS[k], section="atlas", title=TITLES[k], replaces_url=None,
                     input=dict(prompt=p, aspect_ratio="16:9", resolution="4K", quality="max", background="opaque",
                                image_urls=URLS)))
    caps[k] = dict(src=f"work/r109/{k}.jpg", dst=f"work/r109/{k}_captioned.jpg", rows=3, cols=3, labels=LABELS[k])
json.dump(jobs, open(R + "work/r109/jobs.json", "w"), indent=1, ensure_ascii=False)
json.dump(caps, open(R + "work/r109/caption.json", "w"), indent=1, ensure_ascii=False)
