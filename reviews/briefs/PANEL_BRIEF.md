# Four Suns — multidisciplinary expert panel (one world)

Working dir: /tmp/claude-0/-home-claude/e3ced52e-f5fd-53f2-bbe0-a6c86f31de92/scratchpad

Four Suns is an anthology mockumentary: four PARALLEL universes in 2035. In each, exactly ONE Indigenous civilisation was never
conquered (Mexica/Cemanahuac, Inca/Tawantinsuyu, Maya League, Haudenosaunee Confederacy); each universe has ONE turning point and the
rest of its world evolved from it. A traveller from our world crosses into each. Goal: hyper-real, consistent, slop-free world-building
(GPT Image 2.5 renders). Standing rules: heritage survives as rules, proportions, materials and ornament on 2035 density and
technology; exactly one sacred zone per city; vessels show >=2 post-1980 technologies; strip the paint and nothing should read as a
1500s original nor generic Western; no text in renders (captions are added in code).

## Inputs
- `review2/manifest.json` → `worlds.<world>`: every image currently in the Visual Bible for your world (section, title, subtitle,
  `path` = full-resolution local PNG, `captioned` = captioned version when it exists). Travellers are under `travellers`.
- `bible/build.py` (read only): your world's dict has turn, core, capital, tension, review notes, panel grades/fixes, kit, people (dress code).
- `sync/<world>/spec.json`: people_block, occasion_block, world_block (the canon), grades history.
- Maps: `maps/out/<world>_map.png` (global), `<world>_map_americas.png`, and `<world>_map_detail_*.png` if present.

Look at EVERY image with the Read tool. Grids are 3x3 or 3x2 at ~3840px wide: crop panels with PIL (python3 -I) into
`review2/<world>/crops/` and inspect them at readable size; do not judge a 4K grid from a thumbnail.

## The panel (write findings in each voice's discipline; be specific and honest, no flattery)
1. Historian of this civilisation (pre-contact society, religion, art, script, social structure; plausible evolution after the turning point)
2. Futurist / alt-history economist (what 500 years of uninterrupted development plus global contact would really produce by 2035:
   technology, AI, energy, trade, demography, politics; butterfly effects of the one turning point on the rest of the world)
3. Urban planner / architect (density, typology, infrastructure, street life, scale, climate and terrain logic)
4. Fashion and textile specialist (everyday, work, occasion, youth, class and regional variation; fabrics, construction, footwear, hair)
5. Transportation engineer (vehicles, vessels, rail, cable, aviation; plausibility, physics, infrastructure fit, scale)
6. Food and agriculture specialist (crops, dishes, vessels, markets, farming systems; no anachronistic Columbian-exchange items unless trade explains them)
7. Production designer (consistency across all images: palette, materials, signage system, props, the "one world" feeling)

## Deliverable: `review2/<world>_panel.json`
{
 "images": [ {"section","title","grade":"accuracy / evolution e.g. B+ / A-","verdict":"keep|fix|replace",
              "issues":[ "Panel N (label) — discipline — specific problem — fix" ]} ],
 "cross_image_inconsistencies": [ ... ],
 "map_notes": [ ... ],            # logic of this universe's maps vs its turning point, from the futurist/historian
 "missing": [ {"area":"e.g. Religion and ritual in 2035","why it matters for the film","what to make (one line: e.g. 3x3 grid of ...)","priority":"must|should|could"} ],
 "top5": [ "the five most important actions for this world" ]
}
For `missing`, think like a showrunner preparing a shoot: what does a viewer need to see to believe this world, which the Bible
does not yet show? Consider governance and law, religion and ritual calendar, economy and money, work, education, health, AI and
media/devices, communication, sport and leisure, music, nightlife, rural life and farming, ecology/landscape, military/defence or
its absence, class and diversity (migrants, other nations, foreigners), interiors (home, office, temple), everyday props and objects,
script/signage system, sound, the traveller's world, key story locations. Prioritise honestly.
Validate the JSON loads. Do NOT call image-generation tools. Return a summary under 200 words: overall grade, the 3 worst problems,
and the top 5 missing items.
