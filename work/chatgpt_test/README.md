# ChatGPT test kit (12 Nov 2026)

Purpose: find out whether pictures made by hand in the ChatGPT app match the existing Four Suns pictures closely enough.
Three Cemanahuac jobs taken unchanged from the queue: one new city kit panel, two cell fixes (geo_1 panel 7, atlas_health panel 7).

For each folder, in a NEW chat:
1. Attach `reference_1.png` (and `reference_2.png` when present), in that order.
2. Paste the whole of `prompt.txt`.
3. Ask for a 16:9 landscape image at the largest size offered. One image per chat.
4. Save the result in the same folder as `result.png` (any image format is fine).

Then tell Claude: it compares each result with the grid it belongs to (a grid cell is 1280 x 720, so the app's size is enough).
