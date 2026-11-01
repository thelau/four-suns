# Maya keeper rulings: evolution and exchange (1 Nov 2026)

Keeper of the Maya League, applying the evolution-and-exchange rule Laurent approved on 1 Nov 2026 (docs/03-production-rules.md).
Sources: reviews/influence_maya.md, reviews/influence_summary.md (4, 6, 7, 7.1), reviews/outside_eyes.md (Maya), canon/maya/world_gazetteer.md, world_states.json.
Canon written: docs/canon/maya.md "Exchange and influence (1 Nov 2026)", revised people_block and variation_block, inline supersede notes; canon/maya/spec.json (people_block, variation_block, influence_block, exchange); canon/maya/influence_block.txt (641 chars); canon/maya/core_block.txt ("jeans" became "Columbian twill, some plain", 671 chars).
Not edited (shared files): work/fixjobs_tool.py, docs/03, docs/08, docs/02-decisions-log.md, CLAUDE.md. Proposed TAIL: reviews/tail_maya.txt (274 chars; with it the longest built prompt is 2,983 characters).

## Rulings (JSON)

```json
[
 {"panel": "canon: variation axis 9 'Foreign influence, kept weak'; variation_block 'influence only as one cut on a Maya garment'; people_block 'global basics always with one local piece'",
  "finding": "Caps influence far below canon's own numbers (22 % non-Mayan homes, Mexico 24 %, Columbia 22 %, China 15 % of trade) and Mayanises foreigners.",
  "ruling": "ACCEPT",
  "in_world_reason": "A maritime league with a free port and 2.4 M people abroad borrows freely at its surface and keeps its core (Thailand, Meiji Japan), not the High Castle model.",
  "corrected_scene_sentence_for_prompt": "CROWD MIX (street of ten): 3 in full Maya dress, 3-4 with a Maya core plus one to three partner pieces, 1-2 in plain partner-made basics with only a wristband, 1-2 foreign residents or guests in their own dress, never ipils or Maya bands.",
  "canon_rule_added": "docs/canon/maya.md 'Exchange and influence': context ladder, mix tags, frame quota; people_block and variation_block revised; axis 9 superseded."},
 {"panel": "influence_maya.md influence_block draft",
  "finding": "Uses the Canton padded jacket (now owned by the Mexica world) and generic 'jeans' (our world's default).",
  "ruling": "ADAPT",
  "in_world_reason": "The League's visible borrowed outerwear is Columbian canvas and twill and Caribbean madras; its Chinese layer is a small, older Cantonese community in Chuburná and Kusamil (tea houses, porcelain), so the four worlds' Chinese layers stay distinct.",
  "corrected_scene_sentence_for_prompt": "Maya borrow and remake: tan Columbian canvas work coats with one woven band, indigo Columbian twill trousers, madras yokes at the coast, plain Brazilian cotton jerseys.",
  "canon_rule_added": "canon/maya/influence_block.txt; NEVER: Canton padded jacket, generic jeans."},
 {"panel": "Mexican-Spanish and Cuban culture (open question 4)",
  "finding": "Bread, pork, guitars and couple dancing are also what makes OUR Mérida look like our Mérida.",
  "ruling": "ADAPT",
  "in_world_reason": "They cross the Grijalva and the Yucatán Channel as they did in our Yucatán, but only as food, music, sport and loanwords, remade in Yucatec. Clothing, buildings and rites stay Maya, so the traveller hears a guitar trio singing in Yucatec under a stepped-triangle frieze with no cathedral behind it.",
  "corrected_scene_sentence_for_prompt": "a guitar trio singing in Yucatec; pork pib with sour oranges wrapped in chaya leaves; Mexicans in pale guayaberas and striped rebozos, never a Maya.",
  "canon_rule_added": "Partners table: Mexico = food, music, sport and words in Maya life; guayabera, rebozo and palm hats on Mexicans only."},
 {"panel": "bans: rebozo or guayabera on Maya, Roman arches, crosses in Maya rites, slab phones, text, brands, flags, banana leaves on the pib",
  "finding": "Proposal asks which bans are identity rather than purity.",
  "ruling": "REJECT (keep the bans)",
  "in_world_reason": "These are either our world's post-conquest emblems (rebozo, guayabera, Roman arch, cross, banana-leaf cochinita) or our-world leakage (slab phones, brands, text, flags); dropping them makes the League read as our Yucatán.",
  "corrected_scene_sentence_for_prompt": "no rebozo or guayabera on Maya, no Roman arches, no crosses or candles, no slab phones or tablets, no brand marks.",
  "canon_rule_added": "Bans KEPT list in 'Exchange and influence'."},
 {"panel": "bans: pigs, chickens, cattle; porcelain; madras only on visitors; seed line on all crops; brimmed hats in scenes; backpacks on visitors; import shops only in Kusamil",
  "finding": "Ban this universe's own partners' goods.",
  "ruling": "ACCEPT (relax)",
  "in_world_reason": "Spain held Cuba from 1511 and New Spain from 1521 here; pigs, hens, citrus and madras reached every Caribbean free port, and canon land use gives the League 11 % pasture. A Canton trading house is exactly where Canton porcelain belongs.",
  "corrected_scene_sentence_for_prompt": "hens scratch under a sour-orange tree, a sow in a stick pen; Canton porcelain cups of cacao; a Kusamil woman in an ipil with a madras yoke.",
  "canon_rule_added": "Bans RELAXED list (animals out of capital streets; seed line limited to maize and milpa crops; palm hats on Mexicans and Chichén guides; plain canvas rucksacks; import grocers with text-free packing)."},
 {"panel": "atlas_defence 3 (r147) 'generic denim bib overalls'",
  "finding": "QA removed a legitimate partner borrowing.",
  "ruling": "ADAPT",
  "in_world_reason": "Columbian twill workwear is the League's commonest borrowed garment; the defect was the unnamed our-world look, not the borrowing.",
  "corrected_scene_sentence_for_prompt": "his father in Columbian indigo twill bib overalls over a natural brown cotton shirt with a woven sash",
  "canon_rule_added": null},
 {"panel": "var_may_varx_G 4 (generic overshirt, tee, chinos); var_may_varx_I 7 (generic hi-vis coveralls, leather gloves)",
  "finding": "Flags removed plain imported basics.",
  "ruling": "ADAPT",
  "in_world_reason": "N-tag basics are normal in a 6 M trading city if they have a partner form and one local marker.",
  "corrected_scene_sentence_for_prompt": "a tan Columbian canvas work coat with one woven red stepped band over a plain dark indigo cotton tee, indigo Columbian twill work trousers; maize-yellow civil-protection coveralls of Columbian make, plain leather work gloves",
  "canon_rule_added": null},
 {"panel": "digital_1 5 (Western tubular-steel hospital bed); interiors 7 (generic drip stand)",
  "finding": "Licensed medical equipment flagged as Western.",
  "ruling": "ADAPT",
  "in_world_reason": "Medicine is an Atlantic Europe import by canon; the bed and drip stand are licensed machines, domesticated with woven covers in a Mayapán pillar hall.",
  "corrected_scene_sentence_for_prompt": "a low cream adjustable ward bed of Amsterdam make with a woven cover; a plain steel drip stand of Atlantic make by the hammock",
  "canon_rule_added": "Interiors line amended (plain imported equipment in partner form)."},
 {"panel": "atlas_people 6 'Mexican residents', atlas_people 9 and var_may_var_F 2/4/5 (foreigners in Maya ipils and bands)",
  "finding": "Foreigners Mayanised by reference 2.",
  "ruling": "ACCEPT",
  "in_world_reason": "Visitors and residents dress as they do at home; reference 2 governs locally made ornament only.",
  "corrected_scene_sentence_for_prompt": "a Mexican family at home round a table under a flowered oilcloth: the father in a pale guayabera, the mother in a plain cotton dress with a striped rebozo; only one local piece each, a woven wristband",
  "canon_rule_added": "Foreigners never wear ipils or the ornament sheet's bands (a foreigner may wear Maya ceremonial dress only at a mixed wedding)."},
 {"panel": "food 3x3 (9/9 heritage), atlas_leisure 3x3 (9/9 heritage)",
  "finding": "No partner food, drink, sport or music anywhere.",
  "ruling": "ADAPT",
  "in_world_reason": "Food and youth music hybridise fastest; the grids keep their local anchors (honey, pitz, bul, festival drums) and gain both halves of each hybrid.",
  "corrected_scene_sentence_for_prompt": "food 1 pork pib with sour oranges; 2 tamal beside a Mexican torta counter; 4 cacao and coffee bar; 6 Kusamil fish grill beside Cuban rice and beans; 9 Cantonese noodle stall beside venison skewers; leisure 3 marimba with bongos and guitar; 5 football on a clay pitch; 6 Jamaican sound system with henequen-wrapped speakers",
  "canon_rule_added": "Domain balance in 'Exchange and influence'."},
 {"panel": "devices (foreign visitors' phones)",
  "finding": "Proposal adds a dark Canton fold-slate for one device in ten.",
  "ruling": "ADAPT",
  "in_world_reason": "An open slab breaks the slab-phone ban in renders; foreign visitors may hold a dark folding phone, closed. League people keep the screenfold, with earbuds worn in jade ear-spool rims as the hybrid.",
  "corrected_scene_sentence_for_prompt": "a Columbian agent in pale seersucker with a dark closed folding phone",
  "canon_rule_added": "Devices 70/20/10 line."},
 {"panel": "foreign faiths and foreign-run buildings",
  "finding": "4 % foreign faiths and the trading houses are invisible.",
  "ruling": "ADAPT",
  "in_world_reason": "They exist as interiors inside their own communities and courts (Canton trading house behind a League stucco front with a lacquered inner gate); never on the skyline, never a cross in a Maya frame. No render scheduled for a chapel interior.",
  "corrected_scene_sentence_for_prompt": "a low League-built limestone house round a paved court with a lacquered timber inner gate",
  "canon_rule_added": "Architecture 85/10/5 and religion lines."}
]
```

## Queued renders (r145, r146, r147)

- 311 jobs built (r145 123, r146 17, r147 171 incl. 12 new). 130 existing scenes rewritten to the context ladder (each with a `mix` field: tags, two foreign and two hybrid objects, dose-0 people), all keeping the fix they were queued for. 2 flags that removed a partner borrowing converted (var_may_varx_G 4, var_may_varx_I 7; atlas_defence 3 is among the rewrites). 167 jobs marked "influence": false with an `influence_note` (ritual/state 32, memory/defence/close-up 36, historic 29, skyline/vehicle 19, studio 15, festival/Wayeb'/protest 11, city kit 9, sacred zone 6, highland 5, story infrastructure 5); "jeans" replaced by "indigo Columbian twill trousers" in 3 of them.
- New jobs appended to r147: var_may_var_E 3, 4, 5, 6 (youth H looks); var_may_var_F 3, 6, 7 (madras-yoke Kusamil woman, canvas-coat port clerk, N-tag capital youth); var_may_varx_J 4, 6 (Chuburná office woman, Chicxulub harbour man); var_may_varx_I 1 (norte canvas coat); display_1 9 (market payment beside an import stall); digital_2 8 (import grocer interior). Food, atlas_leisure, atlas_people and interiors were already fully queued, so their exchange comes from the rewrites.
- New captions (code-drawn): food 1 "Pork pib", 2 "Tamal and torta counters", 4 "Cacao and coffee bar", 6 "Kusamil quay: fish grill, Cuban rice", 9 "Night market: Cantonese noodle stall"; atlas_leisure 3 "Marimba, bongos and guitar", 5 "Football on a clay pitch, Kanasín", 6 "Sound-system night, Chicxulub"; display_1 8 "Podium shops and an import grocer"; digital_2 8 "Import grocer: paying with the wristband".
- For the orchestrator: (1) swap the Maya TAIL in work/fixjobs_tool.py for reviews/tail_maya.txt (the current tail still bans "brimmed hats" and "horses" outright); (2) mirror a one-line Maya note into docs/08 and the decisions log; (3) ref1 for crowd and youth cells should move to the new E/F/J sheets once those cells are installed.
