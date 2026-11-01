"""Export the gazetteer as simplified GeoJSON for the interactive atlas (MapLibre).

    python3 -I maps/src/export_atlas.py inca

Writes atlas/data/<f>/: states, subdivisions, alliances, routes, flashpoints, military, cities (world layer) and
city_districts, city_water, city_sacred, city_landmarks, transit_lines, transit_stations (capital layer), plus
index.json (layer list, sizes, bounds, styling hints). WGS84 lon/lat, coordinates rounded to ~10 m (world) and
~1 m (city). Uses the same geometry builder as the static maps (wkgeo.state_geoms), so borders match exactly."""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import shapely
from shapely.geometry import mapping, Polygon, MultiPolygon, LineString, Point, box
from shapely.ops import unary_union
import wkgeo as G

BUDGET = 3_000_000   # bytes per world


def rnd(geom, nd):
    return shapely.set_precision(geom, 10 ** -nd) if geom is not None and not geom.is_empty else geom


def coords_round(obj, nd):
    if isinstance(obj, (list, tuple)):
        if obj and isinstance(obj[0], (int, float)):
            return [round(float(v), nd) for v in obj]
        return [coords_round(o, nd) for o in obj]
    return obj


def feat(geom, props, nd):
    g = None
    if geom is not None and not geom.is_empty:
        m = mapping(geom)
        m['coordinates'] = coords_round(m['coordinates'], nd)
        g = m
    return {'type': 'Feature', 'geometry': g, 'properties': props}


def write(path, feats):
    fc = {'type': 'FeatureCollection', 'features': feats}
    s = json.dumps(fc, ensure_ascii=False, separators=(',', ':'))
    with open(path, 'w', encoding='utf-8') as f:
        f.write(s)
    return len(s.encode('utf-8'))


def simplify_states(geoms, tol):
    out = {}
    for k, g in geoms.items():
        if g.is_empty:
            out[k] = g
            continue
        s = g.simplify(tol, preserve_topology=True)
        # keep small islands visible: drop only slivers far below the tolerance
        ps = [p for p in getattr(s, 'geoms', [s]) if p.area > (tol * tol) * 0.5 or p.area > 0.2 * g.area]
        if not ps:
            ps = [max(getattr(g, 'geoms', [g]), key=lambda p: p.area).buffer(0)]
        out[k] = MultiPolygon([p for p in ps if p.geom_type == 'Polygon'])
    return out


def export(f, out_root=None):
    W, C = G.load_world(f)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import worldkit as K
    wd = K.World(f)
    out = out_root or os.path.join(G.ROOT, 'atlas', 'data', f)
    os.makedirs(out, exist_ok=True)
    sizes = {}
    states = wd.states

    def state_props(s):
        p = {k: s.get(k) for k in ('id', 'name', 'name_local', 'kind', 'continent', 'population_m', 'government',
                                   'relation', 'trade_share_pct', 'alliances', 'note', 'tag')}
        p['capital'] = (s.get('capital') or {}).get('name')
        p['fill'] = wd.colour.get(s['id'])
        p['focus'] = s['id'] == wd.focus
        return {k: v for k, v in p.items() if v is not None}

    # budget-driven tolerance for the world layer
    for tol in (0.02, 0.03, 0.045, 0.06):
        simp = simplify_states(wd.geoms, tol)
        feats = [feat(simp[s['id']], state_props(s), 4) for s in W['states'] if s['id'] in wd.states]
        n = len(json.dumps({'type': 'FeatureCollection', 'features': feats}, ensure_ascii=False,
                           separators=(',', ':')).encode())
        if n < BUDGET * 0.6:
            break
    sizes['states'] = write(os.path.join(out, 'states.geojson'), feats)
    meta = {'world_tolerance_deg': tol}

    # subdivisions (provisional where the gazetteer has none)
    feats = []
    for sid, divs in wd.subdiv.items():
        for d in divs:
            p_ = {'state': sid, 'id': d.get('id'), 'name': d['name'], 'colour': d.get('colour'),
                  'population_m': d.get('population_m'), 'seats': d.get('seats'), 'note': d.get('note'),
                  'provisional': bool(d.get('provisional'))}
            feats.append(feat(d['geom'].simplify(tol, preserve_topology=True),
                              {k: v for k, v in p_.items() if v is not None}, 4))
    if feats:
        sizes['subdivisions'] = write(os.path.join(out, 'subdivisions.geojson'), feats)

    # alliances: dissolved territory of members (geometry omitted for the all-states assembly)
    feats = []
    for a in W.get('alliances', []):
        g = None
        if len(a['members']) < 40:
            g = unary_union([simp[m].buffer(0) for m in a['members'] if m in simp]).simplify(tol * 1.5)
        props = {k: a.get(k) for k in ('id', 'name', 'kind', 'members', 'associates', 'observers',
                                       'dialogue_partners', 'seat', 'note')}
        props['colour'] = wd.cfg.get('bloc_colours', {}).get(a['id'])
        feats.append(feat(g, {k: v for k, v in props.items() if v is not None}, 4))
    sizes['alliances'] = write(os.path.join(out, 'alliances.geojson'), feats)

    # trade routes: great-circle densified through the waypoints, unwrapped across the antimeridian
    feats = []
    for r in W.get('trade_routes', []):
        pts = K.route_ll(r)
        line = G.densify_ll(pts, 2.0)
        props = {k: r.get(k) for k in ('id', 'name', 'from', 'to', 'goods', 'volume', 'note')}
        props['focus'] = K.is_focus_route(wd, r)
        share = None
        for end in (r.get('from'), r.get('to')):
            if isinstance(end, str) and end != wd.focus:
                share = states.get(end, {}).get('trade_share_pct')
        props['partner_share_pct'] = share
        feats.append(feat(LineString(line), {k: v for k, v in props.items() if v is not None}, 3))
    sizes['routes'] = write(os.path.join(out, 'routes.geojson'), feats)

    feats = [feat(Point(fp['lon'], fp['lat']), dict(n=i, name=fp['name'], note=fp.get('note')), 4)
             for i, fp in enumerate(W.get('flashpoints', []), 1)]
    sizes['flashpoints'] = write(os.path.join(out, 'flashpoints.geojson'), feats)

    feats = []
    for m in W.get('military', []):
        for b in m.get('bases', []):
            feats.append(feat(Point(b['lon'], b['lat']), dict(state=m['state'], name=b['name'], posture=m['posture']), 4))
    sizes['military'] = write(os.path.join(out, 'military.geojson'), feats)

    feats = []
    for s in [wd.states[k] for k in wd.order]:
        for c in wd.cities(s['id']):
            feats.append(feat(Point(c['lon'], c['lat']), dict(name=c['name'], state=s['id'], capital=c['cap'],
                                                             pop_m=c['pop'] or None,
                                                             focus=s['id'] == wd.focus), 4))
    for ft in feats:
        ft['properties'] = {k: v for k, v in ft['properties'].items() if v is not None}
    sizes['cities'] = write(os.path.join(out, 'cities.geojson'), feats)

    # ---------------- capital
    if C:
        nd = 5
        feats = []
        for d in C['districts']:
            p = {k: d.get(k) for k in ('id', 'name', 'suyu', 'pop_k', 'area_km2', 'height_m', 'storeys', 'use', 'note')}
            p['fill'] = K.USE_COL.get(d['use'])
            feats.append(feat(Polygon(d['ring']), {k: v for k, v in p.items() if v is not None}, nd))
        sizes['city_districts'] = write(os.path.join(out, 'city_districts.geojson'), feats)
        feats = [feat(Polygon(w['ring']), {k: w.get(k) for k in ('name', 'kind') if w.get(k)}, nd)
                 for w in C.get('water', []) if w.get('ring')]
        sizes['city_water'] = write(os.path.join(out, 'city_water.geojson'), feats)
        sz = C['sacred_zone']
        sizes['city_sacred'] = write(os.path.join(out, 'city_sacred.geojson'),
                                     [feat(Polygon(sz['ring']), {k: sz.get(k) for k in ('name', 'note') if sz.get(k)}, nd)])
        feats = [feat(Point(l['lon'], l['lat']), {k: l.get(k) for k in ('name', 'kind', 'height_m', 'elevation_m', 'tag',
                                                                        'outside_plan') if l.get(k) is not None}, nd)
                 for l in C.get('landmarks', [])]
        sizes['city_landmarks'] = write(os.path.join(out, 'city_landmarks.geojson'), feats)
        feats = []
        for l in C['transit']['lines']:
            g = LineString(K.line_geom_ll(l))
            p = {k: l.get(k) for k in ('id', 'name', 'mode', 'colour', 'freight', 'rack', 'power', 'system', 'note')}
            p['stations'] = [s['name'] for s in l['stations']]
            feats.append(feat(g, {k: v for k, v in p.items() if v is not None}, nd))
        sizes['transit_lines'] = write(os.path.join(out, 'transit_lines.geojson'), feats)
        idx = K.station_index(C)
        feats = [feat(Point(e['lon'], e['lat']), dict(name=e['name'], modes=sorted(e['modes']),
                                                     lines=sorted(set(e['lines'])),
                                                     interchange=len(set(e['lines'])) >= 2), nd)
                 for e in idx.values()]
        sizes['transit_stations'] = write(os.path.join(out, 'transit_stations.geojson'), feats)

    total = sum(sizes.values())
    index = dict(world=f, universe=W.get('universe'), year=W.get('year'), focus=wd.focus,
                 focus_fill=wd.cfg['focus_fill'], china_fill=K.CHINA,
                 world_view=dict(center=[wd.cfg['world']['lon0'], 10], zoom=1.4),
                 city=(C or {}).get('city'), city_view=dict(center=[C['centre']['lon'], C['centre']['lat']], zoom=11.5) if C else None,
                 layers={k: dict(file=f'{k}.geojson', bytes=v) for k, v in sizes.items()},
                 total_bytes=total, use_colours=K.USE_COL, meta=meta,
                 source=f'canon/{f}/world_states.json, canon/{f}/city_plan.json; Natural Earth admin-1 10 m')
    with open(os.path.join(out, 'index.json'), 'w', encoding='utf-8') as fh:
        json.dump(index, fh, ensure_ascii=False, indent=1)
    print(f'atlas {f}: {total / 1e6:.2f} MB in {len(sizes)} layers (tolerance {tol} deg) -> {out}')
    for k, v in sizes.items():
        print(f'   {k:<18} {v / 1e3:8.1f} kB')
    if total > BUDGET:
        print('WARNING: over the 3 MB budget')
    return total


if __name__ == '__main__':
    for f in sys.argv[1:] or ['inca']:
        export(f)
