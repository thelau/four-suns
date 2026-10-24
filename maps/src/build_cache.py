"""Parse Natural Earth GeoJSON into shapely geometries and pickle them.

Western hemisphere (polygon centroid lon < -30): 10m admin-1 pieces.
Everything else: 50m admin-0 pieces.  Lakes: 50m (world) and 10m (detail).
"""
import json, pickle, sys
from shapely.geometry import shape, Polygon, MultiPolygon
from shapely import make_valid

D = sys.argv[1]
OUT = sys.argv[2]


def polys(g):
    g = make_valid(g)
    if isinstance(g, Polygon):
        return [g]
    out = []
    for p in getattr(g, 'geoms', []):
        out += polys(p)
    return out


def load(name):
    with open(D + '/' + name + '.geojson', encoding='utf-8') as f:
        return json.load(f)['features']


a1 = []  # (adm0, adm1_code, name, polygon)
for f in load('ne_10m_admin_1_states_provinces'):
    p = f['properties']
    for pg in polys(shape(f['geometry'])):
        if pg.centroid.x < -30:
            a1.append((p['adm0_a3'], p['adm1_code'], p['name'], pg))

a0 = []  # (adm0, polygon)
for f in load('ne_50m_admin_0_countries'):
    p = f['properties']
    for pg in polys(shape(f['geometry'])):
        if pg.centroid.x >= -30:
            a0.append((p['ADM0_A3'], pg))

lakes50 = []
for f in load('ne_50m_lakes'):
    lakes50 += [(f['properties'].get('name'), f['properties']['scalerank'], pg) for pg in polys(shape(f['geometry']))]
lakes10 = []
for f in load('ne_10m_lakes'):
    p = f['properties']
    for pg in polys(shape(f['geometry'])):
        b = pg.bounds
        if b[0] < -30:  # Americas only
            lakes10.append((p.get('name'), p['scalerank'], pg))

rivers10 = []
for f in load('ne_10m_rivers_lake_centerlines'):
    p = f['properties']
    g = shape(f['geometry'])
    if g.bounds[0] < -30 and (p.get('scalerank') or 99) <= 8:
        rivers10.append((p.get('name'), p['scalerank'], g))

with open(OUT, 'wb') as f:
    pickle.dump(dict(a1=a1, a0=a0, lakes50=lakes50, lakes10=lakes10, rivers10=rivers10), f)
print(len(a1), len(a0), len(lakes50), len(lakes10))
