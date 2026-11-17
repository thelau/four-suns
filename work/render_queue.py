#!/usr/bin/env python3
"""render_queue.py: the render queue in the order it is spent (16 Nov 2026, Laurent: "simple to difficult").

Inputs: the open jobs of waves 6-11 (reviews/fixjobs_r145..r150_<w>.json, no "done", no "superseded_by"), the world
experts' difficulty grades (reviews/difficulty_<w>.json: easy | medium | hard), failed renders so far
(reviews/render_attempts.json: {"<w>:<id>": n}) and the curated rules (reviews/render_queue_rules.json: "park" and
"after", from the experts' flags).

Rules:
- Priority is the first key: high, then medium, then low (18 Nov 2026; work/priority.py: the expert's severity of
  the fault, the picture's place on the site and its realism score). Within a class: easy, then medium, then the
  least photographic picture first (realism score), then by wave and register order.
- Hard jobs go to a separate hard track: at most ONE per batch of ten, and only when something new is tried (a drawn
  reference, a rewritten scene). Family keys (jobs others wait for) come first on it.
- Two failed renders move a job up one level (easy to medium, medium to hard); a hard job that has failed seven
  times is parked until a new approach exists.
- Parked jobs (a drawing, an adviser or a decision is missing) are left out; jobs "after" a family key wait until
  that key is done, then use its picture as a reference.

Writes reviews/render_queue.json. `--next <world>` prints the next batch of ten for that world."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import priority as P
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
WORLDS = ['mexica', 'inca', 'maya', 'haud']
WAVES = {145: 6, 146: 7, 147: 8, 148: 9, 149: 10, 150: 11}
LEVELS = ['easy', 'medium', 'hard']
load = lambda p, d: json.load(open(p)) if os.path.exists(p) else d
attempts = load('reviews/render_attempts.json', {})
rules = load('reviews/render_queue_rules.json', {'park': {}, 'after': {}})


CLASSES = P.CLASSES


def world_queue(w):
    g = load(f'reviews/difficulty_{w}.json', {}).get('jobs', {})
    cls = P.world(w)[0]
    jobs, done, missing = [], set(), []
    for r, wave in WAVES.items():
        for i, j in enumerate(load(f'reviews/fixjobs_r{r}_{w}.json', {'jobs': []})['jobs']):
            if j.get('done'): done.add(j['id'])
            if j.get('done') or j.get('superseded_by'): continue
            e = g.get(j['id'])
            if not e: missing.append(j['id'])
            fails = attempts.get(f"{w}:{j['id']}", 0)
            d = LEVELS[min(2, LEVELS.index((e or {}).get('d', 'medium')) + fails // 2)]
            jobs.append({'id': j['id'], 'register': f'r{r}', 'wave': wave, 'priority': cls[j['id']]['class'], 'severity': cls[j['id']]['severity'],
                         'place': cls[j['id']]['place'], 'realism': cls[j['id']]['realism'], 'd': d,
                         'why': (e or {}).get('why', 'not graded'), 'fails': fails, 'order': (r, i)})
    keys = {v.split(':', 1)[1] for k, v in rules['after'].items() if k.startswith(w + ':')}
    out = {'queue': [], 'hard': [], 'waiting': [], 'parked': [], 'ungraded': missing}
    for x in jobs:
        k = f"{w}:{x['id']}"
        if k in rules['park']: out['parked'].append({**x, 'reason': rules['park'][k]})
        elif x['d'] == 'hard' and x['fails'] >= 7: out['parked'].append({**x, 'reason': 'seven failed renders: new approach first'})
        elif k in rules['after'] and rules['after'][k].split(':', 1)[1] not in done: out['waiting'].append({**x, 'after': rules['after'][k].split(':', 1)[1]})
        elif x['d'] == 'hard': out['hard'].append({**x, 'key': x['id'] in keys})
        else: out['queue'].append(x)
    out['queue'].sort(key=lambda x: (CLASSES.index(x['priority']), LEVELS.index(x['d']), x['realism'] or 10, x['order']))
    out['hard'].sort(key=lambda x: (not x['key'], CLASSES.index(x['priority']), x['order']))
    for l in ('queue', 'hard', 'waiting', 'parked'):
        for x in out[l]: x.pop('order')
    return out


def next_batch(q, n=10):
    """nine from the queue, one from the hard track (ten from the queue when the hard track is empty)"""
    take = q['queue'][: n - (1 if q['hard'] else 0)]
    return take + q['hard'][: n - len(take)]


if __name__ == '__main__':
    out = {'built': '18 Nov 2026', 'rules': __doc__.split('Rules:')[1].split('Writes')[0].strip(),
           'worlds': {w: world_queue(w) for w in WORLDS}}
    json.dump(out, open('reviews/render_queue.json', 'w'), ensure_ascii=False, indent=1)
    if len(sys.argv) > 2 and sys.argv[1] == '--next':
        for x in next_batch(out['worlds'][sys.argv[2]]):
            print(f"{x['register']}:{x['id']:24} {x['priority']:6} {x['d']:6} {x['why']}")
        sys.exit()
    for w, q in out['worlds'].items():
        c = {l: sum(1 for x in q['queue'] + q['hard'] if x['d'] == l) for l in LEVELS}
        print(f"{w:7} queue {len(q['queue']):4}  hard track {len(q['hard']):4}  waiting {len(q['waiting']):3}  "
              f"parked {len(q['parked']):3}  ungraded {len(q['ungraded'])}  {c}")
