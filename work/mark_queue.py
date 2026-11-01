#!/usr/bin/env python3
"""mark_queue.py: mark single-image figures that wait in the render queue (reviews/fixjobs_r14[5-7]_<w>.json).
Sets "queued": true on content/figures/<w>/<id>.json for one-panel figures with a queued job, and removes it when the
job is gone. Grid panels carry their own flag (cells[].pending_rerender, from content/panels/<w>.json).
Run after every install round so the site's "queued for regeneration" notes stay true."""
import json, glob, os, re
os.chdir('/Users/laurentthevenet/Documents/four-suns')
WAVES = ['r145', 'r146', 'r147']
figs = {}
for f in glob.glob('content/figures/*/*.json'):
    d = json.load(open(f))
    stem = os.path.basename(d['master']['path']).replace('_captioned', '').rsplit('.', 1)[0]
    figs[(d['world'], stem)] = (f, d)
queued = set()
for w in ['mexica', 'inca', 'maya', 'haud']:
    for wave in WAVES:
        p = f'reviews/fixjobs_{wave}_{w}.json'
        if not os.path.exists(p): continue
        d = json.load(open(p)); d = d if isinstance(d, list) else d.get('jobs') or d.get('fixjobs')
        for x in d:
            if isinstance(x, dict) and x.get('scene') and not x.get('new_image'):
                k = (w, re.sub(r'\.jpg$', '', str(x['image'])))
                if k in figs and not figs[k][1]['cells']: queued.add(k)
changed = 0
for k, (f, d) in figs.items():
    want = k in queued
    if bool(d.get('queued')) != want:
        if want: d['queued'] = True
        else: d.pop('queued', None)
        d['edited'] = True
        json.dump(d, open(f, 'w'), ensure_ascii=False, indent=1); changed += 1
print(f'{len(queued)} single images queued; {changed} files changed')
