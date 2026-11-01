# Inca: economy without money, and interiors (Tawantinsuyu, 2035)

Expert panel, 25 Oct 2026: Andean economic historian (reciprocity, qollqa storehouses, redistribution, mit'a, ayni,
vertical archipelago), futurist / fintech designer, production designer for interiors, architect of kancha courtyard
homes and stacked kancha towers, textile, urban planner. Roadmap items "Economy without money; storehouse credit" and
"Interiors: home, office, Qorikancha" (docs/07-roadmap.md, Inca). Render jobs: `work/r61/jobs.json` keys
`inc_eco_grid` (prompt 3,192 chars) and `inc_int_grid` (3,181 chars). Both are 3x3, 16:9, 4K, max, opaque, refs =
everyday wardrobe sheet a44add20 + Inca ornament sheet (same as r48). Captions: `work/r61/caption.json`. Not rendered.
The roadmap asked for a 3x2 economy grid. We made it 3x3 because nine panels are needed to cover household, city and
export.

**[attested]** = documented for the Inca or in living Andean practice. **[invented]** = a 2035 rule we derived from
the 1532 divergence; it is fiction and goes to a Quechua consultant and an economic historian before filming. Runa
Simi names for invented things are left to that consultant.

## 1. The argument (economic historian, futurist)

- **What the Inca actually ran [attested].** There was no money and, in the highlands, almost no marketplace. The state
  took its revenue in **labour**, not goods. The mit'a was turns of work on state and temple fields, roads, storehouses
  and in the army, and the state repaid it with food, chicha and feasts (Murra 1956/1980; Morris and Thompson on the
  chicha and feasting at Huanuco Pampa). Ayllus fed themselves by holding land on several ecological floors at once:
  puna herds, potato and maize valleys, coca and fruit in the yungas, fish on the coast. This is Murra's "vertical
  archipelago" (1972). Between households, **ayni** is help given and returned in kind; **minka** is shared work for
  the community. Storehouses (**qollqa**) stood in long rows on cool, windy hillsides: hundreds at Huanuco Pampa and
  some 2,400 at Cotapachi (Cochabamba). They held freeze-dried chuño, maize, ch'arki, cloth and arms. D'Altroy and
  Earle (1985) call the system "staple finance", with fine cumbi cloth, Spondylus shell (mullu) and metal as "wealth
  finance" given as political gifts. Real merchants existed only at the edges: the Chincha seafaring traders on the
  coast (Rostworowski 1970) and the mindalaes of the Quito region (Salomon 1986).
- **What changes after 1532.** In our history coin, tribute in silver and the market arrived with Spain. Here they never
  did. Trade with China on the Pacific route (canon map) brings in foreign currency, but only at the coast, as it did
  for the Chincha. So the 2035 economy is the old one scaled up: labour in, allotments out, reciprocity between
  households, and trade kept at the edge.
- **The honest part (futurist / fintech).** A city of four million cannot run without a **unit of account**, and we do
  not pretend otherwise. Tawantinsuyu has no coin, no cash, no bank money and no interest. It does have a unit: the
  **labour day** [invented; name left to the consultant], counted in knots. That makes the system closer to mutual
  credit (Switzerland's WIR network since 1934; Sardex), time banks, demurrage money (Worgl 1932-33), China's
  tourist-only Foreign Exchange Certificates (1980-1995) and Cold War bilateral clearing (Soviet-Indian rupee trade)
  than to cash. We call it **credit, not money**. Four limits below keep it from becoming money.

## 2. How the moneyless economy works in 2035

| Sphere | What it covers | Record on the cord | Basis |
|---|---|---|---|
| **Floor allotment** (by right) | Staple food, a home in the ayllu's kancha, water, transit, health, school, everyday cloth. Drawn weekly at the ayllu's qollqa depot; the bracelet touches a bronze bar | Cream household pendant, verso (back) side = allotment | Storehouses fed mit'a workers, the army and the needy [attested]; a universal floor for everyone [invented] |
| **Full allotment** (on duty) | Durables, devices, long-distance travel, festival goods, an extra room. Unlocked once the household's mit'a pendant is complete for the year. Exempt people (new parents, carers, the sick, over-60s) count as complete | Red mit'a pendant tied by the ayllu quipucamayoc (governance canon) | [invented] on the attested mit'a |
| **Day credit** (work in a trade) | Everyone works as a kamayuq (specialist) in an ayllu house or a state house. The workplace keeper ties one red knot per day worked on the worker's own cord. Day credit pays for what is not allotted: market goods, crafts, private meals, a night at the cavern club, lessons, extra travel | Red pendant, recto (front) side = intake | Kamayuq specialists [attested]; day credit [invented] |
| **Ayni** (between households) | Help with a house, a harvest or a wedding, repaid in kind and never in day credit. The household that was helped ties the knot on each helper's cord | Red subsidiary on the helper's cord | [attested] practice; knot form [invented] |

**Four limits: why this is credit and not money [invented].**
1. **No interest and no lending.** There are no banks. A cord may run into debt only up to a limit set by the ayllu
   assembly.
2. **Squared at Aymoray** (the May harvest festival). Day credit above a cap of about 90 days goes back to the ayllu
   storehouse. Debts inside the limit roll over. Demurrage logic: nothing can be hoarded.
3. **Not for land, homes, hiring or staples.** Land belongs to the ayllu (and the apu). Nobody may hire another person
   privately for profit; workshops are ayllu or state houses, and working alone is allowed. Staples are allotted, not
   bought.
4. **Citizens only.** Foreigners hold a separate guest cord (below).

**Prices [invented].** Each Aymoray the Council of the Four Quarters approves the **allotment table** (per household
size and ecological floor), using the Great Quipu's count. In the market, prices are haggled in days and hours, and
the vendor adds the **yapa**, the extra handful [attested Andean market custom]. Overnight, the Great Quipu nets
everyone's debts against each other, as a mutual-credit clearing house does, but it ties no knot of its own. Every
knot in a trade is tied by the buyer (the knot-giver rule, ai_tension.md).

**Payment gesture [invented].** Every citizen wears a braided wool cord bracelet with bronze beads, one of which is a
sensor bead. Between two people, buyer and vendor press inner wrists together and the buyer presses a bead with the
thumb. That press is the buyer tying the knot. With an institution (depot, dining hall, tram), the bracelet touches a
bronze bar or a palm slab. This extends the earlier canon ("payment by a knotted cord bracelet touched to the slab").
Citizens' bracelets are undyed or household-coloured; guest bracelets are wine red (wine = goods in transit,
script_spec colour key).

**The weak point (the panel's own critique).** "One day is one day, whoever works it" [invented rule] is fair but runs
into the problem that sank Robert Owen's labour notes in the 1830s: a surgeon's day and a porter's day are not the
same. The world's answer is that scarce skills are assigned through mit'a and the ayllu, not bought with pay. The
known cost is **grey swaps**: allotted goods traded informally, as under every ration system. This is a story lever.
The storehouse ministry wants a fuller count to stop the swaps, which is why it is the Great Quipu's strongest ally
(ai_tension.md, supporters).

**Vertical archipelago in 2035 [attested principle, invented form].** Each ayllu still holds farms on several floors
(puna herds, valley potatoes and maize, yunga coca and fruit, some coastal fishing). Rack and freight rail link them.
Goods move inside the ayllu without any exchange and are recorded as wine-red transit knots at the ayllu depot.
Puna wool goes down; maize, coca and fruit come up.

**Storehouses [attested placement, invented scale].** Every city has a qollqa district on a lesser hill, cool and
ventilated as the Inca built them. Heritage rows keep straw thatch; new rows have matte bronze roofs (canon). The
district holds about two years of staples as insurance against El Niño and drought: chuño keeps for years [attested],
plus quinoa, maize, ch'arki and cloth. Low, rounded, pale automated carriers run on tracks (no cab, no tracks, no
claws: r38 lesson).

**State dining hall [invented on attested bases].** Inca state feasts fed mit'a workers with food and chicha, and tambos
fed travellers on state business. Our-world Peru has its comedores populares, the community kitchens women have run
since the late 1970s. In 2035 every district has a hall: long andesite tables and benches, food from clay pots, and
chicha poured from a small jug into paired qiru. It is free to anyone, foreigners included. Meals are counted at the
door bar (verso). Cooks serve their mit'a turns there.

**Foreign trade and the guest cord [invented on the attested Chincha merchant guild].** Rimaq's trade houses are heirs
to the Chincha traders. A foreign merchant (Chinese, Polynesian, Mapuche, Amazonian) deposits goods or yuan and gets a
wine-red **guest cord**, valid in the trade quarter, ports, lodging and transit; the balance is settled on exit (the
FEC model). State export houses sell silver (Putuqsi, under a bounded consent), lithium (salars, one ochre consent
knot), copper, alpaca fibre, quinoa and chuño to China. Settlement runs through a **bilateral clearing account
denominated in silver by weight**. Imports are chips, machine tools, ship parts and tea. Silver never circulates as
coin at home: it is a commodity and a diplomatic gift. Every pallet carries a real cord tag (ochre for metals, wine for
transit; script_spec packaging).

**What the traveller notices.** No prices, no tills, no wallets, no shop fronts selling brands. Everyone wears a cord
bracelet. Vendors add a handful. People talk about "days". She arrives with no cord, is fed at the dining hall (no one
is refused), and someone has to take her to a trade house for a guest cord. That is a ready-made scene.

## 3. Interiors: the grammar (architect, production designer, textile)

- **The stacked kancha [attested unit, 2035 stacking per canon].** A kancha is a walled court ringed by one-room houses,
  each of which opens only onto the court, with a single entrance (the Ollantaytambo blocks). In the 6-20 storey towers
  each level or pair of levels is one **sky kancha**: a stone court open to the sky through the setback above, four to
  six one-room houses, and one entrance from the stair and lift core, for one extended family. Rooms have one use each:
  a kitchen house, sleeping houses, a store, and an ancestor room in founder kanchas (religion canon). This is the
  biggest visible difference from our flats: no corridors, and every door faces the shared court.
- **Materials [attested].** Andesite lower courses; clay plaster above, painted in red and ochre bands (paint traces
  survive on Inca walls); trapezoidal doors, windows and niches; flat lintels; timber beams lashed with rope, not
  nailed; stone pegs projecting from walls for hanging (Machu Picchu, Ollantaytambo); woven mats on stone floors.
  In 2035, glass sits in trapezoidal frames.
- **Furniture.** Kept low: tiana stools, benches built into the walls, low tables, floor mats and a lot of textiles.
  Cloth is kept folded in niches, as the Inca stored it. Never sofas, office or swivel chairs, desks, monitors,
  laptops, Western kitchen cabinets, bed frames or chandeliers (prompt-lessons office ban).
- **Kitchen [attested q'oncha].** The clay q'oncha with two or three pot holes is still used across the Andes. In 2035
  electric elements sit inside its clay body, with no flame, because indoor smoke is a real health problem at
  altitude. There is a batan with its rocking uña stone, a cuy (guinea pig) pen in a corner [attested], urpu jars, a
  cold-store niche and the household cord reader in a niche (canon).
- **Sleeping room.** A raised stone or adobe sleeping platform with alpaca fleeces and blankets [living Andean
  practice], clothes folded in niches and bags on stone pegs. No bed frame and no wardrobe.
- **Terrace office.** Architects on benches around a clay relief model of the valley. Garcilaso describes a clay model
  of Cusco and its surroundings made for the Inca [attested]; planners would still work that way. Palm slabs and dark
  glass in niches show light cords only.
- **Storehouse ministry desk.** A public counter, not a desk: a keeper on a stone bench behind an andesite counter shows
  a citizen her own household cord, which is the original (governance canon: "the wool prevails"). Niches of coiled
  cord bundles.
- **Qorikancha inner court [attested plan].** A court of fitted ashlar ringed by chambers for Inti, Killa, the stars,
  Illapa and the rainbow, with a stone basin at its centre. A matte bronze sun disc sits in the far chamber, and the
  ONE thin gold band runs along one wall course (world rule). Noon and wide, so it differs from the dawn close-up in
  `inc_rel_grid` panel 1. It is the one sacred zone; no other interior has any shrine.
- **Classroom [attested yupana].** Children on mats move maize kernels on a yupana (the counting board drawn by Guaman
  Poma) and tie coloured cords. Numeracy is taught in knots.
- **Hospital ward [invented uniform].** Low beds with alpaca blankets, bronze drip stands and oxygen units (altitude), and
  family members sitting on a mat by the bed (Andean family care). Nurses wear plain pale green wrap tunics. There is
  no emblem in the ward: the health sign is never a cross, and the chakana is kept off clinical walls so it cannot read
  as one.
- **Cavern club [canon street grid].** A chamber carved into a lesser hill, with a bar cut from one andesite block.
  Chicha is poured from a jug into paired qiru, with no bottles (bottles bring labels), and thin glowing cord lines on
  the ceiling echo the Great Quipu. Dress follows the occasion_block night-out line.

## 4. Panels (row-major = caption order)

### inc_eco_grid: "Economy without money: storehouse credit"
| # | Caption | Staging | What it says |
|---|---|---|---|
| 1 | Storehouse allotment | Hillside depot; keeper hands mother and son sacks of chuño and quinoa; bracelet to bronze bar | The floor allotment, by right |
| 2 | Labour-credit cord | Close: palm slab with red and green light cords; household cord with one new red knot; bracelet | The unit is a day, counted in knots |
| 3 | Ayni work day | Kancha court; neighbours re-plaster a wall; host grandmother ties a red knot on a helper's cord | Reciprocity between households |
| 4 | Paying at a stall | Covered stone market; wrist-to-wrist bracelet touch; vendor adds the yapa | The payment gesture; no tills or prices |
| 5 | State dining hall | Two hundred people at andesite tables; clay pots; bracelets at the door bar | Nobody goes hungry, the traveller included |
| 6 | Qollqa district | High view; thatched and bronze-roofed storehouse rows; carriers; Qosqo of four million to the haze | Redistribution at city scale; carries the scale rule |
| 7 | Vertical archipelago freight | Puna rail station; lowland maize, coca, fruit up; alpaca fibre down; llamas | Murra's archipelago on rails |
| 8 | Rimaq trade house | Adobe hall, fog light; Chinese merchant and Inca official over samples; wine-red guest cord | Trade at the edge, as the Chincha did |
| 9 | Export silver and lithium | Rimaq bonded warehouse; silver ingots and lithium bags with ochre cord tags; wing-sail freighters | What China pays for; consent-bound metals |

### inc_int_grid: "Interiors: home, office, Qorikancha"
| # | Caption | Staging | What it says |
|---|---|---|---|
| 1 | Kancha courtyard home | Sky kancha on an upper tower floor; four one-room houses; grandmother at a backstrap loom; children on mats | Home is a shared court, not a corridor of flats |
| 2 | Kitchen: q'oncha stove | Clay q'oncha on electric elements; grinding stone; cuy pen; cord bar in a niche | Heritage kitchen, 2035 energy |
| 3 | Sleeping room niches | Stone platform with alpaca fleeces; clothes in niches; bag on a stone peg; window to a snow peak | No bed frame, no wardrobe |
| 4 | Terrace office | Architects on benches round a clay relief model; doors to a terrace garden and the city | Work without office kit |
| 5 | Storehouse ministry desk | Keeper behind an andesite counter shows a woman her household cord; niches of coiled cords | The citizen sees the original |
| 6 | Qorikancha inner court | Noon; fitted ashlar court ringed by chambers; bronze sun disc; one thin gold band; basin; two priests | The one sacred zone, as architecture |
| 7 | Classroom: yupana and cords | Children on mats with yupana boards and cords; woman teacher | Numeracy in knots |
| 8 | Hospital ward | Low beds, bronze drip stands, oxygen; nurses in pale green; family on a mat | Care at altitude, no cross |
| 9 | Cavern club bar | Carved rock chamber; single-block andesite bar; chicha into paired qiru; dancers; cord lines of light | Night life in the hill |

## 5. Discipline notes

- **Economic historian.** Every mechanism has an Inca root: labour as tax, staple and wealth finance, hillside qollqa,
  ayni and minka, the vertical archipelago, Chincha and mindala traders at the edges, yapa. The inventions sit where
  conquest broke continuity in our world: coin and markets never arrived, so the labour unit had to grow up instead.
  What we did not do: no coins "of the Inca", no barter-only fantasy at a scale of four million, and no claim that
  khipus recorded prices (there is no evidence they did).
- **Futurist / fintech.** The design is coherent as mutual credit with demurrage plus a universal basic allotment. The
  four limits are what stop it turning into money. The guest cord copies a real precedent (FEC). Bilateral clearing in
  silver weight is plausible for a state that exports silver and has no currency of its own. Risks to watch: grey
  swaps (kept as story), and the Quipu's overnight netting, which makes the AI the de facto central bank. That is the
  episode's tension, priced.
- **Production designer.** In nine frames the economy is shown by three things: the bracelet, the bronze bar and the
  cord tag. There are no screens with numbers, no prices and no packaging text (kraft plus cord tags). Interiors are
  low, textile-heavy and lit through trapezoids, with a NEVER line against the office and home kit the model defaults to.
- **Kancha architect.** The sky kancha is the typology the towers already imply: courts in the setbacks, single-room
  houses, one entrance. It answers how 4 million people live in 6-20 storeys with ayllu life intact.
- **Textile.** Bracelets are braided wool with bronze beads; citizens' undyed or household-coloured, guests' wine red.
  Nurses' pale green wrap tunics are new [invented]. The trade official wears the occasion_block formal look (black
  tunic-coat, red yacolla). The Chinese merchant wears a plain dark jacket, never a suit; frog toggles and stand collars belong on Chinese and
  Rimaq-Chinese people (amended 1 Nov 2026), never on Inca officials. No gold on anyone.
- **Urban planner.** Qollqa districts sit on lesser hills (never ridgelines) and are served by freight track and tram.
  Eco panel 6 carries the Qosqo scale rule. Dining halls are on district plazas. Rimaq's trade quarter is the only
  place with foreign currency and foreign faiths (religion canon).

## 6. QA watch list (image-qa after render)

Coins, notes, wallets, card terminals, tills, price tags or numbers on screens; any text on kraft packs, cord tags or
crates; gold or yellow brass on bronze bars, bracelets, sun disc or racks (the silver ingots must read silver, not
gold); a second gold band, or gold anywhere outside int panel 6; office chairs, desks, monitors, laptops, sofas, bed
frames, kitchen cabinets, chandeliers; a cross on the ward or the Qorikancha; spires, domes or steep hipped roofs in eco
6; a Western suit on the merchant, or a frog-clasp robe on an Inca official (1 Nov 2026: frog toggles on Chinese people are correct); carriers that read as forklifts with cabs or as
excavators; tocapu meanders on workwear (the r48 lesson); bottles with labels in the club; clone faces; the Qorikancha
reading as a church cloister (round arches, a fountain statue); city scale in eco 6.

## 7. To check with advisers before filming

An Andean economic historian on the day-credit unit and the four limits; Quechua names for the labour day, the
allotment table, the guest cord, the sky kancha and the dining hall; Chincha and Chinese community advisers for the
Rimaq trade house; Qorikancha chamber layout (Bauer 2004).
