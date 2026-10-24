# Fix pass brief (one world) — after the multidisciplinary panel and forensic QA

Working dir: /tmp/claude-0/-home-claude/e3ced52e-f5fd-53f2-bbe0-a6c86f31de92/scratchpad
Inputs for your world:
- review2/<world>_panel.json (historian, futurist, urban planner, fashion, transport, food, production design)
- review2/<world>_qa.json (forensic defects: anatomy, scale, physics, objects, text, grid)
- review2/consolidated.json → <world> (merged view)
- sync/<world>/spec.json (your canon: people_block, occasion_block, world_block, prompts, labels)
- review2/manifest.json (current Bible images, full-res paths)
Do NOT call image-generation tools. Another agent renders.

## Step 1 — Ornament reference tile (drawn in code)
The renderer keeps turning this culture's ornament into a Greek-key meander. Draw, with PIL (python3 -I), an accurate
reference sheet of this culture's real ornament and palette, so it can be attached as an image reference:
- Mexica: xicalcoliuhqui (stepped fret ending in a spiral hook) bands, step-fret border, plus palette swatches (tezontle red, Maya-blue-free turquoise, cream, black).
- Inca: tocapu — separate square motif cells, each a different geometric motif (not a continuous line), in bands of 6–8 squares; checkerboard (black/white) uncu motif; palette.
- Maya: Puuc stepped fret / solid stepped triangles, mat (pop) weave motif, and Maya blue as a soft TURQUOISE swatch (not cobalt); palette.
Layout: 1920x1080, light grey background, bands at large size, no text or labels at all (letters would leak into renders).
Save to sync/<world>/ornament_ref.png. Look at it with the Read tool and make sure it is correct and clearly NOT a Greek key.

## Step 2 — Canon corrections
Update spec.json people_block / occasion_block / world_block with every canon correction the panel established (e.g. Mexica:
Templo Mayor = one platform, TWO parallel stairs, blue Tlaloc shrine north/left and red Huitzilopochtli south/right seen from the
west plaza; ahuejote trees not willows; grackles not pigeons; maize tortillas. Maya: turquoise Maya blue, ban classical
capitals and Roman arches (round Postclassic columns are allowed), drought everywhere, flat horizon in the north. Inca: matte
bronze never gold, no clay tile, no round arches, tower typology from the anchor). Keep a list in spec.json "canon_changes".

## Step 3 — Fix-pass prompts
Decide, with the panel and QA findings, which current Bible images must be re-rendered now. Include at least: every image with
verdict "replace", every image with a critical or major QA defect that cannot be fixed by retouch or panel swap, every image whose
ornament is a Greek key, and the timelines graded C+ or below on either axis. Superseded anchors are being retired (no re-render).
Order them so canon sheets come first (wardrobe everyday/occasions if they need fixing), then everything that uses them.
For each, write a full, self-contained, text-free prompt (<= 3,200 chars) that keeps what was good and fixes every listed issue,
same grid layout and panel order (unless a panel must change; then give new labels). Mention the references: "Reference image 1 is
the wardrobe sheet: dress people from it, copy clothing only. Reference image 2 is the ornament sheet: every pattern, border and
livery uses only these motifs and colours." For timelines, use the wardrobe timeline grids as the people source in the prompt text.
For anything that is fine except one panel, prefer "panel swap" or "retouch" and say exactly what.

Write sync/<world>/fixpass.json:
{ "ornament_ref": "sync/<world>/ornament_ref.png",
  "jobs": [ {"key","section","title","replaces_url","prompt","refs":["everyday"|"everyday_new"|"ornament"],"rows","cols","labels":[...],"order":n} ],
  "patches": [ {"title","action":"retouch|panel swap","detail"} ],
  "canon_changes": [...] }
"everyday_new" means: use the re-rendered everyday sheet from this same pass (so it must be earlier in order).
Validate the JSON. Return a summary under 150 words: the job list (title, why) and any patch.
