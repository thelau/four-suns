#!/usr/bin/env python3
"""r158 (18 Nov 2026, Mexica keeper): the three r157 retries (reviews/qa_r157_mexica_rulings.json). Built from
work/r157/build.py: build the jobs with work/fixjobs_tool.py
(one OUT per wave), then apply the photographer-style head (docs/08 r155: never "hyper-realistic") and a per-job NEVER
line (r155: keep "stepped" out of the NEVER line; nouns that fit the frame), and merge in Laurent's order into
work/r158/jobs.json. Scenes and reference flags live in the registers (work/r158/scenes_mexica.py)."""
import json, os, subprocess, sys
os.chdir('/Users/laurentthevenet/Documents/four-suns')

ORDER = [('r146', 'lake_water', 1), ('r145', 'display_2', 8), ('r147', 'atlas_defence', 2)]
NEVER = {
 'atlas_defence_2': "text, badges, patches, flags, aimed weapons, brimmed hats, Greek key, brick, squat cube or windowless towers, detached houses, wedding-cake or chimney-thin towers, spired or domed tops, glass slab towers, lattice pylons, orange or pink sky",
 'lake_water_1': "text, logos, flags, printed backs, brick, arches, balconies, drooping trees, surf, painted friezes on walls, wedding-cake or chimney-thin towers, spired or domed tops, glass slab towers, lattice pylons, hydrofoils",
 'display_2_8': "text, banners, placards, signs, flags, brimmed hats, Greek key, brick, arches, balconies, towers, waist sashes, wide sleeves, long canes, sepia",
}
OLD_HEAD = "Hyper-realistic documentary photograph, one single 16:9 frame, no caption. Natural light, true colour, ARRI Alexa 35 look. The Mexica Federation 2035."
NEW_HEAD = "One single 16:9 photograph, no caption. The Mexica Federation, 2035."
OLD_TAIL_START = " ONE single continuous photograph of one scene, never a collage. NO TEXT RULE: no letters, numbers, glyphs, logos or flags. NEVER: "

waves = {}
for wave, img, p in ORDER:
    waves.setdefault(wave, []).append(f'{img}_p{p}')
built = {}
for wave, keys in waves.items():
    out = f'work/r158_mexica_{wave}'
    env = dict(os.environ, WAVE=wave, KEYS=','.join(keys), OUT=out)
    r = subprocess.run([sys.executable, 'work/fixjobs_tool.py', 'build', 'mexica'], env=env, capture_output=True, text=True)
    print(r.stdout.strip(), r.stderr.strip()[-300:])
    for j in json.load(open(out + '/jobs.json')):
        built[j['key']] = j

J = []
for wave, img, p in ORDER:
    j = built[f'fj_mexica_{img}_{p}']
    pr = j['input']['prompt']
    assert pr.startswith(OLD_HEAD), j['key']
    pr = NEW_HEAD + pr[len(OLD_HEAD):]
    i = pr.index(OLD_TAIL_START)
    pr = pr[:i] + " ONE single continuous photograph of one scene, never a collage. NEVER: " + NEVER[f'{img}_{p}'] + "."
    assert 'yper-real' not in pr and 'stepped or tiered' not in pr
    j['input']['prompt'] = pr
    j['input'].update(aspect_ratio='16:9', resolution='4K', quality='max', background='opaque')
    j['model'] = 'openai/gpt-image-2.6-flare'
    J.append(j)
    print(j['key'], len(pr), j['input']['image_urls'])
json.dump(J, open('work/r158/jobs.json', 'w'), indent=1, ensure_ascii=False)
print(len(J), 'jobs in work/r158/jobs.json')
