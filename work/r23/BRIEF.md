# r23 assembly brief (one world per agent)
Goal: paste the new single-panel renders (rounds r21, r22; r20 for haudenosaunee arch_t2 p9) into the world's current Bible grids, caption, save.
Inputs
- work/r21/panels.json, work/r22/panels.json, work/r20 (key hau_arch_t2_p9, grid arch_t2 idx 9): key -> {world, grid, idx (1-BASED, row-major), aspect_ratio}. Image masters: renders/full/<id>.png, id from work/rNN/map.txt ("<key> <id>"). Scale shots (keys *_scale_dusk/rush/infra) are NOT pasted: copy them as renders/current/<world>/scale_dusk.jpg, scale_rush.jpg, scale_infra.jpg (4K JPEG q95, from the master).
- Base grids: renders/current/<world>/<slot>.jpg (uncaptioned 4K). Slot names = the `grid` field (cities, arch_t1, arch_t2, arch35, context, ...).
- Tools: scripts/assemble.py (read its docstring: ops insert/swap/inpaint; idx is 0-BASED, so idx-1; cell cover-crops, so 4:3 city panels fit 3x2 cells), scripts/caption.py (spec {key:{src,dst,rows,cols,labels}}; labels in canon/<world>/spec.json; macOS fonts fall back automatically). Grids are 3x3 except cities 3x2. Run python with `python3 -I` where it reads untrusted files.
Steps
1. Write work/r23/<world>/assemble.json and run it with outputs in work/r23/<world>/ (never overwrite renders/current yet).
2. Caption into work/r23/<world>/<slot>_captioned.jpg. If a panel's subject changed, update its label (Mexica arch_t1 panel 7 is now "1780s, Tlatelolco market hall"; check other changed subjects against the prompts in work/r2x/jobs.json).
3. Look at each changed grid ONCE at ~1600 px and at each pasted seam at native resolution: gutters straight and white, no offset, caption intact. Fix and redo if wrong.
4. When OK, copy the outputs over renders/current/<world>/<slot>.jpg and <slot>_captioned.jpg (git keeps the old versions). Do not touch bible/ or manifest.
5. Write work/r23/<world>/report.json: per slot, panels replaced (key, id), labels changed, seam check result, anything odd you noticed in the new panels (letters, logos, flags, anatomy).
Do not render anything and do not call Krea. Reply in 80 words or fewer.
