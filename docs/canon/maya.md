# Maya — The Maya League (canon, status 1 Nov 2026)

This file is the single source of truth for this world. Prompts must be built from the blocks below. If you change canon, change it HERE and in canon/maya/spec.json, and log it in docs/02-decisions-log.md.

## Identity

- **Turning point (the ONLY divergence from our history in this universe):** The conquest of the Yucatán fails; the kingdoms never fall.
- **Core idea:** Time and books: the libraries were never burned, so they remember their own collapse.
- **Capital in 2035:** Ichkaansiho' (the Maya name for Mérida), 6 million, a garden city in forest
- **Central tension (the episode's question; must become visible):** A new drought: can remembering a collapse prevent the next one?
- **Other cities:** Ichkaansiho', Kusamil, Chichén, Nojpetén, Q'umarkaj
- **Traveller (from our world):** A Yucatec Maya woman from our Mérida, whose language people there understand
- **Crossing:** The spring equinox, as the serpent shadow descends El Castillo
- **Accent colour in the Bible:** #2E8C86

## 2035 dress code (people_block — paste into EVERY 2035 prompt)

PEOPLE: Women wear the white cotton ipil with a square neckline and embroidered yoke and hem in soft turquoise Maya blue, achiote red, indigo or maize yellow (plumeria, birds, maize, solid stepped triangles), over a plain white underskirt with a woven hem band, wide linen trousers, or as a short top with an indigo wrap skirt or indigo Columbian twill trousers. One woman in five is highland K'iche' in a red-purple brocade huipil, ikat corte skirt and woven belt. Men wear loose white shirts with embroidered bands or plain cotton tees, wide trousers with a woven side stripe, sandals or plain canvas trainers. Office staff add a linen jacket, traders an Atlantic-cut one; workers wear tan Columbian canvas work coats, indigo coveralls, white mesh heat capes or reflective jackets. Elders: long ipil with deep flower hems, coral beads. Children: small embroidered tops or plain jerseys, shorts. Women's hair long, low bun or one braid; men's short; no feathers in daily wear. CROWD MIX (street of ten): 3 in full Maya dress, 3-4 with a Maya core plus one to three partner pieces, 1-2 in plain partner-made basics with only a wristband, 1-2 foreign residents or guests in their own dress, never ipils or Maya bands; never three neighbours alike.

## Occasion dress (occasion_block — only for festive, ceremonial, night-out, formal panels)

OCCASIONS: men in long white tied mantles with painted borders and jade pectorals; green quetzal-feather collars only for office holders and grooms; women in floor-length white ipil gowns with brocade yoke and hem, plumeria in the hair; weddings carry plumeria garlands, never bouquets; calendar days in densely embroidered multicolour ipiles; night out in short black ipil dresses with a square neck, brocade yoke and a hem of solid turquoise stepped triangles, platform sandals, men in black embroidered shirts; councillors in a white mantle with a painted border, jade pectoral and plaited headband. League airline crew: turquoise tailored ipil tunics with white embroidered yoke over wide trousers. Highland guests in ceremonial brocade huipiles and ikat cortes.

## World grammar (world_block — architecture, materials, signage, street furniture)

WORLD: Pale limestone and lime stucco painted soft turquoise Maya blue and achiote red, never cobalt tile; Puuc mosaic friezes of solid stepped triangles, lattice and colonnettes; square pillars or plain round Postclassic columns without capitals; corbel vaults and stepped triangular corbel arches only, never Roman arches. Garden towers of 10 to 25 storeys: broad flat-roofed blocks with walls straight from street to roof, cream or ochre stucco, frieze bands, lattice window screens, recessed hammock floors and a low solar roof screen, in clusters rising from 3-6 storey courtyard streets (city kit, canon/maya/city_kit.md). White raised sacbe viaducts. Northern Yucatán is a flat plain to the horizon. Drought: bare grey dry-season forest, cenotes metres down with wide pale limestone rings, chultun lids, water meters. Each city has exactly one sacred zone of its own form. Heritage lives in rules, proportion and ornament on 2035 density: nothing reads as a 1500s ruin or as generic Western.

## Ornament

Solid stepped triangles, Puuc stepped fret, lattice, colonnettes, woven-mat (pop) motif; Maya blue is a soft TURQUOISE, never cobalt/Delft; achiote red, maize yellow, indigo. NEVER Greek key, lace or colonial roses.

The code-drawn reference sheet is `canon/maya/ornament_ref.png` (hosted copy: see prompts/ornament_ref_urls.json). Attach it to EVERY render as a reference image, together with the everyday wardrobe sheet. Prompt sentence (1 Nov 2026): "Reference image 2 is the ornament sheet: it governs locally made ornament only; imported and plain items carry none, and foreign residents and guests wear their own patterns, never these motifs." Not every person or object carries ornament (Exchange and influence, below).

## Script and signage (added 25 Oct 2026; board built in code)

Board `canon/maya/script_board.png` (3840x2160), inventory and rules `canon/maya/script_spec.json`, single transparent signs `canon/maya/glyphs/` (512 px, ink; recolour by alpha), builder `scripts/script_boards/maya.py`. Renderers never draw writing: renders show blank sign panels and glyphs are composited in code.

- **System:** ts'íib, the Classic/Postclassic logosyllabic script in unbroken use, standardised as a print and screen typeface. About 400 logograms (core words, place names, every calendar sign) plus about 90 CV syllables. Every shape keeps the diagnostic element of a real sign (K'IN quatrefoil, Ik' T, Kimi percent sign, Ajaw face, ka comb, Pop mat, Kawak grapes, emblem-glyph structure); none is a tracing and none is a pseudo-glyph. Only the signs in the inventory exist (9 syllables so far); never invent more in a render or caption.
- **Block grammar:** square block, main sign plus compressed affixes (prefix, superfix, subfix, postfix), read left before right, top before bottom. Doubling dots, phonetic complements (HA'-a) and synharmonic spelling (ts'i-b'i = ts'ib; ka-ka-wa = kakaw).
- **Reading order:** paired columns (A1 B1, A2 B2, then C1 D1) for books, stelae and ledgers; one left-to-right line ("line mode") for screens, signs and captions.
- **Numerals:** dot = 1, bar = 5, shell = 0; base 20 stacked bottom-up with at least half a numeral of space between places; a numeral left of a sign has vertical bars, above or alone horizontal bars.
- **Calendar:** Tzolk'in day signs in a red cartouche on a three-lobe pedestal; Haab' months in an indigo frame; Wayeb' in a red frame (closed days). Dates read Long Count, Tzolk'in, Haab' (GMT 584283). The crossing, 20 March 2035 = 13.1.2.10.4, 3 K'an 17 Kumk'u.
- **Emblems:** city badges are emblem glyphs (K'UH prefix + AJAW superfix + place sign: Ichkaansiho' five hills, Kusamil swallow, Chich'en well mouth, Nojpetén island, Q'umarkaj reeds). League seal = Pop woven mat (multepal). Operator roundels: Sakbih rail BIH (turquoise), Water authority HA' (indigo), League Air IK' (red), Coast guard turtle (ink).
- **Money:** kakaw (cacao-bean mark); pati = 400 kakaw (cotton-mantle mark); amounts are vigesimal stacks after the mark; no Spanish on money.
- **Signs:** pictogram (optional, left), then the glyph line (largest), then the Spanish line below in plain sans, at most 55% of glyph height, never alone, never above. Arrows are stepped triangles, 90-degree turns only. Grounds: turquoise transit/water, indigo utilities, maize warnings, jade League/library, red air and alarms.
- **Library:** shelf mark = the Long Count k'atun of the period a book covers (collapse chronicles: k'atun 10.0, AD 830).
- **Captions:** Bible captions stay English production labels (scripts/caption.py). Romanisation (CAPS logogram, lower-case syllable) is for production only, never on in-world signs. If the board is attached to a render, add: "Reference image 3 is the script board: use it only for sign-panel shapes, colours and placement; draw every sign blank, no glyphs, letters or numbers."

## Canon changes made by the expert panels (binding)

- Maya blue is a soft turquoise azure (about #4FA9BC); cobalt, royal and Delft blue are banned everywhere; achiote red, indigo and maize yellow share the palette.
- Ornament: every fret is a row of solid stepped triangles; Greek-key meanders banned; ornament_ref.png is attached to every render.
- Columns: plain round Postclassic columns are allowed; classical capitals and Roman arches are banned; corbel and stepped corbel arches only.
- Drought everywhere in 2035: cenotes metres down with wide pale rings, bare grey dry-season forest; 2027 may show high water as pre-drought.
- Northern Yucatán horizon is flat; hills only at Puuc, Petén lake shore and the K'iche' highlands.
- Each city has its own sacred zone: Ichkaansiho' a broad platform with colonnaded hall and small summit temple; Kusamil the Ix Chel shrines; Chichén the Castillo and Caracol; Nojpetén dense island temples; Q'umarkaj the steep narrow Tohil temple. No Castillo clones.
- Feathers only for office holders, grooms and ritual, in green quetzal tones with jade; never as street or night wear.
- Wedding: plumeria garland, no bouquet. Councillor: white mantle with painted border, jade pectoral, plaited headband (no striped mantle, no feather headdress).
- Night out: black ipil dress with square neck and brocade yoke, not a generic mini dress.
- Shoulder cloth is a knotted backstrap-woven cloth, never a draped rebozo stole.
- Underskirts plain with a woven hem band; lace, crochet and eyelet banned; roses and carnations banned.
- Class and youth: office staff in linen jackets, teenagers mixing ipil tops with indigo Columbian twill (named partner form since 1 Nov 2026), jade and fine brocade as wealth markers.
- Food: Melipona are stingless, so keepers work bare-handed; no banana leaves on the pib or tamal (plantains only on Caribbean stalls, 1 Nov 2026); chaya or avocado leaves for the pib; cacao in gourds or red-slip cups, never Talavera.
- Vehicles: liveries in turquoise and red stepped triangles, varied by operator; electric drive visible; the 1502-type trading canoe is galley-length with about 25 paddlers and a palm awning.
- Text: no Spanish or glyph signage in renders; scripts and signs are made in code; pseudo-glyph strings on friezes are banned.
- Script: the only approved writing is the code-built ts'íib board (canon/maya/script_board.png, script_spec.json, glyphs/); bar-and-dot numerals, Spanish only as a smaller second line, never alone.
- Superseded anchor retired from the Bible.
- Memory system (25 Oct, library and AI panel): the paired leaf (ledger rule): every AI output is a cream leaf (remembered k'atun) beside a turquoise leaf (today's measured ledger), and prophecy is spoken only by a human day-keeper; the AI has no body, face or hologram; devices are matte cream e-paper leaves hinged in jade-green casings; codex pages are blank cream gesso with thin red frames in jaguar-spotted wooden covers; data halls ring a cenote and cool on saline water below the halocline, never the fresh lens. Full rules in "Memory system: library, codices and AI" below; reasoning in canon/maya/ai_tension.md.
- Religion, calendar and governance (25 Oct, religion and governance panel): calendar religion without Christian residue (no crosses, candles or saints); no sacrifice, blood or skulls; no-sink rule at cenotes (offerings at the rim only); Wayeb' 23-27 March 2035 is a five-day civic closure; tun-ending stelae are bound in white cloth (k'altun), plain in renders; the dead are cremated and kept in an urn niche under the home altar; every level of power sits on a woven mat; League water court, Aquifer Commission, tun-renewed water accord on a screenfold, kakaw treasury reserve; Chichén holds the K'atun 13 Ajaw seat (provisional). Full rules in "Religion, calendar and governance" below; reasoning in canon/maya/religion_governance.md.
- Economy, money, work and interiors (25 Oct, economy and interiors panel): kakaw and pati plus pik = 8,000 kakaw; wristband payment on a blank stone reader, no notes or coins, real cacao beans as small change under 20 kakaw; two-purse rule (kakaw and a non-saleable ha' water ration of 50 l a day); draw rights traded only by open cry with bar-and-dot hand signals; heat hours (no outdoor work 11:00-16:00, dawn and evening shifts, night building); drought cooperatives; Kusamil free port; interiors in limestone, chukum floors, corbel rooms and Mayapán pillar halls, hammocks, mats and k'anche' stools, never Western furniture. Full rules in "Economy, work and interiors" below; reasoning in canon/maya/economy_interiors.md.
- City atlas, chapters 1-4 (25 Oct, atlas panel): 12 census districts with fixed figures (6 million on a 1,000 km² footprint, 6,000/km²; 640 km² built land; capital district 2,600 km²); T'Hó is the old core with the one sacred zone and the civic district; Itzimná interchange is the main hub; all rail is elevated on sacbe viaducts, no tunnels (aquifer 8 m down); the capital reaches the sea at Chicxulub (pier, desalination, wastewater works, salt); heat-hours rush 10:15-11:00 as a third daily peak; mains pressure rota in the outer districts (pre-dawn water queues); League time UTC-6; foreign dress markers (guayabera, rebozo) only on foreigners, madras also domesticated at the coast (1 Nov 2026); demography, languages, mode shares, climate of the year 11 Eb' and the lens figures as on the fact board [INVENTED]. Full rules in "City atlas" below; data in canon/maya/atlas_factboard.md; prose in canon/maya/atlas_ch1-4.md.
- City atlas, chapters 5-7 (25 Oct, atlas panel): wireless trains on every viaduct (power from a flush contact rail inside the parapet or from batteries; no masts, wires or pantographs; ruling 26 Oct 2026), no tunnels or cable cars anywhere in the lowlands; the viaducts stop at the K'iche' highlands, which electric coaches serve; Pole-Kusamil solar hydrofoil (about 20 km); a yearly festival-canoe crossing to Kusamil; seasons fixed on the 2035 calendar (norte, equinox, Wayeb', April burn, May heat peak, failed June rains, first soaking rain 1 July, a September storm in Ch'en, doubled-stalk harvest) with the forest dry all year except first shoots after 1 July; visitors only from this world's map (Mexico, Columbia, Brazil, the Caribbean, a few Chinese) plus K'iche' and Kusamil travellers; guides carry a short staff with a plain woven-mat square; no swimming in any cenote; Chichén arrival hall on the viaduct [INVENTED]. Full rules in "City atlas, chapters 5-7" below; prose in canon/maya/atlas_ch5-7.md.
- City atlas, chapters 8-11, remaining roadmap grids (25 Oct, leftovers panel): health workers in white with a narrow leaf-green herb-sprig band and a herb-sprig clinic mark, never a cross or plus sign; heat posts with electric ambulance tricycles; Mayapán pillar-hall wards; h-men consultations with the phone folded shut and clinic referral; hammock births with Yucatec midwives; cenote water-safety labs; epidemic memorial walls (one jade-green disc per lost town, for the 1510s 'easy death' and later epidemics) with vaccination days; apprentices make fig-bark gesso paper; Maní seed house (x-mejen nal for late sowing); the 'seed line' (imported maize eaten, never sown; probes at Kusamil); the Holkan defence force under an elected three-year nakom, mostly hurricane relief and fire, sand quilted vests with a red stepped-triangle band, no weapons shown; border officers jade, water and court guards indigo, civil protection maize yellow, coast guard white and black; Grijalva border post; school hurricane shelters with hammocks; league ballgame (pitz) at floodlit evening courts; fans lift knotted woven cloths, never flags; marimba via the Caribbean trade; balché courtyard bars; bul (maize-kernel race game) instead of the cross-shaped patolli; late-May Kusamil canoe festival [INVENTED unless ATTESTED in the prose]. Full rules in "City atlas, chapters 8-11" below; prose in canon/maya/leftovers.md.
- Exchange and influence (1 Nov 2026, Maya keeper under Laurent's evolution-and-exchange rule): context ladder (state 90/8/2, street 47/30/23, youth 35/40/25, creole ports 35/30/35, village 75/20/5, highlands 80/17/3), mix tags L/H/F/N, partner forms per partner (Columbian canvas coats and twill, Caribbean madras, a small older Cantonese community in Chuburná and Kusamil, Mexican food, guitars and words but never Mexican dress on Maya), people_block and variation_block revised, influence_block added, bans kept and relaxed as listed in "Exchange and influence" below; rulings in reviews/influence_rulings_maya.md.
- Divergence wording (31 Oct 2026, A+ grading panel, historian): the Xiu and Pech came to terms with Montejo in 1542 as in our history (ATTESTED) and break with him in 1546 to join the eastern revolt [INVENTED]; the single divergence is that 1546 change of side, so nothing before 1546 differs from our world. Plate: scripts/script_boards/divergence_maya.py; timeline: docs/canon/maya-timeline.md.
- Family and the life course (1 Nov 2026, Maya keeper; coverage audit's largest gap): double descent (ch'ib'al patrilineage plus the naal), names built prefix + personal name + Na + mother's line + father's line with a tzolk'in calendar name, kin floors and the service tun, the hetzmek with nine objects, scribe schools 6-14, the caputzihil at about twelve with rainwater, the go-between and the one-mat wedding, divorce and mixed marriages, the elder share, cremation within the day with mourning of one winal and one tzolk'in, no voice for the dead, Hanal Pixán on 0-2 Keh (3-5 Nov 2035); family_block added. Full rules in "Family and the life course" below; rulings in reviews/family_rulings_maya.md.

## Memory system: library, codices and AI (library and AI panel, 25 Oct 2026)

Reasoning and panel list: `canon/maya/ai_tension.md`. Job: `work/r41/jobs.json` (`may_ai_grid`), captions `work/r41/caption.json`.

- **The tension:** nothing burned (no Landa auto-da-fé at Maní in 1562), so the League's AI reads 1,200 years of chronicles beside the live water ledger. We are in K'atun 13 Ajaw (Sep 2032 to May 2052); its namesake ended at 9.17.0.0.0 (AD 771) and opened the drought k'atuns of the collapse (771 to 889). Prophecy (the k'atun returns, so it is fate) against forecast (the ledger, so act).
- **Paired leaf (ledger rule, League law; Yucatec name left to a consultant):** the AI may pair today with a remembered k'atun only beside today's measurement. Every AI output is a cream leaf (memory) beside a turquoise leaf (aquifer, rain, ration). Prophecy is spoken only by a human day-keeper (aj k'iin / chilam).
- **No body, no face:** never a robot, avatar, on-screen face, hologram or floating glass pane (the arch 2035 Library panel's hologram panes and Western bound book are not to be propagated).
- **Devices:** matte cream e-paper leaves hinged in jade-green or cream casings; phones fold in three, tablets in five, wall screens are tall hinged leaves; wearables are jade-green ear-spool earpieces and a woven wristband. Colours: cream and turquoise for the AI pair, maize warning, red alarm, jade library and League. In renders every leaf is plain; glyph UI is composited from `canon/maya/glyphs/`. Furniture is stone benches, woven seats and mats at long limestone tables, never rectangular monitors, clamshell laptops, keyboards or swivel chairs (see Digital life for the native forms).
- **Codices in renders:** screenfolds of blank cream gesso leaves ruled with thin red frame lines, jaguar-spotted painted wooden covers (no pelts); no painted figures or glyphs on pages.
- **Library:** Maní (Xiu seat, about 100 km south of the capital) holds the central library, a secular League institution (jade ground, Pop seal), with a stepped corbel-vaulted hall. Originals are Postclassic at the oldest; the 9th-century chronicles survive as hand copies remade at every k'atun ending (the scribe school), and the AI scan is a third copy, never the only one.
- **Data halls:** low limestone halls with solar roofs and lattice crests around a deep cenote at the city edge; a closed loop on saline water drawn from below the halocline, never the fresh lens; waste heat drives membrane-distillation desalination; open to water-court auditors. Never a glass box, pyramid or tower. Airborne-EM drones (cream, turquoise bands, towed ring sensor) map the fresh/saline boundary.
- **Home codex:** every household keeps a family chronicle screenfold on the home altar (births, harvests, rains, deaths); altar fixed 25 Oct, see "Religion, calendar and governance".
- **Who argues:** for the rule, hydrologists, the water authority, the young and many day-keepers; against it, the fatalist "k'atun party"; Kusamil and Chichén resist the capital's ration; farmers distrust city data halls in a drought.

## Religion, calendar and governance (religion and governance panel, 25 Oct 2026)

Reasoning, panel list and status of every item (ATTESTED / EVOLVED / INVENTED): `canon/maya/religion_governance.md`.
Jobs: `work/r49/jobs.json` (`may_rel_grid`, `may_gov_grid`), captions `work/r49/caption.json`. Not rendered.

**Calendar (checked on GMT 584283):** crossing 20 Mar 2035 = 13.1.2.10.4, 3 K'an 17 Kumk'u. Wayeb' = 23 to 27 Mar 2035;
0 Pop = 28 Mar 2035 (11 Eb'). Tun ending 13.1.3.0.0, 3 Ajaw 8 Mol = 23 Aug 2035. Last k'atun ending 13.1.0.0.0, 2 Ajaw
3 Ch'en = 7 Sep 2032; half k'atun 13.1.10.0.0 = 17 Jul 2042; 13.2.0.0.0, 13 Ajaw = 25 May 2052. The traveller arrives three
days before the Wayeb'. (Classic 0-based haab', as on the script board; Landa's Yucatec year bearers K'an, Muluk, Ix, Kawak on the same GMT 584283 day count would move the year start to 13 Ix, 30 Mar, and the Wayeb' two days later, to 25-29 Mar; simulated review 25 Oct.)

**Religion (binding):**
- No sacrifice, blood, skulls or decapitation imagery; no Christian residue (crosses, candles, saints, All Saints dating).
  Offerings are copal, maize, gourds of saka', breads, plumeria, cloth and jade. Light on altars is copal smoke, never candles.
- Equinox at Chichén: the Castillo is living, stuccoed and painted (turquoise and red bands), never a grey ruin; the
  serpent of seven light triangles on the north balustrade. As a rite it is INVENTED (in our world it is a modern gathering).
- Chichén's single sacred zone = Castillo, Caracol and the Sacred Cenote on its sacbe (one zone).
- Naming (simulated review, 25 Oct): "Castillo" and "Caracol" are our world's Spanish names and stay production labels only;
  in-world speech says the K'uk'ulkan pyramid and the observatory (Yucatec names left to a consultant).
- No-sink rule (INVENTED): nothing goes into cenote water; offerings stay on the rim; cenote water is dark and far down.
- Ch'a Chaak (attested): the h-men at a pole altar table, saka' and maize breads, four boys at the altar legs croaking like frogs.
- Day-keepers (attested): K'iche' ajq'ij with tz'ite' seeds and crystals; Yucatec h-men with the sastun. The machine may
  compute a day; only a human reads it (ledger rule). INVENTED etiquette: the device is folded shut during a reading.
- Wayeb' (INVENTED civic form): five-day closure; offices, courts, schools and markets shut, no contracts, weddings or
  treaties; water, health and transit run; shop shutters plain red; the year's lowest water draw.
- Tun endings: the stela is bound in white cloth with red cord (k'altun, attested). Stelae are plain in renders.
- Ix Chel pilgrimage to Kusamil (attested root): women pilgrims by solar hydrofoil, each offering a cloth she wove (INVENTED).
- Rain match (INVENTED): ritual ballgame when the rains fail, at the capital's court inside its sacred zone; black hip
  yokes, dark solid rubber ball, two stone rings.
- Home altar (fixes the provisional altar): a low limestone ledge on the east wall; copal censer, gourds, maize ears in
  red, white, yellow and black; the family codex; the urn niche beneath. Funerals (INVENTED form): cremation, a lidded
  red-slip urn with a jade bead set in the niche (Landa's jade bead is attested); the death is entered in the family
  codex; mourners in white. Do not propagate the candle on the r45 panel 8 altar.

**Governance (binding; INVENTED 2035 institutions on attested Postclassic roots):**
- Origin (working assumption): the 1540s Montejo campaign stalls, the 1546 revolt holds, and the defensive alliance
  rebuilds the Mayapán multepal as the League. Seal: Pop mat. Every level of power sits on a woven mat.
- League council: open colonnaded hall round a sunken square; each member kingdom sends its halach winik and elected
  councillors; the speaker (holpop, "head of the mat") on a raised mat seat; consensus with a two-thirds fallback.
- K'atun seat (provisional): the speaker comes from the k'atun's seat city for 20 years; Chichén holds the seat for
  K'atun 13 Ajaw (INVENTED; epigrapher to check the Chumayel and Tizimin wheels).
- Halach winik (provincial governor): elected by the towns, then seated on a mat and bound with a white headband in
  public (chum, k'al hu'n, attested); women eligible; the quetzal collar is allowed (office holder).
- Batab (town head) in the popolna; town votes are a bean count into two covered gourds, turquoise and red, and the
  physical count is the legal one (INVENTED).
- Water court (INVENTED): three judges in white mantles with indigo borders on a raised stone bench; no claim without
  the paired leaf; remedies are restitution in kakaw fines and draw cuts; never robes, gavels or wigs.
- Aquifer Commission (INVENTED): reads the lens each tun, enforces each city's draw, seals over-drawing valves with a
  jade-green cord seal.
- Water accord (INVENTED; precedent the 1557 Maní land treaty): renewed every tun in a drought, a screenfold with one leaf
  per member city, each pressed with a jade seal in a red square; three copies (Maní, the city, the AI scan); never in the Wayeb'.
- Allocation (INVENTED): draw by population minus the "Chaak share" reserve for forest and milpa; coastal cities
  desalinate first; draw rights tradable against desalination capacity. Conflicts: the capital vs Chichén's hotel wells,
  Kusamil vs the mainland desalination levy, farmers for the Chaak share, the k'atun party against rationing.
- Treasury (INVENTED): the "bean house" keeps a rolling physical reserve of cacao and white cotton cloth behind the
  kakaw and pati; Chontalpa growers pay part of the levy in beans; the auditor's cut test; a drought cuts the money too.
- Diplomacy: envoys of Mexico (successor of New Spain) and China; no flags, foreign dress shows who is foreign; gifts
  of cloth; letters in jaguar-wood cases. Border posts belong to the Foreigners and Defence grids.
- Protest (INVENTED form): rows of empty clay water jars on the water court steps and a silent sit-in; never banners or
  placards. Court guards are unarmed, in white shirts with indigo bands.
- Q'umarkaj (ruled 25 Oct): taken by Alvarado in 1524, before the divergence; lore: Alvarado dies in 1541 (attested) and the
  highland revolts succeed in the 1550s with the League behind them; Q'umarkaj is rebuilt and, with Iximche', joins as a member kingdom [INVENTED]. Full history: docs/canon/maya-timeline.md.
- Long Count (ruled 25 Oct): lapsed in Postclassic Yucatan (attested); its 2035 use is a League revival [INVENTED].

## Economy, work and interiors (economy and interiors panel, 25 Oct 2026)

Reasoning, panel list and status of every item (ATTESTED / EVOLVED / INVENTED): `canon/maya/economy_interiors.md`.
Jobs: `work/r62/jobs.json` (`may_eco_grid`, `may_int_grid`), captions `work/r62/caption.json`. Not rendered.

**Money (binding):**
- Units: kakaw; pati = 400 kakaw; pik = 8,000 kakaw (20 pati; number word attested, money use INVENTED). Working price
  anchors (INVENTED, 1 pati about US$10): tamal 40 kakaw, street meal half a pati, flat rent about 30 pati a month,
  median wage about 120 pati a month.
- Payment (INVENTED): tap of the woven wristband or folded phone on a small round stone reader with a blank glowing face;
  no banknotes, coins or card terminals. Bean change (EVOLVED): real cacao beans are legal tender under 20 kakaw at
  markets, withdrawn and replaced yearly by the bean house; vendors squeeze a bean to test it.
- Two-purse rule (INVENTED): every wristband holds kakaw and ha' (the water ration in litres, indigo ground). The
  household ration (50 l per person per day in 2035) is free and cannot be sold; it may be shared in a household or a
  drought cooperative or returned to the Chaak share; use above it is billed in kakaw on a steep tiered tariff.
- Draw-rights exchange (INVENTED): only cities, hotels, mills and desalination operators trade water, against
  desalination capacity, in a pillar hall round a sunken square in the capital's civic district. Open-cry rule: every
  water trade is called aloud, never machine-matched; hand signals are bar-and-dot (flat hand five, finger one). The AI
  posts the paired leaf and never trades.
- Treasury: bean house as in Governance; weavers' cooperatives sell plain white pati cloth to the reserve; a drought cuts
  the bean levy. Gas royalties from Campeche Sound pay for desalination (INVENTED; not rendered, reads generic).

**Work (binding, INVENTED on attested roots):**
- Heat hours: when the maize heat leaf shows (heat index above about 40 °C), no outdoor work 11:00 to 16:00; dawn shift
  05:00-11:00, evening shift 17:00-22:00; building sites and ports work nights; markets at dawn and dusk; schools
  06:30-12:00; every workplace has a hammock room; evaporative coolers banned in the drought.
- Drought cooperatives: families whose milpa failed pool water ration and seed and take paid shifts in henequen, salt,
  ramón and building, paid from the League drought fund (desalination levy and gas royalties).
- Industries in sight: north-coast salt (Emal, Las Coloradas, Celestún; a drought winner), henequen as a smallholder
  fibre industry (no haciendas; cordage, hammocks, cord seals, composite hulls), Chontalpa cacao, cotton weaving
  cooperatives, Kusamil free port with wing-sail cargo ships (maize imported in the drought, partly from Columbia),
  tourism with visitor ha' wristbands at Chichén.
- Workers: white mesh heat capes or reflective jackets, bare heads or cloth headbands (head protection design open).
  No shrines in offices, shops or ports (Ek Chuah is honoured at the home altar or in the sacred zone).

**Interiors (binding):** pale limestone and lime stucco, turquoise or red dado bands, polished cream chukum floors;
stepped corbel vaults for rooms and narrow halls (about 3-4 m span), Mayapán flat beam roofs on banded square pillars for
wide halls (precast in 2035); Puuc lattice screens and clerestories; hammock hooks in every room (the hammock came by the
Caribbean trade through Kusamil, EVOLVED); woven mats, k'anche' stools, woven-seat and stone benches, long stone tables,
wall niches, lidded baskets; a water meter by every door, a lidded cistern with hand pump and grey-water jars in the
kitchen; cream leaves for devices; the home altar on the east wall; the only temple interior is the colonnaded hall of the
city's one sacred zone; drought: bare dry potted shrubs only. Never sofas, armchairs, swivel chairs, monitors, laptops,
TVs, bound books, candles, crosses, houseplants, pools or running taps. Exchange (1 Nov 2026): plain imported pieces in partner form are allowed (Canton porcelain and lacquer in trading houses, a Cuban rocking chair, a Canton wok beside the comal, Amsterdam ward beds and steel drip stands in clinics, Dutch tiles in Kusamil merchant kitchens, oilcloth tables in Mexican homes).


## City atlas, chapters 1-4 (atlas panel, 25 Oct 2026)

Prose (encyclopedia entries): `canon/maya/atlas_ch1-4.md`. Fact board data: `canon/maya/atlas_factboard.md` (code-drawn,
never rendered; generator `work/r87/build_factboard.py`). Jobs: `work/r87/jobs.json` (`may_atl_above`, `may_atl_districts`,
`may_atl_people`, `may_atl_daynight`), captions `work/r87/caption.json`, generator `work/r87/build_jobs.py`. Not rendered.
Tags: [A] attested, **[INVENTED]**.

- **Districts [names A (real Mérida-area toponyms), figures INVENTED]:** 1 T'Hó 0.30 M (old core, sacred zone, civic district:
  League hall, water court, draw-rights exchange); 2 K'iwik 0.24 M (markets); 3 Chuburná 0.42 M (business, the tallest towers);
  4 Itzimná 0.60 M (main interchange); 5 Cholul 0.45 M (university); 6 Temozón 0.30 M (high income, 10-14 storey garden courts);
  7 Caucel 0.90 M (middle income round cenote parks); 8 Kanasín 1.05 M (low income, densest); 9 Umán 0.62 M (industry);
  10 Tecoh 0.38 M (dry edge, data halls); 11 Komchén-Dzibilchaltún 0.40 M (north corridor); 12 Chicxulub 0.34 M (harbour,
  desalination, wastewater works, salt). Totals 6,000,000 on 1,000 km² (6,000/km²); built land 640 km²; about 6,400 garden
  towers in about 820 clusters; capital district 2,600 km².
- **Urban rules [INVENTED]:** the garden-city rule (36 % of the footprint stays forest or cenote park; every cluster faces one);
  wealth = courts, shade and private cisterns, never height; no informal settlements (drought cooperatives house rural
  migrants); the sacred platform (summit temple roof about 30 m) is not overtopped within 500 m; nothing in the city is a
  second temple.
- **Transport [INVENTED; reason A]:** sacbe metro of 7 elevated lines (about 240 km) plus regional trains on the same viaducts;
  no tunnels anywhere, because the aquifer is 8 m below the street; Itzimná interchange is a long low limestone hall where three
  viaducts pass through; no cable cars in this flat city; trip shares walk 25 %, metro 30 %, bus 14 %, cycle 14 %, tricycle 9 %,
  regional 4 %, other 4 %, private car none; three daily peaks (dawn 05:00-06:30, heat-hours rush 10:15-11:00, second morning
  16:00-17:30).
- **Day [INVENTED]:** League time UTC-6; on 16 May 2035 (13.1.2.13.1, 8 Imix 9 Sip) sunrise 5:20, sunset 18:28; the outer
  districts get mains pressure only before dawn and in the evening (drought rota), hence the pre-dawn queues at metered tap
  walls; first soaking rain of 2035 on 1 Jul (2 Manik' 15 Sek), five weeks late.
- **People [INVENTED on A roots]:** home languages Yucatec 50 %, Spanish 14 %, K'iche' 13 %, other Mayan 15 %, Caribbean
  creoles 3 %, Cantonese 2 %, others 3 %; median age 33. Highland K'iche' men (elders) may wear the short black wool jacket with red
  embroidery and a red head cloth [A, Chichicastenango area]. Kusamil islanders: indigo borders and red shell beads. Foreign
  markers: guayabera and striped rebozo ONLY on Mexicans; madras head tie on Caribbeans and, since 1 Nov 2026, as a domesticated madras yoke or head tie on coastal Maya; Maya characters never
  wear a rebozo or guayabera (canon shoulder-cloth rule stands). Visitors this year: Columbian grain traders (maize imports via Kusamil)
  and Brazilian holidaymakers; vary partner nations, never default to Chinese.
- **Climate and water [INVENTED on A normals and physics]:** the year 11 Eb' brings 507 mm of rain against a 953 mm normal
  (53 %, matching the Terminal Classic drought reconstructions); hottest day 44 °C on 23 May 2035; heat leaf on 118 days. Water
  table at T'Hó 140 cm above sea level on average, 80 cm at the 2035 low (the pale ring in every cenote); lens about 56 m deep
  on average, about 32 m at the low (Ghyben-Herzberg 40:1). City draw cap 780,000 m³ a day, 58 % from the lens, 42 %
  desalinated at Chicxulub.
- **For advisers:** district signs (only the Ichkaansiho' emblem exists), the new unit signs (WINIK, WITZ, speech scroll,
  footprints, bicycle/bus/tricycle pictograms), the K'iche' men's dress, the Kusamil islander style, and the lens figures.


## City atlas, chapters 5-7 (atlas panel, 25 Oct 2026)

Prose (encyclopedia entries): `canon/maya/atlas_ch5-7.md`. Jobs: `work/r95/jobs.json` (`may_atl_transport`, `may_atl_seasons`,
`may_atl_tourists`), captions `work/r95/caption.json`, generator `work/r95/build_jobs.py`. Not rendered. Tags: [A] attested, **[INVENTED]**.

- **Transport [INVENTED; reasons A]:** every viaduct is one continuous deck with two steel rails always visible and a flush contact rail inside the parapet; no masts, wires or pantographs (wireless ruling 26 Oct 2026); no tunnels or cable cars in the lowlands; carriages have woven-seat side benches and
  henequen hand loops; the Itzimná concourse is open at both ends; about 2,400 tanker runs a day in pre-dawn convoys; the viaducts stop
  at the K'iche' highlands (gradients), which electric coaches serve up to Q'umarkaj (about 2,000 m); Pole-Kusamil solar hydrofoil
  (about 20 km; Pole as the Cozumel port is A); coastal wing-sail coasters (two rigid sails, solar deck, electric auxiliary) carry
  henequen cordage and salt; the festival canoe (white carbon hull, electric pods, plumeria-garlanded solar canopy, crew standing in
  white mantles, quetzal collar only on the office holder) makes a yearly League crossing to Kusamil.
- **Seasons, calendar year 2035 [A normals; 2035 values INVENTED, fact board]:** January norte (grey sky, north wind, dust, about
  18 °C at dawn, shoulder cloths and light jackets); equinox 20 Mar (3 K'an 17 Kumk'u); Wayeb' 23-27 Mar on the old-core street
  (red shutters); April burn of the milpa under drought fire crews; May heat peak, white sky, hottest day 44 °C on 23 May; June rains
  fail, seed lies in ash; first soaking rain 1 Jul (2 Manik' 15 Sek), the water rises only centimetres; a tropical storm south of the
  city in Ch'en (84 mm, wettest month); November harvest of doubled stalks [A practice]. Vegetation stays dry olive, grey and straw in
  every 2035 image; first green shoots only after 1 July. Recurring places: one old-core street, one milpa at the Tecoh edge, one
  cenote park.
- **Visitors [INVENTED]:** only people of this world: Mexicans (guayabera, striped rebozo), Columbians (pale suits), Brazilians
  (bright summer clothes), Caribbeans (madras head tie), a few Chinese (plain jackets), K'iche' and Kusamil islanders; foreign markers
  never on Maya characters; guides carry a short staff topped by a small plain woven-mat square, never a flag or umbrella; family
  courtyard guesthouses serve saka' in gourds; visitor wristbands draw a visitor ration; no swimming in any cenote (no-sink rule);
  Kusamil shrines are watched from a low stone rim, only pilgrims go further; Chichén has a long open-sided arrival hall on the
  viaduct outside its sacred zone; the Caracol is a working observatory; Celestún hammock-boats (electric, solar canopy) among the
  flamingos.
- **For advisers:** the Pole-Kusamil route and festival crossing, the guide's staff, the Caracol as observatory, K'iche' men's dress.

## City atlas, chapters 8-11: the remaining roadmap grids (leftovers panel, 25 Oct 2026)

Prose (encyclopedia entries): `canon/maya/leftovers.md`. Jobs: `work/r110/jobs.json` (`may_lea_health`, `may_lea_rural`,
`may_lea_defence`, `may_lea_leisure`), captions `work/r110/caption.json`, generator `work/r110/build_jobs.py`. Not rendered.
Tags: [A] attested, [E] evolved, **[INVENTED]**.

- **Health [INVENTED on A roots]:** health workers wear white ipil or tunic with a narrow leaf-green herb-sprig band at the yoke,
  no white coats; the clinic mark is a herb sprig (to be drawn on the script board), never a cross, plus sign or red cross;
  ambulances are white electric tricycles with amber lamps; heat posts in the colonnades on heat-leaf days (cool cloths, salted
  water in gourds); wards are Mayapán pillar halls with lattice cross-breeze, low cream beds, a relative at each bed; h-men [A]
  read the pulse and prescribe from herb jars, the phone folded shut, and refer heat cases to heat posts; births in a hammock
  with the husband present and the midwife's massage [A, Jordan 1978], Ix Chel the patron [A]; water-authority labs on cenote
  rims close a cenote's pumps on a bad sample; every town has an epidemic memorial wall (one jade-green disc per lost town or
  line; the 1510s mayacimil is [A]) where vaccination days are held with needle-free injectors.
- **Education [INVENTED]:** apprentices make fig-bark paper with grooved stone beaters and lime gesso [A] before they copy;
  Cholul university trains hydrologists with a glass-tank lens model (Ghyben-Herzberg 40:1 [A]); library classrooms read the
  collapse chronicles with children on mats (pages blank in renders).
- **Rural [INVENTED on A roots]:** August milpa stunted after early-July sowing; drought-cooperative agronomists with soil probes;
  solar house gardens watered with grey water, Melipona log hives worked bare-handed [A]; cooperative henequen rope walks at
  dawn; village cenote well teams lower solar-pump intakes; rural airborne-EM survey read on the paired leaf with the village
  head; roof-fed village cistern by the open-sided town hall, dip-rod reading by the batab's deputy; the League seed house at
  Maní beside the library (four-colour maize, x-mejen nal [A] sent out for late sowing); dry forest with gumbo-limbo and ramón
  harvest [A]; dusk village markets under the plaza ceiba [A]. Villages: oval-plan and flat-roofed stucco houses, no thatch.
- **Defence and security [INVENTED on A roots]:** the Holkan [A term] are a small defence force under a nakom elected for three
  years [A office, Landa]; their daily work is hurricane relief and fire; uniform sand quilted cotton vest with one red
  stepped-triangle band, cloth headband, no helmets; no weapons are shown in any render; colour codes: border officers jade,
  water guards and court guards indigo, civil protection maize-yellow jackets, coast guard white with black bands; no
  institution flies a flag. The border with Mexico runs on the Grijalva and the foot of the Chiapas highlands (canon map), main
  crossing a limestone hall on the Grijalva bridge; water guards patrol mains at night checking cord seals; schools are
  hurricane shelters with hammocks; one night watch room for cyber, seismic (highland faults [A]) and aquifer alarms; veterans'
  houses keep the old quilted cotton armour [A]; wing-sail coast-guard cutters on fisheries control (octopus [A]); seed line:
  imported maize is eaten, never sown, and is probed at Kusamil.
- **Sport, music, objects [INVENTED on A roots]:** league ballgame (pitz [A]) between district teams at floodlit evening courts
  (northern court with rings [A]); the rain match stays the rite in the sacred zone; fans raise knotted woven cloths in
  turquoise or red, never flags, scarves or logos; music: conch, tunkul, turtle-shell drum, long wooden trumpets [A, Bonampak]
  with the marimba (probably African in origin [A]; in the League via the Caribbean trade [E]) and electronic leaves; balché
  [A] served in gourds in courtyard bars; bul [A, Mopan and Q'eqchi'] is the board game (patolli's cross-shaped board is not
  rendered); everyday kit: two-purse wristband with a jade bead, phone folded in three, jade ear-spool, red-slip jug and
  gourd, net school bag, cacao beans; the festival canoes land on Kusamil at dusk in late May.
- **For advisers:** herb-sprig sign, midwifery and h-men practice, Holkan and nakom, bul rules, marimba route.

## Canon issues found in earlier canon sheets (do NOT reintroduce)

- Floral cross-stitch with roses and carnations (wedding bouquet, calendar day, elder hem) and the machine-lace petticoat are colonial-era derivations; keep the white ipil silhouette but render motifs as native flowers (plumeria, squash blossom), birds and frets, and the underskirt as an openwork woven hem, not lace.
- Night out: the black dress border is a Greek-key meander; use a Puuc stepped fret instead.
- Airline crew is a Western blue sheath with court shoes; replace with a Maya-blue tailored ipil tunic with white embroidered yoke over wide trousers and flat shoes.
- Wedding: tiered white-lace terno with rose crown and rose bouquet drifts to colonial Mexican bridal; use woven tiers and plumeria.
- Indigo shoulder stole in the street grid reads as a colonial rebozo; describe it as a backstrap-woven shoulder cloth worn knotted or over one shoulder.
- CANON_street water queue has round columns with capitals and both street and arch grids carry legible Spanish and glyph text on signs; do not propagate either.
- CANON_arch35 cenote is full and turquoise with swimmers, which contradicts the 2035 drought year; show low water and exposed limestone rings.
- Everyone in the canon grids is in white; real crowds need the highland K'iche' share and the mixed/global share in the crowd mix.

## Current Visual Bible images (what is approved now)

| Slot | Source | Notes |
|---|---|---|
| City anchor | Krea `7f301093-1012-477b-a536-53ea7e2ed037` | |
| Architecture timeline part 1 | composite `renders/current/maya/arch_t1.jpg` | |
| Architecture timeline part 2 | Krea `7268bfba-5de3-4623-9188-63a67f6e8901` | |
| Architecture 2035 by building type | Krea `b52c46b4-6e6a-45f9-a934-33e92338db7f` | |
| Wardrobe timeline part 1 | Krea `6e7f1aea-1b30-4c40-9027-a0bee8adb800` | |
| Wardrobe timeline part 2 | Krea `4fa217a3-662b-4835-8ab7-704d5dbfd80b` | |
| Wardrobe 2035 everyday (MASTER REFERENCE) | Krea `ba333ec5-801c-4edb-9c3c-b071375a33ca` | |
| Wardrobe 2035 occasions | Krea `ed72053f-7ed1-4558-9172-0a856a0b85e1` | |
| 2035 in context (street grid) | composite `renders/current/maya/context.jpg` | |
| Cities | Krea `97961941-9c16-46b4-ba14-78ae92a42d95` | |
| Vehicles | composite `renders/current/maya/vehicles.jpg` | |
| Food | composite `renders/current/maya/food.jpg` | |

Grid captions are added in code (scripts/caption.py) from the label lists in canon/maya/fixpass.json, bible/caption_spec_*.json and canon/maya/spec.json (labels, labels_canon).

## Grades now (accuracy / evolution)

- **Anchor: A- / A** — Street level, turquoise and red banded pillars, the capital's own sacred zone, low cenote, no text.
- **Architecture: A- / A-** — Drought now consistent (low cenotes, dry forest); the library is a monumental corbel hall; timelines are living painted buildings.
- **Wardrobe: A / A** — Turquoise Maya blue replaces cobalt; no lace, roses or Greek key; K'iche' highland looks throughout.
- **Cities: A- / A-** — Flat horizon, low cenote, Nojpetén corbel arches only.
- **Maps: A- / A** — North America colonised as Columbia and Upper Canada, with Québec; regional League map restyled.
- **Vehicles: A- / A** — Stepped-triangle liveries, hydrofoil on foils, festival canoe pods under the waterline.
- **Food: A- / A** — Earth-pit pib, horizontal log hives, cacao in painted gourds, no bananas.

## Open fixes and nits

- Nits: heat capes still slightly crochet-like; dark solid rubber ball in the everyday sheet.

## Still to make (expert panel, prioritised)

- **[must] The library and the codices (core of the world)** — The world's premise is 'the libraries were never burned', yet only one context panel shows a codex; the viewer must see the memory system that the drought story depends on *Make:* 3x3 grid: Maní central library hall, screenfold conservation lab, Chilam Balam k'atun prophecy reading, scribe school, AI codex-reading terminal, home altar codex, collapse chronicle archive, public calendar wall, night reading room — JOB WRITTEN 25 Oct (combined with the other memory-system must-have): work/r41/jobs.json (may_ai_grid), not rendered
- **[must] Script and signage system** — Glyphs are the visual identity of the world, and renders keep inventing pseudo-text; the art department needs one approved logosyllabic block system for code-added captions, wayfinding and devices *Make:* Script board: glyph block grammar, numerals (bar-and-dot), calendar day signs, wayfinding pictograms, device UI, currency marks, vehicle emblems — built in code, not rendered
- **[must] AI, media and devices** — The tension asks whether remembering a collapse can prevent the next one; nothing shows the AI or data system that does the remembering and forecasting *Make:* 3x3 grid: phones and wearables, k'atun-forecast AI in a council room, water-ledger dashboard, newsroom, data centre cooled by cenote water, schoolroom tablet, street screen, drone survey, family video call — JOB WRITTEN 25 Oct (combined with the other memory-system must-have): work/r41/jobs.json (may_ai_grid), not rendered
- **[must] Religion and the ritual calendar in 2035** — The arrival is on the equinox serpent shadow; viewers need to see how the 260-day tzolk'in, the haab' and the Wayeb' shape the city's week, and what a rain ceremony (ch'a chaak) looks like in a drought *Make:* 3x3 grid: ch'a chaak rain ceremony, equinox crowd at Chichén, Wayeb' closed-shop days, day-keeper (aj k'iin) consultation, home altar, Ix Chel pilgrimage at Kusamil, cenote offering, k'atun-ending stela raising, funeral — JOB WRITTEN 25 Oct: work/r49/jobs.json (may_rel_grid), not rendered
- **[must] Traveller sheet and arrival key frame** — The Maya traveller (a Yucatec woman from our Mérida) has no images; the film's point of view is missing *Make:* Traveller four-view sheet in our-world Mérida dress, plus arrival key frame at the Chichén equinox in the League's 2035
- **[should] Governance and law** — 'League' implies a confederation of provinces with a council; we see one council hall but not how decisions, courts or the drought rationing are enforced *Make:* 3x3 grid: League council (multepal) session, provincial halach winik, water court, batab town hall, election or acclamation, police, border post with Mexico, embassy, protest — JOB WRITTEN 25 Oct: work/r49/jobs.json (may_gov_grid; border post moved to Foreigners/Defence), not rendered
- **[should] Economy, money and work** — Cacao beans and cotton cloth were currency; a 2035 League economy (oil/gas from Tabasco, honey, salt, tourism, desalination, data) needs to be visible *Make:* 3x3 grid: cacao-sign currency and payment, Celestún salt works, desalination plant, Tabasco gas field, honey cooperative, office floor, port container terminal, chicle/henequen heritage factory, tourism desk — JOB WRITTEN 25 Oct: work/r62/jobs.json (may_eco_grid; gas field kept as fact, office moved to Interiors), not rendered
- **[should] Rural life, milpa and drought ecology** — The drought is the story; we see water queues but not the failing milpa, the forest, the aquifer or the farmers *Make:* 3x3 grid: burned milpa with failed maize, solar irrigation, aguada drying out, forest fire, aquifer monitoring well, seed bank, village solar, ramón-nut harvest, dust storm over the plain — JOB WRITTEN 25 Oct: work/r110/jobs.json (may_lea_rural), not rendered
- **[should] Interiors: home, office, temple** — Most shots in a film are interiors; there is one hammock terrace and one home meal *Make:* 3x3 grid: apartment with hammock hooks and altar, kitchen with comal and water meter, bedroom, office, temple interior, clinic, classroom, bar, metro carriage — JOB WRITTEN 25 Oct: work/r62/jobs.json (may_int_grid; adds library reading room, market hall, temple hall; bar and metro moved), not rendered
- **[must] Family and the life course** — the coverage audit's largest gap (naming, kinship, coming of age, marriage, old age, death) *Make:* text section, kinship-and-naming plate (code), 3x3 life-course grid — CANON AND TEXT WRITTEN 1 Nov 2026 ("Family and the life course" below; content/worlds/maya/sections/family.md); plate scripts/script_boards/family_maya.py; JOB WRITTEN: reviews/fixjobs_r147_maya.json (life_course_p1-9), not rendered
- **[could] Health and medicine** — A drought brings heat illness and water-borne disease; the Maya healer (h-men) tradition beside modern medicine is a strong visual *Make:* 2x3 grid: hospital ward, heat-stroke station, h-men consultation, pharmacy, herbal garden, ambulance — JOB WRITTEN 25 Oct (with education): work/r110/jobs.json (may_lea_health), not rendered
- **[should] Foreigners, migrants and diversity** — Every crowd is Maya; a trading power would have Spanish-speaking neighbours, Chinese traders, Caribbean workers and tourists, and the traveller must notice what is foreign *Make:* 3x3 grid: Mexico border crossing, Chinese trading house, Caribbean dockworkers, tourists at Chichén, mixed-family wedding, language classroom, diplomats, migrant workers' canteen, airport arrivals — JOB WRITTEN 31 Oct: reviews/fixjobs_r146_maya.json (foreigners_p1-9), not rendered
- **[could] Sport, music and nightlife** — The ballgame is shown once; music (tunkul drum, conch, turtle shell, modern electronic) and nightlife are absent *Make:* 3x3 grid: professional ballgame stadium, street pick-up ballgame, club night, live band with tunkul and synths, festival dance, cinema, gaming café, swimming at the coast, night market concert — JOB WRITTEN 25 Oct (with everyday objects): work/r110/jobs.json (may_lea_leisure), not rendered
- **[could] Defence and security** — The League's survival was military; a viewer will ask who guards the Mexico border in 2035 *Make:* 2x3 grid: coast guard foil boat, border watchtower, drill hall, heritage cotton armour in a museum, drone patrol, cyber-defence room — JOB WRITTEN 25 Oct: work/r110/jobs.json (may_lea_defence; border post included), not rendered
- **[should] Key story locations: aquifer and data centre** — The climax of a drought story needs places: the cenote network underground and where the forecasting machine lives *Make:* 2x3 grid: underground cenote pumping gallery, cave divers measuring the aquifer, data centre, council crisis room, reservoir at its lowest, rain at last — JOB WRITTEN 31 Oct: reviews/fixjobs_r146_maya.json (story_places_p1-6), not rendered

## Maps

- Global: `bible/maps/maya_map.jpg` (source maps/src, output maps/out/maya_map.png). Regional: `bible/maps/maya_regional.jpg`.
- Map grade: A- / A.

## Where the latest prompts are

- Fix-pass prompts (24 Oct round r14) per slot: `canon/maya/fixpass.json` → jobs[].prompt (exact inputs as sent: prompts/r14_fixpass_jobs.json).
- Re-render prompts written after grading: `canon/maya/grades_r14.json` → prompt_r15.
- Single-panel prompts: `canon/maya/panel_jobs*.json`; swaps and retouches: `canon/maya/swaps.json`, `retouch.json`.
- Earlier rounds (r10–r12) are in spec.json (prompts, prompts_r11, prompts_r12, prompts_canon) — history only, superseded by fixpass.json.

## Scale rule (paste into every city or wide-view prompt; added 25 Oct 2026)
SCALE: Ichkaansiho' holds 6 million. Hundreds of broad flat-roofed 10-25 storey towers stand in clusters every kilometre to the flat horizon, fading into heat haze, each cluster rising out of continuous 3-6 storey courtyard streets and linked by white sacbe viaducts; grey forest only in bands and cenote parks between clusters; metro, tricycle taxis, water convoys and solar roof screens visible at once; people under one fifth of frame height and never in front of the city view; never a handful of towers in empty forest.

## Rail, platforms, power, roads, tower kit, vessels, drought palette (rulings of 25 Oct 2026; power rule superseded 26 Oct: wireless)

Reasoning: `reviews/ruling_maya.json`. Sources: `reviews/transport_qa_maya.json`, `reviews/continuity_maya_2035.json`.

- **Sakbih metro [INVENTED, physics A]:** a white lime-stucco viaduct carries the train ON TOP of a continuous deck (never inside a trough, never flying beside it). Standard-gauge track: two steel rails on a concrete slab, always visible along the full length of every train, with a low solid parapet (about 1 m) either side. Power comes from a flush contact rail inside the parapet (or batteries): no masts, wires or pantographs anywhere in a Maya frame; the parapet carries the stepped-triangle collar band instead. Train body is centred on its deck, banded turquoise and red stepped triangles, 3 to 6 cars.
- **Platforms [INVENTED]:** a stopping train has its doors level with a platform that is about 1.1 m above rail head, a visible 10 cm gap, a yellow tactile strip, and a waist-high turquoise lattice gate line with openings only at the doors. Passengers stand BEHIND the strip, queued, never ahead of the nose, never on the track. The platform edge is cut back so both rails show under the whole train. Stations are open colonnaded halls on the viaduct; viaducts enter the Itzimna hall at both ends.
- **Roads and street [A reason, INVENTED form]:** sacbe roads are raised white causeways beside the viaducts, bus and tanker lanes with a kerb, no rails. NO tram or rail track in any street, plaza or pedestrian way anywhere; no tunnels, cable cars or monorails in the lowlands.
- **Tower kit (SUPERSEDED 31 Oct 2026 by canon/maya/city_kit.md; the old wording 'slender terraced garden tower, setbacks, stacked hammock terraces, lattice crest, colonnaded podium' drew pagodas, wedding cakes and needles):** G1 garden tower = a broad rectangular block 30-45 m by 22-30 m round an open air-court, 10 to 25 storeys, never more than about twice as tall as its long face, walls straight from the street to the roof, cream (most), pale grey, faded ochre or faded achiote stucco, a Puuc stepped-triangle frieze under the roof and thinner bands, lattice-screened windows, one or two double-height hammock floors recessed INTO the block, its own ground floor a colonnade of banded square pillars inside the footprint, a flat roof with a one-storey pierced roof screen carrying solar panels (the roof comb lowered). Towers always rise out of 3-6 storey courtyard streets, never alone in forest; none in T'Hó, K'iwik or Cholul. The ONLY stepped form in the city is the T'Hó summit temple's base. Chuburná alone carries the 25-storey cap; Temozón 10 to 14; heights per district in the kit.
- **2035 vessel rule:** no raw log dugout, bare-chested paddlers or loincloths anywhere in 2035. Heritage lives in the hull form: white composite canoe hull with a carved up-curved prow, electric pods under the waterline, a solar awning of woven pattern, crew in canon dress. Paddles only as a ceremonial pair at the Kusamil festival, beside pods. The trading outrigger carries a solar awning and an electric outboard.
- **Water-carrying logic:** tankers draw from a cenote pump into the tank through a hard pipe; people fill jugs from a metered tap wall. No flow into a cenote (no-sink rule).
- **Drought palette (all 2035 images):** sun-bleached olive, grey, straw, cream limestone; turquoise and achiote only as paint accents. No saturated orange sky (dusk = cool blue overhead, thin pale amber band). Sea is milky pale green-grey, never Caribbean cyan; pine forest only in the K'iche' highlands; potted plants dry or dead; no free pools or lush palms; cenote water is dark, metres down, inside a wide pale limestone ring and rubble apron, irregular, some dry.
- **Aerial rule:** documentary drone photograph at 120 m (35 mm), haze that fades contrast and colour with distance, film grain, laundry, tanks, cables, dust, patched stucco, uneven crowds and bunched mixed vehicles, asymmetric framing; never tilt-shift, never a cloned tower or cloned vehicle row.


## Wardrobe variation system, 25 Oct 2026 (wardrobe panel; binding, status [A] attested root, [E] evolved, [I] invented)

Diagnosis (everyday.jpg, occasions.jpg, atlas_people.jpg, atlas_tourists.jpg): every Maya figure wears the same white square-yoke top in the same turquoise (red and maize only as a second colour), one hem motif, one hip-length cut, short sleeves, the same linen, and one footwear family; only the K'iche' fifth and one black jacket step out. The people_block says "white" or "ipil" eight times and gives variation only to one highland group, so the renderer copies reference 1 (a white sheet) into every crowd. Families, elders, teenagers and workers differ by age only, never by place, class, language, season or calling. Foreigners (atlas_tourists) are already right; the Maya are not.

**The principle (federation, not empire):** the League is a federation of kingdoms with strong city-state and language identity, so its variation is HIGH around a hard core that every region bends and no one drops. SUPERSEDED in part 1 Nov 2026: the High Castle analogy and "absorbed, never adopted whole" are retired; outside influence follows the context ladder in "Exchange and influence" (strong core, porous surface; Thailand, Meiji Japan). Never a generic global look.

**The core (everyone keeps at least ONE; most keep three):** handwoven cotton; a yoke, neckline or hem band from the ornament sheet (solid stepped triangles, lattice, woven mat, plumeria, birds); Maya blue always a soft turquoise; a woven wristband with a jade bead; plain unmarked footwear; never a rebozo, lace, rose, baseball cap, feather (office holders and ritual excepted) or logo. White is the Yucatec lowland ground, NOT the League's ground: [A] other grounds are red, black, indigo, dark purple, natural brown cotton and ecru.

**Axes (rule of thumb: change the garment first, the colour second, the motif last):**
1. **Kingdom and language [A roots, I details].** Ichkaansiho' (capital, mixed Yucatec): short boxy ipil tops, wrap trousers, colour-blocked yokes. Chichen: long ipil with a diagonal row of seven triangles in maize and turquoise at the yoke, palm jipi sun hats, guides carry the woven-mat staff. Kusamil: indigo borders, red shell beads, shell buttons, indigo head cloth, cropped wrap trousers. Nojpeten (Itza, lake): long plain white tunics (men to the shin), jade-green neck band, long hair. Q'umarkaj K'iche': red-purple brocade huipil, ikat corte, woven belt, tzute head cloth; men in a short black wool jacket with red embroidery and red head cloth (canon). Kaqchikel (Solola): striped trousers, a dark wool knee cloth, red sash. Ixil (Nebaj): dense red huipil with birds and stars, a coiled woven ribbon halo. Q'eqchi': dark indigo wrap skirt, ribbon-wound long hair. Mam: red-striped white trousers, blue-and-white striped shirt. Tzotzil (Chamula): long black wool tunic with a red sash. Tzeltal (Tenejapa): red-and-white brocade huipil of diamonds and triangles. Ch'ol: white blouse with a very wide ribbon-and-embroidery yoke over a dark skirt. All reworked on the ornament sheet's motifs; never a copy of any named village's design.
2. **Highland vs lowland, coast vs interior.** Highland (2,000 m, cool nights): wool, closed leather shoes, quilted jackets, layered cloths, dark and red grounds. Lowland interior: thin cotton, white and ecru, long hems, palm hats. Coast: salt-bleached off-white, indigo, shell, cropped trousers, shorter hems for boat and dock work.
3. **Class and office [I].** Wealth = fineness, not Western luxury: gauze-thin handwoven cotton, silk-cotton brocade, three hem rows, jade, private-court tailoring (Temozon). Office: halach winik white headband and jade pectoral; batab white shirt with a red woven band; water-court judges white mantles with indigo borders and court guards white shirts with indigo bands (canon); Aquifer Commission staff stone-grey linen jackets with a jade-green cord seal at the belt; health workers white with a narrow leaf-green herb-sprig band (canon); h-men white with a plain red cord; K'iche' ajq'ij red wool sash, seed pouch, black cotton blouse; scribes ecru tunics with a jade-green band.
4. **Age and fashion cycles [I].** Elders and village women are the most conservative (long ipil, deep flower hem, coral beads). Teenagers mix ipil tops with indigo Columbian twill trousers and bright Brazilian trainers; university students wear oversized white shirts with a single stepped-triangle hem line over indigo cargo trousers. A **tun colour** is set each year by the weavers' cooperatives and appears in yokes and cloths (2035: maize yellow with indigo, the pale harvest); last year's tun colour marks the older generation. Three-year fashions are cut and length (ipil crop, side slits), never new motifs.
5. **Occupation and heat season [I].** Heat-leaf days: sleeveless short ipil tops, wide pale trousers, white arm sleeves, palm jipi (outdoor only), a damp neck cloth, white mesh capes and reflective jackets. Dawn and night shifts: indigo coveralls with reflective strips, headlamp bands. Henequen workers in tan fibre-cotton jerkins; salt workers in salt-bleached off-white sleeved coats and gaiters; farmers in natural brown cotton over-shirts. Norte January: quilted cotton jackets and a knotted backstrap-woven shoulder cloth (never a draped stole). Wayeb': plain, unembroidered undyed cotton for all five days.
6. **Urban vs village.** Tower dwellers wear shorter tops, trousers and wrap skirts, in a mix of grounds; villagers keep the long ipil, the white underskirt with a woven hem band and the full yoke. Women keep regional dress more than men (men adopt trousers and jackets first): about 8 in 10 non-Yucatec women in a capital crowd wear their region's garment, about 4 in 10 of the men.
7. **Religion and day-sign [A/I].** People wear a thin woven band in the colour of the direction of their birth day sign (east red, north white, west black, south yellow) [A direction colours, I custom]; day-keepers and pilgrims (Ix Chel, women with a cloth they wove) are legible by their cord, pouch or cloth. No crosses, candles or saints.
8. **Subcultures [I].** Pitz fans (knotted turquoise or red cloth held up, a black cloth belt); club night (canon black short ipil, platform sandals); "jar-sitters", water-court protesters in plain undyed unembroidered cotton with an empty red-slip jar (never banners); the "k'atun party" fatalists, older, ash-grey tunics with a deep red border, refusing the tun colour; synth-leaf musicians in black cotton with a single hem line.
9. **Foreign influence (SUPERSEDED 1 Nov 2026 by "Exchange and influence": strengths now Mexico 3, Columbia 2, China 2 (Chuburná and Kusamil), Caribbean 3 at the coast, Brazil 2 among youth, Atlantic Europe 1; old text kept for history) [E/I].** Partners vary by contact point and strength (0 none to 3 strong): Mexico 2 at the Grijalva border and Campeche (indigo twill, leather belts, wide-brim palm hats; guayabera ONLY on Mexican visitors); Caribbean 2 at Kusamil (cropped wrap trousers, a plain indigo head tie; madras ONLY on Caribbean visitors); Brazil 1 among youth and the coast (solid bright trainers, bright cotton shorts); Chinese 1 in the Kusamil free port (a mandarin collar on a white cotton jacket, silk-cotton hem); Columbia 0 on Maya (pale suits on Columbian traders only). An adopted piece always carries an ornament-sheet band. Never: a Western suit, a trench, a hoodie, a logo.

**Conservatism scale (1 adopts freely to 5 fully traditional):** teenager 1-2, urban man 2, student 2, office staff 3, urban woman 3, Kusamil port worker 3, village man 4, village woman 5, elder 5, day-keeper 5, K'iche' highland woman 5, halach winik 4, foreign visitor 0. Higher conservatism means less outside influence and a longer, fuller garment.

**Frequency caps (every crowd render):** capital crowd of 20: at most 7 (35 %) in the white-and-turquoise Yucatec capital style; 5 (25 %) in a recognisable non-Yucatec Maya regional garment (language shares 13 % K'iche', 15 % other Mayan); 3 (15 %) work or office dress; 3 (15 %) youth mix; 1 visitor; 1 office holder or ritual dress. No two neighbours dressed alike; white appears on no more than half the people; at most one top in a given turquoise per frame; Chichen and Kusamil frames lean on their own signature (60 %).

**variation_block (paste after people_block in every 2035 prompt; also in spec.json):**
VARIATION: one strong Maya core (handwoven cotton, a stepped-triangle, lattice or plumeria band, a woven wristband with a jade bead, never a rebozo) bent by place and calling, never one uniform. Capital Yucatec: short boxy ipil tops, wrap trousers, colour-blocked yokes. Chichen: long ipil with seven maize and turquoise triangles at the yoke, palm jipi hats. Kusamil: indigo borders, red shell beads, indigo head cloth, cropped trousers. Nojpeten: long plain white tunics with a jade-green neck band. Highland K'iche', Kaqchikel, Ixil, Q'eqchi', Mam, Tzotzil, Tzeltal and Ch'ol each in their own wool or brocade garment on red, black, indigo or purple grounds. Offices wear white with indigo, jade-green or red bands; workers wear henequen tan, natural brown cotton, indigo coveralls or heat capes. Elders and village women most traditional; teenagers and urban men mix in Columbian twill, canvas work coats, Brazilian jerseys and trainers. At most one in three people in white and turquoise; no two neighbours alike; a third carry no ornament. Foreigners wear their own dress and patterns, never ipils or Maya bands; never a rebozo or guayabera on Maya.

**Sheets (specified, not rendered):** `work/r120/maya_sheet_jobs.json`: A Yucatec lowland kingdoms and coast, B language groups, C office, calling and wealth, D occupation and heat season, E age, fashion cycles and subcultures, F outside influence. Attach the sheet nearest the scene as reference image 1 in place of the everyday sheet; keep the ornament sheet as reference image 2.


## Public display and commercial communication system (25 Oct 2026; binding; [A] attested root, [E] evolved, [I] invented)

Prose captions: `canon/maya/display.md`. Jobs: `work/r122/maya_display_jobs.json` (`may_dsp_market`, `may_dsp_civic`), captions `work/r122/caption.json`. Not rendered.

**Why:** a 6 M city with a cacao levy, a water ration and a tun-run calendar must talk to its people all day. The 2035 renders showed none of it. Rule of the world: **public messages are carried by things, colours, pictures and voices; writing is small, secondary and added in code** (script board rule; the pictogram comes first, the glyph line second, the Spanish line last).

**Analogues, and what we take or refuse.** Classic stelae and Calakmul's market mural [A]: public pictures with a few glyphs, commissioned by the polity, kept at plaza scale. Postclassic markets, criers, cacao as money, Ek Chuah's merchant bundle and staff [A]. Soviet posters: pictorial messaging for mixed literacy, YES; heroic leader portraits, NO (every power sits on a mat; offices appear as a mat and a headband, never a face). Chinese slogans and civic reminders: repeated cyclic campaigns, YES (calendar-driven); building-size slogans, NO. Japanese shotengai: a continuous covered lane, each shop marked by a hung cloth and one picture, YES (the cloth lintel strip). Mexican muralism: state-funded walls teaching a shared history, YES (civic mural walls, painted by guild brigades). Result: dense in markets and stops, absent on viaducts, towers and sacred ground.

**1. Commercial communication (markets, ports).**
- Shop mark = a hung cloth lintel strip in the guild's band (weavers' cooperative: the year's tun colour, 2035 maize and indigo; henequen: tan; salt: off-white with a blue-grey stripe) plus ONE painted picture on the stucco (jar, spindle, shell, maize ear, bee). No brand names, no logos. [I]
- Origin = a round stamped red seal with a simple picture of the place (five hills Ichkaansiho', swallow Kusamil, well mouth Chichén, island Nojpetén, reeds Q'umarkaj), pressed on crate slats and wax plugs; glyph versions only composited in code. [E]
- Quality = cord on the basket: jade-green first grade, maize second, undyed third; cacao is cut-tested by an auditor with a red cord (bean-house rule), the cut bean shown on a stone tray. [I]
- Price, never a numeral: a dish of real cacao beans (the legal bean change under 20 kakaw) or a folded cotton tile (one pati) placed before the goods; larger sums are bean heaps or tiles in a count the buyer reads by eye; the reader tap is silent. [E]
- Market-day post: a tall white post at every market and sacbe stop wears a lit ring of cloth in the direction colour of the day in a five-day cycle (east red, north white, west black, south yellow, centre blue); the capital market runs daily. [A colours, I cycle]
- Merchant pictogram: the travelling-merchant bundle and staff on the trade guild's lintels [A].
- (1 Nov 2026: import grocers in the capital may also keep their own text-free packing; most shops still re-wrap.) Foreign goods keep their own packing only in the Kusamil free port (Chinese grey crates with a red-sealed white tag, Caribbean cloth bundles, Columbian and Brazilian sacking) and on foreign stalls; mainland shops re-wrap them in Maya cloth or basket with the seal of the importer. Foreign marks never appear on tower facades.
- Who pays: market cooperatives sell lintel and awning frontage for a yearly fee in kakaw; the fee funds sweeping and the water tap; no sale of public space on viaducts, cenote rims, platforms' walls or tower facades. Podium shop bays only.

**2. State and civic messaging.**
- **Water lamp (ha' lamp)**: a round stone lamp in an indigo housing on every cenote rim, tower podium cornice, market post and tap wall shows the week's city allocation: jade-green = normal ration, maize = conserve (March 2035), red = pressure rota and draw cut (May to June 2035). A stone gauge column on the rim, painted in bands and filled in level by band, shows the lens; no numerals. Each household meter dial is painted in the same three bands. [I]
- **Leaf walls**: cream matte solar leaves, pictures only (a filling or half-empty jar, a sun with a maize leaf for heat, a spiral for storm, a herb sprig for health), at metro platforms, sacbe stops, market halls and podium civic bays. Every official leaf carries a jade-seal red square in a corner; unsealed = rumour (the AI-era authenticity mark). The League chair (holpop) appears as a mat seat and a headband, never a face. [I]
- **Civic murals**: city-commissioned walls, painted by guild brigades: a woven mat of many-coloured strands (the kingdoms), a hand passing a jar to another hand ("water is lent"), the Mayapán memory. Tone: communal, practical, never shaming; fines are public in the court, not on walls. [I]
- **Voices**: the batab's crier with a tun drum and a conch at dawn markets announces draw cuts and market days; storm warning = red lamps on tower crests plus drums; heat-hour warning = maize lamp at heat posts. Health: leaf-green herb sprig. [I]
- **Kingdom insignia**: emblem-glyph roundels in stucco on pillars, bollards and sacbe milestones; never flags or banners. Metro: operator roundels (BIH turquoise, HA' indigo, IK' red). Who pays: the city treasury and the Aquifer Commission levy.
- **Calendar and Wayeb'**: a stone day board (a blank red cartouche on a three-lobe pedestal; the day sign composited in code) at every sacbe stop and market. During the Wayeb' all of it goes dark: lamps off, market posts bare, day board wrapped in undyed cloth, shutters plain red, civic leaves blank except the sealed water-and-health leaf. [I]
- **Protest**: rows of empty red-slip jars, red hand prints (attested motif) on a wall, silent sitters in undyed cotton; no banners. State tolerates it at the water court steps only.

**3. Religion in public space.**
- Ordinary streets: no fixed shrines, no cross-like or altar objects (existing rule: no shrines in offices, shops or ports). Allowed: carried copal burners and day-keepers' pouches; the birth-direction wristband; a temporary pole altar for ch'a chaak in a district plaza or at the milpa edge (built and taken down within the day); offerings of plumeria and gourds on the rim ledge of a cenote (rim only, no-sink); the tun-ending stela bound in white (k'altun) stays in the sacred zone.
- The ONE sacred zone: all calendar stelae, murals of the cosmos and the rain match; inside it no commercial display and no leaf walls; its edge is a pale paving line where awnings, posts and leaves stop. [I]
- Drought: Chaak rites are public and frequent but small; no processions through the viaduct districts.

**4. AI-era media.** Outdoors in sun and on facades: matte reflective cream leaves, silent, picture-first; no video walls, neon, scrolling feeds or autoplay sound on viaducts, tower facades, cenote rims or the sacred zone. Emissive moving screens are allowed INSIDE shaded or roofed places (market halls, shop bays, metro halls, courtyards, homes, classrooms, clinics) and at dusk; see "Digital life, 25 Oct 2026". Personal offers arrive only on the wristband inside the shop. The AI posts the paired water leaf and the lens reading, never trades and never speaks as the chair; only a sealed leaf is official. The synth-leaf music and pitz broadcasts live on the same leaves in the evening bay. [I]

**5. Where it appears.** Sacbe stop: day board, market post, water lamp, one sealed leaf, milestone roundel. Tower podium: shop bays with cloth strips, one civic bay, roundels on pillars, water lamp on the cornice; the tower above is clear. Metro platform: operator roundel, leaf wall, line colour band, hurricane lamp. Viaduct: nothing. Market: cloth lintels, market post, bean dishes, crier, tap wall. Cenote rim: gauge, lamp, ledge, tap wall. Clothing: direction-colour wristband, cooperative band, tun colour; no logos.

**display_block (paste after variation_block in any street, market, platform, plaza or tower-podium prompt; also in spec.json):**
DISPLAY: nothing speaks in text. Water lamps (round stone, jade-green, maize or red), five-day market posts wearing a lit cloth ring (red, white, black, yellow, blue), cloth lintel strips in guild bands, one painted picture per shop (jar, spindle, shell, bee), round red stamped seals, cacao bean dishes and folded cotton price tiles, cream matte picture-only leaf panels with a small red-and-jade seal square, painted mural walls of a woven mat and a hand passing a jar, stone day boards with a blank red cartouche, drums and criers. No letters, numbers, flags, banners, billboards, neon, video walls, logos, leader faces, fixed street shrines. Nothing on viaducts or tower facades; the sacred zone edge is bare.

## Far skyline, horizon, sacred zone, water (rulings of 25 Oct 2026, round 2, binding)

Reasoning: `reviews/ruling2_maya.json`. The renderer fills any "distant city" with generic glass high-rises, ridges and pyramids unless told otherwise.
- **Every visible tower is the kit** (canon/maya/city_kit.md, 31 Oct 2026), including the far skyline: broad flat-roofed cream and ochre blocks with frieze bands and low roof screens, in clusters rising from low courtyard streets, fading into heat haze; skyline frames follow the kit's three viewpoints (V1 anchor looking west, V2 dusk from Caucel looking east, V3 sacred zone from the south) and never show the sun disc. No glass, slab, curtain wall, ziggurat, wedding-cake taper or stepped-lattice mass. Facades are stucco; planting is dry potted shrubs on terraces, never ivy or vertical forest.
- **Horizon:** one dead-flat straight line. No hills, ridge, mountain or haze-mountain at day or night (hills only at Puuc, Peten, the highlands). Name "flat horizon" in every prompt.
- **One sacred zone:** exactly one low broad T'Ho platform with colonnaded hall and small summit temple, only in sacred-zone frames; no pyramid, Caracol dome or second platform elsewhere, and no distant stepped temple.
- **Water:** cenote water is dark, deep in shadow, far below a pale ring (never turquoise); sea milky grey-green (never cyan, teal or blue).
- **Rail close-ups:** raised camera so both rails show along the full train; no masts, wires or pantographs, at night too (wireless ruling 26 Oct); tankers plain white with no marks (no scribble).


## Digital life, 25 Oct 2026 (keeper ruling; binding; replaces the old "screens are plain glowing panels, no tablets" line)

Prose and reasoning: `canon/maya/digital.md`. Jobs: `work/r133/maya_digital_jobs.json` (`may_digital_public`, `may_digital_hands`), captions `work/r133/maya_digital_caption.json`. Not rendered. Principle: density and habits as our 2035 (about 9 in 10 adults and most children over 8 carry a connected device; people check, pay, message, watch, work and consult maps all day) but every form is native. No slab phone, desk monitor, clamshell laptop, glass wall, smart glasses or VR headset. Status tags: [A] attested root, [E] evolved, [I] invented.

**Device types and why the form differs**
- **Pocket leaf (phone), "k'ab leaf" [E]:** a palm-size three-leaf screenfold of matte reflective e-paper, closed it is a small square block with a carved-resin or jade-green cover stamped with one ornament motif, open it is a zig-zag strip held in one hand like a mini codex. Carried in a woven pouch on a shoulder cord or belt, never in a trouser pocket. Why: screenfold is the native book; reflective paper reads in drought sun; the fold protects the screen from limestone dust.
- **Wristband (wearable and wallet) [E]:** woven cotton-fibre band in the birth-direction colour with a small round ceramic or stone bead-reader at the inside wrist; payment, door, metro and ID; no watch face. Why: weaving is the mass craft and the band is already law.
- **Ear-spool (audio) [E]:** a jade-green or stone ear-spool earpiece, the only visible head-worn tech. Why: the ear-spool is attested ornament.
- **Tablet, "five-leaf" [E]:** a five-leaf screenfold stands zig-zag on a table like a small folding screen (biombo), used for school, plans, clinic notes. Why: same screenfold logic, self-standing, no stand needed.
- **Home screen, "pop mat" [E]:** a woven e-textile mat (pop) hung from a rod on the wall or laid on the floor, lit picture field with woven edge border in ornament bands; it IS the television, family call wall and cinema. Why: the mat is the seat of every power, the loom is the mass industry, a cloth display costs little.
- **Large hinged wall leaf [E]:** a tall folding screen of 3 to 5 leaves in a stone or carved-wood frame, for offices, halls, stations. Why: wall version of the screenfold.
- **Mirror display [A/E]:** a polished pyrite or obsidian disc in a carved frame (attested Maya mirror) holds the personal assistant and the diviner's consult on the home altar, plus bathroom and hairdresser mirrors; dark and silent until woken, then a picture. Why: mirrors are the Maya seeing-object.
- **Slab-in-stone [E]:** the aquifer dashboard table, a waist-high limestone "water table" with a flush e-paper inlay showing the lens as layered colour fields, ringed by benches. Why: the Commission thinks in stone and the lens is a landscape.
- **Cloth and sheet [I]:** the heat-hour cinema screen is a stretched white cotton sheet in a shaded courtyard, rear-projected; audience on benches and in hammocks. Why: sheet screens are cheap, matte and cool, and a courtyard under corbel eaves beats the sun.
- **Vehicle dash [E]:** a curved reflective strip in the lintel of a cab or on handlebars under a small woven-fibre hood; sacbe trucks and trams show a pictogram strip (speed as a coloured arc, charge as a jar filling); no centre console slab.
- **Drone and field control [E]:** a two-hand cord yoke or a wrist cuff with a hooded leaf; agronomists wear it over the white mesh cape.
- **Hospital monitor [E]:** a hinged wall leaf at the bed head with coloured waveform lines (a heartbeat as a line, oxygen as a jade bar), sealed health leaf green corner; no numerals in render.
- **Anti-glare hood [E]:** every leaf has a small cream cloth or woven hood on its top edge so it reads in daylight.

**Screens: where, how bright, how dense**
- Outdoors under open sun: only reflective cream leaves (as the display rule); animation is slow (a jar slowly filling, a tram pictogram moving). No emissive screen is visible on a facade. Indoors and at dusk in shade: emissive warm-white screens and pop mats allowed, with moving video, but at low brightness and warm tone, because of the drought grid and the heat. Evening bays and heat-hour cinemas are the video places.
- Density: in a crowd shot, about half of adults and teens hold or wear a device; at a metro platform or sacbe stop 6 in 10 look at a pocket leaf; every shop bay has a pop mat or leaf; every classroom a hinged wall leaf and five-leaf tablets; every home at least one pop mat and one mirror. Hospitals and offices: hinged leaves on stone tables.
- Heat hours (noon to 16:00, hottest months): public video pauses; leaves dim to picture-only; cinema courtyards open; people on leaves in shade.
- Wayeb' (23-27 March 2035): all personal devices fold shut and sit in the pouch; wristband stays for payment only; pop mats turned to the wall; public leaves blank save the sealed water-and-health leaf; people in undyed cotton.
- Water ration visibility: the household leaf shows the ration only as a jade-green, maize or red jar-picture, never a number; neighbours do not see another household's colour (only the meter dial on the tap wall is public).
- Calendar-run week: every leaf's top edge holds a day-sign pictogram and the five-day market-post colour (composited in code later); no clock face, the day is bands of sun.
- Kids and elders: children from 8 use a bright-rimmed school leaf with picture games, picture timers and a supervised lens; under-8s get a pop mat story hour with a grandmother. Elders use a large single-leaf with big picture icons, voice, and the household codex leaf on the home altar; many hold the leaf at arm's length near a window.

**What screens show WITHOUT text:** big picture icons (jar, sun, maize leaf, spiral storm, herb sprig, a tram), coloured fields and bars, maps as coloured relief (the aquifer lens in layered blue, olive and ochre), photographs and video of faces and places, day-sign pictograms (drawn from `canon/maya/glyphs/`, composited later), numerals and words only by code compositing. In prompts: "screen faces show only pictures, colour fields and maps, never letters, numbers, glyphs or interface chrome".

**device_block (paste in any prompt with people on a street, stop, platform, shop, home, school, clinic):**
DEVICES: nearly everyone carries one: a palm-size three-leaf folding screenfold of matte cream e-paper with a carved jade-green or turquoise cover and a small cloth hood, held open in one hand or carried closed in a woven shoulder pouch; a woven direction-colour wristband with a small round stone bead; jade ear-spool earpieces; no slab phones, no smart watches with square faces, no glasses, no laptops. Screen faces show only pictures and colour fields.

**screen_block (paste in any scene with public or domestic screens):**
SCREENS: outdoors only matte cream picture-only leaves with a red-and-jade seal square; indoors, in shade and at dusk: a woven pop-mat cloth screen hung from a rod, tall hinged wall leaves in stone or carved-wood frames with ornament borders, five-leaf standing tablets, polished obsidian mirror displays, a stretched white cotton cinema sheet in a courtyard. Warm low glow, moving pictures of faces, places, maps as coloured relief, never text, numbers, interface chrome, rectangular desk monitors or neon.

## Scene grids must specify people individually (keeper, 26 Oct 2026)
Variation sheets (A-F, plus G-J specified in `work/r134/maya_sheet_extra_jobs.json`) are studio plates only; every street, tourist, district, day/night, season and context grid is re-specified panel by panel in `work/r134/maya_variety_jobs.json` (captions `maya_variety_caption.json`): each person named by kingdom or calling and garment, white on at most half of any crowd, no brimmed hats or caps in scene grids (jipi hats stay in studio sheets; relaxed 1 Nov 2026: palm hats allowed on Mexicans and Chichén guides, baseball caps never), reference 1 = the nearest variation-sheet render, never the all-white everyday sheet. Scenes must restate the round-2 rules (terraced towers only, flat dry horizon, corbel arches, no lush green).


## Geopolitics, 25 Oct 2026 (geopolitics panel; binding; [A] attested root, [E] evolved, **[I] invented**)

Prose, reasoning and panel list: `canon/maya/geopolitics.md`. Jobs: `work/r138/maya_geo_jobs.json` (`may_geo_leaders`, `may_geo_visits`), captions `work/r138/maya_geo_caption.json`. Not rendered. Every personal name and every title in Yucatec or K'iche' form below is **[I]** and marked **for consultant check**. No real living person is used; foreign counterparts appear only as offices. "Their own dress" for visitors means the foreign markers already fixed in the atlas (this universe's world map: Mexico, Columbia, Brazil, the Caribbean, China).

**Power position and doctrine.**
- The League is a federation of ten kingdoms, about 38 million people [I] (the capital 6 M), a middle power: first in water technology, coast guard and cacao, last of the big four on land power. Ranking in the Gulf-Caribbean basin: navy Columbia, Brazil, League coast guard (a sea-control fleet it is not); army Mexico, Columbia, League; economy Columbia, Mexico, League; hydrology and civil-defence technology League first.
- **Doctrine, "the lens is the shield" and "the mat has no front" [I]:** (1) defence of the lens: the peninsula has no rivers, an invader needs cenotes and the Commission can seal every valve, so the aquifer makes occupation unsustainable; (2) deterrence by resilience, not by threat: hurricane relief, fire crews and water guards are the same people and sheds as the defence force; (3) no foreign base on League soil and none abroad; (4) every strategic good (grain, desalination membranes, finance, cargo shipping) is capped at one quarter from any one partner, "no one hand holds the jar" (the three-hands rule) [I]; (5) war is the council's, never one office's: the mat is tied by a two-thirds vote.
- **The 2035 order, the superpower question [I]:** no single superpower. Three poles: **Columbia** (Atlantic, naval and financial pole, English-speaking), **China** (Pacific and manufacturing pole, desalination membranes) and a rising **Brazil** (South Atlantic grain, space launch, mediator); old Atlantic Europe (Amsterdam, London) is a trading bloc. Mexico is a land power with its own agenda, not a pole. The League plays the three off by rule (the three hands) and does not join a bloc. Never default the visitor to "always China": the foreign envoy in any given scene is varied.

**Relationship table.** Strength 0 none to 3 strong (matches the wardrobe influence scale).

| Partner | Kind | Str. | Core of the relation | Tag |
|---|---|---|---|---|
| Mexico (successor of New Spain, Spanish-speaking, about 75 M) | border, rivalry, treaty | 2 | Grijalva Accord (1853): the river and the Chiapas highland foot fixed; 20 km demilitarised strip each side; joint water commission because Mexican dams hold the upper Grijalva; last armed clash 1911 at the Grijalva bridge (31 dead); cacao smuggling, Spanish-speaking migrants (14% of the capital) | I |
| Columbia (English-speaking Atlantic republic) | trade, treaty | 3 | Amity and Grain Treaty (1888): maize through Kusamil in the drought; navy visits at Kusamil capped at three ships for 14 days (the three-ship rule); buys Chontalpa cacao | I |
| Upper Canada and Quebec | trade | 1 | cacao and honey buyers; Quebec importers' boycott of 6 weeks in 2034 over the levy | I |
| Brazil (Portuguese) | partner, consultation | 2 | small-satellite launch rides, radar and interceptor-drone supply, grain, holidaymakers; mediator in the 2032 Grijalva standoff; consultation clause, no automatic defence | I |
| Free Caribbean island states (Cuba, Hispaniola, Jamaica successors) | alliance-lite, trade, migration | 2 | Treaty of Kusamil (1971): Caribbean nuclear-free zone, coast guard mutual aid, search and rescue, free passage for hurricane relief; old hammock and marimba route; hurricane migrants | I |
| China (via Canton) | trade, dependency | 1 to 2 | Kusamil free port trading houses, desalination membranes (capped at one quarter by the three-hands rule); a few Chinese in plain mandarin-collar jackets | I |
| Atlantic Europe (Amsterdam, London) | trade | 1 | old Atlantic route, wing-sail and shipping finance | I |
| Isthmian Union (Spanish-speaking republics of Honduras to Costa Rica) | border, quiet rivalry | 1 | southern and highland border; Mam and Ixil kin on both sides; highland coach border posts | I |
| Member kingdoms (Chichen, Kusamil, Chactemal, Nojpeten, Q'umarkaj, Iximche', Verapaz, others) | federation | 3 | the mat; highland autonomy pressure; Kusamil vs the mainland desalination levy (see religion_governance.md) | A roots, I |

**Leaders and offices [all names I; for consultant check; titles of the League's offices are glosses].**
- **League chair: holpop, "head of the mat"** (speaker, civilian): Ix Sak Nikte' Chel Kan, 61, of Chichen (the k'atun seat city), named at the k'atun ending of 7 Sep 2032 and renewed by the council each tun. Chairs the council, signs treaties with the League jade seal, receives heads of state, never commands troops.
- **Halach winik (kingdom rulers, elected, women eligible, white headband):** Ichkaansiho' Aj Kib' Pech; Chichen Ix Sak Tz'unun Cupul; Kusamil Ix Kisim Pole; Nojpeten the Kan Ek' (attested royal title) Aj Chan Pat Kan Ek'; Q'umarkaj the **ajpop** Kej B'alam (K'iche' form); Iximche' the ajpop Q'anil Sotz'il.
- **Aquifer Commission chair**: Ix Yaxche' Xiu, 54, hydrologist, stone-grey linen jacket with a jade-green cord seal at the belt; reads the lens each tun, sets every city's draw, co-signs the water accord; speaks beside the foreign minister on the Grijalva.
- **Mat of Envoys (foreign office), head**: Ix Tun Chan Cocom, with ecru-tunic scribes; keeps the jaguar-wood letter cases and the calendar of visits.
- **Nakom (elected war leader of the Holkan, three-year term [A office])**: Aj Chan Tuz Cupul, 49; commands the force only when the council holds the mat tied; in peace he leads the relief-and-fire force.
- **Bean house keeper (treasury)**: Aj Tzuk B'alam. **Water court presiding judge**: Ix Itzam Chel.
- **Counterparts** appear only as offices: the President of Mexico, the President of Columbia, the Brazilian head of state, the Prime Minister of a Caribbean state, a Chinese envoy.

**Military posture [I on A roots].**
- **Doctrine:** defensive, territorial, civil-protection first; no offensive long-range strike; no armed drones except point-defence interceptors on the coast; AI is advisory only under the ledger rule, never selects a target, and every order is spoken by a human and sealed by a second human (the two-hand rule); no weapon appears in any render.
- **Structure:** (a) the **Holkan** regular force, about 120,000 active (0.3% of the population), light infantry, engineers, hurricane and fire battalions, short-range air defence, coastal anti-ship missiles in shelters, no tanks to speak of; (b) **kingdom contingents**, each halach winik keeps a trained levy (about 40% of the active strength, 4,000 to 20,000 per kingdom) that comes under the nakom only when the council ties the mat by two-thirds; (c) the **coast guard** (white with black bands; wing-sail and foil cutters, about 90 hulls; octopus and fishery control; the main sea arm); (d) the **Aquifer Police / water guards** (indigo; about 12,000; seal checks on mains, valves and cenote pumps, arrest on water crimes only; answer to the Commission, not the nakom); (e) court guards (unarmed, white and indigo) and town guards under the batab for ordinary policing; (f) **civil protection** (maize-yellow jackets). Command line: the council (mat) holds war; the holpop signs; the nakom commands; no general staff of its own.
- **Service duty:** one **tun-service**, 360 days at 18 to 19, men and women, in the Holkan, coast guard, water guards, civil protection or a drought cooperative; reserve to age 40, about 900,000 [I]. Conscientious service in civil protection counts equally.
- **Budget:** 1.3% of GDP to the Holkan, 0.8% more to coast guard, water guards and civil protection (2.1% total), funded by the gas royalties and the desalination levy; the Commission's budget is separate.
- **Technology (decided, with reasons):** (1) **Drones:** many, unarmed: airborne-EM aquifer survey, border sensors, fire, hurricane relief, search and rescue; plausible because the flat plain is cheap to watch; (2) **AI:** advisory ledger tool in the night watch room; the paired-leaf rule applies to military intelligence too; (3) **Space and cyber:** six small Earth-observation satellites for lens, storms and sea traffic launched on Brazilian rockets, ground station at the Tecoh data halls; cyber defence by the night watch room, an air-gapped water ledger and the three-copy rule (one copy on cream gesso screenfold) which also makes the League hard to blind; (4) **Nuclear:** none, and by treaty none. Reasons: a karst aquifer 8 m below the street makes any test, accident or strike fatal to the shield itself, and the Treaty of Kusamil (1971) makes the basin a nuclear-free zone; Columbia and China have weapons, Mexico and Brazil have none; the League seeks no umbrella, bars nuclear-armed ships from Kusamil and relies on resilience plus the three poles' balance; (5) **Air:** League Air is civil; air defence is ground radar and short-range interceptor drones, no fighter fleet shown.
- **Bases and fortified zones:** no foreign bases anywhere. Holkan depots at Champoton (site of the 1517 victory [A]), the Campeche sea wall and bastions (17th-century walls [A], here League-built and now a coast guard station), Pole (the Cozumel harbour and cutter base), Frontera on the Tabasco coast, the Grijalva bridge hall, a mountain contingent above Q'umarkaj and Iximche' (pine highlands), the Chetumal bay post (Chactemal); hardened civil sites: cenote data halls, the Mani library and seed house vault, cenote pump galleries. Veterans' houses keep the quilted cotton armour [A].
- **Mutual-defence terms:** no collective-defence treaty with any pole. Treaty of Kusamil: consultation within seven days of an attack on a signatory, aid voluntary and civil first. Grijalva Accord: demilitarised strips, hot-line to a joint water commission, any dam release cut of more than three days is a consultation event. Brazil: consultation clause. Columbia: freedom of the sea and the three-ship rule.
- **Intelligence and police:** the **Ak'ab' House** ("night house", small, civilian; name for consultant check), run from the night watch room with seismic, cyber and aquifer alarms, overseen by a committee of one water-court judge, one day-keeper and one batab; ordinary policing by town guards, court guards and water guards; no secret police, no prisons shown (restitution in kakaw and draw cuts).
- **Recent conflicts and near-misses [I]:** 1911 Grijalva bridge clash (last shooting, 31 dead; led to the 20 km strips); 2029 hurricane boat-lift to Kusamil (40,000 arrivals, one cutter brushed a Columbian patrol boat, solved by the three-ship rule); Sep 2032 Grijalva dam standoff (Mexico held back the upper river 11 days at the k'atun ending; Holkan relief columns moved to the strip; Brazil mediated; the dam release rule followed); 2034 Quebec cacao boycott over the levy; 2035 smuggling of cacao beans and water-draw fraud on the Grijalva, handled by joint water commission patrols.
- **Arms trade:** the League imports radar, interceptor drones and satellite launches from Brazil and some parts from Atlantic Europe; exports civil-defence kit (airborne-EM drones, hurricane shelters, water-guard seal kits) and sells wing-sail composite cutters to Caribbean states; end-use rule: nothing to a state under a water-court ruling and no arms across the Grijalva. Never exports heavy weapons.

**State-visit protocol [I on A roots: gift, cloth and mat diplomacy].**
- **Grades:** state visit (head of state, three days, reception at the civic plaza), official visit (minister, two days), working visit (Kusamil, one day). Dates are chosen by the League's day-keepers: never in the Wayeb', never on the five closed days, never on the day of the water accord seals unless the visit is for them.
- **Arrival:** by train on a sacbe viaduct (state visits arrive at the Chichen arrival hall, a long open-sided hall on the viaduct outside the sacred zone, then ride the viaduct to the capital) or, for Caribbean, Columbian and Atlantic guests, by sea to the Kusamil free port and on by solar hydrofoil to Pole and train. No motorcade of cars (none exist); white electric coaches or a tricycle escort. No airfield ceremony.
- **Reception:** at the capital's civic plaza in the T'Ho civic district, never in the sacred zone (the sacred zone is not used for diplomacy). Mats are laid in two rows on the stone, host and guest on mats of equal height under a cloth awning; the holpop and the host halach winik sit; the guest is tied with a **white guest headband** by the host halach winik, in public (mat and headband offices, not faces). No flags, no anthems; a tun drum and conch, then quiet.
- **Gifts:** the host gives a gourd of cacao and a sealed jar of the capital's own water ("water is lent"); the guest gives cloth, wood, books or a sealed jar of the guest's own river water; nothing is poured into a cenote (no-sink rule); the water is drunk. Letters travel in closed jaguar-wood cases.
- **Exchange of calendar readings:** a League day-keeper reads the arrival day (Long Count, Tzolk'in, Haab') and the guest's calendar officer gives the guest's date; both are written into the record. Treaties are sealed only on a day both agree; devices are folded shut during the reading (ledger rule).
- **Press:** reporters in the colonnade with cream leaves held at chest height; the crier with a tun drum announces; no flash, no live video from the negotiating room; the sealed leaf (red-and-jade square) is the official release; leader faces never appear on public walls (the mat and a white headband stand for the office).
- **AI kept out:** the AI is not in the negotiating room; interpreters are human (Yucatec, Spanish, K'iche', English, Portuguese, Cantonese); a human scribe records on a screenfold; the AI may post the paired water leaf in the anteroom only.
- **Embassy quarter [I]:** the Temozon envoy courts (high-income garden courts, 10 to 14 storeys at most, near the Itzimna interchange): leased courtyard houses behind a plain stone gate with the host's five-hill roundel, no foreign flags, no foreign architecture rendered (round arches only on foreign-run buildings and unrendered); a foreign guard stands in dress; trade houses of China, Columbia and the Caribbean stand at the **Kusamil free port** (customs-free, foreign packing, the Treaty of Kusamil signed there).
- **Wayeb' pause:** 23 to 27 March 2035: no visit, no reception, no treaty or contract, envoys' gates shuttered in plain red, devices folded, only the water-and-health channel and the border hall (water and health only) work; the first reception of the year is on 28 March (0 Pop).

**Crises and flashpoints, 2035 [I].** (1) Drought and the aquifer: the lens at its 80 cm low, ration and draw cuts, Chichen hotel wells; (2) the Mexican border: Grijalva dam releases, cacao smuggling, migrants; (3) Caribbean migration after hurricanes, boat arrivals at Pole; (4) the cacao levy (Quebec and Columbian buyers); (5) maize imports and the seed line; (6) highland autonomy in Q'umarkaj and Iximche'; (7) membrane dependency on China.

**Summit and visit calendar, 2035 [I; dates on the canon calendar].** January norte: Kusamil Basin Council (working level). **20 March**: equinox at Chichen, observers' day for envoys, no negotiation. **23 to 27 March**: Wayeb' pause. **28 March (0 Pop)**: first reception of the year, cloth gifts. Mid April: Grijalva joint water commission (burn season). Late May: Kusamil canoe festival, foreign delegations as guests (heat peak 23 May). June: hurricane-coordination conference at Pole with Caribbean states. **1 July**: first rain, messages of thanks. **23 August (3 Ajaw 8 Mol)**: tun ending, the water accord renewed, the biggest visit of the year with Mexico co-sealing the Grijalva leaf. September: autumn council session and Columbian grain talks. November: harvest and cacao levy review.

**geo_block (paste into any prompt about foreign relations, leaders, offices, visits, embassies or defence posture):**
GEOPOLITICS: power sits on a woven mat, never a face: the speaker of the council on a raised mat, a halach winik tied with a white headband and jade pectoral, the Aquifer Commission chair in stone-grey linen with a jade-green cord seal; visits are mats of equal height in rows under a cloth awning at the civic plaza, a white guest headband, a gourd of cacao and a sealed water jar as gifts, closed jaguar-wood letter cases, day-keepers reading the date with devices folded shut, human scribes on a screenfold, silent leaf press, a tun drum and conch; no flags, anthems, portraits, motorcades or cars. Foreign delegations in their own dress only on foreigners (Mexican pale guayabera, striped rebozo; Columbian pale suits; Caribbean madras head tie; Brazilian bright cotton; Chinese plain mandarin-collar jacket), never on Maya. Military posture without weapons: unarmed quilted-vest honour guard, white-and-black coast guard cutters, indigo water guards, unarmed drones, a night watch room around a limestone relief map.

**For advisers (consultant check):** all personal names and titles, the holpop and nakom offices, the Ak'ab' House name, the guest headband custom, the 1853, 1888 and 1971 treaty dates, the Treaty of Kusamil's nuclear-free-zone terms (modelled on our Tlatelolco), the tun-service, and the force sizes.

## Ruling 26 Oct 2026: Maya trains are wireless (supersedes the contact-wire lines in the 25 Oct atlas ch5-7 entry and the Transport, Sakbih metro and Rail close-up rules)
Every wired render produced floating wires, detached pylons or masts unconnected to the train, so the Sakbih metro, trams and viaduct trains take their power from a flush contact rail inside the parapet (or batteries), with no masts, wires or pantographs anywhere in Maya frames. The two rails remain visible along the full train, the deck stays continuous, and the train is centred on it. Keeper ruling by the Claude session; Laurent can reverse it. Road vehicles (buses, trucks, taxis, tankers) are legitimate and stay in Maya form.

## Key story locations, foreigners, workwear (keeper ruling, wave 7 register r146, 31 Oct 2026; binding)
Jobs: `reviews/fixjobs_r146_maya.json`; grids: `work/new_grids_maya.json`.
- **Pump gallery [I on A physics]:** a DRY corbel-vaulted chamber cut in the rock beside a cenote shaft, about 6 m under the street and above the water (water 820 cm down at T'Hó at the 2035 low); indigo pump heads on plinths, hard pipes up through the vault and down through a floor grate to dark water, jade-green cord seals on every valve, a banded gauge column. Never a flooded tunnel or a passage running off (the no-tunnel rule stands).
- **Survey diving [A halocline; I licence]:** only Aquifer Commission survey divers enter cenote water (indigo drysuits, turquoise shoulder bands, side-mount tanks, guide line, probe); no swimming, no offerings in the water. The halocline renders as a shimmering, oily, blurred layer across the cave, about 30 m down in the capital lens in 2035.
- **City reservoir = aguada [A form, I use]:** the karst north has no rivers, dams or surface lakes; a city "reservoir" is a broad lime-plaster lined aguada basin fed by roof and street runoff, held for the Chaak share and fire crews, never for drinking (drinking water is the lens plus Chicxulub desalination). At the May 2035 low: cracked clay floor, one small dark pool, banded gauge column dry to its foot.
- **Crisis room [I]:** a Mayapán pillar hall in the T'Hó civic district round the waist-high limestone water table (lens as coloured bands, one red line); members on mats on stone benches; the paired cream and turquoise leaf on the wall; no monitors or portraits.
- **Foreigners grid [I]:** foreigners wear their own dress (atlas markers); highland migrants wear their language group's garment plus highland wool, too warm for the plain; a foreigner may wear Maya ceremonial dress at a mixed wedding, never the reverse.
- **Heat cape [I]:** a flat woven leno-gauze mesh of cotton and henequen, tiny square openings in a regular grid (about 3 mm), short open cape to the hips, flat woven ornament border, NO hood; never crochet, knit, lace or round holes.
- **Pitz league kit [I on A]:** black padded hip yoke of quilted cotton and leather, short wrap trousers, sleeveless top with one band, knee guard on one knee; the ball is solid natural rubber, very dark brown-black with a waxy sheen, about 20 cm, seamless.

## World gazetteer (keeper ruling, 31 Oct 2026; binding)
Files: `canon/maya/world_states.json` (machine; 172 states and regions plus the ten member kingdoms, alliances, trade routes, flashpoints, military), `canon/maya/world_gazetteer.md` (readable; butterfly logic, one paragraph per state, everything invented), `canon/maya/city_plan.json` (Ichkaansiho'). Builders and validator: `work/gazetteer_maya/` (shapely needed). Spec: docs/16-world-gazetteer-spec.md.
- **Whole world named; no grey "other states".** World population 2035: 8.51 billion.
- **Old-World drift (replaces the convergence rule of earlier the same day):** the divergence reaches the Old World along named chains plus contingency; every entry says why its border moved or held. (a) Kusamil and the Dutch Atlantic: the treasure fleets bled at the Yucatán Channel, the Dutch Republic keeps Flanders and Brabant to the language line (no Belgium), France takes Wallonia and Luxembourg. (b) Darien survives on Kusamil supplies, so no 1707 union: England (with Wales and Ulster, no nuclear weapons) and Scotland. (c) A stronger Dutch Asia: Dutch Cape, so South Africa (Zuid-Afrika, capital Cape Town) with Lesotho and Eswatini; Ceylon; Indonesia with Malaya and Singapore; North Borneo; one New Guinea. (d) No Belgium: Congo on both banks (capital Brazzaville); Tanzania with Rwanda and Burundi; also Senegambia, Ghana with Togo, Sudan whole; Upper Volta's 1932 partition never undone (France stretched by Wallonia), so no Burkina Faso: the Mossi plateau in the Ivory Coast, Yatenga and Mouhoun in Mali, Gourma and Dori in Niger (ruling 1 Nov 2026). (e) Middle East and South Asia: Syria with Lebanon and Transjordan (England, stretched, never set up Abdullah's emirate in 1921; ruling 1 Nov 2026), Trucial Oman (Oman and the Emirates), Persia (never renamed), Bengal (the 1947 United Bengal plan), one Cyprus. (f) Russia with Belarus; the names Burma and Macedonia; Kanaky free. Great old units persist with reasons (Japan, Ethiopia, Persia, Egypt, Thailand). Every Middle-Eastern and West-African entry that keeps our border now states its own reason (Ottoman provincial lines for Iraq, the India road for Palestine, Kuwait and Aden, the 1886-98 conventions and France's internal lines in West Africa) instead of a blanket 'kept its colonial-era frame' (1 Nov 2026). Every capital carries a 2035 population (work/gazetteer_maya/capital_pops.py); world population is the exact sum of the entries (8,512.0 M).
- **Americas:** Columbia = our lower 48 minus California, Nevada, Utah, Arizona, New Mexico and Texas (Atlantic pole, capital Washington). Mexico keeps those six (Spain fortified the northern Gulf after losing Yucatán; no Texas revolt, no 1846 war), 75 M, capital Mexico City; Villahermosa is the Mexican city on the Grijalva's west bank, joined to the League by the Grijalva bridge. Upper Canada (republic, capital Toronto), Quebec (republic, with Saint-Pierre), Indigenous Nations of the North (Alaska, Yukon, Northwest Territories, Nunavut, Nunavik, Labrador; council at Sitka), Kingdom of Hawaiʻi. Free Caribbean: Cuba, Haiti, Dominican Republic, Jamaica (with the Caymans), Puerto Rico (free 1898), Bahamas (with Turks and Caicos), Eastern Caribbean Federation (capital Port of Spain); French and Dutch islands as ours. Isthmian Union = Honduras, El Salvador, Nicaragua, Costa Rica (capital San Salvador). New Granada = our Colombia plus Panama. The rest of South America and Brazil as ours.
- **Pacific drift (Columbia has no Pacific south-west):** one Korea since 1948; Taiwan part of China since 1950; Philippines free since 1898; Guam and the Marianas in the Federated States of Micronesia; Samoa whole.
- **Blocs and arms:** Atlantic Europe = this world's European union, with England and Scotland (London and Amsterdam its pair); Columbia leads the Atlantic Pact. Nuclear-armed: Columbia, China, Russia, France, India; none: the League, Mexico, Brazil, England, Pakistan.
- **The League:** ~311,000 km2 on the canon map line (corrects the factbook's 345,000), 38.0 M, 122 per km2. Ten kingdoms with borders: Ichkaansiho' (western Yucatán, 8.6 M, 18 seats), Chichén (eastern Yucatán, 1.7 M, 5), Kusamil (Cozumel and the north-east coast with Kob'a, 1.5 M, 5), Chactemal (southern Quintana Roo and all of Belize, 1.4 M, 5), Nojpetén (Petén, Calakmul, the Lacandon forest, 1.9 M, 5), Q'umarkaj (K'iche' and Mam highlands, Pacific piedmont, 7.8 M, 17), Iximche' (Kaqchikel highlands, the Kaminaljuyu valley, the Pacific port of Iztapa, the east to the Ch'orti' country, 7.3 M, 16), Verapaz (Alta and Baja Verapaz, Izabal; seat Kob'an, 3.0 M, 7), Chontalpa (east-bank Tabasco, Términos, Acalan, Palenque lowlands; seat Potonchán, 3.4 M, 7), Champotón (Campeche coast and the Chenes, 1.4 M, 5). Council 90 seats, degressive (floor 5, cap 18). The dashed seven-area city-state lines of maps/src/map3_maya.py are superseded.
- **Capital plan:** the twelve canon districts drawn as sectors round T'Hó (real Plaza Grande) plus the north and south sacbe corridors and the Chicxulub coast strip; heights within the 25-storey cap; one sacred zone (platform 600 x 440 m); civic buildings just north of it. Seven metro lines, 241 km: L1 Sak-K'an (north-south trunk, Chicxulub harbour to the Tecoh cenote halls), L2 Ek'-Chak (west-east via Itzimná), L3 Cholul-Umán, L4 Komchén-Kanasín, L5 Yax ring (7.5 km loop), L6 K'iwik crosstown, L7 Coast line; L1-L4 meet at Itzimná; regional lines to Chichén and Pole, Maní, the coast and Campeche. Station names are Maya toponyms of the Mérida area; never Spanish saint names (the colonial barrios Santiago, Santa Ana, San Juan, San Sebastián never existed in the League).

## City kit (31 Oct 2026, Maya keeper; binding)
Source of truth for the capital's buildings and skyline: `canon/maya/city_kit.md` (three building types G1 garden tower,
G2 courtyard block, G3 colonnaded hall; height bands by district from `canon/maya/city_plan.json`; the garden-city rule;
12 landmark positions; three fixed viewpoints V1-V3; member-city variants; BAN list; paste-ready prompt wording).
Core block: `canon/maya/core_block.txt` (649 chars). Audit: `reviews/citykit_audit_maya.json`. Reference grid: `city_kit`
(r147, section Architecture). Prompt text never uses terrace(d) for buildings, setback, slender, shaft (towers), crest,
podium, stacked, tier, "garden tower", spire, pagoda, ziggurat, wedding-cake, loggia, balcony, and "pyramid"/"stepped" only
for Chichén's K'uk'ulkan, the summit temple's base, other cities' sacred zones and "stepped triangles".

## Exchange and influence (1 Nov 2026; keeper ruling, binding; replaces the purity reading of this canon)

Laurent approved the evolution and exchange rule on 1 Nov 2026 (docs/03-production-rules.md, "Evolution and exchange rule"). Proposal and evidence: `reviews/influence_maya.md`, `reviews/influence_summary.md` (sections 4, 6, 7, 7.1), `reviews/outside_eyes.md`; rulings and reasons: `reviews/influence_rulings_maya.md`. Paste-ready block: `canon/maya/influence_block.txt`. Tags: [A] attested, [I] invented, [C] already canon.

**Principle: strong core, porous surface.** The League is the most open of the four worlds by its own numbers (22 % of capital homes speak a non-Mayan language; exports 17 % of GDP; 2.4 M League-born abroad) [C]. Its analogue is Thailand (royal-ritual core, Chinese merchant layer, imported football beside an indigenous sport) and Meiji Japan's "own spirit, foreign technique", not The Man in the High Castle (that analogy is retired). The core never moves: building grammar and the city kit, ts'íib and the calendar, the water regime and the paired leaf, the mat, the one sacred zone, the ipil and brocade on SOME bodies, the ornament grammar on SOME things. Everything else trades.

**"Mexico" here** is New Spain's Spanish-speaking successor (75 M, capital Mexico City; no Mexica Federation exists in this universe). Spain held Cuba, Puerto Rico and eastern Hispaniola and England Jamaica, so Spanish-colonial and Afro-Caribbean culture are this universe's own neighbours, not imports from ours.

**Context ladder (share of visible people, clothes and objects: local / hybrid / frankly foreign).**

| Rung | L / H / F | Notes |
|---|---|---|
| Sacred zone, state rite, water court, council, state visit | 90 / 8 / 2 | Foreign only as guests and gifts, in their own dress. Jobs marked "influence": false. |
| Ceremony, wedding, calendar festival, Wayeb' | 70 / 20 / 10 | A guitar beside the marimba, rum or beer at a feast; Wayeb' stays plain undyed. |
| Family home | 60 / 30 / 10 | Rice, eggs, bread, coffee, a Canton wok beside the comal, a Cuban rocking chair beside the hammock. |
| Workplace, clinic, lab, port office | 45 / 30 / 25 | Licensed machines and instruments in partner form, canvas work coats, foreign-trained staff. |
| Capital street, market, transit (default) | 47 / 30 / 23 | The default street frame. |
| Youth, nightlife, sport | 35 / 40 / 25 | Football, sound systems, Brazilian trainers, earbuds in ear-spool rims. |
| Creole ports and foreign quarters (Kusamil, Chicxulub, Chuburná trading houses, the Umán coach terminal) | 35 / 30 / 35 | Foreign packing, languages and dress are normal. |
| Tourist zones (Chichén arrival hall, Kusamil quay, cenote parks) | 40 / 20 / 40 | Locals dress MORE heritage for visitors ("staged authenticity"). |
| Village Yucatán | 75 / 20 / 5 | Old imports now local: hens, pigs, citrus, steel, bicycles, solar panels. |
| Highlands (Q'umarkaj, Iximche'), Nojpetén | 80 / 17 / 3 | Least porous in dress; most porous in crops (coffee, cardamom). |

**Mix tags for casting** (every street, market, home, youth, food, port and work prompt): L full Maya dress; H Maya core plus one to three partner pieces; N plain partner-made basics at ornament dose 0 with one local marker (wristband); F foreign resident or guest in own dress. Street of ten: 3 L, 3-4 H, 1-2 N, 1-2 F; ports 2 L, 3 H, 2 N, 3 F; village 7 L, 2 H, 1 N. Never three adjacent people with the same tag. Each such frame names at least two frankly foreign and two hybrid objects by partner form, keeps at least 30 % of people and objects at ornament dose 0, and shows both halves of every hybrid (the wok AND the comal).

**Partners and channels** (shares of trade [C]; forms [I]).

| Partner | Channel | Visible partner forms in League frames |
|---|---|---|
| Mexico 24 % (14 % of capital homes speak Spanish) | border trade (Grijalva Accord), migrants, radio and comedy, intermarriage | ON MEXICANS: pale guayabera, striped rebozo, plain cotton dresses, palm hats, leather belts. IN MAYA LIFE (food, music, sport, words only): wheat rolls and tortas, pork in the pib, guitar trios re-texted in Yucatec, brass bands on the Grijalva, flowered oilcloth in Mexican homes. |
| Columbia 22 % (English-speaking Atlantic pole) | grain treaty, engineering schools, film | Tan cotton-duck canvas work coat (four plain patch pockets), indigo Columbian twill trousers and bib overalls (never "jeans"), pale seersucker on grain agents, plain jute grain sacks, tins, rubber-soled shoes. |
| China via Canton 15 % (Cantonese 2 % of homes) | Kusamil free port, the old Cantonese families of Chuburná, licensing | A small, older community: plain stand-collar jackets with cloth buttons, tea houses behind League stucco fronts with a lacquered inner gate, porcelain cups and bowls, bamboo steamers, steel woks, rice noodles in black-chile broth, lacquered document cases, Cantonese films on pop-mats; Canton-built electric drives, cranes, buses and tricycles in League liveries. NO padded jacket, no characters, pagodas, dragons or red lanterns with script. |
| Atlantic Europe 11 % (Amsterdam, London) | finance, water schools, machinery, medicine | Atlantic-cut pale linen jackets on traders and officials, black Dutch roadster bicycles, Dutch pumps, instrument cases and looms, Amsterdam ward beds and steel drip stands, Dutch blue-and-white tiles inside Kusamil merchant houses only, pale rain shells on returning students. |
| Free Caribbean 9 % (Cuba, Jamaica, Haiti, Dominican Rep., Puerto Rico) | Treaty of Kusamil, dock and hotel families, hurricane arrivals | Madras head ties and madras cloth (domesticated as ipil yokes at the coast), bright print dresses, rice and beans, fried plantain on Caribbean stalls, rum, bongos and congas, Jamaican sound systems (speaker stacks wrapped in henequen cloth), the Cuban bat-and-ball game at Chicxulub, Cuban rocking chairs. |
| Brazil 9 % | football broadcasts, serials, holidaymakers, satellites and drones | Plain bright cotton jerseys with no numbers (district colours), Brazilian-cut canvas and platform trainers, bright cotton tourist dress and sunglasses, the clay-pitch football game. |
| Isthmian Union 4 % | migrant labour, highland border | Coffee and cardamom, plain straw-coloured work shirts on migrants. |
| Korea, Japan ~2 % | licensing | Inside every device; earbuds worn in jade ear-spool rims (the device form stays the screenfold). |

**Domain balance, capital (L / H / F).** Food 50/30/20 (street 40/30/30, home 65/30/5); drink 50/25/25 (cacao in gourds, cacao-coffee in clay cups, Verapaz coffee, Canton tea, rum, unlabelled beer); dress 50/35/15 (above); music 40/35/25 (marimba already "ours", guitar trios in Yucatec, Cuban son, Jamaican sound systems, Brazilian drum corps); dance 45/30/25; sport 45/35/20 (pitz and the rain match stay; football on dry clay pitches, the Cuban bat-and-ball game at the coast, wing-sail racing); games 50/25/25 (bul; Columbian card games; no tile games with characters); film and media 35/25/40 (codex dramas and pitz broadcasts; Brazilian serials dubbed in Yucatec; Cantonese, Mexican and Columbian films on courtyard sheets and pop-mats, pictures only); devices 70/20/10 (screenfold, wristband and ear-spool stay; foreign visitors may hold a dark folding phone, closed; never an open glass slab); architecture 85/10/5 (city kit unchanged; foreign-run buildings small, inside courts, never on the skyline: Canton trading houses behind League fronts, Kusamil warehouses, a Cuban social club, a Chinese clan room); interiors 65/25/10; vehicles 60/30/10 (licensed Canton drives in League bodies and liveries; Columbian grain ships, Cuban cutters in port; still no private cars); language 65/15/20, heard not seen (Yucatec with Spanish, English, Portuguese and Cantonese loanwords: café, pan, film, dim sum; "Kusamil talk"); religion 90/5/5 in public (calendar religion; Mexican Catholic, Chinese and Afro-Caribbean houses of worship exist INSIDE their communities as interiors, never on the skyline, never in Maya rites); festivals 70/15/15 (Cantonese lantern boats beside the Kusamil canoes, Caribbean carnival at Chicxulub, Mexican independence day in the Spanish-speaking quarter: dress, food and music only, no flags); education 55/30/15 (Cholul degrees in Yucatec with English and Dutch textbooks, foreign lecturers); law 80/15/5 (Atlantic admiralty law in the Kusamil free-port court); business 55/25/20 (import grocers in the capital keep their own text-free packing; most shops still re-wrap in Maya cloth); youth 35/40/25.

**Generation, class, place.** Elders and village women hold the core; their borrowings are old ones now counted local (hammock, coffee, eggs, steel machete, a rocking chair). Adults borrow at work (canvas coats, tailored jackets, devices, coffee, beer). Teenagers are the most hybrid and, at the same time, the most self-consciously revivalist (one band, a wristband or a brocade cloth almost always). Highland youth in the capital rebuild identity harder. Wealth (Temozón, Chuburná trading families) shows as connoisseurship INSIDE: Canton porcelain, lacquer, Atlantic tailoring, study abroad. Kanasín borrows cheap: plastic basins and jerrycans, rice, plain tees, second-hand trainers. Caucel mixes most visibly. Creole ports: Kusamil (Caribbean, Dutch, Cantonese: madras, head ties, tiles inside, tea, rum) and Chicxulub (Cuban Spanish on every quay, Jamaican crane crews, Haitian dock and hotel families, sound systems, the bat-and-ball game). The Spanish-speaking quarter is around the Umán coach terminal on the Grijalva road; the old Cantonese houses are in Chuburná and Kusamil. Grijalva and Chontalpa towns lean Mexican (tortas, brass bands, palm hats, cattle on the coastal pasture). Chichén is a tourism monoculture where locals dress more heritage for visitors.

**Bans KEPT (identity, our-world leakage):** no rebozo or guayabera on any Maya (they are OUR Mérida's emblems; on Mexicans only); no Roman arch, dome, spire, church tower or cross on any League building or skyline; no crosses, saints or candles in Maya rites (calendar religion has no Christian residue); no slab phones or slab tablets as League devices; no text, numbers on jerseys, brands, logos or flags; no baseball caps or hoodies; no our-world Mérida (cathedral, colonial plaza, Paseo Montejo); no private cars; no banana leaves on the Maya pib or tamal (chaya or avocado leaves stay); cobalt never as League paint or ornament (Maya blue is turquoise); Greek key, lace and roses stay banned on Maya dress; no Canton padded jacket and no generic "jeans" (name the partner form); foreigners never wear the ornament sheet's bands or ipils (a foreigner may wear Maya ceremonial dress only at a mixed wedding, never the reverse).

**Bans RELAXED (this universe's partners supply them):** chickens and pigs in village houseyards and capital courtyards, cattle on the Chontalpa and Champotón coastal pasture (11 % pasture [C]), a few horses at the Grijalva border; no animals in capital streets. Pork in the pib with sour oranges. Canton porcelain and lacquer in trading-house and wealthy interiors (the old "never imported porcelain" line in economy_interiors and atlas ch1-4 is void). Madras beyond visitors (ipil yokes, head ties at the coast). Plain imported furniture and equipment in partner form: Cuban rocking chairs, Mexican oilcloth tables in Mexican homes, Amsterdam ward beds and steel drip stands in clinics, Dutch tiles in Kusamil merchant kitchens. Coffee and cardamom (Verapaz), plantains on Caribbean stalls, rice, wheat bread, rum, beer. The seed line applies to maize and milpa crops only. Brimmed palm hats on Mexicans and Chichén guides (baseball caps and legionnaire hats stay banned). Plain canvas rucksacks on visitors. Bicycles of Dutch roadster form.

**Reference images.** Reference 2 (the ornament sheet) governs locally made ornament only; imported and plain items carry none, and foreign residents and guests wear their own patterns (the build header says so since 1 Nov). For crowd and youth panels use the variation sheets that contain H and F people (var_may_var_E, var_may_var_F, var_may_varx_J) once their 1 Nov exchange cells are installed.

**influence_block (paste after variation_block in street, market, home, youth, food, port and work prompts; `canon/maya/influence_block.txt`, 641 characters; the fix-job builder pastes it as EXCHANGE unless a job carries "influence": false):**
A trading capital. Foreigners wear their own dress, never ipils or Maya bands: Mexicans in pale guayaberas, Mexican women in striped rebozos; Cubans and Jamaicans in madras head ties; Cantonese elders in plain stand-collar jackets; Columbian grain agents in pale seersucker. Maya borrow and remake: tan Columbian canvas work coats with one woven band, indigo Columbian twill trousers, madras yokes at the coast, plain Brazilian cotton jerseys. Partner goods beside local ones: wheat rolls, rice, Verapaz coffee in clay cups, Canton porcelain, plain tins, pork with sour oranges, guitars, a football. Plain mass-made things carry no ornament.

**Drought canon unchanged:** every exchange scene still shows the 2035 drought (low dark cenotes, grey dry forest, metered water, heat hours); imported things live inside the water regime (plastic jerrycans at the tap wall, iced cacao sold from a steel cooler, never running taps or pools).

## Family and the life course (1 Nov 2026; keeper ruling, binding)

Rulings and reasons: `reviews/family_rulings_maya.md`. Reader text: `content/worlds/maya/sections/family.md`. Plate: `scripts/script_boards/family_maya.py` -> `renders/current/maya/family.jpg`. Grid jobs: `reviews/fixjobs_r147_maya.json` (`life_course_p1-9`), grid entry in `work/new_grids_maya.json`. Not rendered. Tags: [A] attested (Landa, colonial Yucatec records, modern Yucatec and K'iche' ethnography), [AD] adapted (real root, in-world form ours), [I] invented, [C] already canon. Every Yucatec term and every personal name below is for consultant check. Root: the rites our Yucatán still keeps (hetzmek, Hanal Pixán) and those Landa recorded (naal names, caputzihil, the go-between, burial under the house), run for 490 more years without a Church, then bent by a drought year and by this world's partners.

**Household and lineage.**
- Descent is double [A root]: the name and the **ch'ib'al** (named patrilineage, Landa's "lineage of the father's name") pass from the father; the mother's line is carried in every name as the **naal** [A]. Classic inscriptions already name a child as y-al (child of a woman) and u-mijiin (child of a man) [A]. Property is bilateral in 2035 [I]: daughters and sons inherit alike; the household codex and the home altar go with the parents' home to the child who stays to care for them, most often the youngest [AD: a common Maya pattern].
- Exogamy [A Landa; I in law]: marrying someone of one's own ch'ib'al is legal and avoided; a go-between will not carry such a match.
- Since 1974 a child raised by the mother alone, or by agreement, may take the mother's ch'ib'al as its own ("the line goes to the house that raises the child") [I].
- The ch'ib'al is a living association [I]: about 250 named lines in the League (Pech, Xiu, Cocom, Chel and Cupul are the five founding houses that still supply office-holders; Uc, Pat, Canul, Chi, Kú, Tun, May, Poot, Ek', Chan and others are common); each keeps a lineage book at Maní (copied at every k'atun ending) and a lineage house in its home town where the oldest urns rest (below).
- Household [I on A roots]: the Yucatec houselot (a walled yard of several houses round one kitchen, cistern and garden) [A] became the "kin floor": related households take flats on one floor or round one court of a courtyard block, under the housing cooperatives' kin-claim rule [I]. Mean household 3.4 people [C]; three generations under one roof are common. The household is also the water unit: the free ration (50 l per person per day) is pooled inside it [C], so moving in with kin is the first drought strategy and 2035 households are larger than in 2030.
- Residence after marriage [AD]: Landa's bride service (the groom worked five or six years in his father-in-law's house) became the **service tun**: the couple lives 360 days in the bride's family's home, the groom on its water rota and repairs; then they choose a flat near either line. Villages still lean to the husband's houselot; towers to whichever line has a flat free.
- Gender and work [I on A roots]: women are eligible for every office [C]; weaving and the milpa are no longer split by sex; grandmothers carry much of the childcare in the 05:00-11:00 and 17:00-22:00 shift day.

**Names and naming.**
- Structure [A Landa: the naal; I order and law]: prefix (Ix woman, Aj man, either may be dropped since the 1990s) + personal name (paal k'aaba', chosen by the parents) + **Na** + the mother's ch'ib'al (the naal) + the father's ch'ib'al. Example: Ix Muyal Na Kú Pat (personal name Muyal, "cloud"; mother of the Kú line; father of the Pat line). Landa's example, the child of a Chel father and a Chan mother called Na Chan Chel, is the model.
- Short and written forms [I]: lists and leaves drop the particle (Ix Muyal Kú Pat) or keep personal name plus ch'ib'al (Muyal Pat). The last word of a League name is always the ch'ib'al; the existing canon names are short forms (Ix Sak Nikte' Chel Kan = naal Chel, ch'ib'al Kan; Ix Tun Chan Cocom = Tun, naal Chan, ch'ib'al Cocom; Ix Sak Tz'unun Cupul has a two-word personal name).
- Calendar name [A K'iche' practice; AD in the lowlands]: the tzolk'in day of birth (8 Imix), read by a day-keeper and entered in the family codex; it sets the colour of the birth-direction wristband [C]; highland K'iche' and Kaqchikel use the day name as the everyday name (the canon rulers Kej B'alam and Q'anil Sotz'il carry the day names Kej and Q'anil). Every 260 days the birth day returns; the first return is a small family feast [AD].
- Nickname [A Landa: coco k'aaba']: everyone has one; it is what neighbours use.
- Nobody changes name at marriage [A colonial Yucatec women kept their names; I law]; a personal name may be changed once, at the caputzihil or in adulthood, and is entered in the codex [I].
- Drought names [I]: in 2034-35 rain names doubled (Muyal cloud, Ha' water, Chaak, Ja'ats' downpour); the registry reports it like a weather sign.
- Address [A Yucatec kin terms, for consultant check]: na' mother, taata father, chiich grandmother, nool grandfather, suku'un elder brother, kiik elder sister, íits'in younger sibling; elders are addressed with nojoch ("great") before the kin term; office-holders by the office (halach winik, batab), never by a surname.
- Foreign and mixed families [I]: a League-born child is registered with a League name; a foreign father's surname becomes the child's ch'ib'al (new League lines in one generation: the Lau of Chuburná since the 1880s, Ramírez, Campbell), a foreign mother's surname becomes the naal; a second given name in the partner's tradition follows the personal name (Aj Kan Mateo Na Chi Ramírez in the League register is Mateo Kan Ramírez Chi in Mexico's: the same two surnames in mirror order). Cantonese families keep a generation name at home and in their clan room; Caribbean families often add an English given name. Foreign residents keep their own names unchanged.

**Birth and the hetzmek.**
- Birth [C, A Jordan 1978]: hammock births at home or in small birth houses, the husband present, an older midwife beside a clinic-trained one; Ix Chel is the patron. Exchange: a plain steel instrument trolley of Atlantic make, a hinged wall leaf at the hammock head [C].
- Registration [I]: the birth is entered in the family codex with the day; the day-keeper reads the day; the League registry opens the child's own ha' purse of 50 l from the birth day (parents hold it until the caputzihil). The placenta is buried in the family milpa or a courtyard planter [A root], never near a cenote (no-sink rule).
- Births in the Wayeb' [A Landa: ill-omened; I 2035]: registered with their day; the old stigma is gone, but the hetzmek date is set only after 0 Pop.
- **Hetzmek** [A, still practised in our Yucatán]: at three months for a girl (the three hearth stones) and four for a boy (the four corners of the milpa), a sponsor carries the child astride the hip for the first time and walks round a low table nine times, putting into its hands the objects of the life it may lead; toasted squash seeds and a broken hard-boiled egg are eaten "for open understanding" (the egg is an old import counted local). 2035 [I]: the sponsor is a chosen co-parent for life (never "godparent"; there is no compadrazgo here); the nine objects are a maize ear, a gourd of saka', a spindle, a small blunt machete, a scribe's brush, a fig-bark leaf, a dip rod (the water trade, added in the 2000s), three cacao beans and a seed from the Maní seed house; the child's first birth-direction wristband is tied at the end. Parents of either sex may choose three or four months.

**Childhood and schooling.**
- **Scribe school** [I on A roots: Postclassic priests taught writing to lords' sons]: because the books were never burned, the League opened its temple schools to all children in the 1700s, so the primary school (ages 6 to 14, free [C]) is still called the scribe school. Hours 06:30-12:00 [C]. Children learn ts'íib and the Latin letters of the Spanish line, bar-and-dot arithmetic with beans and sticks [C], the calendar, reading the household meter by age eight [I], Spanish as the neighbour language, and English or Cantonese by choice. Every class makes one fig-bark leaf a year (Maní apprentices do it as a trade [C]). Teachers wear ecru tunics with a jade-green band [C scribes].
- Youth house [AD: Landa's whitened bachelors' house in every town]: the secondary school, 14 to 18, mixed, with the ward's pitz court.
- Play [C]: bul on mats, pitz on dry courts, football on clay pitches, picture games on bright-rimmed school leaves from age 8.

**Coming of age: the caputzihil.**
- [A Landa: "born again"; I 2035 form] At about twelve, every child of a ward's school year goes through it together on a day the day-keepers choose in the dry season (never in the Wayeb'), in the school court or the ward hall, never in the sacred zone. Four elders hold a white cotton cord as a square round the children [A: the four chaacs]; the officiant (an h-men or the ward's day-keeper) marks each brow with zuhuy ha', "virgin water" that never touched the ground [A]: in 2035 a little roof rain each family caught at the first rain and kept sealed; the water is touched, never poured. Mothers untie the red shell a girl has worn at the waist and fathers cut the white bead from a boy's hair [A]; children who wear neither receive a plain white cord. A feast follows.
- What changes [I]: the child holds its own ha' purse, writes its own first line in the family codex, may speak at the ward assembly, and may take a new personal name.
- Majority at 18 [I]: vote in the bean count, contracts, marriage; the 360-day tun-service at 18-19 [C] is the second threshold, and families mark the send-off at the viaduct station with a knotted cloth.

**Marriage and partnership.**
- The go-between [A Landa: ah atanzah]: most couples choose each other, but a proposal is still carried by a person, never a message or a machine [I: extends the ledger rule's human-voice principle]. The go-between, usually an older relative, a retired teacher or a day-keeper, visits the other family alone with a folded white cloth and a gourd of cacao, checks the lines (no same ch'ib'al), sets the service tun and the gifts, and asks the day-keeper for a day. He or she also owes the couple one attempt at reconciliation if the marriage fails.
- Wedding [AD: Landa's wedding at the bride's father's house with the priest, a speech, copal and a feast; I form]: on a read day, never in the Wayeb' [C], in the bride's family's court or flat: the couple sits together on ONE new woven mat (the household as a small multepal); the bride's mother gives the groom a white mantle she wove [AD: gifts of clothing]; the marriage is entered in both family codices by a scribe of the batab's office, which is the legal act; the two ration registers become one household. Dress [C]: floor-length white ipil gown with brocade yoke and hem, plumeria garlands, never bouquets; the groom in a long white tied mantle and, as a groom, a green quetzal-feather collar. Feast: pib, tamales, cacao, balché, tunkul and marimba, a guitar trio allowed.
- Partnership [I]: couples who pool a ration without a wedding are a registered household with the same rights to the ration and the children; first marriage at about 27 for women and 29 for men; same-sex couples marry under the same rite (since 2006).
- Divorce [A Landa: Yucatec divorce and remarriage were easy; I procedure]: either partner declares it at the batab's office; the go-between's reconciliation comes first; the ration splits at once, the children's codex lines do not change, property follows the bilateral rule. About one marriage in four ends in divorce; remarriage is common. Not filed in the Wayeb'.
- Mixed marriages [I on canon shares]: about one capital marriage in six; Maya-Mexican most common (the Umán quarter), then Caribbean (Chicxulub, Kusamil) and the old Cantonese families of Chuburná and Kusamil, now mostly League-born. The League rite is the legal one; a partner's own rite (a Mexican church wedding, a Cantonese tea ceremony, a Caribbean chapel) follows inside that community, never inside the League rite. A foreign spouse may wear Maya ceremonial dress at the wedding, never the reverse [C]; the foreign family wears its own dress.

**Adulthood and work.** Shift days, heat hours and drought cooperatives as in Economy [C]; the tun-service reserve to 40 [C]. Adults keep the family codex (births, harvests, rains, deaths, the drought entries) [C] and sponsor other people's children at the hetzmek; a grown child is expected to join the parents' household when they reach the elder share.

**Old age and care.**
- Elder share [I]: from 60 every resident draws a pension of about 70 pati a month from the kingdom treasuries (median wage about 120 [C]). Over-70s and infants under one get 10 l more ha' on heat-leaf days [I: heat illness is the drought's main killer].
- Care [I on A roots]: at home first, in the hammock room, by the household; ward elder courts (cool pillar halls) take elders through the heat hours; the few without kin live in ward elder houses. Elders keep the codex, act as go-betweens and sponsors, read the days, and give drought testimony that the Aquifer Commission records (the 1990s and 2000s dry years beside the ledger). Elders' dress is the most conservative [C].
- 60 and over: 15.5 % of the capital [C]; life expectancy 78 in the capital [C].

**Death, burial and mourning.**
- At death [A Landa: maize and a jade bead in the mouth; the dead wrapped in cloth]: kin wash the body, wrap it in white cotton, put maize dough and a jade bead in the mouth, and keep one night's vigil with copal. Most die at home, in the hammock [I].
- Cremation within the day [C cremation; I procedure]: graves foul a karst aquifer 8 m down, so there is no burial anywhere in the League; the heat makes the body unable to wait. Each district has a crematory hall, a low limestone hall at the district edge with a lattice roof screen and no visible stack, its electric cremators run on the day's solar; no wood is burned (drought and the April fires). Cremation is free; potters' cooperatives make the lidded red-slip urns.
- The urn comes home [C]: a lidded red-slip urn with a jade bead is set in the niche under the home altar on the east wall, the tower form of burial under the house floor [A root]; the death is entered in the family codex. A niche holds four generations; older urns go to the ch'ib'al's lineage house in its home town [I]. When a family moves, its urns move with the altar.
- Mourning [I, white is canon]: mourners wear white. Deep mourning lasts until the death day's sign comes round again (20 days, one winal): no feasts, the family's devices folded at the altar each dawn. Light mourning, a white thread on the wristband, lasts until the whole day comes round (260 days, one tzolk'in): then the dead are entered in the codex a second time, as an ancestor.
- No voice for the dead [I, ledger rule]: no machine may speak, write or appear as a dead person; recordings may be kept, never generated. The dead are present by their urn, the codex leaf and the things they used, never by a framed photograph on the altar.
- In the Wayeb' [I]: cremation proceeds quietly; the codex entry waits for 0 Pop.
- Other communities [I]: Mexican Catholic families cremate too and keep urns in a niche wall of their own church inside the Umán quarter and keep the Day of the Dead on 1-2 November at home; Cantonese families set a plain wooden ancestor tablet beside the urn niche; Caribbean families at Chicxulub hold a nine-night wake with a sound system [A Jamaican custom].

**The days of the dead: Hanal Pixán.**
- [AD: the Yucatec "food of the souls"; the feeding of the dead at the house altar is a Maya root, its All Saints date is the Church's; religion_governance.md's "Hanal Pixán on All Saints cannot exist" stands.] The League keeps the feast after the new maize, on three good days the day-keepers name after the first harvest; in the capital in 2035 they fall late, because the milpa was sown only after the 1 July rain: **3 to 5 November 2035, 0 to 2 Keh** (10 Eb', 11 B'en, 12 Ix). Day one is for the children's souls, day two for the adults', day three for the souls with no kin, whose plate is set at the door [A].
- The altar [C altar; A foods; I drought custom]: the home altar's white cloth, four-colour maize, gourds of saka' and cacao in red-slip cups, the pib-baked mukbil tamal of hen or pork wrapped in chaya leaves (never banana leaves [C]), x-pelon tamales, squash in Melipona honey, balché for the adults, plumeria and a few small yellow x-pujuk flowers, copal smoke. In 2035 every soul is given a gourd of water from the household ration first; the family drinks it next morning, nothing is poured away. The souls are fed only League-grown maize (never the imported grain, by custom beside the seed line). Children wear a red or black thread on the wrist [A] over their wristband.
- Never on a Maya altar: candles, crosses, saints, sugar skulls, cut-paper banners, marigold arches or massed orange marigolds, framed photographs, bread of the dead [C bans; I for the Mexican-specific objects, which belong to Mexican homes only].

**family_block (paste in birth, hetzmek, coming-of-age, wedding, funeral and home-altar prompts, after the people or occasion block):**
FAMILY: Maya family rites with no Church: a hammock birth with two midwives; the hetzmek, a sponsor carrying a baby astride the hip round a low table of nine objects (maize ear, gourd, spindle, brush, fig-bark leaf, dip rod, cacao beans); the caputzihil, four elders holding a white cord square round twelve-year-olds whose brows are touched with rainwater; weddings with the couple seated on one new woven mat and plumeria garlands; mourners in white; a lidded red-slip urn with a jade bead in a niche under the low limestone home altar on the east wall; copal smoke. Never candles, crosses, saints, godparents' rosaries, sugar skulls, marigold arches, bouquets or framed photographs.
