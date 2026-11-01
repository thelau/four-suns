# Four Suns: design brief for a richer experience (1 Nov 2026)

## What it is

**Four Suns** is a civilisation design: four parallel worlds, each seen in 2035, in which one Indigenous civilisation was
never conquered because of one turning point. Everything else in that world follows from that change.

| World | Universe | Turning point | Capital, 2035 | Accent |
| --- | --- | --- | --- | --- |
| Mexica | Cemanahuac | 1520: Cortés dies at Otumba | Tenochtitlan, 30 M, a lake city of canals and red tezontle towers | red #B5392B |
| Inca | Tawantinsuyu | 1532: Atahualpa refuses to meet Pizarro | Qosqo, 4 M, a valley city under untouched peaks | gold/ochre |
| Maya | The Maya League | 1546: the Yucatán conquest fails | Ichkaansiho' (Mérida), 6 M, a garden city in dry forest, drought year | turquoise |
| Haudenosaunee | The Longhouse Confederacy | 1633: the epidemics never come | Onondaga, 1.6 M, a 32 km linear longhouse city | purple |

The uses are open (film, games, books, education, bots, research), so the product documents each civilisation as
deeply as possible. It is NOT an encyclopedia and has no travellers or film framing.

## The ask

Design a much richer experience on the same content: something people want to explore, that makes each civilisation
feel like a real place you can walk into, and that still works as a deep reference. Think of the best of: a museum
exhibition site, National Geographic interactives, Monocle city guides, a game's world codex, Our World in Data for the
numbers, and a film studio's world bible.

## Who uses it

1. The creator (Laurent): explores, checks completeness and consistency, shows it to partners.
2. Partners and collaborators (writers, designers, game/film teams, advisers including Indigenous cultural advisers).
3. Curious readers and students.
4. Bots and developers (a JSON API exists; the design should expose "data for this page").

## Content available (per world, all structured, see content/)

- 26 sections in 9 chapters (overview, history and divergence, land and climate, people and daily life, state and
  defence, economy and the land, cities and the built world, technology/culture/visitors, stories and reference).
- About 55 image plates per world: mostly 3x3 grids of photoreal 2035 scenes (dress, transport, food, interiors,
  religion, governance, economy, health, leisure, districts, seasons, day and night, visitors...), each panel with a
  name; single key frames (city anchor, scale views); code-drawn plates (fact board, script and signage board,
  divergence timeline, calendar wheel, aquifer section, council diagram, transit diagram, federation board).
- 6 maps per world (world, region, trade, politics, capital city, capital transit) plus an interactive atlas
  (MapLibre: globe, states, trade routes, alliances, 3D capital with districts, transit, sacred zone).
- Long-forms per world: factbook, timeline, geopolitics, story engine (factions, tensions, flashpoints).
- Glossary (58 terms), attested/adapted/invented tags on facts, specifications (liveries, tower types, palettes).
- Rule: no text inside rendered images; all labels are drawn in code.

## What the current site gets wrong (from an expert panel and six simulated users, 1 Nov)

- It reads as a tidy reference, not an experience: text-first hub, small spec-sheet type, the first screen has no image
  on a phone, world pages put the hero image ~800 px down.
- Plates are flat 3x3 images: on a phone each panel is ~118 px; panel names are 2-4 words with no explanation; you
  cannot step through panels one by one.
- No sideways moves: comparing dress or transport across the four worlds takes 8 clicks.
- 104 section pages are thin (one plate + ~50 words) because content is split evenly, not by richness.
- The atlas is strong but isolated from the pages.
Full reports: reviews/ux_expert_review.md, reviews/ux_user_tests.md (screenshots in reviews/ux_shots/).

## Design directions to explore

1. **Each world has its own identity** inside one system: its accent, its ornament (stepped fret, tocapu squares, Maya
   glyph band, wampum rows), its light (lake haze, high-altitude sun, drought glare, lake-effect grey), its typography
   accent. Entering a world should feel like crossing a threshold (without any traveller story).
2. **Image-first**: full-bleed hero per world and per chapter; plates presented as stories: a panel-by-panel viewer
   (swipe, keyboard), each panel with a real 1-2 sentence caption, and the grid as an overview.
3. **One civilisation at a time** (Laurent, 1 Nov 2026; replaces "compare across worlds"): the reader picks one
   civilisation up front (a list that scales to any number) or from a civilisation menu; every page after that is about
   that civilisation alone. No compare pages, no "other worlds" rails, no multi-world charts.
4. **Chapters, not 26 thin pages**: long scrolling chapter pages with sticky chapter navigation, data callouts, maps and
   plates inline; sections as anchors.
5. **Living data**: fact boards and numbers as interactive charts (population, trade partners, energy mix, calendar),
   the timeline as an explorable divergence (our history vs this world), the atlas embedded where places are named.
6. **Depth on demand**: glossary terms as hover cards, attested/invented as subtle marks, "data for this page" links.
7. **Mobile first-class**: thumb navigation, swipeable plates, full-screen viewer.

## Constraints

- Static site (Astro), content from content/ JSON + Markdown; images are 4K masters with responsive derivatives.
- Typography today: Alegreya (serif), Alegreya Sans, IBM Plex Mono (open licence). Can change, keep open licences.
- Light and dark themes; WCAG 2.2 AA; works at 375 px; no external trackers.
- Respectful treatment: real peoples' cultures; sacred matters shown with restraint (no masks, no closed rites).

## Deliverables wanted from design

Artboards (desktop 1440 and phone 390): the home/hub; a world landing; a chapter page with plates and data inline;
the plate viewer (panel by panel); the civilisation picker and menu; the atlas embedded in a page; search results; the
glossary hover card. Plus a short system: world identity tokens, type scale, grid, components.

## Screenshots of the current state

reviews/ux_shots/ (01-33: hub, world, section, figure, grades, history, dress, glossary, atlas, search; desktop and phone)
and reviews/ux_shots/users/ (task paths of six simulated users).
