#!/usr/bin/env python3
"""priority.py: high / medium / low for every open render job and every picture on the site (18 Nov 2026, Laurent).

Three inputs, each from whoever is best placed to judge it:
- severity of the job's fault, rated by the world expert: reviews/severity_<w>.json
  serious  noticed at once, breaks a core rule (text, our-world item, antique look, wrong city size or towers,
           wrong world's costume or ornament, sensitivity); for a new picture: a core topic is missing without it
  visible  a careful reader notices (canon detail wrong, AI artefacts, weak identity, empty or staged scene)
  minor    only an expert would catch it; resolution-only jobs; a nice-to-have new picture
- place on the site, computed here: Visual edition picture, first panel of its plate, other plate panel, new picture
- realism of the picture now on the site, scored 1-10 by image-qa (check 6): reviews/realism_<w>.json
  1-3 reads as an illustration or CGI, 4-5 a detailed illustration, 6-7 photo-like with tells, 8-10 a photograph

Classes:
- high:   a serious fault anywhere; a visible fault in the Visual edition
- medium: a visible fault elsewhere; a minor fault in the Visual edition or on a first panel;
          realism 5 or below (reads as a detailed illustration) in the Visual
          edition or on a first panel
- low:    everything else
A job with no expert rating falls back to its old register priority (1 serious, 2 visible, 3 and resolution minor).

Pictures with no open job but realism 5 or below in a prominent place go to the realism watch list
(reviews/realism_watch.json): redone first when a better image model arrives, not queued now.

Writes reviews/priority_<w>.json and reviews/realism_watch.json. render_queue.py sorts by class, then difficulty."""
import glob, json, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
WORLDS = ['mexica', 'inca', 'maya', 'haud']
WAVES = {145: 6, 146: 7, 147: 8, 148: 9, 149: 10, 150: 11}
CLASSES = ['high', 'medium', 'low']
REALISM_CUT = 5  # 18 Nov 2026: image-qa scored the site 5-7 on the whole; 5 is 'detailed illustration', Laurent's complaint
OLD = {1: 'serious', 2: 'visible', 3: 'minor', 9: 'minor'}
load = lambda p, d: json.load(open(p)) if os.path.exists(p) else d


def site(w):
    """grid name -> (figure id, edition cells)"""
    figs = {}
    for p in glob.glob(f'content/figures/{w}/*.json'):
        d = json.load(open(p))
        figs[os.path.basename(d['master']['path']).replace('_captioned', '').rsplit('.', 1)[0]] = d['id']
    album = {(i['fid'], i['n']) for c in load(f'content/album/{w}.json', {'chapters': []})['chapters']
             for i in c.get('items', []) if i.get('kind', 'photo') == 'photo'}
    return figs, album


def place(figs, album, grid, n):
    if grid not in figs: return 'new'
    if (figs[grid], n) in album: return 'edition'
    return 'first' if n == 1 else 'plate'


def classify(sev, where, realism):
    prominent = where in ('edition', 'first')
    if sev == 'serious' or (sev == 'visible' and where == 'edition'): return 'high'
    if sev == 'visible' or (sev == 'minor' and prominent): return 'medium'
    if prominent and realism is not None and realism <= REALISM_CUT: return 'medium'
    return 'low'


def world(w):
    figs, album = site(w)
    sev = load(f'reviews/severity_{w}.json', {}).get('jobs', {})
    real = load(f'reviews/realism_{w}.json', {}).get('cells', {})
    jobs, queued = {}, set()
    for r in WAVES:
        for j in load(f'reviews/fixjobs_r{r}_{w}.json', {'jobs': []})['jobs']:
            if j.get('done') or j.get('superseded_by'): continue
            g, n = j.get('image'), j.get('panel')
            s = (sev.get(j['id']) or {}).get('s') or OLD.get(j.get('priority'), 'visible')
            where = place(figs, album, g, n)
            rv = real.get(f'{g}:{n}')
            jobs[j['id']] = {'class': classify(s, where, rv), 'severity': s, 'place': where, 'realism': rv,
                             'rated': j['id'] in sev}
            queued.add(f'{g}:{n}')
    watch = []
    for key, rv in real.items():
        g, n = key.rsplit(':', 1)
        where = place(figs, album, g, int(n))
        if key not in queued and rv is not None and rv <= REALISM_CUT and where in ('edition', 'first'):
            watch.append({'world': w, 'picture': key, 'place': where, 'realism': rv})
    return jobs, watch


if __name__ == '__main__':
    allwatch = []
    for w in WORLDS:
        jobs, watch = world(w)
        allwatch += watch
        counts = {c: sum(1 for x in jobs.values() if x['class'] == c) for c in CLASSES}
        json.dump({'world': w, 'built': '18 Nov 2026', 'counts': counts, 'jobs': jobs},
                  open(f'reviews/priority_{w}.json', 'w'), ensure_ascii=False, indent=1)
        unrated = sum(1 for x in jobs.values() if not x['rated'])
        print(f"{w:7} {counts}  unrated {unrated}  realism watch {len(watch)}")
    json.dump({'built': '18 Nov 2026', 'note': 'Pictures on the site with no open job but realism 5 or below in the '
               'Visual edition or on a first panel: redo first when a better image model arrives.', 'pictures': allwatch},
              open('reviews/realism_watch.json', 'w'), ensure_ascii=False, indent=1)
