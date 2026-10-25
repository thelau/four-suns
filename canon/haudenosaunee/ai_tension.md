# Haudenosaunee — "Can slow consensus survive exponential change?" (seventh-generation AI review, Grand Council, devices)

Expert panel, 25 Oct 2026: historian of Haudenosaunee governance, the Great Law of Peace and wampum (ethics lead on
ceremony), futurist / AI-ethics designer, production designer, urban planner, textile. Roadmap must-haves "Grand Council in
session, 2035" and "AI and devices in daily life" (docs/07-roadmap.md, Haudenosaunee), merged into one grid because the
central tension lives exactly where they meet. Render job: `work/r42/jobs.json` key `hau_ai_grid` (3x3, 16:9, 4K, max,
opaque; refs = everyday wardrobe sheet d3404067 + Haudenosaunee ornament sheet; prompt 3,187 chars). Captions:
`work/r42/caption.json`. Not rendered yet. Model followed: `canon/mexica/ai_tension.md` and its QA (`reviews/mexica_qa6_ai.json`).

## The argument in one paragraph (historian + futurist)

The Great Law makes decisions slowly on purpose. A matter goes first to the Elder Brothers (Mohawk, Seneca), is passed
across the fire to the Younger Brothers (Oneida, Cayuga), comes back, and only then goes to the Onondaga firekeepers, who
confirm it or send it round again. Nothing is decided until everyone agrees. In 2035 every AI must pass this way before it
may run, and the record of the review is a belt, because wampum was already the Confederacy's information technology. The
paradox the episode needs is this. The machine the Confederacy trusts most is its land and weather model, the only tool
that can actually simulate seven generations ahead. Yet that same machine has to wait on the seven-generation review,
judged by people who think slower than it changes. The belt has seven segments, and they are never all woven at once.
Meanwhile new models arrive faster than the fire can pass them. That queue is the episode's question made visible.

Historian's caution: "seven generations" as a phrase is mostly carried by later oral tradition and modern Haudenosaunee
speakers, not by one fixed clause of the Great Law. The review is presented as the 2035 Confederacy's own reading of the
principle, not as a quotation.

## Canon decisions (binding; also in docs/canon/haudenosaunee.md and spec.json canon_changes)

1. **The AI is a record, not a voice.** It has no body, no face, no avatar, no hologram and no seat at the fire. It is a
   sensor network and a ledger. In council its findings are read aloud by a human keeper, the way wampum keepers read
   belts. Rule of standing: you speak at the fire only through a clan, and a clan comes through your mother; a machine has
   no mother and no clan.
2. **The 2035 scandal (debate, not an outcome):** a youth movement proposes that an AI be "adopted" into a clan so it can
   be heard directly. Adoption is the real historical way outsiders entered a clan, and only clan mothers can grant it.
   The clan mothers have not. This is the fault line of the episode: the young on one side, the clan mothers on the other.
   It needs Haudenosaunee advisers before any line of dialogue is written.
3. **The AI's sign.** When an AI is working, a single row of small white light-beads lights up, one by one, along the
   lower edge of the screen, like a strand being strung. This extends the "one white bead on a thread" notification on the
   script board. Otherwise screens show plain soft glow. In renders every screen is a plain glowing panel or abstract bead
   rows. The legible UI (sign cells, the SEVEN GENERATIONS mark W20, bead numerals, clan plaque profile) is composited in
   code from `canon/haudenosaunee/glyphs/` later.
4. **The review wall.** This is the digital wampum wall from the script board: an LED bead matrix in a timber frame at the
   end of the council hall. It shows a belt of seven segments, one per generation ahead: white means clear, a hollow
   outline means concern, a dark empty socket means not yet woven. The matter's path across the fire is code-composited.
   Only when the council reaches consensus is the matching segment woven in real shell beads on a loom by a woman of the
   wampum keepers' house. The physical belt is the record of law; the screen only mirrors it. The review belt is a 2035
   invention, and no real belt is shown or reinterpreted.
5. **Devices.** Palm slabs of dark glass with an elm-wood back and a narrow beaded edge band, carried in a beaded pouch.
   The home position is the owner's clan plaque (code-composited). An unreviewed device carries no SEVEN GENERATIONS mark
   and may not be sold. Treaty-port customs at Tkaronto seal foreign devices; that belongs to a later Foreigners grid.
6. **Housing.** The Confederacy's AI runs in long, low (1-2 storey) barrel-roofed timber-and-stone data halls at
   Onguiaahra, beside the Niagara hydro intakes that power them. They are cooled by river water through heat exchangers,
   and their waste heat warms greenhouses that raise Three Sisters seedlings and winter greens. Clan auditors can enter.
   The halls follow the barrel grammar and the 3-5 storey cap: never a glass box, a tower or a pitched shed.
7. **The trusted job: land and weather.** A public weather and land hall models the lake, the rivers, the forests, maple
   sap runs, ice and harvests over decades. It is the AI that everyone uses, and it is itself under review.
8. **Council is public.** Every word of its political sessions is broadcast; the opening and closing words, any
   condolence and any matter the firekeepers close are not (simulated adviser review, 25 Oct). Community media is a long, low glowing panel set into a
   longhouse gable, never a billboard tower, with crowds pausing at the tram stops.
9. **Farm AI.** Three Sisters hills stay knee-high and a pace apart, tended by women-led cooperatives. The machines are
   low four-wheeled solar field robots with soft gripper arms in forest-green and oxblood shells, with no cab and no boom.
   They must never read as a mini-excavator (Mexica QA lesson).
10. **Council dress and seating (2035).** Chiefs wear the occasion_block frock coat and gustoweh. Clan mothers wear black
    velvet floral-beaded overdresses and sit behind their nation's chiefs. Council staff wear the plain charcoal long coat
    with a beaded collar. The hall is daylit through ridge skylights, with a small fire in a low stone hearth (the council
    fire as symbol). Firekeepers sit at the centre, Elder Brothers on one side and Younger Brothers on the other. The
    antler symbol of chiefly title is not shown.

## What is deliberately NOT shown (historian, ethics)

- **No condolence ceremony.** The roadmap list included one. The Condolence Council raises new chiefs and is among the
  most sacred rites, so the panel keeps it out of a technology grid. If it appears anywhere, it belongs to the Religion
  grid, at design level and off-screen. No condolence strings, and nothing string-like in anyone's hands (the keeper in
  panel 2 reads with an open palm).
- **No deposition of a chief** (the removal of the antlers). The clan mothers' power is shown as the caucus in panel 3.
- **No medicine masks**, no Thanksgiving Address staged as spectacle, no Hiawatha or Two Row belt held or read, no Plains
  imagery. Hiawatha and Two Row stay ornament bands only.
- The 2024 eclipse context (optional in the brief) is left to the Traveller grid; it would spend characters and pull
  focus from the review.

## What each panel says (row-major = caption order)

| # | Caption | Staging, scale, light | What it says |
|---|---|---|---|
| 1 | Grand Council in session | Barrel-vaulted timber hall, ridge-skylight daylight; chiefs on long benches face each other across a small stone-hearth fire, firekeepers at the centre, clan mothers behind; one chief stands | How consensus works: across the fire, in order, in public |
| 2 | Seventh-generation wall | End wall: timber-framed LED bead wall, seven segments (4 white, 1 hollow, 2 empty); an elder keeper reads it aloud, palm open; young engineer beside him | The AI testifies as a record read by a person, and the belt is never finished |
| 3 | Clan mothers' caucus | Side room; five clan mothers in velvet beaded overdresses at an elm table, a device lying flat; one leans forward | Where power actually sits: the women who choose and remove chiefs, and who alone could adopt |
| 4 | Data longhouses, Onguiaahra | Bright aerial; long low barrel-roofed data halls beside the river hydro intakes, heat pipes to greenhouses, power lines, longhouse rows beyond | Where the AI lives: hydro-powered, river-cooled, heat returned to food |
| 5 | Council live on the street | Dusk rush hour on an east-west street; tram, greenway, crowds pause under a long glowing gable panel of bead rows; rows repeat block after block | Media makes the debate everyone's; the city reads large through extent |
| 6 | Youth council | Timber hall; teenagers in beaded bombers on a ring of elm benches, one stands with a glowing device, an elder listens | The young push for speed (and for adoption) |
| 7 | Three Sisters field robots | Overcast; knee-high hills a pace apart, low solar robots with soft grippers, women and children checking a device, city rows beyond | AI keeps the oldest technique, under women's control |
| 8 | Weather and land hall | Analysts on benches at elm tables before a wall-size map in colour fields; an elder and a young woman compare forecasts | The paradox: the one machine that can see seven generations ahead is the one under review |
| 9 | Weaving the verdict | Evening; a woman at a bead loom weaves white shell beads into the belt, a firekeeper watches; behind, a dark wall of empty bead rows | One segment is woven by hand while the queue waits: can slow consensus keep up? |

## Discipline notes

- **Historian (governance, Great Law, wampum).** The seating, the order of passing across the fire, the firekeepers'
  confirming role, the clan mothers' power to name and remove chiefs, wampum keepers reading belts aloud, and adoption
  into clans by clan mothers are all well attested. Two things are 2035 inventions: the review belt and the AI's standing
  rule. Seat counts (50 titles: Onondaga 14, Cayuga 10, Oneida 9, Mohawk 9, Seneca 8) are not prompted, because a render
  cannot count them; the cartographer and caption may use them. Everything here must be checked with Haudenosaunee
  advisers before filming, especially the depiction of a Grand Council at all, since a real one still sits at Onondaga.
- **Futurist / AI ethics.** "Record, not voice" is a plausible 2035 rule (compare real limits on automated decisions and
  on machine testimony). The adoption campaign is the realistic pressure: the young want the machine heard, and the elders
  hold the oldest rule. The backlog of unwoven belts is the honest cost of the system. Hydro plus river cooling plus heat
  reuse is a credible energy story at Niagara.
- **Production designer.** The visual identity is a strand of white light-beads stringing itself across dark glass, plus
  the purple-and-white bead wall. Both are cheap to keep consistent and to replace in post. Offices are elm tables and
  benches, with devices laid flat and wall panels; there are no monitors, no swivel chairs, no laptops and no blazers
  (Mexica QA lesson). No pine emblem on robots or panels: the emblem stays on transit liveries and rigid plaques.
- **Urban planner.** Panels 4, 5 and 7 carry the scale rule (extent, not height): rows to the horizon, three
  infrastructure layers (tram, power and heat, river and greenhouse). The data halls sit on infrastructure, outside the
  grove (the one sacred zone, where W22 means no devices).
- **Textile.** Casting comes from the everyday sheet. Chiefs in panels 1-2 wear occasion frock coats and gustoweh (the
  formal panels). Feather counts by nation cannot be enforced in a 3x3 grid; the prompt asks for one to three, and QA
  should flag war bonnets or mixed counts on one person. Clan mothers wear velvet overdresses. No brimmed hats.

## QA watch list (for image-qa after render)

Text, digits or pseudo-script on the bead wall or any screen; letter-like friezes on gables; faces or eyes in screens;
humanoid robots; field robots reading as mini-excavators or tractors with cabs; monitors, swivel chairs, laptops, blazers;
brimmed or Western hats; masks of any kind; strings or cords held in hands in council (condolence); antlers; flags, banners
or pennants; pine emblem on cloth; pitched, hipped or flat roofs; buildings above 5 storeys or a second lookout tower;
Greek key; Plains headdress or war bonnets; the bead wall showing seven identical segments (we need white, hollow, empty);
data halls reading as a glass box.
