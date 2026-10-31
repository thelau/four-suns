"""QA plot of world_states.json (resolved geometry, one colour per state, capital dots and ids)."""
import os, sys, json, colorsys, hashlib
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'maps', 'src'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from validate_world_states import resolve

doc = json.load(open(os.path.join(ROOT, 'canon/haudenosaunee/world_states.json'), encoding='utf-8'))
geoms, _, _ = resolve(doc)
bbox = [float(a) for a in sys.argv[1].split(',')] if len(sys.argv) > 1 else [-180, -58, 180, 84]
out = sys.argv[2]


def col(k):
    h = int(hashlib.md5(k.encode()).hexdigest()[:6], 16) / 0xffffff
    return colorsys.hls_to_rgb(h, 0.7, 0.55)


fig, ax = plt.subplots(figsize=(24, 13), dpi=100)
for s in doc['states']:
    g = geoms[s['id']]
    for p in getattr(g, 'geoms', [g]):
        if p.geom_type == 'Polygon' and not p.is_empty:
            x, y = p.exterior.xy
            ax.fill(x, y, color=col(s['id']), lw=0.25, ec='#444')
    c = s.get('capital')
    if c and bbox[0] < c['lon'] < bbox[2] and bbox[1] < c['lat'] < bbox[3]:
        ax.plot(c['lon'], c['lat'], 'k.', ms=2)
        ax.text(c['lon'], c['lat'], s['id'], fontsize=5.5)
ax.set_xlim(bbox[0], bbox[2]); ax.set_ylim(bbox[1], bbox[3]); ax.set_aspect(1.2)
fig.savefig(out, bbox_inches='tight')
print(out)
