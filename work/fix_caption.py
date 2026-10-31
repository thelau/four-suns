#!/usr/bin/env python3
"""fix_caption.py <folder> <image> <cell>=<label> [<cell>=<label> ...]
Patch one or more cell captions everywhere they are stored (every work/atlas/cap_*.json whose src is that image, and
bible/enc_sections.json labels/cards), log it in work/caption_overrides.json, then redraw the _captioned file."""
import json, glob, os, sys, subprocess
os.chdir('/Users/laurentthevenet/Documents/four-suns')
folder, img = sys.argv[1], sys.argv[2]
wid = {'haudenosaunee': 'haud'}.get(folder, folder)
edits = {int(a.split('=', 1)[0]): a.split('=', 1)[1] for a in sys.argv[3:]}
base = f'renders/current/{folder}/{img}.jpg'
ov = json.load(open('work/caption_overrides.json')) if os.path.exists('work/caption_overrides.json') else {}
ov.setdefault(f'{folder}/{img}', {}).update({str(k): v for k, v in edits.items()})
json.dump(ov, open('work/caption_overrides.json', 'w'), ensure_ascii=False, indent=1)
latest = None
for f in glob.glob('work/atlas/cap_*.json'):
    try: d = json.load(open(f))
    except Exception: continue
    hit = False
    for v in d.values():
        if isinstance(v, dict) and os.path.normpath(v.get('src', '')) == base and v.get('labels'):
            for k, l in edits.items(): v['labels'][k - 1] = l
            hit = True
    if hit:
        json.dump(d, open(f, 'w'), ensure_ascii=False)
        if latest is None or os.path.getmtime(f) > os.path.getmtime(latest): latest = f
e = json.load(open('bible/enc_sections.json'))
key = f'{wid}|{img}'
if key in e['labels']:
    for k, l in edits.items(): e['labels'][key][k - 1] = l
for c in e['worlds'].get(wid, {}).get('cards', []):
    if c.get('kind') == img and c.get('labels'):
        for k, l in edits.items(): c['labels'][k - 1] = l
json.dump(e, open('bible/enc_sections.json', 'w'), ensure_ascii=False, indent=1)
if os.path.exists('work/var_labels.json'):   # variation sheets are re-captioned from var_labels.json by install_var/install_varx
    vl = json.load(open('work/var_labels.json'))
    if base in vl:
        for k, l in edits.items(): vl[base][k - 1] = l
        json.dump(vl, open('work/var_labels.json', 'w'), ensure_ascii=False, indent=1)
if latest is None and key in e['labels']:
    rows, cols = (3, 2) if img == 'cities' else (3, 3)
    latest = f'work/atlas/cap_fix_{folder}_{img}.json'
    json.dump({img: {'src': base, 'dst': base.replace('.jpg', '_captioned.jpg'), 'rows': rows, 'cols': cols, 'labels': e['labels'][key]}}, open(latest, 'w'), ensure_ascii=False)
if latest is None: sys.exit(f'no caption source for {folder}/{img}')
py = '/private/tmp/claude-501/-Users-laurentthevenet-Documents-four-suns/49af5947-fa22-417b-87b9-1e0da33c1732/scratchpad/venv/bin/python'
d = json.load(open(latest)); one = {k: v for k, v in d.items() if os.path.normpath(v.get('src', '')) == base}
json.dump(one, open('work/atlas/_fixcap_tmp.json', 'w'), ensure_ascii=False)
subprocess.check_call([py if os.path.exists(py) else sys.executable, 'scripts/caption.py', 'work/atlas/_fixcap_tmp.json'])
print('fixed', folder, img, edits, 'via', latest)
