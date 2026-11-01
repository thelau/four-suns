# Four Suns encyclopedia: task-based usability test with six simulated users

1 Nov 2026. Site: `site/` built to `site/dist.nosync` (rebuild of 1 Nov, `check: PASS`), served with `astro preview --port 4620`.
Browser: Playwright (Chromium), one browser at a time, a fresh session per task, every task starting at the hub `/`.
Users followed only visible links and controls; only the developer typed URLs. Scripts and raw logs:
`/private/tmp/claude-501/-Users-laurentthevenet-Documents-four-suns/49af5947-fa22-417b-87b9-1e0da33c1732/scratchpad/uxtest/` (`run.mjs`, `p1.mjs` to `p6.mjs`, `results/*.json`).
Screenshots: `reviews/ux_shots/users/<persona>-<task>-<nn>-<what>.png` (68 files).

**How to read the numbers.** *Clicks* = clicks or taps, including typing into a box. *Scr* = screens scrolled (one screen =
one viewport height). *Time* is a time-equivalent estimate, not a stopwatch: 3 s per click, 2 s per screen scrolled,
6 s per search typed, 8 s per URL typed, plus reading time and 5 to 15 s for each hesitation. The think-aloud is
simulated: written in each person's voice from what the browser actually showed at that step.

**Broken build during the first pass (fixed, kept apart).** The first pass ran on `site/dist`. iCloud had renamed
`dist/img` to `dist/img 8` and the Pagefind index was missing. As a result every plate showed its alt text on a black
stage, and the search box said "Search is built with the site. Run npm run build and npm run preview to use it"
(`build-broken-01-search-not-built.png`). Laurent's own server on :4321 was serving that same folder. The coordinator
moved the build to `dist.nosync` and rebuilt it, and **every task was re-run on the fixed build**. None of the findings
below comes from the broken build. Lesson: keep `dist/` out of iCloud, which the `.nosync` name now does.

---

## 1. Results matrix

| Persona | Task | Result | Clicks | Scr | Time | Path (pages) | Key shot |
|---|---|---|---|---|---|---|---|
| 1 Laurent, desktop | Night street in Tenochtitlan | Success (slow) | 4 | 7.0 | ~90 s | / > /mexica/ > The city > plate 42 > panel 8 | p1-t1-04 |
| 1 | (same, by search "night street", then "+ tenochtitlan") | Partial | 2 + 2 typed | 0 | ~24 s | header dropdown: Inca plate first; adding "tenochtitlan" makes it worse | p1-t1b-01/02 |
| 1 | Compare dress in all four worlds | Partial | 8 | 10.4 | ~107 s | 4 × (world overview > Dress); no side-by-side | p1-t2-02 |
| 1 | Maya turning point and what changed | Success | 2 | 5.5 | ~66 s | / > /maya/ > History | p1-t3-02 |
| 1 | Which images still need fixing? | Partial | 10 + 1 typed | 19.3 | ~149 s | About (dead end) > 4 × world > Expert grades | p1-t4-02 |
| 1 | Atlas: Qosqo in 3D | Success (1 extra step) | 4 | 0 | ~43 s | Atlas > Tawantinsuyu card (opens globe) > "Qosqo" toggle | p1-a1-01/02 |
| 2 Designer, phone 390 | Inca tower building types | Partial | 3 | 7.7 | ~74 s | /inca/ > Architecture > plate 38 "by place type" | p2-t1-03 |
| 2 | Haudenosaunee vehicles plate, zoom one panel | Success | 4 | 5.6 | ~42 s | /haud/ > Transport > plate 46 > panel 2 | p2-t2-04 |
| 2 | Colour of the Maya rail livery | **Fail** | 6 + 1 typed | 7.2 | ~69 s | Maya > Transport > plate 46 > panel 1 > search "livery" | p2-t3-02/03 |
| 3 Reader, tablet 1024 | What is this site about? | Success | 0 | 1.9 | ~49 s | hub only | p3-t1-01 |
| 3 | Read about a world's food | Success (thin) | 2 | 4.9 | ~69 s | Maya card > Food | p3-t2-01 |
| 3 | What does "quipu" mean? | Success (misread risk) | 2 + 1 typed | 0 | ~26 s | Glossary > filter | p3-t3-02 |
| 3 | Atlas: compare the four worlds | Success | 3 | 3.0 | ~61 s | Atlas > "side by side"; also "Compare" in the map | p3-a2-03/04 |
| 4 Haudenosaunee adviser, desktop | Grand Council: invented vs attested | Partial | 5 | 6.8 | ~149 s | /haud/ > Government > plate 28 > back > Expert grades and canon notes | p4-t1-03/05 |
| 4 | Are sacred ceremonies depicted, and how? | Partial | 4 | 4.1 | ~68 s | /haud/ > Religion > plate 25 > Midwinter panel | p4-t2-01/02 |
| 4 | Who to contact / how to give feedback | **Fail** | 3 + 2 typed | 4.3 | ~82 s | footer > About > search "contact", "feedback" | p4-t3-02 |
| 5 Student, desktop | Population, area, trade partners of the Mexica Federation | Partial (contradiction) | 5 | 10.9 | ~155 s | /mexica/ infobox > Factbook (folded contents) > Data table > Atlas | p5-t1-01/02/04 |
| 5 | Inca divergence timeline | Success | 2 | 2.3 | ~54 s | /inca/ > History > Timeline | p5-t2-02 |
| 5 | Search "chinampa" | Success (definition not found) | 1 + 1 typed | 0 | ~21 s | header box > Enter > /search/ (glossary is result 19 of 21) | p5-t3-01 |
| 6 Developer | Get the data as JSON | Success | 2 | 2.0 | ~50 s | hub "Data for bots" > About#api > index.json | p6-t1-03 |
| 6 | Figures of the Maya transport section | Success | 3 typed URLs | 0 | ~44 s | index.json > sections/transport.json > figures/maya-vehicles.json | p6-t2-01/02 |
| 6 | Licence / terms | **Fail** | 1 + 3 typed | 1.9 | ~56 s | About > openapi.json > llms.txt > robots.txt | p6-t3-01 |

**Totals: 22 tasks (19 assigned tasks, 2 atlas tasks and 1 search variant).** 12 succeeded (several with a caveat:
slow, thin, misread risk, definition not found), 7 were partial, 3 failed. Every failure and most partials are
**content and trust gaps, not navigation**: the users could always reach the right page, but what they needed was
not on it. Navigation cost shows up in the cross-world tasks (8 to 10 clicks, 10 to 19 screens).

---

## 2. Top 10 usability problems (ranked by frequency × severity)

Severity: 4 = blocks the task or breaks trust · 3 = major delay or wrong conclusion · 2 = friction · 1 = cosmetic.
Frequency = number of tasks it hit, out of 22.

| # | Problem | Freq | Sev | Score |
|---|---|---|---|---|
| 1 | Production QA is shown to readers, yet the director has no fix list | 5 | 3 | 15 |
| 2 | The same fact differs from page to page | 4 | 3.5 | 14 |
| 3 | Attested vs invented, and the protocol on what is never shown, are buried at the end of each world | 4 | 3 | 12 |
| 4 | Search ranks plates first and never surfaces a definition; extra words make it worse | 5 | 2 | 10 |
| 5 | No sideways move between worlds; no compare except the atlas statistics | 3 | 3 | 9 |
| 6 | Phone: long scroll before the contents, header cut off, small zoom stage | 3 | 3 | 9 |
| 7 | Production specs (liveries, tower types, dimensions) are not in the encyclopedia | 2 | 4 | 8 |
| 8 | No contact, feedback channel, consultation status or licence | 2 | 4 | 8 |
| 9 | Labels and entry points promise one thing and open another | 3 | 2 | 6 |
| 10 | The API's absolute URLs are hard-coded to http://localhost:4321 | 2 | 3 | 6 |

### 1. Production QA is shown to readers, yet the director has no fix list (P1 t1, P1 t4, P2 t1, P3, P4 t1)
Every plate carries a grade badge (A+, B, C, "pending", "to redraw") and a note such as "9 panels to be remade before
A+. Main issue: a raw fur pelt cape…". Figure pages also list internal metadata: tags like `atlas_daynight` and
`photo-grid`, "Panel names from: encyclopedia", and "Canon: docs/canon/haudenosaunee.md" printed inside the Grand
Council plate. For readers this is noise that discredits the image they are looking at. For Laurent, who actually
needs a to-do list, it is scattered over four "Expert grades and canon notes" pages. Those pages come last in a
26-item contents list, their 56 table rows have **0 links** to the plates, and the notes do not name the panels.
- Laurent: "That is the night street. And the grade under it says C: '9 panels to be remade'. So the night street I am showing is not approved?" (p1-t1-05)
- Laurent: "A long table… 'which panels?' I cannot click through from the row to the plate. And this is only Mexica. Three more worlds." (p1-t4-02)
- Designer: "Grade B, '9 panels to be remade'. So I should not brief from this either?" (p2-t1-05)
- Fix direction: split the audiences. Use a reader mode without grades, plus a "Production" view: one cross-world list
  of open plates, sorted by grade, with each row linking to the plate and naming its panels. This is what Laurent asked for.

### 2. The same fact differs from page to page (P5 t1, P3 a2, P4 t1, P1 t3)
- Mexica: the Factbook gives 150 M people on 2.75 M km², with the Atlantic Republic at 11 % of trade. The atlas
  comparison gives 111.4 M on 2.46 M km² (the core only, unlabelled) and 10 %. The hub card and the world infobox give
  only "about 30 million (capital)".
- Haudenosaunee: the canon notes and Factbook give 10 M people on 128,000 km². The atlas gives 7.6 M and 0.08 M km².
- The world infobox, where an encyclopedia reader expects national figures, shows only the capital.
- Student: "Atlas says 111.4 million on 2.46 million km², and Atlantic Republic 10 %. The factbook said 150 million, 2.75 million km², 11 %. Which do I cite?" (p5-t1-04)
- Reader: "Mexica state 111 million… and the hub said 30 million. Ah, that was the capital." (p3-a2-03)
- Fix direction: one figure per fact, generated from the same source; label "core" vs "Federation"; add national
  population and area to the infobox.

### 3. Attested vs invented, and the protocol on what is never shown, are buried at the end of each world (P4 t1, P4 t2, P5 t1, P1 t3)
The Government page and the Grand Council plate (graded A+) carry no attested or invented marker. Users found the
split only on the last page of the world. The Grand Council's "Never drawn: the condolence, the raising of a chief,
antlers of office, masks, real belts" exists only as tiny type inside the image. The Religion lead has the right
sentence ("only its public moments are shown; nothing private is depicted"), but the plate pages repeat none of it.
Midwinter is depicted (panel 1) with no note on who judged it public. Timelines use two tag systems ([ATTESTED] for
the Maya, [A]/[I] for the Inca), and the Factbook's "Tag: I" column is never explained. Internal caveats such as
"neither claim has been checked… until an epigrapher has checked" reach readers unframed.
- Adviser: "The Great Law, fifty titles, the matter crossing the fire: that is right. But which parts of these pictures are invented? Nothing on this page says." (p4-t1-02)
- Adviser: "'Nothing here replaces advice from faithkeepers, clan mothers and chiefs.' Good sentence; it should be on the Council page, not buried at the end." (p4-t1-05)
- Adviser: "'Expert grade A+'. Whose experts? Was anyone from Onondaga asked?" (p4-t1-04)
- Adviser: "Panel 1 is 'Midwinter, grove longhouse'. Midwinter is not something you photograph." (p4-t2-02; the panel shows an exterior arrival, which is defensible, but nothing on the page says so)

### 4. Search ranks plates first and never surfaces a definition; extra words make it worse (P1 t1b, P3 t3, P5 t3, P2 t3, P4 t3)
Search works. But it ranks plate pages first. The whole glossary is indexed as one page, so a term's definition comes
19th of 21 for "chinampa" and 14th of 17 for "quipu". Queries match every word, so "night street tenochtitlan"
returns Dress, Expert grades and the Glossary rather than the night plates. The header dropdown and the full results
page (Enter) rank differently: the full page puts "Mexica plate 22, Night out and leisure" first for "night", a plate
Laurent never reached by browsing. Inside the glossary filter, "quipu" shows the fictional "Great Quipu: the AI
ledger" before the real knotted cord.
- Laurent (dropdown, "night street"): Inca "Qosqo by day and night" first, then "Mexica · The city", then "Inca · Food in 2035 … Night street"; adding "tenochtitlan" gives "Dress and wardrobe… Rubber-night clubber", "Expert grades…", "Glossary". (p1-t1b-01/02)
- Reader: risk of leaving with "quipu = an AI ledger" (p3-t3-02).
- Fix direction: index each glossary term as its own record and boost it; match any word with ranking instead of all
  words; make the dropdown and the results page use the same ranking.

### 5. No sideways move between worlds; no compare except the atlas statistics (P1 t2, P1 t4, P2)
The header world links always land on a world's overview. From Mexica › Dress, clicking "Inca" leaves you at the top
of the Inca overview, and you have to find Dress again. Comparing dress across the four worlds took 8 clicks over
10.4 screens, with no side-by-side view. Gathering the four grade tables took 10 clicks over 19 screens.
- Laurent: "Expected to land on Inca › Dress (same section), landed on the Inca overview top." (p1-t2-02)
- Laurent: "Which one was the Mexica everyday sheet again? I cannot see them side by side; I would screenshot four tabs." (p1-t2-03)
- Fix direction: on a section page, links to "this section in the other three worlds". Add one compare page per
  section type (Dress, Food, Transport, Architecture) showing the four key plates.

### 6. Phone: long scroll before the contents, header cut off, small zoom stage (P2 t1, t2, t3)
- On the world page the Contents start 2.6 screens down, and Architecture sits 6 screens down (p2-t1-01/02).
- The top strip scrolls sideways: Atlas, Glossary and About are cut off at 390 px (visible in every p2 shot).
- Tapping a panel name zooms it correctly, but the stage is about 340 × 190 px. There is no fullscreen, and a large
  number badge covers a corner of the image (p2-t2-04, p2-t3-02).
- Designer: "Two and a half screens of intro before the contents; thumb-scrolling in the sun." / "I can see it, roughly. But I need the spec, not my guess off a phone in the sun."
- Fix direction: a contents jump button at the top of world pages; a fullscreen viewer on tap; a lighter badge.

### 7. Production specs (liveries, tower types, dimensions) are not in the encyclopedia (P2 t1, P2 t3)
`docs/canon/maya.md` specifies "liveries in turquoise and red stepped triangles, varied by operator", but no page on
the site says so. Search for "livery" finds only Mexica, Haudenosaunee and Inca plates. The Inca "2035 by building
type" group opens a plate titled "by **place** type". Its panels are Housing, Workplace, Council and so on, with no
tower type, storey count or height. Zero mentions of storeys, metres or height appear on the plate page.
- Designer: "Where are the tower types? Is 'Housing' the tower?" (p2-t1-03)
- Fix direction: a short "Spec" box per section (palette, liveries, materials, heights, the never-show rules), drawn
  from the canon. This is the people-sync and ornament-sync content the production already keeps.

### 8. No contact, feedback channel, consultation status or licence (P4 t3, P6 t3)
About credits "Laurent" (no surname) and says names "are left to language consultants" without naming any. The site
has no email, form or "report a problem" link. In the API, `openapi.json` `info` has no `license`, `contact` or
`termsOfService`; `llms.txt` has no licence; robots.txt is closed.
- Adviser: "Laurent who? 'Left to language consultants.' Which consultants? There is no email, no form, no way to flag an error." (p4-t3-02)
- Developer: "No licence, no copyright line, no contact; I cannot tell whether I may cache or redistribute."
- Fix direction: even before decisions, add "© 2026 … all rights reserved; API terms to come; contact …" and a
  consultation-status line ("not yet reviewed by Haudenosaunee advisers").

### 9. Labels and entry points promise one thing and open another (P1 t1, P1 a1, P2 t1)
- Night content is split across The city › Day and night (graded C), Dress › Variations › "Night out and leisure"
  (plate 22) and Scale shots › "Dusk" (pending). Nothing points from one to another.
- The atlas card says "Qosqo in 3D" but opens the world globe; you then need the "Qosqo" toggle (p1-a1-01). The 3D
  view shows district blocks, not buildings (p1-a1-02/03).
- The group heading says "2035 by building type" but the plate title says "by place type" (Inca).
- Laurent: "Twenty-six sections. 'The city: by district, by hour'… by hour might mean night. Or is it 'Public display'? Or 'Sport, music and leisure'?"

### 10. The API's absolute URLs are hard-coded to http://localhost:4321 (P6 t1, t2)
`index.json` `base_url`, every endpoint, and every image and page URL inside the figure JSON point at :4321, even
when the site is served elsewhere (here :4620). A bot that follows links breaks. This is configuration (`SITE_URL`),
but nothing on the site tells integrators to expect it. Otherwise the API was the best experience in the test:
predictable slugs, two plates for Maya transport, 9 named cells with boxes, images in 4 widths × 3 formats.

Smaller notes:
- The sticky header is translucent, so body text shows through behind it at 1024 and 1440 (p3-a2-03, p5-t1-02).
- The Factbook runs about 10 screens and its contents are folded into a small "In this text · 12 parts" line (p5-t1-01b).
- The Maya food page is one paragraph (about 660 characters) plus a plate: thin for a reader (p3-t2-01).
- The panel zoom frames include slivers of the neighbouring panels and gutters (p1-t1-04, p4-t2-02).
- On the hub, "Enter Maya →" is not itself a link; the whole card is (it works, but keyboard and screen-reader users get only the title link).
- About says the fonts are "served by Google Fonts" and also "fonts are served from this site".
- "How to read this encyclopedia" uses production vocabulary ("plates", "panels", "still to make").

---

## 3. Per-persona verdicts

| Persona | Tasks | Would they come back? |
|---|---|---|
| **Laurent, director** | 3 success, 2 partial, + 1 search partial | **Yes to browse, no to run the production.** The plates look superb on desktop and the panel zoom is good. But the site mixes two audiences: readers see QA grades, and he cannot get "what's left to fix" in one place (149 s, 10 clicks, no links). Comparing worlds means four tabs. This is likely why he is "not fully convinced". It is neither a clean reader encyclopedia nor a production dashboard. |
| **Production designer, phone** | 1 success, 1 partial, 1 fail | **No, not on set.** Pulling up a plate and zooming a panel works (42 s). But the specs he needs (liveries, tower types, heights) are not there, and the zoomed panel is postcard-sized. He would go back to the canon docs or ask the art director. |
| **General reader, tablet** | 4 successes | **Probably once or twice.** The premise is clear above the fold, the divergence chart is elegant, and the glossary and atlas comparison delight. Grade badges and "panels to be remade" are puzzling, and section pages are image-first with little prose (food: one paragraph). |
| **Haudenosaunee adviser** | 2 partial, 1 fail | **Not without an invitation and a channel.** The content shows care: the Great Law is right, and "only public moments" is the right principle. But the trust signals are missing or buried: no attested/invented marking on the pages, an "A+" from unnamed experts, the never-drawn rule only in tiny print, and no contact or consultation status. She cannot give the feedback the site itself says it needs. |
| **Student researcher** | 2 success, 1 partial | **Yes, cautiously.** The tagged timelines are excellent. But contradictory figures (150 M vs 111.4 M; 10 M vs 7.6 M), an infobox with no national figures and no source list make it hard to cite. |
| **Developer** | 2 success, 1 fail | **Yes, once there are terms.** This is the cleanest experience: clear entry, stable slugs, OpenAPI. It is blocked by the missing licence and contact, and by absolute URLs hard-coded to localhost:4321. |

## 4. Five changes that would move most of the needle

1. **Split reader and production.** Hide grades and QA notes from reader pages; add one cross-world "Production"
   page (open plates by grade, linked, with panel numbers). (Problems 1 and 9.)
2. **One source per fact**, with national population and area in every infobox, and "core" vs "Federation" labels. (2)
3. **Put the attested / adapted / invented line and the "never shown" protocol on each section and plate**, and name
   the reviewers or say "not yet reviewed by…". Add a contact / feedback link on every page. (3 and 8)
4. **Glossary terms as their own search records**, search that matches any word with ranking, and "this section in
   the other worlds" links. (4 and 5)
5. **A spec box per section for production** (liveries, materials, heights), plus a fullscreen panel viewer on phones. (6 and 7)
