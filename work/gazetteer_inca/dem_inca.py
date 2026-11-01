import sys, json, pickle, os, numpy as np, cv2
sys.path.insert(0, '/Users/laurentthevenet/Documents/four-suns/maps/src')
import wkgeo as G
from shapely.geometry import Polygon, MultiPolygon, Point
from shapely.ops import unary_union
LON0, LON1, LAT0, LAT1 = -72.07, -71.66, -13.66, -13.47
STEP = 0.00025   # ~27 m
lons = np.arange(LON0, LON1, STEP); lats = np.arange(LAT1, LAT0, -STEP)
LO, LA = np.meshgrid(lons, lats)
E = G.dem_sample(LO, LA, 14)
def below_poly(limit=3750):
    m = (E < limit).astype(np.uint8)
    cs, hier = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_SIMPLE)
    polys = []
    for i, c in enumerate(cs):
        if hier[0][i][3] != -1 or len(c) < 4: continue
        ext = [(LON0 + (p[0][0]) * STEP, LAT1 - p[0][1] * STEP) for p in c]
        holes = []
        j = hier[0][i][2]
        while j != -1:
            if len(cs[j]) >= 4:
                holes.append([(LON0 + p[0][0] * STEP, LAT1 - p[0][1] * STEP) for p in cs[j]])
            j = hier[0][j][0]
        polys.append(Polygon(ext, holes).buffer(0))
    return unary_union(polys)
def elev(lon, lat):
    return float(G.dem_sample(np.array([lon]), np.array([lat]), 14)[0])
if __name__ == '__main__':
    B = below_poly()
    pickle.dump(B, open('below3750.pkl', 'wb'))
    print('plaza', elev(-71.9787, -13.5167), 'saqsaywaman', elev(-71.9822, -13.5094), 'rumiqolqa', elev(-71.6995, -13.6172))
    C = json.load(open('/Users/laurentthevenet/Documents/four-suns/canon/inca/city_plan.json'))
    kx, ky = 108.2, 110.6
    for d in C['districts']:
        p = Polygon(d['ring']); a = p.area*kx*ky; ab = p.intersection(B).area*kx*ky
        print(d['id'], round(a,1), 'above', round(100*(1-ab/a)), '%')
    for l in C['transit']['lines']:
        for s in l['stations']:
            e = elev(s['lon'], s['lat'])
            if e > 3700: print(l['id'], s['name'], round(e))
