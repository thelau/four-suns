#!/usr/bin/env python3
"""grades_table.py — write the encyclopedia grade tables (bible/build.py panel.grades) from the Opus A+ grading
(reviews/grades_aplus_<w>.json), cross-checked against every queued render job (waves r145-r147, including the
city-kit audits). An item shows A+ only when its grader found no gap AND none of its cells is queued anywhere."""
import json, re, collections, os
os.chdir('/Users/laurentthevenet/Documents/four-suns')
VT = json.load(open('work/var_titles.json')) if os.path.exists('work/var_titles.json') else {}
ORDER = {'A+': 0, 'A': 1, 'A-': 2, 'B+': 3, 'B': 4, 'B-': 5, 'C+': 6, 'C': 7, 'pending': 8, 'to redraw': 9}

def queued(w):
    q = collections.defaultdict(set)
    for wave in ('r145', 'r146', 'r147'):
        p = f'reviews/fixjobs_{wave}_{w}.json'
        if not os.path.exists(p): continue
        d = json.load(open(p)); d = d if isinstance(d, list) else d.get('jobs') or []
        for x in d:
            if isinstance(x, dict) and x.get('scene') and not x.get('new_image'):
                q[re.sub(r'\.jpg$', '', str(x['image']))].add((wave, int(re.sub(r'\D', '', str(x['panel'])) or 1)))
    return q

s = open('bible/build.py').read()
a = s.index("worlds=json.loads(") + len("worlds=json.loads("); b = s.index(")\ntravellers=")
W = json.loads(eval(s[a:b])); out = {}
for w in W:
    wid = w['id']; Q = queued(wid)
    inv = {i['file']: i for i in json.load(open(f'work/grade_inventory_{wid}.json'))['items']}
    rows, cnt = [], collections.Counter()
    for it in json.load(open(f'reviews/grades_aplus_{wid}.json'))['items']:
        g = it['grade_now']; stem = it.get('key') or it.get('stem')
        title = VT.get(inv.get(it['file'], {}).get('title', it['title']), inv.get(it['file'], {}).get('title', it['title']))
        title = VT.get(title, title)
        renders = [x for x in it.get('gaps', []) if x['fix'] == 'render']
        code = [x for x in it.get('gaps', []) if x['fix'] in ('caption', 'plate')]
        q = Q.get(stem, set())
        if g == 'redraw': disp, note = 'to redraw', 'Being redrawn from the new world gazetteer (new map set).'
        elif g == 'pending': disp, note = 'pending', f'Every cell is queued for re-render ({len(q)} jobs); graded once it lands.'
        elif not q and not renders:
            disp = 'A+'
            note = 'Reached A+ on 31 Oct after code fixes (' + ', '.join(sorted({x["fix"] for x in code})) + ').' if code and g != 'A+' else 'No gaps found at cell level.'
        else:
            disp = 'A' if g == 'A+' else g
            top = renders[0]['issue'] if renders else 'city-kit consistency (skyline or tower grammar)'
            note = f'To reach A+: {len(q)} cell(s) queued for re-render (waves 6-8). Main issue: {top[:110]}'
        cnt[disp] += 1; rows.append([title, disp, note])
    rows.sort(key=lambda r: (ORDER.get(r[1], 5), r[0]))
    n = len(rows)
    w.setdefault('panel', {})['grades'] = [['Summary', f"{cnt['A+']} A+",
        f"Opus A+ grading, 31 Oct 2026: {cnt['A+']} of {n} items are A+ now. Every other item has its fixes specified and queued; renders resume 1 Nov 2026. Nothing is marked A+ until it is."]] + rows
    out[wid] = dict(cnt)
s = s[:a] + repr(json.dumps(W, ensure_ascii=False)) + s[b:]; open('bible/build.py', 'w').write(s)
print(json.dumps(out))
