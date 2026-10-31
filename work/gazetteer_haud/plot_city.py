"""QA plot of canon/haudenosaunee/city_plan.json."""
import os, json, sys
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
d = json.load(open(os.path.join(ROOT, 'canon/haudenosaunee/city_plan.json'), encoding='utf-8'))
fig, ax = plt.subplots(figsize=(22, 10), dpi=110)
cols = ['#d9c7e8', '#c7d9e8', '#e8d9c7', '#d9e8c7', '#e8c7d9', '#c7e8d9', '#e8e0c7', '#d0d0e8', '#e0c7c7', '#c7e0e0']
for i, ds in enumerate(d['districts']):
    x, y = zip(*ds['ring']); ax.fill(x, y, color=cols[i], ec='#555', lw=0.8)
    ax.text(sum(x) / len(x), sum(y) / len(y), f"{ds['id']} {ds['name']}\n{ds['area_km2']} km2", fontsize=7, ha='center')
for w in d['water']:
    x, y = zip(*w['ring']); ax.fill(x, y, color='#7fb0e0', ec='#3060a0', lw=0.5)
x, y = zip(*d['sacred_zone']['ring']); ax.fill(x, y, color='#2f6b4f')
for ln in d['transit']['lines']:
    xs = [s['lon'] for s in ln['stations']]; ys = [s['lat'] for s in ln['stations']]
    ax.plot(xs, ys, '-o', color=ln['colour'], lw=2 if ln['mode'] != 'ferry' else 1, ms=3, ls='--' if ln['mode'] == 'ferry' else '-')
    if ln['id'] == 'corridor':
        for s in ln['stations']:
            ax.text(s['lon'], s['lat'] + 0.004, s['name'], fontsize=6, rotation=40)
for l in d['landmarks']:
    ax.plot(l['lon'], l['lat'], 'k^', ms=3); ax.text(l['lon'], l['lat'] - 0.004, l['name'][:28], fontsize=5)
ax.set_aspect(1 / 0.731)
fig.savefig(sys.argv[1], bbox_inches='tight'); print(sys.argv[1])
