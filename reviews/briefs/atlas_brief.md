# Atlas brief (shared by every expert panel writing Four Suns atlas grids), 25 Oct 2026

Goal (Laurent): the Visual Bible becomes an encyclopedia a stranger can read like Wikipedia. Every grid is both a set of
reference images AND a figure in an article, so each panel must show one clear, believable fact about the world. Everything
must be believable and consistent with canon already set. Decide everything yourselves on historical, urban and design
grounds; do not ask the user. Mark every invention INVENTED and every real-history anchor ATTESTED.

## Read first (mandatory)
CLAUDE.md, docs/08-prompt-lessons.md, docs/09-religion-governance-index.md, docs/10-city-atlas-plan.md, docs/03-production-rules.md,
docs/canon/<world>.md, canon/<world>/*.md (ai_tension, religion_governance, economy_interiors), canon/<world>/script_spec.json,
docs/02-decisions-log.md (your world's entries). Model jobs: work/r60..r75 (e.g. work/r61/jobs.json, work/r62/jobs.json).

## Output per grid
- A 3x3 grid job (16:9 panels, thin white gutters, text-free) in the work folder you are given, same skeleton/refs/aspect/
  resolution/quality as the model jobs of that world (copy image_urls from them; for Haudenosaunee use the CORRECTED everyday
  wardrobe sheet URL in renders/manifest.json references.hau_everyday_sheet_v2 as image_urls[0]). Prompt under 3,200 characters.
  It must contain "PANELS: 1 ... 2 ... 9 ..." numbering and end with a "NEVER:" line (work/single_from_grid.py splits it).
- caption.json with 9 short labels per grid (keyed like the jobs).
- A prose file canon/<world>/atlas_<chapter>.md: for each grid, the 9 panels as encyclopedia entries (heading, 2-4 sentence
  caption in plain neutral encyclopedic prose, with ATTESTED/INVENTED tags dropped to a trailing note), plus a 120-200 word
  chapter introduction. This prose is what readers will see next to the images.
- Log decisions in docs/02-decisions-log.md and add a short canon section to docs/canon/<world>.md.
- Do not render. Return the panel one-liners and the file list.

## Hard rules (QA has failed all of these before)
- NO TEXT/numbers/glyphs/logos/flags in renders; screens and signs are plain glowing panels.
- TRANSPORT (Laurent's review): every rail, tram, elevated line and cable car must be fully specified so it continues in both
  directions to a station, tunnel portal with a visible portal, tower or the horizon. No vehicle emerging from a wall, pillar or
  building. Cable cars: cabins hang from ONE continuous cable per line, running tower to tower in clean parallel spans that do
  not cross or tangle; stations shown where a line ends. When in doubt, show the line receding to the horizon.
- FACES: varied ages, every face distinct, no near-clones; describe at most 3 close-ups per grid.
- Ornament: Mexica xicalcoliuhqui (stepped band ending in a round spiral hook) only, never a square key-fret; Inca tocapu as
  separate cells; Maya solid stepped triangles; Haudenosaunee purple-and-white bead diamonds.
- Haudenosaunee: no tree/pine/animal/scene print on any garment; white pine only on vehicles and rigid plaques; feathered
  gustoweh on men only; 3-5 storey barrel-roof longhouse blocks; no masks, antlers, condolence strings.
- Maya (drought year): dry olive-grey-straw vegetation, flat dry plain, no pools, no mountains, no glass towers; towers are terraced
  garden towers of 10-25 storeys.
- Inca: flat or low thatch-shaped roofs, no spires/steep roofs/castles, no gold except one thin band on the Qorikancha, no glass
  walls, qollqa are rows of long rectangular storehouses.
- Mexica: one pyramid with two stairs, blue Tlaloc left, red Huitzilopochtli right, round Ehecatl temple; talud-tablero tezontle
  towers; wing-sail carriers not square-sail ships; no brass scales, tablets or Western courtroom/museum kit.
- No travellers from our world. Visitors are people of this world and of the nations on its map (vary the partner nations: do not
  default to Chinese; see docs/10-city-atlas-plan.md).
- Seasons must be real for the climate and consistent with canon (Maya: drought year; Haudenosaunee: four seasons).
