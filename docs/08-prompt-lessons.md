# Prompt lessons (25 Oct 2026): failures QA caught, so new briefs avoid them

Source: reviews/*_qa4..qa7 and the AI-grid rounds r38-r46. Put these in every new grid brief.

## Always include in the prompt
- NO TEXT RULE sentence; screens, signs, pages, plaques show pictures, video, cords and tocapu cells, or blank cream leaves (screens are NOT blank panels any more: see 25 Oct digital-life lessons; numerals added in code).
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
- Inca: flat roofs only (planted or a flat bronze roof plate), towers are broad square grey-stone blocks with vertical walls (city kit, never 'battered' or 'stacked'), no spires/bell towers, no gold, trapezoid openings, no round arches.
- Mexica: one pyramid, TWO stairs, blue Tlaloc left, red Huitzilopochtli right, one round Ehecatl temple, no dome; towers are broad straight square blocks (city kit, never 'talud-tablero').
- Western book spines: screenfold codices lying flat in cases or zig-zag open on lecterns.
- Cloned faces: give each person a different age, face, height, garment variation.

## Believability checks for sacred and political content
- No real sacred masks, medicine objects, condolence strings or antlers (Haudenosaunee); no human sacrifice shown (Mexica canon: blood donation / autosacrifice as civic rite).
- Ceremony shown at design level; any real ritual invented for 2035 is marked invented in the canon file.
- Law and government are shown through objects and spaces (seating, cords, belts, mirrors, calendars), not through signs with text.

## Added after the economy and interiors round (25 Oct 2026)
- Haudenosaunee: the people_block says plackets carry "sun, moon and stars" and the world block repeats the white pine, so renders fuse them into a pine-and-moon PRINT on shirts and sweaters (seen in 4 panels). Always add: "no tree, pine, conifer or fir shape on any garment or bag; plackets carry only small round sun discs, crescent moons and five-point stars in plain bead dots; men's and youth sweaters plain dark wool". Antlered deer plaques read as regalia: use a turtle clan plaque. Glass panels around a hearth read as a modern fireplace: open stone hearth with a low kerb.
- Mexica: a plain square zigzag or key-fret on aprons and curtains reads as Greek key. Always describe the xicalcoliuhqui as a stepped band whose steps end in a ROUND SPIRAL HOOK, alternating with chevrons. Ships are 2035 wing-sail carriers (white hull, tall rigid wing sails), never wooden square-sail. No tablets, glass tables, brass scales, Western courtroom or museum kit.
- Maya: window views must be a FLAT dry plain (no ridge, hills, mountains, sea, green trees); towers are broad flat-roofed blocks of 10-25 storeys rising out of courtyard streets (city kit, never 'terraced'), never glass slabs; free-port panels need wing-sail ships and low limestone buildings only.
- Inca: round conical-thatch huts read as an African village (new qollqa are rows of small square stone storehouses with flat bronze roof plates along the contours; only heritage rows keep low conical thatch; never gabled barns); church-tower spires creep into hazy city backgrounds (ban them explicitly); no glass walls or steel mullions; neon strips read as a Western club (use warm cord lines and bronze lamps); silver ingots must stay grey, wooden sailing ships read 1500s.
- Process: build single-frame fix prompts with work/single_from_grid.py (supports a full 'scene' override); never reuse the grid wording "3x3 grid" in a single-frame job. A 4K download cut off by a backgrounded fetch leaves a truncated PNG in renders/full: delete it and fetch again.

## Added during the atlas round (26 Oct 2026): canon animals and kit
- OLD WORLD ANIMALS never arrived in the Mexica, Inca and Maya worlds: no horses, cattle, sheep, pigs, chickens or European dog breeds (a horse-drawn wagon appeared on an Inca bridge). Allowed: llama, alpaca, vicuña, guinea pig, turkey, Muscovy duck, Mexican and Andean dogs, bees. Haudenosaunee: colonies stayed coastal; draft animals are not shown; dogs fine.
- Instruments: Mexica huehuetl, teponaztli, conch, flutes; Inca siku, quena, pututu, drums only (no string or brass); Maya marimba is imported (African origin via Caribbean trade) and conch, drums, flutes; Haudenosaunee water drum, rattles used publicly, fiddle (post-contact) and voices.
- Tablets/laptops/monitors: generic ones never appear; each world has its own device and screen forms (see its digital-life canon section).
- Visitors: regional dress of their own world; no jeans, backpacks, hoodies, logo caps, camera straps, wheeled suitcases (use woven bundles, baskets, cloth-covered carts).
- Distant skylines must be the world's tower kit (state it as colour and form, not only as a ban); a plain 'no glass towers' ban is not enough.
- One cable per gondola line; one contact wire per tram line (except Maya and Inca: wireless); trains need rails visible both ways.

## Mexica transport and aerials (ruling 25 Oct 2026)
- A rail vehicle must stand ON a visible guideway for its full length. State: beam width, rails or skirts, piers, platform edge with jade line, passengers behind it, nothing in front of the nose. For interiors state what the window shows (beam centred ahead, cycleway on a separate strip, lake both sides) and the camera height above the beam. Never use "train at platform" alone; a platform-level train hides its track.
- Maglev is straddle-type: the car wraps a beam; show the beam end at nose and tail. A conventional rail on sleepers in a trench reads as 1900s rail, ban it for the maglev.
- Aerials that read as AI miniatures: golden sunset in every frame, identical stepped pyramids, hero symmetry, everything in focus, spotless, sparse people. Fix with off-axis documentary drone photos, haze, grain, clutter, uneven crowds, mixed weather and hours, broad straight towers per the world's city kit (never 'talud', 'shaft' or 'setbacks'), not stepped pyramids. Write the single frame without grid wording.

## Added after the Maya transport and photo-realism audit (25 Oct 2026)
- Maya rail: a train must stand ON a deck with two steel rails visible along its whole length, no masts, wires or pantographs (wireless ruling 26 Oct: flush contact rail in the parapet). Platform: edge cut back, tactile strip, gap, lattice gate, passengers BEHIND the strip, nobody ahead of the nose. No rails in streets. Say all of this as a scene sentence; "no flying train" alone does not work.
- Maya tower (SUPERSEDED 31 Oct, see 'Maya city kit' below): the old line "slender terraced garden tower ... stacked hammock terraces ... lattice solar crest, colonnaded podium" drew pagodas and wedding cakes. Use canon/maya/city_kit.md section 9. Models clone one form across a horizon; ask for mixed heights and irregular spacing.
- Maya 2035 vessels: never raw dugout or bare-chested paddlers; white composite hull, electric pods, solar awning, canon dress.
- Aerials read as AI because of miniature optics: specify drone height, lens, haze that desaturates with distance, film grain, clutter, uneven crowds, asymmetric framing; ban saturated orange dusk, turquoise pools and tilt-shift. Satellite plates: Sentinel-2 look, desaturated, irregular fractal city, unequal sinkholes.
- Maya palette: sea milky grey-green, pines only in highlands, dry bare pots, cenote water dark and far down.
- One scene per single-frame job, 60-120 words, no grid wording.

## Added after the Inca transport and aerial QA (25 Oct 2026)
- Vehicles must sit ON a visible track: say "centred on its visible pair of rails, rack rail between them, the same rails continuing into the portal". Platforms: "raised platform with a bronze edge strip and a gap, passengers behind the strip, nobody in front of any train nose". Gondolas: "cabin hangs vertically beneath its single cable". Cyclists never share tram rails.
- Aerials look AI when empty of people and made of identical towers: use "documentary drone photograph at 120 m, off-axis, haze, grain, clutter, uneven crowds", one thin tocapu band on a few towers, tower kit as form and colour.
- Inca roofs: flat or very low bronze only; the word "thatch-shaped" and "steep" are banned from prompts. Tocapu bands: 6-8 separate cells, never stripes or tricolour (they read as flags).

## Haudenosaunee transport and aerial ruling (25 Oct 2026)
- Say it as a sentence: "tram stands on its visible pair of steel rails with bogies showing, one contact wire on slim glulam poles overhead, raised platform with a bead-dot edge strip, passengers a metre behind the strip, empty rails ahead of the nose". "Train at platform" alone hides the track.
- Viaduct trains: two rails visible under the train, poles between track and parapet. Marine railway: hull seated in cradle arms, foils folded up, wide-gauge rails to the top.
- Roofs: "dark elm-bark shingle in uneven courses, solar strips on flanks only". Words "glazed", "solar glass", "green metal roof" make blue or coloured sheet roofs.
- No banners: "no banners, flags or pennants on poles; white pine only as a small rigid plaque on a vehicle exterior". Lookout: "one slender square timber lookout, never a lattice mast, only one in frame".
- Aerials: drone 120 m, off-axis, haze, grain, clutter, uneven crowd clusters in mixed dress, vessels of different size and livery, thin bead lines not roof tiles. Satellite plate: Sentinel-2 natural colour, 25 % saturation, ragged fields, no grid, small lake.

- **Haudenosaunee uniform (25 Oct, r120):** the people_block alone makes every figure a charcoal jacket with a purple bead placket and an olive bomber. Always paste canon/haudenosaunee/spec.json variation_block after people_block, name each group's nation, age, trade or season, cap charcoal at 1 in 5, placket and bomber once per frame, and attach the closest variation sheet as reference 1.

## 25 Oct 2026 (wardrobe variation, all worlds; Mexica first)
Everyone-in-one-uniform comes from one palette, one trim dose and one cut family. Fix: keep the core (silhouette, materials, ornament grammar) and set per person a colour, an ornament dose (0-3), a cut drift and wear; add the world's variation_block after people_block. Tie variation to centralisation (Mexica strong core, small drift; youth fastest, clergy/officials slowest). Confederate members and foreign residents wear their OWN dress with their own motifs (not the world's ornament sheet) plus one local piece. SUPERSEDED 1 Nov 2026: the old cap "influence is one detail on 2-10% of local garments" is replaced by the evolution-and-exchange rule (docs/03) and each world's context ladder and influence_block; never a generic global look. When the everyday sheet is reference 1, say "copy ONLY studio style, not the nine people", or the model clones them.

- **Maya uniform (25 Oct, r120):** the people_block says "white ipil" so every crowd is white and turquoise with one K'iche' fifth. Always paste canon/maya/spec.json variation_block after people_block, name each person's kingdom, language, age and trade, cap white-and-turquoise at 1 in 3, and attach the nearest variation sheet as reference 1 (the everyday sheet is itself too white).

## 25 Oct 2026 (Inca, wardrobe variation)
One people_block with one cut per sex makes every crowd a uniform; the 55/35/10 mix only changes how much heritage. Paste the world's variation_block after people_block for any shot with 3 or more people: list garment cuts and head treatments to mix, province markers, band placement (not on everyone), a wider palette, and keep foreigners in their own dress. Tie variation to centralisation: regulated worlds vary by province and office, not by free fashion. Sheets that use the everyday sheet as a reference must say "take only plate style, do not copy garments" or the uniform returns.

## Inca public display and commerce (25 Oct 2026)
- No advertising, brands, prices, leader portraits or flags in Inca renders. Say what appears: "cord rack on a bronze bar, glowing plain panel with a picture, long flat cumbi hanging from a bronze rail with ONE large tocapu cell on a quarter-colour field, flat folk-painted mural of work with a border of separate tocapu cells, shop-front band in two ayllu colours, cloth over market stalls, cord tags on goods". "Banner" and "poster" are banned words (flags, text); use "cloth hanging" and "painted panel".
- Cloth hangings must hang flat from a bronze rail along the top edge; never on a pole, never rippling, never tricolour; ask for ONE large cell, not a stripe band.
- Screens show pictures, motion and knotted-cord numerals; no faces except the Sapa Inca's address. Crowd scenes: criers on a stone block, couriers with a short conch, never a megaphone with a logo.
- Streets get only: ceque studs, a huaca stone with coca and a small cairn, an ancestor-room door with one cell. No sun disc on towers, no god statues, no shrines in streets.
- Reuse the display_block from docs/canon/inca.md. Sound (pututu, siku, quena) is a story beat; you cannot render it, so show the instrument and the listening faces.

## Haudenosaunee public display (25 Oct 2026)
- A world with no messaging looks dead. Paste canon display_block into any street, market, quay, tram-stop or port panel and name ONE carrier per panel (door-board with hung corn braid, elm reading board with bead tokens, plain glowing panel with one photograph, rigid clan plaque, painted gable diamond band, vehicle hatch in colour thread).
- Never "billboard", "advertising", "sign", "poster", "banner", "logo", "storefront" or "brand": the renderer answers with Latin type and Western shopfronts. Say what the object is made of and what hangs on it. A sign is a hung sample, not a board with words.
- Civic warnings: white-on-red cell, wave or door pictogram, amber lamp on a pole, runner with white diamond sash; no portraits of leaders, no slogans.
- Ceremony: show the Address only wide and from outside, crowd standing, a basket of devices, shutters closed; never masks, belts or strings, never religion used to sell.
- Port: foreign screens bright but pictures only, ban words and flags, one bead-dot line in the paving at the threshold; the inland side stays quiet elm.

## 25 Oct 2026 (public display, Mexica first)
Cities without any messaging read as stage sets. Do not add billboards or text: say what carries the message and have it text-free. Paste the world's display_block into street, market, stop and tower-base prompts. Mexica rules: trade shown by awning band colour and mounded goods, price as a tray of real cacao beans, maker's pictogram on pots, wraps and trikes, a freshly painted flat-colour calpolli wall as the civic noticeboard, plain glowing panels with one slow painted image (no faces), no flags or pole banners, no leader portraits, no shrines outside the one precinct. Ad and message targeting is per place and hour, never per person (pohua rule). Same method for other worlds: find the attested sign system (quipu/tocapu, glyphs, wampum, belts), the payer and the voice, and render pictures, colours, goods and sound.

## 25 Oct 2026 (public display and advertising, Maya first; apply to every world)
2035 cities with no commercial or civic messaging read as film sets. Design the world's messaging system from its own values, then make it legible without text: colour codes (Maya water lamps jade, maize, red), repeating cycles (five-day market ring), things (bean dish as price, cord grade on a basket, stamped place seal), pictures (one painted picture per shop, mural walls), cloth (lintel strips, awnings), voices (crier, drum) and plain cream panels carrying a picture or blank. Ban the Western set explicitly in the NEVER line: billboards, neon, video walls, brand logos, banners, leader portraits. Say where it stops (viaducts, tower facades, the sacred zone edge) or the renderer fills every wall. Paste the world's display_block after the variation_block; close-ups of one device (lamp, post, seal) work better than wide shots, and glyph versions of seals and day signs are composited in code.

## Inca round 2 (25 Oct 2026, roofs, platforms, viaducts)
- The renderer defaults to pitched tile roofs, church spires, slab housing and cypress whenever a prompt says "town", "houses" or "hall". Always state the tower kit as form and colour (superseded 31 Oct by the city kit: "broad square block of fitted grey stone, walls vertical to a flat roof garden, rows of deep trapezoid windows"; never "battered", "lid" or "stair core") and add "every roof is flat" in positive terms.
- Housing: say "sky kancha tower, open courts with trees cut into the facade, some upper floors in ochre plaster" (31 Oct, city kit; the old "stepped courts of battered andesite" drew wedding cakes), never "apartment blocks" or "terraced houses".
- Trains: put the platform in the sentence ("raised stone platform with bronze edge strip; rails visible under the whole train; nobody on the track bed"). Trams: "terracotta-red paved tram lane with grooved rails and low andesite kerb, no overhead wire".
- Viaducts: "flat lintel beams on corbelled andesite piers, parapet and walkway; no round arch".
- Ban flags in positive form: "bare bronze mast tip". No fire in plazas.

## Maya round 2 (25 Oct 2026, far skyline and horizon)
- Describe the BACKGROUND with the same tower kit as the foreground: "every tower, near or far, is a slender terraced garden tower, cream stucco with turquoise and achiote bands, lattice solar crest, fading in haze". Otherwise the model adds a generic glass skyline.
- Say "dead-flat straight horizon, no hills" and "sun-bleached straw, olive and grey, no lush green, no ivy" in every frame; haze plus height otherwise becomes mountains and vertical forests.
- Pyramids appear from stepped setbacks and lattice crests: ask for "straight shafts" and state the single sacred platform only in frames that are about it. Do not use "temple" for anything else.
- Water: "cenote water dark, far below a pale ring"; "sea milky pale green-grey, opaque". Rail: "both rails visible along the full train, no masts or wires, plain white tanker with no marks".

## Mexica round 2 (25 Oct 2026, skylines, rails, night)
- State the tower kit as form and colour for EVERY visible tower, including the distant haze ("broad square block, walls straight to the ground, flush darker stone base, flat roof garden"; Mexica: never "talud", "setback" or "shaft", see the 31 Oct city-kit lesson). Without it the model fills the far view with grey glass, balcony slabs or stepped red pyramids; stepped red forms on water read as a second sacred zone, so name them "straight shafts" and never use "pyramid", "temple" or "stepped" for towers.
- Say "no cranes, no chimneys, no lattice masts" in positive terms ("clean flat roof gardens").
- Trains: "wheels on twin steel rails flush in the slab directly beneath the car; the platform floor is plain polished stone with one jade line; nobody on the track". Night: add "wet stone, lit louvres on red shaft towers across the water".
- Window views: "the beam runs centred below the window, guide rail in the middle".

## Haudenosaunee round 2 (25 Oct 2026, lookouts, roofs, beads, emblems)
- The renderer turns "lookout", "tower" or "mast" into X-braced steel lattice (SUPERSEDED 31 Oct by the Haudenosaunee city kit: even "slender square solid-clad lookout with a small cab" drew open fire towers; use canon/haudenosaunee/city_kit.md section 7 and name the tower only where the kit places it). Never mention lattice, mast, pole banner or beacon even to ban them if avoidable.
- "Pavilion", "hut", "village" and "autumn/winter" pull pitched, hipped or barn roofs and red/green/blue-grey paint. Repeat in each scene: "every roof, even small ones, is a rounded barrel vault of dark matte elm-bark shingle; gable ends plain timber". Describe season only through leaves, snow and light.
- State scale positively: "three to five storeys, eaves far above the walkers' heads", otherwise blocks collapse to sheds.
- Bead ornament: "thin bead line at the gable edge only". "Purple and white beadwork" alone becomes huge friezes and fairy-light arches.
- Trams: put platform, rails and wire in the sentence ("two bright rails with bogies, empty rail ahead, passengers behind a bead-dot edge, one wire per track, pantograph touching it"). Emblem: "small rigid white pine plaque, no other emblem" (the model adds turtles and stars). No poles with boards: "no banners".
- Satellite plates must be written as orbital imagery with no people; otherwise the model gives a portrait.
- Never paste panels into a grid at a different cell size; re-paste with equal cells via scripts/assemble.py.

## 25 Oct 2026, digital life (all worlds; Haudenosaunee first)
- Worlds looked pre-digital because we banned tablets, laptops, monitors and phones in pouches and said "screens are plain glowing panels". Replace with: paste device_block / screen_block, and state density ("a dozen commuters, half looking at slabs").
- Render screens as photographs, calm video stills, pictograms and bead-icon rows; never request words or digits on them (composited later). Ask for "bright matte warm-white screen legible in daylight", not "plain glow".
- Avoid "laptop", "monitor", "app", "feed" words (model draws logos and icon grids); say "folding glass panel on an elm stand", "slim glass slate", "dark glass strip".
- Haudenosaunee: DEVICE and SCREEN blocks in docs/canon/haudenosaunee.md; jobs work/r133/haud_digital_jobs.json (hau_digital_public, hau_digital_devices).
- FORM (Laurent, 25 Oct): do not default to slab phones or rectangular monitors; say "smooth oval palm-stone with domed glass face and elm-burl back in a beaded pouch", "scroll-panel rolled in a black-ash tube", "arch-topped panel set into the elm wall". Positive wording only; the model snaps to iPhone rectangles otherwise, so check renders.

## Digital life (all worlds, 25 Oct 2026; Maya ruling first)
- The old line "screens, signs, pages are plain glowing panels" and the bans on tablets/laptops/monitors made 2035 look pre-digital. Replace with: show devices and screens at near-2035 density (about half the crowd holding or wearing one), in NATIVE form (Maya: three-leaf e-paper screenfold in a pouch, woven wristband with stone bead, jade ear-spool, pop-mat cloth screen, hinged wall leaf, obsidian mirror, cotton cinema sheet). Paste device_block / screen_block from the canon.
- Screen faces: "only pictures, colour fields and maps, never letters, numbers, glyphs or interface chrome"; numerals and day signs composited in code. Name the form positively; "phone" or "screen" alone yields slab phones and desk monitors, so ban "slab phones, laptops, desk monitors, glasses" in NEVER and say "folding screenfold" / "cloth screen".
- Outdoors in sun only matte reflective leaves; emissive moving screens only indoors, in shade or at dusk. Public video pauses in heat hours; Wayeb' folds all devices shut.

## Mexica digital life (25 Oct 2026)
- Do not ask for "phone", "tablet", "TV" or "monitor": the model draws slabs and Western UI. Use palm mirror (round glass disc in a cream rim on a cord), screenfold (3-4 hinged leaves in a carved cover), cloth screen on a bronze rail, talud panel (trapezoid flush in the wall). Paste device_block / screen_block from docs/canon/mexica.md.
- Show density in words ("six of ten commuters hold a palm mirror at chest height") and show content as video stills, photographs and colour pictograms; no letters or digits. Keep faces off public panels; faces only in a private video call.
- Jobs: work/r133/mexica_digital_jobs.json (mex_digital_public, mex_digital_devices).

## Digital life (25 Oct 2026, Inca first; apply to every world)
- Worlds with no screens read pre-digital. The blanket "no tablets/screens" ban was our own over-correction for text. Replace it with: devices and screens are common, bright, glowing, light on faces, in near-universal use; they show pictures, video, cords/tokens and large ornament cells, never text or digits (numerals composited later).
- Do NOT copy phone slabs and rectangular monitors. Derive each form from the world's craft, openings and hand-objects (Inca: fold-cloth, trapezoid niche pane, woven-light cumbi wall, round mirror-screen, cord bracelet, earspool bud, llauto band). Name the BANNED generic forms in the NEVER line ("phone slabs, flat TVs, rectangular monitors, keyboards, laptops"), or the renderer reverts.
- Describe the glow and the habit (head bowed over a palm device, thumb, screen light on faces, wet-paving reflections at night, teens sharing one) to get the lived-in 2035 feel; one panel per context (station, plaza, market, class, ward, cab, cinema, night street, home).
- Paste the world's device_block / screen_block (docs/canon/inca.md, 'Digital life, 25 Oct 2026'). Keep faces off public screens; private calls may show a small relative's face.

- 26 Oct 2026 (Mexica): scene grids rendered with ONE people_block read as a uniform even after variation sheets existed. Specify each foreground person individually in scene prompts, attach a variation sheet (not the everyday sheet) as reference 1, and state the crowd mix and "no two neighbours alike".

## Haudenosaunee geopolitics (25 Oct 2026)
- Diplomacy and defence are shown as civil and plain: no flags, seals, rank insignia, parades, weapons or fortress shapes. Paste geo_block (docs/canon/haudenosaunee.md, 'Geopolitics, 25 Oct 2026') for leaders, state visits and embassy panels.
- Foreign delegations wear their OWN plain dress from this world's canon (Quebec arrow sash, New England boiled wool, Chinese silk-lined quilting, Anishinaabe bandolier bag, Wendat small beaded edge); say "no hats or caps on anyone" because the renderer adds toques and caps to foreigners.
- Treaties are read from a rigid wall plaque of bead-diamond cells, never a real belt; devices lie face-down in a basket at the council door (AI not in the room). Ship beside ferry: "a hand's breadth apart, not touching, no flags".
- Show officials by office, never named; all leader names are INVENTED placeholders for consultant check. Military = rail depots, pump drills, unarmed guards, sensor drones; no nuclear (deterrent = the closed door).
- Jobs: work/r138/haud_geo_jobs.json, captions work/r138/haud_geo_caption.json (not rendered).

## Inca geopolitics and state visits (26 Oct 2026)
- Paste geo_block (docs/canon/inca.md, Geopolitics section 10) in delegation, embassy and leaders panels. No flags, banners, coats of arms or anthems: identify an embassy by a long woven hanging on a bronze rail, a delegation by a wine-red guest cord on the wrist.
- Visiting delegations wear dress from THIS world's canon only (Mapuche, Ashaninka, Chinese, Filipino, Mexican, Brazilian, Polynesian); never another universe's people.
- Military panels: bareheaded, charcoal wrap jackets, red shoulder cord, no caps, medals or visible weapons; honour guard in checkerboard uncu with bronze maces.
- Devices stay at the door in a bronze niche rack; no AI, camera or screen in an audience or treaty hall (knot-giver rule). Jobs: work/r138/inca_geo_jobs.json (not rendered).

## Maya geopolitics (26 Oct 2026)
- Power is a mat and a headband, never a face: no leader portraits, flags, anthems, motorcades or cars in any diplomacy or military panel. Show the office (raised mat, white headband, jade pectoral, stone-grey linen with a jade cord seal) and stage visits as mats of equal height in rows under a cloth awning.
- Foreign delegations carry their own dress ONLY on foreigners (Mexican guayabera and striped rebozo, Columbian pale suits, Caribbean madras head tie, Brazilian bright cotton, Chinese mandarin-collar jacket); name "no rebozo on any Maya" and "no caps" in the NEVER line; vary the partner nation, do not default to Chinese envoys.
- Military without weapons: write "unarmed", "no weapons" and show vests, staffs, cutters, a relief map and folded leaves; weapon words in a positive line make the renderer draw rifles. Put weapons only in the NEVER line.
- Never make the AI a character in a negotiation panel; show human scribes on a screenfold, day-keepers with devices folded shut.
- Scene grids: reference 1 is a variation-sheet render (people for leaders, tourists for visits), not the all-white everyday sheet. Paste geo_block from docs/canon/maya.md. Jobs: work/r138/maya_geo_jobs.json.

## 26 Oct 2026, Mexica geopolitics grids (state, leaders, visits, defence)
- State pictures need a nation-marker rule, not flags: a nation shows itself by its dress, gateway or gift; the state emblem is a round turquoise mosaic disc with the cactus-on-rock glyph; guards hold staffs with feather-mosaic discs. Say "no weapon shown or aimed", not "unarmed soldiers" alone (the model adds rifles).
- Foreign delegations: paste each guest's dress from THEIR world's canon in the sentence (Andean tunic-coat with tocapu yoke and red yacolla, no poncho; Longhouse frock coat with bead bands and gustoweh with one feather up one down; Maya white ipil/mantle; Chinese stand-collar silk; Atlantic dark tailored coat plus one local piece), and put "never Mexica dress on foreign guests" in the NEVER line.
- AI kept out of the room: draw it as a lacquered basket of palm mirrors by the door; never a robot, avatar or face. Drones are "small round-bodied", hovering in shade.
- Press and protest: reporters hold palm mirrors, tlacuilos sketch, a low stone lectern; no placards, no mic logos, no banners; security is topileh with short black staffs and white canal boats with jade lamps.
- Keep scratchpad files uniquely named per world: a shared scratch name (geo_section.md) was overwritten by another world's agent mid-run.
- geo_block lives in docs/canon/mexica.md ("Geopolitics, 25 Oct 2026"); grids `work/r138/mexica_geo_jobs.json` (prompts 2.7k and 3.1k chars).

## Haudenosaunee fix-register lessons (26 Oct 2026)
- Reviewers audited only some grids for roof colour; defence, leisure, health, rural and display_2 still had green/oxblood barrel roofs. Every Haud prompt now adds: "dark elm-bark shingle roofs and plain weathered timber gables, no painted green, red or blue roofs or walls".
- Tools to ban in prompt text: "clerestory heritage tram", "cobra-head lamp post", "clock tower", "brick", "Victorian lamp", "tablet", "pole banner", "yellow tactile strip". Say instead: "low-floor green tram", "low timber lantern post", "oval beaded slate", "purple-and-white bead-dot platform edge".
- Name each person group's colour; never "people in charcoal". Reference sheets (var_*) overuse the diagonal placket: put "no diagonal placket on more than one person" in scene prompts.

## 26 Oct 2026 (Mexica fix register)
- Models drift to Greek-key hems, braids on children, kimono robes, laptops/tablets, tall sailing ships, noren curtains and needle towers whenever a scene is loose. Name the replacement in the prompt (hook-ended stepped band, two raised twists, straight-sleeved wrap coat with side cord, screenfold/palm mirror, wing-sail catamaran, round plaque over split curtain). Per-panel jobs are in reviews/fixjobs_mexica.json.

## 11 Nov 2026 (Mexica keeper): braids belong to member peoples, never to Mexica dress
- The no-braids rule is for Mexica dress only. A braided figure must be named as Otomi, Mazahua, Mixtec, Zapotec or Totonac and dressed in that people's own clothes, or the model braids everyone (children first). At most one per street crowd of ten, two in a market or port; never on Mexica wardrobe or variation sheets. Paste: "Among them one Otomi woman in a cream quechquemitl over an indigo wrap skirt, two braids plaited with red and turquoise cotton yarn hanging down her back, the only figure with braids; every Mexica figure keeps hair pinned up in a high bun, two raised twists, topknot or crop." Swap the people and dress from docs/canon/mexica.md (Region, confederate members); Purepecha, Huastec and Tlaxcalteca hair stays wound or up, never hanging.

- Haud r144: vary light, season and building type per frame; never default to golden hour or the purple bead band alone; candid in-situ people rather than grey-backdrop catalogue; white pine (not turtle) on vehicles; bead-dot platform strips; oval palm-stones.

## Haudenosaunee wave 7 register (31 Oct 2026)
- Hem, cuff and placket bands on period plates: "beadwork band" alone renders rows of letter-like squiggles, and inpaint retouch only smears them. Name the geometry ("one repeating row of white bead diamonds and dots", "stepped blocks") plus "plain geometry with no letter-like marks", and re-render the panel.
- Gustoweh: say every part ("fitted cloth cap on a splint frame, beaded headband, polished silver band circling the cap, soft white down crown, N eagle feathers by nation") and "not a war bonnet, not a headband alone", or the model gives a beaded headband with a feather.
- Lacrosse panels: "young men and boys only" plus "no woman or girl holds a stick"; women and girls appear as spectators with empty hands.

## Inca energy and mining (keeper ruling 31 Oct 2026, register r146)
- Say where the works stand and what stays whole: "on the flat plain only; no turbine/work on any ridge or slope; the snow peak untouched; summit and upper slope unworked". Pylons appear by default around power scenes: write "the power leaves under a line of flat stone trench covers, no pylons" (canon: transmission buried).
- Mines: "ONE low trapezoid adit, the cone whole above"; ban "statue, cross or idol at the portal" (the model brings the Potosi Tio and chapels). Copper: "electrowinning halls, no chimney, stack or smoke". Consent: "ties ONE knot in a long ochre cord; three plain brown cords hang with no knots".

## Maya wave 7 register (31 Oct 2026)
- Underground water places: say "DRY chamber above the water" and "pipes drop through a floor grate to dark water far below", or the model floods the gallery or adds a tunnel. Underwater frames: skip the core block (its horizon and tower lines pull a surface view) and name the halocline as "a shimmering layer like heat haze or oil in water that bends the lamp beams".
- "Reservoir" in a karst world renders as a dam lake: write "shallow lime-plaster lined aguada basin, cracked clay floor, one small dark pool; no dam, no lake".
- Mesh garments: "mesh cape" renders as crochet fishnet with a hood. Write "flat woven leno-gauze mesh, tiny square openings in a perfectly regular grid like fine mosquito netting; no hood; no crochet, knitted loops or round holes".
- Ballgame balls render as grey stone or leather medicine balls: write "solid natural rubber, very dark brown-black with a faint waxy sheen, seamless, no panels or stitching", and give the hip yoke, or the look is just a man holding a ball.


## Wave 7 (31 Oct 2026, Mexica keeper): member towns, the Canton quarter, lake ecology
- The core block's tower line pulls Valley red tezontle shafts into member towns. For Tlaxcallan, Purepecha, Oaxaca, Huasteca, Gulf and Xoconochco panels set `core: false`, state the town's own stone, height and colour, and add "the ornament sheet does not apply to them: they wear their own patterns"; reference 1 = var_mex_var_region.
- A Chinese quarter collapses into a generic Chinatown (lanterns, characters, moon gates, pagoda roofs, dragons). Mark it only with red-lacquered lintel gateways, lattice screens, kumquats and dress, and name every Chinatown item in the bans.
- Wild axolotls: write "dark olive-brown and speckled, never pink" or the model draws the pink pet form.
- Water levels and gauges: show the range as a salt-stain band and bronze rings, never a numbered staff (no-text rule).

## Mexica city kit (31 Oct 2026, Mexica keeper)
- Architectural loan-words are drawn literally: "talud base" + "tablero bands" + "Mexica" renders the Teotihuacan pyramid profile under every tower; "setbacks"/"terraces" render wedding cakes and hill towns; "shaft" renders chimney-thin towers that the model then props on a broad stepped podium. Describe the form, not the term: "broad square block about a third as wide as it is tall, walls straight to the ground, its lowest two floors darker stone flush with the rest, one recessed sky-garden floor, flat roof garden".
- Never paste a sacred-zone reminder as boilerplate ("one sacred white pyramid zone only" added 11 white pyramids). Name the Templo Mayor only in frames that contain it; give its position (V1/V2/V3 in canon/mexica/city_kit.md).
- Keep a skyline consistent by fixing the order of landmarks per viewpoint and a district height band (Island 3-5 storeys, no towers), not by adjectives. Bans go once in the TAIL; a positive tower sentence goes in the scene.



## Inca world gazetteer (31 Oct 2026, Inca keeper)
- Foreign places in Inca prompts and captions come from canon/inca/world_states.json: never "Chile", "Argentina", "Peru", "Bolivia", "Colombia", "Paraguay", "United States" or "Canada"; write Southern Nations, Plata Republic, Guarani Republic, New Granada, Alleghania, Rupert's Land. Visitors' dress still follows the geo_block.
- Qosqo prompts never use colonial district names (San Blas, Santa Ana, Belén, San Sebastián, San Jerónimo, Santiago, Oropesa): the model brings churches and plazas de armas with them. Use Toqokachi, Karmenqa, Kayaukachi, Kachipampa, Larapa, Chakillchaka, Tipón.

## Mexica world gazetteer (31 Oct 2026, Mexica keeper)
- Foreign and allied places in Mexica prompts and captions come from canon/mexica/world_states.json: never "United States", "Canada", "Mexico", "Guatemala", "Honduras", "Brazil", "Philippines", "India" or "Indonesia"; write the Atlantic Republic, British North, the Allied Nations (or the nation: Comancheria, the Dine-Pueblo), the Maya League, Cuzcatlan, Brasil, the Sultanate of Maynila, Bengal, Mataram. City names are the attested Indigenous ones (Yaanga, Bulbancha, Shikaakwa, Tkaronto, Bacata, Eko); a Spanish saint's name brings a church and a plaza mayor with it.
- Central America south of the Maya League is not the Federation: no tezontle towers, no Mexica liveries or eagle-order staffs there; each state builds in its own materials.
- Tenochtitlan district and station names come from canon/mexica/city_plan.json (altepetl and barrio names of the Basin); never the Spanish names of our city (Zocalo, Reforma, Polanco, Santa Fe, Insurgentes, "Mexico City").

## Inca city kit (31 Oct 2026, Inca keeper)
- "Battered" is drawn literally: a 5-degree wall lean on a 60 m tower is a taper, so every Qosqo tower became an obelisk, a truncated pyramid or a keep. "Stacked kancha", "terrace gardens on the setbacks", "stepped courts" and "shafts" add the wedding-cake tiers. Describe the form: "broad square block of fitted grey stone about half as wide as it is tall, walls vertical from the street to a flat roof garden, rows of deep trapezoid windows on every floor, an open court with trees cut into one face every few floors" (canon/inca/city_kit.md section 7).
- Stone towers with no windows named become fortresses: always say "rows of windows on every floor"; keep "huge boulders" and "zigzag" for Saqsaywaman and the Defence House only.
- An unstated hillside behind a Qosqo scene is painted as today's Cusco brick sprawl, and "no brick sprawl" does not stop it. Always state the slope: "the lower slopes carry long low stone rows along the contours between green farm terraces; the upper slopes and ridges are bare tawny grass".
- "Very low bronze roof/lid" renders a hipped cap; "thatched heritage halls" puts thatch in 2035. Write "flat roof" or "flat bronze roof plate"; thatch only in pre-1900 panels and on heritage qollqa rows. "Stepped ushnu" renders a pyramid with a door: write "a knee-high square stone dais of two low steps with a basin".
- Gondola supports written as "stone towers" or bare "pylons" become extra towers, needles or lattice masts: write "slim square stone-clad pylons".

## Haudenosaunee world gazetteer (31 Oct 2026, Haudenosaunee keeper)
- Foreign places in Haudenosaunee prompts and captions come from canon/haudenosaunee/world_states.json: never "United States", "Canada", "Ontario", "New York State", "Pennsylvania", "Toronto", "Albany", "Buffalo", "Niagara Falls" or "China"; write New England, Québec, the Neutral Confederacy, Tkaronto, Onguiaahra, the Southern Sea Republic. There is no Albany (Fort Orange was given up in 1661).
- Onondaga captions use only the plan's names (canon/haudenosaunee/city_plan.json): the ten districts, Lake End, the 14 corridor stations; never Syracuse, Solvay, Liverpool, DeWitt or Camillus (the model brings their skylines and salt-works ruins with them).

## Maya city kit (31 Oct 2026, Maya keeper)
- "Terraced", "stacked hammock terraces", "terrace depths" and "setbacks" render planted ledges stacked into pagodas or stepped back into wedding cakes; "slender, straight-shafted" renders needle clusters and smokestacks; "lattice crest" renders lanterns and spires on every roof. Describe the form: "broad flat-roofed block about twice as tall as it is wide, walls straight from street to roof, a dark recessed hammock floor cut into the block, a low pierced roof screen with solar panels".
- "Garden tower" + "dry forest" with nothing about the streets puts every tower alone in forest. Always add where it stands: "in clusters rising out of 3-6 storey courtyard streets; grey forest only in bands and cenote parks between".
- Naming the banned shape in every prompt ("never pyramid-shaped, tiered or spiky", TAIL "pyramid-shaped or wide wedding-cake towers") kept those shapes in all 467 r14x prompts. Keep the core and scenes positive; the TAIL bans descriptors ("tapering or ledged towers", "lone towers in forest"), not icon nouns.
- Districts have height bands: T'Hó, K'iwik and Cholul carry no towers; any frame there says "low flat roofs ... no tower near". Skyline frames use the kit's fixed viewpoints and light: dusk and night skylines look EAST (sun behind the camera), so no sun disc can enter.
- Prompt budget: head + Maya core + TAIL take about 1,440 characters, so a Maya scene must stay under about 960 characters to keep the prompt under 2,400.

## Haudenosaunee city kit (31 Oct 2026, Haudenosaunee keeper)
- Naming an object in the shared TAIL puts it in every frame: "more than one lookout tower" and "lattice masts" in all 262 r141-r145 prompts, plus "one distant timber lookout" in scenes, gave an open X-braced fire tower in most outdoor cells. Keep the TAIL to descriptors ("X-braced or open-frame structures", "buildings over five storeys") and name the one tower only where canon/haudenosaunee/city_kit.md places it, with its form: "one tall closed square timber tower clad in grey shingle from the ground to the top, a glazed room under a small rounded roof at its head". "Cab", "legs", "slender" and "lookout" are drawn literally.
- "Barrel-vault block/rows" and "longhouse" with no walls or storeys render one-storey Quonset huts and domes (a 1600s village or a camp), and "rounded barrel roofs" alone renders barns. State the proportion: "4-storey blocks with straight timber walls over a grey stone ground floor, rows of windows and deck galleries, each capped by a low rounded barrel roof of dark elm-bark shingle, every ridge at one height". The walls are always taller than the roof.
- Bead ornament on buildings is "one thin purple-and-white bead line"; "wampum band", "Two Row band", "Hiawatha-belt band" and "beadwork" become facade-wide friezes.
- Hearths: "a low square stone hearth set in the floor on the room's centre line, a small flame under a slim steel hood whose flue rises straight to the ridge skylight"; "hearth" alone or "sealed flame behind a low glass guard" renders a Western or gas wall fireplace. Carriages: "open modern carriage, pale elm-veneer walls, grey felt seats, flat lit ceiling strip, aluminium grab poles"; "elm panelling" and "reading lamps" render Pullman cars.
- Backgrounds, shores and light must be stated, not negated: "the lake one unbroken sheet of open water to a near far shore lined with low rows", "low wooded hills", "blue dusk under low cloud" (dusk and night skylines look east or north). "No towers", "no islands", "no golden-hour grade" kept those things in.
- Prompt budget: head + Haud core (650) + TAIL leave about 860 characters for a 2035 scene and about 1,500 for a period or core-free scene under the 2,400 cap.



## 1 Nov 2026 (evolution and exchange, all worlds)
Purity came from the pipeline: a purity test, a 2-10 % influence cap, the ornament sheet on every render with no exemption, and influence boxed into one "foreigner" cell. Fixes: paste the world's influence_block (canon/<f>/influence_block.txt) after the variation_block in street, market, home, youth, food, port and work prompts; cast foreground people with mix tags (L local, H local core with 1-3 borrowed pieces, F foreign resident or guest in own dress, N plain basics in a partner form); street frames carry at least two frankly foreign and two hybrid objects, and at least 30 % of people and objects at ornament dose 0. Name the partner form ("Canton-made padded nylon jacket with frog toggles", "Quebec arrow sash"), never "modern" or "Western" (the renderer's default is our world's US/European look). Hybrid cells show both halves (a wok AND a comal). Each world's Chinese layer differs (Mexica: visible tea houses and porcelain; Inca: inside the machines, tea glasses; Maya: an old Cantonese quarter in Chuburna; Haud: the ginseng buyers' compound). "Mexico" in the Inca and Maya universes is New Spain's Spanish-speaking successor, not the Mexica.

## Maya justice, arts and sport venues (1 Nov 2026, Maya keeper)
- "Ballcourt" or "court" alone draws an antique alley with a few rows of stone benches: write the size and the building ("an 80,000-seat stadium", "a 12,000-seat district court under a flat shade roof"), steep rectangular stands that fill the frame edge to edge, the flat cantilevered roof with its woven-mat underside, LED floodlights in the roof edge. "Court" without a seat count is only the rain-match court in the sacred zone. Never "tiers" (banned word): say lower and upper stands. Paste the sport_block (docs/canon/maya.md).
- Pitz rings hang vertically, one in the middle of each sloped side wall, about 6 m up; never on the floor or the end wall. Players strike with the hip; name "no kicking".
- Matches are at night after the heat hours: cool blue-black sky, never orange; grass (football only) is straw-coloured in 2035.
- Law courts: judges on a raised stone bench, parties and advocates on mats; never robes, wigs, gavels, docks, scales or blindfolded statues; no cells or bars in the closed court.
- Arts: screenfold pages and murals show colour washes or wordless scenes, never writing; real historical people are never rendered as faces (the figures plate is code-drawn).

## 1 Nov 2026 (Haudenosaunee sport venues)
"Timber rink", "timber stands", "greenway field" and "arena" with no size drew gymnasiums and bark-roofed bleachers (atlas_leisure 1, context 6, atlas_tourists 9, arch_t2 2). State the capacity in seats, the span ("paired glulam arches spanning the whole hall"), the sunk floor ("floor sunk well below the street so the roof stays at the height of the rows"), steep continuous stands and a full crowd; for field bowls "a vast sunken bowl ... rim about four storeys above a planted grass bank, every seat under one continuous canopy on curved glulam ribs, the field open to the sky". Never "stadium", "dome", "floodlight" or "scoreboard": they import our-world steel bowls, masts and video cubes; the score is "a row of light-beads". Wording: canon/haudenosaunee/city_kit.md section 7 (H5).

## Mexica sport venues and courts (1 Nov 2026, Mexica keeper)
- "Ulama court", "stone rings", "sloping walls" and "stands" alone render an antique stone ballcourt with earth or stepped stands and pyramid hills (atlas_leisure p1-p2, context p7, digital_1 p4/p6). Lead with scale and structure: "a vast modern stadium for 84,000 people", "three steep levels of concrete stands", "a ring roof of steel cables and cream woven membrane carried on tall square red-stone piers", "a long low curved screen band along the roof edge", "floodlight lines"; then the court ("a long narrow white I-shaped court with sloping plaster walls and an upright carved stone ring"). Paste the venue_block from docs/canon/mexica.md.
- State what is modern instead of negating antiquity: "Everything modern: concrete, steel, cable, membrane" works; "no ruins, no arches, no dome" puts them in the frame. Never "tiered" or "stepped stands" (city-kit banned words).
- Courts and closed houses: name the room positively (low carved table, high-backed icpalli, accused at the judges' height, planted courtyard with workshops); say "no gavel" once in the scene (the TAIL bans brass scales, not gavels); keep "bronze balance" only for the market and merchants' courts.

## Inca venues, courts and the arts (1 Nov 2026, Inca keeper, register r148)
- "Stadium" alone draws antique stone tiers, keeps and ruins under snow peaks. Name the class and the structure: "a 2035 stadium at full modern scale: tens of thousands of people in steep steel stands with seats in navy, green, red and ochre sectors, a spoked-wheel cable roof (a bronze-clad compression ring, radial steel cables, a woven cream membrane), floodlights in the inner ring pointing down", and end with "No dome, stone tiers or ruins".
- Plaza festivals (Inti Raymi, ushnu, dances) drift into stone amphitheatres: write "a dense standing crowd on the flat paved plaza and on the flat roofs of the two-storey halls" and "no stands, tiers or stepped platforms".
- Concert halls and theatres: "raked timber seating with wool cushions" in a rock-cut or kallanka hall; never "stone tiers". Name the instruments and add "no trumpets, brass, violins or guitars" (the r145 concert hall drew brass).
- Courts: "three judges in grey robes on low stone stools behind a long low stone table, a clerk tying a case cord on a bronze rail"; ban raised bench, gavel, wig, book, flag or emblem. Work houses: a kancha court with one plain wall and gate; no bars or cells.
- Venue panels carry influence:false and write the fan mix by partner form in the scene (surdo section, Canton rain shells, guest-cord visitors) to stay under 3,000 characters.

## Inca caption-check re-renders (10 Nov 2026, Inca keeper, register r149)
- "Glowing main cord with fibre-optic pendants in category colours" renders a casino or Christmas lights. Write "pendants sheathed in muted natural-dyed wool, a faint point of light at the knots", and light the hall by daylight slots.
- "Pututu" alone draws a flute or horn. Write "a large pale conch seashell held in both hands, blown at its pointed tip, the flared lip turned outward".
- A train behind a rite or heritage figures drifts to a varnished wooden carriage. Write "a smooth modern composite body, flush tinted glazing, sliding doors level with the platform".
- "Carved andesite chamber" reads as fitted masonry with beams and plaster. Write "rough tool-marked walls of living rock, a low irregular rock ceiling, no masonry joints, beams or plaster".
- Aerials of Qosqo drift into gorges: say "on the broad flat valley floor, the valley floor dead flat in every direction, its ridges low and far away" (positive wording, not "no gorge").
- A city's scale panel must be a scale view: a lane close-up made 7.2 M Rimaq read as a harbour town. Lead with extent ("runs along the cliffs to the horizon") and the port's size.
- When a re-render restores a subject that a caption fix had written out, give the job a `new_caption` and revert the panel text at install.

## Mexica tower lifts and ramp cars (11 Nov 2026, Mexica keeper)
- "Vertical bus" or "bus on a spiral ramp" draws a city bus on a car-park ramp (vehicles p4), and a full-size bus cannot turn inside a 25-40 m tower. Never put a bus inside a tower; the stop at the base is a water-bus pier, tram stop or trike bay under the base portico.
- Ramp car: "a small narrow open battery car, two seats wide, cream with a turquoise band, bronze rails, lamps only at the front, two quilted benches and a short rear deck, at walking pace on the inner lane of a gentle spiral ramp, one floor per full turn, residents walking on the outer lane behind a low planted kerb, a doorway off each turn, in a round planted atrium".
- Lift lobby: "a wide lift lobby with plain bronze doors, a quilted bench, a jade floor line to the ramp foot". Floor indicators, arrows and numbers are text: write "plain glowing panels above the doors" or nothing.

## Maya Yucatec spelling in prompts (12 Nov 2026, Maya keeper)
- In-world Yucatec terms now use modern spelling (j-men, jalach wíinik, Jolkan, sakbej, ja', píib; list: reviews/maya_orthography_r1.md). The renderer knows neither form, so a prompt never relies on the term: describe the person or thing in plain English ("a Yucatec healer and day-keeper in white", "the white elevated metro viaduct", "an earth oven of hot stones in a pit"). Old prompts and queued scenes keep their spelling as sent; only new_caption fields follow the new forms.

## Mexica city-kit reference panels (14 Nov 2026, Mexica keeper, r151)
- The ornament sheet attached as a reference paints hook, step-fret, zigzag and eye friezes across facades, dikes and precinct walls (city_kit p2, p4, p6, p7, p8). In every architecture scene say where ornament stops: "the walls are otherwise plain, without painted pattern"; name the bands as "one thin plain white (cream) band".
- Counting failed twice in words (30 rows drew 12; 7 drew 5; six towers drew four). For T1 towers attach the code-drawn tower elevation as the LAST reference ("The LAST reference image is a drawn elevation of the standard tower: copy ... render it as a real building, never as a drawing") and frame so a wrong count cannot hide: the whole tower top to bottom, or a cluster that runs out of both frame edges instead of a number.
- Distant towers come out as windowless monoliths or slabs with one slit: write "every tower wall, near or far, shows its regular grid of small square windows"; give the merchant towers a colour ("dark red-brown, never grey or black") or they turn into grey slabs.
- "The low Island" in a V2 view drew an islet in the lake: write "on land inside the city, a lower district of small roofs". An Island close-up drew one-storey village blocks and no 2035 life: name water-buses, a tram, solar roofs and small crowds, and put the dike 3 km beyond the precinct.
- "Window" alone near a sky garden drew glazing, curtains and window boxes: "a deep square opening filled flush with bronze louvres: no glass in view, no curtains, no window boxes, no railings".
- Retry (r151 b): the elevation reference plus "face-on" pasted a flat drawing into the photo (p1; "from the opposite quay" did the same to p4). Use it for "proportion and counts only, never its flat front view", camera three-quarter from a neighbouring roof with two faces; "every wall has windows" leaked onto maglev piers and a cable column: write "solid square red stone piers (column), no openings".
- Aerial and skyline views still put friezes on low-block parapets and drew the fabric between towers as 2-3 storey sprawl: write "plain walls and plain parapets without painted pattern" for the fabric too, and "six- to ten-storey blocks wall to wall, trees only inside the courts, no open ground".
- Journey rule (14 Nov 2026, director): every vehicle must have somewhere to come from and somewhere to go. Write its path: a cable "over a sheave on a plain solid column and on to another tower's sky-garden station", a maglev beam "from the frame corner into the city, visible ahead and behind the train", viaducts "running out of the frame at both ends", a water-bus "coming in from the frame edge, bow wave ahead, wake behind". Boats only on water; bridges over navigable canals high enough for a water-bus (r151 b: kit_3 cable dead-ended on a clamp, kit_7 bridges at water level and a boat on a bridge, kit_8 beam ending in air).
- Frame out a mechanism the model keeps drawing wrong (14 Nov 2026, r151 d): after two failed renders, keep the moving part and drop the hard joint from the frame. Cable car: cabin docked in the sky-garden station, bullwheel inside, two strands leaving the face 6 m apart and out of the frame, no column. Canal views: "no bridge crosses any canal in the frame" rather than describing bridge clearance (kit_7, kit_9 drew decks at water level despite the 3.5 m rule).
- Mechanics rule (14 Nov 2026, director): every cable, rail and beam is a machine. Move the vehicle along it in your head: it passes through nothing, arrives where it is going, never kinks, and has both ends (out of the frame or into a station big enough for it). Cable cars: outbound and return strands ride sheaves at the two ends of a cross-arm on the column head, either side of the shaft, and enter the next station's opening at its height and bearing; a beam is one straight member of constant depth. If a line will not come out right and is not the subject, leave it out.
- Code-drawn mechanism references (15 Nov 2026, r151 f): when words fail three times on a count or a mechanism, draw it flat in code (work/r151_mexica_g/refs/draw_refs.py: plain colours, no text) and append it as the LAST reference with "render real things, never a flat front view". Draw what words could not hold: the five rows over an arcade (p4), the cable wrapping the bullwheel's far side and both strands leaving its rim through an open corner (p3), the twin straddle beams end-on plus a side view of the line passing over the dike into a station (p8). For a line seen end-on in the photo, say "the camera looks along the line" so the side view is not copied as the composition.
- A station behind a closed corner forces the model to bring the cable through masonry: open the sky garden round the corner the strands leave by. A beam that must cross a dike climbs to the crest and stops: give its level ("the beams stay level, high above the water, pass over the crest on a pier pair") and its destination (the Island-end station hall).
- "No bridge crosses any canal" twice drew a crossing where the canal meets the far street. Remove the far end instead: "open water all the way until it bends out of sight between the blocks". Likewise write the canal along the dike's inner foot in rather than banning the water strip.
- Lens arithmetic: 400 mm from 3 km frames about 250 m, so a landmark fills a third of the frame. State the result you want ("the precinct small in mid-frame, about a tenth of the frame width, strong compression") rather than a focal length.
- The Templo Mayor at a distance drifts to a smooth two-slope mass or an industrial hall: give the form first ("four stepped stages, each narrower than the one below, two small shrine houses on a flat top") and its height against the roofs (about three times the 3-5 storey roofs), never a storey cap.
- Precinct aerial at a third of its size (r152): with life-size people near the stairs and no sizes in the words, the model built a 100 m courtyard shrine. Give the camera height and distance ("500 m up, 600 m back, 40 degrees down"), the frame share ("the 350 m square fills two thirds of the frame width"), sizes against known things ("each stair as wide as a four-lane road", "shrine roofs three times as high as the five-storey blocks outside") and people as "tiny dark specks like grains of rice". Where people are specks, drop the core block and the wardrobe sheet: its life-size figures set the scale.
- A wardrobe sheet as reference 1 overrides the words: the old fret-heavy youth sheet put triple bands and a wide-sleeved coat on a plate that asked for a plain Canton jacket. When a plate must be plainer than its sheet, render it without the sheet and the ornament sheet and ask the one band in words.
- Counts and fine repeats (r152b): "four stepped stages" alone came back as five; give a height per stage and say where each runs ("exactly FOUR stages, each about 8 m high, each running round the north, west and south faces"). Treads at 2-3 px each ripple at native size: ask "dead-straight, even treads unbroken from balustrade to balustrade", never a tread count. A hem motif on a full-length plate is a few px per unit: a "hook band" came back twice as separate squares and curls that read as letters ("cla", "qa"); on full-length plates ask a plain red stripe edged in black and keep the fret for close-ups.
- A family key passes on its look, not on every corner (r152c): when a key has a minor geometry slip the code drawing already gets right (the Templo Mayor key's north-west corner), install it, keep the drawings LAST in the family jobs and add the one sentence that guards the slip ("each of the four stages turns every corner, stepped on all sides"); a fourth try risks the count that took three.
