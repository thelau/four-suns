# Four Suns — 2035 continuity brief (costume + world sync)

Four Suns is an anthology mockumentary: four parallel universes in 2035 where one Indigenous civilisation was never conquered
(Mexica / Cemanahuac, Inca / Tawantinsuyu, Maya League, Haudenosaunee Confederacy). Each universe has ONE turning point; the rest of
the world evolved accordingly (China is a major trade partner of Mexica and Inca; Spain still exists for the Maya; English for Haudenosaunee).
Renders: GPT Image 2.5 via Krea, 16:9 4K, hyper-real documentary look.

## The problem the director (Laurent) raised
"Why are the people in the various pictures (food, cities, contexts and others) not wearing what you imagined their wardrobe to be for
every day and special occasions in 2035? Make sure everything (the whole simulated 2035) is in sync."

Diagnosis: the approved 2035 wardrobe studio grids (CANON_look_every, CANON_look_occ) and the "2035 in context" street grid (CANON_street)
define how people dress. But every cities / food / vehicles prompt improvised its own costume description (e.g. Inca food asked for
"uncu tunics, yacolla mantles", which produced long-haired men in rough 1530s mantles, while canon 2035 Inca men have short hair,
asymmetric wrap jackets with tocapu bands, tapered trousers and trainers). The result looks like a different century.

## Your job (one world)
You are a costume-continuity supervisor plus production designer for ONE world, working with the standards of a historian of that culture.
Files are in `sync/<world>/` (relative to the scratchpad /tmp/claude-0/-home-claude/e3ced52e-f5fd-53f2-bbe0-a6c86f31de92/scratchpad):
- CANON_look_every.jpg — 2035 everyday wardrobe, studio (approved canon)
- CANON_look_occ.jpg — 2035 occasions wardrobe, studio (approved canon)
- CANON_street.jpg — 2035 in context, street grid
- CANON_arch35.jpg — 2035 architecture by building type
- anchor_current.jpg (Mexica also anchor_night_old.jpg) — the world's city anchor
- CURRENT_cities.jpg, CURRENT_food.jpg, CURRENT_vehicles.jpg — latest grids (captions were added in code; the model renders text-free)
Also read (do not edit) `bible/build.py`: your world's dict holds the expert review notes, the round-5 panel grades and the outstanding
fixes (`panel.fixes`) that MUST be carried into the new prompts. `sync/all_prompts.json` holds the most recent prompts sent
(round 6 = job ids 391460b5 Mexica cities, 9e833160 Inca food, f7062969 Maya food, 95a32872 Haudenosaunee cities); reuse their
content fixes. `r8/spec.json` holds panel caption labels per grid. Look at every image with the Read tool, carefully, zooming by
cropping with PIL if needed (write crops to sync/<world>/crops/).

### Step 1 — Canon
Study the canon wardrobe grids and write the ONE canonical description of how people of this world dress in 2035:
- `people_block` (paste-ready, 120-180 words): everyday dress for men, women, children, elders, workers; hair rules; footwear; fabrics,
  colours and signature details (as seen in the canon images); and the CROWD MIX: what share wear fully heritage-derived 2035 dress vs
  mixed vs global basics (be realistic for a modern megacity; global basics never dominate and are always worn with at least one local
  signature piece). Describe garments positively and concretely so an image model reproduces them.
- `occasion_block` (60-120 words): what is worn at festivals, ceremonies, night out, formal work, to be used only in such panels.
- `canon_issues`: anything in the canon grids that is itself wrong (review notes mention e.g. Inca wedding drifting to a Western gown,
  Maya airline uniform as a Western sheath, Mexica long braids, Haudenosaunee crowds in jeans/hoodies) and must NOT be propagated.

### Step 2 — World grammar
`world_block` (80-130 words): the 2035 architecture / material / signage / street-furniture grammar consistent with CANON_arch35 and the
anchor, so every grid shares it. Keep the established rules: heritage survives as rules, proportions, materials and ornament on 2035 density
and technology; exactly one sacred zone per city; vessels show >=2 post-1980 technologies (never raw logs, reeds, thatch or paddles);
test: strip the paint and nothing should look like a 1500s original nor generic Western. NO TEXT RULE (no letters, numbers, characters,
flags anywhere; signs are plain glowing panels or abstract pattern only) because captions are added in code.

### Step 3 — Audit
Audit anchor + cities + food + vehicles panel by panel: for each panel give a verdict `in sync` / `drift` and one line on why (people,
architecture, vehicles). Be specific and honest.

### Step 4 — Prompts
Write FULL paste-ready prompts (each one self-contained, 1,800-3,200 characters) for: `cities`, `food`, `vehicles`, and `anchor`.
- Keep the same grid layout and the SAME panel order as the caption labels in r8/spec.json (cities 3x2, food 3x3, vehicles 3x3)
  so code captions still fit, unless a panel must change (then give new labels).
- Every prompt embeds the people_block (and occasion_block only for panels that are festive/night/ceremonial), the world_block,
  the NO TEXT RULE, and each panel's people explicitly cast (who, what they wear from canon, what they do).
- Carry over all outstanding expert fixes from panel.fixes and the round-6 prompts.
- Two reference images will be attached to every render: image 1 = CANON_look_every, image 2 = CANON_look_occ. Write into each prompt a
  sentence like: "Reference images are wardrobe sheets: dress every person in the garments, silhouettes, hair and footwear shown there;
  do not copy the grey studio, the grid layout or any caption."
- `anchor`: one single 16:9 photograph (not a grid): a street-level establishing shot of the capital in 2035, daytime, a busy everyday
  scene that shows the world_block architecture, one transport, food/commerce, and 15+ people dressed exactly per people_block.
  For Mexica this replaces the old anchor (which predates the rules: neon glyph signs, etc.).
- Never put reasons or negatives as long lists; one compact NEVER line at the end is fine.

### Output
Write `sync/<world>/spec.json` with keys: people_block, occasion_block, world_block, canon_issues (list), audit (dict of lists:
anchor, cities, food, vehicles; each item "Label — verdict — reason"), prompts (dict: anchor, cities, food, vehicles), labels (dict:
cities, food, vehicles lists in order; anchor single label). Validate it loads with json. Do NOT call any image-generation tool.
Return a short summary (under 250 words): the 3-5 biggest sync failures you found, and any canon issue the director should know.
