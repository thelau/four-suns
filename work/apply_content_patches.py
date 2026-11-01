#!/usr/bin/env python3
"""apply_content_patches.py <patches.json> [--skip=i,j] [--dry]
Apply reader-text patches {"patches":[{file, old, new, reason, severity}]} to content/. Every "old" must occur exactly
once in its file. Edited files are marked (content/EDITING.md): `edited: true` in Markdown front matter, "edited": true
on JSON objects, and on the glossary entries that changed."""
import json, re, sys, os
os.chdir('/Users/laurentthevenet/Documents/four-suns')
src = sys.argv[1]
skip = {int(x) for a in sys.argv if a.startswith('--skip=') for x in a[7:].split(',') if x}
dry = '--dry' in sys.argv
P = json.load(open(src))['patches']
done, bad = 0, []
for i, p in enumerate(P):
    if i in skip: continue
    f = p['file']
    t = open(f, encoding='utf8').read()
    old = p['old']
    # JSON files hold escaped text: match the patch as written, or its JSON-escaped form
    cands = [old]
    if f.endswith('.json'): cands.append(json.dumps(old, ensure_ascii=False)[1:-1])
    hit = next((c for c in cands if t.count(c) == 1), None)
    if hit is None:
        bad.append((i, f, max(t.count(c) for c in cands))); continue
    new = p['new'] if hit == old else json.dumps(p['new'], ensure_ascii=False)[1:-1]
    t2 = t.replace(hit, new, 1)
    if f.endswith('.md'):
        m = re.match(r'^---\n([\s\S]*?)\n---\n', t2)
        if m and not re.search(r'^edited:', m.group(1), re.M):
            t2 = t2.replace('---\n', '---\nedited: true\n', 1) if not m.group(1).startswith('id:') else t2.replace(m.group(1), m.group(1) + '\nedited: true', 1)
    elif f.endswith('.json'):
        d = json.loads(t2)
        if isinstance(d, dict): d['edited'] = True
        elif isinstance(d, list):
            for e in d:
                if isinstance(e, dict) and p['new'] and p['new'][:40] in json.dumps(e, ensure_ascii=False): e['edited'] = True
        t2 = json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if t.endswith('\n') else '')
    if not dry: open(f, 'w', encoding='utf8').write(t2)
    done += 1
print(f'{src}: {done} applied, {len(skip)} skipped, {len(bad)} failed')
for b in bad: print('  FAILED', b)
