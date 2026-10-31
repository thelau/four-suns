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

PEOPLE (Andean faces, varied ages, no twins): men short-haired in asymmetric wrap jackets of charcoal, indigo or ochre wool with a cord toggle at one shoulder and a chest band of tocapu squares, tapered trousers, trainers; a knitted chullo in cold or rural settings, never brimmed hats. Women in straight mid-calf anacu dresses (indigo, maroon, black) with a tocapu hem, a lliclla pinned by one round silver tupu, a flat-folded head cloth, braids, flats or boots. Elders: deep red dress, patterned lliclla. Children: ochre wrap tops, tapered trousers, knit leg warmers. Workers: storehouse keepers in indigo tunics with quipu cords; couriers in cream knit tops with a chuspa; crews in navy workwear with tocapu bands and soft caps; lamp helmets only for tunnellers. CROWD MIX: 55% heritage dress, 35% mixed, 10% global basics always with a tupu, chuspa or tocapu band.

## Occasion dress (occasion_block — only for festive, ceremonial, night-out, formal panels)

OCCASIONS ONLY: men in a long black wrap tunic-coat with a tocapu yoke and a red yacolla knotted on one shoulder (never a poncho); Inti Raymi celebrants in a red tapestry uncu with a tocapu waistband, matte bronze sun-disc pectoral, woven llautu headband (no crown; the red mascaypacha fringe belongs only to the Sapa Inca), sandals, staff; ayllu elders in long grey wool robes with woven sashes and earspools. Women in straight floor-length anacu gowns in purple, black or cream with a tocapu hem and a lliclla pinned by twin silver tupu. Brides in red-and-cream cumbi anacu, twin silver tupu, a flat-folded cream head cloth, one sprig of red kantuta; grooms in a cream tunic-coat, red yacolla, wrapped trousers and sandals. Night out: black knit tunic-dresses with metallic tocapu squares, short capes, boots.

## World grammar (world_block — architecture, materials, signage, street furniture)

WORLD: the Inca are guests of the mountain: peaks and ridgelines untouched; cities fill valley floors, lesser hills carry farm terraces and long low stone rows along the contours. Towers: sky kancha towers of 6 to 20 storeys, broad square blocks of fitted grey stone about half as wide as tall, walls vertical from the street to a flat roof garden, polygonal pillowed andesite on the lowest two floors, rows of deep trapezoid windows on every floor, open courts with trees cut into the facades every few floors, some upper floors in ochre or rust clay plaster. Roofs are flat: planted, or a flat matte bronze roof plate behind a parapet (never pitched, gabled, hipped, thatched or tiled); heritage qollqa rows alone keep low straw thatch, new qollqa have flat bronze roof plates. The puma core keeps two storeys. Lintels and corbels, never round arches. Never gold roofs, clay tiles, pagodas, domes, spires or crosses; the chakana is the only emblem. One sacred zone per city, matte bronze with one thin gold band; the ushnu is a knee-high dais in a plaza. Coast: adobe and rammed earth; Titicaca: Aymara stone and totora. Signs: plain glowing panels or tocapu squares. NO TEXT RULE: no letters, numbers, characters, logos or flags. Full grammar: canon/inca/city_kit.md.

## Tocapu rule

Tocapu are separate square cells, each a different motif, in bands of 6 to 8; never a Greek-key meander or spiral.

## Ornament

Tocapu: SEPARATE square cells, each a different geometric motif, in bands of 6-8; black-and-white checkerboard (uncu) motif; palette red, wine, ochre-gold (matte), brown, black, cream, navy, green, purple. NEVER a continuous meander.

The code-drawn reference sheet is `canon/inca/ornament_ref.png` (hosted copy: see prompts/ornament_ref_urls.json). Attach it to EVERY render as a reference image, together with the everyday wardrobe sheet. Prompt sentence used: "Reference image 1 is the wardrobe sheet: dress people from it, copy clothing only. Reference image 2 is the ornament sheet: every pattern, border and livery uses only these motifs and colours."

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
- **Treaties**: the Southern Nations (Mapuche) and the Amazon Nations sign on one shared cord, each party tying its own knots, and exchange cumbi cloth. Mapuche envoys wear black küpam, a silver trapelakucha and a trarilonko; the striped makuñ poncho is worn by Mapuche men only, never by Inca people. Amazon envoys wear the brown Ashaninka cushma. **Broadcast**: a pututu conch opens every national address; plaza screens show a face with sound, no text.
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
  12 Huacarpay-Rumiqolqa (edge) 530,000. Totals 4,000,000 on 160 km² built-up = 25,000/km²; capital district 900 km²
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
  electronics; no strings or brass (strings came with the Spanish in our world). National sport: the chasqui relay with a
  knotted-cord baton (stadium in Larapa, city league; a four-quarters race on the royal roads); dry-season marathon over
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
- Food: no tomatoes, apples, limes or bell peppers; ají amarillo or rocoto only; the urpu is carried on the back by a rope through its two low handles and chicha is served from a small jug into a pair of qiru; coca leaf appears (storehouse bales, k'intu).
- Captions: all captions are drawn in code; every render is text-free, timelines included.
- Script and signage: tocapu are a 24-sign ideogram set and the quipu the number system (canon/inca/script_board.png, script_spec.json); in-world numerals are knot numerals only; message bands 1-4 cells, ornament bands 6-8; Chinese second line smaller and never alone; renders stay text-free and exact signs are composited in code. (25 Oct, script board)
- Great Quipu: no body or face (cords only); knot-giver rule (it sums only human-tied knots); brown inside-the-mountain cords dashed and unknotted until a bounded consent (one ochre knot); hall carved in a lesser hill with bronze-cased racks; no office kit, helmets only for tunnellers, no rigs at a peak's foot. (25 Oct, AI ledger panel; canon/inca/ai_tension.md)
- Religion and governance: Sapa Inca as a chosen sacred head of state who assents by the final knot (no crown, throne or gold); Panaca Council, Council of the Four Quarters (hanan/hurin banks, suyu-colour sashes), Inkap rantin, ayllu, outsider tokrikoq, tukuyrikuq audit ("the wool prevails"); law and treaties as tied cords; mit'a as a ~30-day yearly public service recorded in red knots; one sacred zone clarified (huacas, ancestor rooms, burial niches, ushnu are not temples); mallqui shown only wrapped; ceque easement with bronze-stud lines; Qoyllur Rit'i without a Christian layer, ice never cut; sun-disc pectorals matte bronze (occasion_block updated). (25 Oct, religion and governance panel; canon/inca/religion_governance.md)
- Economy and interiors: no coin or cash; credit, not money, counted in labour days (floor allotment by right, full allotment on completed mit'a, day credit for trade work, ayni in kind); four limits (no interest, squared at Aymoray above ~90 days, not for land, homes, staples or hiring, citizens only); wrist-to-wrist bracelet payment, buyer presses the bead; wine-red guest cord for foreigners; silver-weight clearing with China; qollqa districts on lesser hills; free state dining halls; sky kancha interiors with low furniture, niches, stone pegs, q'oncha on electric elements; no office or Western home kit; nurses in pale green, no emblem in wards. (25 Oct, economy and interiors panel; canon/inca/economy_interiors.md)
- City atlas, chapters 1-4: 12 districts in the four suyu with fixed populations, areas and densities (4 million on 160 km² built-up, 25,000/km²; capital district 900 km²); Wanchaq interchange is the main hub with four trunk lines in suyu colours; the navy line crosses the NW rim by rack beside the Qhapaq Ñan; nothing built above the 3,750 m terrace line, no light on any apu; the puma core keeps its 1532 heights; status = floor space and garden, never height; Spanish-free public life (Spanish only as a home language of Mexican and New Granadan residents); demography, languages, mode shares, climate by moon and elevations as on the fact board [INVENTED]. (25 Oct, atlas panel; canon/inca/atlas_ch1-4.md, canon/inca/atlas_factboard.md)
- City atlas, chapters 5-7: transit in the floor allotment, suyu line colours, lines tunnel under passes and stations stay below the 3,750 m line; rack rim halt, qollqa ropeways, chasqui relay halls with drone last leg, Titicaca catamarans, airships that never overfly a snow peak, stop-charged trams without wires; two seasons (ch'irau, puquy) with Qoyllur Rit'i dated by the June Pleiades, Pukllay at the Hatun Puquy full moon, glacier water keepers, Tipón farmed by its ayllu; tourism by allotment, ayllu guest houses with muña tea, guides with a knotted cord staff, the Qorikancha seen only from its maize garden, Moray crop station, Rimaq sea holidays, a Pisaq rack tour line, visitors from Mexico, New Granada, Brazil, the Philippines, Polynesia and China [INVENTED]. (25 Oct, atlas panel; canon/inca/atlas_ch5-7.md)
- Atlas chapters 8-11 (health, rural, defence, leisure): no cross or plus mark in any clinic, staff in pale green; trepanation-heir neurosurgery shown without blood; state herbal pharmacies (coca, muña, cinchona); ayllu birth houses (upright birth); epidemic memorial of cream cords; ayllu schools in sky kancha courts and universal cord literacy; camelid herds only in renders (no sheep, cattle or horses), no tractors, motor-assisted chakitaqlla, regional potato seed banks, herd-marking without killing; defence-only forces in charcoal wool with a red shoulder cord, checkerboard honour guard with bronze star-headed maces, no flags, medals or weapons on show, climbing helmets for rescue teams only, rescue only below the snow line, joint Maule border post; no string or brass instruments, chasqui relay as the national sport, cord key for doors [INVENTED]. (25 Oct, atlas panel; canon/inca/leftovers.md)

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
| City anchor | Krea `ef95a8b2-d488-456f-820d-3bd5cf785f51` | |
| Architecture timeline part 1 | Krea `fb33c1bb-0284-4ab3-b995-f28c07913dfa` | |
| Architecture timeline part 2 | Krea `db5c5218-7db0-4cf7-a54d-1bd528fc8bf9` | |
| Architecture 2035 by building type | Krea `1b146225-7380-4337-970e-be5ba84cac0d` | |
| Wardrobe timeline part 1 | Krea `be755276-71e4-49e2-9f40-ec2d70c40e58` | |
| Wardrobe timeline part 2 | Krea `f38486ec-2f93-4722-b678-c62840cd01ed` | |
| Wardrobe 2035 everyday (MASTER REFERENCE) | Krea `a44add20-da70-4697-9f75-9ff3272e9498` | |
| Wardrobe 2035 occasions | Krea `156ad42c-0221-4a26-af85-24bc038ff1d1` | |
| 2035 in context (street grid) | composite `renders/current/inca/context.jpg` | |
| Cities | Krea `74efedff-d235-4748-87bd-501100501785` | |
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

## Wardrobe variation system, 25 Oct

Why: the 2035 everyday sheet, atlas_people and atlas_tourists read as one uniform. Diagnosis (looked at the renders): (1) people_block describes ONE cut per sex, so every prompt repeats it; (2) the 55/35/10 crowd mix varies only how much heritage, not which garment; (3) one chest or hem band of tocapu on every body, toddlers to elders, in the same place; (4) one head cloth (folded, red or cream) for every woman, no regional headgear; (5) one flat wool and the same indigo, maroon, charcoal palette in every climate; (6) every woman has long braids and one tupu, every man short hair and bare head; (7) no age or fashion cycle, no class or office read beyond "elder = red"; (8) all real variation appears only on foreigners (Mapuche, Amazon, Chinese), so the Inca themselves look like a uniform and visitors like the only individuals. Fix = a strong state core with codified regional markers (the Inca state regulated dress by ayllu and province, so variation here is LEGIBLE and rule-bound, not free), then fashion variation on top.

**Principle (High Castle rule).** The more centralised the culture, the more variation is expressed as *state-readable markers* (province headgear, band colour, office dress) and the less as individual freedom. Inca = high centralisation: region and office are strong and stable; youth and subculture remix INSIDE the grammar; foreign influence is visible but weak in Qosqo and strongest at Rimaq. Never hyper-globalised: no foreign garment replaces a core closure.

**Strong core (never varies).** Silhouette: wrapped or asymmetric closures (wrap jacket, anacu, unku, lliclla, yacolla); no tailored lapels, no trousers with fly-front jeans cut, no skirts split into pollera. Fibre: camelid wool, cotton, no leather as main fabric. Ornament: tocapu = a few LARGE separate cells, each a different motif, never a meander; tupu or cord toggle as fastening. Headgear: bareheaded, folded cloth, headband, knitted chullo or province cap; NEVER caps with peaks, brimmed or bowler hats. No poncho on Inca people. No text, no cross, no gold.

**Variation budget (V1 to V5, by persona).** V1 regulated: officials, priests, judges, honour guard, tokrikoq (office dress fixed, only age and ayllu show). V2 conservative: elders, rural, herders, weavers (strong province markers, almost no fashion; heritage 80%). V3 urban adults (core cut, choose colour, band placement, fabric; 55/35/10 applies). V4 youth 14-28 (fashion cycle, remix, layering, oversize, accessories). V5 subcultures and visitors (own rules). Each persona also has a **foreign-influence strength** F0-F3 (F0 none, F1 a fabric or shoe, F2 a cut detail, F3 a whole foreign outfit, visitors only) and the Inca keep F0-F1 in Qosqo, F0-F2 at Rimaq and ports.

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
**Axis 9: trade partners (vary; no hyper-globalisation).** Mapuche and Southern Nations: treaty respect, strongest influence at the border and the diplomatic quarter (F3 on envoys; Inca adoption F1: a silver pin); poncho makuñ Mapuche only. Amazon Nations: Antisuyu, cushma and feathers (F3), migrants adapt (F1). China: strongest commercially at Rimaq and ports, technical shells, stand collars and slim trousers (F3 on merchants; Inca clerks in Rimaq F2: slimmer stand-collar cut, but wrap closure kept; in Qosqo F1: shoe soles and fabrics); Philippines: barong (F3); Mexico and New Granada: embroidered blouses, rebozo, ruana (visitors and residents, F3); Brazil: bright cotton and linen; Polynesia: plain printed wraps. Guest cord wine red on every foreigner. Conservatism by persona: elders C5 (F0), rural C4, officials C5, urban adults C3, youth C1-C2, Rimaq clerks and traders C2.
**Layout rules for prompts.** Every group must contain at least four different garment cuts and at least three different head treatments (bareheaded, folded cloth, ring headband, chullo, province cap, headband). Vary band placement (hem, cuff, collar, yoke, sash, bag strap, none) and cell count (1 to 8); at most one of three people wears the chest band. Colour is not only indigo, maroon, charcoal: allow rust, green, pink, mustard, cream, black-and-white, brown. Hair: women braids, a bun, loose, short; men short, a single long braid (Kitu), undercut, bare scalp; nobody wears a cap with a peak.

**variation_block (paste after people_block in 2035 prompts that show 3 or more people; stored in canon/inca/spec.json):**
"VARIATION: nobody dresses alike. Mix at least four different garment cuts (wrap jacket, tunic, unku, cropped jacket, quilted wrap coat, cloak knotted on one shoulder, sleeveless vest, plain knit) and three head treatments (bareheaded, folded cloth, ring headband, knit chullo with ear flaps, tall round embroidered cap with no brim, flat woven cap). Province markers: coast people in undyed cotton with red shell beads, Kitu men with one long braid and a ring band, Aymara women with layered tasselled shoulder cloths, Colca women with tall embroidered round caps, selva-edge people in light rust cotton. Tocapu on only some people (at hem, cuff, collar, sash, or bag strap; 1 to 8 large separate cells; many have none). Colours beyond indigo and maroon: rust, green, mustard, pink, cream, brown, black-and-white. Youth wear cropped, oversize or layered cuts with cord bracelets; elders and officials keep regulated dress; foreigners keep their own dress with a wine-red guest cord. Never caps with peaks, brimmed hats or ponchos on Inca people."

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
| **China** (Canton trade since c. 1570) | Largest trade partner, dialogue-partner seat in the Compact, dependency both ways | Largest economy, ~1.4 B | Silver, lithium, copper out by weight through the bilateral clearing account; silk, porcelain, batteries, chips in. Chinese learnt from age 12. Lithium offtake and survey rights at Putuqsi are the friction | [I] |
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
- **Guest cities:** **Rimaq** (trade houses, guest-cord issue, foreign faiths, the Compact secretariat, Chinese and Polynesian quarters); **Kitu** (the northern capital, New Granada and Mexico missions, border commerce); **Chukiwitu** (Titicaca, Aymara science and Brazil's observer); **Putuqsi** (the silver-and-lithium consent city, foreign buyers' lodging, strictly bonded); the Maule bridge post (Southern Nations liaison house).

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
1. **Putuqsi (the negotiated mountain):** the 2035 consent vote on the Great Quipu's request to count the inside of the mountain; China and Brazil press for survey rights and lithium offtake, which would give foreigners the count the knot-giver rule forbids; the apu may refuse.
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
Source of truth: `canon/inca/city_kit.md` (four building types, district height bands, 17 landmark positions, three fixed
skyline viewpoints, ban list, paste-ready wording); audit `reviews/citykit_audit_inca.json`.
- **T1 sky kancha tower** 6-20 storeys: broad square block (height:width 1:1 to 2:1), walls vertical to a flat roof garden,
  polygonal andesite foot flush with coursed grey stone above, deep trapezoid windows on every floor, a double-height open
  court with trees every 4-6 floors, about one in three with ochre or rust plaster upper floors. **T2** the two-storey 1532
  core, 3-8 storey court blocks and long kallanka halls (civic, transit, market). **T3** contour rows: long low stone rows on
  the lesser hills below 3,750 m between farm terraces, rock-cut halls. **T4** qollqa rows: heritage round with thatch, new
  square with flat bronze roof plates.
- Heights by district (city_plan.json): core 2 storeys, Qolqampata 3-5, Toqokachi 6-10, Karmenqa 6-12, Kayaukachi 8-14,
  Wanchaq and Larapa 18-20 (tallest), Rimaqpampa 10-14, Qayra 6-12, Huancaro 8-14, Tipón 10-14, Huacarpay 6-14 clusters.
- Skyline views: V1 down-valley from Saqsaywaman (Ausangate on the horizon left of centre), V2 across from the southern
  rim (core and Saqsaywaman left, Wanchaq centre-right, Pachatusan right, no snow peak), V3 Haukaypata street level (Qorikancha
  roof line ahead, towers only beyond the core). Supports: gondolas on slim square stone-clad pylons, never lattice.
- Prompt words withdrawn: battered, stacked (buildings), shaft, setback, tier, terraced (buildings), terrace gardens/district/
  station, lid, very low roof, glass infill, stepped ushnu; 'pyramid' never. Core block line: "Qosqo: broad square grey-stone
  blocks, vertical walls, trapezoid windows, flat roof gardens; bare upper slopes."

## Factbook and story engine, 26 Oct 2026
Files: `canon/inca/factbook.md` (template section A, Levels 1 and 2, data table) and `canon/inca/story-engine.md` (section B). Binding numbers added: national area 2.4 M km2, density 38/km2 (corrected 31 Oct 2026 from 4.2 M and 21, see "World gazetteer"), urban share 61%; Rimaq 7.2 M (largest city), Kitu 3.1 M, Chukiwitu 2.6 M; Council of the Four Quarters 600 delegates (Chinchaysuyu 267, Qullasuyu 167, Kuntisuyu 113, Antisuyu 53), five-year term, elected at Qhapaq Raymi; 14.6 bn worked labour-days a year (state mit'a 14%); guest-cord rate 1 labour-day = about USD 70 (GDP-equivalent about USD 1.0 T); energy hydro 50, solar 22, gas 12, wind 7, geothermal 5, biomass 4. Story-engine secret (the unsaid, not public): the official storehouse stock is 24 months, the ministry's internal count is 14 months. Defence figures follow the Geopolitics section (180,000 professionals, 130,000 conscripts, 1.8% of labour-days).


## Ruling 26 Oct 2026 (Opus review): no overhead wires on any Inca rail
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
