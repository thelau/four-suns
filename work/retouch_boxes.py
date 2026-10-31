#!/usr/bin/env python3
"""retouch_boxes.py <wid> [--dry]
Apply the "retouch" gaps of reviews/grades_aplus_<wid>.json to the base render AND its _captioned copy in
renders/current/<folder>/ (backups in work/norm_bak/retouch/). Actions: recolour gold -> silver / bronze (hue mask
inside the box, shading kept), anything else -> cv2 inpaint of the box. Writes work/retouch_<wid>_preview/ crops."""
import json, os, sys, re
import numpy as np, cv2
os.chdir('/Users/laurentthevenet/Documents/four-suns')
wid = sys.argv[1]; dry = '--dry' in sys.argv
folder = {'haud': 'haudenosaunee'}.get(wid, wid)
inv = {i['file']: i['stem'] for i in json.load(open(f'work/grade_inventory_{wid}.json'))['items']}
G = json.load(open(f'reviews/grades_aplus_{wid}.json'))
os.makedirs('work/norm_bak/retouch', exist_ok=True); pv = f'work/retouch_{wid}_preview'; os.makedirs(pv, exist_ok=True)

def recolour(a, box, to):
    x0, y0, x1, y1 = box; p = a[y0:y1, x0:x1].astype(np.float32)
    hsv = cv2.cvtColor(p.astype(np.uint8), cv2.COLOR_BGR2HSV).astype(np.float32)
    h, s, v = hsv[..., 0] * 2, hsv[..., 1] / 255, hsv[..., 2] / 255
    m = ((h > 12) & (h < 60) & (s > 0.22) & (v > 0.25)).astype(np.float32)
    m = cv2.GaussianBlur(m, (0, 0), 1.2)[..., None]
    lum = p.mean(axis=2, keepdims=True)
    if to == 'silver': tgt = np.concatenate([lum * 1.04, lum * 1.0, lum * 0.97], axis=2)          # neutral, slightly cool (BGR)
    else: tgt = np.concatenate([lum * 0.62, lum * 0.80, lum * 0.98], axis=2) * 0.85                 # matte bronze, darker, low sheen
    a[y0:y1, x0:x1] = np.clip(p * (1 - m) + tgt * m, 0, 255).astype(np.uint8)

def inpaint(a, box):
    x0, y0, x1, y1 = box; pad = 3
    m = np.zeros(a.shape[:2], np.uint8); m[y0 - pad:y1 + pad, x0 - pad:x1 + pad] = 255
    a[:] = cv2.inpaint(a, m, 7, cv2.INPAINT_TELEA)

n = 0
for it in G['items']:
    for g in it.get('gaps', []):
        if g.get('fix') != 'retouch': continue
        sp = g['spec']; f = sp['file']; stem = inv.get(f)
        if not stem: print('no stem for', f); continue
        box = [int(v) for v in sp['box_fullres']]; act = sp['action'].lower()
        colour = act.startswith(('recolour', 'shift', 'tone')) or 'recolour' in act.split(' the ')[0]
        kind = ('silver' if 'silver' in act else 'bronze') if colour else 'inpaint'
        for path in (f'renders/current/{folder}/{stem}.jpg', f'renders/current/{folder}/{stem}_captioned.jpg'):
            a = cv2.imread(path)
            bk = f"work/norm_bak/retouch/{os.path.basename(path)}"
            if not os.path.exists(bk) and not dry: cv2.imwrite(bk, a, [cv2.IMWRITE_JPEG_QUALITY, 95])
            if kind == 'inpaint': inpaint(a, box)
            else: recolour(a, box, kind)
            x0, y0, x1, y1 = box; c = 60
            crop = a[max(0, y0 - c):y1 + c, max(0, x0 - c):x1 + c]
            if path.endswith('_captioned.jpg'):
                o = cv2.imread(bk if os.path.exists(bk) else path)[max(0, y0 - c):y1 + c, max(0, x0 - c):x1 + c]
                big = cv2.resize(np.hstack([o, crop]), None, fx=3, fy=3, interpolation=cv2.INTER_NEAREST)
                cv2.imwrite(f'{pv}/{n:02d}_{stem}_{kind}.jpg', big)
            if not dry: cv2.imwrite(path, a, [cv2.IMWRITE_JPEG_QUALITY, 93])
        n += 1; print(n, stem, kind, box)
