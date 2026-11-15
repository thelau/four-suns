#!/usr/bin/env python3
"""sheets.py: for each upscaled panel in work/upscale_r1, a comparison sheet for QA:
top row the whole upscale (reduced); below, three crops at 100 % of the upscale, each beside the same region of the
original enlarged by plain resampling (left = original, right = upscale). Crops are taken where the picture has the
most fine detail (faces, ornament, small text-like marks are where an upscaler goes wrong)."""
import json, os
from PIL import Image, ImageFilter, ImageStat
R = os.path.dirname(os.path.abspath(__file__)); os.chdir(R)
os.makedirs('sheets', exist_ok=True)
CW, CH = 700, 520

def detail_spots(im, k=3):
    d = im.convert('L').filter(ImageFilter.FIND_EDGES)
    W, H = d.size; spots = []
    step = 260
    cells = [(ImageStat.Stat(d.crop((x, y, x + CW, y + CH))).mean[0], x, y) for y in range(0, H - CH, step) for x in range(0, W - CW, step)]
    for s, x, y in sorted(cells, reverse=True):
        if all(abs(x - a2) > CW * 0.8 or abs(y - b2) > CH * 0.8 for a2, b2 in spots): spots.append((x, y))
        if len(spots) == k: break
    return spots

for j in json.load(open('jobs.json')):
    up = f"up/{j['key']}.png"
    if not os.path.exists(up): continue
    u = Image.open(up).convert('RGB')
    o = Image.open(f"orig/{j['key']}.png").convert('RGB').resize(u.size, Image.LANCZOS)
    spots = detail_spots(u)
    top = u.resize((CW * 2 + 20, round((CW * 2 + 20) * u.height / u.width)))
    sheet = Image.new('RGB', (CW * 2 + 20, top.height + 20 + len(spots) * (CH + 20)), 'white')
    sheet.paste(top, (0, 0)); yy = top.height + 20
    for x, y in spots:
        sheet.paste(o.crop((x, y, x + CW, y + CH)), (0, yy)); sheet.paste(u.crop((x, y, x + CW, y + CH)), (CW + 20, yy)); yy += CH + 20
    sheet.save(f"sheets/{j['key']}.jpg", quality=90)
print('sheets', len(os.listdir('sheets')))
