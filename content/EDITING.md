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
