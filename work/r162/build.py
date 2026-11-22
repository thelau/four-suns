#!/usr/bin/env python3
"""r162 (22 Nov 2026, Cemanahuac retries, GPT Image 2.6): the five r161 jobs again, from the Mexica expert's rewritten
scenes (r162_note) in reviews/fixjobs_r145/r146/r147_mexica.json, with the new core block (no train line, new tower
line). Built from work/r160/build.py: work/fixjobs_tool.py builds each wave (KEYS, OUT; it now writes the head
"One single 16:9 photograph, no caption." itself), then this script sets a per-job NEVER line (docs/08 r155: never
'stepped' in the NEVER line, never 'hyper-realistic'; nouns that fit the frame), keeps exactly one NO TEXT sentence,
and merges the jobs in the agreed order into work/r162/jobs.json.

lake_water p1 is tried twice with the same scene and the same NEVER line:
  _a  no references (as the register says)
  _b  plus the code-drawn layout work/r162/lock_layout.png as the LAST reference (local path, the renderer uploads it)
Both drop the 'ONE single continuous photograph ... never a collage.' sentence and use the short NO TEXT sentence so
that _b, with its layout sentence, stays within 3,000 characters with the expert's scene word for word."""
import copy, json, os, re, subprocess, sys
os.chdir('/Users/laurentthevenet/Documents/four-suns')
OUTDIR = 'work/r162'
MODEL = 'openai/gpt-image-2.6-flare'
LIMIT = 3000

# (wave, image, panel, suffix, extra) in Laurent's order
ORDER = [('r146', 'lake_water', 1, '_a', {}),
         ('r146', 'lake_water', 1, '_b', {'refs_last': ['work/r162/lock_layout.png']}),
         ('r145', 'atlas_districts', 5, '', {}),
         ('r145', 'atlas_health', 7, '', {}),
         ('r147', 'arch_t1', 2, '', {}),
         ('r147', 'arch_t1', 3, '', {})]

LAYOUT = 'The last reference image is a layout of masses and heights only; paint it as a real photograph, never copy its look.'

# r160 line + r161_note swaps ('peaked caps' -> kiosks/posters, 'single towers spread evenly') + r161 ruling (grey slabs,
# 'none grey' -> slab towers), cut to fit _b within 3,000 characters: 'text' is left to the NO TEXT sentence and 'low
# houses' to the scene ('no low houses', 'at the same height')
NEVER = {
 'lake_water_1': "posters, brick, arches, spires, domes, slab towers, single towers spread evenly",
 'atlas_districts_5': "text, logos, masts, lattice cranes, trains, viaducts, staffs, brick, windowless or chimney-thin towers, glass slab towers",
 'atlas_health_7': "text, logos, badges, trains, viaducts, spires, round columns, brick, crossed V collars, windowless or chimney-thin towers, glass slab towers",
 'arch_t1_2': "text, logos, flags, brimmed hats, Greek key, brick, horses, cattle, carts, sails, spears, fringed shawls, braids, laced-up sandals, posed line-ups",
 'arch_t1_3': "text, logos, flags, brimmed hats, Greek key, brick, cypress trees, round columns, picture frames, book covers, fringed shawls, braids, laced-up sandals, posed line-ups",
}
TOOL_TAIL = " ONE single continuous photograph of one scene, never a collage. NO TEXT RULE: no letters, numbers, glyphs, logos or flags. NEVER: "
COLLAGE = " ONE single continuous photograph of one scene, never a collage."
NOTEXT_LONG = "NO TEXT RULE: no letters, numbers, glyphs, logos or flags; signs and screens are plain glowing panels."
NOTEXT_SHORT = "NO TEXT RULE: no letters, numbers, glyphs, logos or flags."

waves = {}
for wave, img, p, _, _ in ORDER:
    k = f'{img}_p{p}'
    if k not in waves.setdefault(wave, []): waves[wave].append(k)
built = {}
for wave, keys in waves.items():
    out = f'work/r162_mexica_{wave}'
    env = dict(os.environ, WAVE=wave, KEYS=','.join(keys), OUT=out)
    r = subprocess.run([sys.executable, 'work/fixjobs_tool.py', 'build', 'mexica'], env=env, capture_output=True, text=True)
    print(r.stdout.strip(), r.stderr.strip()[-300:])
    for j in json.load(open(out + '/jobs.json')):
        built[j['key']] = j

J = []
for wave, img, p, suf, extra in ORDER:
    j = copy.deepcopy(built[f'fj_mexica_{img}_{p}'])
    j['key'] = f'fj_mexica_{img}_{p}{suf}'
    pr = j['input']['prompt']
    assert pr.startswith('One single 16:9 photograph, no caption. '), j['key']
    assert pr.count(TOOL_TAIL) == 1, j['key']
    i = pr.index(TOOL_TAIL)
    body = pr[:i]
    if img == 'lake_water':
        # short NO TEXT sentence (as in r161) and no collage sentence: room for the layout sentence in _b
        body = body.replace(NOTEXT_LONG, NOTEXT_SHORT, 1)
        if extra.get('refs_last'):
            body = body.replace(' SCENE: ', ' ' + LAYOUT + ' SCENE: ', 1)
        pr = body + " NEVER: " + NEVER[f'{img}_{p}'] + "."
    else:
        if img == 'arch_t1':
            # historical frames keep the short NO TEXT sentence (r161 tail): 'signs and screens are plain glowing
            # panels' has no place in the 1580s/1600s
            body = body.replace(NOTEXT_LONG, NOTEXT_SHORT, 1)
        pr = body + COLLAGE + " NEVER: " + NEVER[f'{img}_{p}'] + "."
    for rp in extra.get('refs_last') or []:
        j['input']['image_urls'].append(rp)
    j['input']['prompt'] = pr
    j['input'].update(aspect_ratio='16:9', resolution='4K', quality='max', background='opaque')
    j['model'] = MODEL
    J.append(j)

# checks
keys = [j['key'] for j in J]
assert len(keys) == len(set(keys)), 'duplicate keys'
for j in J:
    pr = j['input']['prompt']
    assert re.fullmatch(r'fj_mexica_[a-z0-9_]+_\d+(_a|_b)?', j['key']), j['key']
    assert len(pr) <= LIMIT, (j['key'], len(pr))
    assert pr.count('NO TEXT') == 1, (j['key'], pr.count('NO TEXT'))
    assert 'yper-real' not in pr and 'Alexa' not in pr, j['key']
    never = pr[pr.rindex('NEVER: '):]
    assert 'stepped' not in never and 'tiered' not in never, j['key']
    assert 'Trains straddle' not in pr, j['key']  # old core train line
    if j['key'].startswith('fj_mexica_lake_water'):
        assert 'near steel gates stand CLOSED' in pr, j['key']
    urls = j['input']['image_urls']
    assert len(urls) == len(set(urls)), (j['key'], 'duplicate reference')
    n_ref = len(urls)
    for m in re.findall(r'Reference image (\d+)', pr):
        assert int(m) <= n_ref, (j['key'], 'reference number beyond the list')
    if j['key'].endswith('_b'):
        assert urls[-1] == 'work/r162/lock_layout.png' and LAYOUT in pr, j['key']
prompts = [j['input']['prompt'] for j in J]
assert len(prompts) == len(set(prompts)), 'duplicate prompts'
os.makedirs(OUTDIR, exist_ok=True)
json.dump(J, open(f'{OUTDIR}/jobs.json', 'w'), indent=1, ensure_ascii=False)
for j in J:
    print(j['key'], len(j['input']['prompt']), j['input']['image_urls'])
print(len(J), 'jobs in', f'{OUTDIR}/jobs.json')
