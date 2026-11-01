// The atlas manifest of one world (/api/v1/geo/<wid>/atlas.json): views, palette, layer URLs and figures derived at
// build time from the cartographer's GeoJSON and the canon world map (label points, areas, counts, top partners).
// The interactive map and the "four worlds side by side" drawer both read it; it exists for every world, with
// `atlas: false` and no layers while a world's GeoJSON export is not made yet.
import { existsSync, readFileSync } from "node:fs";
import { join } from "node:path";
import polylabel from "polylabel";
import { world, worlds, sections, geoFile, infoRow, atlasIndex, atlasLayers, atlasLayer, type GeoFC } from "./content";
import { abs, atlasUrl, worldUrl, sectionUrl, apiGeoLayer, apiGeo, apiWorld, apiAtlas, GLYPHS } from "./urls";

type Ring = [number, number][];
const R = 6378137;
const rad = (d: number) => (d * Math.PI) / 180;
/** geodesic area of a ring in m2 (spherical excess, as in turf) */
function ringArea(c: Ring) {
  const n = c.length;
  if (n < 3) return 0;
  let t = 0;
  for (let i = 0; i < n; i++) {
    const p1 = c[i], p2 = c[(i + 1) % n], p3 = c[(i + 2) % n];
    t += (rad(p3[0]) - rad(p1[0])) * Math.sin(rad(p2[1]));
  }
  return Math.abs((t * R * R) / 2);
}
const polyArea = (p: Ring[]) => Math.max(0, ringArea(p[0]) - p.slice(1).reduce((s, r) => s + ringArea(r), 0));
function polygons(g: { type: string; coordinates: any } | null): Ring[][] {
  if (!g) return [];
  if (g.type === "Polygon") return [g.coordinates];
  if (g.type === "MultiPolygon") return g.coordinates;
  return [];
}
const round = (v: number, d: number) => +v.toFixed(d);

/** label point (pole of inaccessibility of the largest part) and area of a polygon feature */
function labelOf(g: { type: string; coordinates: any } | null, precision: number) {
  const parts = polygons(g);
  if (!parts.length) return null;
  let best = parts[0], bestA = -1, total = 0;
  for (const p of parts) { const a = polyArea(p); total += a; if (a > bestA) { bestA = a; best = p; } }
  const pt = polylabel(best as number[][][], precision) as unknown as [number, number];
  return { at: [round(pt[0], 4), round(pt[1], 4)] as [number, number], area_km2: Math.round(total / 1e6), main_km2: Math.round(bestA / 1e6) };
}
function bbox(gs: ({ type: string; coordinates: any } | null)[]) {
  let x0 = Infinity, y0 = Infinity, x1 = -Infinity, y1 = -Infinity;
  const visit = (c: any) => {
    if (typeof c[0] === "number") { x0 = Math.min(x0, c[0]); x1 = Math.max(x1, c[0]); y0 = Math.min(y0, c[1]); y1 = Math.max(y1, c[1]); }
    else for (const k of c) visit(k);
  };
  for (const g of gs) if (g) visit(g.coordinates);
  return Number.isFinite(x0) ? [round(x0, 4), round(y0, 4), round(x1, 4), round(y1, 4)] : null;
}

/** the relief tiles made by scripts/build-dem.mjs (public/dem/manifest.json), if any */
function dem(wid: string) {
  const p = join(process.cwd(), "public", "dem", "manifest.json");
  if (!existsSync(p)) return { world: null, city: null };
  const m = JSON.parse(readFileSync(p, "utf8"));
  return { encoding: m.encoding, world: m.world || null, city: m.cities?.[wid] || null };
}

interface State {
  id: string; name: string; kind: string; relation?: string; population_m?: number; trade_share_pct?: number | null;
  capital?: { name: string; lon: number; lat: number; pop_m?: number } | string; alliances?: string[]; government?: string; note?: string; tag?: string;
  /** focus state only, when the canon counts a core and a whole (Mexica: federal core vs whole Federation) */
  core_label?: string; whole_label?: string; population_whole_m?: number; area_whole_km2?: number; area_core_km2?: number;
}

/** capital population in millions, from the infobox: "About 30 million (capital)", "1.6 million (capital); ..." */
export function capitalPop(wid: string) {
  const row = infoRow(world(wid), "Population") || "";
  const m = /capital about ([\d.]+) million/i.exec(row) || /([\d.]+) million \(capital\)/i.exec(row);
  if (m) return Number(m[1]) || null;
  // fall back to the canon world map: the focus state's capital
  const ws = JSON.parse(geoFile(wid, "world_states"));
  const f = (ws.states || []).find((s: State) => s.kind === "focus");
  return typeof f?.capital === "object" && f.capital?.pop_m ? Number(f.capital.pop_m) : null;
}

export function atlasJson(wid: string) {
  const w = world(wid);
  const ws = JSON.parse(geoFile(wid, "world_states"));
  const plan = JSON.parse(geoFile(wid, "city_plan"));
  const ix = atlasIndex(wid);
  const layers = atlasLayers(wid);
  const states: State[] = ws.states || [];
  const focus = states.find((s) => s.kind === "focus") || states.find((s) => s.id === ix?.focus);
  const has = (sid: string) => sections(wid).some((s) => s.id === sid);
  const relations: Record<string, number> = {};
  for (const s of states) if (s.relation) relations[s.relation] = (relations[s.relation] || 0) + 1;

  // derived from the GeoJSON when it exists
  const stateLabels: Record<string, [number, number, number]> = {};
  let focusArea: number | null = null, focusBbox: number[] | null = null;
  if (layers.includes("states")) {
    for (const f of atlasLayer(wid, "states").features) {
      const l = labelOf(f.geometry, 0.05);
      if (!l) continue;
      stateLabels[f.properties.id] = [l.at[0], l.at[1], l.area_km2];
      if (f.properties.id === focus?.id) { focusArea = l.area_km2; focusBbox = bbox([f.geometry]); }
    }
  }
  const subLabels: Record<string, [number, number]> = {};
  if (layers.includes("subdivisions"))
    for (const f of atlasLayer(wid, "subdivisions").features) { const l = labelOf(f.geometry, 0.05); if (l) subLabels[f.properties.name] = l.at; }
  const districtLabels: Record<string, [number, number]> = {};
  let cityBbox: number[] | null = null;
  if (layers.includes("city_districts")) {
    const fc = atlasLayer(wid, "city_districts");
    for (const f of fc.features) { const l = labelOf(f.geometry, 0.0003); if (l) districtLabels[f.properties.id] = l.at; }
    cityBbox = bbox(fc.features.map((f) => f.geometry));
  }
  let sacred: { name: string; bbox: number[] | null } | null = null;
  if (layers.includes("city_sacred")) {
    const fc = atlasLayer(wid, "city_sacred") as GeoFC;
    if (fc.features.length) sacred = { name: fc.features[0].properties.name, bbox: bbox(fc.features.map((f) => f.geometry)) };
  }
  const lines = (plan.transit?.lines || []) as { id: string; mode?: string; stations?: unknown[] }[];
  const districts = (plan.districts || []) as { pop_k?: number; area_km2?: number; height_m?: number }[];
  const sum = (a: (number | undefined)[]) => a.reduce<number>((s, v) => s + (Number(v) || 0), 0);
  const modes: Record<string, number> = {};
  for (const l of lines) if (l.mode) modes[l.mode] = (modes[l.mode] || 0) + 1;

  return {
    schema: "four-suns-atlas/1",
    world: wid,
    name: w.name,
    universe: w.universe,
    year: ws.year ?? 2035,
    accent: w.accent,
    turning_point: w.turning_point,
    atlas: !!ix && layers.length > 0,
    focus: focus ? {
      id: focus.id, name: focus.name, population_m: focus.population_m ?? null, area_km2: focusArea, bbox: focusBbox,
      capital: typeof focus.capital === "string" ? focus.capital : focus.capital?.name ?? null,
      // the canon's core / whole split (null where the state is counted one way only); area_km2 above is the drawn core
      core_label: focus.core_label ?? null,
      whole_label: focus.whole_label ?? null,
      population_whole_m: focus.population_whole_m ?? null,
      area_whole_km2: focus.area_whole_km2 ?? null,
      area_core_km2: focus.area_core_km2 ?? null,
    } : null,
    capital: {
      name: plan.city || ix?.city || null,
      population_m: capitalPop(wid),
      districts: districts.length,
      district_pop_k: Math.round(sum(districts.map((d) => d.pop_k))) || null,
      area_km2: Math.round(sum(districts.map((d) => d.area_km2))) || null,
      max_height_m: districts.length ? Math.max(...districts.map((d) => Number(d.height_m) || 0)) : null,
      transit_lines: lines.length,
      transit_modes: modes,
      stations: new Set(lines.flatMap((l) => (l.stations || []).map((s: any) => (typeof s === "string" ? s : s?.name)))).size,
      landmarks: (plan.landmarks || []).length,
      bbox: cityBbox,
      sacred,
    },
    counts: {
      states: states.length,
      world_population_m: ws.world_population_m ?? null,
      alliances: (ws.alliances || []).length,
      trade_routes: (ws.trade_routes || []).length,
      flashpoints: (ws.flashpoints || []).length,
      relations,
    },
    top_partners: states
      .filter((s) => typeof s.trade_share_pct === "number" && s.id !== focus?.id)
      .sort((a, b) => (b.trade_share_pct! - a.trade_share_pct!))
      .slice(0, 5)
      .map((s) => ({ id: s.id, name: s.name, share_pct: s.trade_share_pct!, relation: s.relation ?? null })),
    alliances: (ws.alliances || []).map((a: { id: string; name: string; kind?: string; members?: string[] }) => ({
      id: a.id, name: a.name, kind: a.kind ?? null, members: (a.members || []).length,
    })),
    view: {
      world: ix?.world_view ?? (focus && typeof focus.capital === "object" ? { center: [focus.capital.lon, 10], zoom: 1.4 } : { center: [0, 10], zoom: 1.4 }),
      city: ix?.city_view ?? (plan.centre ? { center: [plan.centre.lon, plan.centre.lat], zoom: 11.5 } : null),
    },
    palette: {
      focus_fill: ix?.focus_fill ?? w.accent,
      china_fill: ix?.china_fill ?? "#c8452c",
      use_colours: ix?.use_colours ?? {},
    },
    labels: { states: stateLabels, subdivisions: subLabels, districts: districtLabels },
    relief: dem(wid),
    glyphs: GLYPHS,
    layers: Object.fromEntries(layers.map((l) => [l, { url: abs(apiGeoLayer(wid, l)), bytes: ix?.layers[l]?.bytes ?? null }])),
    links: {
      atlas: abs(atlasUrl(wid)),
      world: abs(worldUrl(wid)),
      geopolitics: has("geopolitics") ? abs(sectionUrl(wid, "geopolitics")) : null,
      city: has("city") ? abs(sectionUrl(wid, "city")) : null,
      transport: has("transport") ? abs(sectionUrl(wid, "transport")) : null,
      defence: has("defence") ? abs(sectionUrl(wid, "defence")) : null,
      api_world: abs(apiWorld(wid)),
      world_states: abs(apiGeo(wid, "world_states")),
      city_plan: abs(apiGeo(wid, "city_plan")),
      self: abs(apiAtlas(wid)),
    },
    source: ix?.source ?? null,
  };
}
export type AtlasJson = ReturnType<typeof atlasJson>;
export const allAtlas = () => worlds().map((w) => atlasJson(w.id));
