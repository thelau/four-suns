# Longhouse Confederacy (haud): changes for the shared files, reader round 1 (10 Nov 2026)

Written by the Haudenosaunee world expert after reader round 1 (work/readers/haud_r1_priya, haud_r1_hugo, haud_r1_grace) and
the cell-level caption check (work/readers/haud_capcheck_A.json, haud_capcheck_B.json). Applied in content/ already:
work/readers/fix_haud_text.json (text) and fix_haud_captions.json (captions); masters redrawn per work/readers/recap_haud.sh
(log recap_haud.log); new render jobs reviews/fixjobs_r149_haud.json. Nothing below has been merged into the shared files.

## Glossary entries

34 new entries for content/glossary.json (append to the list; all carry "edited": true). Every word was met undefined by at
least one reader. Ready to merge:

```json
[
 {
  "id": "haud-faithkeeper",
  "term": "Faithkeeper",
  "world": "haud",
  "definition": "A man or woman appointed by the clan mothers to keep the ceremonies of the Longhouse way and announce when they are held.",
  "see_also": [
   "haud-clan-mother"
  ],
  "edited": true
 },
 {
  "id": "haud-variolation",
  "term": "Variolation",
  "world": "haud",
  "definition": "The older way to protect people from smallpox: a scratch with matter from a mild case. Boston began it in 1721, taught by Onesimus; here the Confederacy took it up in the 1720s.",
  "see_also": [],
  "edited": true
 },
 {
  "id": "haud-mourning-war",
  "term": "Mourning war",
  "world": "haud",
  "definition": "In our history, a raid to take captives who were adopted to replace the dead. The 1630s epidemics turned it into an endless spiral; in this world they never came.",
  "see_also": [
   "haud-beaver-wars"
  ],
  "edited": true
 },
 {
  "id": "haud-beaver-wars",
  "term": "Beaver Wars",
  "world": "haud",
  "definition": "In our history, the wars of about 1640-1701 over furs and captives, in which the Wendat, Neutral and Erie were scattered. They never happen in this world.",
  "see_also": [
   "haud-mourning-war",
   "haud-wendat"
  ],
  "edited": true
 },
 {
  "id": "haud-new-france",
  "term": "New France",
  "world": "haud",
  "definition": "The French colony on the St Lawrence from the early 1600s. In this world Britain never conquers it, and it becomes the French-speaking republic of Québec.",
  "see_also": [
   "haud-quebec"
  ],
  "edited": true
 },
 {
  "id": "haud-glulam",
  "term": "Glulam",
  "world": "haud",
  "definition": "Glued laminated timber: thin boards glued into long beams that can be curved. The arched ribs of the city's barrel roofs, halls and stadiums are glulam.",
  "see_also": [],
  "edited": true
 },
 {
  "id": "haud-capot",
  "term": "Capot",
  "world": "haud",
  "definition": "A hooded wool coat from Québec, often tied with a woven arrow sash. Québec-born spouses wear their own; some locals adopt one with a beaded collar.",
  "see_also": [
   "haud-quebec"
  ],
  "edited": true
 },
 {
  "id": "haud-toque",
  "term": "Toque",
  "world": "haud",
  "definition": "A Québec knitted wool cap, worn in winter by Québec visitors and by many young people.",
  "see_also": [],
  "edited": true
 },
 {
  "id": "haud-stroud",
  "term": "Stroud and matchcoat",
  "world": "haud",
  "definition": "Stroud is a heavy English wool cloth traded since the 1600s; a matchcoat is a stroud blanket worn as a coat. Both appear in the dress timeline.",
  "see_also": [],
  "edited": true
 },
 {
  "id": "haud-skywalker",
  "term": "Skywalker",
  "world": "haud",
  "definition": "An ironworker who walks the high steel of bridges and towers. Confederacy crews have built the coastal states' bridges since the 1880s.",
  "see_also": [],
  "edited": true
 },
 {
  "id": "haud-hominy",
  "term": "Hominy",
  "world": "haud",
  "definition": "Corn soaked in wood-ash lye so the hulls slip off; the base of corn soup.",
  "see_also": [
   "haud-three-sisters"
  ],
  "edited": true
 },
 {
  "id": "haud-sugar-bush",
  "term": "Sugar bush",
  "world": "haud",
  "definition": "A stand of sugar maples tapped for sap in March and boiled down to syrup and sugar in a sugarhouse.",
  "see_also": [],
  "edited": true
 },
 {
  "id": "haud-flint-corn",
  "term": "Flint corn",
  "world": "haud",
  "definition": "Hard-kernelled corn in white, red and blue, braided by its husks and hung to dry.",
  "see_also": [
   "haud-three-sisters"
  ],
  "edited": true
 },
 {
  "id": "haud-water-drum",
  "term": "Water drum",
  "world": "haud",
  "definition": "A small wooden keg with a hide head and a little water inside, beaten with a slim stick; it carries the social songs.",
  "see_also": [],
  "edited": true
 },
 {
  "id": "haud-cradleboard",
  "term": "Cradleboard",
  "world": "haud",
  "definition": "A carved board with a beaded wrap on which a baby is carried and kept. By custom the father's side gives it.",
  "see_also": [],
  "edited": true
 },
 {
  "id": "haud-snow-snake",
  "term": "Snow snake",
  "world": "haud",
  "definition": "An old winter game: long polished hardwood poles are thrown to slide as far as possible along a trough of ice.",
  "see_also": [],
  "edited": true
 },
 {
  "id": "haud-box-lacrosse",
  "term": "Box lacrosse",
  "world": "haud",
  "definition": "Lacrosse played indoors on a boarded floor, faster and harder than the field game; the Confederacy's own winter league.",
  "see_also": [
   "haud-creators-game"
  ],
  "edited": true
 },
 {
  "id": "haud-creators-game",
  "term": "Creator's Game",
  "world": "haud",
  "definition": "Lacrosse, played for the Creator's enjoyment. In this book it is shown as a men's game with the wooden stick; how each nation treats women's play is for its own people.",
  "see_also": [
   "haud-box-lacrosse"
  ],
  "edited": true
 },
 {
  "id": "haud-laker",
  "term": "Laker",
  "world": "haud",
  "definition": "A long, low freighter built for the Great Lakes. Here lakers run on batteries, helped by spinning rotor sails.",
  "see_also": [
   "haud-rotor-sail"
  ],
  "edited": true
 },
 {
  "id": "haud-rotor-sail",
  "term": "Rotor sail",
  "world": "haud",
  "definition": "A tall spinning cylinder on a ship's deck that turns the wind into forward push, saving about a fifth of the power.",
  "see_also": [
   "haud-laker"
  ],
  "edited": true
 },
 {
  "id": "haud-marine-railway",
  "term": "Marine railway",
  "world": "haud",
  "definition": "Rails running down into the water on which a cradle carries a vessel out and over land. At Onguiaahra one carries the hydrofoil round the falls.",
  "see_also": [
   "haud-onguiaahra"
  ],
  "edited": true
 },
 {
  "id": "haud-salt-springs",
  "term": "Salt Springs quarter",
  "world": "haud",
  "definition": "The treaty quarter on Onondaga Lake's east shore where about 6,000 envoy and contract households live: the only foreigners resident in the capital.",
  "see_also": [
   "haud-treaty-port"
  ],
  "edited": true
 },
 {
  "id": "haud-line-name",
  "term": "Line name",
  "world": "haud",
  "definition": "An English or French name a citizen carries for contracts and the treaty ports since the 1880s, never used at home; at home a person is known by name, clan, nation and house.",
  "see_also": [
   "haud-clan-house"
  ],
  "edited": true
 },
 {
  "id": "haud-brightened-path",
  "term": "Brightened Path",
  "world": "haud",
  "definition": "The renewal of friendship between the Confederacy and the Wendat, held every five years at Tkaronto.",
  "see_also": [
   "haud-wendat"
  ],
  "edited": true
 },
 {
  "id": "haud-hiawatha-belt",
  "term": "Hiawatha belt",
  "world": "haud",
  "definition": "The five-nation belt of the Great Law: four squares joined to a central tree. In this world its pattern appears only as a thin line on council buildings; the old belt itself is never shown.",
  "see_also": [
   "haud-great-law-of-peace"
  ],
  "edited": true
 },
 {
  "id": "haud-the-record",
  "term": "The record",
  "world": "haud",
  "definition": "What people call an AI. A machine keeps records but has no clan, no seat at the fire and no voice of its own.",
  "see_also": [
   "haud-seventh-generation-review"
  ],
  "edited": true
 },
 {
  "id": "haud-matrilineal",
  "term": "Matrilineal",
  "world": "haud",
  "definition": "Counting descent through the mother. A child belongs to its mother's clan, nation and house.",
  "see_also": [
   "haud-clan-house"
  ],
  "edited": true
 },
 {
  "id": "haud-petun",
  "term": "Petun",
  "world": "haud",
  "definition": "The Tobacco nation south of Georgian Bay, scattered in 1650 in our history; here a living nation beside the Wendat.",
  "see_also": [
   "haud-wendat"
  ],
  "edited": true
 },
 {
  "id": "haud-erie",
  "term": "Erie",
  "world": "haud",
  "definition": "The nation on the south shore of Lake Erie, destroyed in 1654 in our history; here a partner state with a bench in the Treaty Zone.",
  "see_also": [
   "haud-treaty-zone"
  ],
  "edited": true
 },
 {
  "id": "haud-susquehannock",
  "term": "Susquehannock",
  "world": "haud",
  "definition": "The nation of the lower Susquehanna, broken in the 1670s in our history; here a partner state holding the river to the Chesapeake.",
  "see_also": [],
  "edited": true
 },
 {
  "id": "haud-lenape",
  "term": "Lenape",
  "world": "haud",
  "definition": "The nation of the Delaware valley; here a partner state whose land-return talks with New England the Confederacy witnesses.",
  "see_also": [
   "haud-new-england"
  ],
  "edited": true
 },
 {
  "id": "haud-mahican",
  "term": "Mahican",
  "world": "haud",
  "definition": "The nation of the Hudson valley. Here there is no Albany: the Mahican hold the valley from the Mohawk's mouth to the Highlands.",
  "see_also": [],
  "edited": true
 },
 {
  "id": "haud-abenaki",
  "term": "Abenaki",
  "world": "haud",
  "definition": "The nation of the northern Appalachians from Lake Champlain to the Kennebec; known for double-curve beadwork.",
  "see_also": [],
  "edited": true
 },
 {
  "id": "haud-anishinaabe",
  "term": "Anishinaabe",
  "world": "haud",
  "definition": "The Great Lakes peoples to the north and west (Ojibwe, Odawa, Potawatomi and others), partners in the Dish with One Spoon and at Tkaronto.",
  "see_also": [
   "haud-dish-with-one-spoon",
   "haud-tkaronto"
  ],
  "edited": true
 }
]
```

One replacement (Hugo: Québec was defined by folklore). Replace the definition of the existing entry `haud-quebec` with:

```json
{"id": "haud-quebec", "term": "Québec", "world": "haud", "definition": "The French-speaking republic on the St Lawrence, about 9 million people, capital Québec. It grew from New France, was never conquered by Britain because the war of 1754 never began, and later became independent of France. A partner for 28 % of the Confederacy's trade, with the best navy on the river.", "see_also": ["haud-new-france"], "edited": true}
```

## Backlog section

Paste into docs/15-render-backlog.md after the Inca section:

```markdown
## Longhouse Confederacy: pictures that contradict the canon (caption check after reader round 1, 10 Nov 2026)
Captions now describe these pictures honestly; the pictures themselves should be remade when renders resume. 107 of the 113
cells with a clash were already queued in r145-r148; new and superseding jobs: reviews/fixjobs_r149_haud.json (8 jobs).
- Drop before submitting: r145_haud_15, r145_haud_61, r145_haud_83, r145_haud_11 (wave 6) and r147_haud_108, r147_haud_156
  (wave 8). Their scenes still carried the fault (rust-and-cream corridor trains, a one-car tram for the corridor rail,
  no livery named, a gustoweh at the Green Corn feast, a recitation seen from inside); r149_haud_01, 02, 06, 07, 03, 04
  replace them.
- Our-world landmark: State visits 1, the CN Tower and Toronto's glass skyline behind the Two Row ships (queued r145_haud_08).
- Open braced lattice lookouts on legs (city kit H4): Architecture part 2 #8, 2035 by building type #1, From above #2,
  Tourists #6 and #9, People #6, 2035 in context #2, Markets #7, Economy #6, Leaders #1, State visits #7, Governance #7,
  Defence #7 (a white concrete tower), Sport #7 (all queued).
- Cars and lorries (no private cars, no lorries): From above #3 (military-style trucks) and #5, Tourists #2 (black SUV),
  Defence #3 (box truck), Economy #6 (pickup and flatbed), Districts #1 and #6, Vehicles #4, Architecture part 2 #1
  (a 1930s private car) (all queued).
- Turtle on vehicles and vessels (pine plaque only): about twenty cells, among them Day and night #2, #7, #9; Tourists #3;
  Inside the transport #1, #4, #7, #9; Seasons #4 (field robot); Governance #7; State visits #8; Vehicles #1; the city
  anchor (all queued).
- Corridor trains and ferries off livery (forest green with an oxblood stripe; city trams may be rust and cream, indigo and
  cream or green): From above #5, Five cities #3 and #6, Infrastructure, State visits #8, Markets #8 (queued; From above #5,
  Five cities #6 and Infrastructure re-queued in r149 because their jobs named the wrong livery or none).
- Ceremony and sensitivity (adviser): Religion #8 recitation from inside, #5 gustoweh at the Green Corn feast, #2 feathered
  cap at the Maple thanks; Architecture part 2 #7 a speaker holding long bead strings at the council fire; Architecture
  part 1 #5 a belt held up between two speakers; Governance #2 reads as the raising of a chief; 2035 by building type #8 a
  walk inside the grove.
- Lacrosse shown with women or girls holding wooden sticks: Everyday #9, Day and night #5, Tourists #9, 2035 in context #1
  (queued; the gender question itself is open for advisers).
- Guests in the Confederacy's beaded border and moccasins: Guests, port workers and neighbours #1-3 (queued); Québec and
  New England spouses who read as locals: People #7 (queued).
- Fur-trimmed hoods: Seasons #1, 2035 in context #9 (queued). Slab devices: Markets #4 card readers, 2035 in context #7,
  Religion #7, Occasions #7, Occupations #1 and #4, Architecture part 2 #7 (queued).
- The city does not read at its size: the city anchor, Dusk, From above #1, #3, Tourists #6, Five cities (no city in any
  panel), Sport plate (one-storey barrel huts behind most panels); glass towers behind Rush hour (all queued).
- New in r149 only: Economy #1 turtle medallions on the bags; Occupations #9 letter-like marks on a satchel edge.
- Labels redrawn in code (no render needed): 20 panel labels on 11 masters (recap_haud.sh).
```

## Decisions log entry

Paste into docs/02-decisions-log.md:

```markdown
## 10 Nov 2026: Reader round 1, the Longhouse Confederacy
- Same format as the Inca round of 1 Nov: three simulated readers aged 15-22 on phones (Priya, Mumbai; Hugo, Montréal;
  Grace, Buffalo), every topic of the civilisation, plus a first-visit check on the contents page and a panel page.
  Reports work/readers/haud_r1_{priya,hugo,grace}/; pacing work/readers/metrics_haud.json.
- Text (world expert; work/readers/fix_haud_text.json, 28 patches): every topic leads with its hook (overview, history,
  notables, geography, climate, language, government, justice, architecture, transport, technology, digital, tourism,
  interiors, arts, defence, religion); gaps filled from canon: where the world sits on our map (Syracuse, Schenectady,
  Niagara, Rochester, Toronto, no Albany), why the epidemics stay on the coast, New France and Québec, how a state with no
  alphabet writes (recordings, belts, English and French prose), what "the record" means, review numbers (41 of 312,
  19 months, eight-month model cycle). Timeline "Hard questions" became "Questions readers ask" (plaque, tower and cap
  rules removed; dead note references fixed); the long "not depicted" lists became one respectful sentence; the medicine
  societies are no longer named in reader text.
- Invented in this round, consistent with canon: friends send voice messages, photographs and bead pictograms (canon has
  voice calls and pictograms); "the colonies are small posts that need the Confederacy more than it needs them" as the
  plain-language reason for the gate-keeping; "Ganondagan is near our Rochester" (it stands near Victor); Rose house
  panel 7 relabelled as the grandmother's brother (canon: husbands keep their mother's clan).
- Captions (work/readers/fix_haud_captions.json): 61 panel texts and 20 labels rewritten to match their pictures (11
  captioned masters redrawn, recap_haud.sh); anchor and From-above figure captions, four alt texts.
- Caption check and queue: 107 of 113 clash cells already queued; reviews/fixjobs_r149_haud.json adds 8 jobs, 6 of which
  supersede r145/r147 jobs that still carried the fault (to drop before submitting).
- Glossary: 34 new terms and a new Québec definition proposed (work/readers/haud_shared.md), not yet merged.
```

## Open questions for Laurent or community

For a living Haudenosaunee adviser (none of these is settled by this round; simulated readers and the simulated expert are
not consent):
1. **Lacrosse by gender.** Text now says only that it is the Creator's Game; four pictures show women or girls with wooden
   sticks and the queued jobs make them men. Every reader asked "can girls play?". Needs a real answer before the four jobs run.
2. **Sky Woman and the Thanksgiving Address order** are told publicly on the religion page (as the nations do in our world).
   Keep, shorten or remove?
3. **Showing the Grand Council in session** (chiefs in gustoweh across the fire: AI #1, Leaders #3, Architecture part 1 #4)
   and **"a clan mother chooses a chief"** (Governance #2, relabelled "A clan mother and her clan").
4. **Wampum held or laid out**: a belt held up in the 1700s treaty hall (Architecture part 1 #5), long strings at the 2027
   chamber (part 2 #7, queued), a new belt in a record-house drawer (Governance #5), a contract belt on a table (Economy #8),
   weaving the review verdict (AI #9).
5. **The adoption welcome** (Governance #8, a pouch given to a newcomer family): public enough?
6. **Invented English line names** (Swiftwater, Twocreeks, Skyreader, Longmarsh...): two readers found them stereotyped.
   Suggest a language consultant, and some French line names where Québec ties are strong.
7. **Handsome Lake and the Gaiwiio** absent from this world's history (ruling 13 wording kept), **Kahnawake** (the clause
   "not a named place" was removed from the timeline; whether to say anything is the adviser's call), **the Tuscarora's
   "provisional" standing**, the **"Whittlesey"** label, and naming the 1.6 million capital "Onondaga" on the land of
   today's Onondaga Nation.
8. **Gustoweh feather counts by nation** stated as fact on the dress page.

For Laurent (canon or editorial):
9. **26,000 clan houses in 6,500 blocks** gives four clan houses per block, but most blocks are four storeys with a hearth
   hall on the ground floor (Grace). Either about 19,500 clan houses or "long blocks hold two clan houses on a floor".
   Expert recommendation: keep the numbers and add the second reading to canon (city_plan and atlas_ch1-4).
10. **Québec's depth.** Readers want New France after 1763, Louisiana (never founded here), the Métis, and Québec City on
    the regional map. The gazetteer has most of it; recommend a short "Québec" paragraph on the geopolitics page and the
    cartographer adding Québec City.
11. **Hockey's origin** without a British Montréal: canon says "from Québec"; text now says "from Québec's river ice".
    A dated origin would need a ruling.
12. **Snow clearing** on 32 km of tram streets with no trucks (Grace) and the marine railway's 100 m climb at Niagara:
    canon gaps for the transport expert.
13. **School and teenagers**: exams, what happens when a teenager breaks a rule, a "day as a 15-year-old" page (Priya).
    Canon has school 6-16 and the voice at 16, nothing on exams or youth discipline.

## Site/UX problems seen

1. **Panel page bug:** on /haud/figures/haud-cities/2/ tapping the photo swapped it to panel 4 while the caption stayed on
   panel 2 (work/readers/haud_r1_priya/fv5_panel_tap_wait.png).
2. **Contents page screen 1 has no picture** and no "where is this on our map"; the first photo is at the bottom of screen 2.
3. **"Essentials" is cut off** at the right of the world tab bar, with no hint that the bar scrolls.
4. **Long runs with no picture** (metrics_haud.json): overview 32 of 34 screens (the factbook as cards with VALUE/TAG labels
   repeated on every card), story 21 of 21, history 20 of 22, notables, justice and arts have no picture at all.
5. **Code-drawn plates unreadable at 390 px** (timeline, clans board, script board, family plate, maps) with no hint to
   rotate or zoom; the full-screen viewer keeps them landscape.
6. **Dress is 67 screens and 121 pictures** on one page; it and Architecture open on a pre-1530 picture (the topic hero
   is the first figure of the first group). Suggest a 2035 hero or folding the timelines.
7. **"What is real, what is invented" (grades)** reads as a list of 47 pictures queued for regeneration; readers expected
   real-versus-invented examples.
8. **The (i) prompt box** shows production prompts with NEVER lists ("feathers on women", "suits and ties") that read as a
   style guide.
9. **Search does not fold accents**: "Montreal" and "Montréal" give different results; nothing is found for "Syracuse" or
   "Buffalo" (now in the geography text after the next build).
10. **Season strip** on the lake-effect dress plate lists panels 1, 3, 2 (January and February look swapped), and season
    labels truncate on the climate strip ("Deep wi...", "Sa...").
11. **Atlas:** about 200 px of empty space above the globe on first load.
12. **Regional map:** the "Cities of the Confederacy" bar chart leaves out Tkaronto (1.3 M); Québec City is missing.
