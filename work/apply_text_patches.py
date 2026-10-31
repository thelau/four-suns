#!/usr/bin/env python3
"""apply_text_patches.py <wid> [--dry]
Apply reviews/text_<wid>.json patches to bible/enc_sections.json. Every patch must still match its "old" value.
Label patches on a real grid image go through work/fix_caption.py (patches every caption source and redraws
the _captioned file); other patches are set directly."""
import json, os, re, sys, subprocess, collections
os.chdir('/Users/laurentthevenet/Documents/four-suns')
wid = sys.argv[1]; dry = '--dry' in sys.argv
folder = {'haud': 'haudenosaunee'}.get(wid, wid)
P = json.load(open(sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith('--') else f'reviews/text_{wid}.json'))['patches']
E = json.load(open('bible/enc_sections.json'))

def split(path):
    if path.startswith('labels.'):
        m = re.match(r'(.+)\.(\d+)$', path[7:])
        return ['labels', m.group(1), int(m.group(2))] if m else ['labels', path[7:]]
    return [int(p) if p.isdigit() else p for p in path.split('.')]

def get(o, ks):
    for k in ks: o = o[k]
    return o

caps = collections.defaultdict(dict)   # image -> {cell(1-based): label}
direct, skipped = [], []
for p in P:
    ks = split(p['path'])
    try: cur = get(E, ks)
    except (KeyError, IndexError, TypeError):
        try: parent = get(E, ks[:-1])
        except (KeyError, IndexError, TypeError): parent = None
        if p.get('old') is None and (isinstance(parent, dict) or (isinstance(parent, list) and ks[-1] == len(parent))): cur = None   # new key or appended item
        else: skipped.append((p['path'], 'no such path')); continue
    if cur != p['old'] and cur != p['new']: skipped.append((p['path'], 'old mismatch')); continue
    img = None
    if ks[0] == 'labels' and len(ks) == 3: img, cell = ks[1].split('|', 1)[1], ks[2] + 1
    elif len(ks) == 6 and ks[2] == 'cards' and ks[4] == 'labels':
        img, cell = E['worlds'][wid]['cards'][ks[3]]['kind'], ks[5] + 1
    if img and os.path.exists(f'renders/current/{folder}/{img}.jpg'):
        caps[img][cell] = p['new']
    elif cur == p['new']: continue
    else:
        direct.append((ks, p['new']))
        par = get(E, ks[:-1])   # apply now so later appends in the same file see the new length
        if isinstance(par, list) and ks[-1] == len(par): par.append(p['new'])
        else: par[ks[-1]] = p['new']
print(f'{wid}: {len(direct)} direct, {sum(map(len, caps.values()))} caption cells on {len(caps)} images, {len(skipped)} skipped')
for s in skipped: print('  SKIP', *s)
if dry: sys.exit()
json.dump(E, open('bible/enc_sections.json', 'w'), ensure_ascii=False, indent=1)
for img, cells in caps.items():
    subprocess.check_call([sys.executable, 'work/fix_caption.py', folder, img] + [f'{c}={l}' for c, l in sorted(cells.items())])
