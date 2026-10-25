# Mexica: economy and money, and interiors, in 2035

Expert panel, 25 Oct 2026. Members: economic historian of the pochteca, cacao and quachtli currency, the Tlatelolco
market and the tribute system; futurist / fintech designer; production designer for interiors; architect of the tezontle
tower kit and calpolli flats; textile; urban planner. This covers two roadmap [should] items (docs/07-roadmap.md, Mexica).
Jobs are in `work/r60/jobs.json`: `mex_eco_grid` (prompt 3,186 chars) and `mex_int_grid` (3,174 chars). Both are 3x3,
16:9, 4K, max, opaque, with refs = everyday wardrobe sheet 30fa30e0 + the Mexica ornament sheet (same skeleton as
work/r47). Captions: `work/r60/caption.json`. Not rendered. Prompts keep the "PANELS: 1 ... 9" numbering, "Panel 1 is
wide" phrasing and a NEVER tail, so `work/single_from_grid.py` can build single-panel fixes (tested).

Tags: **[A]** attested (Sahagún Book 9 on the pochteca, the Codex Mendoza tribute pages, Cortés's second letter and
Bernal Díaz on Tlatelolco, Durán, the 1545 Tlaxcala price list; Berdan and Smith for the economics). **[A→2035]** attested
and carried on. **[INVENTED]** a 2035 invention by this panel, marked the same way in docs/canon/mexica.md. Nahuatl names
for invented institutions go to a Nahuatl consultant; attested words are used where they exist.

## The one idea: cacao counts, cloth carries, silver keeps

The Mexica had two currencies in 1519 and both survive, each in the job it already did: **cacao** was the small, countable
unit, and **quachtli** cotton cloth was the large unit and the store of value [A]. Silver arrives with the Silver Route and
does what silver did for China: it is the reserve that sits in a vault and settles foreign trade. So 2035 prices are
*counted* in cacao, cash is *carried* as cloth, and the treasury *keeps* silver. The pohua rule ("the machine counts, a
person reads") governs all of it, exactly as it governs rites, votes and courts.

## Part A. Economy and money

### A1. What was there in 1519 (economic historian)
- **Cacao beans** were small change [A]: the 1545 Tlaxcala list prices a turkey hen at 100 beans, an avocado at 3 and a
  large tamale at 1. Beans were counterfeited by hollowing and filling them with earth [A, Sahagún]. A load (xiquipilli)
  was 8,000 beans [A], which is why the 8,000 numeral is a pouch on the script board.
- **Quachtli**, standard cotton capes, were worth roughly 65–300 beans by size and quality, and about twenty of them
  could keep a commoner for a year [A, figures debated].
- Also: copper axe-money in Oaxaca and the west (Purépecha metallurgy) and quills of gold dust [A].
- **Tlatelolco**: 20,000–25,000 people a day and 40,000–50,000 on the fifth-day market, goods in fixed rows by trade,
  seated judges and walking overseers who broke false measures [A, eyewitness claims].
- **Pochteca**: hereditary long-distance merchant guilds of twelve cities, with their own courts, their elders
  (pochtecatlatoque), a black travelling staff and a fan, departure only on a favourable day sign, and a rule of
  humility: wealth hidden, plain dress, display only at guild feasts [A].
- **Tribute**: provinces paid cloth, cacao, feathers and warrior suits on fixed schedules, recorded on painted tribute
  rolls and collected by calpixque (stewards) [A, Codex Mendoza]. Xoconochco paid in cacao and quetzal feathers [A].
- **Amanteca** feather-workers of the Amantlan ward made mosaics with orchid glue on cotton-backed paper patterns [A].
- In our world cacao still circulated as small change in Mexico into the 1800s [A], so its survival without a conquest
  is the conservative assumption, not a stretch.

### A2. 1520 to 2035 (economic historian; chain [INVENTED] unless marked)
- **1540s**: Zacatecco silver with Chinese smelting know-how (canon). Silver is weighed, never coined, and leaves as
  bullion for China, whose silver hunger is unchanged from our history [A]. The Silver Route runs Acapolco–Maynila–China.
  Without Spain the silver never reaches Europe (consistent with the weak Spain on the maps).
- **1663 New Fire**: with sacrifice, the pochteca feast of bathed slaves [A] ends.
- **1715 New Fire**: the Tlacopan tribute office fixes the **quachtli standard** (size, weave, border), and cloth becomes a
  standard note.
- **1819 New Fire**: sumptuary law is lifted, except the Huey Tlatoani's turquoise and the eagle-order crest (canon).
- **1871 New Fire**: the cacao is defined as a weight of Zacatecco silver, and the Tlacopan treasury becomes the issuer.
- **1923 New Fire**: debt servitude (tlacotli by debt [A]) is abolished with the death penalty (canon date).
- **1975 New Fire**: the silver peg ends and the cacao floats; silver stays as the main reserve.
- **2010s–2035**: digital cacao lives in the palm mirror; cloth stays legal tender.

### A3. How money works in 2035 (decisions)
- **Unit [A→2035]**: the cacao. Counted vigesimally: 20 (flag), 400 (feather), 8,000 (pouch = xiquipilli). Prices are the
  money mark plus dots (canon script board). Indicative prices for the art department [INVENTED]: a stack of tortillas
  8 cacao, a cup of chocolate 20, a day's wage about 600.
- **Digital cacao [INVENTED]**: issued by the Tlacopan treasury (treasury seat is canon), held in the palm mirror. Paying =
  holding the mirror over the stall's round cream ceramic pay-disc, which glows cacao-brown; the vendor says the count
  aloud. No cards, no terminals, no tills.
- **Cloth cash [A→2035, form INVENTED]**: small folded woven cotton notes, cream, a red border for 20 cacao, a black border
  for the 400-cacao quachtli; plain bands only (security threads in the weave). Small change, rarely used: thin copper
  axe-shaped tokens minted at Tzintzuntzan by the Purépecha member [INVENTED, from attested axe-money]; never round coins.
- **The cloth right [INVENTED]**: every seller must accept cloth, so nobody can be shut out by the mirror. It is the money
  side of the pohua rule and of the dark-mirror protest; elders, migrants and objectors pay in cloth.
- **Reserve [INVENTED]**: silver bars in the Tlacopan treasury vault; Silver Route trade with China is settled in silver
  weight. Quachtli is NOT a reserve (cloth decays); it is cash.
- **The pohua rule in money [INVENTED]**: the AI *counts* (balances, clearing, the tax arithmetic, order matching,
  stall payment logs, fraud flags). A named person *reads*: a loan ("loan reading"), the yearly tax assessment, the
  exchange's closing price, a market dispute, an insolvency. Automated credit scores and machine-set market prices are
  unlawful. **Story lever**: the pochteca (AI supporters, canon) lobby to let the mirror read credit; the members' veto on
  the pohua rule (canon) blocks them.
- **Housing [follows from canon]**: calpolli land is held in common and residents hold use-rights, so the capital has no
  mortgages and no property market. Households pay a use-fee to the calpolli. Credit goes to workshops, voyages and study;
  wealth sits in merchant houses and voyage shares, not in flats.
- **Wages [INVENTED]**: paid on the last day of each veintena (18 paydays a year, drifting against the solar months with
  the count; the nemontemi are a paid shutdown). Custom: the employer hands each worker one cloth note by hand and the
  rest goes to the mirror ("a person hands"). The panel shows it on a cargo quay at dusk.
- **Pochteca 2035 [A→2035]**: the guild houses are trading companies and merchant banks; the pochteca court is the
  commercial court; the humility rule survives (plain dark indigo wraps, the slim black staff as the guild sign, wealth
  shown only at the guild feast); a tonalpouhqui reads each voyage's departure day (canon).
- **Pochteca exchange [INVENTED]**: at Tlatelolco, trading shares in voyages and houses, and cacao and silver forwards.
  Open outcry with vigesimal hand signs; the wall shows plain colour fields; the AI matches orders, and at dusk a guild
  elder with the black staff speaks the close ("the spoken close").
- **Tax [A→2035]**: tequitl (the attested word for tribute and duty). **[INVENTED]**: the AI assesses each calpolli from the
  payment logs; once a year a calpixqui (steward, attested title) reads the assessments aloud to calpolli treasurers in
  the Tlacopan tribute hall, and a tlacuilo paints them into the tribute roll, which is the legal original (painted-record
  rule). The calpolli assembly apportions its share by household. Member nations pay a treaty contribution, not tribute.
  Steward's dress [INVENTED]: charcoal wrap robe with a cream eye-band (chalchihuitl) collar.
- **Featherwork [A→2035]**: the amanteca of Amantlan are the top luxury house. **[INVENTED]**: quetzal feathers only from
  moult in Xoconochco sanctuaries; wild taking banned; dyed turkey and duck feathers for the mass market; priced by the
  feather. The canon occasion brooch (turquoise feather) is the bestseller. Never Plains bonnets or a "Moctezuma" penacho.

### A4. The nine economy panels (row-major = caption order)
| # | Caption | Staging | What it says |
|---|---|---|---|
| 1 | Tlatelolco market day | Wide high view; vast open plaza ringed by stacks; thousands of cream awnings in rows by trade; boats unloading; the city to the horizon | The 1519 market, at 30-million scale, keeps its rows |
| 2 | Paying in cacao | A woman holds her cord mirror over the cacao-brown pay-disc; the vendor's hands in blue masa; an elder pays with a cloth note | Digital cacao and the cloth right side by side |
| 3 | Wage day: the hand-given cloth | Dusk cargo quay; dock workers in indigo coveralls queue; a woman foreman hands each a folded cloth from a carved box | The machine pays, a person hands |
| 4 | Pochteca house: voyage review | Courtyard; elders on woven seats; silver bars, silk, cacao sacks on mats; a day-reader with a closed screenfold | Trade still waits for a read departure day |
| 5 | Pochteca exchange: the spoken close | Tezontle hall; outcry with raised hands; plain colour-field wall; an elder with a black staff calls the close | A stock exchange where a person speaks the price |
| 6 | Silver Route office, Acapolco | Window on the bay with wing-sail carriers; a pochteca agent and a Chinese officer; an assayer scans a silver bar | Silver keeps, and it pays for the Pacific |
| 7 | Tribute hall, Tlacopan | A very long blank screenfold down a low table; treasurers on mats; a steward reads aloud; a painter waits | Tax counted by the AI, read by a steward, painted as law |
| 8 | Loan reading (counting house) | A young couple before an older pochteca woman; a palm mirror lies dark; cacao pods in niches | The bank: credit is read by a person, never scored |
| 9 | Amanteca featherwork boutique | An artisan lays feathers on a cotton-backed pattern; a client tries a turquoise-feather brooch at an obsidian glass | Luxury is a 500-year craft, not a logo |

The roadmap's "bank interior" is panel 8, "stock exchange" panel 5, "tribute/tax office" panel 7, "digital cacao wallet"
panel 2. The treasury silver vault is canon but not shown (silver appears in panels 4 and 6).

## Part B. Interiors

### B1. The interior grammar (architect, production designer)
1. **Earthquake-born [INVENTED, argued]**: the city of the Fifth Sun keeps nothing tall and loose. Storage is wall niches
   with raised lips, furniture is low, heavy and fixed, and every person has a packed quake bag by the door. This is the
   single biggest difference a traveller would notice, and it follows from the canon ("the whole city is built around
   movement").
2. **Floor culture [A→2035]**: reed mats (petlatl) and low woven seats (icpalli) [A], plus low built-in stucco benches with
   quilted cushions (house benches are attested archaeologically). Home tables are knee height. No sofas or armchairs.
3. **No television [follows from canon]**: the household mirror is round and lives in the kitchen niche (canon). Living
   rooms face the window and the altar niche; people carry cord mirrors. Work screens are black slabs inlaid flat in
   carved tables, never upright monitors (r38 newsroom lesson).
4. **Materials**: porous red tezontle and lime stucco (cream, red ochre, turquoise), dark timber beams, polished stucco or
   tile floors, carved wood with xicalcoliuhqui bands, cotton quilting, bronze-louvred windows set in thick walls (never
   glass walls), clay lamps. Never pale Nordic wood or white minimalism.
5. **Windows show the city**: planted setbacks and tezontle stacks, never empty sky.

### B2. Rooms (decisions)
- **Living room**: elders on woven seats, children on mats, a backstrap loom tied to a post [A→2035].
- **Kitchen [A→2035]**: the metate stays for the final grind of nixtamal (as many cooks still do), raised to standing
  height **[INVENTED]**; blue tortillas on a clay comal over a flush induction plate (as in the AI grid); the round
  mirror in its wood niche.
- **Temazcal [A→2035]**: every house had a sweat bath (temazcalli) [A]; **[INVENTED]** every flat has a small one beside
  the washroom, a low vaulted stucco room with electrically heated stones; used for healing and after childbirth [A].
- **Child's room**: low sleeping platform, quilted chevron cover; wheeled clay toy dogs (Mesoamerican wheeled figurines
  [A, Gulf Coast]); a rubber ball [A]; the quake bag.
- **Office floor**: a seismic engineering cooperative (the AI's supporters, canon); long carved communal tables with
  inlaid mirrors; a scale model of a base-isolated tower.
- **Chocolate house [A→2035, INVENTED as an institution]**: chocolate was an elite drink [A]; in 2035 the chocolate house
  is the city's café. Foam is raised by pouring from a height between two jars [A]; painted gourd cups on ring stands
  [A]. Never a molinillo (generally held to be post-conquest).
- **Classroom [A→2035]**: the calpolli school (telpochcalli [A]); **[INVENTED]** children learn to count by hand in fives
  and twenties with cacao beans, and the wall mirror stays dark in the first school years (the pohua rule as upbringing).
- **Temple interior**: the round Ehecatl temple inside the Templo Mayor precinct, the one sacred zone (canon).
  **[INVENTED]** It is the one temple room the public may enter, in small groups, to offer copal before journeys; priests
  in canon dress. No idols or statues prompted.
- **Hospital ward [INVENTED dress]**: a calpolli hospital; nurses in pale jade wrap tunics, hair pinned up; family members
  feed patients; potted medicinal herbs; the clinic sign is a herb, never a cross (canon).
- **Council chamber: dropped from this grid.** It is already the Tlatocan panel of the governance grid (r53, horseshoe of
  woven icpalli). Its slot goes to the chocolate house, the public interior where dialogue scenes will actually happen.

### B3. The nine interior panels (row-major = caption order)
| # | Caption | Staging | What it says |
|---|---|---|---|
| 1 | Tower flat: living room | Evening; elders on woven seats, children with clay toys at a low carved table, a teen with a cord mirror, a grandmother at a backstrap loom; no screen on any wall | A home without a television |
| 2 | Kitchen: metate and induction comal | Morning; basalt metate at standing height; blue tortillas on a clay comal on an induction plate; round mirror in a niche | The oldest tool and the newest, at the hearth |
| 3 | Temazcal bath | Low vaulted stucco sweat room; an elder ladles water on hot stones; steam, herbs, a water jar | The bathroom is a sweat bath |
| 4 | Child's room | Low sleeping platform; wheeled clay dogs, rubber ball; a quake bag by the door; a girl with clay figures in a niche | Every child is packed for the earthquake |
| 5 | Office floor (seismic engineers) | Long carved tables with inlaid black slabs; a model of a base-isolated tower; no upright screens | Work without monitors |
| 6 | Chocolate house | Friends on carved benches with painted gourd cups; a server pours from a height | The café of a cacao civilisation |
| 7 | Calpolli school classroom | Children on mats count cacao beans in fives on trays; a kneeling teacher; the mirror dark | Count by hand before the machine counts |
| 8 | Ehecatl temple interior | Round stucco room in red and black bands, conical rafters, copal smoke from a round hearth; a priest; two visitors at the door | The one sacred zone, from inside |
| 9 | Calpolli hospital ward | Cream beds, quilted curtains; nurses in pale jade; a son feeds his mother atole; herbs; louvres to a roof garden | Care that remembers the late epidemic |

## Discipline notes
- **Economic historian.** Every currency, office and market form is attested (cacao, quachtli, xiquipilli, axe-money,
  pochteca, calpixqui, tequitl, amanteca, Tlatelolco's rows and judges). The inventions are the dates, the cloth right,
  the spoken close and the hand-given wage cloth, and they are marked.
- **Futurist / fintech.** A society that already refuses to let machines read days will refuse machine credit scores;
  that one rule produces the loan reading, the spoken close and the cloth right without new lore. No mortgages is the
  quiet, radical consequence of calpolli land, already canon.
- **Production designer.** Money must be visible without text: cord mirrors, a glowing ceramic disc, folded cloths with
  coloured borders, black staffs, grey silver bars. Interiors read Mexica through mats, niches, tezontle, louvres and
  the absence of screens and sofas.
- **Architect.** Niches, low fixed furniture and quake bags come straight from the seismic tower kit (base isolators,
  lightweight tezontle). The temazcal is part of the flat's wet core.
- **Textile.** Pochteca plain indigo (the humility rule), steward charcoal with a cream eye-band, nurses pale jade; the
  prompt asks for varied colours because the r47/r53 grids drifted to all-cream fret huipils.
- **Urban planner.** Economy panel 1 carries the scale rule (30 million, city to the horizon, people small); the port
  panel places the Silver Route at Acapolco; the treasury and tribute hall sit in Tlacopan (canon seats).

## QA watch list (for image-qa after render)
Economy: any digit, chart, letter or logo on panels, cloths, sacks or crates; round coins, paper notes, cards, tills,
gold or gold-coloured bars, Western brass scales, suits and ties, monitors or laptops, swivel chairs, feather headdresses,
pyramids, Greek key, braids, hats; silver bars reading as gold; the exchange reading as a Western trading floor with
screens of numbers; the Chinese officer in Qing costume.
Interiors: sofas, armchairs, TVs, upright monitors, keyboards, swivel chairs, tall bookcases or book spines, glass walls,
pale Nordic wood, crosses on the ward, a dome on the temazcal or temple, a statue or idol in the temple, a mirror on any
altar, a molinillo in the chocolate house, Greek key, braids, all-cream costume uniformity.
