"""python3 -I build_display.py  -> haud_display_jobs.json, caption.json (format of work/r112)"""
import json, re
R = "/Users/laurentthevenet/Documents/four-suns/"
M = json.load(open(R + "renders/manifest.json"))
URLS = [M["references"]["hau_everyday_sheet_v2"],
        "https://app-uploads.krea.ai/abe41024-3231-495a-9044-e48d99c94a02/1792732546232-723d9d1b-3e61-45e3-bf24-83ffd029b4e7-ornament_ref.png"]
def head(t):
    return ("Hyper-realistic documentary photography plate: one image, 3x3 grid of nine equal panels, thin white gutters, no captions. "
            "True colour, ARRI Alexa 35 look. Onondaga 2035, " + t + ". Reference image 1 is the wardrobe sheet: dress people from it, copy clothing only. "
            "Reference image 2 is the ornament sheet: every pattern, border and livery uses only these motifs and colours. "
            "NO TEXT RULE: no letters, numbers, glyphs, logos or flags. ")
RULES = ("CLOTHING RULE: no tree, pine, conifer or fir shape and no scene print on any garment or bag; no turtle or animal medallions "
         "on clothing; plackets carry only small round sun discs, crescent moons and five-point stars in plain bead dots; sweaters plain "
         "dark wool with beaded diamond hems. EMBLEM RULE: the white-pine emblem appears only as one small rigid plaque on the OUTSIDE "
         "body of a vehicle; no tree emblem on walls, vaults, interiors, signs or garments; plaques show a plain turtle never antlers. "
         "NO TEXT: hulls, boards, screens and windscreens plain dark glass or solid colour. ")
WORLD = ("WORLD: 3-5 storey barrel-roofed longhouse blocks, ridge skylights, deck galleries; at most one slender timber lookout; "
         "green-and-oxblood liveries; no cars; ornament only purple-and-white bead rows and diamonds; nothing sacred. ")
PEOPLE = ("PEOPLE: women in charcoal placket jackets or floral-beaded tunics over ribbon skirts, bun or braids; men in charcoal wrap "
          "jackets, short hair; youth in quilted bombers; elders in black velvet beadwork; moccasin boots; every face different. ")
VAR = "Mixed nations, ages, outer colours; charcoal at most 1 in 5. "
DISP = ("DISPLAY: messages are only bead-diamond cells, elm door-boards and boards with hung bead tokens, thin gable diamond bands, "
        "small rigid plaques, hung corn braids, matte glowing panels of one photograph. ")
NEV = "words, billboards, neon, banners, flags, portraits, masks, belts, feathers, pitched or flat roofs, over five storeys, cars, Greek key"
G = {}
G["hau_disp_market"] = dict(title="Atlas 12: Markets and commerce", topic="markets and commerce, autumn harvest",
  blocks=RULES+WORLD+PEOPLE+VAR+DISP+"Only 5 is a close-up. Wide panels: people small. ",
  labels=["Long Market arcade", "The maple stall", "Corn, beans and squash", "The craft cooperative", "A jar with its band",
          "The market warden", "Cargo trike courier", "The quay at loading", "Winter market at dusk"],
  panels=["Long Market arcade, wide: vaulted gallery; each stall has an elm slat with hung corn braids or herbs and a small rigid turtle plaque; a fiddler plays.",
   "Maple stall: unprinted jars and tins, each with a cream band of three bead diamonds; a cooperative woman pours a taste for a customer.",
   "Three Sisters stall: heaped corn, beans, squash in black-ash baskets, corn braids hung overhead; a woman bags flour.",
   "Craft cooperative: beadwork and ash baskets, rigid wolf plaque; two devices lie side by side to pay.",
   "Close: hands hold a glass jar with a cream bead-diamond band and a short white bead-strip seal on an elm tag.",
   "Market warden: an elder in velvet and beaded collar tastes soup and hangs a short white-bead slat on a stall post.",
   "Cargo trike at a block door: hatch in one colour band with a diamond row and a rigid plaque; boxes unloaded.",
   "Quay: ferry beside stacked crates each with a bead-diamond mark; a matte panel shows one photograph of a ship.",
   "Winter market at dusk: steaming soup pots, hung corn, lanterns, a matte panel of one steaming bowl."])
G["hau_disp_civic"] = dict(title="Atlas 13: Civic messages, public display and treaty-port outsiders", topic="civic messages, public display and the treaty port",
  blocks=RULES+WORLD+PEOPLE+VAR+DISP+"CIVIC: caution is white on red with a wave pictogram. PORT: bright foreign screens of photographs only. Only 5, 6 are close-ups. Wide panels: people small. ",
  labels=["The tram-stop panel", "The block-front board", "The reading", "Flood warning on the quay", "A glowing panel, slow images",
          "Vaccination day notice", "The port gate", "The treaty port avenue", "Opening a new stop"],
  panels=["Tram stop: raised platform with bead-dot edge, tram on visible rails under wire, a matte panel of tram and lake cells, an elm board on the shelter wall.",
   "Block front: gable diamond band, rigid heron plaque, an elm board of hung bead tokens; neighbours add a token.",
   "Public reading, wide: a woman reader on a hearth-hall step speaks to a standing crowd, children in front, empty hands.",
   "Flood warning at dusk: white-on-red wave cells, amber pole lamps, runners in white diamond sashes calling at doors.",
   "Close: a matte hearth-hall panel of one field photograph with a thin dotted white bead frame; a woman and boy look up.",
   "Close: purple-on-white care cells on a hearth-hall door, a nurse with plain cream packets, elders waiting.",
   "Port gate, wide: bead-dot line in the paving; quiet elm side, bright foreign shop screens beyond; guests with undyed pouches.",
   "Treaty port avenue: shop screens of jackets, outboard motors, drinks, hills; mixed crowd.",
   "Opening a new tram stop: a bareheaded speaker, crew and crowd stand quiet in a ring, a basket of devices, shutters closed."])
out, cap = [], {}
for k, c in G.items():
    body = " ".join(f"{i} {t}" for i, t in enumerate(c["panels"], 1))
    p = head(c["topic"]) + c["blocks"] + "PANELS: " + body + " NEVER: " + NEV + "."
    print(k, len(p)); assert len(p) <= 3200
    assert len(c["labels"]) == 9 and len(c["panels"]) == 9
    out.append({"key": k, "rows": 3, "cols": 3, "labels": c["labels"], "section": "atlas", "title": c["title"], "replaces_url": None,
      "input": {"prompt": p, "aspect_ratio": "16:9", "resolution": "4K", "quality": "max", "background": "opaque", "image_urls": URLS}})
    cap[k] = {"src": f"work/r122/{k}.jpg", "dst": f"work/r122/{k}_captioned.jpg", "rows": 3, "cols": 3, "labels": c["labels"]}
json.dump(out, open(R+"work/r122/haud_display_jobs.json", "w"), indent=1, ensure_ascii=False)
json.dump(cap, open(R+"work/r122/caption.json", "w"), indent=1, ensure_ascii=False)
