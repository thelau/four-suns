# Grade the fix-pass renders (r14) — one world

Working dir: /tmp/claude-0/-home-claude/e3ced52e-f5fd-53f2-bbe0-a6c86f31de92/scratchpad
- r14/map.txt: "<key> <image-id>" for your world (prefix mex_/inc_/may_/hau_). Full renders renders/<image-id>.png, previews r14/<key>.jpg.
- r14/jobs_all.json: the exact inputs submitted (prompt + image_urls).
- sync/<world>/fixpass.json: what each job was meant to fix; review2/<world>_panel.json and review2/<world>_qa.json: the issues found before.

For EACH r14 render of your world: crop every panel at native resolution with PIL (python3 -I) into review2/<world>/r14/ and Read them.
Judge (a) whether every issue it was meant to fix is fixed, (b) canon: people from the wardrobe sheet, ornament from the ornament
sheet (no Greek key), palette, architecture grammar, (c) any new problem, including obvious generation defects (hands, faces,
clones, physics, scale, text/pseudo-text). Compare with the image it replaces and say which is better.
Verdicts: APPROVED (use it), APPROVED WITH PATCH (name the exact panel swap from an older render, or a small retouch with
coordinates), or NEEDS RE-RENDER (write the corrected prompt; <= 3,200 chars).
Write sync/<world>/grades_r14.json: {"<key>": {"grade":"accuracy / evolution","verdict","better_than_old":true|false,"notes":[...],
"patch":null|{...},"prompt_r15":null|"..."}}. Validate JSON.
Return a compact table (key, grade, verdict) and under 80 words of summary.
