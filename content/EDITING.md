# content/: editing log (reader edition)

## How editing works

- Mark every file you edit by hand with `edited: true`: a top-level front-matter key in `.md`, a top-level key in a `.json`
  object, or `"edited": true` on the entries of `glossary.json` (a list; the file counts as edited if any entry carries it).
- `scripts/export_content.py` never overwrites or prunes an edited file. It keeps the export the file was edited from in
  `content/.upstream/<path>` and today's export in `work/_export_cache/upstream/<path>`, and prints a NOTICE when the two
  differ. Merge by hand, or run `--merge` (key-level 3-way merge: keys and Markdown bodies you did not touch take the new
  upstream value; a key changed on both sides is reported as a CONFLICT and the file is left alone), then
  `--rebase <path>` (or `--rebase all`) to record today's export as the new base.
- `scripts/check_content_parity.py` compares edited files through their upstream copy, so it still proves that the exporter
  matches the encyclopedia pages; it lists the edited files instead of counting them as differences.
- Never change cell labels (`figures/*/cells[].label`): they are drawn into the images. Wrong labels go on the re-caption
  list below.

## 31 Oct 2026: reader edition, first pass (255 files marked edited)

- **Long-forms** (all 16: factbook, geopolitics, story engine, timeline for each world): removed production notes (repository
  paths, template lines, writing dates and "keeper" in titles, ruling and panel bookkeeping, superseded values); kept every
  fact. Each file that tags its statements explains the tags once in a key line near the top (attested, adapted, invented).
  The "Contradictions and gaps, with rulings" sections became reader notes (for example "Points of interpretation"). Plain
  H1s, blank lines around every table, km² and other units, British spelling, accented names as the canon spells them.
- **world.json** (4): `people_note` is now a readable dress-code paragraph; crowd percentages are stated as facts about the
  world (Mexica updated to the current canon mix: 25/30/15/10/8/7/5). Review notes without model names; plain "planned"
  notes. `grades_summary`: item names follow the new figure titles; notes rewritten for readers ("3 panels to be remade
  before A+. Main issue: ..."), with the full issue text instead of the 100-character cut; fixes start "Small points:".
- **Section leads**: 17 files with light fixes (Mexica 4, Inca 4, Maya 5, Haudenosaunee 4); the other 87 were already clean
  and stay generated.
- **Figures** (all 216): titles without the "Atlas:/Variation:/Display:/Digital:/Geopolitics:/Scale:" prefixes and the doubled
  "Variation: Variation 1:"; titles no longer repeat their group heading ("Districts of Qosqo", "Dress through time, part 1",
  "Architecture through time, part 1", "Everyday dress, 2035"); specific captions instead of the shared "Studio variation
  sheet, nine personas", "Text-free public messaging..." and "Leaders, state visits, embassies and posture..."; every caption
  60 characters or fewer; alt text rebuilt from the new title and caption; grade notes and `after_fixes` in reader English;
  credit dates fixed (see below). Cell labels unchanged.
- **site.json**: added `author` and `creators`; `how_to_read_web` and `how_to_read_book` (`how_to_read` stays as the web
  variant for existing readers); the Type credit now says Google Fonts on the web, embedded in the book; the images note no
  longer quotes pixel widths; canon kinds now Attested / Adapted / Invented (was "Evolved"), matching the long-forms.
- **glossary.json**: 21 general terms added (Four Suns, universe, our world, turning point, divergence, 2035, traveller, the
  four universes, attested, adapted, invented, canon, plate, panel, fact board, script board, no-text rule, expert grade)
  and 6 world terms (Huey Tlatoani, chinampa, Sapa Inca, Great Quipu, Long Count, Grand Council); every definition is at
  most two sentences, render notes removed; `see_also` recomputed. 58 terms.

## Code changes the same day

- `scripts/export_content.py`: the edited-file guard, `--merge`, `--rebase`; figure credit dates are now when the picture
  last changed (the uncaptioned image file, so recaptioning does not move it; plates and maps: when the code drew them),
  with `credits.date_basis`; alt text no longer reads "Climate and seasons, Seasons"; the panel grade of two same-titled,
  same-grade timelines is matched by its issue text (Maya dress timeline part 2 had the architecture note).
- `scripts/check_content_parity.py`: reads the upstream copy of edited files and lists them.
- `scripts/build_ebook.py`: uses `how_to_read_book` and `author` when present; the dress-code box is titled "The 2035 dress code".

## Re-caption list (labels drawn into the images)

- 31 Oct: all five fixed in the images (scripts via work/fix_caption.py) and in content/figures.

  heat peak" (no unit: "44 °C").

## Facts flagged by the editors (resolved 31 Oct 2026 by the continuity editor; rulings in docs/02-decisions-log.md)

- Mexica: pohua rule dated 2035 in the factbook and timeline, but story.md ties it to a hidden failure on 19 Sep 2017;
  geopolitics has visitors "from ... the Longhouse", while story.md says the Longhouse Confederacy does not exist in this
  universe; Federation population (150 million) was "not fixed" in the timeline.
- Inca: timeline gives Runa Simi 82% (the Qosqo figure) where the factbook has 70% nationally; "Putuqsi lithium" against
  lithium in the salt flats; the factbook's section order (1-5, 7-9, then 6, 10-12) follows the old template; the
  state-visit protocol and partner/office tables exist only in the internal canon.
- Maya: Montejo's Tabasco base 1529-31 against 1530-33; Tabasco inside the League against "only east of the Grijalva";
  "about ten kingdoms" against exactly ten; four party currents against eight blocs; factbook section order.
- Haudenosaunee: ironwork called the second foreign earner although tolls and freight rank above it; Hudson Bay posts'
  holder only in the factbook; the 2024 eclipse entry sits after the 2035 entries; forces listed add to about 41,400 against
  "~100,000 ready"; review note counts (95 images, 9 serious) differ from the other worlds' figures by design.

  **Resolved 31 Oct 2026** (canon sources and reader edition changed together):
  - Mexica: the pohua rule is a 2035 law whose hidden origin is the sealed 2017 inquiry (story, timeline with a new 2017
    entry); the Longhouse here is the Haudenosaunee confederacy at Onondaga, one of the Northern Confederacies, not the
    fourth world's Longhouse Confederacy (story, geopolitics); the Federation's 150 million is fixed, with its split (timeline,
    factbook).
  - Inca: 70% nationally, 82% in Qosqo (timeline); survey rights at Putuqsi, lithium from the salt flats (story,
    geopolitics, gazetteer); factbook in template order 1-12; geopolitics long-form gains the partner and office tables and
    the state-visit protocol.
  - Maya: Tabasco base 1529-31; only Tabasco east of the Grijalva in the League (timeline note 7); exactly ten kingdoms
    (geopolitics); four currents within the eight power blocs (factbook Parties row); factbook in template order.
  - Haudenosaunee: ironwork the third foreign earner (factbook); Hudson Bay posts held by Québec under Cree and Anishinaabe
    law (timeline note 8); the eclipse entry re-dated to the 8 Apr 2035 arrival; ~41,400 listed forces within ~100,000
    ready, the rest first-call reservists (factbook, timeline note 11); review note counts left by design.

## 1 Nov 2026: Specifications blocks

Production specs from the canon (docs/canon/<world>.md, canon/<folder>/city_kit.md, factbook, city_plan.json) added as a
`specs:` list of [label, value] pairs to the front matter of 28 section files (all marked `edited: true`; bodies unchanged).
Rows per file: transport, architecture, city, dress, language, religion, government in each world.

- Mexica: transport 8, architecture 8, city 7, dress 8, language 7, religion 8, government 7.
- Inca: transport 8, architecture 8, city 8, dress 8, language 6, religion 7, government 6.
- Maya: transport 8, architecture 8, city 8, dress 8, language 7, religion 7, government 7.
- Haudenosaunee: transport 8, architecture 8, city 8, dress 8, language 7, religion 7, government 7.

## 1 Nov 2026: number sweep (continuity editor)

- Infoboxes of the four worlds: Population reads "Capital about N million; nation about M million (...)" and a new Area row
  follows it (Inca "Nation" row folded in); canon notes say what the national figure covers. Mexica and Haudenosaunee label
  the core and the whole ("federal core" / "whole Federation"; "six-nation core" / "whole Confederacy"); the focus states in
  geo/<wid>/world_states.json carry the same labels and totals. Long-forms: Mexica factbook (Atlantic Republic 10 % plus
  British North 1 %), Haudenosaunee factbook and timeline (about 167,000 km² whole, about 84,000 km² core), Maya factbook
  density note. Rulings in docs/02-decisions-log.md, 1 Nov 2026.

## 1 Nov 2026: UX quick wins (site coordinator)

- **Alt text** (all 216 figures): the templated "A 3x3 grid of nine photographs ... Panels, left to right ...: ..." is
  replaced by "<Title>. <Caption>. <context> (<form> from the <World> world, 2035; the panels are named below the image.)".
  The context is the figure's group lead, or the section lead when the figure is the section's only one; nothing new is
  stated. The panel list left the alt text because every page lists the panels under the image (a screen reader heard it
  twice). Script: the session scratchpad `uxfix/rewrite_alt.py` (re-runnable).
- **Labels:** the Inca plate title "Architecture in 2035, by place type" is now "by building type", like its group and the
  other three worlds (figure id unchanged; Inca world.json grades item renamed to match).
- **Numbers from the sweep applied to files the sweep left alone:** Haudenosaunee geography lead (about 84,000 km² core,
  about 167,000 km² whole Confederacy); Mexica society lead ("the whole Federation's 150 million"); Mexica Federation fact
  board caption ("Whole Federation, 150 million: members, trade, forces").
- **Leads that contradicted the 31 Oct city kits:** Inca architecture ("compounds stack into towers" -> broad square stone
  towers with sky courts) and Maya architecture ("stack terraces" -> towers straight from the street round air-courts).

## 1 Nov 2026: travellers, film framing and the product name

Laurent: travellers and the film framing are not part of the project; the product is a "civilisation design", not an
encyclopedia. Edited: `site.json` (subtitle "Civilisation design", eyebrow "Civilisation design for four parallel worlds",
intro, creators, credits "Film" -> "Project", canon intro and notes), `glossary.json` (Four Suns, Universe, Our world;
the Traveller term removed), the four timelines and the Maya factbook (crossing days kept as in-world dates), the Mexica,
Maya and Haudenosaunee story engines (seeds and "what an outsider notices"), the Mexica language lead, and
`labels_from` "encyclopedia" -> "figure index" in 109 figures (exporter changed to match). Plates redrawn: the four script
boards, Mexica, Maya and Haudenosaunee calendars, Maya aquifer, Inca divergence.

## 1 Nov 2026: panel captions (reader text for every grid panel)

Every panel of every grid figure has a reader caption (`cells[].text`, 1-2 sentences, at most 220 characters), written
by one writer per world from the canon paragraph for that panel and checked against the current picture. Source:
`content/panels/<wid>.json` (schema in docs/17, "Panel captions"); the exporter copies the texts into the figure files
(`--merge` for edited ones). Labels unchanged. `pending_rerender: true` marks panels a held wave (r145-r147) will
re-render: their text describes the picture shown now and must be rewritten when the new picture is installed.

- Mexica: 384 panels; 379 from canon, 5 written conservatively; 276 pending re-render; 13 picture/label mismatches.
- Inca: 384 panels; 381 from canon, 3 written conservatively; 221 pending re-render; 24 picture/label mismatches.
- Maya: 384 panels; 381 from canon, 3 written conservatively; 283 pending re-render; 19 picture/label mismatches.
- Haudenosaunee: 384 panels; 384 from canon, 0 written conservatively; 280 pending re-render; 17 picture/label mismatches.

**For the world experts: captions written conservatively** (no canon paragraph for the panel; written
from the section text and the label only, no new facts). Check and replace with canon text:

- Mexica (5): Tenochtitlan from above and afar #7 (The city from Lake Texcoco); AI, devices and media #5 (Newsroom); Architecture through time, part 1 #3 (1600s, tecpan palace); Architecture through time, part 1 #7 (1767, Templo Mayor enlarged); On board and in the stations #5 (Serpent incline).
- Inca (3): Visitors from trading partners #2 (Mapuche man); Visitors from trading partners #3 (Highland woman, ochre mantle); Visitors from trading partners #4 (Amazonian man).
- Maya (3): Architecture in 2035, by building type #9 (2035, night); Vehicles of 2035 #8 (Shrine quay and electric launch); Foreigners and outside influence #2 (Woman, bordered cape and hat).

**Pictures that do not match their label** (captions kept neutral; for the render backlog):

- Mexica, Tenochtitlan from above and afar #1: Label promises an orbital view; the picture is a group of people on a terrace above the chinampas with the volcanoes behind.
- Mexica, Tenochtitlan from above and afar #3: Label is the Tetzcoco causeway (maglev, cycleway, open lake); the picture is a crowded pedestrian street of terraced towers leading to a white pyramid.
- Mexica, Tenochtitlan from above and afar #4: Label is skyline height; the picture is a low-rise canal street with cable cars overhead, no tower tops.
- Mexica, Tenochtitlan from above and afar #7: Label is the city from Lake Texcoco (dike, open lake); the picture is a canal quay at dusk with terraced towers and a white pyramid.
- Mexica, AI, devices and media #5: Label is a newsroom; the picture is a classroom of students threading beads at carved desks.
- Mexica, Architecture through time, part 1 #7: Label is the 1767 enlargement of the Templo Mayor; the picture shows a canal market colonnade with no temple.
- Mexica, Architecture in 2035, by building type #1: Label is housing; the foreground is a long low louvred hall (a dike hall in its scene) with residential towers only in the distance.
- Mexica, Districts of Tenochtitlan #6: Label is the working tower belt (20-30 storey stacks); the picture shows low terraced buildings, laundry and a playing green with no towers.
- Mexica, Tourists and visitors #3: Label is pilgrims at Cholollan (the Tlachihualtepetl mound on a dry plain); the picture is a terrace path above a lake with chinampas, no mound in view.
- Mexica, On board and in the stations #5: Label is the serpent incline (stepped-floor funicular on a tower flank); the picture is a level guideway along a canal seen from a cab.
- Mexica, Defence and civil protection #2: Label is a jaguar-order soldier at a mountain post; the picture shows a volunteer in a civilian cream quilted vest over a coverall, not the ochre-and-brown armour vest.
- Mexica, Economy and money #2: Label is paying in cacao; the picture shows tortillas on a comal and waiting customers, with no pay-disc, beans, mirror or cloth note in use.
- Mexica, Religion and ritual calendar #8: Label is the nemontemi shutdown (an empty, still city); the picture shows a procession of elders with censers on the precinct terrace.
- Inca, Architecture in 2035, by building type #6: Two women and a tunneller in a lamp helmet by a long wall; no children or school life.
- Inca, Architecture in 2035, by building type #7: A low glass-fronted pavilion with no tracks, platforms or vehicles; does not read as a transit hub.
- Inca, Qosqo from above and afar #1: Eye-level street scene with terraced walks and people; no orbital view of the valley.
- Inca, Qosqo from above and afar #2: Street-level tram in a market street; no aerial view and no puma plan.
- Inca, Qosqo from above and afar #8: Tapered towers along a stream; the Qorikancha precinct is not visible.
- Inca, Qosqo by day and night #1: Daylight family on stone steps; no freight, no pre-dawn darkness.
- Inca, Qosqo by day and night #6: Tram boarding at a platform; no gondola.
- Inca, Qosqo by day and night #7: Daylight weavers in a court; no Huatanay channel, not dusk.
- Inca, Districts of Qosqo #1: Wet plaza ringed by tall modern towers; none of the old core's narrow Inca lanes or two-storey courts.
- Inca, Districts of Qosqo #5: Same tram-platform composition as Wanchaq and Larapa; no market halls or stalls.
- Inca, People of Qosqo #4: Four Qosqo students on steps; no Mapuche or Kitu dress markers (küpam, trarilonko, long single braid).
- Inca, People of Qosqo #7: Porters in rust cotton carrying a bundle; no cushma robes or achiote face lines.
- Inca, People of Qosqo #8: Mixed group at a tram stop; no Chinese or Filipino visitors identifiable.
- Inca, Tourists and visitors #3: A lakeshore fishing beach with reed boats; Moray's circular terraces are not shown.
- Inca, On board and in the stations #7: An open lake quay with striped-sail catamarans; no port hall, no guest-cord desk.
- Inca, Screens in public #1: A mainline train at a heavy-rail platform; no tram stop, and the light band is only a tocapu strip on the canopy.
- Inca, Civic, state and religious display #1: A tram shelter with a woven harvest panel; no cord rack.
- Inca, Civic, state and religious display #3: A geometric tocapu tapestry; no painted mural of work scenes.
- Inca, Food in 2035 #8: The family eats outdoors on a cloth among stone ruins, not inside a home.
- Inca, Health and education #1: A family outdoors on stone steps with a nurse; no ward, beds or children in care.
- Inca, Sport, music and objects #1: A family group walking on a street; no panpipes and no band.
- Inca, Rural life and farming #1: A family group in a town square; no alpacas and no puna.
- Inca, Visitors from trading partners #2: A young man in a blue robe with Inca tocapu bands; no Mapuche makuñ, trarilonko or silver.
- Inca, Visitors from trading partners #4: A woman in a dark stand-collar jacket with a leather case (the Chinese merchant persona); no Amazonian man.
- Maya, Architecture through time, part 1 #5: Current picture is a c.1900 railway station front with track and a hand barrow; no Chenes earth-monster doorway, and rail is out of period for the 1700s.
- Maya, Architecture through time, part 1 #9: Blocks are white like salt (installed r141 salt-shed scene), not dark chicle; no river landing.
- Maya, Architecture through time, part 2 #9: Installed r142 market-street scene: the background hero is a huge stepped pyramid tower before blue mountains, not the flat-roofed 2035 garden towers of the label.
- Maya, Architecture in 2035, by building type #7: Installed r141 scene is a family on a terrace at sunset; no train, viaduct or station is visible.
- Maya, Architecture in 2035, by building type #9: Bright daytime water queue at a cenote; the label says night and no lit walkway or pylon is shown.
- Maya, Ichkaansiho' from above and afar #9: Installed r142 bus deck on a bridge over a full cenote; no rail and no long low hall with three viaducts, so it reads as a bus station, not the Itzimná interchange.
- Maya, Districts of Ichkaansiho' #3: Six people pose on the stairs of a terraced platform with stepped towers behind; no office street or plaza, so it can read as a second sacred zone.
- Maya, People of Ichkaansiho' #1: Installed r142 dockers on a quay with a hilly coastal city, cranes and high-rises behind; Kanasín is the flat inland low-income district.
- Maya, People of Ichkaansiho' #6: Everyone wears Maya ipil and embroidered shirts; no guayabera or striped rebozo, so the family reads as Maya, not Mexican.
- Maya, People of Ichkaansiho' #9: Most visitors wear Maya white ipils and headbands; no Columbian pale suits or Brazilian printed cotton.
- Maya, Tourists and visitors #9: A poled plank boat under a stick canopy at an orange sunset: no electric drive, solar canopy, hammocks or flamingos.
- Maya, Dress in daily life, 2035 #7: Partly: players kick the ball with their feet in trainers; no stone rings or hip yokes, so it reads as football rather than pitz.
- Maya, Defence and civil protection #4: Installed r141 scene is a golden-hour outdoor terrace with a ziggurat and mountains behind, not a night watch room with wall leaves.
- Maya, Leaders and offices #5: Partly: a daytime open terrace with a mountain range behind, not the night watch room of the label.
- Maya, Leaders and offices #8: Installed r141 Aquifer Commission engineers on a roof terrace: no coast guard (white with black bands), no sea or cutter; a holster-like pouch reads armed.
- Maya, State visits and embassies #9: Partly: the escort vessels are wooden lateen sailing ships with carved prows, not white-and-black wing-sail coast-guard cutters.
- Maya, Governance and law #3: Installed r141 tun-ending binding scene on a roof: no open popolna, no batab, no bean count into two covered gourds.
- Maya, Religion and ritual calendar #8: Partly: players in jerseys and trainers kick the ball with their feet, rings lie on the floor and no hip yokes are worn, so it reads as futsal rather than the hip-struck rain match.
- Maya, Vehicles of 2035 #4: Installed r142 four-wheel enclosed cart-taxi (reads as a minibus), not the three-wheeled tricycle taxi of the label.
- Haudenosaunee, AI, devices and media #2: Shows a station platform with a decorative bead mural and a train, not the seven-segment review wall in the council hall.
- Haudenosaunee, AI, devices and media #5: Evening tram stop with a family holding palm-stones; no council broadcast panel is visible.
- Haudenosaunee, AI, devices and media #7: Three Sisters field with people and a cart, but no field robot is visible.
- Haudenosaunee, Architecture through time, part 2 #1: Labelled 'Steel tower' but shows a stone obelisk, a glass-vaulted hall, a tram and a streamlined car at dusk; no steel tower.
- Haudenosaunee, Onondaga from above and afar #1: Labelled 'from orbit' but shows a low-to-mid oblique aerial in which the city reads as a short line of small buildings, not a 32 km band.
- Haudenosaunee, Onondaga from above and afar #3: Labelled summer greenways but shows a muddy autumn lane of one-storey bark huts with a military-style truck; no greenway or leaf.
- Haudenosaunee, Onondaga from above and afar #4: Labelled 'At roof height' but shows a ground-level tram platform.
- Haudenosaunee, Onondaga from above and afar #8: Labelled pine grove and council ground but shows a paved plaza, a hall and a tram; no pine grove.
- Haudenosaunee, Districts of Onondaga #2: Shows residents by a fountain in front of residential galleries with washing; nothing marks a business district or treaty quarter, and no foreigners.
- Haudenosaunee, People of Onondaga #7: Labelled Québec and New England spouses, but every walker wears Haudenosaunee beaded wraps and ribbon skirts; nobody reads as coastal-born.
- Haudenosaunee, Five cities #2: A family on a night quay beside a ferry; nothing identifies Tkaronto (no sandbar spit, no treaty-port frontage).
- Haudenosaunee, Five cities #3: A family on a station platform; no river city or customs door that would identify Skahnéhtati.
- Haudenosaunee, Five cities #4: A family husking corn beside a wooden heritage streetcar at a stop; no town of Ganondagan is shown.
- Haudenosaunee, Five cities #5: A hull on a rail cradle at a lakeshore; no falls, gorge or city that would identify Onguiaahra.
- Haudenosaunee, Sport, music and objects #6: Labelled snow snake, but children ride a sled down an ice slide; no snow snake poles are thrown.
- Haudenosaunee, Sport, music and objects #7: Labelled recording studio, but musicians perform outdoors on a snowy gallery above the rows; no studio.
- Haudenosaunee, Sport, music and objects #8: Labelled everyday objects, but shows three musicians with drums and a fiddle rather than a flat-lay of objects.

**Canon contradictions the writers met** (captions avoid both readings; for the continuity editor):

- Mexica: interiors table says no screen on any living-room wall, Digital life puts a woven cloth screen there; the
  Tlatocan speaker is canon Mazatl Ixtlilcuahuac (Tlaxcaltec man, 61) but the current pictures show a young woman; the
  architecture lead says "broad straight residential stacks" while most current pictures still show slender shafts.
- Inca: the 1 Nov rule bars stand collars on Inca officials, but the held envoy-to-China scene and the Rimaq clerk persona
  give Inca men one; religion_governance.md governance #9 puts a woman's face on the plaza screen, the later ruling allows
  only the Sapa Inca's face (the current picture shows a woman).
- Maya: atlas_ch5-7.md ch5 intro still has "a single contact wire above each track" (wireless ruling of 26 Oct);
  atlas_ch1-4.md ch3 §5 "Her father wears..." probably means her husband; Kusamil has "no garden towers" (ch7 §3) but the
  cities and tourists grids show towers there.
- Haudenosaunee: ai_tension.md still has "palm slabs of dark glass" (digital.md: oval palm-stones); spec.json/fixpass.json
  canon_changes still say "one slender open-lattice timber lookout" (city_kit.md: closed, shingle-clad tower); digital.md
  keeps screens out of bedrooms, interiors panel 5 has a glowing device on a sleeping platform; the atlas has forest-green
  corridor trains, many fix scenes and pictures rust-and-cream.

## 1 Nov 2026: content test rulings, Mexica and Inca (world experts)

Rulings in docs/canon/mexica.md and docs/canon/inca.md ("Rulings, 1 Nov 2026 (content test)") and docs/02-decisions-log.md.
Edited: Mexica sections interiors, history, technology, defence, rural, geography, city, food, digital, language; Mexica
timeline and factbook; Inca sections history, technology, interiors, defence, language, climate, family; Inca timeline;
figures mexica-interiors #1, mexica-atlas-above (alt), inca-ward-t1 #8, inca-atlas-people #9, inca visitors #7,
inca-map-trade (alt), with the same texts in content/panels; glossary +18 Mexica and +25 Inca terms. The Mexica
home-screen contradiction (interiors against digital life) is resolved: a cloth screen, no television set.

## 1 Nov 2026: content-test rulings, Maya League and Longhouse Confederacy (world keepers)

Rulings: docs/canon/maya.md and docs/canon/haudenosaunee.md, "Rulings, 1 Nov 2026 (content test)"; log in docs/02-decisions-log.md.

- Maya: timeline (highlands 1541-1560s, the 1559 truce, Verapaz, Chontalpa note 7, Columbia), factbook (naming row, tower wording, "big four", Columbia, the ten kingdoms in brief, history hook 10), geopolitics (Ch'orti' and Mam kin, "The wider world"), story (Basin Council), religion section ("Gods, books and day-keepers"); captions: foreigners 7 and 8, language groups 6-8 and the plate caption and alt (Tsotsil), governance 6 (water accord), economy 7 (Chontalpa), world map caption and alt (no state count).
- Haudenosaunee: world.json people_note and dress lead (street of ten; one in five in plain basics; work dress only on duty), society (two scopes of the mix), transport specs (modal shares to 100 %, livery), timeline and factbook (Handsome Lake wording, 1939-45, Southern Sea Republic, "Whittlesey"), geopolitics ("The wider world"), religion (recitation spec row, "Thanksgiving, in public terms"), government ("The Great Law in brief"), leisure (lacrosse and the wooden stick), family (adoption's roots); captions: day and night 8, religion 8, architecture part 2 panel 8, interiors 5, defence 4, from above 5.
- Glossary: 32 Maya and 28 Haudenosaunee terms, including a pronunciation entry for each.

Re-caption list (labels drawn into the images): Maya language groups panel 6 "Tzotzil man" and panel 7 "Tzeltal woman" should read "Tsotsil man" and "Tseltal woman" (spelling ruling); the texts already use the new spelling.

## 22 Nov 2026: panel-text drift, Cemanahuac (Mexica keeper)

Four panel texts differed between content/panels/mexica.json and the figure files; each was ruled against the installed
picture and canon, and both files now carry the same text. From above and afar #1: the orbit view (installed since 14 Nov),
shortened to 220 characters, no longer pending re-render. Dress in daily life #7: the picture shows an alley court with stone
rings and fans on the wall tops, no modern stand. Screens in public #4 and #6: "ulama" (glossary term) replaces
"ullamaliztli"; the Great Court is not named, because neither picture shows it (no roof over the match on #4; an oval bowl
on #6 where the Great Court is a long rectangle).
