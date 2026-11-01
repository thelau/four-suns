# Four Suns, usability test round 2 ("Direction B, The Index")

1 Nov 2026. Site: `site/dist.nosync`, served by the running `astro preview` on http://localhost:4321.
Same method as round 1 (`reviews/ux_user_tests.md`): Playwright Chromium, one browser at a time, a fresh session per task,
every task starting at `/` unless noted, visible links and controls only (only the developer types URLs).
Numbers are counted the same way: *Clicks* = clicks, taps or typing into a box. *Scr* = screens scrolled.
*Time* = time-equivalent (3 s a click, 2 s a screen, 6 s a search typed, 8 s a URL typed, plus reading and
hesitation). The think-aloud is simulated, written from what the browser showed at each step.
Scripts and raw logs: `/private/tmp/claude-501/-Users-laurentthevenet-Documents-four-suns/49af5947-fa22-417b-87b9-1e0da33c1732/scratchpad/uxtest2/` (`run.mjs`, `p1.mjs` to `p6.mjs`, `results/*.json`).
Screenshots: `reviews/ux_shots/r2/` (58 files).

The new design rules were respected throughout: one civilisation at a time, no compare views. Compare features are
not recommended anywhere below.

---

## 1. Results matrix

| Persona | Task | Result | Clicks | Scr | Time | Path | Key shot |
|---|---|---|---|---|---|---|---|
| 1 Laurent, desktop 1440 | Night street scene in Tenochtitlan | Success | 4 | 4.9 | ~62 s | / > Cemanahuac > The city > rail "Tenochtitlan by day and night" > panel 8 "22:30 Night out" | p1-t1-04 |
| 1 | (same, through the plate index filter) | Partial | 2 + 2 typed | 0 | ~35 s | Plates > filter "night" = 12 plates, no hint which panel; "night street" = 0 | p1-t1b-01 |
| 1 | On Mexica Transport, switch to the Maya League | Success | 4 (switch itself: 2) | 4.8 | ~30 s | Cemanahuac > Transport > civ menu > The Maya League = `/maya/transport/` | p1-t2-01/02 |
| 1 | Which Inca plates still need fixing? | Partial | 3 | 6.1 | ~64 s | Tawantinsuyu > 27 Expert grades > table (54 rows, 0 links) > Plates (no grade filter) | p1-t3-02 |
| 1 | *New:* all maps of one civilisation via the plate filters | Success | 3 | 0.7 | ~17 s | Maya League > Plates > chip "Maps" = 6 maps | p1-t4-01 |
| 2 Designer, phone 390 | Inca tower building types | Success | 2 | 11.2 | ~59 s | Tawantinsuyu > (3 screens of intro) > Architecture > key fact "Towers: 6 to 20 storeys (20 to 66 m), 30 to 45 m a side" | p2-t1-03 |
| 2 | Haudenosaunee vehicles plate, zoom panel 2 | Success (caveat) | 5 | 10.6 | ~54 s | Longhouse > Transport > plate 50 > "Lake ferry" (page scrolls up and zooms) > Full screen (no bigger) | p2-t2-04/05 |
| 2 | Colour of the Maya rail livery (**failed in round 1**) | **Success** | 2 | 7.9 | ~28 s | Maya League > Transport > key fact "Rail livery: turquoise and red stepped triangles" | p2-t3-01 |
| 2 | *New:* switch civilisation on the phone | Success (bug) | 5 | 8.9 | ~39 s | Longhouse > Transport > civ menu (clipped at right edge) > Tawantinsuyu = `/inca/transport/` | p2-t4-01 |
| 3 Reader, tablet 1024 | What is this site about? | Success | 0 | 2.5 | ~35 s | hub only: heading, intro, cards, "How to read" | p3-t1-01 |
| 3 | Choose a civilisation and read about its food | Success | 2 | 7.2 | ~91 s | Maya League > Food (a full paragraph + 9 captioned panels) | p3-t2-02/03 |
| 3 | What does "quipu" mean? | Success | 2 + 1 typed | 1.1 | ~30 s | Tawantinsuyu > Glossary > filter: 3 terms, "Great Quipu" first, "Quipu and tocapu" beside it | p3-t3-01 |
| 3 | *New:* use the atlas (WebGL works headless) | Success | 5 | 1.1 | ~55 s | Tawantinsuyu > Atlas > Qosqo toggle > close Layers > Story | p3-t4-01..04 |
| 4 Haudenosaunee adviser, desktop | Grand Council: invented vs attested | Partial (much better) | 3 | 4.6 | ~84 s | Longhouse (box "What is real, what is invented" on screen 1) > Government (key fact "Not depicted") > canon notes | p4-t1-01/02 |
| 4 | Are sacred ceremonies depicted, and how? | **Success** | 2 | 4.5 | ~43 s | Longhouse > Religion: key facts "In public", "Not depicted", panel 1 "the ceremony inside is private" | p4-t2-01/02 |
| 4 | Contact the author / give feedback | **Fail** | 3 + 1 typed | 7.8 | ~56 s | footer > About > search "contact" | p4-t3-01/02 |
| 4 | *New:* civilisation menu by keyboard only | Success | 7 keys | 0 | ~21 s | Tab ×3, Enter, Tab ×2, Enter: `/haud/government/` > `/inca/government/` | p4-t4-01/03/04 |
| 5 Student, desktop | Mexica population, area, trade partners; consistent? | **Success** | 4 | 8.1 | ~93 s | hub card > contents key facts > Economy > Overview factbook > Atlas card: all agree | p5-t1-02/04/05 |
| 5 | Inca timeline from the turning point | Success | 2 | 2.9 | ~62 s | Tawantinsuyu > History > "Timeline: real and invented history" (4 parts, A/AD/I key) | p5-t2-02 |
| 5 | Search "chinampa" and find its definition | **Success** | 1 + 1 typed | 0 | ~15 s | header search: glossary entry is result 1 > `/mexica/glossary/#mexica-chinampa` | p5-t3-01/02 |
| 5 | *New:* step through three topics with `[` / `]` | Success | 4 keys | 0 | ~10 s | Economy > Rural life > Public display > Architecture, `[` back; typing `]` in search does not navigate | p5-t4-01 |
| 6 Developer | Get the data as JSON | Success | 2 | 0 | ~34 s | header "Data" > About#api > index.json | p6-t1-01 |
| 6 | Figures of the Maya transport topic via the API | Success | 2 typed URLs | 0 | ~34 s | sections/transport.json (3 plate ids, key facts as `specs`) > figures/maya-vehicles.json | p6-t2-01/02 |
| 6 | Licence or terms | Partial (was Fail) | 1 + 3 typed | 0.6 | ~42 s | About: "terms for bots are not decided"; openapi `info` has no licence or contact | p6-t3-01 |

**Totals: 24 tasks** (19 assigned, 4 new-design tasks, 1 variant). **19 success, 4 partial, 1 fail.**
Round 1: 12 success, 7 partial, 3 fail out of 22.

What changed most: the content gaps of round 1 are closed (livery, tower specs, the never-shown protocol, one figure
per fact, definitions first in search). The new navigation works: the civilisation menu lands on the same topic every
time (desktop, phone, keyboard), `[` / `]` work, the plate filter finds the 6 maps in one click.
What is left is mostly **two-audience mixing** (production grades on reader pages, no fix list for Laurent), **trust
basics** (no contact, no licence, unnamed consultants) and **phone polish**.

---

## 2. Top problems, ranked by frequency × severity

Severity: 4 = blocks the task or breaks trust · 3 = major delay or wrong conclusion · 2 = friction · 1 = cosmetic.
Frequency = number of tasks it hit, out of 24.

| # | Problem | Freq | Sev | Score |
|---|---|---|---|---|
| 1 | Production grades still shown to readers; Laurent still has no linked fix list | 6 | 3 | 18 |
| 2 | No contact, feedback channel, licence, or named consultants | 3 | 4 | 12 |
| 3 | Phone: long scrolls before the contents; civilisation menu clipped; "Full screen" is not bigger | 4 | 2.5 | 10 |
| 4 | Search results page: broken glossary card and the civilisation shell disappears | 3 | 2 | 6 |
| 5 | Attested vs invented is marked per civilisation, not per statement on topic pages | 2 | 3 | 6 |
| 6 | Plate filter matches the exact phrase and does not show which panel matched | 2 | 2 | 4 |
| 7 | Atlas: the Layers panel opens over a third of the map | 2 | 2 | 4 |

### 1. Production grades still shown to readers; Laurent still has no linked fix list (P1 t1, P1 t3, P2 t1, P3 t2, P4 t1, P6 t2)
Every plate card on a topic page carries a grade chip (`C+` on Mexica Vehicles, `B+` on Maya Food, `B` on the Inca
building types). Every figure page has an "EXPERT GRADE" box such as "C · 9 panels to be remade before A+. Main
issue: a raw fur pelt cape" (167 figure pages say "to be remade"). Figure pages also still list `Tags: atlas_daynight,
photo-grid` and "Panel names from: figure index" (172 pages). The API returns `grade` and `to_make` on the public figure
and section JSON. Meanwhile the one place Laurent can use, "27 Expert grades and canon notes", is a 54-row table with
**0 links** to the plates, no panel numbers and no sort or filter. The plate index has no grade filter.
- Laurent: "That is the night street. Lovely. And under it: grade C, nine panels to be remade, a fur cape. So the plate I would show a client is the one the site says is broken?" (p1-t1-05)
- Laurent: "Six of 53 are A+. 'Qosqo by day and night, A, 9 panels to be remade'. Which panels? I cannot click the row. Is there a filter on Plates for 'not A+'? No." (p1-t3-02, p1-t3-04)
- Adviser: "B+ on the Governance plate. Whose B+? Graded against what?" (p4-t1-03)
- Fix direction: remove the grade chip from plate cards (`site/src/components/FigureBlock.astro`) and the grade, tags
  and "Panel names from" rows from figure pages (`site/src/pages/[wid]/figures/[fid].astro`,
  `site/src/components/PFMeta.astro`) in the reader build; drop `grade` and `to_make` from the public API
  (`site/src/lib/api.ts`). Give Laurent a production view instead: in `components/GradesBlock.astro` link every row to
  its plate and list the panel numbers, or add a "Status" chip (A+ / to fix) to the plate filter in
  `pages/[wid]/figures/index.astro` that only shows in a production build.

### 2. No contact, feedback channel, licence, or named consultants (P4 t3, P6 t3, P4 t1)
The footer and About have no email, form or "report a problem" link; About still credits only "Laurent". New since
round 1: About, `index.json` (`access`) and robots.txt say honestly that "terms for bots are not decided". But there is
still no copyright line or licence, and `openapi.json` `info` has no `license`, `contact` or `termsOfService`. About
also now says invented items "are checked with consultants" without naming any or saying whether this has happened.
- Adviser: "There is no way to tell him the Grand Council page is good, or that something is wrong. And 'checked with consultants': which ones? Was anyone from Onondaga asked?" (p4-t3-02)
- Developer: "At least they say terms are not decided. But I still cannot tell if I may cache the images." (p6-t3-01)
- Fix direction: in `content/site.json` / `site/src/pages/about.astro` and `components/Footer.astro`, add a contact
  or feedback link on every page, "© 2026 Laurent [surname], all rights reserved; API terms to come", and a
  consultation-status line ("not yet reviewed by Haudenosaunee, Quechua, Nahua or Maya advisers") in place of "are
  checked with consultants" until it is true. Add `info.license` and `info.contact` in `site/src/lib/openapi.ts`.

### 3. Phone: long scrolls before the contents; civilisation menu clipped; "Full screen" is not bigger (P2 t1–t4)
- Scrolls are the highest in the test: 11.2 screens for the Inca towers (2 taps), 10.6 for the Haudenosaunee plate,
  8.9 to switch civilisation. On the phone the hub's fourth card is 4 screens down, and on a contents page the
  Contents list starts **3 screens down** (round 1: 2.6), below the turning point, question, idea, real/invented box and
  key facts. The header "Contents" link reloads the page top instead of jumping to the list.
- **Bug:** the civilisation menu pop-up is 358 px wide and anchored to the button's left edge (58 px), so it ends at
  416 px on a 390 px screen. The years are cut to "152", "153", "154" and the "All civilisations →" arrow is cut off
  (p2-t4-01). This happens on every civilisation page at 390.
- Tapping a panel now scrolls up to the stage and zooms it (fixed since round 1), but "Full screen" shows the same
  370 × 210 px landscape image in the middle of a black 844 px screen (p2-t2-05).
- Designer: "Three screens of intro before the contents, again. Thumb, thumb, thumb." / "The menu: 152? 153? The years are cut off." / "Full screen, and it is the same size with black around it."
- Fix direction: `components/CivMenu.astro`: on narrow screens anchor the pop-up to the right edge or make it
  `left: 16px; right: 16px`. `pages/[wid]/index.astro`: on phones put a "Contents ↓" jump link under the title, or
  move the topic list above the key facts; point the header "Contents" link to `#contents` when already on that page.
  Figure viewer: in full screen on a portrait phone, fit to height and allow pan, or suggest rotating.

### 4. Search results page: broken glossary card and the civilisation shell disappears (P5 t3, P3 t3, P4 t3)
Ranking is fixed (the glossary entry is first for "chinampa" and "quipu", in the dropdown and on the results page).
But on `/search/` the glossary result renders in two columns: the definition squeezed into a 150 px left column, the
term floating alone on the right (p5-t3-03). The results page also leaves the civilisation: the header switches back to
"Civilisations · About · Data · Search every civilisation", and the civilisation menu, Atlas, Plates and Glossary links
disappear, although the "Cemanahuac" chip is active. Result labels mix two names for one world ("MEXICA · PLATE 15"
and "CEMANAHUAC · TECHNOLOGY…").
- Student: "Same answer first, good. But the card is broken: the definition in a thin column and 'Chinampa' floating on its own. And where did my Cemanahuac menu go?" (p5-t3-03)
- Fix direction: `site/src/pages/search.astro` (and the result styles in `styles/global.css`): give the glossary
  result the same one-column layout as the dropdown; when `?w=` is set, render the civilisation header (menu,
  Contents, Atlas, Plates, Glossary); use one label per world (the civilisation name) in results.

### 5. Attested vs invented is marked per civilisation, not per statement on topic pages (P4 t1, P5 t1)
Big step forward: every contents page shows "What is real, what is invented" on the first screen, Government has a
"Not depicted" key fact, Religion has "In public" and "Not depicted", and panel 1 says "the ceremony inside is private".
But on a topic page the key facts mix attested and invented lines with no marker: on Haudenosaunee Government, "50
titles: Onondaga 14…" (attested) sits in the same table as "Peacemaker courts… no prisons; exile to a treaty port"
(invented). The Factbook and timelines already use A / AD / I tags; the key facts do not.
- Adviser: "The box up front is right, and 'Not depicted: the Condolence Council, antlers of office' is exactly what I wanted. But in the key facts I cannot tell which line is the Great Law and which is the 2035 story." (p4-t1-02)
- Fix direction: carry the existing A / AD / I tag onto each key-fact row (`pages/[wid]/[sid].astro`, using
  `components/TagKey.astro`), the way the Factbook already does.

### 6. Plate filter matches the exact phrase and does not show which panel matched (P1 t1b, P1 t1)
"night" gives 12 plates whose titles mostly do not say night ("Five cities", "Season and weather"…), because the hit
is in a panel name. "night street" gives 0, although several plates contain both words. Night content is still spread
across "Day and night", "Night out and leisure", "Dusk" and the 2035 building types; browsing via The city worked well.
- Laurent: "Twelve plates for 'night', but which panel is night? I would open them one by one. 'night street': nothing." (p1-t1b-01)
- Fix direction: `pages/[wid]/figures/index.astro`: match all words in any order, and under each matching card show
  the matching panel name ("panel 8 · 22:30 Night out"), linking straight to that panel.

### 7. Atlas: the Layers panel opens over a third of the map (P3 t4, P5 t1)
The atlas works in headless Chromium (WebGL), and it is good: the state card agrees with the Factbook (150 M on
2.75 M km², core 111.4 M on 2.46 M), the Qosqo toggle tilts into 3D districts, and Story plays a guided tour. But at
1024 px the Layers panel (left, 270 px) and the state card (right, 340 px) leave a 400 px strip for the globe.
- Reader: "The globe is squeezed between two panels. Closing Layers helps." (p3-t4-01, p3-t4-03)
- Fix direction: `pages/atlas/[wid].astro`: start with Layers closed below about 1280 px.

Smaller notes:
- About still says fonts are "served by Google Fonts" and, lower down, "fonts are served from this site".
- The zoomed panel still shows slivers of the gutter and neighbouring panels (p1-t1-04).
- The Inca timeline's part list is still folded into "In this text · 4 parts".
- Keyboard: the menu works with Tab / Enter / Escape and has a clear focus ring; arrow keys do nothing (acceptable
  for a disclosure menu, but users of listbox-style menus will try them).
- Switching civilisation lands at the top of the same topic. That is right. On a figure page it lands on the other
  civilisation's plate index, which is sensible.

---

## 3. Regression: round-1 top 10

| # | Round-1 problem | Verdict | Evidence in round 2 |
|---|---|---|---|
| 1 | Production QA shown to readers; no fix list for the director | **Still open** | Grade chips on topic plate cards, "EXPERT GRADE … to be remade" on 167 figure pages, tags and "Panel names from" on 172; grades table 54 rows, 0 links; no grade filter. (Internal file paths such as `docs/canon/…` are gone.) |
| 2 | The same fact differs from page to page | **Fixed** | Mexica: hub card, contents key facts, Factbook and atlas card all give 150 M on 2.75 M km², with "federal core 111.4 M on 2.46 M km²" labelled; China 31 % everywhere. Haudenosaunee: 10 M on 167,000 km², core 7.6 M labelled. National figures are in the key facts. |
| 3 | Attested vs invented and the never-shown protocol buried | **Improved** | "What is real, what is invented" on screen 1 of every contents page; "Not depicted" / "In public" key facts; plate subtitle "shown only where public". Still no per-statement marking on topic pages (problem 5). |
| 4 | Search ranks plates first, no definition; extra words make it worse | **Fixed** (new layout bug) | Glossary term is result 1 for "chinampa" and "quipu", in the dropdown and the results page; links to the anchored term. Results-page glossary card is broken (problem 4). |
| 5 | No sideways move between worlds; no compare | **Fixed** (move) / **No longer applicable** (compare) | Civilisation menu lands on the same topic on desktop, phone and keyboard. Compare is out of scope under the one-civilisation rule. |
| 6 | Phone: long scroll before contents, header cut off, small zoom stage | **Improved** | Header fits at 390; topic pages have a collapsible topic list; tapping a panel scrolls to and zooms it. Contents still 3 screens down; full screen not larger; new menu-clipping bug (problem 3). |
| 7 | Production specs (liveries, tower types) missing | **Fixed** | Maya "Rail livery" key fact; Inca "Towers: 6 to 20 storeys (20 to 66 m), 30 to 45 m a side"; Haudenosaunee "Livery: forest green with an oxblood stripe". The round-1 failure is now a 2-tap success. |
| 8 | No contact, feedback, consultation status or licence | **Still open** (slightly improved) | Honest "terms not decided" notes in About, index.json and robots.txt; still no contact, copyright, licence or named consultants. |
| 9 | Labels promise one thing and open another | **Improved** | Inca plate now titled "by building type"; atlas has a World / Qosqo toggle; The city topic lists its 7 plates in the rail with "Day and night". Night content is still spread over four plates. |
| 10 | API absolute URLs hard-coded to localhost:4321 | **Fixed** | `base_url: null`, "root-relative: resolve them against the URL you fetched this file from"; openapi `servers: [{url: "/"}]`. |

Round-1 smaller notes: translucent sticky header **fixed** (opaque now); "Enter" on hub cards is a link **fixed**; Maya
food page **improved** (a full paragraph plus nine captioned panels); folded long-text contents **still open**; panel
zoom slivers **still open**; fonts contradiction in About **still open**.

**Verdict: 5 fixed, 3 improved, 2 still open** (the open ones are #1 grades and fix list, and #8 contact and
licence). There are no regressions in the content. There are 2 new layout bugs: the phone menu clipping and the
search-page glossary card.

---

## 4. What works well

- **The civilisation menu is the best new feature.** From Mexica › Transport, two clicks land on Maya League ›
  Transport (desktop), Inca › Transport (phone) and Inca › Government (keyboard: 7 keys, visible focus ring, Escape
  closes and returns focus). The "How to read" text on the hub explains it.
- **Key facts tables answer production questions directly.** Livery, tower storeys and metres, line colours,
  guideways, "Not depicted": the designer's round-1 failure now takes 2 taps.
- **Numbers agree everywhere** and say what they count (whole Federation vs federal core).
- **Search finds definitions first,** and the header search is scoped to the current civilisation.
- **The plate index filters** find all 6 maps in one click; chapter select and text filter sit beside them.
- **`[` / `]` work** and are shown in the pager ("Next ]"); typing in the search box does not trigger them.
- **The adviser's trust test passes on ceremonies:** "only its public moments are shown", "In public: arrivals at
  Midwinter seen from outside the grove", "Not depicted: medicine masks, society rites… the ceremonial longhouse from
  inside", and the panel caption "the ceremony inside is private".
- **The atlas** renders, agrees with the Factbook, and the Qosqo toggle and Story tour are rewarding.
- **The API is clean:** root-relative URLs, key facts as `specs`, stable plate ids, images in 4 widths × 3 formats.
- On the phone the header now fits, topic pages have a compact "Contents · Architecture ⌄" list, and tapping a panel
  name brings the zoomed panel into view.

## 5. Next changes that would move most of the needle

1. **Split reader and production** (problem 1): no grades, tags or "to be remade" on reader pages or the public API;
   a linked, filterable fix list for Laurent.
2. **Contact, copyright and consultation status on every page** (problem 2).
3. **Phone polish** (problem 3): fix the menu overflow in `CivMenu.astro`, add a "Contents ↓" jump on contents pages,
   make full screen larger.
4. **Search page** (problem 4): one-column glossary card and keep the civilisation header when `?w=` is set.
5. **A / AD / I tags on key-fact rows** (problem 5).
