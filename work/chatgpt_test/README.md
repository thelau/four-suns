# ChatGPT test kit (12 Nov 2026)

Purpose: find out whether pictures made by hand in the ChatGPT app match the existing Four Suns pictures closely enough.
Three Cemanahuac jobs taken unchanged from the queue: one new city kit panel, two cell fixes (geo_1 panel 7, atlas_health panel 7).

For each folder, in a NEW chat:
1. Attach `reference_1.png` (and `reference_2.png` when present), in that order.
2. Paste the whole of `prompt.txt`.
3. Ask for a 16:9 landscape image at the largest size offered. One image per chat.
4. Save the result in the same folder as `result.png` (any image format is fine).

Then tell Claude: it compares each result with the grid it belongs to (a grid cell is 1280 x 720, so the app's size is enough).

## Results, 14 Nov 2026 (ChatGPT Go plan, 1672 x 941 each)
- 1 city kit tower: usable. Straight prism, flush dark base, white bands, sky garden, hook band, tanks and solar. About 20 storeys, not 30.
- 2 geo_1 panel 7: FAIL (Laurent): the train is a rounded stone-like pod and does not straddle its beam. People, platform, screen, jade line and towers are right. Retry with `prompt_v2.txt` and `reference_3.png` (train shape only) as a third attachment.
- 3 atlas_health panel 7: near pass. All four carriers, teacher, first-aid case, piers and towers as asked. One seated girl wears a braid; the bundle hangs from one pole, not two.
- Look: more muted and photographic than the older cells of the same grids, so a single pasted cell shows; whole new grids would not.

## Same three prompts on Krea, 14 Nov 2026 (work/r150_test; side by side in work/r150_test/compare_*.jpg, Krea on top)
- Tower: Krea also gives about 20 storeys, not 30 (slimmer block, thinner hook band). Both fail the count: a prompt problem.
- Train: Krea draws a proper metal and glass train on a visible beam and paired piers; its background towers are windowless slabs, one turquoise. ChatGPT: wrong train, right towers and platform.
- Drill: Krea has no braid, but the bundle also hangs from one pole, the navy jacket gained an ornament hem, and the towers are windowless blocks. ChatGPT: braid, right towers.
- Reading (Claude's own look, three samples): the two are of the same class; neither passed at A+ on first try. Laurent rules: 1 and 3 do not pass.
