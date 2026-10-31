"""QA plot of the North American partition (faces coloured by owner, lines, seeds)."""
import os, sys, pickle, colorsys, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from shapely.geometry import LineString
import na_partition as P

geoms, conflicts = P.build(verbose=False)
bbox = [float(a) for a in sys.argv[1].split(',')] if len(sys.argv) > 1 else [-170, 24, -52, 75]
out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'qa_na.png')


def col(k):
    h = int(hashlib.md5(k.encode()).hexdigest()[:6], 16) / 0xffffff
    return colorsys.hls_to_rgb(h, 0.72, 0.55)


fig, ax = plt.subplots(figsize=(20, 12), dpi=110)
for k, g in geoms.items():
    for p in getattr(g, 'geoms', [g]):
        if p.geom_type != 'Polygon':
            continue
        x, y = p.exterior.xy
        ax.fill(x, y, color=col(k), lw=0.2, ec='#555')
    c = g.representative_point()
    if bbox[0] < c.x < bbox[2] and bbox[1] < c.y < bbox[3]:
        ax.text(c.x, c.y, k, fontsize=7, ha='center')
for name, v in P.L.items():
    x, y = LineString(v).xy
    ax.plot(x, y, color='k', lw=0.6)
for k, pts in P.S.items():
    for x, y in pts:
        ax.plot(x, y, 'o', ms=2.5, color='red')
ax.set_xlim(bbox[0], bbox[2]); ax.set_ylim(bbox[1], bbox[3]); ax.set_aspect(1.4)
ax.set_title(f'conflicts: {conflicts}', fontsize=7)
fig.savefig(out, bbox_inches='tight')
print(out)
