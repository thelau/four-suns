#!/usr/bin/env python3
"""match_panel_masters.py: find, for every panel of every photo grid in use, the full-size single render it was pasted
from, by comparing pixels (no install log is trusted). Writes content/panel_masters.json:
  { "<figure id>": { "<n>": {"path": "renders/full/<id>.png", "width": W, "height": H, "diff": d} } }
A panel is listed only when a single render in renders/full matches it closely. renders/full is local (not in git):
the site falls back to the grid crop when a file is missing.
Thumbnails of renders/full (320x180) are cached in work/_panel_match_cache.npz, so a second run is quick.
Run with a Python that has Pillow and numpy. THRESH env overrides the limit."""
import json, glob, os, sys
from pathlib import Path
from multiprocessing.pool import ThreadPool as Pool
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
R = Path(__file__).resolve().parent.parent; os.chdir(R)
TW, TH = 320, 180
THRESH = 3.0
CORR = float(os.environ.get('CORR', 0.25))  # how closely the fine detail of panel and single render line up (1 = identical)
CACHE = 'work/_panel_match_cache.npz'

def thumb(im):
    return np.asarray(im.convert('RGB').resize((TW, TH), Image.BOX), dtype=np.uint8)

def full_thumb(p):
    try:
        im = Image.open(p); w, h = im.size
        if abs(w / h - 16 / 9) > 0.02 or w < 2000: return None
        g = (round(w * 12 / 1280), round(h * 12 / 720))
        return p, w, h, thumb(im), thumb(im.crop((g[0], g[1], w - g[0], h - g[1])))
    except Exception:
        return None

def web_source(fig):
    m = fig['master']['path']; un = m.replace('_captioned', '')
    return un if un != m and os.path.exists(un) else m

def hp(a):
    """detail only: grey, minus its own 9 px blur, as a unit vector (so two pictures compare by where their edges
    are, not by a shared grey backdrop or a colour grade)"""
    g = a.astype(np.float32).mean(axis=2)
    k = 9; pad = np.pad(g, k // 2, mode='edge'); c = np.cumsum(np.cumsum(pad, 0), 1); c = np.pad(c, ((1, 0), (1, 0)))
    blur = (c[k:, k:] - c[:-k, k:] - c[k:, :-k] + c[:-k, :-k]) / (k * k)
    d = (g - blur).ravel(); d -= d.mean(); n = np.linalg.norm(d)
    return d / n if n else d

def small(a):  # (N,180,320,3) -> (N, 18*32*3) float
    n = a.shape[0]
    return a.reshape(n, 18, 10, 32, 10, 3).mean(axis=(2, 4)).reshape(n, -1).astype(np.float32)

def main():
    cells = []
    for f in sorted(glob.glob('content/figures/*/*.json')):
        d = json.load(open(f))
        if d.get('form') != 'photo-grid' or len(d.get('cells', [])) < 2: continue
        src = web_source(d)
        if not os.path.exists(src): continue
        im = Image.open(src).convert('RGB'); W, H = im.size
        cw, ch = W / d['cols'], H / d['rows']
        for c in d['cells']:
            i = c['n'] - 1; x, y = (i % d['cols']) * cw, (i // d['cols']) * ch
            g = 12 * W / 3840
            cells.append((d['id'], c['n'], thumb(im.crop((round(x), round(y), round(x + cw), round(y + ch)))),
                          thumb(im.crop((round(x + g), round(y + g), round(x + cw - g), round(y + ch - g))))))
    print('cells', len(cells), flush=True)
    fulls = sorted(glob.glob('renders/full/*.png'))
    have = {}
    if os.path.exists(CACHE):
        z = np.load(CACHE, allow_pickle=True)
        have = {p: (int(w), int(h), a, b) for p, w, h, a, b in zip(z['paths'], z['ws'], z['hs'], z['full'], z['trim'])}
        skip = set(z['skipped'])
    else: skip = set()
    todo = [p for p in fulls if p not in have and p not in skip]
    with Pool(4) as pool:
        for k, (p, r) in enumerate(zip(todo, pool.imap(full_thumb, todo))):
            if r: have[p] = r[1:]
            else: skip.add(p)
            if k % 200 == 0: print(' read', k, 'of', len(todo), flush=True)
    paths = sorted(p for p in have if os.path.exists(p))
    np.savez(CACHE, paths=np.array(paths), ws=np.array([have[p][0] for p in paths]), hs=np.array([have[p][1] for p in paths]),
             full=np.stack([have[p][2] for p in paths]), trim=np.stack([have[p][3] for p in paths]), skipped=np.array(sorted(skip)))
    print('single candidates', len(paths), 'of', len(fulls), flush=True)
    BF = np.stack([have[p][2] for p in paths]); BT = np.stack([have[p][3] for p in paths])
    bs = small(BF)
    out = {}; diffs = []; allb = []
    for fid, n, cf, ct in cells:
        d = np.abs(bs - small(cf[None])[0]).mean(axis=1)
        best = (1e9, -1); corr = (-1.0, -1)
        ha = [hp(cf), hp(ct)]
        for j in np.argsort(d)[:8]:
            for x in ha:
                for b in (BF[j], BT[j]):
                    v = float(x @ hp(b))
                    if v > corr[0]: corr = (v, int(j))
        for j in np.argsort(d)[:6]:
            # the single was resized into the whole cell, or into the cell less its gutter: try every pairing
            for a in (cf, ct):
                for b in (BF[j], BT[j]):
                    v = float(np.abs(a.astype(np.int16) - b.astype(np.int16)).mean())
                    if v < best[0]: best = (v, int(j))
        diffs.append(best[0]); allb.append({'fid': fid, 'n': n, 'diff': round(best[0], 2), 'corr': round(corr[0], 3), 'path': paths[corr[1]]})
        if corr[0] >= CORR:
            p = paths[corr[1]]
            out.setdefault(fid, {})[str(n)] = {'path': p, 'width': have[p][0], 'height': have[p][1], 'match': round(corr[0], 3)}
    json.dump(out, open('content/panel_masters.json', 'w'), indent=1, sort_keys=True)
    json.dump(allb, open('work/_panel_match_all.json', 'w'))
    ds = np.array(diffs)
    print('matched', sum(len(v) for v in out.values()), 'of', len(cells), 'panels at detail match >=', CORR)
    h, e = np.histogram(ds, bins=[0, 1, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10, 15, 20, 30, 300])
    cs = np.array([x['corr'] for x in allb]); hc, ec = np.histogram(cs, bins=[-1, .2, .3, .4, .5, .6, .7, .8, .9, .95, 1.01])
    print('histogram of detail match:'); [print(f'  {ec[i]:>5}-{ec[i+1]:<5} {hc[i]}') for i in range(len(hc))]
    print('histogram of best difference:'); [print(f'  {e[i]:>5}-{e[i+1]:<5} {h[i]}') for i in range(len(h))]

if __name__ == '__main__':
    main()
