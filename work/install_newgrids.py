#!/usr/bin/env python3
"""install_newgrids.py <w>   (WAVE env, default r146)
Assemble the brand-new grids of a wave ("new_image": true jobs in reviews/fixjobs_<WAVE>_<w>.json) from their rendered
panels onto a blank gutter canvas, caption them with the jobs' new_caption labels, and add them as encyclopedia cards
(bible_set_image.py + explicit card from work/new_grids_<w>.json). A grid is installed only when every panel exists."""
import json, re, os, sys, glob, subprocess
from PIL import Image, ImageDraw
os.chdir('/Users/laurentthevenet/Documents/four-suns')
w = sys.argv[1]; wave = os.environ.get('WAVE', 'r146')
folder = {'haud': 'haudenosaunee'}.get(w, w)
I = lambda u: re.search(r'/([0-9a-f-]{36})-image', u).group(1)
fj = json.load(open(f'reviews/fixjobs_{wave}_{w}.json')); fj = fj if isinstance(fj, list) else fj.get('jobs') or fj.get('fixjobs')
jobs = [x for x in fj if isinstance(x, dict) and x.get('new_image')]
meta = {g['image']: g for g in json.load(open(f'work/new_grids_{w}.json'))}
res = {}
for f in glob.glob(f'work/{wave}_{w}_*/results.json'):
    for r in json.load(open(f)):
        if r.get('url') and os.path.exists(f"renders/full/{I(r['url'])}.png"): res[r['key']] = f"renders/full/{I(r['url'])}.png"
E = json.load(open('bible/enc_sections.json'))
for img, g in meta.items():
    js = sorted([x for x in jobs if x['image'] == img], key=lambda x: int(x['panel']))
    n = len(js)
    rows, cols = (g.get('rows'), g.get('cols')) if g.get('rows') else ((3, 2) if n == 6 else (3, 3))
    missing = [x['panel'] for x in js if f"fj_{w}_{img}_{x['panel']}" not in res]
    if missing: print(img, 'not installed, panels missing:', missing); continue
    base = f'renders/current/{folder}/{img}.jpg'; cap = base.replace('.jpg', '_captioned.jpg')
    W, H, G = 3840, 2160, 12   # blank canvas with white gutters, so assemble.py finds the cells
    im = Image.new('RGB', (W, H), (110, 110, 110)); d = ImageDraw.Draw(im)
    for c in range(1, cols): x = W * c // cols; d.rectangle([x - G // 2, 0, x + G // 2, H], fill=(255, 255, 255))
    for r in range(1, rows): y = H * r // rows; d.rectangle([0, y - G // 2, W, y + G // 2], fill=(255, 255, 255))
    im.save(base, quality=92)
    ops = [{"op": "insert", "src": res[f"fj_{w}_{img}_{x['panel']}"], "idx": int(x['panel']) - 1} for x in js]
    json.dump([{"out": base, "base": base, "rows": rows, "cols": cols, "ops": ops}], open(f'work/atlas/asm_new_{folder}_{img}.json', 'w'))
    subprocess.check_call([sys.executable, 'scripts/assemble.py', f'work/atlas/asm_new_{folder}_{img}.json'])
    labels = [x.get('new_caption', '') for x in js]
    json.dump({img: {"src": base, "dst": cap, "rows": rows, "cols": cols, "labels": labels}}, open(f'work/atlas/cap_new_{folder}_{img}.json', 'w'), ensure_ascii=False)
    subprocess.check_call([sys.executable, 'scripts/caption.py', f'work/atlas/cap_new_{folder}_{img}.json'])
    subprocess.check_call([sys.executable, 'scripts/bible_set_image.py', w, 'life', g['title'], cap, '--sub', g['caption']])
    cards = E['worlds'][w]['cards']
    card = {"src": "life", "title": g['title'], "section": g['section'], "group": g.get('group', ''), "kind": img, "caption": g['caption'], "labels": labels}
    old = [i for i, c in enumerate(cards) if c['src'] == 'life' and c['title'] == g['title']]
    if old: cards[old[0]] = card
    else: cards.append(card)
    E['labels'][f'{w}|{img}'] = labels
    print('installed', w, img, rows, 'x', cols)
json.dump(E, open('bible/enc_sections.json', 'w'), ensure_ascii=False, indent=1)
