# Agent test: Four Suns site, three tasks (1 Nov 2026)

Tool: the 20,000-character fetch wrapper. I used `curl -s` in a few places to see what the wrapper cut off. Each use is flagged below.

## Task 1: /inca/figures/inca-food/3/ (structured facts, YouTube use)

Fetches: 5 through the wrapper, plus 2 curl calls.

Path:
1. `/inca/figures/inca-food/3/`. The page gave me the title, the panel text, and a 3,000-character prompt dump. Its footer said "For AI agents: [this page as JSON](/api/v1/figures/inca-food.json) · [llms.txt] · [API, MCP server and skill](/agents/)".
2. `/api/v1/figures/inca-food.json`. I followed "this page as JSON". It is the whole plate (9 panels), not panel 3.
   - The wrapper cut it at 20,000 chars in the middle of prompt 6, so it was invalid JSON (`json.load` failed).
   - curl showed the full file is 30,789 chars. The nine near-identical prompts take up most of it.
   - The fields that matter (`cells[2]`, `credits`, `images`) come before the prompts, so I could still read them. A parser would have failed.
3. `/use/`, because the JSON had no licence field. I guessed this link from the footer line "CC BY-NC-SA 4.0 ... Commercial use by permission only".
4. `/agents/`, to see whether a better endpoint exists.
5. `/api/v1/worlds/inca/sections/food.json`, for the topic context. It confirms the plate is only the "Food" topic.

Where I got stuck or guessed:
- "This page as JSON" on a panel page returns the plate, not the panel. I had to find `cells[2]` (n=3) myself.
- The plate JSON has no licence or rights field. `credits` only says `made_with: "generated image, directed and reviewed by the agent team"` and a date. Licence is on a different page, reachable only by guessing the footer link.
- `pending_rerender: false` for panel 3 is not explained. The page says "Where the canon has changed since, the picture is queued to be remade".
- The prompt on the panel page quotes "Reference image 1 is the wardrobe sheet", which are reference images the user cannot see.
- The structured facts for a panel are one sentence of prose plus a label. There is no typed data such as `{dish, ingredients, region, real/invented}`.

Answer given:
- This is the third panel of the Inca food plate, "Chuño in the open air".
- Structured data: id `inca-food`, panel 3, label "Chuño in the open air".
  - Text: potatoes frozen overnight are trampled barefoot to press out the water, then dried into a staple that keeps.
  - Box: x 0.667, y 0, w 0.333, h 0.333 (top right).
  - World: inca, section food, plate 24, `pending_rerender` false.
  - Made: 2026-10-24, generated image.
  - Master 3840x2160. Images are at `/img/inca-food/{640,1280,1920,2880}.{avif,webp,jpg}`.
- YouTube: licence is CC BY-NC-SA 4.0. Credit "Four Suns, by thelau" with a link, say what you changed, and share under the same licence. You also say it is AI-generated.
  - A free channel with credit is fine.
  - A monetised channel, sponsorship or paid product counts as commercial. Ask lthevenet@gmail.com first.
  - No caveat on this page says that panel 3 is cropped from the plate. Crop from the 2880 px file.

## Task 2: /maya/water/ (404), fell back to /maya/

Fetches: 6 (1 is a 404).

Path:
1. `/maya/water/` returned 404. The fetch tool printed a Python traceback, with no hint of where to go.
2. `/maya/`. The home page has a 30-topic contents list. There is no "water" topic although water is the central theme (Aquifer Commission, draw rights, 16-month margin). I picked "Climate and seasons" because it is the nearest match. I made that call from the topic names alone.
3. `/maya/climate/`. It has the lead, a 9-panel "Seasons" plate with captions, and a link to the "lens and the clock" plate. The footer said "this page as JSON /api/v1/worlds/maya/sections/climate.json".
4. The section JSON. It is thin: only the lead (2 sentences) and figure stubs. The 9 seasonal facts (44 °C on 23 May 2035, first rain 1 July, Wayeb' 23-27 March) exist only in the HTML page and in the figure JSON, which I did not fetch.
5. `/maya/grades/` ("What is real, what is invented"), to answer the question about real history. This page is linked from the home page ("The full canon notes").
6. `/search/?w=maya&q=water`. The search page is client-side, and an agent sees an empty shell. It is no help.

Where I got stuck or guessed:
- The URL guess (/maya/water/) 404ed, and search is unusable without JS. The only way to find a topic is to scan the contents list.
- The climate topic page does not say which of its claims are real and which are invented. The attested/invented split (A/I) is on the world home page and /maya/grades/, in lists of categories. There is no per-topic or per-fact tag.
- There is no "cite this page" block, no author/date/version on topic pages, and no canonical permalink statement. The credit format only exists on /use/ ("Four Suns, by thelau" + link).
- The label "queued: true" (pictures to be remade) appears on the plate but is easy to miss.

Answer given (notes, with citation):
- Climate and seasons, The Maya League (Four Suns).
  - Two seasons: dry November to May, rains June to October.
  - In 2035 the rains fail in June and the first soaking rain falls on 1 July.
  - 44 °C on 23 May 2035.
  - Hurricane season peaks in September.
  - The milpa harvest is short and maize is imported through Kusamil.
  - The plate's panels follow: norte, equinox, Wayeb', burn, heat peak, failed rains, first rain, hurricane, harvest.
- Cite as: Four Suns, by thelau. "Climate and seasons", The Maya League. http://localhost:4321/maya/climate/ (accessed 1 Nov 2026). CC BY-NC-SA 4.0. Text and images are made by AI.
- Is it real history? No. It is an alternate history. The conquest of Yucatán fails in 1546 and the kingdoms never fall.
  - Per the home page, the real parts (attested) are the Maya script, calendars, cenotes, the Maní treaty of 1557, Landa's book burning in 1562, the Terminal Classic droughts, and Yucatec Maya.
  - The invented parts include the League as a 2035 state, the drought of 2035 and the heat hours, the Aquifer Commission and the draw-rights exchange, and every 2035 law.
  - The 2035 weather facts on this topic page (the 44 °C day, the dates) are fiction. The page does not mark them, so I inferred it from the home-page list. The general climate pattern (two seasons, hurricane season) is real Yucatán climate.

## Task 3: /mexica/ (tabletop game, plug into AI tools)

Fetches: 5 through the wrapper (the 6th, /agents/, I did not re-run because I had read it in task 1), plus curl for size checks.

Path:
1. `/mexica/`. It has the premise, the "What is real, what is invented" list, Key facts, 30 topics, and nav links. The words I followed were "Essentials" (a top-nav item) and the footer "API, MCP server and skill".
2. `/mexica/canon/` ("Essentials"). Its intro said "for anyone making new pictures, stories or games set in it. Change what you like around it; keep these." It has 10 constants, "In words" blocks, Never, Handled with care, and "Take it with you: These essentials as JSON /api/v1/worlds/mexica/canon.json".
   - The wrapper cut the page at 20,000 chars. I saw Never and Handled with care but not the end ("Take it with you"). I saw that part via curl.
3. `/api/v1/worlds/mexica/canon.json`. It begins with `how_to_use: "Call this first before making anything set in this civilisation..."`. It is 21,437 chars, so the wrapper truncated it and `in_words`, `never` and `respect` are mostly cut off for a fetch-only agent.
4. `/mexica/story/` ("Story engine and seeds", linked from the home page). It has 12 story seeds, factions, flashpoints and three scenarios. Useful for a game.
5. `/llms.txt`, which shows the licence and AI policy in short form.
- `/agents/` (from task 1): the MCP server, skill zip (`/skill/four-suns-skill.zip`, 69 KB, exists) and the JSON API. It is where the answer to "plug into my AI tools" comes from.

Where I got stuck or guessed:
- No page says "for game designers, start here". The path (Essentials, then Story engine) was my inference.
- `/agents/` shows MCP config with `FOUR_SUNS_URL=https://<this site>`, a placeholder. There is no hosted MCP URL. The user must download the skill, `npm install`, and run node themselves. Not stated up front.
- The licence matters for the game. Tabletop game = "games" are in the commercial list on /use/. A free non-commercial homebrew is fine under CC BY-NC-SA with credit and share-alike. A sold game needs a licence.
- The page says "Nahuatl terms and invented names are provisional until checked by Nahuatl speakers", which is easy to miss for a game designer.

Answer given:
- Stay true: read the Essentials card (10 constants: towers, materials, palette, ornament grammar, one sacred zone, water and transport, script and calendar, people's look, light and land).
  - Keep the Never list: no pyramids except the Templo Mayor, no cars, no arches, no Spanish colonial forms, no 1500s-original look.
  - Handle with care: no human sacrifice shown, no portraits of the living leader, no real people as invented faces.
  - Keep real and invented separate. One civilisation at a time. Label your work "based on Four Suns", not "canon".
  - For story use the Story engine (12 seeds, factions, flashpoints).
- Licence: free and non-commercial with credit and share-alike. A game you sell needs permission (lthevenet@gmail.com).
- AI tools: three ways.
  - (a) Paste the "In words" blocks, or fetch `/api/v1/worlds/mexica/canon.json`.
  - (b) Download the skill zip at `/skill/four-suns-skill.zip` (contains SKILL.md and a Python client).
  - (c) Run the bundled MCP server locally (`node server.mjs`, set `FOUR_SUNS_URL`). Tools include `get_canon` ("call this first"), `scene_brief`, `get_topic`, `get_plate`, `search`, `get_open_questions`.
  - Also `/openapi.json` and `/llms-full.txt` exist.

## What an agent understands from a page alone

Yes, on every page. Every HTML page has a footer line: "For AI agents: this page as JSON · llms.txt · API, MCP server and skill". The link adapts per page (the panel page pointed to the plate JSON, the climate page to the section JSON, the home page to the world JSON). `/agents/` is clear: read the canon first, then the MCP server, the skill, the JSON endpoints and llms.txt.

Gaps:
- The footer is in the same small-print block as the copyright. Easy to skip, but I found it each time.
- The link gives the whole object, which is not the thing on the page: a panel page links to the plate; the climate page links to a JSON that lacks the panel captions.
- 20,000-char fetch tools truncate the key files (plate JSON 30 KB, canon JSON 21 KB, canon HTML ~25 KB). The valuable parts come last (`never`, `in_words`), and the repeated prompt text comes first.
- The licence is not in the JSON the agent receives. `/use/` has to be guessed from a footer link.
- The `/agents/` MCP block has a placeholder host and no hosted endpoint.
- Nothing tells a human-style visitor that `/maya/water/` isn't a topic, and no 404 guidance.

## Five most useful changes (most valuable first)

1. Put a `license`, `attribution` and `commercial_use` block into every JSON endpoint (starting with `figures/*.json`, `sections/*.json`, `canon.json`), e.g. `"license": {"id": "CC-BY-NC-SA-4.0", "credit": "Four Suns, by thelau", "url": "/use/", "monetised_channel": "ask first"}`. The YouTube question cannot be answered from the data an agent was told to use.
2. Move prompts last or into a separate file. In `figures/*.json`, replace the 9 repeated prompts (about 20 KB) with `"prompts_url": "/api/v1/figures/inca-food/prompts.json"`, or at minimum order the keys so `cells`, `credits`, `images` come first and `prompts` last. Do the same in `canon.json`: put `in_words`, `never`, `respect` before `constants`, or split them into `canon/never.json` etc. Both files exceed 20 KB and break under typical fetch tools.
3. Add a per-panel endpoint and link it. On `/inca/figures/inca-food/3/`, change the footer to "this panel as JSON /api/v1/figures/inca-food/3.json" (the same fields as `cells[2]` plus `credit`, `license`, `image` URLs, `pending_rerender` and a plain-English meaning for it).
4. Add a "Cite this page" block on every topic page and in its JSON. Example wording: "Cite as: Four Suns, by thelau. 'Climate and seasons', The Maya League. <canonical URL>, last changed <date>. CC BY-NC-SA 4.0. Alternate history, text and images AI-made." Include the real/invented status per topic ("Status: mixed. 2035 numbers invented; climate patterns real"), because "Is this real history?" is the second most likely question, and today it is answerable only from a list on the world home page.
5. Add a "Start here for making things" route on `/agents/` and on each world home (`/mexica/`): one box titled "Making a game, story or picture in this world: 1. Essentials /mexica/canon/ 2. Story engine /mexica/story/ 3. Licence /use/". On `/agents/` state in the first lines that there is no hosted MCP: "download four-suns-skill.zip, run `node mcp/server.mjs` with FOUR_SUNS_URL=https://<host>". Replace the placeholder `<this site>` with the real host. Also make `/search/` return something without JavaScript (a static `search-index.json`, linked from `/agents/`), or add `/maya/water/`-style redirects to the closest topic. A 404 should list the contents.
