# Influence and exchange across the Four Suns: cross-world review (1 Nov 2026)

Reviewer: anthropologist of globalisation and cultural exchange (simulated). Status: CANON PROPOSAL, nothing in canon has been edited.
Per-world models: `reviews/influence_mexica.md`, `reviews/influence_inca.md`, `reviews/influence_maya.md`, `reviews/influence_haudenosaunee.md`.
Trigger: Laurent, 1 Nov: the civilisations stay extremely tied to their original culture; in reality culture is diluted and enriched by external influences; there should be a balance in everything; people are inspired by other cultures too.

## 1. Verdict

Laurent is right, and the cause is in the pipeline, not in any one image. The four worlds were designed with a rich influence history in the canon text (Chinese variolation in the 1640s, the Silver Route, Andean residents, Québec traders, Caribbean marimba, Dutch cloth), but the production rules turn that history into near-zero visible influence. Every 2035 frame is built from a heritage people_block, a heritage wardrobe sheet as reference 1 and a heritage ornament sheet as reference 2, then checked against a purity test. The result is a set of societies that look like open-air museums of themselves at 2035 density: the opposite of what unconquered, trading, modern societies actually look like.

The fix keeps every world's identity and does not import our world's Americanisation. It changes the test from "is anything foreign?" to "is this still unmistakably this world, and does every foreign thing come from this world's own partners?".

## 2. How the pipeline produces purity (cross-world diagnosis)

1. **The test is a purity test.** `docs/03-production-rules.md`, Evolution rule: "strip the paint, nothing reads as a 1500s original, nothing reads as generic Western". It only lists what to remove. Nothing asks for influence, so every reviewer round removes it.
2. **A hard numerical cap.** `docs/08-prompt-lessons.md` line 75: "influence is one detail on 2-10% of local garments, never a global look"; `docs/canon/mexica.md` variation section 11: China, the strongest partner, "about 10% of Mexica garments", "influence enters the Mexica kit only as one adopted detail"; decisions log line 339: "partner influence capped, no hyper-globalisation". A real trading capital of 30 M has far more than one borrowed detail per ten garments.
3. **The wrong analogy.** The variation systems cite The Man in the High Castle as the model (`docs/canon/mexica.md` "strong core", `inca.md` "High Castle rule", `maya.md` line 401). High Castle depicts an occupied society saturated by the occupier's culture. The right analogues for unconquered modernisers are Meiji-to-present Japan, Thailand, Ethiopia, Iran, Korea: a strong core in script, religion, kinship, statecraft and ceremony, and a porous surface in technology, consumer goods, food, music, sport and everyday dress.
4. **Reference saturation.** The ornament sheet is reference 2 on EVERY render and the people_block is pasted into EVERY 2035 prompt, so ornament lands on every body and every object: a teenager's courier jacket, a dock worker, a noodle bowl. Real 2035 streets are full of plain, mass-made, culture-neutral things (rain shells, rucksacks, earbuds, trainers, plastic crates, steel woks).
5. **Influence is ghettoised.** Foreign things appear only in a labelled foreign cell (one "Chinese-Mexica noodle stall" in nine food cells; one "foreign" variation sheet; guests at the treaty port) and are worn only by foreigners. Locals never use them. The prompt lessons even enforce this: "foreign markers only on foreigners" (lines 157, 170, 177). Exchange is shown as display, not as appropriation.
6. **Foreigners as costumes, or locals as costumes.** Either foreigners are dressed in local trim (the Mexica variation diagnosis point 6 names it; it persists, e.g. `renders/current/maya/atlas_people_captioned.jpg` row 3 col 3 "Columbian and Brazilian visitors" wear Maya ipils and woven headbands), or the hybrid cell is invisible (the Mexica food grid's "Chinese-Mexica noodle stall", row 3 col 3: a Mexica cook in a quilted vest in a heritage kitchen, nothing Cantonese in frame).
7. **NEVER lines written against our world also ban this world's partners.** Bans such as no laptops, no Western office kit, no jeans, no caps, no brimmed hats, no string or brass instruments, were introduced because the renderer leaks OUR world. They now also forbid convergent or partner-sourced goods that the canon's own trade history makes certain. Each world file sorts every ban into (a) keep: our-world post-divergence leakage, brands, text, flags, Greek key, colonial forms; (b) relax: things this universe's partners would have supplied.
8. **No age gradient in borrowing.** Youth sheets (e.g. `renders/current/inca/var_inca_var_youth_captioned.jpg`: nine youths, all with tocapu, none with a single imported item; the "night-club regular" wears a tocapu tunic) show youth as heritage remixers only. Everywhere on Earth youth are the fastest importers.

## 3. What real exchange looks like (the toolkit used in the world files)

- **Appadurai's five scapes** give the channel list: ethnoscapes (migrants, students, tourists, diaspora), technoscapes (licensed machines, devices, rail), financescapes (silver, ginseng, copper, cacao money), mediascapes (streams, games, film), ideoscapes (law, science, religion, sport codes).
- **Glocalisation (Robertson) and indigenisation of modernity (Sahlins):** global forms arrive and are made local; the borrowing itself becomes a marker of identity (Japanese curry, Ethiopian macchiato, Thai suit-and-pha-nung, Korean fried chicken).
- **Creolisation (Hannerz) and hybrid cultures (Garcia Canclini):** port cities and youth produce new mixtures that belong to neither source; they are the most visible signs of a living culture.
- **Empirical regularity of never-colonised modernisers:** they borrow technology, consumer goods, food and sport fast; they keep script, religion, kinship, calendar, statecraft and ceremonial dress; everyday dress converges, ceremony diverges; food hybridises fastest; youth music is the most mixed; architecture follows climate, materials and the state. "Strong core, porous surface."
- **Influence is two-way.** Each world is also an exporter of culture (cacao houses, ulama, quipu-derived design, lacrosse, Maya food, the Great Law as a political model). Its exports show up in its partners' cities and come back home transformed.
- **Closed societies leak.** Even where the canon gives a principled reason for limited mixing (the Haudenosaunee Two Row and treaty-port rule; the Inca redistributive state), real analogues (Tokugawa Dejima, Qing Canton system, socialist-bloc grey markets) show the leakage concentrated in ports, youth and the black market. The worlds should show the leak, not deny it.

## 4. The context ladder (where influence appears, cross-world)

Influence is not a single percentage: it is a gradient by context. Default shares of visible objects and garments in a capital (local / hybrid / frankly foreign). Each world file tunes these.

| Rung | Local | Hybrid | Foreign | Notes |
|---|---|---|---|---|
| Sacred zone, state rite, council | 90 | 10 | 0 | Foreign only as guests and gifts. |
| Ceremony, wedding, festival | 70 | 25 | 5 | Imported foods and instruments enter feasts. |
| Family home, elders | 60 | 30 | 10 | Imported kitchen goods, screens, furniture pieces. |
| Workplace, clinic, lab, port office | 45 | 30 | 25 | Licensed machines, technical clothing, foreign-trained staff. |
| Street, market, transit | 50 | 30 | 20 | The default street frame. |
| Youth, nightlife, sport | 35 | 40 | 25 | Fastest borrowing and creolisation. |
| Port, foreign quarter, tourist zone | 30 | 30 | 40 | Frankly foreign quarters exist, domesticated at the edges. |
| Countryside, highland village | 75 | 20 | 5 | Plain imported tools and fabrics still present. |

Generation: elders 65+ mostly local; 40-60 local core with imported comforts; 20-40 the hybrid generation; teens the most foreign and the most self-consciously revivalist at once (both are youth strategies). Class: elites show influence as connoisseurship (imported tea, foreign-schooled children, licensed cars-equivalents), the working class as cheap imports and second-hand goods. Region: ports and border provinces most mixed, the sacred capital core and the rural heartland least.

## 5. Revised evolution rule (proposed text for docs/03-production-rules.md)

> **Evolution and exchange rule (proposed 1 Nov 2026, replaces the purity test).**
> - Heritage survives as RULES, proportions, materials, ornament grammar, script, calendar, kinship and ceremony applied to 2035 density and technology. Exactly ONE sacred zone per city (unchanged).
> - Every 2035 world is also a trading society. Its everyday life mixes local, hybrid and borrowed things in proportions set by context (the context ladder in each canon file). Borrowed things come ONLY from partners on this world's own map (canon/<world>/world_states.json), through a named channel (trade, migrants, students, tourism, media, treaty, licensing, intermarriage).
> - Most borrowed things are DOMESTICATED: local material, ornament dose, use, name or setting changes them. Some stay frankly foreign: the foreign quarter, the import shop, the guest, the licensed machine.
> - Ornament is not on everything: the ornament sheet governs locally made ornament, not every object. Plain, mass-made, culture-neutral items (rain shells, rucksacks, crates, cookware, earbuds) are normal.
> - **Identity test (replaces "strip the paint"):** (1) a stranger names the world within three seconds from its core: building grammar and skyline, materials, faces and hair, the ornament grammar on SOME items, the calendar or sacred zone; (2) every foreign or hybrid element is traceable to a partner on this world's map and a channel; (3) nothing exists only because of OUR world's post-divergence history (no our brands, no Spanish or English colonial forms, no US look, no text, no flags: the convergence test of docs/14 is unchanged); (4) nothing reads as a 1500s original (unchanged); (5) the world's foreign mix looks like ITS partners, not like the other three worlds or a generic global look.
> - Vessels and vehicles keep the two post-1980 technologies rule; they may be imported or licensed from a partner, in that partner's form, with local livery.

## 6. Prompt mechanics (all worlds)

1. **New `influence_block`** per world, pasted after variation_block in every street, market, home, youth, food, port and work prompt (drafts in each world file, at most 700 characters). It names partner-specific items in their own forms, and how locals domesticate them.
2. **Cast each foreground person with a mix tag:** L (full local), H (local core with one to three borrowed pieces), F (foreign resident or guest in own dress plus optional local piece), N (plain modern basics, dose 0, one local marker). Default street crowd of ten: 3 L, 4 H, 1-2 N, 1 F. Never three adjacent people with the same tag.
3. **Objects quota** for street, market and interior frames: at least two frankly foreign objects (named by partner form and material, never by brand) and at least two hybrids in frame; at least 30% of people and objects at ornament dose 0.
4. **Reference images:** reference 2 (the ornament sheet) is described as "governs locally made ornament only; imported and plain items carry none". For crowd and youth panels use a variation sheet that already contains H and F people as reference 1 (new sheets per world, listed in each world file).
5. **Name the source, not "modern" or "Western".** The renderer's default for "modern clothes" is our world's US/European look. Say "Canton-made padded nylon jacket with frog toggles", "Québec arrow sash", "Pacific Compact rubber-soled deck shoes", never "Western jacket" or "modern streetwear".
6. **NEVER line:** keep the text, brand, logo, flag, Greek key, colonial-form and our-world-skyline bans. Remove blanket bans on categories (laptops, jackets, caps, string instruments) and replace them with form rules (what the partner-made version looks like).
7. **Captions** may name the hybrid ("Canton tea house, Tlatelolco"), so the influence is legible in the Bible.

## 7. The four worlds compared

Canon figures are from each world's factbook, world_states.json and geopolitics; [PROPOSED] figures are in the world files.

| | Mexica (Cemanahuac) | Inca (Tawantinsuyu) | Maya League | Haudenosaunee |
|---|---|---|---|---|
| Openness by canon | Pivot power, two ocean gateways; cosmopolitan | Centralised, moneyless state that filters imports; porous Pacific edge | Most open: league of kingdoms, creole ports | Selective by principle (Two Row, treaty ports), but deep adoption tradition |
| Main partners in THIS universe | China (31% of trade), Tawantinsuyu, Maynila, Maya League, Atlantic Republic (rival), Free Caribbean | China (29%), Pacific Compact (Mexica, Maynila), Mexico (Spanish-speaking successor of New Spain, not the Mexica), Brasil, New Granada, Southern Nations | Mexico 24%, Columbia 22%, China 15%, Atlantic Europe 11%, Caribbean 9%, Brazil 9% | New England 41%, Québec 28%, Wendat 12%, Southern Sea Republic (the Canton-centred China successor) 10% |
| People in the capital | ~1.65 M Chinese-speaking homes (5.5%), Andean 2%, Maya 2.5%, English 1.5%, Tagalog-Malay 1.5% | 3.2 M foreign residents nationally, 1.6 M citizens abroad, 6.4 M visitors a year; Chinese community in Rimaq since c. 1570 | 22% of capital homes speak another language (Spanish 14%, creoles 3%, Cantonese 2%); 2.4 M League-born abroad | 8.6% of Onondaga born outside the six nations; 40,000 adoptions a year; 18,000 ironworkers on the coast at any time; 61% read English |
| What the images show | ~85 of ~90 people wear the fret; foreigners in Mexica trim; hybrid food cell invisible | ~100 of 108 cells pure heritage; foreigners given tocapu; youth sheet 9/9 heritage | Pure Maya plus costumed foreigners; food and leisure 9/9 heritage | Food 9/9 heritage; guests in wampum borders; the only foreign look is our-world unmarked streetwear |
| Signature of exchange (proposed) | "Silver Route city": a Cantonese accent the way our Mexico City has a North American one; Canton tea houses in tezontle | "Foreign insides, Andean skins": licensed Chinese machines inside stone, cloth and bronze; creole Pacific Rimaq | "Creole port league": Mexican and Cuban food and guitars remade in Yucatec, football, sound systems, Cantonese tea in Chuburná | "Closed door, open river": adoption, ironworker returnees, Québec cafés and capots, New England wool, Southern Sea tea for ginseng |
| Street mix L/H/F (capital) | 50 / 32 / 18 | 60 / 27 / 13 | 45-50 / 30 / 20-25 | 55 / 30 / 15 |
| Port or edge | Acapolco 40 / 35 / 25 | Rimaq 40 / 35 / 25 | Kusamil, Chicxulub 35 / 30 / 35 | Tkaronto 40 / 30 / 30 |
| Countryside | chinampa towns 80 / 15 / 5 | ayllu 82 / 15 / 3 | villages, highlands 75 / 20 / 5 | farm towns ~75 / 20 / 5 |
| Ritual and state | 85 / 10 / 5 | 95 / 5 / 0 | 90 / 8 / 2 | 95 / 5 / 0 |
| Bans to relax (examples) | 2-10% cap; "nearly 0% rural"; no tea, porcelain, foreign instruments | total string-and-brass ban; no tomatoes, limes, peppers; "glasses would be foreign"; no frog toggles on the Chinese merchant | no pigs, chickens, cattle despite 11% pasture; no porcelain; madras only on visitors; seed ban vs canon coffee and cardamom | "citizens borrow one detail at most"; no coffee or tea on screen; food without apples, cider, pork, wild rice |
| Bans to keep (examples) | Greek key, brick, glass curtain walls, our brands, text, flags | colonial churches, ponchos, pollera, gold roofs, overhead wires, trout (as ecology law) | rebozo or guayabera on Maya, Roman arches, crosses in Maya rites, slab phones | Toronto skyline, Plains bonnets, flags, towers; the Two Row and money-desk law |

### 7.1 Cross-world corrections found while merging (orchestrator)

1. **China is a partner of all four worlds, so the Chinese layer must differ per world** or the four worlds converge on one look, which docs/14 rule 4 forbids. The four drafts all reach for the same "Canton-made padded jacket". Proposed split:
   - **Mexica:** owns the strongest and most visible Chinese layer: Canton tea houses, porcelain, lacquer, frog-toggle stand collars, the padded jacket, mixed Chinese-Mexica faces.
   - **Inca:** the Chinese layer is mostly invisible INSIDE (licensed machines, chips, rail) plus tea glasses and porcelain bowls. Its visible Pacific dress import is the Maynila sheer pineapple-fibre shirt and black cloth shoes. Drop the padded jacket.
   - **Maya:** Chinese is a small, older Cantonese community in Chuburná (tea house, porcelain). The visible borrowed outerwear is Columbian canvas work coats and Caribbean madras. Drop the padded jacket.
   - **Haudenosaunee:** the "Southern Sea" layer is the ginseng buyers' compound and its tea, silk-lined quilting on buyers only. The citizens' hybrid outerwear is New England boiled wool and the Québec capot. Drop the padded jacket from citizens.
2. **"Mexico" means different things in different universes.** In the Inca and Maya universes, Mexico is the Spanish-speaking successor of New Spain (no Mexica Federation there). In the Mexica universe there is no Mexico. Prompts and captions must use each world's own map (the world files are aligned on this).
3. **Generic modern basics are our world's default, not neutral.** The Maya block lists "jeans, plain jerseys"; the Haudenosaunee review found our-world unmarked streetwear (olive bomber, cargo trousers, grey trainers) is the only foreign thing already leaking in. Allow plain basics (N tag) but specify their partner form and material (Columbian canvas, New England wool, Canton cloth shoes) rather than "jeans" or "streetwear", so the basics differ by world.
4. **Foreigners must never carry the host's ornament.** All four worlds show it (Mexica `var_mex_var_foreign`, 6 of 9; Inca `var_inca_var_visitors`, 5 of 9; Maya `atlas_people` r3c3; Haudenosaunee `var_hau_varx_guests_port`, 9 of 9). The cause is shared: the ornament sheet as reference 2 with no exemption. One sentence fixes it everywhere: "Reference 2 governs only locally made ornament; foreign residents and guests wear their own patterns, plain or from their own country, never these motifs."
5. **Hybrid cells must show both halves.** Every food or market cell labelled as a hybrid must contain a visible foreign object in a foreign form (a wok, porcelain, a bamboo steamer, a coffee pot) as well as the local one. A caption alone is not enough.

## 8. Per-world summaries

- **Mexica** (`reviews/influence_mexica.md`): the canon describes a cosmopolitan Silver Route capital, but the images show a closed heritage society. Recommendation: make the Chinese layer the main foreign accent, with Andean, Maynila and Maya as a second tier and the Atlantic Republic faint (the rival). There are 25 scenes, e.g. a Cantonese tea house in Tlatelolco with a tezontle facade and lacquer screens, tea in porcelain beside chocolate, Canton padded jackets over huipils, and Acapolco Maynila counters. Influence_block: 658 characters.
- **Inca** (`reviews/influence_inca.md`): the most centralised state filters imports through licensing. The signature is "foreign insides, Andean skins", with a creole Pacific edge in Rimaq and a near-closed puna. There are 23 scenes and a new `inca_influence` 3x3 grid. Relax the absolute music, Pacific-produce and eyeglass bans. Keep the colonial-form, poncho, pollera, gold and trout bans. Influence_block: 631 characters (drop the padded vest, see 7.1).
- **Maya** (`reviews/influence_maya.md`): the most open world by canon (22% non-Maya home languages) and among the purest in images. The decision is to let Spanish-Mexican and Cuban culture in through food, music, crops, animals, loanwords and sport, always remade in Yucatec, but not into clothing, buildings or rites. There are 22 scenes, e.g. pork pib with sour orange, guitar trios singing in Yucatec, football on a clay pitch, a courtyard sound system, Cantonese tea in Chuburná, and Cuban-Jamaican dock food. Influence_block: 693 characters (replace "jeans" with partner-form basics, see 7.1).
- **Haudenosaunee** (`reviews/influence_haudenosaunee.md`): the deepest real contact history; its heritage kit is itself a 1650-1900 trade mix that the canon froze around 1900. The indigenous mechanism of exchange is adoption: "door, review, adoption". A foreign object becomes Haudenosaunee when it gets a clan-house beaded edge, a clan plaque or a place on the hearth line. There are 23 scenes, e.g. a Québécois café on a longhouse street, the Onguiaahra ginseng tea counter, ironworker returnees at morning coffee, and enamel coffee pots on the stone hearth. Influence_block: 696 characters.

## 9. Implementation order (proposal)

1. Laurent rules on the open question (section 10).
2. Edit docs/03 (rule text above), docs/08 line 75 and the "foreign markers only on foreigners" lines, docs/14 (add "partner borrowing is not a convergence failure"), decisions log.
3. Per world: add `influence_block` and the context ladder to docs/canon/<world>.md and canon/<world>/spec.json; revise people_block crowd mix; revise NEVER lines (lists in each world file).
4. Render first the images that carry the most weight for the impression of purity, per world: food grid, youth and foreign variation sheets, atlas_people, one street or market scene, one interior; then display and digital grids. Use single-panel replacements where only 2-3 cells need influence.
5. QA: add an "exchange" check to the world-expert adjudication (identity test plus traceability) and to the believability guardian.

## 10. Open questions for Laurent (ask one at a time, in this order)

1. **Cross-world (ask first): adopt the identity test and the context ladder in place of the purity test and the 2-10% cap?** Recommendation: yes, with the per-world street mixes above (Mexica 50/32/18, Inca 60/27/13, Maya ~48/30/22, Haudenosaunee 55/30/15), so the worlds differ in openness as their histories do.
2. **Mexica:** should the Chinese layer be Tenochtitlan's main foreign accent? Recommendation: yes, with no characters, pagodas or dragons, and hybrid forms in the majority.
3. **Inca:** keep the strings-and-brass ban? Recommendation: keep it for state, ritual and ayllu music; show youth breaking it (a string underground in Rimaq's cavern clubs, a small Inca-made string instrument as the 2035 scandal).
4. **Maya:** how far should Spanish-Mexican and Cuban culture enter? Recommendation: yes in food, music, crops and animals, loanwords and sport, remade locally; no in Maya clothing, buildings and rites; whole only in their own quarter, which may include a small courtyard chapel interior never shown on the skyline.
5. **Haudenosaunee:** "closed door, open river"? Recommendation: keep the treaty-port, residence and money-desk law, and let culture flow through adoptees, ironworker returnees, students, imports and dubbed films.

QA side notes from the world reviewers (outside this brief): Inca `everyday` r3c3 (rigid tablet slab), `atlas_leisure` r3c3 (black slab), `atlas_leisure` r2c3 (skirts read as pollera); Inca `var_inca_var_visitors` r2c1 "Amazonian man" rendered as a woman.
