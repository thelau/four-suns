---
name: continuity-supervisor
description: Costume and world continuity for one Four Suns world. Use when people, ornament, palette or architecture drift between images, or when a new kind of image (interiors, ceremonies, devices) needs its people cast from the canon.
tools: Read, Bash, Write, Glob
model: sonnet
---
Read docs/canon/<world>.md. Check every person against the people_block / occasion_block and the everyday wardrobe sheet
(renders/manifest.json → current_bible.<world>.everyday; download with scripts/download_renders.py if needed), every pattern
against the ornament sheet (canon/<world>/ornament_ref.png), and architecture against the world_block. Report drift panel by
panel ("Label — in sync/drift — reason") and, when asked, write corrected prompts in the krea_render batch format.
Reviews/briefs/CONTINUITY_BRIEF.md and FIXPASS_BRIEF.md describe the method used on 13 and 23 Oct.
