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

OCCASIONS ONLY: men in a long black wrap tunic-coat with a tocapu yoke and a red yacolla knotted on one shoulder (never a poncho); Inti Raymi celebrants in a red tapestry uncu with a tocapu waistband, matte bronze sun-disc pectoral, woven llautu headband (no crown; the red mascaypacha fringe belongs only to the Sapa Inca), sandals, staff; ayllu elders in long grey wool robes with woven sashes and earspools. Women in straight floor-length anacu gowns in purple, black or cream with a tocapu hem and a lliclla pinned by twin gold or silver tupu. Brides in red-and-cream cumbi anacu, twin silver tupu, a flat-folded cream head cloth, one sprig of red kantuta; grooms in a cream tunic-coat, red yacolla, wrapped trousers and sandals. Night out: black knit tunic-dresses with metallic tocapu squares, short capes, boots.

## World grammar (world_block — architecture, materials, signage, street furniture)

WORLD: the Inca are guests of the mountain: peaks and ridgelines untouched; cities fill valley floors, lesser hills carry terraces and carved districts. Towers: kancha compounds stacked 6 to 20 storeys, battered walls of polygonal pillowed andesite, trapezoidal doors and window heads, glass infill, terrace gardens, flat roof gardens or very low thatch-shaped roofs in matte bronze or dark metal (never steep, hipped or tiled). Lintels and corbels, never round arches. Never gold roofs, clay tiles, pyramids, pagodas, domes, spires or crosses; the chakana is the only emblem. Heritage qollqa keep straw thatch, new qollqa have matte bronze roofs. One sacred zone per city, matte bronze with one thin gold band; ushnu in a plaza. Coast: adobe and rammed earth; Titicaca: Aymara stone and totora. Signs: plain glowing panels or tocapu squares. NO TEXT RULE: no letters, numbers, characters, logos or flags.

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
- **Operators and devices:** quipucamayoc in indigo tunics on stone benches knot wool on glowing bronze rails; no office chairs, monitors, keyboards or laptops. Handhelds are palm black-glass slabs in bronze frames; payment by a knotted cord bracelet; households have a bronze-bar cord reader in a kitchen niche.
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

## Economy and interiors (expert panel, 25 Oct 2026)

Reasoning and panel lists: `canon/inca/economy_interiors.md`. Jobs: `work/r61/jobs.json` (`inc_eco_grid`, `inc_int_grid`), captions `work/r61/caption.json`. Not rendered yet. Items marked invented are 2035 fiction; Runa Simi names are left to a Quechua consultant.

- **No coin, no cash, no bank money, no interest; it is credit, not money (invented on Murra's labour-tax, storehouse and ayni economy).** The unit of account is the **labour day** (invented), counted in knots. Four spheres: the **floor allotment** by right (staples, a kancha home, water, transit, health, school, everyday cloth; drawn at the ayllu qollqa depot; cream pendant, verso = allotment); the **full allotment** (durables, devices, travel, festival goods), unlocked when the household's red mit'a pendant is complete (exempt people count as complete); **day credit**, one red knot per day worked in a trade, tied by the workplace keeper (recto = intake), which buys what is not allotted (market goods, crafts, private meals, the club, lessons); **ayni** between households, repaid in kind, knotted by the household that was helped.
- **Four limits (invented):** no lending or interest (debt only up to an ayllu-set limit); day credit above about 90 days is squared to the ayllu storehouse at Aymoray (demurrage); it cannot buy land, homes, staples or another person's hired labour (workshops are ayllu or state houses); citizens only.
- **Prices (invented):** the Council of the Four Quarters approves the allotment table each Aymoray from the Great Quipu's count. Market prices are haggled in days and hours with the **yapa** handful (attested custom). The Quipu nets debts overnight but ties no knot; the buyer ties every trade knot. Known weakness, kept as a story lever: **grey swaps** of allotted goods, which is why the storehouse ministry backs a fuller count.
- **Payment gesture (invented):** a braided wool cord bracelet with bronze beads (one is a sensor bead). Between people: inner wrists pressed together, buyer's thumb presses a bead (= the buyer ties the knot). With institutions: bracelet to a bronze bar or palm slab. Citizens' bracelets undyed or household-coloured; foreigners' **guest cord** is wine red.
- **Storehouses:** a qollqa district on a lesser hill in every city (heritage rows thatched, new rows matte bronze), about two years of staples (chuño, quinoa, maize, ch'arki, cloth) as El Niño and drought insurance (invented quantity); low rounded pale automated carriers. **Vertical archipelago** (Murra, attested principle): each ayllu keeps farms on several floors linked by freight rail; goods move inside the ayllu without exchange as wine transit knots.
- **State dining halls (invented on Inca feasts, tambos and Peru's comedores populares):** one per district, free to anyone including foreigners and the traveller; chicha from a small jug into paired qiru; meals counted at the door bar; cooks serve mit'a turns there.
- **Foreign trade (invented on the attested Chincha merchants):** Rimaq trade houses issue the wine-red guest cord against goods or yuan, valid in the trade quarter, ports, lodging and transit and settled on exit (the FEC model). State export houses sell silver, lithium (bounded consent), copper, alpaca fibre, quinoa and chuño to China through a bilateral clearing account in **silver by weight**; silver never circulates as coin at home. Every pallet has a real cord tag (ochre metals, wine transit).
- **Interiors:** the tower unit is the **sky kancha** (stacked kancha canon made explicit): a stone court open to the sky ringed by four to six one-room houses, one entrance from the core, every door facing the court, no corridors. Andesite lower courses, clay plaster in red or ochre bands, trapezoidal doors, windows and niches, flat lintels, rope-lashed beams, stone pegs, woven mats. Furniture is low (tiana stools, built-in benches, low tables, mats); cloth is stored folded in niches. Kitchen: clay q'oncha on electric elements (no flame), batan grinding stone, cuy pen, cord-reader niche. Sleeping: stone platform with alpaca fleeces, no bed frame or wardrobe. Offices: benches, clay relief models (after Garcilaso's clay model of Cusco), palm slabs, light cords only. Classrooms use the yupana counting board and cords. Wards: low beds, bronze drip stands, oxygen, family on a mat, nurses in pale green wrap tunics (invented), no emblem. Cavern club: carved chamber, single-block andesite bar, chicha in qiru, no bottles. The Qorikancha inner court (the one sacred zone) is a fitted-ashlar court ringed by chambers, with a matte bronze sun disc and ONE thin gold band; no other interior has a shrine. Never sofas, office chairs, desks, monitors, laptops, kitchen cabinets, bed frames or chandeliers.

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
  valley rail line (32 km, 18 stations) and 140 km of trams run the floor; 9 gondola lines (42 km) climb to the terrace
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
  says "steep thatch-shaped roofs" and should be reconciled by the canon owner.

## Atlas chapters 8-11: health, rural life, defence, leisure (atlas panel, 25 Oct 2026)

Prose (encyclopedia entries): `canon/inca/leftovers.md`. Jobs: `work/r109/jobs.json` (`inc_lea_health`, `inc_lea_rural`,
`inc_lea_defence`, `inc_lea_leisure`), captions `work/r109/caption.json`, generator `work/r109/build_jobs.py`. Not rendered.
Tags: [A] attested, **[INVENTED]**. Runa Simi names of invented institutions are left to a Quechua consultant.

- **Health [INVENTED on A]:** care is in the floor allotment and free to guests too; no cross or plus mark anywhere, no wall
  emblem in clinics; nurses and pharmacists in plain pale green wrap tunics; families stay at the bedside on mats [A].
  Neurosurgery is presented as heir to Andean trepanation [A, Inca-era survival ~75-83 %] with a tumi-shaped ceremonial
  scalpel; renders show a draped head, never blood or a wound. State pharmacies sell coca, muña and cinchona bark beside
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
  herd-marking festival with ear tassels and chicha, no animal killed, on its own moon; one-room puna schools with palm
  slabs and an electric school coach.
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
  woven shoulder school bag (never a backpack), palm slab, silver tupu; no wallet, keys or coin.

## Canon changes made by the expert panels (binding)

- World: matte bronze never gold; gold only as one thin band on the single sacred zone (historic Qorikancha inner-wall plating allowed in pre-1900 panels).
- World: no clay tile and no round arches anywhere; lintels, corbels and trapezoids only.
- World: tower typology fixed to the city anchor (stacked kancha compounds, battered walls, flat roof gardens or very low thatch-shaped bronze roofs); stepped wedding-cake, pyramid, pagoda, hipped/flared caps, domes and spires banned.
- World: masonry is polygonal pillowed andesite with sunken joints, not a grid of square tiles; trapezoidal window heads at least on lower floors.
- World: qollqa rule: heritage rows keep straw thatch, new 2035 qollqa get matte bronze roofs.
- World: ushnu stands in a plaza (as in Haukaypata) or on a lesser hill, never on a ridgeline.
- World: no crosses of any kind; the stepped chakana is the only emblem (1950s hospital).
- World: regional architecture: coast (Rimaq) in adobe and rammed earth with Chimú-derived friezes; Titicaca (Chukiwitu) Aymara stone, chullpa towers, totora; Kitu equatorial, wetter and greener, Cañari heritage.
- World: coast (Rimaq) roofs are flat roof terraces with solar shade canopies (rainless desert); the steep thatch-shaped bronze roof is a highland rule and never appears on the coast. Coastal friezes are Chimu-derived reliefs cut into the clay (diamond lattice, stepped waves, fish and seabird rows) in the wall colour; painted tocapu only on livery. (25 Oct, r25 grading)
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

- **Anchor: A / A** — Qorikancha a long ashlar hall under a steep bronze roof, colour-square banners, 30+ people from canon.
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
- **[must] Energy, mining and the 'negotiated mountain'** — The world's ethic (never touch the peaks) collides with 2035 needs: copper, lithium (the Atacama and Uyuni flats are inside the borders), hydro and altiplano solar. This is the visual counterpart of the Great Quipu tension. *Make:* 3x3 grid: a lithium salar with offering cairns, an altiplano solar field, a hydro gorge, the Putuqsi mine mouth ritual, a copper refinery in a valley, a mountain-consent ceremony, a glacier-melt monitoring station, wind on the puna, a wire-saw quarry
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
SCALE: Qosqo holds 4 million. The valley floor is filled wall to wall for its whole length with 6-20 storey stacked kancha towers on straight sightline avenues, carved terrace districts on the lesser hills, the city fading into haze down-valley; trams, gondola lines and rack railway visible at once; rush-hour crowds; people under one fifth of frame height and never in front of the city view; never a hill town, castle, village or a few towers in an empty valley.
