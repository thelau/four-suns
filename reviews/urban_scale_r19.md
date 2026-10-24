# Urban-scale review r19 (25 Oct 2026)

Full data: `reviews/urban_scale_r19.json`. Crops: `work/r19/urban/`. Generator: `work/r19/urban/build_urban.py`.
Scores are 1–5 for scale vs population / urbanity / shot design.

## Verdict
Street-level life is good everywhere: dense crowds, transit, markets. Scale fails in the wide shots. Capitals show a handful
of isolated towers with sky, water or forest between them, often behind onlookers on a terrace. Root cause: the city prompts
asked for "a few readable people on a terrace" and gave "towers" with no count or extent.

| World | Average scale | Weakest panels |
|---|---|---|
| Mexica (30 M) | 2.7 | cities 1 Tenochtitlan (1/2/3, reads like a lagoon resort); context 8 Templo Mayor plaza (empty, posed); arch_t2 9; arch35 1 |
| Inca (4 M) | 2.3 | cities grid (medieval hill towns, castle keeps, onlookers); arch_t2 9 (onlookers fill 40% of the frame); context 2 |
| Maya (6 M) | 2.4 | cities 5 Q'umarkaj (1/1/1); arch35 9 night (1/1/2); cities 1; arch35 7. arch_t2 9 is the best Maya canyon (4/4/4) |
| Haudenosaunee | 2.0 | arch_t2 9 (1/2/1); cities 1 and 4; arch35 3 and 1. The city reads as one row of halls, a town of about 20k |

## QA found while zooming
- Haudenosaunee arch_t2 9: the gable band is a beaded **skyscraper skyline**, which is the retired motif. Re-render.
- Maya arch_t2 9: a diesel-style truck with **pseudo-lettering** on its grille and plate. Re-render with electric tricycle taxis only.

## Proposed renders (prompts are in the JSON, each under 3,000 characters, refs = wardrobe sheet + ornament sheet)
- **12 scale shots**, 3 per world: a high establishing view at dusk, a rush-hour 200mm street canyon, and an infrastructure aerial.
- **20 single-panel re-renders**, 5 per world. Inca cities: re-render panels 1–3 first, then 4–5 if they still look like villages.

## Scale rule
Every city prompt gets the universal line plus the world's own line (`<world>.rule` in the JSON): state the population,
show fabric unbroken to the horizon into haze, at least 3 depth layers and 3 infrastructure layers, and rush-hour crowds.
People stay under 1/5 of the frame height and are never placed in front of the city view. Never a lone building against
empty land, water or sky. Haudenosaunee: scale comes from extent and repetition (dozens of parallel barrel-roof rows),
never from height. Paste the rule into docs/03-production-rules.md and every canon world_block.
