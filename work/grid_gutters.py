#!/usr/bin/env python3
"""grid_gutters.py: find the real white gutters of every photo grid in use (a pasted cell can shift a row or column
line off the even third). Writes content/grid_geometry.json {fid: {"xs": [x0,x1,...], "ys": [y0,y1,...]}} giving each
column's and row's [start, end) inside the gutters, only for grids whose gutters are off the even split by > 3 px.
Pillow only. A line counts as gutter when three quarters of its length is white (a pasted cell can cover part of it)."""
import json, glob, os
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def profile(im, axis):
    g = im.convert('L')
    if axis == 'y': g = g.resize((64, g.height), Image.BOX); n = g.height; px = g.load(); return [sorted(px[x, i] for x in range(4, 60))[14] for i in range(n)]
    g = g.resize((g.width, 64), Image.BOX); n = g.width; px = g.load(); return [sorted(px[i, y] for y in range(4, 60))[14] for i in range(n)]

def gutters(prof, k, size):
    """for each inner line, the white run nearest the even split (within 6 % of the size)"""
    out = []
    for i in range(1, k):
        c = round(size * i / k); win = round(size * 0.06); best = None
        for a in range(c - win, c + win):
            if prof[a] >= 225:
                b = a
                while b < len(prof) and prof[b] >= 225: b += 1
                if b - a >= 3 and (best is None or abs((a + b) / 2 - c) < abs((best[0] + best[1]) / 2 - c)): best = (a, b)
        out.append(best or (c, c))  # line hidden under pasted cells: assume the even split
    return out

res = {}; odd = []
for f in sorted(glob.glob('content/figures/*/*.json')):
    d = json.load(open(f))
    if d.get('form') != 'photo-grid' or len(d.get('cells', [])) < 2: continue
    m = d['master']['path']; un = m.replace('_captioned', ''); src = un if un != m and os.path.exists(un) else m
    if not os.path.exists(src): continue
    im = Image.open(src); W, H = im.size
    gx = gutters(profile(im, 'x'), d['cols'], W); gy = gutters(profile(im, 'y'), d['rows'], H)
    if None in gx or None in gy: odd.append((d['id'], 'gutter not found', gx, gy)); continue
    xs = [0] + [v for a, b in gx for v in (a, b)] + [W]; ys = [0] + [v for a, b in gy for v in (a, b)] + [H]
    off = max([abs((a + b) / 2 - W * (i + 1) / d['cols']) for i, (a, b) in enumerate(gx)] + [abs((a + b) / 2 - H * (i + 1) / d['rows']) for i, (a, b) in enumerate(gy)])
    if off > 3: res[d['id']] = {'xs': xs, 'ys': ys, 'src': src, 'size': [W, H], 'off_px': round(off)}
json.dump(res, open('content/grid_geometry.json', 'w'), indent=1, sort_keys=True)
print('uneven grids', len(res)); [print(' ', k, v['off_px']) for k, v in sorted(res.items(), key=lambda kv: -kv[1]['off_px'])[:40]]
print('not found', len(odd)); [print(' ', o[0]) for o in odd[:20]]
