# World gazetteer and map data (spec, 31 Oct 2026)

One gazetteer per universe feeds three things: the static code-drawn maps (maps/src), the interactive atlas, and the encyclopedia text. Each world expert writes it; the cartographer turns it into GeoJSON. Nothing here is drawn from our world's present borders unless the universe's history keeps them.

## Files per world (`<f>` = mexica, inca, maya, haudenosaunee)

- `canon/<f>/world_gazetteer.md`: readable version: one paragraph per state or region, plus the butterfly logic (why the Old World looks as it does in this universe).
- `canon/<f>/world_states.json`: machine version, the schema below.
- `canon/<f>/city_plan.json`: the capital's plan (districts, water, sacred zone, landmarks, transit), schema below.

## world_states.json

```json
{
  "universe": "Tawantinsuyu",
  "year": 2035,
  "states": [
    {
      "id": "tawantinsuyu",
      "name": "Tawantinsuyu",
      "name_local": "optional, only if canon fixes it",
      "kind": "focus | great power | state | federation | colony | protectorate | confederacy | stateless region",
      "units": {"adm0": ["PER", "BOL"], "adm1": ["ARG-1234"], "minus_adm1": ["CHL-2345"]},
      "clip": null,
      "capital": {"name": "Qosqo", "lon": -71.97, "lat": -13.53},
      "other_cities": [{"name": "Rimaq", "lon": -77.03, "lat": -12.05, "pop_m": 7.2}],
      "population_m": 90,
      "government": "one line",
      "relation": "self | ally | partner | neutral | rival | hostile",
      "trade_share_pct": null,
      "alliances": ["pacific_compact"],
      "note": "one or two sentences: who they are in this universe and why",
      "tag": "A | AD | I"
    }
  ],
  "alliances": [{"id": "pacific_compact", "name": "...", "members": ["..."], "kind": "trade | defence | treaty"}],
  "trade_routes": [{"id": "silver_route", "name": "...", "from": "state id or [lon,lat]", "to": "...", "via": [[lon, lat]], "goods": ["silver", "silk"], "volume": "high | medium | low"}],
  "flashpoints": [{"name": "...", "lon": 0, "lat": 0, "note": "..."}],
  "military": [{"state": "id", "posture": "one line", "bases": [{"name": "...", "lon": 0, "lat": 0}]}]
}
```

Rules:
- Cover the WHOLE inhabited world: every land area belongs to a state or a named stateless region. No grey "other states".
- Territory is built from Natural Earth units: `adm0` = ADM0_A3 codes (maps/data/ne_50m_admin_0_countries.geojson), `adm1` = adm1_code values (maps/data/ne_10m_admin_1_states_provinces.geojson) to split a modern country, `minus_adm1` to remove provinces. `clip` (a lon/lat ring) only where no unit boundary fits; use it sparingly. Each unit belongs to exactly one state.
- Butterfly logic: the divergence year sets how far the Old World drifts (1520 and 1532 change Spain, the silver flow and so Europe and Asia; 1546 less so; 1633 mostly North America and its colonial powers). State borders in Europe, Africa, Asia and Oceania may stay close to ours only where the universe's history gives a reason. Write the reason in the gazetteer.
- Every name, number and alliance must agree with docs/canon/<f>.md, canon/<f>/geopolitics.md and factbook.md; the latest ruling wins. Tag each state A (attested), AD (adapted) or I (invented).
- Populations add up to a plausible 2035 world total for that universe (state it).

## city_plan.json

```json
{
  "city": "Qosqo", "centre": {"lon": -71.97, "lat": -13.52},
  "districts": [{"id": "d1", "name": "...", "ring": [[lon, lat], ...], "pop_k": 320, "height_m": 40, "use": "housing | civic | sacred | industry | port | farm | park | mixed", "note": "..."}],
  "water": [{"name": "...", "ring": [[lon, lat], ...]}],
  "sacred_zone": {"name": "...", "ring": [[lon, lat], ...]},
  "landmarks": [{"name": "...", "lon": 0, "lat": 0, "height_m": 0, "kind": "..."}],
  "transit": {"lines": [{"id": "...", "name": "...", "mode": "rail | tram | cable | ferry | maglev | bus", "colour": "#hex", "stations": [{"name": "...", "lon": 0, "lat": 0}]}]}
}
```

Rules: coordinates sit on the real site (the real lake, valley, coast or plain), so the plan overlays correctly on real terrain; district rings tile the built-up area without overlaps; height_m is the typical roof height (it drives the 3D view), and must respect canon caps (for example the Haudenosaunee 3-5 storey cap, Qosqo's low-rise core). Station counts and line names follow canon; anything invented for the plan is listed under "invented" in the gazetteer.
