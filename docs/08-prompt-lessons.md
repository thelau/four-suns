# Prompt lessons (25 Oct 2026): failures QA caught, so new briefs avoid them

Source: reviews/*_qa4..qa7 and the AI-grid rounds r38-r46. Put these in every new grid brief.

## Always include in the prompt
- NO TEXT RULE sentence; screens, signs, pages, plaques are plain glowing panels or blank cream leaves.
- Reference 1 = world everyday wardrobe sheet (copy clothing only); reference 2 = ornament sheet. Prompt under 3,200 characters.
- The world's people_block, and the one-sacred-zone rule; no private cars.
- Scale rule for wide frames: state the population, city to the horizon, people under 1/5 frame height, never in front of the view.
- A NEVER list tailored to the world (below).

## Failure patterns seen, with the fix wording
- Generic Western/Chinese office kit (swivel chairs, monitors, laptops, blazers, glass boxes): ban them, describe benches, mats, carved tables, obsidian mirrors or cord devices instead.
- Machines read as excavators or military quad bikes: describe low rounded composite hulls, no cab, no tracks, no claws, no knobby tyres, pale colours, no emblem.
- Western or brimmed hats on workers: "bare head, topknot / headband / chullo / plaited band".
- Greek-key meander: only the world's own ornament; say what the band is (separate tocapu cells; solid stepped triangles; diamond-and-line wampum; xicalcoliuhqui hook).
- Pseudo-text on friezes, hems, tram fronts, belts, codex pages: "plain solid bands, no letter-like marks", "tram front plain dark with lamps only", "pages blank cream with thin red frames".
- Crosses (red-cross ambulances, cross finials, K'an quatrefoils read medical): ban plus-shaped marks; clinics use the world's herb or chakana.
- Emblems on clothing (Haudenosaunee white pine): only on vehicles and rigid plaques, never clothes, never banners.
- Towers over the cap in Haudenosaunee: nothing over 5 storeys, flat low horizon.
- Maya drought year: dry olive/grey/straw forest, no lush green, no pools, flat plain (no mountains, no glass skyscrapers), bare potted plants only.
- Inca: flat or low thatch-shaped roofs, no steep hipped or pyramidal roofs, no spires/bell towers, no gold, trapezoid openings, no round arches.
- Mexica: one pyramid, TWO stairs, blue Tlaloc left, red Huitzilopochtli right, one round Ehecatl temple, no dome; talud-tablero tezontle towers.
- Western book spines: screenfold codices lying flat in cases or zig-zag open on lecterns.
- Cloned faces: give each person a different age, face, height, garment variation.

## Believability checks for sacred and political content
- No real sacred masks, medicine objects, condolence strings or antlers (Haudenosaunee); no human sacrifice shown (Mexica canon: blood donation / autosacrifice as civic rite).
- Ceremony shown at design level; any real ritual invented for 2035 is marked invented in the canon file.
- Law and government are shown through objects and spaces (seating, cords, belts, mirrors, calendars), not through signs with text.

## Added after the economy and interiors round (25 Oct 2026)
- Haudenosaunee: the people_block says plackets carry "sun, moon and stars" and the world block repeats the white pine, so renders fuse them into a pine-and-moon PRINT on shirts and sweaters (seen in 4 panels). Always add: "no tree, pine, conifer or fir shape on any garment or bag; plackets carry only small round sun discs, crescent moons and five-point stars in plain bead dots; men's and youth sweaters plain dark wool". Antlered deer plaques read as regalia: use a turtle clan plaque. Glass panels around a hearth read as a modern fireplace: open stone hearth with a low kerb.
- Mexica: a plain square zigzag or key-fret on aprons and curtains reads as Greek key. Always describe the xicalcoliuhqui as a stepped band whose steps end in a ROUND SPIRAL HOOK, alternating with chevrons. Ships are 2035 wing-sail carriers (white hull, tall rigid wing sails), never wooden square-sail. No tablets, glass tables, brass scales, Western courtroom or museum kit.
- Maya: window views must be a FLAT dry plain (no ridge, hills, mountains, sea, green trees); towers are terraced garden towers of 10-25 storeys, never glass slabs; free-port panels need wing-sail ships and low limestone buildings only.
- Inca: round conical-thatch huts read as an African village (qollqa are long rectangular stone storehouses with gabled thatch or dark-metal roofs in rows); church-tower spires creep into hazy city backgrounds (ban them explicitly); no glass walls or steel mullions; neon strips read as a Western club (use warm cord lines and bronze lamps); silver ingots must stay grey, wooden sailing ships read 1500s.
- Process: build single-frame fix prompts with work/single_from_grid.py (supports a full 'scene' override); never reuse the grid wording "3x3 grid" in a single-frame job. A 4K download cut off by a backgrounded fetch leaves a truncated PNG in renders/full: delete it and fetch again.

## Added during the atlas round (26 Oct 2026): canon animals and kit
- OLD WORLD ANIMALS never arrived in the Mexica, Inca and Maya worlds: no horses, cattle, sheep, pigs, chickens or European dog breeds (a horse-drawn wagon appeared on an Inca bridge). Allowed: llama, alpaca, vicuña, guinea pig, turkey, Muscovy duck, Mexican and Andean dogs, bees. Haudenosaunee: colonies stayed coastal; draft animals are not shown; dogs fine.
- Instruments: Mexica huehuetl, teponaztli, conch, flutes; Inca siku, quena, pututu, drums only (no string or brass); Maya marimba is imported (African origin via Caribbean trade) and conch, drums, flutes; Haudenosaunee water drum, rattles used publicly, fiddle (post-contact) and voices.
- Tablets/laptops/monitors never appear: palm slabs and mirrors as plain glowing panels only.
- Visitors: regional dress of their own world; no jeans, backpacks, hoodies, logo caps, camera straps, wheeled suitcases (use woven bundles, baskets, cloth-covered carts).
- Distant skylines must be the world's tower kit (state it as colour and form, not only as a ban); a plain 'no glass towers' ban is not enough.
- One cable per gondola line; one contact wire per tram line; trains need rails visible both ways.
