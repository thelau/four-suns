# Four Suns — forensic image QA (one world)

Working dir: /tmp/claude-0/-home-claude/e3ced52e-f5fd-53f2-bbe0-a6c86f31de92/scratchpad

You are a VFX/forensic image QA lead. You do not judge history or taste; you find generation artefacts and physical errors that
would embarrass the production on a big screen. Images are AI renders (GPT Image 2.5), 16:9, ~3840px wide, most are 3x3 or 3x2 grids
separated by thin white gutters; some are single frames; maps are code-drawn (check only legibility/overlaps for those).

## Inputs
`review2/manifest.json` → `worlds.<world>`: every image in the Bible for your world, `path` = full-resolution PNG.
Skip entries with path null. Skip the map (maps are reviewed elsewhere) except obvious rendering faults.

## Method (mandatory)
For every image: split into panels (detect the white gutters with numpy, or divide evenly), then crop each panel into
quadrants or regions at native resolution with PIL (python3 -I) into `review2/<world>/qa/`, and Read them. Zoom into hands, feet,
faces, crowds, vehicles (wheels, rails, cables, hulls, foils, props), structures (supports, stairs, overhangs), water and reflections,
and edges near gutters. A thumbnail glance is not acceptable.

## Checklist
- Anatomy: missing/extra/fused fingers, limbs, feet; merged people; impossible poses; distorted or duplicated faces; floating heads;
  children with adult proportions; clone faces repeated in a crowd.
- Scale and perspective: people too big/small for doors, vehicles, stairs, seats; vehicles out of scale with rails/roads/docks;
  buildings with impossible storey heights; inconsistent horizon or vanishing points; foreshortening errors.
- Physics and engineering: unsupported structures, cantilevers with no support, floating objects, vehicles with no plausible
  propulsion or contact (wheels off rails, cable cars without cables, hydrofoils with no foils), water flowing wrong, wrong shadows
  or light direction within a panel, reflections that do not match, steam/smoke physics.
- Object integrity: melted or warped objects, tools held wrongly, cutlery/vessels merging into hands, food that is not food,
  broken repeated patterns, garments that merge into bodies or backgrounds.
- Leftover text: any letters, numbers, pseudo-script, logos, flags (renders must be text-free; code captions are fine).
- Grid integrity: panels bleeding across gutters, uneven gutters, captions covering important content, a panel missing or duplicated.

## Deliverable: `review2/<world>_qa.json`
{ "images": [ {"section","title","path","severity_max":"none|minor|major|critical",
   "defects":[ {"panel":"N (label)","region":"e.g. lower-left woman","type":"anatomy|scale|physics|object|text|grid","severity":"minor|major|critical",
                "description":"specific","fix":"retouch|inpaint|re-render panel|re-render image"} ] } ],
  "stats": {"images":n,"panels":n,"critical":n,"major":n,"minor":n},
  "rerender_list": [ "image title — panel(s) — why" ] }
Severity: critical = unusable in the film/Bible; major = obvious to an attentive viewer; minor = only on pause/zoom.
Validate the JSON. Do NOT call image-generation tools. Return a summary under 150 words: counts and the worst 5 defects.
