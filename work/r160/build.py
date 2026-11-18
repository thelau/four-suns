#!/usr/bin/env python3
"""r160 (18 Nov 2026, Mexica keeper): the two r159 retries (reviews/qa_r159_mexica_rulings.json). Built from
work/r159/build.py: build the jobs with work/fixjobs_tool.py
(one OUT per wave), then apply the photographer-style head (docs/08 r155: never "hyper-realistic") and a per-job NEVER
line (r155: keep "stepped" out of the NEVER line; nouns that fit the frame), and merge in Laurent's order into
work/r160/jobs.json. Scenes and reference flags live in the registers (work/r160/scenes_mexica.py)."""
import json, os, subprocess, sys
os.chdir('/Users/laurentthevenet/Documents/four-suns')

ORDER = [('r146', 'lake_water', 1), ('r145', 'display_2', 8)]
NEVER = {
 'lake_water_1': "text, logos, flags, signs on posts, brick, arches, balconies, drooping trees, surf, narrow painted rowhouses, plain prefab panel blocks, peaked caps, churches, belfries, spires or domes on the skyline, chimney-thin towers, glass slab towers, lattice pylons",
 'display_2_8': "text, banners, placards, signs, flags, brimmed hats, Greek key, brick, arches, balconies, towers, crossed or overlapping jacket fronts, V-shaped collars, waist sashes, wide sleeves, walking sticks, long canes, pleated skirt-trousers, drumsticks, sepia",
}
OLD_HEAD = "Hyper-realistic documentary photograph, one single 16:9 frame, no caption. Natural light, true colour, ARRI Alexa 35 look. The Mexica Federation 2035."
NEW_HEAD = "One single 16:9 photograph, no caption. The Mexica Federation, 2035."
OLD_TAIL_START = " ONE single continuous photograph of one scene, never a collage. NO TEXT RULE: no letters, numbers, glyphs, logos or flags. NEVER: "

waves = {}
for wave, img, p in ORDER:
    waves.setdefault(wave, []).append(f'{img}_p{p}')
built = {}
for wave, keys in waves.items():
    out = f'work/r160_mexica_{wave}'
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
json.dump(J, open('work/r160/jobs.json', 'w'), indent=1, ensure_ascii=False)
print(len(J), 'jobs in work/r160/jobs.json')
