#!/usr/bin/env python3
"""resolution_queue.py: which pictures exist only at grid size (about 1280 px wide) and are NOT already queued for a
remake. Writes reviews/fixjobs_r150_<w>.json (wave 11, resolution only) and prints the counts.
A picture is sharp when content/panel_masters.json names a full-size single render for it (work/match_panel_masters.py).
A picture already queued (pending_rerender) is left to its own job: every remake is a single full-size render.
The job's scene is the scene of the prompt the current picture was made from, when it is known (content/prompts)."""
import json, glob, os, re
from pathlib import Path
R = Path(__file__).resolve().parent.parent; os.chdir(R)
def scene_of(p, n):
    """the scene of panel n: a single-frame prompt has 'SCENE: ...'; a grid prompt lists 'PANELS in order: 1 ... 2 ...'"""
    m = re.search(r'SCENE:\s*(.*?)(?:\s+ONE single continuous photograph|\s+NO TEXT RULE|\s+NEVER:|$)', p, re.S)
    if m: return m.group(1).strip()
    m = re.search(r'PANELS?(?: in order)?:\s*(.*)', p, re.S)
    if not m: return ''
    body = m.group(1); pos = []; at = 0
    for k in range(1, 10):
        mm = re.compile(r'(?:^|(?<=[\s.;]))%d[\s.):]+(?=[A-Za-z])' % k).search(body, at)
        if not mm: break
        pos.append((k, mm.start(), mm.end())); at = mm.end()
    for i, (k, a, b) in enumerate(pos):
        if k == n:
            end = pos[i + 1][1] if i + 1 < len(pos) else len(body)
            t = body[b:end].strip()
            if i + 1 == len(pos): t = re.split(r'\s+(?:NEVER:|NO TEXT|ONE single|Every panel|All panels)', t)[0]
            return t.strip(' ;')
    return ''

pm = json.load(open('content/panel_masters.json')) if os.path.exists('content/panel_masters.json') else {}
out = {}; tot = {}
for wid in ['mexica', 'inca', 'maya', 'haud']:
    prompts = json.load(open(f'content/prompts/{wid}.json'))
    jobs = []; t = dict(panels=0, sharp=0, queued=0, queued_sharp=0, resolution=0, no_scene=0)
    for f in sorted(glob.glob(f'content/figures/{wid}/*.json')):
        d = json.load(open(f))
        if d.get('form') != 'photo-grid' or len(d.get('cells', [])) < 2: continue
        image = Path(d['master']['path']).stem.replace('_captioned', '')
        for c in d['cells']:
            n = c['n']; t['panels'] += 1
            sharp = str(n) in pm.get(d['id'], {}) and os.path.exists(pm[d['id']][str(n)]['path'])
            if sharp: t['sharp'] += 1
            if c.get('pending_rerender'):
                t['queued'] += 1; t['queued_sharp'] += sharp
                continue
            if sharp: continue
            e = prompts.get(d['id'], {})
            p = (e.get('cells') or {}).get(str(n), {}).get('prompt', '') or (e.get('whole') or {}).get('prompt', '') if isinstance(e.get('whole'), dict) else (e.get('cells') or {}).get(str(n), {}).get('prompt', '') or (e.get('whole') or '')
            scene = scene_of(p, n)
            if not scene: t['no_scene'] += 1
            t['resolution'] += 1
            jobs.append({'id': f'{image}_p{n}', 'image': image, 'panel': n, 'priority': 9, 'resolution_only': True, 'scene': scene,
                         'why': 'Resolution only (14 Nov 2026): the picture is approved but exists only inside its grid, about 1,280 px wide. Render it singly at full size; the new picture must pass the same checks as any other.',
                         'figure': d['id'], 'label': c.get('label', '')})
    json.dump({'jobs': jobs, 'notes_orchestrator': [
        'Wave r150 (wave 11), resolution only, written 14 Nov 2026. Lowest priority: after every correctness wave (r145 to r149).',
        'Scenes are taken from the prompt behind the current picture where it is known; the world expert completes the empty ones before a build.',
        'These pictures are NOT marked on the site: they are correct, only small.']}, open(f'reviews/fixjobs_r150_{wid}.json', 'w'), indent=1, ensure_ascii=False)
    tot[wid] = t
json.dump(tot, open('reviews/resolution_queue.json', 'w'), indent=1)
for w, t in tot.items(): print(w, t)
print('all', {k: sum(t[k] for t in tot.values()) for k in next(iter(tot.values()))})
