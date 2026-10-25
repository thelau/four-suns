# City atlas: the Bible as an encyclopedia (plan, 25 Oct 2026, Laurent's brief)

Laurent: "Think like an encyclopedia." More of every city: demographics, districts, day and night, rush hour, business district,
skyline near and far, from the sky, inside the transport. Seasons are missing. Travellers from our world are CANCELLED for now:
the people we need are tourists and visitors who belong to each world. Everything is QA'd. The four worlds never coexist; each
world's only outsiders are the nations on its own map.

## Chapters per world (each a 3x3 grid, 9 labelled panels, same QA loop as before)
1. **From above and afar**: orbital/satellite plate, aerial dawn, aerial dusk, drone at skyline height, the approach by road, rail
   and water, skyline from the lake or valley, night skyline, the sacred zone from the air, the main transport hub from above.
2. **Districts**: old core, business district, university quarter, harbour or industry, market district, tower districts (low,
   middle and high income), the edge of the city, the green park, the waterfront. One sacred zone only.
3. **People of the city (demographics)**: street portraits by neighbourhood and class, ages, workers, students, elders, the
   communities from the map's nations living there. Plus a CODE-DRAWN city fact board (population, density, district map, age
   pyramid, languages, modes of transport, climate chart) in the world's own script and numerals, like the script boards.
4. **Day and night**: pre-dawn workers, dawn, morning commute, midday, afternoon, rush hour, dusk, night life, late night.
5. **Inside the transport**: train interior and platform, cable-car cabin and station, water bus or ferry, tram, metro,
   vertical bus, cargo trike, the airport or port hall. Lines must connect (see rules below).
6. **Seasons**: the world's real climate calendar: Mexica (dry and rainy, the lake level, frost on the volcanoes), Inca (dry
   and rainy, solstice cold, frost), Maya (drought year plus the first rains, the dry cenote), Haudenosaunee (four seasons: sap,
   planting, green corn, harvest, first snow).
7. **Tourists and visitors**: people of that world visiting its sights and each other's regions, guest houses, guides, souvenir
   stalls, tour boats, the arrival hall, and visitors from the nations on the map (e.g. Chinese or Atlantic travellers), always
   dressed and staged to the canon. No visitors from our world.

Then the remaining roadmap grids per world: health and medicine, rural life and farming, defence and civil protection, sport,
music and nightlife, everyday props (flat-lay). Foreigners and diversity are covered by chapters 3 and 7.

## Rules added from Laurent's review (25 Oct)
- Trains, trams and cable cars must run on visible tracks or lines that continue in both directions and end at stations or
  towers: no train emerging from a wall, no line ending in the air, no crossing or tangled cables, no cabin without a cable. Every
  rail line has a visible end (tunnel mouth with a portal, platform, or it recedes to the horizon). Cable-car cables run from
  tower to tower in clean, non-crossing spans and each cabin hangs from its cable.
- Faces: no melted, doubled or asymmetric faces; every foreground face is checked at zoom.
- 1900s (mid-century) panels are the biggest offenders; sweep them first.

## Process
Per grid: expert panel writes the job (canon, believability, INVENTED tags) -> render -> look at it -> forensic QA at zoom ->
single-frame fixes (work/single_from_grid.py) -> re-QA -> Bible card -> publish. Prompt lessons: docs/08-prompt-lessons.md.

## Design principle (Laurent, 25 Oct): imagery-first, Wikipedia only for the section list
Not Wikipedia's look. The Bible stays an image-led visual encyclopedia: images are the content, text is short (a one-paragraph lead
per section, a 1-2 sentence caption per panel). What we borrow from Wikipedia's articles on states and cities is the SECTION
TAXONOMY, so any reader can find a topic and nothing is missing:

World article = Overview (infobox: name, divergence, capital, population, climate, script) · Divergence and history · Geography
and map · Climate and seasons · Demographics and society · Government and law · Economy · Religion and calendar · Language and
writing · Architecture (timelines, 2035 by building type) · Cities (each city: from above and afar, districts, people, day and
night) · Transport (vehicles, inside the transport) · Dress and wardrobe · Food and agriculture · Health · Education · Defence ·
Sport, music and leisure · Tourism and visitors · Everyday objects · Glossary · Canon notes (what is attested, what is invented).

Layout: each section opens on a full-width hero image or large grid, then the panel gallery with short captions; a sticky table of
contents; the infobox is a visual panel (map + emblem + fact board); lightbox on every image. Every figure's caption states the
location and what it shows. Gaps are shown honestly as "to make".
