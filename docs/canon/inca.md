# Inca — Tawantinsuyu (canon, status 24 Oct 2026)

This file is the single source of truth for this world. Prompts must be built from the blocks below. If you change canon, change it HERE and in canon/inca/spec.json, and log it in docs/02-decisions-log.md.

## Identity

- **Turning point (the ONLY divergence from our history in this universe):** 1532: Atahualpa refuses to meet Pizarro at Cajamarca.
- **Core idea:** Mountains are sacred ancestors: people live as their guests. The snow peaks are never touched, lesser hills are carved only after an offering, and the cut stone comes back as terraces.
- **Capital in 2035:** Qosqo (Cusco), 4 million, in its valley: courtyard-compound towers on sightline avenues, carved districts in the lesser hills
- **Central tension (the episode's question; must become visible):** The Great Quipu, the AI ledger, wants to count everything inside the mountain.
- **Other cities:** Qosqo, Kitu, Rimaq, Chukiwitu, Putuqsi
- **Traveller (from our world):** A tour guide from our Cusco, who walks tourists past the church built on the Inca sun temple
- **Crossing:** Dawn on the June solstice, during Inti Raymi
- **Accent colour in the Bible:** #C27A1E

## 2035 dress code (people_block — paste into EVERY 2035 prompt)

PEOPLE (Andean faces, varied ages, no twins): men short-haired in asymmetric wrap jackets of charcoal, indigo or ochre wool with a cord toggle at one shoulder and a chest band of tocapu squares, tapered trousers, trainers; a knitted chullo in cold or rural settings, never brimmed hats. Women in straight mid-calf anacu dresses (indigo, maroon, black) with a tocapu hem, a lliclla pinned by one round silver tupu, a flat-folded head cloth, braids, flats or boots. Elders: deep red dress, patterned lliclla. Children: ochre wrap tops, tapered trousers, knit leg warmers. Workers: storehouse keepers in indigo tunics with quipu cords; couriers in cream knit tops with a chuspa; crews in navy workwear with tocapu bands and soft caps; lamp helmets only for tunnellers. CROWD MIX (Qosqo street, per ten people; amended 1 Nov 2026): 4 L in full Andean dress (tocapu on some, province headgear); 3 H with the Andean core plus one to three partner pieces (a sheer Manila pineapple-fibre shirt under the wrap jacket, black Canton cloth shoes, round bronze-rim glasses, a Mapuche silver pendant, an Amazonian kené-lined collar); 2 N in plain Canton-made basics with no ornament and one Andean marker (tupu, chuspa or cord bracelet); 1 F, a foreign resident or guest in their own dress and own patterns, never tocapu, with a wine-red guest cord. Never three adjacent people with the same tag; glasses at every age. Rimaq, youth and nightlife more mixed, puna and ritual nearly all L (context ladder, section "Exchange and influence").

## Occasion dress (occasion_block — only for festive, ceremonial, night-out, formal panels)

OCCASIONS ONLY: men in a long black wrap tunic-coat with a tocapu yoke and a red yacolla knotted on one shoulder (never a poncho); Inti Raymi celebrants in a red tapestry uncu with a tocapu waistband, matte bronze sun-disc pectoral, woven llautu headband (no crown; the red mascaypacha fringe belongs only to the Sapa Inca), sandals, staff; ayllu elders in long grey wool robes with woven sashes and earspools. Women in straight floor-length anacu gowns in purple, black or cream with a tocapu hem and a lliclla pinned by twin silver tupu. Brides in red-and-cream cumbi anacu, twin silver tupu, a flat-folded cream head cloth, one sprig of red kantuta; grooms in a cream tunic-coat, red yacolla, wrapped trousers and sandals. Night out: black knit tunic-dresses with metallic tocapu squares, short capes, boots.

## World grammar (world_block — architecture, materials, signage, street furniture)

WORLD: the Inca are guests of the mountain: peaks and ridgelines untouched; cities fill valley floors, lesser hills carry farm terraces and long low stone rows along the contours. Towers: sky kancha towers of 6 to 20 storeys, broad square blocks of fitted grey stone about half as wide as tall, walls vertical from the street to a flat roof garden, polygonal pillowed andesite on the lowest two floors, rows of deep trapezoid windows on every floor, open courts with trees cut into the facades every few floors, some upper floors in ochre or rust clay plaster. Roofs are flat: planted, or a flat matte bronze roof plate behind a parapet (never pitched, gabled, hipped, thatched or tiled); heritage qollqa rows alone keep low straw thatch, new qollqa have flat bronze roof plates. The puma core keeps two storeys. Lintels and corbels, never round arches. Never gold roofs, clay tiles, pagodas, domes, spires or crosses; the chakana is the only emblem. One sacred zone per city, matte bronze with one thin gold band; the ushnu is a knee-high dais in a plaza. Coast: adobe and rammed earth; Titicaca: Aymara stone and totora. Signs: plain glowing panels or tocapu squares. NO TEXT RULE: no letters, numbers, characters, logos or flags. Full grammar: canon/inca/city_kit.md.

## Tocapu rule

Tocapu are separate square cells, each a different motif, in bands of 6 to 8; never a Greek-key meander or spiral.

## Ornament

Tocapu: SEPARATE square cells, each a different geometric motif, in bands of 6-8; black-and-white checkerboard (uncu) motif; palette red, wine, ochre-gold (matte), brown, black, cream, navy, green, purple. NEVER a continuous meander.

The code-drawn reference sheet is `canon/inca/ornament_ref.png` (hosted copy: see prompts/ornament_ref_urls.json). Attach it to EVERY render as a reference image, together with the everyday wardrobe sheet. Prompt sentence used: "Reference image 1 is the wardrobe sheet: dress people from it, copy clothing only. Reference image 2 is the ornament sheet: it governs locally made ornament only; imported and plain items carry none, and foreign residents and guests wear their own patterns, never these motifs." (amended 1 Nov 2026: the sheet governs Inca-made ornament only; it used to say "every pattern", which put tocapu on foreigners and imports.)

## Script and signage (tocapu and quipu; added 25 Oct 2026)

Board: `canon/inca/script_board.png` (3840x2160, code-drawn by `scripts/script_boards/inca.py`); inventory and rules: `canon/inca/script_spec.json`; transparent sign PNGs: `canon/inca/glyphs/`.
- **Two systems, both from real Inca practice.** Tocapu squares are **ideograms** (one square = one word; a closed official set of 24, not an alphabet; no proven phonetic reading exists, so none is invented). The **quipu** is the number and ledger system. No Latin letters and no Arabic digits in-world.
- **24 signs in four groups:** state and place (T01 chakana = the state, T02 QOSQO navel = centre / you are here, T03-T06 the four suyu quarters, which double as transit line colours navy, green, red, ochre); movement (road, rail, cable, interchange, door, PURIY = go, the only sign that rotates); services (storehouse, market, food, water, health, lodging); record, sacred and safety (KHIPU, learning, INTI = the sacred zone, APU = protected mountain, guard, caution). Twelve reuse ornament_ref cells; twelve are 2035 coinages in the same woven grammar. Every sign differs by silhouette, not only colour; health is never a cross.
- **Bands:** ornament bands (dress, livery, architecture) 6-8 cells, all different, never a meander; message bands (signs, screens, packs) 1-4 cells read left to right as WHAT, WHERE, WHICH WAY, then an optional knot numeral. The full black-and-white checkerboard stays honour dress, never a sign.
- **Quipu:** main cord, pendants (down), top cords (up, = sums), subsidiaries; decimal places with units farthest from the main cord; single knots for tens and up, long knots (2-9 turns) and the figure-eight (1) for units, an empty place = 0. Colour = category (cream people, green crops, ochre metals and energy, red labour and defence, navy water, tan herds, brown earth and the inside of the mountain, purple ritual, wine freight, black time). Worked example: 3,705 + 1,021 = top cord 4,726.
- **Knot numerals** are the only numerals on screens, signs, livery and packs (places stacked top to bottom, knots grouped in fives, zero = open ring).
- **The Great Quipu** console shows accounts as glowing pendants with live top-cord sums; brown cords for the inside of the mountain are dashed and unknotted (consent withheld) — the episode's tension in one picture.
- **Second language:** Chinese, smaller (max 40% of the cell height), always under a tocapu band, never alone; only at hubs, ports, borders, hospitals and on export packs. Shown on the board as a labelled example only.
- **Renders stay text-free.** Prompts say: "Signs are plain glowing panels or black-framed bands of separate square tocapu cells, each cell a different flat geometric motif; numbers appear only as short knotted cords." Exact signs are composited in code from `canon/inca/glyphs/`; never on clothing, faces or crowds. Bible captions stay English (scripts/caption.py) and may lead with the matching glyph.

## The Great Quipu (AI ledger panel, 25 Oct 2026)

Reasoning and panel list: `canon/inca/ai_tension.md`. Job: `work/r40/jobs.json` (`inc_ai_grid`), captions `work/r40/caption.json`. Not rendered yet.

- **No body, no face:** the Great Quipu appears only as cords: the light sculpture in its hall, pendants on screens, real wool cords people knot. Never a humanoid robot, avatar, face or hologram; never a deity.
- **Knot-giver rule (2035 law; Runa Simi name left to a Quechua consultant):** the Quipu may only sum knots a person ties (ayllu quipucamayoc, storehouse keeper, household); it never ties its own. Remote sensing of a mountain's inside ("counting, not touching") is the open case.
- **Consent on the cord:** brown cords for the inside of the mountain stay dashed and unknotted until an apu consent ceremony; consent knots one bounded count (place, quota, years) as one ochre knot. Unknotted is not zero (zero = open ring on a knotted cord).
- **Hall:** a tall hall cut into a lesser hill at the valley edge (never the sacred zone, a tower or a ridge); polygonal andesite, trapezoidal niches, racks in perforated matte bronze cases on andesite plinths, a glowing main cord with fibre-optic pendants above. Free-air cooled, no drinking or glacier water; waste heat to terrace greenhouses.
- **Operators and devices:** quipucamayoc in indigo tunics on stone benches knot wool on glowing bronze rails; no office chairs, desktop monitors, keyboards or laptops. Handhelds are fold-cloths (see 'Digital life, 25 Oct 2026'); payment by a knotted cord bracelet; households have a bronze-bar cord reader in a kitchen niche. Rigid phone slabs and flat TVs are banned.
- **Survey and protest:** survey crews (navy workwear, soft caps) lay bronze muon/seismic sensor cases at a peak's foot, carried by llamas, after an offering; nothing dug, no rigs. Protest = undyed brown unknotted cords tied to the hall's gate plus an apacheta cairn with coca; no banners.

## Religion and governance (expert panel, 25 Oct 2026)

Reasoning, offices table and panel lists: `canon/inca/religion_governance.md`. Jobs: `work/r48/jobs.json` (`inc_rel_grid`, `inc_gov_grid`), captions `work/r48/caption.json`. Not rendered yet. Items marked invented are 2035 fiction derived from the 1532 divergence; Runa Simi names are left to a Quechua consultant.

- **Root problem is succession** (Huascar against Atahualpa). **Cajamarca settlement, 1533 (invented):** the Panaca Council (the royal descent houses, about 36 by 2035) chooses each Sapa Inca from the royal ayllus. The mallqui were never seized, the ceques never effaced, and there was no colonial Potosi mit'a.
- **Sapa Inca** (head of state for life, title "son of the Sun"): opens the year at Inti Raymi; gives assent to laws and treaties by tying the final knot; may return a law once; appoints the Willaq Umu with Council confirmation; receives envoys. Holds no command, no property, no vote and no say over an apu's consent. Fixed look: grey-haired, earspools, red mascaypacha fringe on a woven llautu, two upright black-and-white qorikenke feathers, tocapu tunic, seated on a low stone tiana; audiences behind a sheer cloth held by attendants; visitors barefoot (both attested). Never a crown, throne or gold.
- **Panaca Council** (invented chamber): chooses the Sapa Inca, keeps the royal mallqui, may delay a law one year. The dead kings' estates (split inheritance) are public trusts.
- **Council of the Four Quarters** (elected chamber, invented on the attested four-suyu council): delegates are elected up the decimal ladder (ayllu, pachaka, waranqa, hunu, province) and sit in two facing banks (hanan and hurin), with sashes in their quarter colour (navy, green, red, ochre). It makes the laws, elects the head of government (**Inkap rantin**, "the Inca's stand-in"; a woman in 2035) and appoints the tokrikoq.
- **Ayllu**: every citizen belongs to one; in cities it is a neighbourhood corporation of a few kancha compounds. The assembly decides by consensus and elects the kuraka; the ayllu keeps its cords, ancestor room, huacas, ceque duty and mit'a roster.
- **Tokrikoq** (provincial governor): appointed for a term, never from their own province, confirmed by the kurakas. **Tukuyrikuq** (audit office): checks the Great Quipu against the wool. Census: households knot year-round, and every ten years the ayllu cords come to Qosqo for a knot-by-knot audit. **The wool prevails** over the machine.
- **Law** (invented): statutes are pendants on the Law Cord in the Council chamber and are recited aloud; courts cite by cord and knot. Three tiers of court, always three judges, in grey robes on low stone stools; no wigs, gavels or Western bench. Penalties are restitution and extra mit'a turns; the death penalty is abolished.
- **Mit'a** (invented public service on an attested base): every adult 18-60 owes about 30 days a year, served in their own trade or on public works, with one year-long turn at 18. New parents, carers, the sick and people over 60 are exempt and credited. The state feeds and lodges people on turn. Each turn is a red knot tied by the ayllu quipucamayoc, never by the Quipu.
- **Treaties**: the Southern Nations (Mapuche) and the Amazon Nations sign on one shared cord, each party tying its own knots, and exchange cumbi cloth. Mapuche envoys wear black küpam, a silver trapelakucha and a trarilonko; the striped makuñ poncho is worn by Mapuche men only, never by Inca people. Amazon envoys wear the brown Ashaninka cushma. **Broadcast**: a pututu conch opens every national address; plaza screens show the Sapa Inca's face with sound during a national address only, never another face, no text (ruling 1 Nov 2026).
- **One sacred zone, clarified**: the Qorikancha is the only temple precinct. Huacas (stones, springs, places on the ceques), ayllu ancestor rooms, terrace burial niches and the plaza ushnu are not temples and do not break the rule. No new temples. Foreign faiths are practised only in Rimaq's trade quarter.
- **Priests**: the Willaq Umu presides over the Qorikancha and the calendar, with no seat in the Council. Sun priests wear long plain cream robes with one red hem band and short hair (invented vestment). Huacacamayoc (ayllu huaca keepers) make despachos and read coca.
- **Mallqui**: royal mallqui sit in the panaca houses; ayllu founders in the ancestor room. They are consulted (through coca reading) before marriage, land decisions and apu consent votes. **They are only ever shown as seated bundles wrapped in tocapu cloth, with no face or body.**
- **Ceques**: the 41 lines (Cobo; 328 huacas) are extended to the valley rim and marked by a straight line of bronze studs in the paving. The **ceque easement** (invented) means nothing is built across a line: towers leave gaps and several sightline avenues follow major ceques. The assigned ayllu sweeps its line.
- **Rites**: coca k'intu (three leaves, blown toward the apu); despacho as a burned cloth bundle (coca, maize, seeds, mullu shell, wool, llama fat; cloth, not paper) before any lesser hill is cut; rutuchikuy (first haircut and naming, then the child's first cream knot at the cord reader); Inti Raymi chicha libation by the Sapa Inca into the ushnu basin; funerals in black, with the seated bundle carried to sealed terrace niches and the dead person's cord laid with them. Only founders and royals stay unsealed as mallqui.
- **Qoyllur Rit'i** (invented pre-Christian form): pilgrimage to the Sinakara glacier under Apu Ausangate, timed by the Pleiades. Ukuku dancers in shaggy dark fringe robes (no masks or whips in renders) guard a cairn line; the ice is never walked on or cut. No crosses.
- **Calendar**: twelve moons corrected at the ushnu and by sukanka pillars on lesser hills (never ridgelines). Festivals: Inti Raymi (June), Qhapaq Raymi (December), Situa (September, a city cleaning and public-health day), Aymoray (May). Capacocha ended long ago and is never shown; no animal is killed on screen.
- **Calendar board conventions (31 Oct 2026, keeper):** the in-world year is read from Inti Raymi (June solstice moon) to Aymuray, so calendar boards start at the June column; both solstices are drawn as the sunrise between a sukanka pair. Moon names use the normalised table in `canon/inca/atlas_factboard.md` (Aymuray, Aya Marq'ay, Quya Raymi (Situwa)); festival names keep the chroniclers' spelling (Aymoray, Aya Marcay, Situa); both stay with the Quechua consultant. Chusaq Plaza is drawn across the Aya Marq'ay / Qhapaq Raymi boundary (canon: the November-December moon), never on a numbered day. Knots carry all in-world numbers; Gregorian months only on a grey reader-key row. Board: `scripts/script_boards/calendar_inca.py`; divergence cord timeline: `scripts/script_boards/divergence_inca.py` (dates from `docs/canon/inca-timeline.md`).

## Economy and interiors (expert panel, 25 Oct 2026)

Reasoning and panel lists: `canon/inca/economy_interiors.md`. Jobs: `work/r61/jobs.json` (`inc_eco_grid`, `inc_int_grid`), captions `work/r61/caption.json`. Not rendered yet. Items marked invented are 2035 fiction; Runa Simi names are left to a Quechua consultant.

- **No coin, no cash, no bank money, no interest; it is credit, not money (invented on Murra's labour-tax, storehouse and ayni economy).** The unit of account is the **labour day** (invented), counted in knots. Four spheres: the **floor allotment** by right (staples, a kancha home, water, transit, health, school, everyday cloth; drawn at the ayllu qollqa depot; cream pendant, verso = allotment); the **full allotment** (durables, devices, travel, festival goods), unlocked when the household's red mit'a pendant is complete (exempt people count as complete); **day credit**, one red knot per day worked in a trade, tied by the workplace keeper (recto = intake), which buys what is not allotted (market goods, crafts, private meals, the club, lessons); **ayni** between households, repaid in kind, knotted by the household that was helped.
- **Four limits (invented):** no lending or interest (debt only up to an ayllu-set limit); day credit above about 90 days is squared to the ayllu storehouse at Aymoray (demurrage); it cannot buy land, homes, staples or another person's hired labour (workshops are ayllu or state houses); citizens only.
- **Prices (invented):** the Council of the Four Quarters approves the allotment table each Aymoray from the Great Quipu's count. Market prices are haggled in days and hours with the **yapa** handful (attested custom). The Quipu nets debts overnight but ties no knot; the buyer ties every trade knot. Known weakness, kept as a story lever: **grey swaps** of allotted goods, which is why the storehouse ministry backs a fuller count.
- **Payment gesture (invented):** a braided wool cord bracelet with bronze beads (one is a sensor bead). Between people: inner wrists pressed together, buyer's thumb presses a bead (= the buyer ties the knot). With institutions: bracelet to a bronze bar or the fold-cloth. Citizens' bracelets undyed or household-coloured; foreigners' **guest cord** is wine red.
- **Storehouses:** a qollqa district on a lesser hill in every city (heritage rows thatched, new rows matte bronze), about two years of staples (chuño, quinoa, maize, ch'arki, cloth) as El Niño and drought insurance (invented quantity); low rounded pale automated carriers. **Vertical archipelago** (Murra, attested principle): each ayllu keeps farms on several floors linked by freight rail; goods move inside the ayllu without exchange as wine transit knots.
- **State dining halls (invented on Inca feasts, tambos and Peru's comedores populares):** one per district, free to anyone including foreigners and the traveller; chicha from a small jug into paired qiru; meals counted at the door bar; cooks serve mit'a turns there.
- **Foreign trade (invented on the attested Chincha merchants):** Rimaq trade houses issue the wine-red guest cord against goods or yuan, valid in the trade quarter, ports, lodging and transit and settled on exit (the FEC model). State export houses sell silver, lithium (bounded consent), copper, alpaca fibre, quinoa and chuño to China through a bilateral clearing account in **silver by weight**; silver never circulates as coin at home. Every pallet has a real cord tag (ochre metals, wine transit).
- **Interiors:** the tower unit is the **sky kancha** (stacked kancha canon made explicit): a stone court open to the sky ringed by four to six one-room houses, one entrance from the core, every door facing the court, no corridors. Andesite lower courses, clay plaster in red or ochre bands, trapezoidal doors, windows and niches, flat lintels, rope-lashed beams, stone pegs, woven mats. Furniture is low (tiana stools, built-in benches, low tables, mats); cloth is stored folded in niches. Kitchen: clay q'oncha on electric elements (no flame), batan grinding stone, cuy pen, cord-reader niche. Sleeping: stone platform with alpaca fleeces, no bed frame or wardrobe. Offices: benches, clay relief models (after Garcilaso's clay model of Cusco), fold-cloths, light cords only. Classrooms use the yupana counting board and cords. Wards: low beds, bronze drip stands, oxygen, family on a mat, nurses in pale green wrap tunics (invented), no emblem. Cavern club: carved chamber, single-block andesite bar, chicha in qiru, no bottles. The Qorikancha inner court (the one sacred zone) is a fitted-ashlar court ringed by chambers, with a matte bronze sun disc and ONE thin gold band; no other interior has a shrine. Screens are trapezoid wall panes in niches or round mirror-screens. Never sofas, office chairs, desks, desktop monitors, laptops, flat TVs, kitchen cabinets, bed frames or chandeliers.

## City atlas, chapters 1-4 (atlas panel, 25 Oct 2026)

Prose (encyclopedia entries): `canon/inca/atlas_ch1-4.md`. Fact board data: `canon/inca/atlas_factboard.md` (code-drawn,
never rendered). Jobs: `work/r86/jobs.json` (`inc_atl_above`, `inc_atl_districts`, `inc_atl_people`, `inc_atl_daynight`),
captions `work/r86/caption.json`, generator `work/r86/build_jobs.py`. Not rendered. Tags: [A] attested, **[INVENTED]**.

- **Geography [A]:** Qosqo fills the Huatanay valley, about 30 km NW-SE from Saqsaywaman (3,701 m) to the Rumiqolqa gate
  (3,100 m) and Huacarpay lake (3,030 m); datum Haukaypata 3,399 m (canon 3,400). Anta plain to the NW, the Willkamayu
  (Sacred Valley) to the north; Ausangate on the SE horizon, Salkantay to the NW; Pachatusan and Wanakawri on the rim.
- **Districts [names A, figures INVENTED]:** 12 districts in the four suyu: 1 Hanan and Hurin Qosqo (puma core, 1532 height cap)
  90,000; 2 Saqsaywaman-Qolqampata (panaca terraces, highest status) 110,000; 3 Toqokachi (Yachaywasi university) 220,000;
  4 Karmenqa (rack-railway terminus) 300,000; 5 Kayaukachi-Chakillchaka 330,000; 6 Wanchaq (state houses, main interchange)
  260,000; 7 Rimaqpampa and the Huatanay channel (market, middle-income waterfront) 330,000; 8 Larapa (working towers, densest,
  38,750/km²) 620,000; 9 Qayra (rail yards, qollqa terraces) 330,000; 10 Huancaro-Ch'oqo 400,000; 11 Tipon-Saylla 480,000;
  12 Huacarpay-Rumiqolqa (edge) 530,000. Totals 4,000,000 on 160 km² of district land (statistical areas, 150 km² of it built; ruling 1 Nov 2026) = 25,000/km²; capital district 900 km²
  (protected apu slopes 440, farmland 230, parks and wetland 40, works 30). About 1,600 urban ayllu.
- **Urban rules [INVENTED]:** no building above the 3,750 m terrace line or on any ridgeline; no light on any apu at night;
  the puma core keeps its 1532 heights; homes are allotted, so no property market or informal settlement; status shows as
  floor space and garden (22 m² a person in Larapa, 60 in Qolqampata), never height; ayllu farmland cannot be built on.
- **Transport [INVENTED]:** Wanchaq interchange joins the four trunk lines in suyu colours (navy, green, red, ochre); the
  valley rail line (35 km, 18 stations; 32 km corrected to the real valley 31 Oct 2026) and 140 km of trams run the floor; 9 gondola lines (42 km) climb to the terrace
  districts; the navy Chinchaysuyu line crosses the NW rim on a rack beside the Qhapaq Nan [A] road; state electric
  coaches, no private cars. Trip shares per 1,000: walk 350, tram 260, valley rail 120, gondola 90, cycle 70, coach 50,
  hired trike 30, rack and inclines 30.
- **People [INVENTED on A dress]:** median age 36, life expectancy 79, fertility 1.7, 96 men per 100 women. Home languages per
  1,000: Runa Simi 820, Aymara 55, Kichwa 30, Chinese 25, Amazonian 22, Muchik 15 (survives here), Spanish 8, Mapudungun 8,
  Philippine 5, others 12. **Qosqo is Spanish-free in public life**: Spanish is never on signs or in schools, only the home
  language of residents from Mexico and New Granada. Regional dress: Mapuche kupam, trapelakucha, trarilonko; Kichwa men's
  single long braid; coastal undyed native cotton and red mullu; Aymara awayu and tasselled braids, ear-flap chullo (no
  bowler or pollera); Asháninka cushma with achiote lines; Chinese and Filipino (barong) visitors with the wine-red guest
  cord; panaca nobles with large earspools.
- **Day and night [INVENTED]:** dry-season August (moon Chakra Yapuy [A]): frost at dawn, harsh noon sun (UV 14), dusty
  afternoon wind; the evening rush is the gondola rush to the terrace districts; street lamps dimmed after midnight so the
  Mayu (Milky Way) and the dark-cloud llama Yacana [A] can be seen; unarmed ayllu night wardens in navy with hand lamps.
- **Fact board numerals [INVENTED convention on A words]:** knot numerals with an open-ring zero; figures of 100,000 or more
  are drawn as a count of hunu (10,000) with a black hunu tag; shares are counted per waranqa (1,000); no fractions or
  negatives (sub-zero values tied verso). Climate by moon (Guaman Poma's names) from Cusco normals +0.6 °C highs, +1.0 °C lows.

## City atlas, chapters 5-7 (atlas panel, 25 Oct 2026)

Prose (encyclopedia entries): `canon/inca/atlas_ch5-7.md`. Jobs: `work/r94/jobs.json` (`inc_atl_transport`,
`inc_atl_seasons`, `inc_atl_tourists`), captions `work/r94/caption.json`, generator `work/r94/build_jobs.py`. Not rendered.
Tags: [A] attested, **[INVENTED]**.

- **Transport [INVENTED on A technology]:** transit is part of the floor allotment (no fares; foreigners ride on the guest
  cord); line colours navy Chinchaysuyu, green Antisuyu, red Qullasuyu, ochre Kuntisuyu; lines tunnel under passes and
  ridgelines, stations stay below the 3,750 m terrace line, a gondola line ends at a terrace station and never reaches a ridge.
  The navy rack line has a mid-slope rim halt with stepped carriages; freight ropeways lift staples from Qayra to the qollqa
  (150 per 1,000 tonnes); chasqui relay halls hand parcels runner to runner, drones fly the last leg to the terraces from
  stone pads; Titicaca solar catamarans at Chukiwitu (Lupaqa chullpa towers [A] above the town); high airships moor at
  stone masts outside the cities and never fly directly over a snow peak (thin air = less lift [A]); Rimaq port hall issues
  the guest cord; trams are stop-charged with no overhead wires (keeps the views of the apu clear) and run all night about
  every 20 minutes; Wanchaq concourse is one long andesite hall open at both ends.
- **Seasons [A climate, INVENTED customs]:** two seasons, ch'irau (dry, May-September, frost, coldest in June) and puquy
  (rains, November-March, 81 % of 733 mm, afternoon hail storms); October and April are turning months. Qoyllur Rit'i is
  dated by the June Pleiades [A practice, Orlove 2000], ice never cut; Inti Raymi dawn crowd on the Saqsaywaman lawn while the
  Sapa Inca waits in Haukaypata; potato sowing September-October with the chakitaqlla [A], timed by the Pleiades; the
  glacier melt peaks October-December, ayllu water keepers read bronze gauges at the meltwater lakes and the retreat is
  counted yearly; Pukllay, the rain-season play, at the full moon of Hatun Puquy (February) with water and petals, no
  Christian layer; Tipón's terraces are still farmed by their ayllu (recurring place); the maize harvest closes at Aymoray.
- **Tourism [INVENTED]:** most visitors are citizens (travel is in the full allotment), then Mapuche and Amazon Nations
  visitors, then Mexico, New Granada, Brazil, the Philippines, Polynesia and China (vary them; China one among several).
  Ayllu guest houses (heirs of the tambo [A]) welcome guests with muña tea for the altitude; licensed guides from the
  transit-house ayllu carry a short staff with a cream cord on which they knot their group's size (no flag or umbrella);
  visitors see the Qorikancha only from its terraced gardens, which grow real maize where the chroniclers' gold garden
  stood; Moray is a living crop station; highlanders take sea holidays at Rimaq in the coastal summer (December-March);
  school groups from all four quarters make one journey to the navel; a rack tour line runs from the northern rim down to
  Pisaq in the Willkamayu valley. Polynesian dress and statehood are not yet defined (plain printed wraps only).
- **Prompt wording (after r86 QA):** atlas prompts write towers with flat roof gardens or very low dark bronze roofs and
  ban hipped or tiled roofs, because "low thatch-shaped" still rendered steep hipped caps; garment tocapu are "a few LARGE
  separate square cells, never letter-like marks", because small bands rendered as pseudo-text. The world_block above still
  said "steep thatch-shaped roofs"; RECONCILED 25 Oct (world_block and spec.json now flat or very low bronze).

## Atlas chapters 8-11: health, rural life, defence, leisure (atlas panel, 25 Oct 2026)

Prose (encyclopedia entries): `canon/inca/leftovers.md`. Jobs: `work/r109/jobs.json` (`inc_lea_health`, `inc_lea_rural`,
`inc_lea_defence`, `inc_lea_leisure`), captions `work/r109/caption.json`, generator `work/r109/build_jobs.py`. Not rendered.
Tags: [A] attested, **[INVENTED]**. Runa Simi names of invented institutions are left to a Quechua consultant.

- **Health [INVENTED on A]:** care is in the floor allotment and free to guests too; no cross or plus mark anywhere, no wall
  emblem in clinics; nurses and pharmacists in plain pale green wrap tunics; families stay at the bedside on mats [A].
  Neurosurgery is presented as heir to Andean trepanation [A, Inca-era survival ~75-83 %] with a tumi-shaped ceremonial
  scalpel; renders show a draped head, never blood or a wound. State pharmacies dispense coca, muña and cinchona bark (free, in the floor allotment) beside
  modern drugs, many run by Kallawaya-descended herbalists [A healers]. Altitude clinic with oxygen beside the Karmenqa
  terminus. Most births in ayllu birth houses, upright with a rope [A practice], midwife with a Pinard horn.
  **Memorial of the epidemics:** a long andesite wall hung with cream cords (cream = people), one per province and
  epidemic, knotted with the dead counted by the census keepers; smallpox c. 1525-27 [A, before the divergence] and later
  epidemics through trade with the northern colonies (dates to the timeline team).
- **Schooling [INVENTED on A]:** every ayllu runs a primary yachay wasi (sky kancha court with a school garden); teaching in
  Runa Simi, Chinese from 12; universal cord literacy (teenagers tie and read khipu, after Garcilaso's four-year royal
  curriculum [A]); the Yachaywasi university tests polygonal andesite walls on a shake table (Inca walls stood in the 1650
  and 1950 Cusco earthquakes [A]) and sets the tower building rules.
- **Rural [INVENTED on A]:** herds are camelids; renders show no sheep, cattle or horses (Old World livestock arrived late
  and stays rare in the highlands); no tractors on terraces; household ear tassels [A]; motor-assisted chakitaqlla for
  maize sowing in the Willkamayu (Aug-Sep); Moray crop station seen from the bowl floor (bronze sensor posts, cord tags);
  Tipón water keeper with bronze sluices, turns tied on a navy cord; waru waru never abandoned [A fields]; regional potato
  seed banks in hillside qollqa (~4,000 native varieties [A]); annual shearing, fibre sorted by natural colour [A];
  herd-marking festival with ear tassels and chicha, no animal killed, on its own moon; one-room puna schools with fold-cloths
   and an electric school coach.
- **Defence [INVENTED]:** a small defence-only professional force, a coast guard and a drone-defence corps; treaty
  neighbours (Southern Nations, Amazon Nations); peacetime work is mostly civil protection; the year-long mit'a turn at 18
  may be served in the forces or civil protection. Service dress: charcoal wool wrap jacket, red shoulder cord (red =
  labour and defence), tapered trousers, boots, dark soft cap; no flags, medals, badges with marks or weapons on show.
  Honour guard (a mit'a turn): black-and-white checkerboard uncu with red yoke [A], llautu, bronze star-headed mace [A].
  Defence House on a low spur above Wanchaq behind three zigzag walls (echo of Saqsaywaman [A]); planning on clay relief
  models [A practice]; hydrofoil coast guard at Rimaq guarding the Humboldt fishery to 200 nm [A claim, 1947/1952];
  joint Inca-Mapuche post on the Maule bridge; drone defence chiefly catches unlicensed survey drones over the apu (ties to
  the Great Quipu tension); veterans' day at Haukaypata in Aya Marcay, the November moon of the dead [A], with red service
  cords; mountain rescue only below the snow line (climbing helmets allowed for rescue teams only); earthquake drills twice
  a year, the pututu as the signal, wardens count residents by a cord roll.
- **Sport, music, objects [INVENTED on A]:** instruments are panpipes (ira and arka [A]), quena, drums, conch and
  electronics; no strings or brass in state, ritual and ayllu music (amended 1 Nov 2026: Mexican, New Granadan and Filipino string and brass bands play in Rimaq's quarters, and Qosqo youth break the closure in a cavern-club string underground with Ryukyu sanshin and small Inca-made three-string instruments, the 2035 scandal). National sport: the chasqui relay with a
  knotted-cord baton (the 82,000-seat Larapa National Stadium, city league and the finish of the four-quarters race on the royal roads; venues in "Sport venues" below, 1 Nov 2026); dry-season marathon over
  La Raya pass (4,335 m [A]) on the Qhapaq Ñan; pichca at home with a five-sided die; ayllu dances (taki [A]) in occasion
  dress; wool-lined studios with bronze faders, no computer screens; Runa Simi radio, news opened by the pututu.
  Everyday kit: bracelet (pays wrist to wrist), **cord key** with a bronze tag (opens the household door), chuspa with coca,
  woven shoulder school bag (never a backpack), fold-cloth, silver tupu; no wallet, keys or coin.

## Canon changes made by the expert panels (binding)

- World: matte bronze never gold; gold only as one thin band on the single sacred zone (historic Qorikancha inner-wall plating allowed in pre-1900 panels).
- World: no clay tile and no round arches anywhere; lintels, corbels and trapezoids only.
- World (31 Oct 2026, city kit, supersedes the next line's wording): towers are broad square blocks with vertical walls, open courts cut into the facades and flat roofs; 'stacked', 'battered', 'terrace gardens on setbacks' and 'very low bronze lid' are withdrawn from prompts (they drew tapering, stepped and pyramid-capped towers); the 2035 core roofs are flat; new qollqa have flat bronze roof plates; hillsides are always described (contour rows, farm terraces, bare upper slopes). canon/inca/city_kit.md.
- World: tower typology fixed to the city anchor (stacked kancha compounds, battered walls, flat roof gardens or a flat/very low matte bronze lid (steep straw thatch only on heritage buildings and pre-1900 panels)); stepped wedding-cake, pyramid, pagoda, hipped/flared caps, domes and spires banned.
- World: masonry is polygonal pillowed andesite with sunken joints, not a grid of square tiles; trapezoidal window heads at least on lower floors.
- World: qollqa rule: heritage rows keep straw thatch, new 2035 qollqa get matte bronze roofs.
- World: ushnu stands in a plaza (as in Haukaypata) or on a lesser hill, never on a ridgeline.
- World: no crosses of any kind; the stepped chakana is the only emblem (state emblem on historic buildings such as the 1950s hospital; 2035 clinics carry none).
- World: regional architecture: coast (Rimaq) in adobe and rammed earth with Chimú-derived friezes; Titicaca (Chukiwitu) Aymara stone, chullpa towers, totora; Kitu equatorial, wetter and greener, Cañari heritage.
- World: coast (Rimaq) roofs are flat roof terraces with solar shade canopies (rainless desert); the highland roof is a flat or very low bronze lid (steep thatch is heritage only) and never appears on the coast. Coastal friezes are Chimu-derived reliefs cut into the clay (diamond lattice, stepped waves, fish and seabird rows) in the wall colour; painted tocapu only on livery. (25 Oct, r25 grading)
- Ornament: tocapu are separate motif squares (ornament_ref.png); every Greek-key or spiral meander is a defect. Black-and-white checkerboard uncu reserved for honour/military dress.
- People: city crews wear soft caps or go bareheaded; lamp helmets only for tunnellers and miners.
- People: knitted chullo with ear flaps added for cold and rural looks; brimmed, bowler or Spanish hats never.
- People: crowds must show varied faces, ages and builds; no clone pairs.
- Occasions: wedding uses one kantuta sprig (no bouquet), a flat-folded ñañaca (no wimple or veil), groom in wrapped trousers and sandals (no suit trousers or oxfords).
- Occasions: Inti Raymi celebrants wear a llautu headband, no crown; the red mascaypacha fringe and qorikenke feathers belong only to the Sapa Inca.
- Historic dress: the aksu/anacu is a sleeveless wrapped rectangle pinned at both shoulders with tupus and belted with a chumpi; the unku is sleeveless and knee-length (no mandarin collar or frog clasps); first trousers are narrow wrapped leggings or knee trousers, not balloon pantaloons.
- Timeline: the first mountain railway is the 1860s, not the 1800s.
- Food: no tomatoes, apples, limes or bell peppers in heritage panels (storehouse, pachamanca, chuño, chicha house, lake fish), where ají amarillo or rocoto is the only pepper (amended 1 Nov 2026: a renderer guard, not an absence; tomato and bell pepper came by the Acapulco route and limes by Manila, so they belong in Rimaq-Chinese, Filipino, Mexican and street-hybrid kitchens and in Rimaq ceviche); the urpu is carried on the back by a rope through its two low handles and chicha is served from a small jug into a pair of qiru; coca leaf appears (storehouse bales, k'intu).
- Captions: all captions are drawn in code; every render is text-free, timelines included.
- Script and signage: tocapu are a 24-sign ideogram set and the quipu the number system (canon/inca/script_board.png, script_spec.json); in-world numerals are knot numerals only; message bands 1-4 cells, ornament bands 6-8; Chinese second line smaller and never alone; renders stay text-free and exact signs are composited in code. (25 Oct, script board)
- Great Quipu: no body or face (cords only); knot-giver rule (it sums only human-tied knots); brown inside-the-mountain cords dashed and unknotted until a bounded consent (one ochre knot); hall carved in a lesser hill with bronze-cased racks; no office kit, helmets only for tunnellers, no rigs at a peak's foot. (25 Oct, AI ledger panel; canon/inca/ai_tension.md)
- Religion and governance: Sapa Inca as a chosen sacred head of state who assents by the final knot (no crown, throne or gold); Panaca Council, Council of the Four Quarters (hanan/hurin banks, suyu-colour sashes), Inkap rantin, ayllu, outsider tokrikoq, tukuyrikuq audit ("the wool prevails"); law and treaties as tied cords; mit'a as a ~30-day yearly public service recorded in red knots; one sacred zone clarified (huacas, ancestor rooms, burial niches, ushnu are not temples); mallqui shown only wrapped; ceque easement with bronze-stud lines; Qoyllur Rit'i without a Christian layer, ice never cut; sun-disc pectorals matte bronze (occasion_block updated). (25 Oct, religion and governance panel; canon/inca/religion_governance.md)
- Economy and interiors: no coin or cash; credit, not money, counted in labour days (floor allotment by right, full allotment on completed mit'a, day credit for trade work, ayni in kind); four limits (no interest, squared at Aymoray above ~90 days, not for land, homes, staples or hiring, citizens only); wrist-to-wrist bracelet payment, buyer presses the bead; wine-red guest cord for foreigners; silver-weight clearing with China; qollqa districts on lesser hills; free state dining halls; sky kancha interiors with low furniture, niches, stone pegs, q'oncha on electric elements; no office or Western home kit; nurses in pale green, no emblem in wards. (25 Oct, economy and interiors panel; canon/inca/economy_interiors.md)
- City atlas, chapters 1-4: 12 districts in the four suyu with fixed populations, areas and densities (4 million on 160 km² built-up, 25,000/km²; capital district 900 km²); Wanchaq interchange is the main hub with four trunk lines in suyu colours; the navy line crosses the NW rim by rack beside the Qhapaq Ñan; nothing built above the 3,750 m terrace line, no light on any apu; the puma core keeps its 1532 heights; status = floor space and garden, never height; Spanish-free public life (Spanish only as a home language of Mexican and New Granadan residents); demography, languages, mode shares, climate by moon and elevations as on the fact board [INVENTED]. (25 Oct, atlas panel; canon/inca/atlas_ch1-4.md, canon/inca/atlas_factboard.md)
- City atlas, chapters 5-7: transit in the floor allotment, suyu line colours, lines tunnel under passes and stations stay below the 3,750 m line; rack rim halt, qollqa ropeways, chasqui relay halls with drone last leg, Titicaca catamarans, airships that never overfly a snow peak, stop-charged trams without wires; two seasons (ch'irau, puquy) with Qoyllur Rit'i dated by the June Pleiades, Pukllay at the Hatun Puquy full moon, glacier water keepers, Tipón farmed by its ayllu; tourism by allotment, ayllu guest houses with muña tea, guides with a knotted cord staff, the Qorikancha seen only from its maize garden, Moray crop station, Rimaq sea holidays, a Pisaq rack tour line, visitors from Mexico, New Granada, Brazil, the Philippines, Polynesia and China [INVENTED]. (25 Oct, atlas panel; canon/inca/atlas_ch5-7.md)
- Atlas chapters 8-11 (health, rural, defence, leisure): no cross or plus mark in any clinic, staff in pale green; trepanation-heir neurosurgery shown without blood; state herbal pharmacies (coca, muña, cinchona); ayllu birth houses (upright birth); epidemic memorial of cream cords; ayllu schools in sky kancha courts and universal cord literacy; camelid herds only in renders (no sheep, cattle or horses), no tractors, motor-assisted chakitaqlla, regional potato seed banks, herd-marking without killing; defence-only forces in charcoal wool with a red shoulder cord, checkerboard honour guard with bronze star-headed maces, no flags, medals or weapons on show, climbing helmets for rescue teams only, rescue only below the snow line, joint Maule border post; no string or brass instruments in state, ritual or ayllu music (youth string underground allowed, 1 Nov 2026), chasqui relay as the national sport, cord key for doors [INVENTED]. (25 Oct, atlas panel; canon/inca/leftovers.md)

## Canon issues found in earlier canon sheets (do NOT reintroduce)

- Occasions sheet, WEDDING: white Western-style lace gown, white veil and a rose bouquet; only the red lliclla and twin tupu are Andean. Do not propagate: bride wears red-and-cream cumbi anacu, twin silver tupu, folded cream head cloth, a sprig of kantuta.
- Occasions sheet, FORMAL: the red mantle over the black tunic reads as a poncho/cape; propagate only as a yacolla knotted on one shoulder.
- Occasions sheet, EVENING: strapless corseted satin ball gown with a train is a Western silhouette; keep only the tocapu hem and twin tupu, on a straight anacu-cut gown.
- Occasions sheet, ENVOY TO CHINA: the camel wrap robe with a side frog-clasp reads as Chinese/Japanese, not Andean; acceptable only for a diplomat, never for crowds.
- Occasions sheet: the 'INIGHT OUT' caption typo must be corrected to 'NIGHT OUT' in code.
- Everyday sheet is sound and is the canon; only the storehouse keeper wears a tunic (with trousers), so tunic-and-mantle must not spread to ordinary men.
- Street grid (CANON_street): Latin-letter 'QOSQO' sign and Chinese characters on the school wall break the NO TEXT RULE; red Spanish clay-tile roofs and real colonial Cusco behind the courier and terrace lunch; a man in a Western suit at the train; courier in an archaic tunic and sandals; the round storehouses keep real straw thatch. Do not propagate.
- Architecture sheet (CANON_arch35): gold-clad roofs on HOUSING and TRANSIT HUB and the gold pyramid in the anchor violate 'no gold buildings' (matte bronze only); vertical banners with Chinese characters violate the NO TEXT RULE; COUNCIL and MARKET roofs read as rusty pitched barn roofs.
- Current anchor: gold pyramid temple and gilded roofs, Chinese-character banners, a ridge-top antenna compound on the right hill, a construction crane, and pagoda/Mesoamerican-like stepped towers. Wardrobe in it is close to canon and can be kept.
- Everyday sheet: the office man's chest band (and others) is a running Greek-key/spiral meander, not tocapu; this has propagated into every r10 grid. Tocapu are separate squares each with its own motif.

## Current Visual Bible images (what is approved now)

| Slot | Source | Notes |
|---|---|---|
| City anchor | render id `ef95a8b2-d488-456f-820d-3bd5cf785f51` | |
| Architecture timeline part 1 | render id `fb33c1bb-0284-4ab3-b995-f28c07913dfa` | |
| Architecture timeline part 2 | render id `db5c5218-7db0-4cf7-a54d-1bd528fc8bf9` | |
| Architecture 2035 by building type | render id `1b146225-7380-4337-970e-be5ba84cac0d` | |
| Wardrobe timeline part 1 | render id `be755276-71e4-49e2-9f40-ec2d70c40e58` | |
| Wardrobe timeline part 2 | render id `f38486ec-2f93-4722-b678-c62840cd01ed` | |
| Wardrobe 2035 everyday (MASTER REFERENCE) | render id `a44add20-da70-4697-9f75-9ff3272e9498` | |
| Wardrobe 2035 occasions | render id `156ad42c-0221-4a26-af85-24bc038ff1d1` | |
| 2035 in context (street grid) | composite `renders/current/inca/context.jpg` | |
| Cities | render id `74efedff-d235-4748-87bd-501100501785` | |
| Vehicles | composite `renders/current/inca/vehicles.jpg` | |
| Food | composite `renders/current/inca/food.jpg` | |

Grid captions are added in code (scripts/caption.py) from the label lists in canon/inca/fixpass.json, bible/caption_spec_*.json and canon/inca/spec.json (labels, labels_canon).

## Grades now (accuracy / evolution)

- **Anchor: A / A** — Qorikancha a long ashlar hall under a very low bronze roof (ruling 25 Oct: 'steep' withdrawn), colour-square banners, 30+ people from canon.
- **Architecture: A- / A** — No Chinese or Latin text, no gold roofs, no clay tile or crosses; timelines re-rendered.
- **Wardrobe: A- / A** — Tocapu is now separate motif squares everywhere; Andean wedding, envoy and honour uniform.
- **Cities: A- / A** — Regions now differ: green Kitu, adobe Chimú-style Rimaq, Aymara chullpas at Chukiwitu.
- **Maps: A- / A-** — Pacific-centred; North America colonised as Alleghania and Rupert's Land; regional Andes map added.
- **Vehicles: A- / A-** — Tocapu liveries, visible rack rail, five-hull freighter; gondola panel re-rendered without the gold pyramid.
- **Food: A- / A** — Coca in the storehouse, barefoot chuño trampling, no tomatoes; night grill restored.

## Open fixes and nits

- Nits: the 1950s envoy still reads as a Western overcoat; slightly tiered 2035 towers in architecture part 2.

## Still to make (expert panel, prioritised)

- **[must] The Great Quipu (AI ledger) — the world's central tension** — *Job written 25 Oct: work/r40/jobs.json `inc_ai_grid` (see "The Great Quipu").* — The tension line is 'the Great Quipu wants to count everything inside the mountain', yet no image shows the Great Quipu, its hardware, its operators or its interface. Without it there is no story engine. *Make:* 3x3 grid: Great Quipu data hall (knotted-cord light sculpture over server racks in a carved hall), quipucamayoc operators, the cord-based UI on devices, a sensor survey crew at a mountain's foot, the council debating it, a protest offering
- **[must] Traveller sheet and crossing key frame** — The Inca traveller has no images at all, while Mexica has two. The Cusco tour guide crossing at Inti Raymi dawn is the episode's opening. *Make:* Traveller turnaround (four views, our-world Cusco guide clothes, lanyard, umbrella) plus a 16:9 key frame of the Inti Raymi dawn crossing at Saqsaywaman, with the church-on-Qorikancha seen in our world vs this one
- **[must] Script and signage system (tocapu and quipu)** — *Built 25 Oct in code: canon/inca/script_board.png (see "Script and signage").* — The NO TEXT rule is enforced in every frame, but the world has never been shown how it does write. The kit lists the script board at 0, and the meander drift happened because there was no tocapu reference. *Make:* Script board: 24 tocapu motif squares as an alphabet or ideogram set, a quipu colour/knot key, and how they appear on wayfinding panels, screens, packaging and livery
- **[must] Religion and ritual: huacas, ancestors and the ceque lines** — *Job written 25 Oct: work/r48/jobs.json `inc_rel_grid` (see "Religion and governance").* — 'Mountains are sacred ancestors' is the core belief, but we see only one offering. Mallqui ancestor mummies consulted in 2035, the 41 ceque lines radiating from Qorikancha that structure the city, apu offerings and the solar calendar make the faith visible. *Make:* 3x3 grid: Qorikancha interior, an ayllu visiting a mallqui, a ceque-line marker in a street, a despacho offering to an apu, Qoyllur Rit'i glacier pilgrimage (glacier untouched), a solstice ushnu, coca k'intu, a birth or naming rite, a funeral
- **[must] Governance and law: Sapa Inca, ayllu councils, mit'a** — *Job written 25 Oct: work/r48/jobs.json `inc_gov_grid` (see "Religion and governance").* — Who rules in 2035? Is there a Sapa Inca, a constitutional monarchy, or panaca houses? How do the mit'a labour draft and the storehouse economy work as a modern state? The council panel is a single shed shot. *Make:* 3x3 grid: Sapa Inca audience (or its 2035 equivalent), an ayllu assembly, a mit'a work-turn roster, the court of law, a quipu census office, a provincial governor (tokrikoq), suyu delegates, a public broadcast, the treaty room with Mapuche/Amazon envoys
- **[should] Economy without money; storehouse credit** — *Job written 25 Oct as a 3x3: work/r61/jobs.json `inc_eco_grid` (see "Economy and interiors").* — The historical Inca state ran without coinage. That is the most radical idea available here and the films only hint at it ('barter market'). *Make:* 3x2 grid: a household drawing a storehouse allotment, a labour-credit cord device, a foreign trader exchanging at Rimaq, an export silver/lithium warehouse, a state-run restaurant, the payment gesture at a stall
- **[must] Energy, mining and the 'negotiated mountain'** — The world's ethic (never touch the peaks) collides with 2035 needs: copper, lithium (the Atacama and Uyuni flats are inside the borders), hydro and altiplano solar. This is the visual counterpart of the Great Quipu tension. *Register written 31 Oct: reviews/fixjobs_r146_inca.json (grid `mountain`).* *Make:* 3x3 grid: a lithium salar with offering cairns, an altiplano solar field, a hydro gorge, the Putuqsi mine mouth ritual, a copper refinery in a valley, a mountain-consent ceremony, a glacier-melt monitoring station, wind on the puna, a wire-saw quarry
- **[must] Regional and class diversity: four suyus, foreigners** — Every city and outfit is currently highland Qosqo. The empire was a multi-ethnic federation, and Rimaq would be full of Chinese, Polynesian and Amazonian traders. *Make:* 3x3 wardrobe: Chimú-descended coast, Aymara altiplano, Kitu north, Mapuche border, Amazonian Antisuyu migrant, a Chinese merchant in Rimaq, Inca nobility (orejones with ear spools), a rural herder, a teenager
- **[should] Rural life: herding, terraces, water** — The food sheet touches on farming, but the alpaca and llama herding economy, terrace farming at scale, Tipón-style water channels, and puna villages are what make the Andes feel real. *Make:* 3x3 grid: alpaca herd with a herder, terrace planting with chakitaqlla foot-plough (motor-assisted), a Moray-type crop lab, Tipón water channels, a waru waru raised field on the altiplano, potato seed bank, shearing, a village festival, a rural school
- **[should] Interiors: home, office, Qorikancha** — *Job written 25 Oct: work/r61/jobs.json `inc_int_grid` (see "Economy and interiors").* — Every key story scene happens indoors, yet only the 1650s archive is an interior. Kancha courtyard homes, offices and temple interiors are needed for staging. *Make:* 3x3 grid: kancha courtyard home, kitchen with a q'oncha clay stove, bedroom niches, terrace office, a storehouse-ministry desk, the Qorikancha inner court, a school classroom, a hospital ward, the cavern club bar
- **[could] Health and medicine** — Inca surgery (trepanation), coca, and the altitude make medicine distinctive; the 1950s hospital is one shot with a wrong cross. *Make:* 3x2 grid: hospital ward, neurosurgery heir to trepanation, a herbal pharmacy (coca, muña), altitude clinic, a midwife, an epidemic-memory monument
- **[should] Music, sport and leisure** — Sound and play define a culture for viewers: panpipe ensembles, pututu conch signals, harawi song, and Inca-era ball and running games. *Make:* 3x3 grid: siku panpipe band, a 2035 electronic act with quena, a stadium for chasqui relay racing, a puna marathon, a family game of pichca dice, a dance of the ayllu, a recording studio, a radio host, a night procession with pututu
- **[could] Defence and the military** — An empire that repelled Pizarro and neighbours the Mapuche must have a military. The checkerboard uniform appears only as a costume. *Make:* 3x2 grid: a Saqsaywaman-type fortress as a defence ministry, a border post with the Mapuche, a coast guard foiler, a drone-defence unit, an honour guard, a veterans' ceremony
- **[should] Media, devices and communication** — The tablet in the storehouse keeper's hand is the only device shown. What phones, screens and broadcast look like under a no-text world is unsolved. *Make:* 3x2 grid: phone UI in tocapu/quipu glyphs (no letters), a news broadcast, a chasqui-network relay tower, a public screen, a classroom device, a cord-knotted wearable
- **[must] Sport venues at real 2035 scale** — *Register written 1 Nov 2026: reviews/fixjobs_r148_inca.json (grid `venues`, plus re-renders of atlas_leisure 3, 6, 7, arch_t2 5, 7, religion 7).* — Laurent: arenas were too small and looked antique. *Make:* 3x3 grid: Larapa National Stadium from the air and at the relay finish, Wanchaq Ball Stadium in hail and at dusk, Wanchaq Arena, the velodrome, Rimaq Sea Stadium, Anta Circuit, Kitu Stadium
- **[should] Justice** — *Register written 1 Nov 2026: reviews/fixjobs_r148_inca.json (grid `justice`).* *Make:* 3x3 grid: high court, ayllu court, the Law Cord taught, ayllu wardens, road wardens, restitution, a work house, ayni repair, the open case of 2035
- **[should] The arts** — *Register written 1 Nov 2026: reviews/fixjobs_r148_inca.json (grid `arts`).* *Make:* 3x3 grid: master weaver, Rimaq silversmiths, National Siku Orchestra, a wanka on stage, picture hall, story night, Hall of the Pacific Route, Aymoray cloth fair, string underground
- **[should] Historical figures** — code-drawn figure timeline plate (no faces), to draw after `scripts/script_boards/divergence_inca.py`; data in "Historical figures" below
- **[should] Night aerial and city scale** — Nothing yet proves the 4-million figure or the puma-shaped plan. A single aerial view would. *Make:* A 16:9 aerial of the Qosqo valley at dusk: puma-shaped core, Saqsaywaman head, carved districts in lesser hills, untouched lit-up glaciers above, transit lines glowing

## Maps

- Global: `bible/maps/inca_map.jpg` (source maps/src, output maps/out/inca_map.png). Regional: `bible/maps/inca_regional.jpg`.
- Map grade: A- / A-.

## Where the latest prompts are

- Fix-pass prompts (24 Oct round r14) per slot: `canon/inca/fixpass.json` → jobs[].prompt (exact inputs as sent: prompts/r14_fixpass_jobs.json).
- Re-render prompts written after grading: `canon/inca/grades_r14.json` → prompt_r15.
- Single-panel prompts: `canon/inca/panel_jobs*.json`; swaps and retouches: `canon/inca/swaps.json`, `retouch.json`.
- Earlier rounds (r10–r12) are in spec.json (prompts, prompts_r11, prompts_r12, prompts_canon) — history only, superseded by fixpass.json.

## Scale rule (paste into every city or wide-view prompt; added 25 Oct 2026)
SCALE: Qosqo holds 4 million. The valley floor is filled wall to wall for its whole length with broad square grey-stone towers of 6-20 storeys (walls vertical, flat roof gardens, rows of trapezoid windows) on straight sightline avenues round the low two-storey puma core, long low stone rows along the contours of the lesser hills between farm terraces, the upper slopes bare, the city fading into haze down-valley; trams, gondola lines and rack railway visible at once; rush-hour crowds; people under one fifth of frame height and never in front of the city view; never a hill town, castle, village or a few towers in an empty valley.

## Transport and aerial rules (ruling 25 Oct 2026; binding, paste into transport and aerial prompts)
- ROOFS: flat roof gardens or very low matte bronze only. Never pitched, gabled, hipped, pyramidal, spired, tiled. The old "steep/low thatch-shaped" wording is withdrawn.
- TOCAPU ON ARCHITECTURE: one thin band of 6-8 separate square cells (each a different motif) at one level on about one tower in three; never stripes, never tricolour, never continuous (reads as a flag).
- RACK RAILWAY: two steel running rails plus a toothed centre rack rail on stone sleepers, the train centred on them with bogies on the running rails, the same rails continuing from platform up the incline into a trapezoid portal with stone lintel (no round arch). Inclines on stone viaducts with corbels, never floating; viaduct decks wide enough for rails and a walkway.
- PLATFORMS: raised ~1 m stone platforms with a bronze edge strip and a visible gap and track bed; passengers stand behind the strip; nobody on the track bed or in front of a train nose; rails visible along the train's whole length.
- TRAMS: wireless (stop-charged from a bronze charging post; no overhead wire, no pantograph), on grooved rails in a lane paved in a different colour; cyclists and pedestrians in their own lane or behind a low andesite wall, never on the rails.
- GONDOLAS: monocable with detachable grip, cabins hang vertically below the cable, cable sags, spacing uneven, sheave wheels at stations, pylons at towers.
- AERIALS: documentary drone photograph at 70-120 m, off-axis, haze, grain, clutter, uneven clustered crowds, never satellite-clean or one-point symmetric; the tower kit stated as form and colour (broad square grey-stone blocks, vertical walls, open courts, flat green roofs; canon/inca/city_kit.md). Panel 1 of an aerial chapter is satellite-style, true colour, near-nadir, dry June.
- VALLEY AERIALS (17 Nov 2026, r154b): the Huatanay floor is 2.5-4 km wide between steep slopes (about 35 degrees at the foot) rising 800 m to tawny ridges, built slope foot to slope foot; never a broad plain with a strip of towers. Saqsaywaman's walls zigzag in plan with level tops; from above the Qorikancha's halls stand inside one closed outer wall with one short curved bow; Ausangate is a long serrated ridge, never a cone. Layout drawings draw this terrain and the full tower massing (canon/inca/city_kit.md section 7). Tram stops are long bronze roofs along the rails, never across a street; every tower in an aerial is visibly glazed and maintained, never holed or overgrown (r154c).

## Wardrobe variation system, 25 Oct

Why: the 2035 everyday sheet, atlas_people and atlas_tourists read as one uniform. Diagnosis (looked at the renders): (1) people_block describes ONE cut per sex, so every prompt repeats it; (2) the 55/35/10 crowd mix varies only how much heritage, not which garment; (3) one chest or hem band of tocapu on every body, toddlers to elders, in the same place; (4) one head cloth (folded, red or cream) for every woman, no regional headgear; (5) one flat wool and the same indigo, maroon, charcoal palette in every climate; (6) every woman has long braids and one tupu, every man short hair and bare head; (7) no age or fashion cycle, no class or office read beyond "elder = red"; (8) all real variation appears only on foreigners (Mapuche, Amazon, Chinese), so the Inca themselves look like a uniform and visitors like the only individuals. Fix = a strong state core with codified regional markers (the Inca state regulated dress by ayllu and province, so variation here is LEGIBLE and rule-bound, not free), then fashion variation on top.

**Principle (High Castle rule; analogy superseded 1 Nov 2026 by Meiji-to-present Japan and Thailand: a strong core in script, rite, kinship, statecraft and office dress, a porous surface in technology, goods, food, music, sport and everyday dress).** The more centralised the culture, the more variation is expressed as *state-readable markers* (province headgear, band colour, office dress) and the less as individual freedom. Inca = high centralisation: region and office are strong and stable; youth and subculture remix INSIDE the grammar; foreign influence is visible but weak in Qosqo and strongest at Rimaq. Never hyper-globalised: no foreign garment replaces a core closure.

**Strong core (never varies).** Silhouette: wrapped or asymmetric closures (wrap jacket, anacu, unku, lliclla, yacolla); no tailored lapels, no trousers with fly-front jeans cut, no skirts split into pollera. Fibre: camelid wool, cotton, no leather as main fabric. Ornament: tocapu = a few LARGE separate cells, each a different motif, never a meander; tupu or cord toggle as fastening. Headgear: bareheaded, folded cloth, headband, knitted chullo or province cap; NEVER caps with peaks, brimmed or bowler hats. No poncho on Inca people. No text, no cross, no gold.

**Variation budget (V1 to V5, by persona).** V1 regulated: officials, priests, judges, honour guard, tokrikoq (office dress fixed, only age and ayllu show). V2 conservative: elders, rural, herders, weavers (strong province markers, almost no fashion; heritage 80%). V3 urban adults (core cut, choose colour, band placement, fabric; 55/35/10 applies). V4 youth 14-28 (fashion cycle, remix, layering, oversize, accessories). V5 subcultures and visitors (own rules). Each persona also has a **foreign-influence strength** F0-F3 (F0 none, F1 a fabric or shoe, F2 a cut detail, F3 a whole foreign outfit, visitors only) and the Inca keep F0-F1 in Qosqo, F0-F2 at Rimaq and ports. **Amended 1 Nov 2026 (F scale by persona, replaces the Qosqo cap):** F0 officials, priests and the honour guard; F0-F1 elders (glasses allowed) and rural people; F1-F2 urban adults; F2 port workers, clerks, returnees and students; F2-F3 youth subcultures (a whole partner outfit only when clearly sourced: Manila returnees, Canton-wave kids; never a peaked cap or a logo); F3 foreigners.

**Axis 1: Suyu and province (the anchor; strongest axis; headgear + band colour + cut detail).**
- Chinchaysuyu coast (Rimaq, Chimu-descended): undyed native cotton, sleeveless short tunics or light wrap dresses, red mullu shell collar, wide bands in stepped-wave, fish and diamond-lattice cells in brown on cream, loose hair or a thin cotton cloth, sandals. Kitu and Canari (north): green wool, a woven ring-shaped headband, men's single long braid, wetter-climate felted wraps. Huanca and central sierra: indigo and pink, narrow knitted crown band, ear tassels.
- Antisuyu (selva edge): light cotton wrap shirts, rust and cream, short trousers, feather-edged armbands, sandals; Amazon Nations migrants keep the brown cushma with achiote lines (F3, not Inca) and add one wool lliclla after years in the city.
- Qullasuyu (Aymara and Lupaqa, Titicaca and altiplano): layered awayu shoulder cloths in rose, green and mustard, tasselled braids, a flat-topped woven cap tied under the chin or ear-flap chullo in black and cream, black-and-white geometric wool coats; no pollera, no bowler.
- Kuntisuyu (Colca, Arequipa, coast south): tall round embroidered cylinder hats with a flat top and no brim (Collagua), dense floral and cell embroidery on red wrap tops, wide mid-calf skirts-cut anacu; dry-valley ochre and rust.
- Qosqo core (the ayllu 'plain' dress): charcoal, indigo and ochre wrap jacket, one narrow band; the reference everyday sheet. Suyu quarter colours (navy, green, red, ochre) appear as sash, cuff or cord on delegates, league fans and drivers.
**Axis 2: altitude and climate.** Puna: heavy brown-and-cream wool coats, tasselled ear-flap chullo, wrapped leggings, mittens. Valley: the everyday cut. Coast: undyed cotton, shade cloths over the hair, bare feet or sandals. Selva edge: short cotton, sandals. Frost dawn: quilted wrap coats, scarves; puquy hail: felted waxed wool cloak with a hood-cloth (not a poncho: knotted at one shoulder); noon UV 14: long sleeves, a wide pale face cloth.
**Axis 3: class and office.** Panaca nobles: black tunic-coat, large earspools, wine and purple. Council delegates: black jacket with a quarter-colour sash. Kurakas and elders: grey robes with sashes; ayllu elder women: deep red. Judges: grey robes with a narrow cell band. Sun priests: long plain cream robe, one red hem band. Huacacamayoc: dark brown layers, many small chuspas, despacho cloth. Status is shown by cloth quality, cell count and earspool size, never by gold.
**Axis 4: age and fashion cycle.** Children: ochre wraps, leg warmers; teens: school-bag, cord-bracelet stacks, striped chullo; youth 2035 fashions (invented): oversize cropped wrap jackets with one huge tocapu patch, short black knit anacu over leggings, sleeveless quarter-colour vests, platform boots, cream knotted neck cords, felt shoulder capes, tassels in braids; a revival of handspun unku; elders keep the dress of 30 years ago.
**Axis 5: occupation.** Farmers: brown homespun, carrying-cloth lliclla; herders: striped wool coat and sling; masons: leather-trimmed tunic, forearm wraps; tram and rail: charcoal wrap jacket with red shoulder cord and quarter cuff; weavers: heavy hem of several cells; nurses: pale green wrap tunic; storehouse keepers: indigo unku with quipu cords; wardens: navy with reflective cells; fishers: undyed cotton, felted wrap; rescue: red-charcoal quilted with climbing helmet (rescue only). Lamp helmets only for tunnellers. (Navy workwear with bands stays for rail and survey crews only; not every worker.)
**Axis 6: urban versus rural.** City: more colour per person, cleaner cuts, trainers and boots; rural: homespun, heritage 80%, hand-knotted detail, sandals or boots; returning rural people in the city keep one province marker.
**Axis 7: religion and rite.** Qoyllur Rit'i pilgrims in layered wool and frost; ukuku in shaggy dark fringe robes (no masks); funerals black; Pachamama despacho day: elders in best lliclla; no crosses; foreign faiths dress only in Rimaq's trade quarter.
**Axis 8: subcultures (all V5, small and tolerated).** Relay-league fans (quarter-colour vests, cord batons); cavern-club night crowd (black knit with metallic cells, felt capes); Yachaywasi students (grey wrap shirts, wide collar bands, knotted neck cords); apu-protest youth (undyed cream, brown unknotted cords at wrists and throat); heritage revivalists (handspun unku, llautu knit band); couriers and skaters (oversize jackets, pompom chullo).
**Axis 9: trade partners (vary; no hyper-globalisation).** Mapuche and Southern Nations: treaty respect, strongest influence at the border and the diplomatic quarter (F3 on envoys; Inca adoption F1: a silver pin); poncho makuñ Mapuche only. Amazon Nations: Antisuyu, cushma and feathers (F3), migrants adapt (F1). China: strongest commercially at Rimaq and ports, technical shells, stand collars and slim trousers (F3 on merchants; Inca clerks in Rimaq F2: slimmer stand-collar cut, but wrap closure kept; in Qosqo F1: shoe soles and fabrics); Philippines: barong (F3); Mexico and New Granada: embroidered blouses, rebozo, ruana (visitors and residents, F3); Brazil: bright cotton and linen; Polynesia: plain printed wraps. Guest cord wine red on every foreigner. (1 Nov 2026: frog toggles and stand collars are Chinese and Rimaq-Chinese dress, never on Inca officials; eyeglasses are pre-divergence technology and allowed for everyone.) Conservatism by persona: elders C5 (F0), rural C4, officials C5, urban adults C3, youth C1-C2, Rimaq clerks and traders C2.
**Layout rules for prompts.** Every group must contain at least four different garment cuts and at least three different head treatments (bareheaded, folded cloth, ring headband, chullo, province cap, headband). Vary band placement (hem, cuff, collar, yoke, sash, bag strap, none) and cell count (1 to 8); at most one of three people wears the chest band. Colour is not only indigo, maroon, charcoal: allow rust, green, pink, mustard, cream, black-and-white, brown. Hair: women braids, a bun, loose, short; men short, a single long braid (Kitu), undercut, bare scalp; nobody wears a cap with a peak.

**variation_block (paste after people_block in 2035 prompts that show 3 or more people; stored in canon/inca/spec.json):**
"VARIATION: nobody dresses alike. Mix at least four different garment cuts (wrap jacket, tunic, unku, cropped jacket, quilted wrap coat, cloak knotted on one shoulder, sleeveless vest, plain knit) and three head treatments (bareheaded, folded cloth, ring headband, knit chullo with ear flaps, tall round embroidered cap with no brim, flat woven cap). Province markers: coast people in undyed cotton with red shell beads, Kitu men with one long braid and a ring band, Aymara women with layered tasselled shoulder cloths, Colca women with tall embroidered round caps, selva-edge people in light rust cotton. Tocapu on only some people (at hem, cuff, collar, sash, or bag strap; 1 to 8 large separate cells; many have none). Colours beyond indigo and maroon: rust, green, mustard, pink, cream, brown, black-and-white. Youth wear cropped, oversize or layered cuts with cord bracelets and the most partner pieces; elders and officials keep regulated dress; tag the cast L, H, N or F (people_block) and leave about a third with no ornament; foreigners keep their own dress and own patterns, never tocapu, with a wine-red guest cord. Never peaked caps, brimmed or bowler hats, ponchos or pollera skirts on Inca people."

Six variation sheets (not yet rendered): `work/r120/inca_sheet_jobs.json` (`inca_var_youth`, `inca_var_work`, `inca_var_suyu`, `inca_var_status`, `inca_var_weather`, `inca_var_visitors`). Refs: everyday sheet (plate style only) and ornament sheet. When rendered, the best panels replace the single everyday sheet as the people reference for prompts of each context.

## Public display and commercial communication system (25 Oct)

Prose and panel captions: `canon/inca/display.md`. Jobs: `work/r122/inca_display_jobs.json`, captions `work/r122/caption.json`. Not rendered. ATTESTED = real Inca or Andean practice; INVENTED = 2035 fiction. Runa Simi names are left to a Quechua consultant.

**Principle.** With no money, no brands and no advertising firms, public display exists to coordinate reciprocity, not to sell. Three channels: (a) reputation of makers and ayllus, (b) the state's calendar and obligations, (c) the sacred, kept out of ordinary streets. Nothing exhorts a private purchase; nothing is a logo. Everything is read by colour, silhouette, a few LARGE separate tocapu cells, knotted cords, cloth and sound. Display is dense where people gather and absent elsewhere: Japanese shotengai density in the katu and tambo, Chinese/Soviet-style civic repetition at tower bases and stations, and quiet terraces.

**1. Commerce and reciprocity.**
- Markets (katu, ATTESTED Andean fairs such as the Sunday feria) are laid out by trade on cloth: potatoes on a woven mantle, goods graded in heaps; the yapa handful is the sign of a fair stall. A seller's pitch is voice, a sample and the buyer's own hands.
- **Maker's mark = cord tag + selvage cell.** Every weaver, potter and metalworker ties a short cord tag in the ayllu's colours to the goods and weaves ONE large tocapu cell into a selvage or base (INVENTED on attested Inca state textile signalling: cumbi quality and tocapu rank). Origin is the ayllu cord (colour pair) plus the valley's tambo knot; quality grade is the number of knots on the tag (one to three) tied by the ayllu quipucamayoc, never by the Quipu.
- **Weavers' cooperatives** hang a length of their best cloth over the stall front as their "shopfront"; the cloth is the advertisement and the reputation. A cooperative that cheats loses its pendant on the market quipu (the market warden's cord, hung at the gate, where good standing is a tidy knotted pendant and a cut or untied pendant is a warning). Trust is local, not branded.
- **Tambo and shop fronts** (ATTESTED tambos as way stations; INVENTED as 2035 rest hubs): a painted facade band in the ayllu's two colours, one large tocapu cell naming the service (market, food, water, lodging, health, from `script_spec.json`), a glowing plain panel with a picture of the goods (a bowl, a bundle, a bed), never a word. A knotted cord beside the door shows the open hours by moon-stage knots.
- **Packaging** is cloth, clay, woven reed and bronze: a cord tag, a selvage cell, a colour band. Export packs for China carry the ochre/wine pallet cord plus a tocapu band and a small Chinese line (max 40% cell height) under it, per script rules.
- **No price tags.** Prices are spoken, haggled in days and hours with the yapa. Fixed state-set allotments are shown at depots as a quipu on a board (INVENTED).
- Bracelet readers (bronze bars) and fold-cloths are the only commercial hardware; no tills, cash registers or card terminals.

**2. State and civic messaging.** Voice is calm, collective and reciprocal ("we all owe, we all receive"), never shouting, never personal: no portrait cult of the Inkap rantin, who never appears on walls. The only state face is the Sapa Inca, on plaza screens during national addresses (see religion). Who pays: the state, as a mit'a trade (INVENTED): mural painters, weavers and tocapu designers serve their turn on the Public Cloth service; no commissions.
- **Chasqui and pregoneros** (ATTESTED chasqui relay; pregonero = public crier, INVENTED role): in 2035 chasqui are cream-knit couriers with a chuspa and a short pututu; they run or ride trams carrying cord messages, and the crier at a plaza steps on a stone block and recites the day's cords. Sound is the first channel: pututu blasts (conch) for national addresses, panpipe (siku) phrases for ayllu calls, quena for the calendar; each has a distinct pattern ("three long = Council", "two short one long = mit'a roll call", INVENTED).
- **Announcement cords** (INVENTED): a bronze bar at a tower base or tram stop carries a rack of coloured pendants for the day: red = mit'a calls (the roster by ayllu colour), green = harvest and storehouse (opening, quota, drought reserve), navy = water and flood, cream = births and census, black = time (festival days), purple = ritual days. A glowing plain panel beside it shows a picture for those who do not read cords: a harvest scene, a hoe, a water jug.
- **Cloth hangings, not flags:** a long vertical panel of cumbi hung flat against a facade from a bronze rail along its top edge, showing ONE large tocapu cell on a field of the quarter colour (navy, green, red, ochre), flat, rigid-looking, never a pole banner, never tricolour, never rippling in a flag-like way. They mark Council days, mit'a assembly points and quarter boundaries.
- **Murals and painted facades:** state murals on the blank base walls of towers show work: terrace building, a mit'a gang, llamas on a freight rail, children at a cord reader, weavers; flat folk-painted style, earth pigments, borders of separate tocapu cells (ATTESTED Inca painted textile iconography; mural tradition is a 2035 invention; not Mexican-muralist realism). No heroic portrait, no slogan.
- **Public health and safety:** earthquake drills announced by two cord colours (red + ochre) and a pututu pattern; the sign shows a stone wall stepping, a person under a trapezoidal lintel (the sign of the safe place), the bronze assembly cairn. Situa (September) is the city clean-up day, announced with white-and-red cords. Vaccination, altitude sickness, water: pictorial panels and pharmacist cord packs, never a cross.
- **Calendar:** the sukanka and ushnu shadows are the clock, repeated as a bronze sun-dial disc at stations; a moon-stage rack of knots shows the date.

**3. Religious display.** One sacred zone per city: the Qorikancha. In ordinary streets the allowed signs are small and modest, never proselytising, never commercial: (a) the ceque stud line in the paving (bronze studs, a straight line), (b) a huaca stone with a cloth, coca leaves and a small cairn (apacheta) at a street corner, tended by the ayllu, (c) the ayllu ancestor room door, marked by a single tocapu cell and a tied cream cord, (d) terrace burial niches, sealed, with cord hung, (e) mallqui (seated bundles) never in the street, only in rooms, (f) a bronze sun-disc plaque (about plate size) beside a station platform at the solstice, (g) coca k'intu or chicha libation as a private gesture, (h) a ukuku dancer in procession only at Qoyllur Rit'i and Inti Raymi. Disallowed in ordinary streets: statues or images of Inti, sun disc on a tower, god-faces, offering fires, banners, crosses, big shrine installations, the Sapa Inca's portrait, Chinese-style temple fairs. Inti Raymi (June) and Qhapaq Raymi (December) temporarily spill into the Haukaypata plaza and the main avenues with cloth hangings, flowers (kantuta) and musicians; that is the one time the sacred overflows.

**4. AI-era media.** Screens (fold-cloths, woven-light walls, trapezoid panes; see 'Digital life, 25 Oct 2026') are bright and glowing; they show pictures, motion and knotted-cord numerals, never letters, brands or faces except the Sapa Inca's national address. Typical screen content: a bowl of steaming food, a cable car, a weather map as coloured wave lines, a family at a depot, a weaver's hands, a harvest count as glowing pendants. The **knot-giver rule applies to media**: the Great Quipu may recommend, rank and schedule, but every item on a public screen is "tied" by a person, a quipucamayoc, a market warden or a cooperative, and each carries a small tied-by knot (their ayllu colour). No algorithmic feed, no targeted ad, no personalisation; the same cord shows to everyone at a place. Non-tied recommendations appear in a muted grey and are labelled by an open ring (zero) to show nobody tied them. Protest is undyed cords tied to a gate (existing rule).

**5. Where it appears.** Dense: tambos and katu markets (shop-front cloth, cord tags, painted bands), tower bases (mural, cloth hanging, cord rack, panel), tram, rail and gondola stations (colour of the line, one large tocapu cell, moon-stage rack, pictorial panel, sound), plaza (crier, pututu, hangings), ayllu gates. Sparse: terraces (wall painted in earth red; a huaca cairn; no sign), the high residential courts, the Qorikancha (nothing but stone). On clothing: the ayllu selvage cell, the quarter sash, the courier's chuspa; never a slogan, logo or face.

**Analogues.** Inca state: cumbi and tocapu as rank and gift signalling, quipu as record, chasqui as messaging. Soviet/Chinese: repeated civic murals, loudspeaker, wall posters (here: pictorial, no personality cult, no slogans, calm tone). Japanese shotengai: dense small-shop banners and lanterns (here: cloth fronts and cords, no neon). Andean fairs: heaps on cloth, yapa, ayllu rank by dress. Difference: no consumption exhortation, no scarcity cue, no personal portrait.

**display_block (paste into public-street, market, station and tower-base prompts):**
DISPLAY: no advertising, no brands, no price tags, no portraits of leaders, no flags or pole banners. Public messaging is coloured cords on a bronze rack, a glowing plain panel with a picture (a bowl, a hoe, a jug), a long flat cumbi hanging from a bronze rail with ONE large tocapu cell on a navy, green, red or ochre field, flat folk-painted murals of work on tower base walls with a border of separate tocapu cells, a painted band in two ayllu colours on shop fronts, cloth hung over market stalls, short cord tags on goods. A crier on a stone block, couriers with a short conch. Huaca stones with coca and a cairn only at a street corner; no sun images, no shrines in streets.

**Open points for Laurent:** none; Runa Simi names, Chinese microtext and the Public Cloth service are the items to confirm with the Quechua consultant.

## Ruling round 2 (25 Oct 2026, v2 re-render QA; binding)
- TOWER KIT AS FORM AND COLOUR: battered (leaning-in) walls of fitted grey-pink andesite, trapezoid windows with glass, terrace gardens on setbacks, roof = flat green roof garden or a flat/very low matte bronze lid with a parapet. Never pitched, hipped, gabled, lean-to, domed, spired, finialed, pyramidal; no chimneys, no antennas, no steeples. A tall slim tower is a stair-and-lift core with a flat cap.
- DENSITY OF FORM: mid-rise housing is never a slab with a window grid or balconies; it is battered stepped courts (sky kancha) with trapezoid openings, andesite lower courses and ochre/red plaster bands. Hillside districts are terraced andesite walls with flat-roofed houses and polylepis/queñua, never cypress.
- CONCRETE: columns and soffits are fitted andesite or clay-plaster, never raw cast concrete.
- SACRED ZONE: no offering fire, steam altar or shrine in a mine, quay or market plaza; those plazas hold a ushnu-style stepped stone dais with nothing on it, a cairn and cord racks. Fire altar only inside the Qorikancha.
- RAIL AND TRAM LANES: a tram runs on grooved rails in a lane paved terracotta-red (different from the ochre road and the green/yellow cycle track), edged by a low andesite kerb; cyclists and pedestrians never share it. Trams are wireless (stop-charged, see economy): no overhead wire and no pantograph; a bronze charging post at the stop is the only equipment. Street/at-grade stations: raised ~1 m andesite platform with bronze edge strip, rails visible under every carriage, nobody at ground level beside a train.
- VIADUCTS: piers of fitted andesite carrying flat lintel beams with stepped corbels on each pier head (rectangular or trapezoid bays, never a round arch), a parapet wall and a walkway beside the rails.
- NO FLAGS: no pennants on airship masts, towers or cable stations; mast tips are bare bronze.
- Freight sheds/halls: flat roof or a very low matte bronze lid, long andesite wall with trapezoid doors.

## Consolidated history and rulings (25 Oct 2026)
Full dated chain 1200-2035 with ATTESTED/INVENTED/ADAPTED tags: `docs/canon/inca-timeline.md` (binding for dates). Added rules: national population about 90 million in 2035; the moon calendar anchored at the solstices is law (Gregorian count only for foreign exchange); Antisuyu is the montane slope inside the state, the Amazon Nations are lowland treaty partners; no strings or brass in Inca-made music (deliberate closure); personal ornament in 2035 is silver or matte bronze, never gold (pre-1900 panels may show gold); quarter names are Chinchaysuyu, Antisuyu, Qullasuyu, Kuntisuyu.


## Digital life, 25 Oct 2026

Keeper ruling after Laurent's note that 2035 worlds looked pre-digital. Full prose: `canon/inca/digital.md`; jobs `work/r133/inca_digital_jobs.json` (`inc_digital_public`, `inc_digital_devices`; captions `work/r133/caption.json`), not rendered. Replaces the blanket "no tablets/screens, plain glowing panels" rule. Principle: function and density as our 2035 (near-universal personal devices, screens wherever people wait or gather), FORM Andean: cloth, trapezoid niche, mirror, bronze, cord. No rigid phone slab, no flat TV, no keyboard.

**device_block (paste into any panel with a personal device):**
DEVICES: the fold-cloth is the phone: stiff woven glass-fibre cloth folded to palm size, woven tocapu border in coloured thread, bronze toggle edge, cord tassel, opening like a lliclla corner into a bright soft-edged picture with visible weave, held in one hand, thumb on the cloth, head bowed. Cord bracelet (knotted wool, one bronze bead) for pay, keys and health. Small round bronze earspool earbuds. Llauto band (thin woven headband with a tiny glass bead at the temple) for AR. Never a rigid phone slab, tablet slab, laptop or keyboard. On screen: only pictures, coloured knotted-cord pendants and separate tocapu cells.

**screen_block (paste into any panel with a public or home screen):**
SCREENS: never a plain rectangle or flat TV. Woven-light cumbi walls hung from a bronze rail with visible weave grain (plazas, picture halls); trapezoid glass panes in thin bronze frames inset in andesite niches (stations, shops, wards, classrooms, home); narrow woven-light bands in the line colour with one tocapu cell; round concave bronze-rimmed mirror-screens in kitchens; bronze cowl consoles in tram cabs. Bright, saturated, light on faces. They show only moving pictures, coloured knotted-cord pendants and separate tocapu cells; no text, digits, or leader faces; numerals are added later in code.

**Form reasons.** Fold-cloth: cloth is the culture's top craft and status object, flexible displays are the 2035 fit. Bracelet: knot-reading on the wrist. Earspool: rank ornament already canon. Llauto band: canon headband, instead of glasses. Trapezoid pane and woven-light wall: the trapezoid niche and hung cumbi are the world's opening and display forms. Mirror-screen: polished Inca mirrors. Bench fold-cloth with cord rail: no alphabet, so no keyboard.

**Limits.** No personalised feed, ads, brands, likes or follower counts; the same cord shows to everyone at a place; replies are tied knots or yapa beads; broadcast opens with a pututu and every screen shows the same picture; private calls may show a relative's face small, public screens show only hands, landscapes, animals, folk cartoons and the Sapa Inca's address. No screens in the Qorikancha or at burial niches. Elders: larger cloth, voice, cord reader; children: cloth in a wool sleeve, animated llamas, yupana games.


## Geopolitics, 25 Oct 2026 (keeper ruling for Laurent; binding; prose and reasoning in `canon/inca/geopolitics.md`)

Tags: [A] attested, [I] invented, [AD] adapted. Every Runa Simi form of an invented office or treaty is provisional and marked for a Quechua consultant. No real living person appears; all names are [I]. Other universes never appear: delegations wear dress from THIS world's canon only.

### 1. Power position and doctrine
- **Position [I]:** Tawantinsuyu (about 90 M, 2.4 M km2 from the Angasmayo to the Maule; area corrected 31 Oct 2026, see "World gazetteer") is the **keystone of the Pacific Compact** and the regional power of the Southern Americas. Not a superpower: it projects no force abroad. It holds the Pacific route (Rimaq is the clearing port), the lithium, copper, tin and silver of the high plateau (sold by weight, bounded by mountain consent), 40 % of the world's alpaca and vicuna fibre, and the most earthquake-proof infrastructure on Earth.
- **Doctrine, "Guests of the mountain, keepers of the road" [I]:** (1) defend the mountain and the road, never expand; (2) terrain denial in depth: tunnels, viaducts and bridges are built to be closed and reopened by crews (reversible demolition); (3) no foreign troops, bases or flags on Inca soil, and no Inca troops abroad except rescue and observer teams; (4) no first use of force; (5) a hand must tie the last knot before any weapon fires (no autonomous lethal system); (6) treaties by shared cord, each party tying only its own knots; (7) trade by reciprocity and weight, never debt.
- **Dependencies [I]:** it imports advanced chips, battery cells and rare machine tools from China, and food staples nothing (self-sufficient). It exports silver, lithium, copper, fibre, quinoa, chuño, earthquake engineering and mountain rescue.

### 2. Relationship table
| Partner | Type | Strength | Terms and tensions | Tag |
|---|---|---|---|---|
| **Southern Nations (Mapuche)**, south of the Maule | Treaty, border, trade | Strong (militia nation, no standing army, ~9 M) | **Maule Cord** (1810s, renewed each generation, last 2021, next 2051): shared watch, joint post on the Maule bridge, cloth gifts; friction over glacier meltwater and a joint basin authority | [A] cloth diplomacy, frontier at the Maule; [I] cord |
| **Amazon Nations** (lowland peoples beyond Antisuyu, ~6 M) | Treaty, dependency both ways | Medium, forest guards | **Amazon Cord** (1930s): no road, mine or military entry on Nation lands without consent; Inca forces help on request against illegal gold miners; Nations get rail, power and medicine; Tawantinsuyu depends on their headwaters and forest rain | [I] |
| **New Granada** (north of the Angasmayo; Spanish-descended) | Border, rivalry, trade | Medium, ~45 M | Pasto skirmishes 1840s (last shooting war); 2019 river standoff at the Putumayo (11 days); coca-leaf and cocaine smuggling: the leaf stays leaf in Inca law, seizures on the northern rail | [I] on [A] border |
| **Mexico** (Spanish-descended, Pacific partner) | Compact member, trade, warm | Strong, ~140 M | Oldest Pacific route partner (Acapulco-Rimaq); silver, cacao, maize seed swaps; no rivalry | [AD] |
| **Philippines** (Manila, Compact member and global-table host) | Compact member, trade hub | Medium | Manila is the Pacific transshipment end of the route; hosts the Hatun Tinkuy | [AD] |
| **Polynesian Union** (Te Moana Nui; Tahiti seat, Rapa Nui, Mangareva, Marquesas; ~3 M) | Alliance of the sea, kin of the 1200 contact | Small land, large ocean (EEZ), best navigators | Co-founder of the Compact with Tawantinsuyu; Pacific nuclear-free zone treaty 1987; fisheries, sea-level and reef science | [A] 1200 contact, [I] state |
| **China** (Canton trade since c. 1570) | Largest trade partner, dialogue-partner seat in the Compact, dependency both ways | Largest economy, ~1.4 B | Silver, lithium, copper out by weight through the bilateral clearing account; silk, porcelain, batteries, chips in. Chinese learnt from age 12. Survey rights at Putuqsi and lithium offtake from the salt flats (Uyuni, Atacama) are the friction | [I] |
| **Brazil** (Portuguese-descended, beyond Chiquitania, ~230 M) | Rival, trade, border on the Madre de Dios | Strong land force, largest army in the Americas south of the Rio Grande | Gold miners and loggers across the Amazon headwaters; Madeira dams; coca and cocaine. Cold, correct, no treaty beyond the Amazon Cord's observer seat | [I] |
| **Alleghania** (English-speaking republic, north; Atlantic Concert) | Distant rival | Strong navy on the Atlantic | Competes for the Pacific route; science and wool trade only through Rimaq; never an ally | [I] |
| Rupert's Land, Quebec, northern Indigenous nations | Distant, courtesy | Small | Fibre and cold-weather engineering trade | [I] |

### 3. International order of 2035
- **Multipolar with a Pacific keystone [I].** No superpower. The largest single economy is China; the leading **system** is the **Pacific Compact** (Mama Qocha Compact, "Mother Sea"; secretariat in Rimaq): Tawantinsuyu, the Polynesian Union, Mexico, the Philippines and eight smaller coast states, about 380 M people and 40 % of world sea trade by weight, with China as a dialogue partner and New Granada an associate. Why the Compact leads: it controls the route and the clearing ledger (goods by weight against guest cords and the silver account, no reserve currency), its members hold the energy metals, and it has the only neutral safe ports. China needs the metals and the route; the Compact needs China's machines.
- **Other blocs:** the **Atlantic Concert** (Alleghania, Quebec, Rupert's Land, Atlantic powers; Brazil leans in); China and its Canton Trade Circle (South-east Asia); non-aligned: Southern Nations, Amazon Nations. 
- **Institutions:** the **Hatun Tinkuy** ("Great Meeting", the world assembly, seat Manila, delegations seated by drawing a coloured cord, no head chair); the **Compact Assembly** (every April moon at Rimaq); the Maule Watch and the Amazon Gathering (bilateral cords).
- **Nuclear, decided [I]:** Tawantinsuyu has no nuclear weapons and no reactors. Reasons: no apu would consent to uranium mining or a test; seismic risk; hydro and altiplano solar already supply the grid; the Pacific nuclear-free zone treaty (1987, the Compact's founding act, after the attested 1985 Rarotonga model); and deterrence comes from terrain denial, the Compact's guarantee of consultation and Chinese dependence. A reactor-physics laboratory at Yachaywasi means the knowledge exists, a hedge never used.
- **Space and cyber [I]:** twelve small satellites (weather, earth observation, relay) launched from an equatorial coast pad near the northern border; ground stations on the lower puna, never on an apu. Cyber doctrine is the **cord layer**: every vital record exists as physical wool in a trapezoid niche, the Great Quipu is not connected to foreign networks, and failure mode is hand tying ("the wool prevails").

### 4. Leaders (all [I], names provisional for the consultant)
| Office | Holder | Notes |
|---|---|---|
| **Sapa Inca** (sacred head of state for life) | **Yawar Titu**, grey-haired, in his seventies, 21st reign since the Cajamarca settlement (about 24 years a reign; text QA 31 Oct) | Assents by the final knot, receives envoys behind the thin cloth, never governs or commands |
| **Qoya** (consort) | **Mama Ocllo Sisa** | Killa rites; receives the spouses of heads of state at the aqlla weaving house |
| **Inkap rantin** (head of government, elected by the Council) | **Chaska Illari Quispe**, a woman in her fifties | Runs the ministries, chairs the Defence Council, signs for the state in treaties with the Sapa Inca's final knot |
| **Chair of the Council of the Four Quarters** (Tinkuq Umalliq, provisional) | **Sumaq Waman**, a man from Qullasuyu, delegate for the altiplano | Holds the Law Cord, seats delegates by hanan and hurin bank |
| **Minister of the Outer Roads** (Hawa Ñan Kamachiq; foreign affairs) | **Kusi Rimay Paucar** | Also the head of protocol office (Chaskiq Kuraka, "the receiving chief") |
| **Minister of the Defence House** (Awqa Wasi Kamachiq) | **Tupaq Mayta**, civilian, a former civil-protection engineer | Chief of staff is a professional: **Hatun Awqa Illa Ccori** |
| **Minister of the Mountain Consent** (Apu Rimay Kamachiq) | **Nina Quyllur Mamani** | Runs the despacho and consent votes; central to Putuqsi |
| **Tukuyrikuq** (chief auditor) | **Wayra Cusi Huaman** | Checks Quipu against wool; audits the clearing accounts |
| **Willaq Umu** (high priest) | **Amaru Yupanki** | No seat in the Council |
| Compact secretary, Rimaq | **Mayu Sinchi** | Elected by the Assembly |
Foreign leaders (all [I]): a Mapuche lonko of lonkos **Aylla Namku**; a Polynesian Union ariki-president **Teuira Matai**; a Chinese premier **Lin Haoran**; a Mexican president **Camila Ortega**. Keep the foreign list short and never a real living person.

### 5. State-visit protocol (sequence; each step is a possible panel)
1. **Arrival.** By sea at **Rimaq**, up from the quay; or by airship to a Qosqo stone mast (never over a snow peak); or by the valley rail. Heads of state arrive by the **rack railway** from Rimaq on a dedicated carriage so that the delegation climbs through the terraces and acclimatises. The **Chaskiq Kuraka** ties the **wine-red guest cord** on each guest's wrist at the quay or at the door of the carriage; a short **pututu** call announces them.
2. **Acclimatisation day** in a guest ayllu of the Willkamayu (Sacred Valley, 2,900 m): coca tea, muña tea, a quiet meal; no press.
3. **Qosqo reception.** The delegation walks the last 1,200 m on foot along a ceque line into **Haukaypata**, between two rows of the honour guard (checkerboard uncu, bronze star-headed maces). No flags, no anthems; panpipes and drums. A crier recites the guests' names and ayllus by cord. The delegation is greeted at the ushnu by the Inkap rantin and the Council chair.
4. **Hospitality.** Each host and guest offers and blows **three coca leaves (k'intu)** toward the apus, then drinks **chicha** from a pair of qiru, the first drop to the ground for Pachamama; non-drinkers take muña tea or maize water, never refused.
5. **Gifts and reciprocity (ayni).** The guests bring a textile and a seed or craft from their own country; the hosts return cumbi of equal weight (checked on a bronze balance) and a native potato variety in a clay jar. Gold is never a gift. Gifts are tied on the delegation's own cord and recorded.
6. **Audience with the Sapa Inca.** In a trapezoid hall, the Sapa Inca sits on the low stone tiana behind a thin cloth held by attendants; at the third pututu the cloth is drawn. Inca subjects come barefoot [A]; foreign guests stand in felt over-shoes, or bare feet by choice. They bow once; the Sapa Inca does not speak to them directly: the Minister of the Outer Roads repeats his words (the attested Inca practice of speech through intermediaries).
7. **The knot-giver rule keeps the AI out of the room [I].** Nothing in the audience hall or the negotiation room records by machine: foreign and Inca devices are left in a **bronze niche rack at the door** (each tagged with a coloured cord, one cord per owner); interpreters are human (the Chaskiq's "mouth-bearers"); the Great Quipu is not connected to the hall; the record is a **cord** tied by the ayllu quipucamayoc and a spoken statement read aloud. The Great Quipu may afterwards sum what was knotted, never decide or draft.
8. **Treaty.** One **shared cord** on a bronze rack: the foreign leader ties their own knots, the Inkap rantin hers, and the Sapa Inca gives assent by the final knot on the Inca side only. Foreigners who prefer paper sign paper, kept by their embassy.
9. **Press.** Pool journalists stand behind a low andesite rail at the plaza's edge with fold-cloths and round-mirror devices; sound and images only from the plaza; none enter the hall. The statement is read by a crier and tied on a plaza cord rack. Plaza screens show the plaza from a distance, never leaders' faces (only a national address shows the Sapa Inca).
10. **Departure** with a return gift, by the same route.

### 6. Embassy quarter and guest cities
- **Embassy quarter [I]:** the northern slope of **Wanchaq** (state houses, main interchange) and the lower Willkamayu, 40 embassies in courtyard kancha compounds of fitted andesite built to Inca rules (height cap, ceque easement). There are **no flags, no coats of arms, no plaques**: each embassy is identified only by a **long cumbi or woven hanging from a bronze rail at its gate** in the home nation's own weave (Mapuche black-and-white geometric, Mexican rebozo stripes, Polynesian bark-cloth pattern, Chinese silk) and a courtyard garden of its own plants. Guards are Inca wardens in navy; embassies keep their own staff and dress. Embassy compounds are not extraterritorial for law; the foreign mission's papers and cords are inviolable.
- **Guest cities:** **Rimaq** (trade houses, guest-cord issue, foreign faiths, the Compact secretariat, Chinese and Polynesian quarters); **Kitu** (the northern capital, New Granada and Mexico missions, border commerce); **Chukiwitu** (Titicaca, Aymara science and Brazil's observer); **Putuqsi** (the silver consent city and the bonded market for salt-flat lithium, foreign buyers' lodging, strictly bonded); the Maule bridge post (Southern Nations liaison house).

### 7. Military (decided; the Sapa Inca does not command)
- **Command [I]:** the **Defence Council**, chaired by the Inkap rantin, with the civilian Defence minister, the chief of staff, the Council chair and the Outer Roads minister. War needs a Council law cord and the Sapa Inca's assent knot; the Inkap rantin may order defensive action for 7 days on her own, then the Council must tie the cord. The Sapa Inca holds no command, ceremonial only: he opens the Defence House each year at Inti Raymi. A hand must tie the last knot for any force to fire.
- **Services [I]:** (1) **Highland Guard** (land: mountain infantry, engineers, tunnel and bridge crews); (2) **Sea Guard** (the Rimaq coast guard of foilers and hydrofoil cutters, ocean patrol vessels, a Titicaca flotilla; guards the 200-nm Humboldt claim [A claim 1947/52]); (3) **Wayra Guard** (drone-defence corps, airships for surveillance and relief, ground air defence, the satellite ground stations; fixed-wing combat aircraft kept few and old); (4) **Civil Protection Corps** (earthquake, flood, glacier-lake, avalanche; the largest, half of the conscripts).
- **Size and duty [I]:** about **180,000 professionals** and **130,000 conscripts** on their year-long mit'a turn at 18 (a tenth of a 1.3 M cohort picks the forces; a quarter more pick civil protection); **reserve ~3 M**, who serve ten of their thirty yearly mit'a days in annual musters with their ayllu. The forces are the **eighth** largest in the world and the **second** in the Americas south of the Rio Grande (Brazil is first).
- **Budget [I]:** no money, so measured in shares of the national work and metals: about **1.8 % of labour-days** and **2.5 % of silver export weight**.
- **Technology [I]:** drones (surveillance and defensive interceptors; no armed attack drones beyond the border), wire-saw tunnelling, rack and cable logistics, air defence, coastal radar, foilers, mountain communications. **AI under the knot-giver rule:** it may sum, forecast and warn; it may not select targets, fire or draft orders. No offensive cyber force; no armed autonomous systems.
- **Bases and fortified zones [I, echo of Saqsaywaman A]:** **Defence House** on a low spur above Wanchaq behind three zigzag walls (planning on clay relief models); **Maule line** (joint Inca-Mapuche post on the bridge, a tunnel-and-viaduct belt held open, ready to close); **Putuqsi** (the mountain-consent garrison: guards the shafts, the survey ban and the bonded warehouses, not the town); **Angasmayo border posts** (rail checkpoints); **Rimaq Sea Guard base**; **Titicaca flotilla at Chukiwitu**; **Kitu** for the northern command.
- **Alliances and mutual defence [I]:** no automatic mutual defence anywhere. Maule Cord: if one party is attacked, the other ties a **watch knot** (closes the bridge to the aggressor, shares warning, offers refuge) and sends troops only if the attacked party ties its own request. Amazon Cord: help on request. Pacific Compact: maritime safety, rescue, anti-piracy patrols, consultation within 3 days, nuclear-free zone.
- **Intelligence and police [I]:** foreign intelligence is the **Outer Couriers** (hawa chaski; human sources and diplomatic reporting, signals limited by law); counter-intelligence sits with the tukuyrikuq office and the Defence House; **ayllu wardens** (navy tunics with reflective tocapu cells) and **road wardens** (rail, border) are the police, under provincial courts; no secret police, no mass surveillance, and the Quipu cannot match a person to a place.
- **Recent conflicts and near-misses [I]:** 1840s Pasto skirmishes (last shooting war with New Granada); 2019 Putumayo river standoff (11 days, ended by a shared-cord survey); 2027 Madre de Dios clash with Brazilian miners (Amazon Cord response, border sealed); 2031 **survey-drone affair**: unmarked drones over Ausangate shot down by the Wayra Guard, a chill with China ended when Putuqsi survey rights were refused and a Chinese-funded rescue station was accepted; 2034 the **Maule cord left untied**: the Southern Nations delayed a water annex nine months, then tied it; the continuing grey war at the 200-nm line against illegal fishing fleets.
- **Arms trade [I]:** no arms exports (a deliberate closure, like the instrument closure); arms imports none; chips and sensors from China are inspected at Rimaq. Its export in place of arms is earthquake engineering and mountain rescue.
- **Ranking [I]:** defensive depth first in the Americas, conventional power projection last of the great states; against neighbours: Brazil larger and offensive, New Granada smaller, the Southern Nations equal in the mountains. 

### 8. Crises and flashpoints
1. **Putuqsi (the negotiated mountain):** the 2035 consent vote on the Great Quipu's request to count the inside of the mountain; China and Brazil press for survey rights at Putuqsi and for lithium offtake from the salt flats, which would give foreigners the count the knot-giver rule forbids; the apu may refuse.
2. **The Maule line:** glacier meltwater and a joint basin authority; the Maule Cord's next renewal is 2051 but the water annex is the live item.
3. **The Amazon Cord:** gold miners, Madeira dams, cocaine routes through Brazil and New Granada; the Nations' own forest guard asks for Inca drones.
4. **The northern rail and coca:** the leaf versus the cocaine trade at the Angasmayo.
5. **The 200-nm line:** illegal fishing and pirate foilers; a Compact patrol incident.
6. **Drone intrusion over the apus:** foreign survey drones, the 2031 precedent.

### 9. Summit calendar (moons for Inca bodies, month labels for foreigners)
- Feb moon: clearing-account audit with China (Rimaq). April: **Compact Assembly** (Rimaq). May (Aymoray): Compact harvest-fair and trade fair. **June 21 (Inti Raymi):** diplomatic corps seated at the plaza; heads of state invited as guests, a once-a-year receiving line. Aug (Pachamama month): **Amazon Gathering** at Quillabamba; Putuqsi consent audit. Sept (Situa): city-clean day, foreign missions help. Oct to Nov: **Hatun Tinkuy** in Manila. Nov (Aya Marcay): veterans' day with defence attachés. Dec (Qhapaq Raymi): Council day, treaty signings. Every 30 years: **Maule Cord renewal** (last 2021, next 2051).

### 10. geo_block (paste in geopolitics, delegation and embassy prompts; stored in canon/inca/spec.json)
"GEO: Tawantinsuyu is the keystone of the Pacific Compact, not a superpower. No flags, banners, pennants, coats of arms or anthems anywhere; delegations are marked by a wine-red guest cord on the wrist and, at embassies, by a long woven hanging from a bronze rail in the home nation's weave. The Sapa Inca sits on a low stone tiana behind a thin cloth and gives assent by tying a final knot; the Inkap rantin (a woman) and the Council chair govern. Treaties are one shared cord with knots tied by each side; coca k'intu, paired qiru of chicha, cumbi gifts, honour guard with bronze star-headed maces and a pututu. Devices are left in a bronze niche rack at the hall door; records are tied cords. Visiting delegations wear their own dress: Mapuche black küpam, silver trapelakucha, trarilonko and striped makuñ (men); Asháninka brown cushma with achiote lines; Chinese diplomats in dark stand-collar jackets and slim trousers; Filipino barong; Mexican and New Granadan embroidered blouses, rebozo, ruana; Brazilian bright cotton and linen; Polynesian bark-cloth-pattern wraps, fine mat sash, flower garlands. Military: charcoal wrap jackets with a red shoulder cord, bareheaded, no caps, no medals, no visible weapons; honour guard in black-and-white checkerboard uncu."

## City kit (Inca keeper ruling 31 Oct 2026; binding)
Source of truth: `canon/inca/city_kit.md` (four building types plus T5 venues since 1 Nov 2026, district height bands, 21 landmark positions, three fixed
skyline viewpoints, ban list, paste-ready wording); audit `reviews/citykit_audit_inca.json`.
- **T1 sky kancha tower** 6-20 storeys: broad square block (height:width 1:1 to 2:1), walls vertical to a flat roof garden,
  polygonal andesite foot flush with coursed grey stone above, deep trapezoid windows on every floor, a double-height open
  court with trees every 4-6 floors, about one in three with ochre or rust plaster upper floors. **T2** the two-storey 1532
  core, 3-8 storey court blocks and long kallanka halls (civic, transit, market). **T3** contour rows: long low stone rows on
  the lesser hills below 3,750 m between farm terraces, rock-cut halls. **T4** qollqa rows: heritage round with thatch, new
  square with flat bronze roof plates.
- **City layers (22 Nov 2026):** the fabric shows its era, not noise: L0 the fitted-stone puma body, L1 the clay-plastered
  kancha town round it (same two-storey cap), L2 the 1860s rail ring and spine, L3 the 1920s-70s court blocks (rebuilt
  after the 1950 quake), L4 the first (1960s-90s) and new (2000s-2030s) towers, enclosed ayllu kancha pockets; table and
  rules in city kit section 9.
- Heights by district (city_plan.json): core 2 storeys, Qolqampata 3-5, Toqokachi 6-10, Karmenqa 6-12, Kayaukachi 8-14,
  Wanchaq and Larapa 18-20 (tallest), Rimaqpampa 10-14, Qayra 6-12, Huancaro 8-14, Tipón 10-14, Huacarpay 6-14 clusters.
- Skyline views: V1 down-valley from Saqsaywaman (Ausangate on the horizon left of centre), V2 across from the southern
  rim (core and Saqsaywaman left, Wanchaq centre-right, Pachatusan right, no snow peak), V3 Haukaypata street level (Qorikancha
  roof line ahead, towers only beyond the core). Supports: gondolas on slim square stone-clad pylons, never lattice.
- Prompt words withdrawn: battered, stacked (buildings), shaft, setback, tier, terraced (buildings), terrace gardens/district/
  station, lid, very low roof, glass infill, stepped ushnu; 'pyramid' never. Core block line: "Qosqo: broad square grey-stone
  blocks, vertical walls, trapezoid windows, flat roof gardens; bare upper slopes."
- **Qosqo aerials (Inca keeper, 17 Nov 2026, r153).** Beyond about 1 km a trapezoid window is 1-2 px: tower identity
  at distance is carried by proportion (as wide as tall or half as wide, 30-45 m across), the dark band of a double-height
  sky court every five floors, flat roof gardens and grey stone, not by windows or tocapu. Put the city's markers in the
  near third (Saqsaywaman's zigzag walls, the two-storey core, the Qorikancha's open court); a whole-valley aerial uses
  city-kit V1 from about 600 m behind Saqsaywaman, never a 2,000 m cross-valley shot that leaves them at the edge. Until
  the city_kit sheet passes, every Qosqo aerial or skyline job carries the code-drawn structure references
  `work/qosqo_tower_refs/qosqo_tower_oblique.png` and `qosqo_tower_elevation.png` as refs_last. Whole-valley aerials ask
  no venue (the word draws colosseum arcades) and no Huacarpay lake (31 km off and 300 m lower, it comes back as a
  near reservoir); avenues are written with their tram lanes and "no cars". Slope trees are native queñua, q'olle, aliso
  and molle, scattered, never a forest: eucalyptus and pine never reached the Andes in this world (no colonial
  Australian trade; the water stewards keep thirsty trees off the springs). r153b additions: towers vary their window
  rhythm, size and pane (sky-reflecting, lit, curtained) from one to the next, never one grid on every tower; the
  Qorikancha from above is four separate halls round an open paved court with the curved wall at the west end only,
  never a ring roof; Saqsaywaman is three sawtooth walls of pillowed boulders; towers start 1 km beyond the Qorikancha
  (d1 is about 2 km deep); tram tracks are two straight pairs per lane and end in a loop round a raised stone stop at
  the walk-only core's edge (wording in canon/inca/city_kit.md section 7). r153c corrections: towers are clean and
  well kept, each with ONE regular window rhythm, the rhythm changing only between towers (variation inside a facade
  and weathering words drew a ruined estate); no gold or yellow on any tower; no open river (the Huatanay is a straight
  stone channel in d7); viaducts are flat lintel beams on square stone piers, never arches; the core is asked for in frame
  terms (the lower half of the frame); no towers in d2 behind Saqsaywaman.

## Factbook and story engine, 26 Oct 2026
Files: `canon/inca/factbook.md` (template section A, Levels 1 and 2, data table) and `canon/inca/story-engine.md` (section B). Binding numbers added: national area 2.4 M km2, density 38/km2 (corrected 31 Oct 2026 from 4.2 M and 21, see "World gazetteer"), urban share 61%; Rimaq 7.2 M (largest city), Kitu 3.1 M, Chukiwitu 2.6 M; Council of the Four Quarters 600 delegates (Chinchaysuyu 267, Qullasuyu 167, Kuntisuyu 113, Antisuyu 53), five-year term, elected at Qhapaq Raymi; 14.6 bn worked labour-days a year (state mit'a 14%); guest-cord rate 1 labour-day = about USD 70 (GDP-equivalent about USD 1.0 T); energy hydro 50, solar 22, gas 12, wind 7, geothermal 5, biomass 4. Story-engine secret (the unsaid, not public): the official storehouse stock is 24 months, the ministry's internal count is 14 months. Defence figures follow the Geopolitics section (180,000 professionals, 130,000 conscripts, 1.8% of labour-days).


## Ruling 26 Oct 2026 (expert review): no overhead wires on any Inca rail
Trams, valley trains and rack trains are wireless (batteries and a flush ground contact strip): no masts, catenary or pantographs in any Inca frame. Gondola cabins still hang from their haul rope between towers. Supersedes any earlier line about tram contact wires.

## The negotiated mountain: energy and mining (keeper ruling 31 Oct 2026; binding)
Register: `reviews/fixjobs_r146_inca.json` (grid `mountain`, section technology; not rendered).
- **Consent:** nothing is cut, mined or pumped inside an apu without a despacho (burned cloth bundle) and a bounded consent: one place, one quota, a span of years, tied by a human hand as ONE ochre knot on the metals cord; brown cords for every other place stay unknotted. Coca reading precedes the vote; the Mountain Consent ministry runs it; the Sapa Inca is never shown deciding it.
- **Putuqsi:** worked since the 1540s under bounded consent: one or a few low trapezoid adits, the cone and summit whole (never the riddled hill of our world); no El Tio figure, crosses or spires. Miners may wear lamp helmets; they go bareheaded for the offering.
- **Siting:** works stand on valley floors, plateaus and salt flats, never on a ridge, a snow peak or an apu's upper slope; quarries cut lesser hills in benches and leave the ridge whole. The 3,750 m terrace line is the Qosqo valley's building limit; on the altiplano (Chukiwitu 3,812 m, Putuqsi, the salars) the rule is "flat ground only, slopes and summits untouched".
- **Salar:** bounded evaporation ponds end at a straight row of apacheta cairns (the agreed limit); the salt beyond and the volcano stay untouched.
- **Power:** hydro is run-of-river with the powerhouse inside the rock (no high dams flooding ayllu land); solar rows are raised for grazing and step around huacas; wind stands on the coast AND the flat puna plains, never on ridges. Transmission is buried in stone-covered trenches or run through the rail tunnels: no lattice pylons in any Inca frame (same reason as wireless rail: the apu views stay clear).
- **Copper:** electrowinning halls on hydro power (no smelter stacks or smoke); salmon-pink cathodes in bundles with ochre cord tags; freight in wine-red wagons on wireless rail.
- **Glaciers:** gauge huts with bronze notched staffs at the meltwater lakes; the yearly retreat is shown as a line of small cairns on the bare rock (no numerals); nobody on the ice.

## World gazetteer (keeper ruling 31 Oct 2026; binding)
Files: `canon/inca/world_gazetteer.md` (readable, butterfly logic, one paragraph per state, invented list), `canon/inca/world_states.json`
(114 states and stateless regions from Natural Earth units, alliances, trade routes, flashpoints, military), `canon/inca/city_plan.json`
(Qosqo: 12 district rings on the real Huatanay valley, water, the Qorikancha sacred zone, landmarks, transit). Validate:
`python3 scripts/validate_gazetteer.py inca`. Maps and the interactive atlas draw from these files; no grey "other states".
- **World 2035:** 8.52 billion. Spain is the power hurt most (no Peruvian silver): United Netherlands (all seventeen provinces), Portugal
  never joined to Spain, Catalonia free since the 1640s, Ottoman Commonwealth never partitioned; Brazil at its canon size (230 M, Madeira,
  Pando, Uruguay); Plata Republic and Guarani Republic in place of Argentina and Paraguay; Antillean Confederation, Haiti, West Indies
  Federation; the Pacific Compact's eight smaller coast states are Aotearoa, Fiji, the Melanesian and Micronesian Federations, Ryukyu,
  El Salvador, Nicaragua and Costa Rica (Compact total 380 M). China (1.41 B) holds Hong Kong, Macau and Taiwan; Korea is one state.
- **Corrections:** Tawantinsuyu measures **2.4 M km2** (density 38/km2), not 4.2 M (impossible inside the Angasmayo-Maule borders);
  the Qosqo **valley line is 35 km** (18 stations), not 32. Factbook, fact board data and plate script, encyclopedia row corrected.
- **Borders as units:** Nariño inside (the Angasmayo read as the Mayo river); Loreto, Ucayali, Madre de Dios, Orellana, Pastaza, Beni,
  the Colombian Amazon and Brazil's Amazonas and Roraima are the Amazon Nations; the Southern Nations' line is the Maule, the Atuel
  and the Salado; Rapa Nui and the Galápagos are not Inca (Polynesian Union; Compact reserve).
- **Qosqo place names:** colonial names never existed here. Karmenqa (our Santa Ana), Toqokachi (San Blas), Kayaukachi (Belén),
  Chakillchaka (Santiago), Kachipampa (San Sebastián), Sucsu and Aucaylli (the ayllus of San Jerónimo), Tipón (Oropesa).
- **Suyu and treaties (follow-up, 31 Oct 2026):** the four suyu are drawn as Council quarters with seat-proportional populations
  (40.05 / 25.05 / 16.95 / 7.95 M); Kuntisuyu runs the Pacific slope from Nazca to the Maule valley, Antisuyu the whole montane eastern
  slope. The 1987 nuclear-free zone treaty also binds the Southern Nations, Guatemala, Honduras, New Granada, Australia and New Holland.
- **Qosqo and the terrain:** the plan is clipped to land below 3,750 m (30 m DEM); built footprint about 150 km2, the fact board's
  extra area in the core, Qolqampata and Kayaukachi-Chakillchaka being unbuilt terrace gardens above the line. No station, cable stop
  included, stands above the line.
- **District areas are statistical areas (ruling 1 Nov 2026):** the fact board, atlas and gazetteer keep the canon areas (core 6,
  Qolqampata 9, Kayaukachi-Chakillchaka 12 km2; 160 km2 in all, the board's "built-up area"); city_plan.json records for those three
  `terrace_km2` 1.5, 5.2 and 2.8 (unbuilt terrace gardens above the building line), so `area_km2` = `drawn_km2` + `terrace_km2`.
  Densities are per km2 of district land; the map draws the built footprint. The plate needs no change (it shows district
  populations, not district areas).

## Exchange and influence (1 Nov 2026; binding; Laurent approved the evolution-and-exchange rule)
Source and reasoning: `reviews/influence_inca.md`, `reviews/influence_summary.md` (sections 4, 6, 7.1), `reviews/outside_eyes.md`; ruling log `reviews/influence_rulings_inca.md`. Rule text: docs/03-production-rules.md, "Evolution and exchange rule". The purity test and the F0-F1 cap for Qosqo are withdrawn for Inca images.

**Signature: "foreign insides, Andean skins" ("Runa spirit, Canton technique").** A centralised, moneyless state licenses technique and keeps rite, office dress, script and the calendar closed; everyday life drifts. Qosqo filters, Rimaq absorbs (a creole Pacific port after 465 years of trade), the puna is nearly closed. The Inca Chinese layer is mostly INVISIBLE, inside the machines (chips, cells, drives, display layers, rail and foiler parts), plus tea in tall glasses and porcelain bowls. The visible Pacific dress import is the sheer Manila pineapple-fibre shirt and black Canton cloth shoes. NO Canton padded or quilted jacket on Inca people (that is the Mexica world's signature). In this universe "Mexico" is New Spain's Spanish-speaking, Catholic successor (never the Mexica) and the Philippines' capital is Manila (Maynila belongs to the Mexica universe).

**Context ladder (shares of visible people and objects, local / hybrid / frankly foreign).**
| Rung | L / H / F | Notes |
|---|---|---|
| Qorikancha, state rite, Council, audience, honour guard, Qoyllur Rit'i, Inti Raymi | 95 / 5 / 0 | Foreigners only as guests in their own dress; jobs carry `"influence": false` |
| Ceremony, wedding, ayllu festival, funeral, rutuchikuy | 75 / 20 / 5 | Foreign guests and in-laws in own dress; imported food at the feast edge |
| Family home, elders | 70 / 22 / 8 | Porcelain in the niches, a wok beside the q'oncha, glasses, a Mexican striped blanket |
| Workplace, clinic, lab, rail yard | 50 / 32 / 18 | Canton-licensed machines in bronze casings, plain Canton work basics, foreign-trained staff |
| Qosqo street, market, transit (default) | 60 / 27 / 13 | Crowd of ten: 4 L, 3 H, 2 N, 1 F |
| Youth, nightlife, sport | 42 / 38 / 20 | Fastest borrowing and the loudest revival at once |
| Rimaq port and trade quarter, tourist sites | 40 / 35 / 25 | Frankly foreign quarters, domesticated at the edges |
| Countryside, puna ayllu | 82 / 15 / 3 | Imports only as tools, a plain rain shell, a porcelain bowl; never as rite |

**Mix tags for casting (every street, market, home, youth, food, port, work and leisure prompt).** L = full Andean dress; H = Andean core plus one to three partner pieces; N = plain Canton-made basics at ornament dose 0 with one Andean marker; F = foreign resident or guest in their own dress and patterns, never tocapu, wine-red guest cord. Never three adjacent people with the same tag. Frame quota: at least two frankly foreign and two hybrid objects named by partner form and material (never by brand, never "modern" or "Western"); at least 30 % of people and objects at ornament dose 0; hybrid cells show BOTH halves (an iron wok AND a clay pot; porcelain AND qiru).

**Partners and channels (only states on canon/inca/world_states.json).**
| Partner | Channel | What shows in Inca frames |
|---|---|---|
| China (29 % of trade; 0.7 M residents; Rimaq Chinese since c. 1570) | trade, licensing, students (Chinese taught from 12), residents, intermarriage | invisible chips, cells, drives; Canton porcelain, tall tea glasses, silk linings, black cloth shoes, the soft black-lacquered Canton fold-cloth (no woven border, never a rigid slab), Canton-built cargo trikes and bicycles in ayllu bands, wing-sail freighters; Chinese residents in stand collars with frog toggles; weiqi and xiangqi |
| Philippines (Manila; 0.4 M residents; Hatun Tinkuy seat) | trade, crews, returnees, students | sheer pineapple-fibre shirts (barong on Filipinos, worn under a wrap jacket by Inca), abaca bags, rattan baskets and cane chairs, lumpia, pancit, adobo, limes |
| Mexico (New Spain's successor; with New Granada 1.1 M residents) | the Acapulco-Rimaq route since 1565, residents, tourism (30 % of visitors), media | cacao whisked with a wooden beater, tortilla and mole houses, embroidered blouses and striped rebozo (on Mexicans), striped blankets, marigolds at Aya Marcay, melodramas at home, string and brass bands in Rimaq |
| New Granada | northern rail, border markets | coffee in small cups and coffee sacks, ruana and gaita flute on New Granadans, Kitu border trade |
| Southern Nations (Mapuche) | Maule Cord, students, marriage | silver trapelakucha and pins (Inca adopt a silver pendant), merkén, palin, küpam and makuñ on Mapuche |
| Amazon Nations | Amazon Cord, Larapa community | kené maze linework (its own grammar, never tocapu) on Inca youth linings, cushma on Asháninka, forest fruit and medicine |
| Polynesian Union, Ryukyu, Aotearoa | Pacific Compact, ocean science, tourism | composite va'a and surf at Rimaq, fine line tattoos and red mullu on Rimaq sea crews, bark-cloth wraps on Polynesians, the Ryukyu sanshin in the string underground |
| Brazil (cold rival) | Chiquitania steel line, agronomy students at Moray, media | bright cotton and linen on Brazilians, surdo drum sections at matches, kicked-ball coaching, series on the fold-cloth |
| India and the Gulf (via Canton) | trade | cumin and black pepper (anticucho with cumin), medicines, fertiliser |

**Domain by domain (Qosqo unless noted; L / H / F).**
- **Food** 60/30/10 (street 50/30/20, home 75/20/5): L chuño, potatoes, quinoa, kiwicha, maize, cuy, ch'arki, Orestias, pachamanca, ají, muña; H quinoa noodles from the wok, anticucho with Canton cumin, chuño dumplings, merkén on highland soup; F Rimaq-Chinese noodle and rice houses, Filipino lumpia and skewers, Mexican tortilla and mole houses; tomatoes and limes in those kitchens only. Rejected: beef as a staple, our-world Peruvian colonial dishes.
- **Drink** 55/30/15: L chicha from a small jug into paired qiru, coca and muña; H chicha in Canton porcelain, coca-and-jasmine tea; F green tea in tall glasses, New Granada coffee, Mexican cacao. No bottles with labels.
- **Dress** adults 65/28/7, youth 45/40/15: people_block mix tags; residents in their own dress; rejected on Inca people: ponchos, pollera, bowler, brimmed or peaked hats, the Canton padded jacket.
- **Music** 55/30/15: siku, quena, drums, pututu, Andean electronica; H quena over Canton synth modules, surdo sections at matches; F Mexican, New Granadan and Filipino string and brass bands in Rimaq. Strings and brass stay out of state, ritual and ayllu music; youth break it in the cavern-club string underground (Ryukyu sanshin, a small Inca-made three-string instrument: the 2035 scandal).
- **Sport** 55/25/20: chasqui relay (national), La Raya marathon; H the kicked-ball league (rules from Canton cuju, Brazilian-trained coaches, plain quarter-colour knit shirts, no numbers or logos), mixed Mapuche-Inca palin; F va'a and surfing at Rimaq.
- **Games** 60/20/20: pichca with the five-sided die; weiqi and xiangqi on carved andesite boards; Filipino cards in Rimaq. No gambling for credit.
- **Media** 45/25/30: Runa Simi radio and plaza cloth-walls; Canton serials re-voiced in Runa Simi, Mexican melodramas, Manila music shows, Brazilian series, Compact sea documentaries; never feeds or leader faces (canon), never readable text.
- **Devices** 50/40/10: every device is Canton layers in an Andean skin; the cheap soft black-lacquered Canton fold-cloth for students, couriers and foreigners; never a rigid slab or a keyboard.
- **Architecture** Qosqo 85/12/3, Rimaq 55/30/15: the Inca kit rules; Canton seismic isolators and glass inside; Art Deco carved halls (1930s); embassy compounds built to Inca rules; in Rimaq a Chinese quarter in adobe with Chimú lattice, one Chinese guildhall and one chapel without towers or crosses on the skyline. Never colonial churches, plazas de armas, clay tile, domes, spires or pagodas in Qosqo.
- **Interiors** 65/25/10: porcelain in niches, silk cushions on stone benches, black lacquer cord boxes, Manila rattan, Mexican striped blankets, a wok on the electric ring beside the q'oncha; foreign homes keep a Chinese ancestor shelf or Filipino cane chairs. Still never sofas, office chairs, desks, flat TVs or Western kitchens.
- **Vehicles** 40/50/10: Inca forms with Canton cells and drives; Canton-built cargo trikes and bicycles re-trimmed in ayllu two-colour bands; Chinese wing-sail freighters with Filipino crews at Rimaq. No private cars, no overhead wires.
- **Language and loanwords** 70/20/10: Runa Simi 82 % at home; Chinese the second language of everyone under 40 (taught from 12); Chinese loanwords for tea, silk, chips and machines; Runa Simi words (llama, coca, quinoa, chuño) in Chinese; a Rimaq dock jargon of Runa Simi, Cantonese and Tagalog; Spanish only at home among Mexican and New Granadan residents and at the Kitu border. Renders stay text-free.
- **Religion** Qosqo 90/8/2, Rimaq 75/12/13: one temple (Qorikancha); Canton incense sticks at huaca corners (elders frown); Rimaq-Chinese families keep ancestor tablets beside cords; marigolds of Mexican residents at Aya Marcay; foreign faith buildings only in Rimaq's quarter, never a cross on the skyline.
- **Festivals** 80/12/8: Inti Raymi, Qhapaq Raymi, Situa and Qoyllur Rit'i stay Andean; the Compact fair at Aymoray; Chinese New Year in Rimaq with a lion woven in alpaca by Inca weavers; the Polynesian Heiva at Rimaq.
- **Education** 50/30/20: cord literacy and the yupana; Chinese from 12; about 45,000 students abroad (Canton and Shanghai 60 %, Manila 15 %, Mexico 12 %, Papeete and Aotearoa 8 %) and 22,000 foreign students at home; Canton-co-taught chip labs; Brazilian and New Granadan agronomy students at Moray.
- **Business** 60/25/15: no money, ads or brands; state import houses and the Guest Goods Hall in Wanchaq, where citizens spend day credit wrist-to-bronze-bar on porcelain, silk, tea, cacao, coffee, rattan and spices; Canton goods carry a plain pictorial maker seal, never characters.
- **Youth** 40/40/20: Canton-wave kids (slim black stand-collar shirts under cropped wrap jackets, black cloth shoes, round glasses), Manila returnees (pineapple-fibre shirt over a short anacu), Rimaq sea crews, kicked-ball supporters, the string underground; and, as the other youth strategy, heritage revivalists and apu-protest youth.

**Generation, class, place.** Elders 65+ and officials F0 (glasses allowed); adults 30-60 import at home and stay mostly Andean on the street; youth 14-28 lead. Panaca and officials show imports only as connoisseurship (Canton silk lining inside a cumbi tunic-coat, visible at the cuff; celadon tea at home). Clerks, port workers and engineers are the most hybrid adults; herders and the rural poor the least. Regions: **Rimaq** (7.2 M) is the creole Pacific city, 40/35/25: Chinese and Polynesian quarters, Filipino crews, Mexican traders, chifa-like noodle houses, va'a and surf, foreign faiths behind adobe walls, mixed Chinese-Andean faces; **Kitu** 60/25/15: the northern-Hispanic border in people, coffee and gaita, never in buildings; **Qullasuyu** 70/20/10: Brazilian and Chinese lithium buyers in bonded lodgings at Putuqsi, kept apart; **Kuntisuyu** 70/22/8: Mapuche silver, merkén, palin at the Maule; **Antisuyu** 70/22/8: kené, forest produce, Brazilian miners as the hostile edge; **puna** 82/15/3.

**Bans relaxed (1 Nov 2026):** tomatoes, limes and bell peppers (heritage panels only stay free of them); strings and brass (closed only for state, ritual and ayllu music); eyeglasses (allowed for all); frog toggles (allowed on Chinese and Rimaq-Chinese people, never on Inca officials); the ornament sheet governs Inca-made ornament only; the Qosqo F0-F1 cap; sheep and horses allowed on the coast and in Kitu farms, still never in highland renders; the kicked ball is a partner borrowing, not a defect. **Bans kept:** colonial churches, plazas de armas, crosses, domes, spires, clay tile, round arches; ponchos, pollera, bowler, brimmed and peaked hats on Inca people; gold roofs and gold on anyone; overhead rail wires; private cars; trout (an ecological law protecting Orestias); text, numbers, brands, logos, flags; Greek key (a Chinese key fret IS a meander: Chinese residents get plain silk, cloud panels or toggles); tocapu on foreigners or imports; any single global look.

**influence_block (paste after the variation_block in street, market, home, youth, food, port, work and leisure prompts; stored in canon/inca/influence_block.txt and spec.json; fixjobs_tool pastes it as EXCHANGE unless a job carries `"influence": false`):**
"Tawantinsuyu trades across the Pacific: Canton machines sit inside Andean skins. Mix by place: ritual and puna nearly all Andean, streets about a third hybrid or foreign, youth and Rimaq most mixed; many people and things carry no ornament. Inca add one or two partner pieces: a sheer Manila pineapple-fibre shirt under a wrap jacket, black Canton cloth shoes, round bronze-rim glasses, a Mapuche silver pendant, a soft black-lacquered Canton fold-cloth. Things: Canton porcelain, tall glasses of green tea, an iron wok beside a clay pot, Mexican cacao cups, Manila rattan. Foreigners keep their own dress and patterns, never tocapu, plus a wine-red guest cord."

## Family and the life course (keeper ruling 1 Nov 2026; binding)
Rulings log: `reviews/family_rulings_inca.md`. Plate: `renders/current/inca/family.jpg` (`scripts/script_boards/family_inca.py`).
Grid: `life_course` (jobs I8-137 to I8-145 in `reviews/fixjobs_r147_inca.json`; not rendered). Reader text:
`content/worlds/inca/sections/family.md`. Tags: [A] attested, [AD] adapted, [I] invented. Runa Simi terms in normalised or
chroniclers' spelling, to the Quechua consultant. **Principle:** kinship is a core closure (Meiji/Thai analogy, section
"Exchange and influence"): family life borrows THINGS (porcelain, rattan, coffee at wakes, marigolds) but never RULES;
descent, naming, rites and the dead stay Andean. Rites sit on the ceremony rung (75/20/5), homes on the home rung.

**1. Household and ayllu.**
- **Ayllu [A]:** a kin corporation with a founder (the mallqui in its ancestor room), hanan/hurin halves and shared
  fields; in cities a neighbourhood corporation of a few kancha courts (canon). Every citizen belongs to ONE ayllu for life.
- **Parallel descent [A: Lounsbury, Zuidema, Silverblatt 1987]:** daughters belong to their mother's line and ayllu, sons
  to their father's. A brother and sister belong to different lines; a household of two ayllus is the urban norm ("two
  lines under one roof"; about 6 marriages in 10 cross ayllus [AD: historic ayllus were largely endogamous]).
- **What passes down a line [A base, I scale]:** women's line: cloth, looms and the line's selvage cell; men's line: tools
  and the herd's ear-tassel colours; both: use-rights to ayllu fields and a place in the line's niche wall. Homes are
  allotted, never inherited; day credit is never inherited (it squares to the ayllu storehouse, as at Aymoray).
- **Residence [I]:** at marriage the couple chooses one partner's ayllu as the **house ayllu**, where the home is allotted
  and the household cord hangs (about half choose the woman's). Most households live round one sky kancha court; three
  generations in about 4 households in 10; average household 3.9 people in Qosqo. A married child takes a free room in the
  parents' court or in another court of the house ayllu.
- **Household cord [I on canon]:** one cord on the kitchen reader bar; each member a cream pendant at a fixed place under
  the colour pair of their own ayllu; kept by the eldest woman of the house.
- **Mit'a [canon]:** each adult 18-60 owes about 30 days, called on his or her OWN ayllu's roster even when living in the
  partner's, tied as red knots on the household cord; the full allotment opens when every adult's turn is tied. Credited:
  both parents from birth to the child's rutuchikuy (with a three-day trade week) [I], carers, the sick, everyone over 60.
- **Kin terms [A, Cusco Quechua; the speaker's sex matters]:** mama, tayta; a woman's child wawa (qhari wawa, warmi wawa);
  a man's son churi, daughter ususi; a woman's sister ñaña, brother tura; a man's brother wawqi, sister pana; mother's
  brother kaka. Ayllu members of the parents' generation are addressed mama or tayta.

**2. Naming [I on A: a child name at the first haircut, a new name at coming of age (Garcilaso, Cobo, Molina)].**
- **Structure:** CHILD NAME (rutuchikuy) + ADULT NAME (taken at 15; the everyday name) + LINE NAME (from the same-sex parent;
  never changes, never taken from a spouse). Example: Pillpintu Illari Quispe (child name "butterfly", adult name "dawn",
  her mother's line). Until 15 a child is called by child name and line (Puma Huaman). Everyday form: adult name and line
  (Illari Quispe). Canon names fit the rule (Chaska Illari Quispe, Wayra Cusi Huaman).
- **Address:** Mama or Tayta + adult name for anyone past about 40, elders and office-holders (Mama Ruwaq, Tayta Anka).
  Qhapaq, Coya, Ñusta and Auqui are panaca and court titles only; the Sapa Inca takes a reign name and drops the line name
  (Yawar Titu) [AD].
- **Spoken, never spelled [I]:** with no alphabet, a person on the cord is a cream pendant (place = birth order, colour pair
  = ayllu); the name itself is kept as recorded voice in the household reader and the Great Quipu. Renders never show names.
- **Foreign and mixed families [I]:** foreigners keep their own names and order; in Runa Simi speech the line name goes last
  (Lin Mei is said Mei Lin). The line follows the same-sex parent, foreign lines included: a daughter of a Rimaq-Chinese
  mother is Kusi Mei Lin; a son of a Mapuche father is Amaru Ñamku Painemal; a daughter of a Mexican mother takes her
  mother's first surname. A child whose same-sex parent is foreign is taken into the citizen parent's ayllu by an
  **adoption knot** at the rutuchikuy and keeps the foreign line name.

**3. Birth [canon + A].** Ayllu birth house, upright birth holding a rope, midwife with a bronze Pinard horn, the father and
a grandmother present (canon); a Canton-made monitor in a bronze case beside the horn; hospital only if needed. The family
buries the placenta in the court planter or on the ayllu terrace [A]. The baby is swaddled with a chumpi band, carried in
the lliclla and sleeps in a wooden quirau cradle [A, Guaman Poma]; a Manila rattan cradle in many mixed homes. Until the
rutuchikuy the baby has no name and is a subsidiary on the mother's pendant.

**4. First haircut and naming [A; 2035 detail I].** Rutuchikuy at about one year in the household court: the eldest of
the child's line cuts first (the mother's mother for a girl, the father's father for a boy), then each relative cuts one
lock with small bronze shears and lays a gift on the cloth (folded cloth, a clay llama, a Canton porcelain bowl from Rimaq
kin, a silver tupu for a girl); the hair is kept in a small cloth bundle in a niche; the child name is spoken; the
grandmother ties the child's own pendant and first cream knot (canon). Foreign kin cut a lock too, in their own dress.
**No birthdays:** age is counted in solstices, everyone adds a year at Inti Raymi; the rutuchikuy day is the personal day.

**5. Childhood and schooling [I on canon].** Ayllu wawa wasi day nurseries (1-6) in a sky kancha [AD: Peru's Wawa Wasi
programme]; grandparents keep small children in the court; yachay wasi 6-12 (Runa Simi, school garden, yupana and cords);
district school 12-15 (Chinese from 12, cord literacy); 15-18 upper school or a trade-house apprenticeship; then the long
turn. No uniforms or backpacks (woven shoulder bags); children's fold-cloths in a wool sleeve. Schools close for Aymoray
week and children help on the ayllu fields. Toys: clay llamas, tops, a child's backstrap loom, a small sling for herders'
children, counting games on the cloth, and Canton paper kites flown on the terraces in the August wind.

**6. Coming of age.**
- **Kikuchikuy [A]:** girls at first menstruation, private, in the mother's line: two days at home with the women of the
  line, then a bath, a first full-length anacu and lliclla with the line's selvage cell and her own silver tupu; the women
  of her line propose her adult name.
- **Warachikuy [A as the noble boys' rite of Qhapaq Raymi; AD as universal]:** at Qhapaq Raymi (December) all
  15-year-olds, girls and boys: a dawn footrace down the stone path of Anahuarque hill [A, Molina] from a cairn line on
  its lower slope (the summit untouched), kin of their line tie on their first adult woven chumpi sash, ears are pierced
  for small plain bronze earspools (never shown bleeding), the adult name is announced to the ayllu, and the youth ties
  his or her own first knot on a bracelet with its own bead (the knot-giver rule comes of age). From 15: a voice in the
  ayllu assembly.
- **18 [canon]:** the year-long mit'a turn, the Council vote, marriage and an own household; families tie a red send-off
  cord at the station.
- **Qariwarmi [A: colonial accounts of "man-woman" ritual specialists; Horswell 2005]:** a young person may take the rite,
  line and dress of the other sex at warachikuy; recognised by the Household Cord [I].

**7. Marriage and partnership.**
- **Meeting:** ayllu dances, the long turn, the Yachaywasi, cavern clubs. Families consult the mallqui by coca reading in
  the ancestor room before a wedding (canon).
- **Sirvinakuy, the trial household [A: Andean trial marriage, documented into the 20th century]:** from 18, one to three
  years in a room of one family's court; tied as a subsidiary cord hanging from the host household's pendant; parting is
  an untying without fault or shame; children born in it are full members of their lines (no illegitimacy) [I].
  Median start 24.
- **Wedding [A elements: the sandal (Garcilaso), cloth exchange, the paired qiru]:** in the house ayllu's court, kurakas
  of both ayllus present, occasion dress (canon bride and groom); the groom puts a woven sandal on the bride's right
  foot, she gives him a tunic woven in her line, they drink from a pair of qiru and together tie the new household
  pendant at the reader ("four hands, one knot"); ayni helpers plaster the room and open the pachamanca. Median age 28.
  Never rings, white gown, veil, bouquet, cake, priest or written vows.
- **Household Cord of 1924 [I; also in docs/canon/inca-timeline.md]:** any two adults may tie a household pendant;
  same-sex households are recognised. A child of the other sex takes the line of the nearest same-sex kin who ties its
  first knot: a son of two mothers his kaka's (mother's brother) line, a daughter of two fathers her father's sister's.
- **Mixed marriages [I]:** about 1 Qosqo wedding in 12 has a foreign or treaty-nation spouse (1 in 4 in Rimaq). The tied
  pendant is the legal act; the foreign family's own rite (tea served to the elders by Rimaq-Chinese kin, Mapuche gift
  exchange, a Mexican blessing in Rimaq's quarter) is added, never substituted. The foreign spouse keeps the wine-red guest
  cord until an adoption knot into the house ayllu after three years, then a household-coloured bracelet.
- **Untying (divorce) [I]:** before three elders (one from each ayllu, the house kuraka); each keeps their line's cloth and
  tools; the home stays with the house-ayllu partner; children stay together in one home the elders choose until 15. About
  1 marriage in 6 is untied. Remarriage is free; the widowed remarry after the year of mourning.

**8. Adulthood and work.** Hatun runa [A, Guaman Poma's full adult householder] from 18 to 60: a trade for day credit,
about 30 days of mit'a, ayni between households. Complementarity of the pair (yanantin [A]) without gendered trades in law;
women hold half the Council seats (canon). Care work is credited.

**9. Old age and care.** Age grades after Guaman Poma's ten "streets" [A terms; 2035 ages I]: wawa 0-1, lluqaq 1-5, pukllaq
5-9, pawau pallaq (girls) and tuqllaq (boys) 9-12, sipas and maqta 12-18, hatun runa 18-60, paya and machu 60-80, puñuq
(sleeping elders) 80+. At 60: exempt and credited for life, full allotment for life (no pension is needed). Roles: ayllu
assembly and court elders, coca readers, keepers of the household cord, teachers of weaving and cords, the eldest cut at a
rutuchikuy. Care is at home in the family court, by kin credited as carers, with ayllu nurses (pale green) visiting; there
are no care homes: elders without kin live in the ayllu's **elders' court**, a sky kancha served on mit'a turns [I]. Dress
per canon (deep red for women elders, grey robes for ayllu elders); elders F0-F1 (glasses, porcelain, Mexican
melodramas on the fold-cloth).

**10. Death and funerals [canon + A].** Kin of the dead person's line wash and dress the body, seat it flexed and wrap it
in the line's cloth [A]. Wake at home through the night: pichca with the five-faced die [A], coca, and in many homes New
Granada coffee. On the second or third day kin in black carry the seated bundle on a litter to the ayllu's niche wall on a
lesser-hill terrace; the dead person's pendant is cut from the household cord and laid in the niche (canon); fitted stone
closes it. Husband and wife lie in different walls, each with their line [I]. On the fifth day the clothes-washing at the
river steps of the Huatanay channel ends the first mourning [A, Andean pichca custom]; widows and widowers cut their hair
there [A, Cobo]; close kin wear black for a year, to the next Aya Marcay. No coffin, cross, wreath, hearse or funeral trade
(ayllu niche keepers serve on mit'a); citizens are never cremated. After four generations the bones are gathered into the
ayllu's machay, an ossuary chamber in the hill [A: machay burial caves]. Foreign residents: their own rite in Rimaq's
quarter or repatriation; an adopted foreign spouse lies in the house ayllu's wall.

**11. Mallqui and remembrance [canon + I].** Only ayllu founders and royal ancestors stay unsealed as mallqui (canon), seen
only as seated bundles in tocapu cloth, consulted by coca reading. Each ayllu keeps a **line cord** in its ancestor room:
every member is a pendant, death ties a black knot on it, and after four generations the pendants are coiled into the
founder's niche ("joining the founder"). **Aya Marcay** (the November moon of the dead [A, Guaman Poma]): families eat with
the dead at the niche walls; in the ancestor room the founder's bundle is offered chicha from a qiru; mallqui never leave
the room. Mexican families' marigolds beside the kantuta and Rimaq-Chinese ancestor tablets beside the cords (canon).

**12. Prompt rules.** Rites (rutuchikuy, warachikuy, wedding, funeral, Aya Marcay) carry `"influence": false` and state
their few foreign guests in the scene. Babies swaddled; no blood at birth or ear piercing; a funeral shows only a seated
wrapped bundle, never a face, a lying body or a coffin; mallqui wrapped only. Never birthday cakes, candles, rings, white
gowns, veils, bouquets, wreaths, crosses or hearses. Names are never written.

## Rulings, 1 Nov 2026 (content test)
Inca world expert, on `reviews/content_test_mexica_inca.md`. Tags: [A] attested, [AD] adapted, [I] invented. Binding; the reader edition in `content/` and `docs/canon/inca-timeline.md` were aligned the same day.

1. **How Spain was held off, and when horses, guns, iron and ships came.**
   - 1532 [AD on A]: Pizarro's 168 men (62 mounted) are shadowed to the coast; Atahualpa's generals take stragglers' horses, swords, armour and a few arquebuses (in our 1536 siege Manco Inca's forces captured horses and guns, and Manco rode in battle [A]).
   - 1533-1540s [I on A]: Spanish deserters and castaways, taken into the northern army's service as Manco later took in Spanish refugees at Vilcabamba [A], teach riding, gunnery and smithing. The first mares come with them; horse herds grow in the coastal valleys and around Kitu, never on the puna, where the llama stays the carrier (canon: horses on the coast and in Kitu farms only).
   - 1530s-1540s [I]: Spanish attempts from Panama and, after 1537, from New Granada are turned back on the desert coast and in the Pasto highlands. By the late 1540s Spain, rich in Mexican silver and short of men, accepts the Angasmayo line and trades by pass at Tumbes.
   - Powder and guns [I on A]: saltpetre from the Tarapacá and Atacama nitre fields, the largest on Earth [A], and sulfur from the southern volcanoes [A]; bronze guns cast by Inca smiths, already masters of tin bronze [A]. Guns are state property, kept in qollqa armouries (the Inca stored weapons in qollqa [A]) and issued to mit'a soldiers.
   - Iron and steel [A, I]: the Andes never smelted iron [A]. Captured Spanish iron is reforged from the 1530s. From about 1570 Chinese cast iron and steel tools (chisels, wedges, hoes, pans) come up the Pacific route (Chinese ironware was a staple export to Manila [A]) and are common in mines, quarries and tunnels by 1600; Chinese smiths work in Rimaq [I]. **The 1820s mark the first tool steel made in quantity at home**, for the tunnel masters, not the first steel tools.
   - Ships [I on A]: the balsa sailing rafts of the coast traders [A] keep the coastal trade; from the 1570s Rimaq yards build junk-rigged ocean hulls with Chinese shipwrights; Spanish ships from Acapulco and Manila call at Rimaq under pass. The Pasto skirmishes of the 1840s stay the last shooting war (canon).
2. **Spelling of the five-sided die game: pichca.** Attested games and festivals keep the chroniclers' spelling (pichca, as Aymoray and Situa); ordinary Runa Simi words take the normalised spelling. The drawn family plate (pichqa) must be redrawn.
3. **Faces on public screens.** Only the Sapa Inca's face, and only during a national address; otherwise public screens show hands, landscapes, animals, folk cartoons and the plaza from a distance. Replaces "plaza screens show a face with sound" in Religion and governance.
4. **The Pacific route.** In this world the lane is "the Pacific route" (Rimaq-Manila-Canton, with the Acapulco branch); "Silver Route" is not used. Gazetteer route name and notes changed; the trade map must be redrawn.
5. **Qoyllur Rit'i [I on A].** The pilgrimage as known in our world is a post-1780 Catholic form; this world's form (Apu Ausangate, the Sinakara glacier, the Pleiades, ukuku dancers, no crosses) is invented from attested Andean elements. Tag it so wherever it appears.
6. **Why only 24 signs.** The 24 tocapu signs are the state's closed public sign set (signs, packs, screens), not a full script. Numbers and records live in cords, which quipucamayoc read aloud [A: keepers recited from quipus]; law is recited from the Law Cord (canon); Chinese, learnt from 12, is the written language of trade, science and letters abroad; names are spoken and knotted, never written (canon). The closure is deliberate, like the instrument closure [I].
7. **Brazil.** Portuguese-descended (canon). Amazonian visitors are the lowland Nations, never "Brazilian".
8. **Chinese community.** In Rimaq since about 1570 (with silk at court by the 1650s); the atlas fact board's "since the 1650s" is corrected.
9. **Numbers sweep.** Checked and consistent: nation about 90 M on 2.4 M km² (38 per km²), Qosqo 4.0 M (4.4 %), Rimaq 7.2 M, Kitu 3.1 M, foreign residents 3.2 M, trade shares China 29, Mexico 12, Southern Nations 9, Brazil 9, Philippines 8, Amazon Nations 7, New Granada 7, India and the Gulf 12, Polynesia 4, Alleghania and Rupert's Land 3 (sum 100).
10. **Stand collars.** Officials in office dress (Council, courts, ministries, envoys on duty) never wear a stand collar or frog toggles. A slim stand collar on a wrap jacket or shirt is an allowed partner piece (H) on non-official Inca people, such as a Rimaq trade-house clerk or Canton-wave youth; quilted or padded stand-collar coats stay on Chinese and Rimaq-Chinese people only. The held 1950s envoy-to-China scene must show the camel-wool wrap coat without a stand collar.

## Justice, the arts, historical figures and sport venues (keeper ruling 1 Nov 2026; binding)
After Laurent's directions of 1 Nov 2026 (three new topics; arenas at real 2035 scale, never antique). Tags: [A] attested,
[AD] adapted, [I] invented. All post-1532 personal names and all Runa Simi forms of invented things are provisional, to be
checked by a member of the culture or a Quechua specialist (`reviews/open_questions_inca.md`). Register:
`reviews/fixjobs_r148_inca.json` (grids `justice`, `arts`, `venues` plus venue re-renders; not rendered). Reader text:
`content/worlds/inca/sections/justice.md`, `arts.md`, `notables.md`, `leisure.md`.

### Justice
- **Roots [A].** Inca officials judged by rank: kurakas settled small matters, Inca governors (tokrikoq) serious ones, the
  Sapa Inca's court the gravest; chroniclers report harsh penalties (death, the hiwaya stone dropped on the back, the
  sank'ay wasi pit-prison in Qosqo) and the collective responsibility of officials for their people (Guaman Poma, Garcilaso,
  Cobo; the severity is debated). The maxim ama suwa, ama llulla, ama qella ("do not steal, do not lie, do not idle") is
  [A] as a Quechua saying; its Inca origin is debated. In this world corporal penalties fall out of use in the 1600s and the
  sank'ay wasi closes in the 1760s [I]; the last execution is in 1907 and the death penalty is abolished in 1911 (timeline).
- **Law sources [I on A].** (1) The **Settlement Cord** of 1533 and the Council law of c. 1899 (the constitution: who
  chooses, who makes law, who assents). (2) Statutes as pendants on the **Law Cord**, recited aloud (canon). (3) **Ayllu
  custom**, kept on each ayllu's custom cord and recited by its elders; it binds only inside the ayllu and never against a
  statute. (4) **Treaty cords** (Maule, Amazon). (5) **Case cords**: every judgment is knotted as a pendant and later courts
  cite it by cord and knot (precedent). The **knot-giver rule** is constitutional: no machine ties a legal knot.
- **The record [I on A].** A clerk (court quipucamayoc) ties the case cord during the hearing; the full spoken hearing is
  stored as recorded voice. The cord, not the recording, is the judgment; if they differ, the wool prevails.
- **Courts [I; canon].** Three tiers, always three judges, never one: (a) **ayllu court**, the kuraka and two elders, in the
  ayllu court or assembly hall (household, ayni, noise, water turns, minor theft, the untying of a household); (b)
  **province court**, three professional judges (offences against people or the state, disputes between ayllus, foreigners,
  appeals); (c) **high court** in Qosqo, in a kallanka hall on the edge of the core (Settlement Cord, treaties, Great Quipu
  and knot-giver cases, final appeals). It rules on the procedure of an apu consent, never on the apu's answer. Judges wear
  grey robes with a narrow band of a few cells and sit on low stone stools; parties on benches or mats; no wigs, gavels,
  raised bench, oath on a book or dock. Hearings are public; the accused sits beside an elder of their own ayllu, and
  trained **pleaders** (court rimaq, name provisional) speak for either side. Foreigners have a human interpreter; Amazon
  Nations law governs on Nation lands; the Maule post is under joint Inca-Mapuche wardens.
- **Police [I; canon].** **Ayllu wardens** (navy tunics with reflective cells, hand lamps, unarmed; partly mit'a turns,
  led by professional officers) and **road wardens** (rail, border, ports; professional; the only police with arms, kept
  locked and never on show); about 200 professional wardens per 100,000 people. Inquiries into serious crime are run by
  the tokrikoq's **inquirers**; the injured ayllu may bring any case itself. No secret police, no mass surveillance, and the
  Great Quipu cannot match a person to a place (canon).
- **Punishment and restoration [I on A reciprocity].** Order of remedies: (1) **restitution** in kind or in labour-days to
  the injured household; (2) **ayni repair**: the offender's ayllu owes the injured ayllu work in kind (collective
  responsibility, softened from the attested rule), closed by an exchange of cloth and chicha before both assemblies; (3)
  **penalty mit'a turns**, extra days of public work, tied as red knots with a black subsidiary, served beside ordinary mit'a
  crews with no mark on the person; until they are served the full allotment is held back. **The floor allotment (food,
  home, water, health, transit) is never withheld from anyone.** (4) For violence only, residence in one of **14 work
  houses** (canon): kancha compounds behind one plain wall and one gate, where residents work a trade for day credit, eat
  in a dining hall and receive family visits on mats; terms are counted in years of mit'a turns, reviewed every year;
  about 9,000 residents (10 per 100,000). No long prisons, no cells in renders, no corporal or death penalty.
- **Figures [canon + I].** Homicide 2.1 per 100,000 (factbook); about 7 in 10 cases end at the ayllu court.
- **Famous cases [I].** 1907, the **Huanta case**: a man hanged for a killing is shown innocent when the court cord is
  re-read (a long knot misread as a single), the last execution; the 1911 abolition follows. 1922, the **two weavers' case**:
  two women refused a household pendant win on ayllu custom, the root of the Household Cord of 1924. 1986, the **Qayra
  grey-swap case**: storehouse keepers swapping allotted goods; the first court-ordered knot-by-knot recount of a whole
  district. 2033, the **Larapa recount**: the high court rules that the Great Quipu may flag an error in a hand-tied knot
  but never re-tie it ("the wool prevails"). 2035, **counting, not touching** (open): whether a muon survey of a mountain's
  inside is a count that needs the apu's consent.

### The arts
- **Cloth is the highest art [A].** Cumbi (fine interlocked tapestry, among the densest cloth ever woven) woven by aqllakuna and male
  cumbicamayoc on upright looms, tocapu tunics, cloth burned as offering and given as the state's gift. 2035 [I on A]: the
  **aqlla weaving house** in Hatunkancha (where the acllawasi stood [A]), patron the Qoya, is the national academy of cloth,
  open to women and men; master weavers are ranked by cell count and fineness, never paid by the piece. Art cumbi may invent
  new cells (hundreds of tocapu designs are known [A]); only the closed 24-sign set may be used as public signs.
- **Metal [A on Chimú and Inca smiths].** Silver and tin bronze; 2035 personal ornament is silver or matte bronze (canon,
  gold only historic). The Rimaq silversmith ayllus descend from the Chimú goldsmiths moved to Qosqo [A]; Mapuche silver
  (trapelakucha) is their main borrowing [I]. Public sculpture is abstract or animal (llama conopa forms, carved rock as at
  Q'enqo [A]); **no statues of persons and no portrait monuments** [I, matches the display rule].
- **Pottery and wood [A].** Urpu jars, qiru cups with incised geometric decoration (the figurative painted qiru is a colonial
  form [A] and never appears here [AD]).
- **Music [A instruments; I 2035].** Siku (ira and arka), quena, pinkillu, wankar drums, pututu; harawi song, haylli hymns;
  taki (song and dance as one art). The closure on strings and brass binds state, ritual and ayllu music (canon); the
  **National Siku Orchestra** (about 200 players, panpipes from the great toyo to the small chili [A sizes]) plays in the
  **carved concert hall** of 1984 (2,400 seats, rock-cut in the Toqokachi slope, raked timber seating with wool cushions,
  undyed wool baffles, no stone tiers). Andean electronica and the string underground (Ryukyu sanshin, a small Inca-made
  three-string; the 2035 scandal) are canon.
- **Dance [A forms].** Qhaswa circle dances, wayñu, ukuku at Qoyllur Rit'i, ayllu taki. Colonial forms that never existed
  here [AD]: the scissors dance with violin and harp, the diablada, the marinera, Corpus Christi processions.
- **Theatre [A on Garcilaso; I].** Garcilaso reports Inca tragedies (wanka) and comedies (aranway) by amautas [A, debated].
  In this world the wanka tradition is continuous; **Ollantay**, which our world knows from an 18th-century manuscript of
  debated origin [A], is the classic wanka, never written down, learned by actors from recordings and teachers [I]. The
  colonial Quechua autos and the folk drama of Atahualpa's death [A, our world] never existed; instead the **Cajamarca
  play** is staged every year at Cajamarca on the night of 15 to 16 November, the night Atahualpa did not come [I]. Theatres
  are kallanka halls with raked seating (never open stone amphitheatres); masks only for animals and the ukuku.
- **Literature [A oral genres; I 2035].** With no alphabet (canon), literature is spoken: harawi, wanka, origin cycles, and
  **story cords** read aloud by their keepers (narrative khipus are [A, debated: Collata, Hyland 2017]). The Huarochirí myths,
  which our world knows from a c. 1608 manuscript [A], live as oral cycles in the Huarochirí ayllus [AD]. The **Voice
  Archive** (national library of recorded speech, indexed on cords) holds them. A second literature is written in Chinese by
  Canton-educated Inca authors (novels, essays, science) [I]; it is read abroad and by students, never on signs.
- **Film and screen [I].** Picture halls since the 1910s (Canton and Manila projectors via Rimaq); first Runa Simi film 1928;
  genres: mountain documentaries, ayllu comedies, road films on the Qhapaq Ñan, folk animation (the fox who went to the sky
  feast [A tale]). Screens are woven-light walls (canon). **Faces:** actors appear in picture halls and on home fold-cloths;
  street and plaza screens never show faces except the Sapa Inca's address (canon); no living leader is portrayed by an
  actor. Imports: Canton serials re-voiced in Runa Simi, Mexican melodramas, Manila music shows, Brazilian series.
- **Fashion [I; canon variation system].** Designers are weavers: weaving houses show each season at the **Aymoray cloth
  fair** (with the Compact harvest fair) on a long kallanka walk; youth cycles, Canton silk linings, Manila piña shirts.
- **Museums [I on A].** The **Cord House** (quipu archive in trapezoid niches since the 1700s), the **Cloth House** (cumbi from
  the 1400s on), the **Hall of the Pacific Route** at Rimaq (Canton porcelain since the 1570s; the swords, armour and arquebus
  taken from Pizarro's stragglers in 1532), Chan Chan [A] and Saqsaywaman as conserved sites, Moray a living crop station.
  **Mallqui are persons, never exhibits; no human remains are displayed anywhere.**
- **Patronage [I].** No money and no art market: art is a trade paid in day credit (commissions by ayllus and state houses),
  public art is a mit'a turn on the Public Cloth service (canon), master pieces are state gifts. **Borrowed, by partner:**
  Canton porcelain, silk and ink painting learnt by students; Manila piña cloth and music shows; Mexican melodrama and
  string bands (Rimaq); Mapuche silverwork; Amazonian kené linework on youth linings; Polynesian tattoo and the Heiva at
  Rimaq; the Ryukyu sanshin; Brazilian surdo drums at matches.

### Historical figures (24 entries; the reader list is `notables.md`)
Attested to 1532 (facts kept; regnal dates after Rowe, debated): **Manco Capac and Mama Ocllo** (legendary founders of Qosqo,
c. 1200, myth [A]); **Pachacuti** (r. 1438-1471; beats the Chanka 1438, rebuilds Qosqo, founds Tawantinsuyu); **Topa Inca
Yupanqui** (general from c. 1463, r. 1471-1493; takes Chimor c. 1470, pushes south toward the Maule); **Minchançaman** (last
king of Chimor, taken to Qosqo c. 1470; the root of Rimaq's Chimú crafts); **Huayna Capac** (r. 1493-c. 1527; Angasmayo
frontier, rules from Kitu, the Putuqsi legend; dies of smallpox c. 1527 with his heir Ninan Cuyochi); **Huascar** (Sapa Inca
at Qosqo 1527-1532, taken prisoner 1532; HERE kept alive by the Cajamarca settlement, his line a panaca, d. c. 1550 [I]);
**Atahualpa** (b. c. 1500; wins the civil war 1532; Pizarro reaches Cajamarca 15 Nov 1532 [A]; HERE refuses the meeting, accepted as
Sapa Inca 1533, d. 1561 [I]); **Quizquiz and Challcuchimac** (Atahualpa's generals, beat Huascar 1532 [A]; HERE Challcuchimac
shadows Pizarro to the coast [I]); **Francisco Pizarro** (lands at Tumbes 1532, reaches Cajamarca 15 Nov with 168 men [A];
HERE returns to Panama, dies there in the 1540s [I]); **Manco Inca** (son of Huayna Capac [A]; HERE the first Inca master of
horse, leads mounted companies against the Pasto attempts in the 1540s [I]).
Invented after 1532 [I]: **Kusi Waman** (1545, huacacamayoc who negotiated the first bounded consent at Putuqsi); **Mama
Wayta Quispe** (1558, tambo keeper who closed the roads in the epidemic and began the cream-cord memorial); **Chen Bao** (1574,
Canton shipwright, first junk-rigged Rimaq hulls); **Sumaq Amaru and lonko Pangi Lef** (1814, tie the first Maule Cord);
**Yaku Pari** (1824, tunnel master, first tool steel made in quantity); **Illa Tupaq** (1864, engineer of the first mountain
railway); **Paqari Rimay Apaza** (1911, pleader of the Huanta case, carries the abolition of the death penalty); **Mama Urpi
Sisa Condori** (1924, drafts the Household Cord); **Titu Waman Rimay** (1953, first envoy to China); **Mama Killa Wayra**
(1984, founds the National Siku Orchestra and opens the carved concert hall); **Yawar Titu** (chosen Sapa Inca 2009, the 21st
reign since 1533, canon); **Wayra Cusi Huaman** (2030, chief auditor, frames the knot-giver rule, canon office); **Sisa Amaru
Mamani** (2031, relay anchor, wins the Four Quarters relay at the Compact Games in the new Larapa stadium); **Chaska Illari
Quispe** and **Nina Quyllur Mamani** (2035, Inkap rantin and Minister of the Mountain Consent, canon). **No faces of real
pre-1532 people are ever rendered**; the topic is shown by a code-drawn figure timeline plate (see `notables.md` to_make).

### Sport venues (2035, real scale; guests of the mountain)
- **Principle [I].** Tawantinsuyu (90 M) builds venues on the scale of the largest in our 2035, in the city kit's language:
  broad straight-sided masses, a polygonal andesite foot with trapezoid gateways and flat lintels, matte bronze louvre plates
  above, flat roofs, a few large tocapu cells in one band at the foot. The structure is modern and visible: base-isolated
  frames (Canton isolators [I], Yachaywasi shake-table rules), steel stands with individual seats in the four quarter
  colours by sector, and **spoked-wheel cable roofs** (a bronze-clad outer compression ring, an inner tension ring, radial
  cables, a woven cream glass-fibre membrane) derived from the rope-bridge craft of the Q'eswachaka [A bridge; I lineage].
  Roofs are flat or gently dished, **never domes**; floodlights sit in the inner ring and point down (no light on any apu);
  scoreboards are woven-light cumbi walls hung under the roof showing knotted-cord pendants and pictures. Roofs answer the
  climate: shade at UV 14, shelter from puquy hail, retractable over the ball pitch. Seats are not sold: about half by ayllu
  draw (full allotment), a quarter to supporter ayllus, a quarter to guests (wine-red guest cord) and day credit; entry by
  bracelet at bronze bars. Altitude [A physics]: thin air at 3,400 m speeds sprints and throws, hurts endurance for
  lowlanders; ball internationals go to sea-level Rimaq.
- **Qosqo venues (positions in km from the Haukaypata ushnu, x east, y north; canon/inca/city_plan.json).**
  | Venue | Where | Capacity | Form |
  |---|---|---|---|
  | **Larapa National Stadium** (L9) | +7.7, -0.8, d8 Larapa, valley-rail station | 82,000 | Athletics bowl rebuilt 2026-2030 for the 2031 Compact Games on the 1962 stadium: nine-lane 400 m track, relay exchange zones, grass infield; spoked-wheel roof over all seats, open over the field; 44 m high, below the 60-66 m Larapa towers; 16 trapezoid gateways in a 12 m andesite foot. Home of the Four Quarters relay finish. |
  | **Wanchaq Ball Stadium** (L18) | +4.4, -2.25, d6 Wanchaq flat, 1 km from the interchange | 64,000 | 2019; rectangular, four steep stands close to the pitch; a flat bronze-clad roof frame with sliding panels that close in 12 minutes (hail); home of the kicked-ball league final; surdo sections in the south stand. |
  | **Wanchaq Arena** (L19) | +5.1, -2.6, d6 | 20,000 | 2024; a broad square block 150 x 130 m, 38 m high, vertical walls, flat planted and solar roof on long-span trusses; inside a hanging woven-light screen cube; sipa (the Filipino kick-and-net game), Canton wushu, siku contests, concerts, ayllu dance championships. |
  | **Wanchaq Velodrome** (L20) | +4.2, -2.7, d6 | 6,000 | 2016; 250 m banked track of Canton bamboo laminate under a flat roof; sprint records in thin air. |
  | **Anta Circuit** (L21) | -14.7, +5.4, Anta plain 3,340 m, outside the city near the airship mast | 40,000 seated + 60,000 on banks | 5.2 km road circuit; electric single-seaters built by Rimaq trade houses with Canton drives (team colours in ayllu bands, no numbers); start of the cycle Tour of the Four Quarters; day racing only. |
- **Other cities [I].** **Rimaq Sea Stadium** (92,000, the largest; open bowl at sea level, rammed-earth outer wall with
  Chimú-derived reliefs, a vast flat solar shade canopy on a cable net, no rain roof; ball internationals); **Kitu
  Stadium** (55,000, fixed cable-net roof against equatorial rain); **Chukiwitu** regatta course for solar catamarans (lakeside
  stand of 15,000). The La Raya marathon and the Four Quarters relay run on the Qhapaq Ñan and finish in the Larapa stadium.
- **Bans (venues).** Never stone ruins, antique amphitheatres, stepped stone tiers, grass-banked bowls in the city, colosseum
  arcades, round arches, fortress walls, domes, flags, sponsor boards, jersey numbers or text; never a small or empty venue:
  stands rise far above the people, crowds of tens of thousands, the structure (ring, cables, membrane, louvres) in view.
- **venue sentence (paste in venue prompts):** "a 2035 stadium at full modern scale: tens of thousands of people in steep
  steel stands with seats in navy, green, red and ochre sectors, a spoked-wheel cable roof (a bronze-clad compression ring,
  radial steel cables, a woven cream membrane) shading every seat, floodlights in the inner ring pointing down, woven-light
  screens hung under the roof; outside, a polygonal grey andesite foot with trapezoid gateways and matte bronze louvre
  plates above; never stone tiers, ruins, arches or a dome."

## In-world documents, dates and small facts (keeper ruling 1 Nov 2026; binding)
Reader files: `content/worlds/inca/canon_card.json` (the canon card) and `content/worlds/inca/documents/*.md` (three in-world documents). Tags: [I] invented.
- **Medium [I on canon].** With no alphabet in public life, a typeset in-world document is the English rendering of something spoken or corded: a crier reciting a cord, a radio transcript, a case cord read into the Voice Archive. Chinese is the only written language (trade, science, letters abroad). Documents never quote written signs.
- **Dates [I].** A date is said as the day of the moon (counted from the dark moon as day 1), the moon's name (table in `canon/inca/atlas_factboard.md`) and the year of the reign. The reign year starts at Inti Raymi; the first year of a reign is the one whose Inti Raymi the new Sapa Inca opens. Yawar Titu opened his first in June 2009, so Inti Raymi 2034 to Aymuray 2035 is his 26th year and the year from Inti Raymi 2035 his 27th. Reader pages add the Gregorian date in brackets. 2035 moons open (first dawn at the ushnu after the dark moon): 8 May (Aymuray), 6 Jun (Inti Raymi), 5 Jul (Chakra Qunakuy), 4 Aug (Chakra Yapuy); full table in content/calendars/inca.json.
- **Aymoray at the depot [I].** Each ayllu depot's crier recites the new allotment cord at the tower foot, opened and closed by the ayllu's siku call; the cord hangs until the next dark moon. Day credit above about 90 days is squared on the full-moon night of the Aymuray moon. The two-year chuño reserve turns over at Aymoray: the harvest-before-last comes down and households draw a double measure for four weeks. Allotment table 2035: one more measure of kiwicha a week for children under 12; everyday cloth in two lengths (wool, plus plain Canton cotton for under-layers). In 2035 the storehouse ministry asks every Qosqo depot for a hand count of sacks beside the Quipu's sum, volunteers credited one mit'a day a night (the fuller count of the grey-swap thread; the 14-month secret stays unsaid).
- **Places and people of the documents [I, names provisional].** Ch'illka ayllu, Larapa (depot keeper Mama Asiri; maize fields in the Willkamayu below Calca). Tipón ayllu court: kuraka Mama Tika Usca; water keeper Tayta Mayu Ccahua on mit'a; court quipucamayoc Wayta Pari. Water turns are tied on the navy water cord at the fountain post; the cord at the post is the rota in force.
- **2035 events [I].** 7 July: the Wayra Guard brings down an unmarked survey drone below Ausangate. 8 July: the Minister of the Mountain Consent tells the Council the coca reading at Putuqsi falls in the Chakra Yapuy moon, before the consent audit; the high court hears "counting, not touching" (judgment not before Qhapaq Raymi); the Willaq Umu answers Toqokachi elders that the music closure binds rite, state and ayllu music, not cavern clubs; Qayra beats Huancaro in the city relay final at Larapa. National radio's evening bulletin opens and closes with the pututu.

## Reader round 1 (1 Nov 2026)
Inca world expert, after three simulated readers (15, 19, 23) read the Inca world on a phone for a week
(`work/readers/r1_*/report.md`). Reader text: `content/worlds/inca/` (patches `work/readers/fix_inca_text.json`,
`fix_inca_text_2.json`). Tags: [A] attested, [AD] adapted, [I] invented. Binding; questions for the culture in
`content/open_questions/inca.md` rows 66-79.

- **Popular name.** Shown as "Tawantinsuyu, known as the Inca Empire"; "the Incas" second. Inca was the ruler's title.
- **The year at 18 [I on canon].** Universal, girls and boys: about 1 in 10 serve it in the armed forces (130,000 a year),
  a quarter in the Civil Protection Corps, the rest on the railways, storehouses, care courts and terrace repair. It brings
  the vote; families tie a red send-off cord at the station (family canon).
- **Skipping the mit'a [I on canon].** No prison and no loss of the floor allotment. An untied turn keeps the whole
  household's full allotment locked (canon: it opens when every adult's turn is tied); the ayllu keeps calling; a refusal
  can go to the ayllu court for penalty turns. A few people live on the floor allotment alone: legal, frowned on. Turns are
  served mostly near home; nobody is sent to a mine (the colonial Potosí mita of 1573 never happened [A in our world]).
- **Day credit [I].** Flat: one knot a day in any trade, a surgeon's as a sweeper's; night shifts and dangerous work
  (tunnelling, mountain rescue) tie a DOUBLE knot. Skill is rewarded in rank and honour. Reader answer to "is it money?":
  only for small things; it cannot be lent, earn interest, be inherited, or buy land, homes, staples or labour, and it
  squares to the storehouse above about 90 days (canon).
- **The knot as signature [I].** The bracelet's sensor bead answers only to its owner's thumb; forgery is the grey swap
  (keepers tying knots for goods that never moved).
- **Emigration [I].** Free. 1.6 M citizens abroad (canon). Ayllu membership and the niche-wall place are for life; the home
  returns to the ayllu after a year away; the mit'a pauses; up to 90 days of day credit may be changed into yuan at the
  guest-cord house in Rimaq (1 ld = about 500 yuan, canon rate).
- **Elections up the decimal ladder [I on canon].** One person one vote, once, at the ayllu for an ayllu delegate; delegates
  elect the pachaka's, then the waranqa's, then the hunu's; the hunu delegates of each province elect its Council members,
  half to the hanan bench, half to the hurin. No parties (blocs only); anyone over 18 may stand at the ayllu rung; each rung
  may recall the delegate it sent. The Open Hand calls it "a pyramid of notables".
- **School and teenagers [I on canon].** Stages as in the family canon. Classes from about 08:00, after the frost; afternoons
  in the school garden, workshops and relay or ball training; homework is often a cord to tie and recite. Tests are spoken:
  at 15 a pupil reads a district's accounts aloud from its cords before three teachers. 28 % of a cohort reach university.
  Teen media: Canton serials re-voiced in Runa Simi, Mexican melodramas, Brazilian series, Manila music shows; games on the
  fold-cloth (relay races, weiqi, pichca), never for credit.
- **Software [I].** Written in Chinese (the only written language, canon) by Inca engineers. The knot-giver rule itself is
  written in a **cord notation**: code laid out as a tree of pendants like a quipu, which the Keepers insisted on so that the
  ledger's founding law does not speak a foreign script. Input is by voice and drawn strokes; still no keyboards.
- **Coca [canon, stated].** The leaf is legal (chewed, brewed, read in rites, free at state pharmacies); refining cocaine is a
  serious crime tried by province courts; the cocaine trade runs through New Granada and Brazil; road wardens search the
  northern rail.
- **Rimaq [canon + I].** 7.2 M on the cliffs above the Pacific (our Lima, where the city stands on the Costa Verde cliffs [A]);
  its port on the point our world calls Callao (in-world name open) handles 95 % of sea trade. Because it almost never rains,
  towers wear adobe and rammed-earth skins with Chimú-derived reliefs over steel frames, under shaded flat roof terraces.
- **Where it is on our maps.** The Andes and Pacific coast of Peru, Ecuador and Bolivia, northern and central Chile, north-west
  Argentina and Colombia's southern tip (Nariño); the Amazon lowlands are the Amazon Nations (gazetteer).
- **The peoples conquered just before 1532 [I on A].** The Cañari (punished by Atahualpa's army in the civil war [A]), the
  Chachapoya and the Huanca sided with Spain in our world. Here: a Huanca rising in 1537 and Chachapoya unrest in the 1540s,
  then the **province cords** (1537 to 1550s): own lords and courts, mit'a served at home, forced mitmaq resettlement ended by
  1560. In 2035 Cañari pride is a force in northern politics.
- **The deserters' descendants [I].** A few hundred Spaniards married into northern ayllus; their children joined their
  parents' lines, so no mixed caste formed and the law has no mestizo category; a few men's lines around Kitu carry a Spanish
  line name.
- **Afro-Andeans [AD on A].** No plantation slavery in the Andes, so no Afro-Peruvian coast as in our world. In 1553 a slave
  ship wrecks off Esmeraldas (as one did in our world, the root of Alonso de Illescas's free community [A]); the survivors'
  free community joins Chinchaysuyu by a treaty cord in the 1590s and for three centuries takes in people escaping New
  Granada's mines. About 400,000 Afro-Andeans in 2035 (0.4 %, inside the factbook's "others").
- **Pizarro [canon, stated].** Returns to Panama with nothing and dies there in the 1540s; founds no city.
- **Foreign faiths [canon, clarified].** Practised freely at home anywhere; their buildings stand only in Rimaq's trade quarter,
  with no cross on the skyline.
- **Food [I on A].** The heritage coastal ceviche is raw fish cured in tumbo juice and ají; lime ceviche is Rimaq's hybrid since
  limes came from Manila (so the factbook's "coastal ceviche" and the Food page agree). Highland anticucho is llama heart.
- **Terraces.** Llamas carry, they never plough: terrace work is done by people with the chakitaqlla foot plough (the
  timeline snapshot line "camelids work the terraces" is withdrawn).
- **Mexico and the Pacific.** Mexico is a warm partner with no rivalry; competition on the Pacific comes from New Granada (coast
  trade) and Alleghania (the route). Reader one-liner for **Alleghania**: "the English-speaking republic of eastern North
  America that leads the Atlantic Concert of Atlantic powers".
- **The string underground [canon, stated].** Not illegal: the closure binds state, ritual and ayllu music, not the clubs
  (Willaq Umu, July 2035).


## Caption-check rulings, 10 Nov 2026 (Inca keeper; register reviews/fixjobs_r149_inca.json)
1. **Cajamarca dates [A].** Pizarro reaches Cajamarca on 15 November 1532; the meeting Atahualpa refuses, and so the turning point, is 16 November 1532 (in our world the day of the ambush). Atahualpa was camped at the baths outside the town, never "at Cajamarca" on the 15th: the Atahualpa entry under "Historical figures" above is to read "camped at the Cajamarca baths when Pizarro arrived on 15 Nov 1532 [A]; HERE refuses the meeting of 16 Nov". Plates say "turning point" for the event (site wording); "fork" is only the cord drawing.
2. **Great Quipu hall light [I].** The main cord glows softly and the pendants are sheathed in muted natural-dyed wool with a faint point of light at the knots; the hall is lit mainly by daylight from high slots and its doorway. Never saturated multicolour strands, sparkle or gold glare.
3. **Visitors sheet roster.** One slot per partner except the two neighbouring Nations, shown as pairs: Mapuche woman and man, Amazon Nations (Asháninka) woman and man, Polynesian Union woman, Chinese merchant, Brazilian man, Mexican woman, and the Rimaq clerk who ties the guest cord.
4. **Pichca** stays (ruling 2 of 1 Nov); the family plate's drawn "pichqa" is the only form left to change.

## Photographic prompts and courtyard plants, 17 Nov 2026 (Inca keeper; r155 photo test, reviews/phototest_r155_inca_ruling.json)
1. **Photographic Qosqo is never present-day Cusco.** Walls in any close frame are fitted polygonal grey andesite with hairline joints (rubble pirka only on farm terraces outside the city); no utility poles, overhead wires, clay tiles or concrete block in any frame. People-led frames route to the most photographic model that keeps these; city-kit frames stay on the model that keeps the kit.
2. **Courtyard plants [I].** Kantuta, mutuy, q'olle, queñua and potted herbs (muña); one potted China rose is a legal Canton-trade borrowing, never a rose bed.

