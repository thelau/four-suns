# Production rules (apply to every prompt and every review)

## Model and format
- Krea model `openai/gpt-image-2.6-flare` since 17 Nov 2026 (was 2.5-flare; Laurent: rules first, 2.6 best on average in the r155/r156 tests); a job may name another model in its "model" field. Input: prompt, aspect_ratio (16:9 default; 4:3 for single cells of 3x2 grids;
  2:1 possible), resolution 4K, quality max, background opaque, image_urls (≤10 references).
- Prompts are self-contained, ≤ 3,200 characters (≤ 3,000 for single panels since 1 Nov 2026, to fit the exchange block). Write positive, concrete descriptions;
  one compact NEVER line at the end. Long negative lists backfire.
- Grids: "Hyper-realistic documentary photography plate, one image containing a 3x3 grid of nine equal panels separated by
  thin white gutters, no captions" (3x2 for cities). Panel order = caption label order (row-major).
- Look: natural light, true colour, real weathering, ARRI Alexa 35 look; documentary, never "concept art".

## NO TEXT RULE (permanent)
No letters, numbers, characters, pseudo-script, logos, brand marks, flags, jersey numbers or readable signs anywhere. Signs are
plain glowing panels or abstract ornament. Captions are added in code (`scripts/caption.py`: dark rounded box, bottom-left of
each cell, DejaVu Sans Bold at width/95). Any text found by QA is a defect (critical if legible).

## Evolution and exchange rule (1 Nov 2026, Laurent; replaces the purity test)
- Heritage survives as RULES, proportions, materials, ornament grammar, script, calendar, kinship and ceremony applied to
  2035 density and technology.
- Exactly ONE sacred zone per city (Mexica: Templo Mayor precinct only; Inca: Qorikancha; etc.). No extra temple-pyramids,
  no shrines on towers.
- Every 2035 world is also a trading society. Everyday life mixes local, hybrid and borrowed things in proportions set by
  context (each world's context ladder in docs/canon/<world>.md: ritual and state ~90 % local; capital street about half
  local, a third hybrid, the rest foreign; youth, nightlife and ports more mixed; countryside mostly local). Borrowed things
  come ONLY from partners on this world's own map (canon/<world>/world_states.json) through a named channel (trade,
  migrants, students, tourism, media, treaty, licensing, intermarriage).
- Most borrowed things are domesticated (local material, ornament dose, use, name or setting); some stay frankly foreign
  (the foreign quarter, the import shop, the guest, the licensed machine).
- Ornament is not on everything: the ornament sheet governs locally made ornament only. Plain mass-made items carry none.
  Foreign residents and guests wear their own patterns, never the host's motifs.
- 2035 vessels and vehicles show at least two post-1980 technologies (foils, wing sails, electric drive, composite hulls,
  automation…); they may be imported or licensed from a partner, in that partner's form, with local livery. Raw logs,
  reeds, thatch or paddles appear only in labelled historic-root panels.
- **Identity test** (replaces "strip the paint"): (1) a stranger names the world within three seconds from its core
  (buildings and skyline, materials, faces, the ornament grammar on SOME items, the calendar or sacred zone); (2) every
  foreign or hybrid element traces to a partner on this world's map and a channel; (3) nothing exists only because of OUR
  world's post-divergence history (no our-world brands, colonial forms, US look, text or flags); (4) nothing reads as a
  1500s original; (5) the world's foreign mix looks like ITS partners, not like the other three worlds or a generic
  global look.
- QA never flags a borrowed item as a defect when it passes the identity test; it flags only untraceable or our-world
  imports, and foreigners dressed in the host's ornament.

## People sync (13 Oct)
- Every 2035 image: paste the world's people_block; occasion_block only for festive/night/ceremonial/formal panels.
- Reference image 1 = the world's everyday wardrobe sheet ("copy clothing only, never props, caps, logos or boats").
- Cast every panel explicitly (who, what they wear from canon, what they do). Crowd mixes are in each people_block.
- Historic timelines take their people from the wardrobe timeline grids (no 250 years of buckskin; trade cloth from the 1650s
  for the Haudenosaunee, etc.).

## Ornament sync (23 Oct)
- Reference image 2 = the world's code-drawn ornament sheet (`canon/<world>/ornament_ref.png`; hosted URLs in
  prompts/ornament_ref_urls.json). Every pattern, border and livery uses only these motifs and colours.
- Never Greek key / meander, colonial lace or roses, cobalt "Delft" blue (Maya), gold roofs (Inca).

## Canon specifics (full detail in docs/canon/<world>.md)
- Mexica: Templo Mayor = one platform, TWO parallel stairs, blue-white Tlaloc shrine north/left, red-white Huitzilopochtli
  south/right from the west plaza. Towers = residential stacks (talud base, tezontle and stucco shafts, tablero bands),
  never pyramids, never brick or glass curtain walls. Upright ahuejote trees; grackles; maize tortillas. Night light patterns
  never four-fold symmetric (they read as swastikas). Maglev nose is a serpent head with a feather collar.
- Inca: guests of the mountain; matte bronze roofs, never gold; no clay tile, no round arches, no domes/pyramids/spires;
  tocapu = separate motif squares; urpu (aryballos) = long narrow neck, flared rim, two low strap handles, pointed base;
  small native Orestias fish (no trout); no tomatoes or limes; men short-haired in wrap jackets with tocapu bands.
- Maya: drought year (low cenotes, chultun lids, dry-season forest, flat horizon in the north); Puuc garden towers with
  lattice crests carrying solar; corbel vaults (no Roman arches; round Postclassic columns allowed, no classical capitals);
  turquoise Maya blue; pib is an earth pit; horizontal log hives; one woman in five K'iche'.
- Haudenosaunee: 3–5 storey cap; long barrel-roofed longhouse-proportioned blocks with ridge skylights; small Onondaga Lake
  with a close far shore; one old-growth white-pine grove per city; no flags, no towers beyond one slender lookout, no CN
  Tower / Toronto skyline; gustoweh feather counts by nation (Mohawk 3 up, Oneida 2 up 1 down, Onondaga 1 up 1 down,
  Cayuga 1 angled, Seneca 1 up); no Plains war bonnets or feather fans; nothing hair-like or trophy-like in anyone's hands.

## Urban scale (24 Oct, being finalised by the urban-scale review)
Cities must read at their stated size and as real urban fabric: extent to the horizon, layered depth, repeated fabric,
density, mixed use, transit volume, infrastructure (rail, ports, utilities, logistics), street life. Don't let foreground
onlookers on terraces shrink the city. Haudenosaunee reads large through extent, continuity and infrastructure, never
height. When the review lands, paste its "rule" here verbatim and into every canon world_block.

## Fixing images
- A whole image is re-rendered only if most panels fail. Otherwise render the single panel as its own 16:9 (or 4:3)
  photograph matching the grid's light and lens, and paste it with `scripts/assemble.py` (cover-crop, gutters preserved;
  `keep_caption` for sheets with baked caption strips).
- Code retouch (`assemble.py` inpaint) only for tiny marks (a logo on a shoe). Larger inpaints smear (tried, reverted).
- After any patch: look at the seam at full resolution and confirm captions above/below are intact.

## Review standards
- Expert grading: "accuracy / evolution" letter grades (A … D). Verdicts: APPROVED, APPROVED WITH PATCH, NEEDS RE-RENDER.
- Forensic QA severity: critical (unusable), major (an attentive viewer sees it), minor (only on pause/zoom).
- Production-ready = A- or better on both axes, no critical or major QA defects.

## Urban scale rule (25 Oct 2026, from reviews/urban_scale_r19.md)
SCALE (every city prompt): state the population and make it visible: built fabric unbroken to the horizon and fading into haze, at least three depth layers and three infrastructure layers (transit, utilities, freight or water), rush-hour crowds; people under one fifth of frame height and never placed in front of the city view; never a lone building against empty land, water or sky. World-specific line: see <world>.rule.
Per-world lines are in each docs/canon/<world>.md under "Scale rule". 3x2 city panels are ~1.19:1: render 4:3 and cover-crop with scripts/assemble.py.

## Interim installs (Laurent, 18 Nov 2026)
A new render that does not make the A+ bar but is better than the picture it would replace takes its place as an interim: the world expert confirms it has no core-rule breach (text, our-world item, antique look, wrong city size or towers), the cell keeps `pending_rerender: true`, the register job stays open with the grade and try count, and the next-try scene is written. A new picture with no predecessor waits for its plate.
