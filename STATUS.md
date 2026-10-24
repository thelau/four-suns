# STATUS — 24 Oct 2026, 23:30 SGT (handover from the claude.ai session)

The Visual Bible is published as **version 12**. All four worlds sit at A- or better on almost every layer after the 19–24 Oct
full review + fix pass. This file says exactly what is done, what is paused, and what to do next, in order.

## 1. Done — do NOT redo
- **Canon per world** locked and corrected by expert panels (docs/canon/<world>.md): dress code (people_block), occasion
  dress, world grammar, ornament sheet (code-drawn, verified not a Greek key), canon changes (e.g. Templo Mayor TWO stairs,
  turquoise Maya blue, matte bronze never gold for Inca, Maya round Postclassic columns allowed / classical capitals and
  Roman arches banned, drought everywhere in the Maya world).
- **Every Bible image re-rendered or patched** in the fix pass (rounds r14–r18). Current sources: renders/manifest.json →
  current_bible, and the table in each docs/canon/<world>.md. All current images, incl. patched grids: renders/current/<world>/<slot>.jpg (+ _captioned.jpg).
- **Wardrobe sync** (13 Oct): all people follow the wardrobe sheets; the everyday sheet is the master reference.
- **Maps**: every world has a global map of its own universe + a regional map (bible/maps). Logic fixed: successor states
  instead of 2035 "colonies"; Inca and Maya North America colonised; one China colour (vermilion). Names decided 24 Oct:
  Sultanate of Maynila (Mexica universe), New England (Haudenosaunee), Alleghania + Rupert's Land (Inca), Columbia +
  Upper Canada (Maya). No name repeats across universes.
- **Bible structure** identical across the four worlds; Travellers tab separate; "Still to make" lists per world.
- **Haudenosaunee fresh QA (qa2)** done and its major defects fixed on 24 Oct (gate runner now carries wampum instead of a
  scalp-like object, riveters' anatomy, lacrosse two sticks, hydrofoil foils, ferry pilot logo cap).
- **Inca fresh QA (qa2)** done — findings NOT yet fixed (see 2b).

## 2. In progress / paused (resume these first)
a) **Fresh forensic QA (qa2) for Mexica and Maya** — interrupted twice by usage limits; no results file was written.
   Re-run with the `image-qa` agent (Sonnet), one world at a time, on the images listed in reviews/qa2_manifest.json
   ("mexica": 13 images, "maya": 12); paths point at renders/current/<world>/<slot>.jpg (full 4K, uncaptioned).
   Output: reviews/<world>_qa2.json (same format as inca_qa2.json).
b) **Inca qa2 fixes (open)**, from reviews/inca_qa2.json:
   - (QA reviewed the r14 Krea originals renders/<id>.png; for arch_t1, arch_t2 and cities those ARE the current Bible
     images, identical to renders/current/inca/<slot>.jpg.)
   - Posterisation/colour banding: architecture timeline 1 panels 1–2, timeline 2 panels 1, 2, 7, 8, and the whole cities
     grid. NOTE: these are straight r14 renders, not pastes; Claude's own look found the banding mild (crushed midtones,
     over-sharpened). Re-render cities as a whole (it also needs the urban-scale fix) and the timeline panels as single
     panels (prompts: write from canon/inca/fixpass.json jobs arch_t1/arch_t2 + labels).
   - Architecture 2035 panel 5 (market hall): letter-like glyphs on a vendor's cap and chest → single-panel re-render or
     tiny inpaint.
c) **Urban-scale review** (Laurent, 24 Oct: "some of the cities don't feel large… not just the size but the urban aspect")
   — the review agent was cut off before writing results. Re-run with the `urban-scale` agent on every city image
   (anchor, cities, 2035 in context, 2035 by building type, 2035 panels of timeline 2, Mexica key frame). It scores
   scale/urbanity/shot design, proposes 2–3 "scale shots" per world (high establishing dusk view, rush-hour street canyon,
   infrastructure shot) and single-panel re-renders, and a scale rule for all future city prompts. Stated sizes:
   Tenochtitlan ~30 M, Ichkaansiho' ~6 M, Qosqo ~4 M, Onondaga = capital of a confederacy but capped at 3–5 storeys.
d) **Haudenosaunee qa2 minor nits** (optional): pseudo-letter balcony bands (arch35 panel 1), letter-like beaded frieze
   (arch35 panel 5), wardrobe timeline 2 is softer than other sheets.

## 3. Open decisions for Laurent (ask ONE at a time, in this order, each with a recommendation; none blocks §4)
- Mexica universe map: split "Brazil and Southern Republics" into named states (map panel can propose).
- Haudenosaunee universe map: fur-trade posts on the Pacific coast and Hudson Bay — yes/no.
- (Later) which world becomes the pilot episode; real Indigenous advisers (planned, not started).

## 4. Next actions, in order
1. Re-run Mexica qa2, then Maya qa2 (2a). Fix critical/major defects by single-panel re-render (krea-renderer agent + scripts/fetch_results.py +
   scripts/assemble.py), not by large retouches.
2. Run the urban-scale review (2c); render its scale shots and panel re-renders; add the scale rule to
   docs/03-production-rules.md and to every canon file's world grammar.
3. Fix Inca qa2 items (2b) together with the Inca cities scale re-render.
4. Re-grade every changed image with the world's `expert-panel` agent (brief: reviews/briefs/GRADE_R14.md), then a final
   `image-qa` pass on the changed images only.
5. Rebuild + republish the Visual Bible (/bible), append a dated section to the doc's Expert review tab
   (or docs/05-review-history.md), report to Laurent: grades, what is production-ready, what is still open.
6. Then start the **must-haves** (docs/07-roadmap.md), in this order because later items depend on earlier ones:
   a. Script & signage board per world, built IN CODE (glyph blocks / tocapu + quipu / Maya glyph blocks / wampum + clan
      symbols), so text never comes from the renderer; wayfinding examples composited onto renders.
   b. Traveller sheets for Inca, Maya, Haudenosaunee (Mexica's Ximena exists) + a crossing key frame per world.
   c. The world centrepiece: Mexica — religion & calendar in 2035 (what replaced sacrifice); Inca — the Great Quipu
      (AI ledger); Maya — the library of codices; Haudenosaunee — the Grand Council in session.
   d. AI/devices/media grid per world (the central tension made visible); governance & law; religion & ritual calendar.
   e. Should-haves: interiors, economy & money, rural life & ecology, foreigners & diversity, health, sport & music, defence.
   f. Mexica "night anchor in layered architecture" (kit item still open).

## 5. Known small nits (accepted for now, fix opportunistically)
Mexica: mosaic-bright facades and thin hip belts in the street grid; slightly ornate summit temple in vehicles.
Inca: 1950s envoy reads as a Western overcoat; slightly tiered 2035 towers in architecture timeline 2; junk-style batten sails at Rimaq (kept as China trade).
Maya: heat capes slightly crochet-like; ballgame ball should be dark solid rubber in the everyday sheet.
Haudenosaunee: wardrobe timeline 1 has letter-like squiggles on three cuffs/hems (inpaint attempt smeared, reverted); gustoweh silver band not visible.

## 6. Publishing the Visual Bible
- bible/four-suns-visual-bible.html in this repo == published version 12 (rebuilt from the same data on 24 Oct).
- To update in place you need an Artifact tool (claude.ai / Claude app sessions have it): read the live artifact first
  (action "read", url below), then publish file_path=bible/four-suns-visual-bible.html with url=<artifact url> and
  files = every bible/maps/*.jpg and bible/full/*.jpg as "maps/<name>" and "full/<name>". Without that tool: rebuild
  locally and tell Laurent; he can ask a claude.ai session to publish, or open the HTML directly (fully self-contained
  except the map and full-res links).

## 7. Accounts and services
- Krea workspace (Enterprise, Publicis). Laurent is a workspace admin; his member monthly compute cap was raised on 19 Oct.
  Rendering goes ONLY through the Krea MCP (OAuth, workspace compute): `krea-renderer` agent + `scripts/fetch_results.py`.
  `scripts/krea_render.py` / KREA_API_TOKEN draw a separate API balance — never use them (docs/06-cost-and-tools.md).
- Visual Bible artifact: https://claude.ai/artifact/7JHkSgwNJEtGvPZkzMFvcL (private to Laurent).
- Doc: Claude Docs project 2c714825-4e53-4f20-adf9-d5e89aaed6d8, Expert review body node e9896e19-c185.
