# Review history

Rounds r1–r18 ran in the claude.ai session (Oct 2026). Image ids per round: renders/manifest.json → rounds.

| When | Round(s) | What happened |
|---|---|---|
| early Oct | r1–r2 | World anchors, architecture and wardrobe timelines (two grids each, 'Timeline part 1/2'), first expert reviews per civilisation; 2035 everyday/occasions sheets and 'in context' street grids (r3). |
| ~8–10 Oct | r4–r6 | Cities, vehicles, food per world; maps moved to code after AI-drawn maps graded D; naval and urban panels after Laurent noticed unevolved boats/ports. |
| 12 Oct | r7–r9 | Text-free method + code captions; evolution rule; joint accuracy/evolution grades (round 5). Bible v8–v9. |
| 13 Oct | r10–r13 | Continuity pass: people_block per world, wardrobe sheet as reference, canon sheets corrected; Bible v10 with identical tabs + Travellers tab. |
| 19–23 Oct | review2 | Multidisciplinary panels + forensic QA on every panel of every Bible image (QA: 6 critical, 24 major, 84 minor). Maps panel: global + regional maps, logic fixes. |
| 23 Oct | r14–r16 | Fix pass: code-drawn ornament sheets; 38 fix renders, 3 full re-renders, 9 single-panel re-renders, swaps/retouches assembled in code. Bible v11. |
| 24 Oct | r17–r18 | Map names decided (Maynila etc.); fresh QA (qa2) for Haudenosaunee + Inca; 5 Haudenosaunee panels re-rendered; Bible v12. Mexica/Maya qa2 and the urban-scale review paused by usage limits. |

## Grades now (accuracy / evolution), Bible v12

### Mexica
- Anchor: **A- / A** — Tezontle towers, upright ahuejotes, grackles, the two-stair Templo Mayor and a dense canon crowd.
- Architecture: **A- / A-** — Building types re-rendered: no glass box, no tower shrine, no Chinese or neon signs; timelines fixed (shrine sides, no spire).
- Wardrobe: **A / A** — Everyday and occasions now use the real xicalcoliuhqui fret; no Greek key, no braids, no bouquet, no shoulder pads.
- Cities: **A- / A** — One platform, two stairs, blue left, red right; Cholula a broad low mound with its round Ehecatl temple.
- Maps: **B+ / A-** — Global and regional; Free Caribbean, Tlaxcallan fixed; Manila is now the Sultanate of Maynila (no Spanish Philippines without New Spain).
- Vehicles: **A- / A** — Coherent waterbus catamaran, cable car on towers, wing-sail Silver Route carrier, clean 1520s acalli.
- Food: **A- / A** — Blue and yellow maize tortillas, amaranth, chia, turkey; varied interiors.

### Inca
- Anchor: **A / A** — Qorikancha a long ashlar hall under a steep bronze roof, colour-square banners, 30+ people from canon.
- Architecture: **A- / A** — No Chinese or Latin text, no gold roofs, no clay tile or crosses; timelines re-rendered.
- Wardrobe: **A- / A** — Tocapu is now separate motif squares everywhere; Andean wedding, envoy and honour uniform.
- Cities: **A- / A** — Regions now differ: green Kitu, adobe Chimú-style Rimaq, Aymara chullpas at Chukiwitu.
- Maps: **A- / A-** — Pacific-centred; North America colonised as Alleghania and Rupert's Land; regional Andes map added.
- Vehicles: **A- / A-** — Tocapu liveries, visible rack rail, five-hull freighter; gondola panel re-rendered without the gold pyramid.
- Food: **A- / A** — Coca in the storehouse, barefoot chuño trampling, no tomatoes; night grill restored.

### Maya
- Anchor: **A- / A** — Street level, turquoise and red banded pillars, the capital's own sacred zone, low cenote, no text.
- Architecture: **A- / A-** — Drought now consistent (low cenotes, dry forest); the library is a monumental corbel hall; timelines are living painted buildings.
- Wardrobe: **A / A** — Turquoise Maya blue replaces cobalt; no lace, roses or Greek key; K'iche' highland looks throughout.
- Cities: **A- / A-** — Flat horizon, low cenote, Nojpetén corbel arches only.
- Maps: **A- / A** — North America colonised as Columbia and Upper Canada, with Québec; regional League map restyled.
- Vehicles: **A- / A** — Stepped-triangle liveries, hydrofoil on foils, festival canoe pods under the waterline.
- Food: **A- / A** — Earth-pit pib, horizontal log hives, cacao in painted gourds, no bananas.

### Haudenosaunee
- Anchor: **A- / A-** — Clan mother velvet, celestial placket coats, ribbon tunics, skywalker; no text.
- Architecture: **A- / A** — No signs, flags or wrong-nation names; barrel roofs; the 1870s station and 1900s bridge recast; the AI review is a wampum wall.
- Wardrobe: **A / A** — Everyday and occasions as approved; trainer swoosh removed from the timeline.
- Cities: **A- / A-** — Tkaronto a single sandbar spit with no Toronto skyline; barrel-roofed halls at Ganondagan and Onguiaahra.
- Maps: **A- / A** — Successor states named (New England, Québec); the Petun added; regional map restyled.
- Vehicles: **A / A** — Pine emblem only, no lettering; the portage hydrofoil now rides on real T-foils.
- Food: **A / A-** — Tiny wild strawberries, cornbread with beans inside, ribbonwork textiles.

Doc sections with the same content were appended to the Claude Docs 'Expert review' tab on 13, 23 and 24 Oct.
## Round r19-r25 (24-25 Oct 2026, Claude Code)
- qa2 Mexica: 0 critical / 1 major / 23 minor; Maya: 0 / 1 / 6. Urban-scale review: scale scores Mexica 2.7, Inca 2.3, Maya 2.4, Haudenosaunee 2.0 (cities read too small in wide shots; cause: prompts asked for towers/people on terraces with no extent).
- Fix: scale rule in every city prompt; 12 new scale shots (dusk, rush hour, infrastructure per world), 19 city/context panel re-renders, 12 QA-fix panels. QA3: Mexica 0/1/1, Inca 0/1/4, Haudenosaunee 0/2/4, Maya 0/0/6; majors fixed by retouch or re-render (Inca infra v2, Haudenosaunee infra v2).
- Not yet done: expert-panel re-grade of the changed images; Docs connector tab not updated (paste this section into the Expert review tab).

## Expert re-grade and fix pass r26-r29 (25 Oct 2026)
- Grades: Mexica cities B/A- (Templo Mayor canon fail) -> re-render; Inca cities B+/A-, arch_t2 B+/A-, context A-/B+; Maya arch_t2 B+/A- (banner poles read as flags), context A-/B+; Haudenosaunee cities A-/A- (p3, p5 foreground crowds). Scale shots A to A- everywhere.
- All flagged panels re-rendered, pasted and published (Bible v20). Not yet QA'd after the paste.

## QA4 to wave 6 (25-31 Oct 2026, Claude Code; Bible v21 to v63)
- QA4/QA5 (r30-r37): every pasted panel through forensic image QA; Mexica dusk, Inca 1950s/1990s, Maya 1930s crosses fixed. Maps: Mexica southern states split, Haud fur-trade posts.
- New content, each QA'd 2-3 rounds: script and signage boards in code; AI/devices, religion/calendar, governance, economy, interiors grids; encyclopedia atlas chapters (from above, districts, people, day/night, transport, seasons, tourists); health, rural, defence, leisure; geopolitics, digital life, public display; 40 wardrobe variation sheets; code-drawn city fact boards; factbooks, timelines, story engines.
- Expert roster added 25 Oct (domain QA plus a world expert who adjudicates) and two guardians (presentation, believability).
- Fix waves r141 to r144: believability (Sonnet guardians) Mexica 6.5 -> 7.9, Inca 6.5 -> 7.4, Maya 6.5 -> 7.6, Haud 7.0 -> 8.3. Laurent's catches fixed: rails missing under inclines, a maglev door onto no platform, a duplicated grid.
- Opus second opinion (26 Oct evening): Opus reviewers checked every cell and scored Mexica 6.0, Inca 5.5, Maya 5.4, Haud 5.5. Blockers the Sonnet passes missed: train doors with no platform, Toronto's CN Tower, a Gothic church, an Aztec Sun Stone in the Maya world, turtle plaques on 27+ Haud vehicles, one generic photo reused in four Inca grids, captions contradicting images, full cenotes in the drought year. Root causes fixed in tooling (prompt header cut before the variation rules, a turtle-plaque line in the Haud header, reused scenes, pyramid boilerplate). Caption and text fixes published in v63.
- Wave 6 (r145): 401 jobs (Mexica 85, Inca 98, Maya 123, Haud 95; 47 blockers) built and pre-flighted 31 Oct; renders on 1 Nov when the Krea limit resets. Judgment agents now run on Opus.

## 1 Nov 2026 — site round 2: usability, UX/UI and content testing
- Usability (6 simulated users, reviews/ux_user_tests_r2.md): 24 tasks, 19 success, 4 partial, 1 fail (contact; now fixed). Round 1 was 12/7/3 of 22.
- UX/UI expert panel (reviews/ux_expert_review_r2.md): 6.5/10 overall (IA 7.5, visual 6, images 6, interaction 8, responsive 7, accessibility 9, performance 7.5, leftovers 3). P0 production layer and P1 list fixed the same day.
- Content tests (reviews/content_test_mexica_inca.md, content_test_maya_haud.md): reader/editor/historian Mexica 6/6/7, Inca 6/6/6, Maya 6/6/7, Haudenosaunee 7/6/7. 71 text patches applied; world-expert rulings for all open contradictions (docs/canon/<world>.md "Rulings, 1 Nov 2026"); glossaries 57 -> 159 terms.
- Fixed: grades replaced by "queued for regeneration" notes and a linked queue per civilisation; no tool names anywhere; How it is made; licence and contact; first plate before key facts; contents page opens on the city image; web images without burned-in labels; 44 drawn plates/maps without file paths; 12 stale maps redrawn and atlas re-exported; lighter fonts; phone menu, search page, plate page, atlas defaults.
- Image notes for the next render wave: docs/15-render-backlog.md, "Content test image notes".

## 10 Nov 2026: reader rounds 2-4, plate checks, queue check (no renders)
- Reader round, three simulated readers aged 15-23 per civilisation, whole civilisation on a phone: Cemanahuac
  (30 text fixes, 86 captions, 18 labels), the Maya League (51, 81, 16), the Longhouse Confederacy (28, 61, 20).
  Main findings: captions that contradicted pictures; the one-line idea of each world not explained early; long runs
  with no picture (overview factbook, dress); notes for makers left in reader text; our-world leaks in pictures.
- Pictures against canon (world experts, cell by cell): Mexica 144 faulty cells, 141 already queued; Maya 73, 71;
  Haudenosaunee 113, 107; Inca 58 checked, 47 queued correctly. 23 new jobs in wave 10, 12 older jobs replaced.
- Historical figures plates: all four passed their world expert after corrections (see docs/02, 10 Nov).
- Site round: 16 fixes verified on phone and desktop screenshots; build and link check pass.
- Open for real advisers: lacrosse by gender, Sky Woman, wampum shown, Tadodaho wording (Haudenosaunee); invented Nahuatl
  names and the new place names (Nahua); modern Yucatec spelling and the dress plates of living peoples (Maya).
