#!/usr/bin/env python3
"""install_plates.py <wid> — install the code-drawn plates listed in work/plates_<wid>.json:
add or replace each as a "life" card in bible/build.py (bible_set_image.py) and map it to its encyclopedia
section with an explicit card in bible/enc_sections.json. Idempotent."""
import json, os, sys, subprocess
os.chdir('/Users/laurentthevenet/Documents/four-suns')
wid = sys.argv[1]
plates = json.load(open(sys.argv[2] if len(sys.argv) > 2 else f'work/plates_{wid}.json'))
for p in plates:
    r = subprocess.run([sys.executable, 'scripts/bible_set_image.py', wid, 'life', p['title'], p['image'], '--sub', p['caption']],
                       capture_output=True, text=True)
    print(r.stdout.strip()[-90:], r.stderr.strip()[-200:])
E = json.load(open('bible/enc_sections.json'))
cards = E['worlds'][wid]['cards']
for p in plates:
    c = {"src": "life", "title": p['title'], "section": p['section'], "group": p.get('group', ''), "kind": p['kind'],
         "caption": p['caption'], "labels": None}
    old = [i for i, x in enumerate(cards) if x['src'] == 'life' and (x['title'] == p['title'] or x['kind'] == p['kind'])]
    if old: cards[old[0]] = c
    else: cards.append(c)
json.dump(E, open('bible/enc_sections.json', 'w'), ensure_ascii=False, indent=1)
print(wid, 'plates installed:', [p['kind'] for p in plates])
