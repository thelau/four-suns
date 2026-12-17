// The interactive atlas: MapLibre GL drawing only this world's own GeoJSON, label glyphs made on this site and relief
// resampled from the cartographer's elevation cache. No outside tiles, fonts or services.
// State (layers, colouring, blocs, height scale, projection, camera, selection) lives in the URL hash.
import * as maplibregl from "maplibre-gl";
// MapLibre 6 loads its worker from a separate file: let the bundler emit it and tell the library where it is
import workerUrl from "maplibre-gl/dist/maplibre-gl-worker.mjs?url";
maplibregl.setWorkerUrl(workerUrl);
import type { Map as MLMap, MapGeoJSONFeature, StyleSpecification, LayerSpecification } from "maplibre-gl";
import "maplibre-gl/dist/maplibre-gl.css";
import { palette, currentTheme, RELATIONS, REL_LABEL, type Pal } from "./palette";
import { local, type Atlas } from "./boot";

type FC = GeoJSON.FeatureCollection;
type Props = Record<string, any>;
const EMPTY: FC = { type: "FeatureCollection", features: [] };
const esc = (s: unknown) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]!);
const num = (v: number | null | undefined, d = 1) => (v == null ? "–" : v.toLocaleString("en-GB", { maximumFractionDigits: d }));
const reduced = () => matchMedia("(prefers-reduced-motion: reduce)").matches;
const arr = (v: unknown): any[] => (Array.isArray(v) ? v : typeof v === "string" && v.startsWith("[") ? JSON.parse(v) : v == null ? [] : [v]);

// fonts made by scripts/build-glyphs.mjs
const F = { sans: ["AlegreyaSans-Regular"], sansM: ["AlegreyaSans-Medium"], sansB: ["AlegreyaSans-Bold"], serifB: ["Alegreya-Bold"], serifI: ["Alegreya-MediumItalic"] };
const TAG: Record<string, string> = { A: "Attested: as in our history", AD: "Adapted: our history, bent by the turning point", I: "Invented for this universe" };
const MODE_LABEL: Record<string, string> = { rail: "Rail", tram: "Tram", cable: "Cable car", ferry: "Ferry", maglev: "Maglev", bus: "Bus" };
const CITY_Z = 8.5; // above this zoom the capital's layers take over

// ---------------------------------------------------------------- URL hash state
interface UIState { layers: Set<string>; colour: "rel" | "atlas"; blocs: Set<string>; xh: number; globe: boolean; sel: string | null; cam: number[] | null; mode: "world" | "city" }
const DEFAULT_LAYERS = ["pol", "sub", "rt", "fp", "cit", "rel", "dist", "wat", "sac", "lm", "tr", "ter"];
function readHash(): UIState {
  const h = new URLSearchParams(location.hash.slice(1));
  const list = (k: string) => (h.get(k) || "").split(",").filter(Boolean);
  return {
    layers: new Set(h.has("l") ? list("l") : DEFAULT_LAYERS),
    colour: h.get("c") === "atlas" ? "atlas" : "rel",
    blocs: new Set(list("b")),
    xh: [1, 3, 8].includes(Number(h.get("x"))) ? Number(h.get("x")) : 3,
    globe: h.get("p") !== "flat",
    sel: h.get("s"),
    cam: h.get("v") ? h.get("v")!.split(",").map(Number).filter((n) => Number.isFinite(n)) : null,
    // #m=city opens on the capital in 3D (the atlas cards' "<capital> in 3D" links)
    mode: h.get("m") === "city" ? "city" : "world",
  };
}
function hashOf(S: UIState, cam?: number[] | null) {
  const h = new URLSearchParams();
  const l = [...S.layers].sort().join(",");
  if (l !== [...DEFAULT_LAYERS].sort().join(",")) h.set("l", l || "none");
  if (S.colour !== "rel") h.set("c", S.colour);
  if (S.blocs.size) h.set("b", [...S.blocs].join(","));
  if (S.xh !== 3) h.set("x", String(S.xh));
  if (!S.globe) h.set("p", "flat");
  if (S.sel) h.set("s", S.sel);
  if (cam) h.set("v", cam.join(","));
  return h.toString().replace(/%2C/g, ",").replace(/%3A/g, ":");
}

// ---------------------------------------------------------------- geometry helpers
function graticule(): FC {
  const f: GeoJSON.Feature[] = [];
  for (let lon = -180; lon <= 180; lon += 30) f.push({ type: "Feature", properties: { k: "m" }, geometry: { type: "LineString", coordinates: Array.from({ length: 33 }, (_, i) => [lon, -80 + i * 5]) } });
  for (let lat = -60; lat <= 60; lat += 30) f.push({ type: "Feature", properties: { k: lat === 0 ? "eq" : "p" }, geometry: { type: "LineString", coordinates: Array.from({ length: 73 }, (_, i) => [-180 + i * 5, lat]) } });
  return { type: "FeatureCollection", features: f };
}
const pts = (rec: Record<string, number[]>, props: (k: string, v: number[]) => Props | null): FC => ({
  type: "FeatureCollection",
  features: Object.entries(rec).flatMap(([k, v]) => { const p = props(k, v); return p ? [{ type: "Feature" as const, properties: p, geometry: { type: "Point" as const, coordinates: [v[0], v[1]] } }] : []; }),
});
/** cumulative lengths of a line (degrees, longitude scaled by latitude) for even particle spacing */
function measure(c: number[][]) {
  const d = [0];
  for (let i = 1; i < c.length; i++) {
    const k = Math.cos(((c[i][1] + c[i - 1][1]) / 2) * Math.PI / 180);
    d.push(d[i - 1] + Math.hypot((c[i][0] - c[i - 1][0]) * k, c[i][1] - c[i - 1][1]));
  }
  return d;
}
function along(c: number[][], d: number[], t: number) {
  let lo = 0, hi = d.length - 1;
  while (hi - lo > 1) { const m = (lo + hi) >> 1; if (d[m] <= t) lo = m; else hi = m; }
  const s = d[hi] - d[lo] || 1, f = (t - d[lo]) / s;
  return [c[lo][0] + (c[hi][0] - c[lo][0]) * f, c[lo][1] + (c[hi][1] - c[lo][1]) * f];
}
const lngLatBounds = (b: number[]) => [[b[0], b[1]], [b[2], b[3]]] as [[number, number], [number, number]];

// ---------------------------------------------------------------- the map
export async function initMap(stage: HTMLElement, slot: HTMLElement, A: Atlas) {
  const S = readHash();
  const initialSel = S.sel;
  const q = <T extends Element = HTMLElement>(s: string) => stage.querySelector<T>(s);
  const qa = <T extends Element = HTMLElement>(s: string) => [...stage.querySelectorAll<T>(s)];
  const info = q("[data-info]")!, legend = q("[data-legend]")!, tip = q("[data-tip]")!;
  const has = (k: string) => k in A.layers;
  const focusId = A.focus?.id || "";
  const small = () => stage.clientWidth < 761;
  const zAdj = () => Math.max(-1.1, Math.min(0.3, Math.log2(Math.min(stage.clientWidth, stage.clientHeight * 1.4) / 1000)));

  // the world's accent as an actual colour (custom properties do not resolve light-dark() for us)
  const probe = document.createElement("span");
  probe.style.cssText = "position:absolute;width:0;height:0;overflow:hidden;color:var(--a-ink);background:var(--a)";
  stage.appendChild(probe);
  const accent = () => getComputedStyle(probe).color;
  let P: Pal = palette(currentTheme());

  // ---- data: small layers on the main thread (their properties feed the panels), the alliances when first shown
  const get = async (k: string): Promise<FC> => (has(k) ? fetch(local(A.layers[k].url)).then((r) => r.json()) : EMPTY);
  const data: Record<string, FC> = {};
  const states = new Map<string, Props>();
  const routes = new Map<string, { p: Props; c: number[][]; d: number[] }>();
  const lines = new Map<string, Props>();
  // the sacred zone stands a little above the district around it, so it is never buried in that district's block
  let sacredH = 12;
  const blocIndex = new Map<string, number>(A.alliances.map((a, i) => [a.id, i]));
  const blocColour = (id: string) => { const i = blocIndex.get(id) ?? 99; return i < P.bloc.length ? P.bloc[i] : P.muted; };

  // ---- style
  const origin = location.origin;
  const wv = A.view.world;
  const startCam = S.cam && S.cam.length >= 3 ? S.cam : null;
  const startCity = !startCam && S.mode === "city" && !!A.view.city;
  // the world view: on the globe, centred between the Indigenous capital and the static map's centre (so the
  // hemisphere shows the state and its main partners); flat, the static map's own framing
  const capLL = A.view.city?.center || wv.center;
  const wrap = (d: number) => ((((d + 180) % 360) + 360) % 360) - 180;
  // panels cover parts of the stage: the camera centres on the free area
  const padFor = () => {
    // phones (upright): the globe is as wide as the screen, so it sits just under the view buttons and the spare height
    // goes below it (where the key and the cards open), instead of an empty band above the globe
    if (small()) return { top: 64, bottom: Math.max(50, stage.clientHeight - 64 - stage.clientWidth - 24), left: 0, right: 0 };
    const layersOpen = !stage.classList.contains("layers-closed");
    return { top: 56, bottom: 56, left: layersOpen ? 280 : 0, right: info.innerHTML.trim() ? 352 : 0 };
  };
  const worldCam = (globe = S.globe) => {
    const p = padFor();
    const H = (stage.clientHeight || 700) - p.top - p.bottom, Wd = (stage.clientWidth || 1000) - p.left - p.right;
    if (!globe) return { center: wv.center as [number, number], zoom: Math.max(wv.zoom + zAdj(), Math.log2((stage.clientWidth || 1000) / 512) + 0.05), pitch: 0, bearing: 0 };
    const lon = wrap(capLL[0] + 0.3 * wrap(wv.center[0] - capLL[0]));
    const lat = Math.max(-30, Math.min(30, capLL[1] * 0.5 + 4));
    const r = Math.min(H * 0.47, Wd * 0.47);
    return { center: [lon, lat] as [number, number], zoom: Math.log2(r / 74), pitch: 0, bearing: 0 };
  };
  const intro = !startCam && !startCity && !reduced();
  const style: StyleSpecification = {
    version: 8,
    glyphs: origin + A.glyphs,
    projection: { type: S.globe ? "globe" : "mercator" },
    sky: skyOf(P),
    sources: {
      grat: { type: "geojson", data: graticule() },
      states: { type: "geojson", data: EMPTY, promoteId: "id", tolerance: 0.45 },
      "state-labels": { type: "geojson", data: EMPTY },
      subdiv: { type: "geojson", data: EMPTY },
      "subdiv-labels": { type: "geojson", data: EMPTY },
      alliances: { type: "geojson", data: EMPTY, promoteId: "id" },
      routes: { type: "geojson", data: EMPTY, promoteId: "id", lineMetrics: false },
      flow: { type: "geojson", data: EMPTY },
      flash: { type: "geojson", data: EMPTY },
      mil: { type: "geojson", data: EMPTY },
      cities: { type: "geojson", data: EMPTY },
      dist: { type: "geojson", data: EMPTY, promoteId: "id" },
      "dist-labels": { type: "geojson", data: EMPTY },
      water: { type: "geojson", data: EMPTY },
      sacred: { type: "geojson", data: EMPTY },
      landmarks: { type: "geojson", data: EMPTY },
      tlines: { type: "geojson", data: EMPTY, promoteId: "id" },
      tstations: { type: "geojson", data: EMPTY },
      ...(A.relief.world ? { "dem-world": { type: "raster-dem" as const, tiles: [origin + A.relief.world.tiles], tileSize: 256, encoding: "terrarium" as const, minzoom: 0, maxzoom: A.relief.world.maxzoom } } : {}),
      ...(A.relief.city ? {
        "dem-city": { type: "raster-dem" as const, tiles: [origin + A.relief.city.tiles], tileSize: 256, encoding: "terrarium" as const, minzoom: A.relief.city.minzoom, maxzoom: A.relief.city.maxzoom, bounds: A.relief.city.bounds as [number, number, number, number] },
        "dem-terrain": { type: "raster-dem" as const, tiles: [origin + A.relief.city.tiles], tileSize: 256, encoding: "terrarium" as const, minzoom: A.relief.city.minzoom, maxzoom: A.relief.city.maxzoom, bounds: A.relief.city.bounds as [number, number, number, number] },
      } : {}),
    },
    layers: layers(P, accent()),
  };

  const map: MLMap = new maplibregl.Map({
    container: slot,
    style,
    center: startCam ? [startCam[0], startCam[1]] : intro ? [worldCam().center[0] - 70, worldCam().center[1] - 4] : worldCam().center,
    zoom: startCam ? startCam[2] : worldCam().zoom - (intro ? 0.45 : 0),
    bearing: startCam?.[3] ?? 0,
    pitch: startCam?.[4] ?? 0,
    maxPitch: 72,
    attributionControl: false,
    fadeDuration: 180,
    renderWorldCopies: true,
    dragRotate: true,
    pitchWithRotate: true,
    locale: { "NavigationControl.ResetBearing": "Reset north and tilt" },
  });
  map.setPadding(padFor());
  let padTimer = 0;
  const repad = () => {
    clearTimeout(padTimer);
    padTimer = window.setTimeout(() => {
      if (map.isMoving()) return void map.once("moveend", repad); // never cut a flight short
      map.easeTo({ padding: padFor(), duration: reduced() ? 0 : 350 });
    }, 30);
  };
  let firstResize = true;
  new ResizeObserver(() => (firstResize ? (firstResize = false) : repad())).observe(stage);
  map.getCanvas().setAttribute("aria-label", `Map of ${A.universe} in ${A.year}. Use the arrow keys to pan, plus and minus to zoom; the panels list the same data.`);
  map.addControl(new maplibregl.NavigationControl({ visualizePitch: true, showCompass: true }), "bottom-right");
  map.addControl(new maplibregl.FullscreenControl({ container: stage }), "bottom-right");
  map.addControl(new maplibregl.ScaleControl({ unit: "metric", maxWidth: 110 }), "bottom-right");
  (window as any).__atlas = map; // for QA scripts

  // ---------------------------------------------------------------- layers
  function layers(P: Pal, acc: string): LayerSpecification[] {
    const focusFill = A.palette.focus_fill, china = P.china;
    const stateColour = (mode: "rel" | "atlas"): any => {
      const base: any = mode === "rel"
        ? ["match", ["get", "relation"], "ally", P.rel.ally, "partner", P.rel.partner, "rival", P.rel.rival, "hostile", P.rel.hostile, P.land]
        : Object.keys(P.atlas).length ? ["match", ["get", "fill"], ...Object.entries(P.atlas).flat(), ["coalesce", ["get", "fill"], P.land]] : ["coalesce", ["get", "fill"], P.land];
      return ["case", ["==", ["get", "id"], focusId], focusFill, ["==", ["get", "id"], "china"], china, ["==", ["get", "kind"], "stateless region"], P.stateless, base];
    };
    const halo = { "text-halo-color": P.halo, "text-halo-width": 1.5, "text-halo-blur": 0.4 };
    const vis = (k: string) => ({ visibility: (S.layers.has(k) ? "visible" : "none") as "visible" | "none" });
    const W = (lo: number, hi: number, z0 = 1, z1 = 6): any => ["interpolate", ["exponential", 1.4], ["zoom"], z0, lo, z1, hi];
    const blocMatch = (fallback: string): any => A.alliances.length ? ["match", ["get", "id"], ...A.alliances.flatMap((a) => [a.id, blocColour(a.id)]), fallback] : fallback;
    const blocOffset: any = A.alliances.length ? ["match", ["get", "id"], ...A.alliances.flatMap((a, i) => [a.id, -(1.4 + (i % 4) * 2.6)]), -1.4] : -1.4;
    const activeBlocs: any = ["in", ["get", "id"], ["literal", [...S.blocs]]];
    const cityW = (lo: number, hi: number): any => ["interpolate", ["linear"], ["zoom"], 10, lo, 15, hi];
    const L: LayerSpecification[] = [
      { id: "ocean", type: "background", paint: { "background-color": P.ocean } },
      { id: "grat", type: "line", source: "grat", maxzoom: 7, paint: { "line-color": P.grat, "line-width": ["match", ["get", "k"], "eq", 1.1, 0.6], "line-opacity": 0.9 } },
      // engraved water lining along every coast (drawn under the land, so only the sea side shows)
      { id: "coast-2", type: "line", source: "states", maxzoom: 7, paint: { "line-color": P.coast, "line-width": 0.55, "line-gap-width": W(7, 14), "line-opacity": 0.22 } },
      { id: "coast-1", type: "line", source: "states", maxzoom: 9, paint: { "line-color": P.coast, "line-width": 0.7, "line-gap-width": W(2.6, 5), "line-opacity": 0.42 } },
      { id: "coast-0", type: "line", source: "states", paint: { "line-color": P.coast, "line-width": W(1.1, 2.2) } },
      { id: "states-fill", type: "fill", source: "states", layout: vis("pol"), paint: { "fill-color": ["interpolate", ["linear"], ["zoom"], 6.5, stateColour(S.colour), 8.6, P.cityLand], "fill-opacity": ["case", ["boolean", ["feature-state", "hover"], false], 0.86, 1] } },
      { id: "states-plain", type: "fill", source: "states", layout: { visibility: S.layers.has("pol") ? "none" : "visible" }, paint: { "fill-color": ["interpolate", ["linear"], ["zoom"], 6.5, ["case", ["==", ["get", "id"], focusId], focusFill, P.land], 8.6, P.cityLand] } },
      { id: "subdiv-fill", type: "fill", source: "subdiv", layout: vis("sub"), paint: { "fill-color": ["coalesce", ["get", "colour"], P.ink2], "fill-opacity": ["interpolate", ["linear"], ["zoom"], 6.5, 0.2, 8.5, 0] } },
      { id: "al-fill", type: "fill", source: "alliances", layout: vis("al"), filter: activeBlocs, paint: { "fill-color": blocMatch(P.muted), "fill-opacity": 0.26 } },
      ...(A.relief.world ? [{ id: "relief-world", type: "hillshade", source: "dem-world", maxzoom: 9.5, layout: vis("rel"),
        paint: { "hillshade-method": "igor", "hillshade-exaggeration": 0.42, "hillshade-shadow-color": P.shade, "hillshade-highlight-color": P.light, "hillshade-accent-color": "rgba(0,0,0,0)", "hillshade-illumination-direction": 315, "hillshade-illumination-anchor": "map" } } as LayerSpecification] : []),
      { id: "states-line", type: "line", source: "states", paint: { "line-color": P.border, "line-width": W(0.5, 1.4), "line-opacity": 0.95 } },
      { id: "subdiv-line", type: "line", source: "subdiv", layout: vis("sub"), paint: { "line-color": ["coalesce", ["get", "colour"], P.ink2], "line-width": W(0.8, 1.8), "line-dasharray": [3, 2], "line-opacity": 0.8 } },
      { id: "al-line", type: "line", source: "alliances", layout: { ...vis("al"), "line-join": "round" }, filter: activeBlocs, paint: { "line-color": blocMatch(P.muted), "line-width": W(2, 3.4), "line-offset": blocOffset, "line-opacity": 0.95 } },
      { id: "al-members", type: "line", source: "states", layout: vis("al"), filter: ["in", ["get", "id"], ["literal", []]], paint: { "line-color": P.ink2, "line-width": W(1, 2), "line-dasharray": [1, 1.5], "line-opacity": 0.85 } },
      { id: "focus-glow", type: "line", source: "states", maxzoom: 8, filter: ["==", ["get", "id"], focusId], paint: { "line-color": focusFill, "line-width": W(5, 12), "line-blur": W(4, 9), "line-opacity": 0.55 } },
      { id: "focus-line", type: "line", source: "states", filter: ["==", ["get", "id"], focusId], paint: { "line-color": P.ink, "line-width": W(0.9, 2) } },
      { id: "states-hover", type: "line", source: "states", paint: { "line-color": P.ink, "line-width": ["case", ["boolean", ["feature-state", "sel"], false], 2.4, ["boolean", ["feature-state", "hover"], false], 1.4, 0], "line-opacity": 0.9 } },
      // ---- the capital
      { id: "water", type: "fill", source: "water", minzoom: 7.5, layout: vis("wat"), paint: { "fill-color": P.water, "fill-outline-color": P.waterLine } },
      ...(A.relief.city ? [{ id: "relief-city", type: "hillshade", source: "dem-city", minzoom: 7.5, layout: vis("rel"),
        paint: { "hillshade-method": "igor", "hillshade-exaggeration": 0.5, "hillshade-shadow-color": P.shade, "hillshade-highlight-color": P.light, "hillshade-accent-color": "rgba(0,0,0,0)", "hillshade-illumination-direction": 315, "hillshade-illumination-anchor": "map" } } as LayerSpecification] : []),
      { id: "dist-line", type: "line", source: "dist", minzoom: 9, layout: vis("dist"), paint: { "line-color": P.ink, "line-width": ["case", ["boolean", ["feature-state", "sel"], false], 2.6, ["boolean", ["feature-state", "hover"], false], 1.6, 0.4], "line-opacity": ["case", ["boolean", ["feature-state", "hover"], false], 0.9, ["boolean", ["feature-state", "sel"], false], 0.95, 0.35] } },
      { id: "tl-casing", type: "line", source: "tlines", minzoom: 9, layout: { ...vis("tr"), "line-join": "round", "line-cap": "round" }, filter: ["match", ["get", "mode"], ["rail", "tram", "maglev"], true, false], paint: { "line-color": P.halo, "line-width": ["interpolate", ["linear"], ["zoom"], 10, ["match", ["get", "mode"], "tram", 2.6, 4], 15, ["match", ["get", "mode"], "tram", 6, 9]] } },
      { id: "tl-solid", type: "line", source: "tlines", minzoom: 9, layout: { ...vis("tr"), "line-join": "round", "line-cap": "round" }, filter: ["match", ["get", "mode"], ["cable", "ferry"], false, true], paint: { "line-color": ["coalesce", ["get", "colour"], P.ink], "line-width": ["interpolate", ["linear"], ["zoom"], 10, ["*", ["match", ["get", "mode"], "tram", 0.62, "bus", 0.5, 1], 2.2, ["case", ["boolean", ["feature-state", "hover"], false], 1.5, 1]], 15, ["*", ["match", ["get", "mode"], "tram", 0.62, "bus", 0.5, 1], 5.6, ["case", ["boolean", ["feature-state", "hover"], false], 1.5, 1]]] } },
      { id: "tl-dash", type: "line", source: "tlines", minzoom: 9, layout: { ...vis("tr"), "line-cap": "butt" }, filter: ["match", ["get", "mode"], ["cable", "ferry"], true, false], paint: { "line-color": ["coalesce", ["get", "colour"], P.ink], "line-width": ["interpolate", ["linear"], ["zoom"], 10, ["*", 1.4, ["case", ["boolean", ["feature-state", "hover"], false], 1.6, 1]], 15, ["*", 3.2, ["case", ["boolean", ["feature-state", "hover"], false], 1.6, 1]]], "line-dasharray": [1.6, 1.1] } },
      { id: "dist-3d", type: "fill-extrusion", source: "dist", minzoom: 9, layout: vis("dist"),
        paint: { "fill-extrusion-color": ["coalesce", ["get", "fill"], P.land], "fill-extrusion-height": ["*", ["coalesce", ["get", "height_m"], 6], S.xh], "fill-extrusion-base": 0, "fill-extrusion-opacity": 0.88 * P.extrusionTint, "fill-extrusion-vertical-gradient": true } },
      { id: "sacred-glow", type: "line", source: "sacred", minzoom: 9, layout: vis("sac"), paint: { "line-color": P.sacred, "line-width": cityW(6, 18), "line-blur": cityW(5, 14), "line-opacity": 0.8 } },
      { id: "sacred-3d", type: "fill-extrusion", source: "sacred", minzoom: 9, layout: vis("sac"),
        paint: { "fill-extrusion-color": P.sacred, "fill-extrusion-height": ["*", sacredH, S.xh], "fill-extrusion-base": 0, "fill-extrusion-opacity": 0.96 } },
      { id: "tst", type: "circle", source: "tstations", minzoom: 11, layout: vis("tr"), paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 11, ["*", ["case", ["get", "interchange"], 1.5, 1], 1.2], 15, ["*", ["case", ["get", "interchange"], 1.5, 1], 3.4]], "circle-color": P.station, "circle-stroke-color": P.stationStroke, "circle-stroke-width": ["case", ["get", "interchange"], 1.6, 1] } },
      { id: "lm", type: "circle", source: "landmarks", minzoom: 11.5, layout: vis("lm"), paint: { "circle-radius": cityW(1.6, 3.6), "circle-color": ["case", ["boolean", ["get", "outside_plan"], false], P.halo, P.ink], "circle-stroke-color": ["case", ["boolean", ["get", "outside_plan"], false], P.ink, P.halo], "circle-stroke-width": 1.4 } },
      // ---- world overlays
      { id: "routes-line", type: "line", source: "routes", maxzoom: CITY_Z, layout: { ...vis("rt"), "line-join": "round", "line-cap": "round" },
        paint: { "line-color": ["case", ["boolean", ["get", "focus"], false], acc, P.routeOther], "line-width": ["interpolate", ["exponential", 1.4], ["zoom"], 1, ["*", ["match", ["get", "volume"], "high", 1.9, "medium", 1.25, 0.8], 1.4, ["case", ["boolean", ["feature-state", "hover"], false], 1.7, 1]], 6, ["*", ["match", ["get", "volume"], "high", 1.9, "medium", 1.25, 0.8], 3.4, ["case", ["boolean", ["feature-state", "hover"], false], 1.7, 1]]], "line-opacity": ["case", ["boolean", ["feature-state", "hover"], false], 1, 0.78] } },
      { id: "routes-arrows", type: "symbol", source: "routes", maxzoom: CITY_Z, layout: { ...vis("rt"), "symbol-placement": "line", "symbol-spacing": 110, "text-field": "›", "text-font": F.sansB, "text-size": ["match", ["get", "volume"], "high", 19, "medium", 16, 13], "text-keep-upright": false, "text-allow-overlap": true, "text-ignore-placement": true, "text-rotation-alignment": "map", "text-offset": [0, -0.08] },
        paint: { "text-color": ["case", ["boolean", ["get", "focus"], false], acc, P.routeOther], "text-halo-color": P.halo, "text-halo-width": 1.2 } },
      { id: "flow", type: "circle", source: "flow", maxzoom: CITY_Z, layout: vis("rt"), paint: { "circle-radius": ["match", ["get", "volume"], "high", 3.1, "medium", 2.5, 1.9], "circle-color": ["case", ["boolean", ["get", "focus"], false], acc, P.routeOther], "circle-stroke-color": P.halo, "circle-stroke-width": 1.2 } },
      { id: "routes-hit", type: "line", source: "routes", maxzoom: CITY_Z, layout: vis("rt"), paint: { "line-color": "#000", "line-opacity": 0, "line-width": 14 } },
      { id: "mil", type: "circle", source: "mil", maxzoom: CITY_Z, layout: vis("mil"), paint: { "circle-radius": W(3, 5.5), "circle-color": P.halo, "circle-stroke-color": ["coalesce", ["get", "col"], P.ink2], "circle-stroke-width": W(1.8, 3) } },
      { id: "mil-core", type: "circle", source: "mil", maxzoom: CITY_Z, layout: vis("mil"), paint: { "circle-radius": W(0.9, 1.6), "circle-color": ["coalesce", ["get", "col"], P.ink2] } },
      { id: "cities", type: "circle", source: "cities", maxzoom: CITY_Z + 0.5, layout: vis("cit"),
        paint: {
          "circle-radius": ["interpolate", ["linear"], ["zoom"], 1, ["+", 1, ["*", 0.75, ["sqrt", ["coalesce", ["get", "pop_m"], 0.3]]]], 6, ["+", 2.2, ["*", 2.4, ["sqrt", ["coalesce", ["get", "pop_m"], 0.3]]]]],
          "circle-color": ["case", ["boolean", ["get", "capital"], false], P.ink, P.cityFill],
          "circle-stroke-color": ["case", ["all", ["boolean", ["get", "capital"], false], ["boolean", ["get", "focus"], false]], acc, ["boolean", ["get", "capital"], false], P.halo, P.ink2],
          "circle-stroke-width": ["case", ["all", ["boolean", ["get", "capital"], false], ["boolean", ["get", "focus"], false]], 2.6, 1],
          "circle-opacity": 0.92,
        } },
      { id: "flash-pulse", type: "circle", source: "flash", maxzoom: CITY_Z, layout: vis("fp"), paint: { "circle-radius": 10, "circle-color": "rgba(0,0,0,0)", "circle-stroke-color": P.flash, "circle-stroke-width": 1.5, "circle-stroke-opacity": 0 } },
      { id: "flash", type: "circle", source: "flash", maxzoom: CITY_Z, layout: vis("fp"), paint: { "circle-radius": W(7, 10), "circle-color": P.flash, "circle-stroke-color": P.halo, "circle-stroke-width": 1.5 } },
      { id: "flash-n", type: "symbol", source: "flash", maxzoom: CITY_Z, layout: { ...vis("fp"), "text-field": ["to-string", ["get", "n"]], "text-font": F.sansB, "text-size": W(9.5, 12), "text-allow-overlap": true, "text-ignore-placement": true, "text-offset": [0, 0.05] }, paint: { "text-color": "#fff8f0" } },
      // ---- labels
      { id: "lbl-sub", type: "symbol", source: "subdiv-labels", minzoom: 2.6, maxzoom: CITY_Z, layout: { ...vis("sub"), "text-field": ["get", "name"], "text-font": F.serifI, "text-size": W(11, 15, 2.6, 6), "text-letter-spacing": 0.06, "text-max-width": 8 }, paint: { "text-color": ["coalesce", ["get", "ink"], P.ink2], ...halo } },
      { id: "lbl-states-s", type: "symbol", source: "state-labels", minzoom: 3.6, maxzoom: CITY_Z, filter: ["all", ["<", ["get", "area"], 160000], ["!=", ["get", "focus"], true]], layout: stLabel(9, 12.5, 3.6, 7), paint: stPaint() },
      { id: "lbl-states-m", type: "symbol", source: "state-labels", minzoom: 2.2, maxzoom: CITY_Z, filter: ["all", [">=", ["get", "area"], 160000], ["<", ["get", "area"], 1400000], ["!=", ["get", "focus"], true]], layout: stLabel(9.5, 14, 2.2, 6.5), paint: stPaint() },
      { id: "lbl-states-l", type: "symbol", source: "state-labels", maxzoom: CITY_Z, filter: ["all", [">=", ["get", "area"], 1400000], ["!=", ["get", "focus"], true]], layout: stLabel(10, 17, 1, 6), paint: stPaint() },
      { id: "lbl-cities-m", type: "symbol", source: "cities", minzoom: 3.4, maxzoom: CITY_Z + 0.3, filter: ["!", ["any", ["boolean", ["get", "capital"], false], [">=", ["coalesce", ["get", "pop_m"], 0], 6]]], layout: cityLabel(10.5, 13.5), paint: { "text-color": P.ink2, ...halo } },
      { id: "lbl-cities", type: "symbol", source: "cities", minzoom: 1.6, maxzoom: CITY_Z + 0.3, filter: ["any", ["boolean", ["get", "capital"], false], [">=", ["coalesce", ["get", "pop_m"], 0], 6]], layout: cityLabel(11, 15), paint: { "text-color": P.ink, ...halo } },
      { id: "lbl-focus", type: "symbol", source: "state-labels", maxzoom: CITY_Z, filter: ["==", ["get", "focus"], true], layout: { "text-field": ["get", "name"], "text-font": F.serifB, "text-size": W(17, 30, 1, 5), "text-letter-spacing": 0.02, "text-max-width": 9, "text-padding": 6, "symbol-sort-key": -1 }, paint: { "text-color": P.ink, "text-halo-color": P.haloSoft, "text-halo-width": 2.4, "text-halo-blur": 1 } },
      { id: "lbl-dist", type: "symbol", source: "dist-labels", minzoom: 9.8, maxzoom: 15, layout: { ...vis("dist"), "text-field": ["get", "name"], "text-font": F.sansB, "text-size": cityW(9.5, 12.5), "text-transform": "uppercase", "text-letter-spacing": 0.08, "text-max-width": 8, "text-padding": 4 }, paint: { "text-color": P.ink2, ...halo } },
      { id: "lbl-lm", type: "symbol", source: "landmarks", minzoom: 12.6, layout: { ...vis("lm"), "text-field": ["get", "name"], "text-font": F.sansM, "text-size": 12, "text-variable-anchor": ["left", "right", "top", "bottom"], "text-radial-offset": 0.7, "text-max-width": 9, "symbol-sort-key": ["-", 0, ["coalesce", ["get", "height_m"], 0]] }, paint: { "text-color": P.ink, ...halo } },
      { id: "lbl-tst", type: "symbol", source: "tstations", minzoom: 13.4, layout: { ...vis("tr"), "text-field": ["get", "name"], "text-font": F.sans, "text-size": 11, "text-variable-anchor": ["right", "left", "top", "bottom"], "text-radial-offset": 0.75, "text-max-width": 8, "symbol-sort-key": ["case", ["get", "interchange"], 0, 1] }, paint: { "text-color": P.ink2, ...halo } },
      { id: "lbl-sacred", type: "symbol", source: "sacred", minzoom: 11.2, layout: { ...vis("sac"), "text-field": ["concat", ["slice", ["get", "name"], 0, ["index-of", " (", ["concat", ["get", "name"], " ("]]], "\nthe one sacred zone"], "text-font": F.serifI, "text-size": cityW(12, 16), "text-offset": [0, -1.6], "text-allow-overlap": true, "symbol-placement": "point" }, paint: { "text-color": P.ink, "text-halo-color": P.haloSoft, "text-halo-width": 2.2, "text-halo-blur": 0.8 } },
    ];
    return L;
    function stLabel(lo: number, hi: number, z0: number, z1: number): any {
      return {
        ...vis("pol"), visibility: "visible",
        "text-field": ["get", "name"],
        "text-font": ["case", ["==", ["get", "kind"], "stateless region"], ["literal", F.serifI], ["literal", F.sansB]],
        "text-transform": ["case", ["==", ["get", "kind"], "stateless region"], "none", "uppercase"],
        "text-size": ["interpolate", ["linear"], ["zoom"], z0, ["*", lo, ["case", ["==", ["get", "kind"], "great power"], 1.12, 1]], z1, ["*", hi, ["case", ["==", ["get", "kind"], "great power"], 1.12, 1]]],
        "text-letter-spacing": ["case", ["==", ["get", "kind"], "stateless region"], 0.02, 0.11],
        "text-max-width": 7, "text-padding": 3, "symbol-sort-key": ["-", 0, ["get", "area"]],
      };
    }
    function stPaint(): any {
      return { "text-color": ["case", ["==", ["get", "kind"], "stateless region"], P.muted, ["==", ["get", "kind"], "great power"], P.ink, P.ink2], ...halo };
    }
    function cityLabel(lo: number, hi: number): any {
      return {
        ...vis("cit"),
        "text-field": ["get", "name"],
        "text-font": ["case", ["boolean", ["get", "capital"], false], ["literal", F.sansM], ["literal", F.sans]],
        "text-size": ["interpolate", ["linear"], ["zoom"], 2, lo, 7, hi],
        "text-variable-anchor": ["left", "right", "top", "bottom"], "text-radial-offset": 0.65, "text-justify": "auto",
        "text-max-width": 9, "symbol-sort-key": ["-", 0, ["+", ["coalesce", ["get", "pop_m"], 0], ["case", ["boolean", ["get", "capital"], false], 100, 0], ["case", ["boolean", ["get", "focus"], false], 50, 0]]],
      };
    }
  }
  function skyOf(P: Pal): any {
    return { "sky-color": P.sky, "horizon-color": P.horizon, "fog-color": P.sky, "sky-horizon-blend": 0.6, "horizon-fog-blend": 0.6, "fog-ground-blend": 0.7, "atmosphere-blend": ["interpolate", ["linear"], ["zoom"], 0, 1, 5, 0.8, 7, 0] };
  }

  // ---------------------------------------------------------------- loading
  await new Promise<void>((res) => (map.loaded() ? res() : map.once("load", () => res())));
  const src = (id: string) => map.getSource(id) as maplibregl.GeoJSONSource | undefined;

  const [st, sub, rt, fp, mil, cit] = await Promise.all(["states", "subdivisions", "routes", "flashpoints", "military", "cities"].map(get));
  data.states = st;
  for (const f of st.features) states.set(f.properties!.id, f.properties!);
  src("states")!.setData(st);
  src("state-labels")!.setData(pts(A.labels.states, (id, v) => {
    const p = states.get(id);
    return p ? { id, name: p.name, kind: p.kind, relation: p.relation, area: v[2], focus: id === focusId } : null;
  }));
  src("subdiv")!.setData(sub);
  src("subdiv-labels")!.setData(pts(A.labels.subdivisions || {}, (name) => {
    const f = sub.features.find((x) => x.properties?.name === name);
    return { name, ink: currentTheme() === "dark" ? null : f?.properties?.colour ?? null };
  }));
  for (const f of rt.features) if (f.geometry?.type === "LineString") {
    const c = f.geometry.coordinates as number[][];
    routes.set(f.properties!.id, { p: f.properties!, c, d: measure(c) });
  }
  src("routes")!.setData(rt);
  src("flash")!.setData(fp);
  const milCol = () => ({ ...mil, features: mil.features.map((f) => {
    const s = states.get(f.properties?.state);
    const col = f.properties?.state === focusId ? accent() : f.properties?.state === "china" ? P.china : P.rel[s?.relation] && s?.relation !== "neutral" ? P.rel[s!.relation] : P.ink2;
    return { ...f, properties: { ...f.properties, col, stateName: s?.name || f.properties?.state } };
  }) });
  data.mil = mil;
  src("mil")!.setData(milCol());
  src("cities")!.setData(cit);
  slot.dataset.ready = "ok";

  // capital layers next (small), alliances only when first shown
  const cityLoad = Promise.all(["city_districts", "city_water", "city_sacred", "city_landmarks", "transit_lines", "transit_stations"].map(get)).then(([d, w, s, l, tl, ts]) => {
    data.dist = d;
    src("dist")!.setData(d);
    src("dist-labels")!.setData(pts(A.labels.districts || {}, (id) => {
      const f = d.features.find((x) => x.properties?.id === id);
      return f ? { id, name: String(f.properties!.name).replace(/\s*\(.*\)$/, "") } : null;
    }));
    src("water")!.setData(w);
    src("sacred")!.setData(s);
    data.sacred = s;
    const ring = (s.features[0]?.geometry as any)?.coordinates?.[0] as number[][] | undefined;
    if (ring?.length) {
      const cx = ring.reduce((a, p) => a + p[0], 0) / ring.length, cy = ring.reduce((a, p) => a + p[1], 0) / ring.length;
      const inside = (r: number[][]) => { let c = false; for (let i = 0, j = r.length - 1; i < r.length; j = i++) if ((r[i][1] > cy) !== (r[j][1] > cy) && cx < ((r[j][0] - r[i][0]) * (cy - r[i][1])) / (r[j][1] - r[i][1]) + r[i][0]) c = !c; return c; };
      const host = d.features.find((f) => ((f.geometry as any)?.type === "Polygon" ? [(f.geometry as any).coordinates] : (f.geometry as any)?.coordinates || []).some((poly: number[][][]) => inside(poly[0])));
      sacredH = Math.max(12, (Number(host?.properties?.height_m) || 0) + 4);
      map.setPaintProperty("sacred-3d", "fill-extrusion-height", ["*", sacredH, S.xh]);
    }
    src("landmarks")!.setData(l);
    for (const f of tl.features) lines.set(f.properties!.id, f.properties!);
    src("tlines")!.setData(tl);
    src("tstations")!.setData(ts);
  });
  let allianceLoad: Promise<void> | null = null;
  function loadAlliances() {
    if (!has("alliances")) return Promise.resolve();
    return (allianceLoad ??= get("alliances").then((al) => {
      data.alliances = al;
      src("alliances")!.setData(al);
      applyBlocs();
    }));
  }

  // ---------------------------------------------------------------- controls
  const setVis = (id: string, on: boolean) => map.getLayer(id) && map.setLayoutProperty(id, "visibility", on ? "visible" : "none");
  const GROUPS: Record<string, string[]> = {
    pol: ["states-fill"], sub: ["subdiv-fill", "subdiv-line", "lbl-sub"], rt: ["routes-line", "routes-arrows", "flow", "routes-hit"],
    al: ["al-fill", "al-line", "al-members"], fp: ["flash", "flash-n", "flash-pulse"], mil: ["mil", "mil-core"],
    cit: ["cities", "lbl-cities", "lbl-cities-m"], rel: ["relief-world", "relief-city"], dist: ["dist-3d", "dist-line", "lbl-dist"],
    wat: ["water"], sac: ["sacred-3d", "sacred-glow", "lbl-sacred"], lm: ["lm", "lbl-lm"], tr: ["tl-casing", "tl-solid", "tl-dash", "tst", "lbl-tst"],
  };
  function applyLayer(k: string) {
    const on = S.layers.has(k);
    if (k === "globe") { syncProjection(); if (map.getZoom() < 5) worldView(); return; }
    if (k === "ter") return applyTerrain();
    for (const id of GROUPS[k] || []) setVis(id, on);
    if (k === "pol") setVis("states-plain", !on);
    if (k === "al" && on) loadAlliances().then(() => {
      if (S.blocs.size) return;
      // start with the Indigenous state's first bloc that has its own outline
      const mine = (data.alliances?.features || []).find((f) => f.geometry && arr(f.properties?.members).includes(focusId));
      S.blocs.add(mine?.properties?.id || A.alliances[0]?.id);
      syncBlocInputs(); applyBlocs(); renderLegend(); writeHash();
    });
    if (k === "al" && map.getLayer("states-fill")) map.setPaintProperty("states-fill", "fill-opacity", on ? 0.45 : ["case", ["boolean", ["feature-state", "hover"], false], 0.86, 1]);
    if (k === "rt") flowLoop();
  }
  for (const input of qa<HTMLInputElement>("input[data-layer]")) {
    const k = input.dataset.layer!;
    input.checked = k === "globe" ? S.globe : S.layers.has(k);
    input.addEventListener("change", () => {
      if (k === "globe") S.globe = input.checked;
      else if (input.checked) S.layers.add(k); else S.layers.delete(k);
      applyLayer(k);
      renderLegend();
      writeHash();
    });
  }

  // colour by
  for (const b of qa<HTMLButtonElement>("[data-colour]")) {
    b.setAttribute("aria-pressed", String(b.dataset.colour === S.colour));
    b.addEventListener("click", () => {
      S.colour = b.dataset.colour as "rel" | "atlas";
      for (const x of qa<HTMLButtonElement>("[data-colour]")) x.setAttribute("aria-pressed", String(x === b));
      restyle();
      renderLegend();
      writeHash();
    });
  }
  // blocs
  const blocsBtn = q<HTMLButtonElement>("[data-blocs-toggle]");
  blocsBtn?.addEventListener("click", () => {
    const ul = q("#am-blocs")!;
    ul.hidden = !ul.hidden;
    blocsBtn.setAttribute("aria-expanded", String(!ul.hidden));
  });
  function syncBlocInputs() {
    for (const i of qa<HTMLInputElement>("input[data-bloc]")) {
      i.checked = S.blocs.has(i.dataset.bloc!);
      i.closest("label")!.style.setProperty("--sw", blocColour(i.dataset.bloc!));
    }
  }
  function applyBlocs() {
    const ids = [...S.blocs];
    for (const id of ["al-fill", "al-line"]) map.getLayer(id) && map.setFilter(id, ["in", ["get", "id"], ["literal", ids]]);
    // blocs drawn through their members (no merged outline in the export)
    const members = new Set<string>();
    for (const f of data.alliances?.features || []) if (!f.geometry && S.blocs.has(f.properties?.id)) for (const m of arr(f.properties?.members)) members.add(m);
    map.getLayer("al-members") && map.setFilter("al-members", ["in", ["get", "id"], ["literal", [...members]]]);
  }
  for (const i of qa<HTMLInputElement>("input[data-bloc]")) {
    i.addEventListener("change", () => {
      if (i.checked) S.blocs.add(i.dataset.bloc!); else S.blocs.delete(i.dataset.bloc!);
      if (S.blocs.size && !S.layers.has("al")) { S.layers.add("al"); q<HTMLInputElement>('input[data-layer="al"]')!.checked = true; applyLayer("al"); }
      loadAlliances().then(applyBlocs);
      renderLegend();
      writeHash();
    });
  }
  syncBlocInputs();
  if (S.layers.has("al") || S.blocs.size) loadAlliances();

  // height scale
  for (const b of qa<HTMLButtonElement>("[data-xh]")) {
    b.setAttribute("aria-pressed", String(Number(b.dataset.xh) === S.xh));
    b.addEventListener("click", () => {
      S.xh = Number(b.dataset.xh);
      for (const x of qa<HTMLButtonElement>("[data-xh]")) x.setAttribute("aria-pressed", String(x === b));
      map.setPaintProperty("dist-3d", "fill-extrusion-height", ["*", ["coalesce", ["get", "height_m"], 6], S.xh]);
      map.setPaintProperty("sacred-3d", "fill-extrusion-height", ["*", sacredH, S.xh]);
      renderLegend();
      writeHash();
    });
  }

  // the globe for the world; flat (mercator) near the capital, where 3D districts, terrain and labels behave best
  let proj = S.globe ? "globe" : "mercator";
  let terrainOn = false;
  function syncProjection() {
    const want = S.globe && map.getZoom() < 7.2 ? "globe" : "mercator";
    if (want === proj) return;
    if (map.isMoving()) { map.once("moveend", syncProjection); return; } // never mid-flight
    if (want === "globe" && terrainOn) { terrainOn = false; map.setTerrain(null); groundUnderTerrain(); }
    proj = want;
    map.setProjection({ type: want as "globe" | "mercator" });
    applyTerrain();
  }
  // never inside the render loop (a camera animation fires "zoom" mid-frame)
  let projQueued = false;
  map.on("zoom", () => { if (!projQueued) { projQueued = true; setTimeout(() => { projQueued = false; syncProjection(); }, 0); } });
  syncProjection();

  // terrain only near the capital (the detailed elevation covers the valley, not the world)
  // beyond the edge of the relief tiles a tilted camera can see past the terrain mesh: paint that void as land, not sea
  // (only with terrain, which is only built for inland capitals with real relief)
  function groundUnderTerrain() { map.setPaintProperty("ocean", "background-color", terrainOn ? P.cityLand : P.ocean); }
  function applyTerrain() {
    const want = !!A.relief.city && S.layers.has("ter") && map.getZoom() >= CITY_Z - 1 && proj === "mercator" && !map.isMoving();
    if (want === terrainOn) return;
    terrainOn = want;
    map.setTerrain(want ? { source: "dem-terrain", exaggeration: 1 } : null);
    groundUnderTerrain();
  }
  map.on("moveend", applyTerrain);

  // panels on small screens
  const layersBtn = q<HTMLButtonElement>("[data-layers-toggle]")!;
  const setLayersOpen = (open: boolean) => {
    if (small()) { stage.classList.toggle("layers-open", open); stage.classList.remove("layers-closed"); }
    else { stage.classList.toggle("layers-closed", !open); stage.classList.remove("layers-open"); }
    layersBtn.setAttribute("aria-expanded", String(open));
    repad();
  };
  setLayersOpen(false); // the map first; the layers open on demand
  layersBtn.addEventListener("click", () => setLayersOpen(layersBtn.getAttribute("aria-expanded") !== "true"));
  q("[data-layers-close]")?.addEventListener("click", () => { setLayersOpen(false); layersBtn.focus(); });

  // ---------------------------------------------------------------- views
  const fly = (o: maplibregl.FlyToOptions & { duration?: number }) => {
    if (o.duration == null) delete o.duration; // an explicit undefined duration breaks flyTo
    return reduced() ? map.jumpTo(o) : map.flyTo({ curve: 1.5, speed: 0.9, essential: false, ...o });
  };
  function worldView(duration?: number) {
    if (terrainOn) { terrainOn = false; map.setTerrain(null); groundUnderTerrain(); }
    fly({ ...worldCam(), duration });
  }
  /** the capital seen obliquely: centred where the cartographer centred it, turned so that its main axis (the
   *  principal axis of the district outlines) runs diagonally away from the viewer */
  function cityCam(pitch = 58, extraBearing = 0) {
    const c0 = A.view.city!.center;
    const zoom = A.view.city!.zoom + 0.45 + zAdj() * 0.5;
    const pts: number[][] = [];
    for (const f of data.dist?.features || []) for (const ring of (f.geometry as any)?.coordinates || []) for (const p of ring) pts.push(p);
    if (pts.length < 3) return { center: c0 as [number, number], zoom, pitch, bearing: -20 + extraBearing };
    const k = Math.cos((c0[1] * Math.PI) / 180);
    let mx = 0, my = 0;
    for (const p of pts) { mx += p[0] * k; my += p[1]; }
    mx /= pts.length; my /= pts.length;
    let sxx = 0, syy = 0, sxy = 0;
    for (const p of pts) { const dx = p[0] * k - mx, dy = p[1] - my; sxx += dx * dx; syy += dy * dy; sxy += dx * dy; }
    const theta = 0.5 * Math.atan2(2 * sxy, sxx - syy); // main axis, radians from east, counter-clockwise
    const elong = Math.sqrt(Math.max(sxx, syy) / Math.max(1e-12, Math.min(sxx, syy)));
    let bearing = -(theta * 180) / Math.PI - (elong > 1.4 ? 40 : 20); // axis left to right, then turned to a diagonal
    bearing = ((bearing + 540) % 360) - 180;
    if (bearing > 90) bearing -= 180;
    if (bearing < -90) bearing += 180;
    // large capitals (Tenochtitlan's 2,000 km2) need a wider frame than the cartographer's default zoom
    const fit = A.capital.bbox ? map.cameraForBounds(lngLatBounds(A.capital.bbox), { bearing, padding: 10 })?.zoom : null;
    const z = fit != null ? Math.max(Math.min(zoom, fit + 1.0), A.view.city!.zoom - 1.1) : zoom;
    return { center: c0 as [number, number], zoom: z, pitch, bearing: bearing + extraBearing };
  }
  async function cityView(duration?: number) {
    if (!A.view.city) return;
    await cityLoad;
    fly({ ...cityCam(), duration }); // terrain and the flat projection follow on arrival
  }
  const modeBtns = qa<HTMLButtonElement>("[data-mode]");
  for (const b of modeBtns) b.addEventListener("click", () => { stopStory(); b.dataset.mode === "city" ? cityView() : worldView(); });
  const syncMode = () => {
    const city = map.getZoom() >= CITY_Z;
    for (const b of modeBtns) b.setAttribute("aria-pressed", String((b.dataset.mode === "city") === city));
    stage.classList.toggle("is-city", city);
  };
  let wasCity = map.getZoom() >= CITY_Z;
  map.on("zoomend", () => {
    syncMode(); renderLegend();
    const city = map.getZoom() >= CITY_Z;
    if (city !== wasCity && !S.sel && !storyOn) select(null);
    wasCity = city;
  });

  // ---------------------------------------------------------------- hover and click
  const PICK = ["flash", "mil", "lm", "tst", "tl-solid", "tl-dash", "cities", "routes-hit", "sacred-3d", "dist-3d", "states-fill", "states-plain"];
  let hover: { source: string; id: string | number } | null = null;
  let sel: { source: string; id: string | number } | null = null;
  const setHover = (h: typeof hover) => {
    if (hover && (hover.source !== h?.source || hover.id !== h?.id)) map.setFeatureState(hover, { hover: false });
    hover = h;
    if (h) map.setFeatureState(h, { hover: true });
  };
  function pick(point: maplibregl.PointLike) {
    const layersOn = PICK.filter((id) => map.getLayer(id) && map.getLayoutProperty(id, "visibility") !== "none");
    const fs = map.queryRenderedFeatures(point, { layers: layersOn });
    fs.sort((a, b) => PICK.indexOf(a.layer.id) - PICK.indexOf(b.layer.id));
    return fs[0] as MapGeoJSONFeature | undefined;
  }
  const tipOf = (f: MapGeoJSONFeature): string => {
    const p = f.properties as Props;
    switch (f.layer.id) {
      case "flash": return `<span class="k">Flashpoint ${esc(p.n)}</span><b>${esc(p.name)}</b>`;
      case "mil": return `<span class="k">Military · ${esc(p.stateName)}</span><b>${esc(p.name)}</b>`;
      case "lm": return `<span class="k">Landmark${p.height_m ? ` · ${esc(p.height_m)} m` : ""}</span><b>${esc(p.name)}</b>`;
      case "tst": return `<span class="k">Station${p.interchange ? " · interchange" : ""}</span><b>${esc(p.name)}</b>`;
      case "tl-solid": case "tl-dash": return `<span class="k">${esc(MODE_LABEL[p.mode] || p.mode)}</span><b>${esc(p.name)}</b>`;
      case "cities": return `<span class="k">${p.capital ? "Capital" : "City"}${p.pop_m ? ` · ${num(p.pop_m)} M` : ""}</span><b>${esc(p.name)}</b>`;
      case "routes-hit": { const r = routes.get(p.id)?.p || p; return `<span class="k">Trade route · ${esc(r.volume)} volume</span><b>${esc(r.name)}</b><br>${arr(r.goods).slice(0, 6).map(esc).join(", ")}`; }
      case "dist-3d": return `<span class="k">District · ${esc(p.use)} · ${esc(p.height_m)} m roofs</span><b>${esc(p.name)}</b>`;
      case "sacred-3d": return `<span class="k">The one sacred zone</span><b>${esc(p.name)}</b>`;
      default: { const s = states.get(p.id) || p; return `<span class="k">${esc(s.kind)}${s.relation && s.relation !== "self" ? ` · ${esc(s.relation)}` : ""}</span><b>${esc(s.name)}</b>${s.population_m ? ` · ${num(s.population_m, 0)} M people` : ""}`; }
    }
  };
  const sourceOf = (f: MapGeoJSONFeature) => (["states-fill", "states-plain"].includes(f.layer.id) ? "states" : f.layer.id === "routes-hit" ? "routes" : f.layer.id === "dist-3d" ? "dist" : f.layer.id.startsWith("tl-") ? "tlines" : null);
  map.on("mousemove", (e) => {
    if (storyOn) return;
    const f = pick(e.point);
    map.getCanvas().style.cursor = f ? "pointer" : "";
    const s = f && sourceOf(f);
    setHover(f && s && f.id != null ? { source: s, id: f.id } : null);
    if (!f) { tip.hidden = true; return; }
    tip.innerHTML = tipOf(f);
    tip.hidden = false;
    const r = stage.getBoundingClientRect(), w = tip.offsetWidth, h = tip.offsetHeight;
    let x = e.point.x + 14, y = e.point.y + 14;
    if (x + w > r.width - 8) x = e.point.x - w - 14;
    if (y + h > r.height - 8) y = e.point.y - h - 14;
    tip.style.left = `${x}px`; tip.style.top = `${y}px`;
  });
  map.getCanvas().addEventListener("mouseleave", () => { tip.hidden = true; setHover(null); });
  map.on("click", (e) => {
    if (storyOn) return;
    tip.hidden = true;
    const f = pick(e.point);
    if (!f) return select(null);
    const p = f.properties as Props;
    switch (f.layer.id) {
      case "flash": return select(`fp:${p.n}`);
      case "mil": return select(`mil:${p.name}`);
      case "lm": return select(`lm:${p.name}`);
      case "tst": return select(`st:${p.name}`);
      case "tl-solid": case "tl-dash": return select(`line:${p.id}`);
      case "cities": return select(`city:${p.name}`);
      case "routes-hit": return select(`route:${p.id}`);
      case "dist-3d": return select(`dist:${p.id}`);
      case "sacred-3d": return select(`sacred:1`);
      default: return select(`state:${p.id}`);
    }
  });

  // ---------------------------------------------------------------- the details panel
  /** the Indigenous state's people and area, labelled whole vs core where the canon counts both */
  const focusFacts = () => {
    const f = A.focus;
    if (!f) return "";
    const whole = f.whole_label && (f.population_whole_m != null || f.area_whole_km2 != null);
    const pop = whole ? f.population_whole_m ?? f.population_m : f.population_m;
    const area = whole ? f.area_whole_km2 ?? f.area_core_km2 ?? f.area_km2 : f.area_core_km2 ?? f.area_km2;
    const core = whole ? ` (${esc(f.whole_label!)}; ${esc(f.core_label || "core")} ${num(f.population_m, 1)} million${f.area_core_km2 ?? f.area_km2 ? ` on ${num((f.area_core_km2 ?? f.area_km2)! / 1e6, 2)} million km²` : ""})` : "";
    return `${num(pop, 0)} million people${area ? ` on ${num(area / 1e6, 2)} million km²` : ""}${core}`;
  };
  const chip = (text: string, sw?: string, title?: string) => `<span class="chip"${title ? ` title="${esc(title)}"` : ""}>${sw ? `<i style="--sw:${sw}"></i>` : ""}${esc(text)}</span>`;
  const top = (k: string, t: string, loc = "") => `<div class="ic-top"><p class="ic-k">${k}</p><button type="button" class="x" data-close aria-label="Close details">×</button></div><h3>${esc(t)}${loc ? `<span class="loc">${esc(loc)}</span>` : ""}</h3>`;
  const relColour = (id: string, rel?: string) => (id === focusId ? A.palette.focus_fill : id === "china" ? P.china : rel && P.rel[rel] ? P.rel[rel] : P.land);
  const linkTo = (u: string | null | undefined, label: string) => (u ? `<a class="more-link" href="${esc(local(u))}">${esc(label)} <span>→</span></a>` : "");
  const allianceName = new Map(A.alliances.map((a) => [a.id, a.name]));

  function summaryCity() {
    const c = A.capital;
    return `${top(`Capital of ${esc(A.focus?.name || A.universe)} · ${A.year}`, c.name || "")}
      <div class="stat"><div><b>${num(c.population_m)}</b><span>million people</span></div><div><b>${num(c.districts, 0)}</b><span>districts</span></div><div><b>${num(c.transit_lines, 0)}</b><span>transit lines</span></div></div>
      <p class="ic-note">${c.area_km2 ? `${num(c.area_km2, 0)} km² of districts, ` : ""}typical district roofs up to ${num(c.max_height_m, 0)} m (single towers rise higher)${c.stations ? `, ${num(c.stations, 0)} stations` : ""}${c.sacred ? `; one sacred zone, ${esc(c.sacred.name.replace(/\s*\(.*\)\s*$/, ""))}` : ""}. Heights are drawn ${S.xh === 1 ? "true to scale" : `×${S.xh}`}.</p>
      <p class="hint">Click a district, a line, a station or a landmark for its card. Drag with the right button (two fingers on a phone) to tilt and turn.</p>
      <div class="links">${linkTo(A.links.city, `${c.name || "The capital"}: the city section`)}${linkTo(A.links.transport, "Transport")}</div>`;
  }
  function summary() {
    if (map.getZoom() >= CITY_Z && A.view.city) return summaryCity();
    const rels = A.counts.relations;
    const total = Object.values(rels).reduce((a, b) => a + b, 0) || 1;
    const bar = RELATIONS.filter((r) => rels[r]).map((r) => `<i style="--sw:${r === "self" ? A.palette.focus_fill : P.rel[r] || P.land};flex:${rels[r] / total}" title="${esc(REL_LABEL[r])}: ${rels[r]}"></i>`).join("");
    return `${top(`${esc(A.name)} world · ${A.year}`, A.universe)}
      <div class="stat"><div><b>${num(A.counts.states, 0)}</b><span>states</span></div><div><b>${A.counts.world_population_m ? num(A.counts.world_population_m / 1000, 2) : "–"}</b><span>billion people</span></div><div><b>${num(A.counts.trade_routes, 0)}</b><span>trade routes</span></div></div>
      ${A.focus ? `<p class="ic-note"><b>${esc(A.focus.name)}</b>: ${focusFacts()}, capital ${esc(A.focus.capital || A.capital.name)}${A.capital.population_m ? ` (${num(A.capital.population_m)} M)` : ""}.</p>` : ""}
      <div class="rels"><span class="hint">Relations to ${esc(A.focus?.name || "the Indigenous state")}</span><div class="relbar" role="img" aria-label="${RELATIONS.filter((r) => rels[r]).map((r) => `${REL_LABEL[r]} ${rels[r]}`).join(", ")}">${bar}</div></div>
      <p class="hint">Point at a state, route or line; click for its card. Drag with the right button (two fingers on a phone) to tilt and turn.</p>
      <div class="links">${linkTo(A.links.geopolitics, "Geopolitics")}${linkTo(A.links.city, A.capital.name || "The capital")}</div>`;
  }
  function card(key: string): string | null {
    const [kind, ...rest] = key.split(":");
    const id = rest.join(":");
    if (kind === "state") {
      const s = states.get(id);
      if (!s) return null;
      const area = A.labels.states[id]?.[2];
      const al = arr(s.alliances).map((a: string) => allianceName.get(a) || a);
      return `${top(`${esc(s.kind)}${s.continent ? ` · ${esc(s.continent)}` : ""}`, s.name, s.name_local && s.name_local !== s.name ? s.name_local : "")}
        <div class="chips">${chip(id === focusId ? "The Indigenous state" : REL_LABEL[s.relation] || s.relation || "–", relColour(id, s.relation))}${s.tag ? chip(s.tag, undefined, TAG[s.tag]) : ""}${id === "china" ? chip("China", P.china) : ""}</div>
        <dl>
          ${s.capital ? `<dt>Capital</dt><dd>${esc(typeof s.capital === "string" ? s.capital : s.capital.name)}</dd>` : ""}
          ${id === focusId && A.focus?.whole_label && A.focus.population_whole_m != null
            ? `<dt>People</dt><dd class="num">${num(A.focus.population_whole_m, 1)} million (${esc(A.focus.whole_label)})</dd><dd class="num sub">${num(s.population_m, 1)} million (${esc(A.focus.core_label || "core")}, drawn here)</dd>`
            : s.population_m != null ? `<dt>People</dt><dd class="num">${num(s.population_m, 1)} million</dd>` : ""}
          ${id === focusId && A.focus?.whole_label && A.focus.area_whole_km2 != null
            ? `<dt>Area</dt><dd class="num">${num(A.focus.area_whole_km2, 0)} km² (${esc(A.focus.whole_label)})</dd>${area ? `<dd class="num sub">${num(A.focus.area_core_km2 ?? area, 0)} km² (${esc(A.focus.core_label || "core")})</dd>` : ""}`
            : area ? `<dt>Area</dt><dd class="num">${num(area, 0)} km²</dd>` : ""}
          ${s.trade_share_pct != null ? `<dt>Trade</dt><dd class="num">${num(s.trade_share_pct, 0)} % of ${esc(A.focus?.name || "the focus state")}'s trade</dd>` : ""}
          ${s.government ? `<dt>Government</dt><dd>${esc(s.government)}</dd>` : ""}
          ${al.length ? `<dt>Blocs</dt><dd>${al.map(esc).join("; ")}</dd>` : ""}
        </dl>
        ${s.note ? `<p class="ic-note">${esc(s.note)}</p>` : ""}
        <div class="links">${linkTo(A.links.geopolitics, `Geopolitics of the ${A.name} world`)}</div>`;
    }
    if (kind === "route") {
      const r = routes.get(id)?.p;
      if (!r) return null;
      const name = (x: string) => states.get(x)?.name || x;
      return `${top(`Trade route · ${esc(r.volume)} volume`, r.name)}
        <dl><dt>From</dt><dd>${esc(name(r.from))}</dd><dt>To</dt><dd>${esc(name(r.to))}</dd>${r.partner_share_pct != null ? `<dt>Share</dt><dd class="num">${num(r.partner_share_pct, 0)} % of ${esc(A.focus?.name || "")} trade</dd>` : ""}</dl>
        <div class="goods" aria-label="Goods">${arr(r.goods).map((g: string) => `<span>${esc(g)}</span>`).join("")}</div>
        ${r.note ? `<p class="ic-note">${esc(r.note)}</p>` : ""}<div class="links">${linkTo(A.links.geopolitics, "Geopolitics")}</div>`;
    }
    if (kind === "fp") {
      const f = data.flash_list?.find((x: Props) => String(x.n) === id);
      return f ? `${top(`Flashpoint ${esc(f.n)}`, f.name)}<p class="ic-note">${esc(f.note)}</p><div class="links">${linkTo(A.links.geopolitics, "Geopolitics")}${linkTo(A.links.defence, "Defence")}</div>` : null;
    }
    if (kind === "mil") {
      const f = data.mil.features.find((x) => x.properties?.name === id)?.properties;
      if (!f) return null;
      const s = states.get(f.state);
      return `${top(`Military · ${esc(s?.name || f.state)}`, f.name)}<p class="ic-note">${esc(f.posture)}</p><div class="links">${linkTo(A.links.defence, "Defence")}</div>`;
    }
    if (kind === "city") {
      const f = (data.cities_list || []).find((x: Props) => x.name === id);
      if (!f) return null;
      const s = states.get(f.state);
      return `${top(f.capital ? "Capital" : "City", f.name, s?.name || "")}<dl>${f.pop_m ? `<dt>People</dt><dd class="num">${num(f.pop_m)} million</dd>` : ""}${s ? `<dt>State</dt><dd>${esc(s.name)}</dd>` : ""}</dl>
        ${f.focus && f.capital && A.view.city ? `<button type="button" class="tbtn" data-go-city>Open ${esc(f.name)} in 3D</button>` : ""}`;
    }
    if (kind === "line") {
      const l = lines.get(id);
      if (!l) return null;
      const stops = arr(l.stations);
      const inter = new Set<string>();
      for (const [lid, o] of lines) if (lid !== id) for (const n of arr(o.stations)) inter.add(n);
      return `${top(`${esc(MODE_LABEL[l.mode] || l.mode)} · ${stops.length} stations`, l.name)}
        ${l.note ? `<p class="ic-note">${esc(l.note)}</p>` : ""}
        ${l.power ? `<dl><dt>Power</dt><dd>${esc(l.power)}</dd></dl>` : ""}
        <ol class="stops" style="--line:${esc(l.colour || P.ink)}">${stops.map((n: string) => `<li${inter.has(n) ? ' class="x" title="interchange"' : ""}>${esc(n)}</li>`).join("")}</ol>
        <div class="links">${linkTo(A.links.transport, "Transport")}</div>`;
    }
    if (kind === "dist") {
      const f = data.dist?.features.find((x) => x.properties?.id === id)?.properties;
      if (!f) return null;
      return `${top(`District · ${esc(f.use)}`, f.name, f.suyu && f.suyu !== "centre" ? f.suyu : "")}
        <div class="stat"><div><b>${num(f.pop_k, 0)}</b><span>thousand people</span></div><div><b>${num(f.area_km2)}</b><span>km²</span></div><div><b>${num(f.height_m, 0)}</b><span>m roofs${f.storeys ? ` · ${esc(f.storeys)}` : ""}</span></div></div>
        ${f.note ? `<p class="ic-note">${esc(f.note)}</p>` : ""}<div class="links">${linkTo(A.links.city, A.capital.name || "The capital")}</div>`;
    }
    if (kind === "sacred") {
      const f = data.sacred?.features[0]?.properties;
      return f ? `${top("The one sacred zone", f.name)}<p class="ic-note">${esc(f.note)}</p><div class="links">${linkTo(A.links.city, A.capital.name || "The capital")}</div>` : null;
    }
    if (kind === "lm") {
      const f = (data.lm_list || []).find((x: Props) => x.name === id);
      return f ? `${top(`Landmark${f.tag ? ` · ${esc(f.tag)}` : ""}`, f.name)}<p class="ic-note">${esc(f.kind)}</p><dl>${f.height_m ? `<dt>Height</dt><dd class="num">${num(f.height_m, 0)} m</dd>` : ""}${f.elevation_m ? `<dt>Elevation</dt><dd class="num">${num(f.elevation_m, 0)} m</dd>` : ""}</dl>` : null;
    }
    if (kind === "st") {
      const f = (data.st_list || []).find((x: Props) => x.name === id);
      if (!f) return null;
      return `${top(`Station${f.interchange ? " · interchange" : ""}`, f.name)}<dl><dt>Lines</dt><dd>${arr(f.lines).map((x: string) => esc(lines.get(x)?.name || x)).join("<br>")}</dd></dl>`;
    }
    return null;
  }
  function select(key: string | null, opts: { fly?: boolean } = {}) {
    if (sel) map.setFeatureState(sel, { sel: false });
    sel = null;
    S.sel = key;
    const html = key ? card(key) : null;
    if (key && !html) S.sel = null;
    if (key && html) {
      const [kind, ...rest] = key.split(":");
      const id = rest.join(":");
      const source = kind === "state" ? "states" : kind === "dist" ? "dist" : kind === "line" ? "tlines" : kind === "route" ? "routes" : null;
      if (source) { sel = { source, id }; map.setFeatureState(sel, { sel: true }); }
      if (opts.fly && kind === "state") flyToState(id);
    }
    info.innerHTML = html || (small() ? "" : summary());
    stage.classList.toggle("has-info", !!html);
    repad();
    info.querySelector("[data-close]")?.addEventListener("click", () => select(null));
    info.querySelector("[data-go-city]")?.addEventListener("click", () => { select(null); cityView(); });
    writeHash();
  }
  function flyToState(id: string) {
    const l = A.labels.states[id];
    if (!l) return;
    const side = Math.sqrt(Math.max(l[2], 500));
    const z = Math.log2(39136 / side) - 0.6 + Math.log2(1 / Math.cos((l[1] * Math.PI) / 180)) * 0.5 + zAdj() * 0.5;
    fly({ center: [l[0], l[1]], zoom: Math.max(1.5, Math.min(7, z)), pitch: 0, bearing: 0 });
  }

  // find a state
  const dl = q("#am-states")!;
  const byName = new Map<string, string>();
  for (const [id, s] of states) byName.set(String(s.name).toLowerCase(), id);
  dl.innerHTML = [...states.values()].map((s) => s.name).sort((a, b) => a.localeCompare(b)).map((n) => `<option value="${esc(n)}"></option>`).join("");
  const findIn = q<HTMLInputElement>("#am-find-in")!;
  const tryFind = () => { const id = byName.get(findIn.value.trim().toLowerCase()); if (id) { select(`state:${id}`, { fly: true }); if (small()) setLayersOpen(false); return true; } return false; };
  findIn.addEventListener("change", tryFind);
  q("[data-find]")!.addEventListener("submit", (e) => { e.preventDefault(); if (!tryFind()) findIn.select(); });

  // lists for cards (properties as plain objects, arrays intact)
  data.flash_list = fp.features.map((f) => f.properties) as any;
  data.cities_list = cit.features.map((f) => f.properties) as any;
  cityLoad.then(async () => {
    const [lm, ts] = await Promise.all([get("city_landmarks"), get("transit_stations")]);
    data.lm_list = lm.features.map((f) => f.properties) as any;
    data.st_list = ts.features.map((f) => f.properties) as any;
    if (initialSel && !S.sel) select(initialSel);
  });

  // ---------------------------------------------------------------- legend
  function renderLegend() {
    const city = map.getZoom() >= CITY_Z;
    const open = legend.querySelector("details")?.open ?? false;
    let body = "";
    if (!city) {
      if (S.layers.has("pol") && S.colour === "rel") {
        const rels = A.counts.relations;
        body += `<ul>${RELATIONS.filter((r) => rels[r]).map((r) => `<li><span class="sw" style="--sw:${r === "self" ? A.palette.focus_fill : P.rel[r] || P.land}"></span><span>${esc(r === "self" ? A.focus?.name || REL_LABEL[r] : REL_LABEL[r])}</span><span class="n">${rels[r]}</span></li>`).join("")}
          ${states.has("china") ? `<li><span class="sw" style="--sw:${P.china}"></span><span>China</span><span class="n"></span></li>` : ""}</ul>`;
      } else if (S.layers.has("pol")) {
        body += `<p class="fact">Atlas colours: neighbours never share a colour; ${esc(A.focus?.name || "")} in its own, China in vermilion.</p>`;
      }
      const marks: string[] = [];
      if (S.layers.has("rt") && has("routes")) marks.push(`<li><span class="sw ln" style="--sw:${accent()}"></span><span>Trade route of ${esc(A.focus?.name || "")}</span><span class="n"></span></li><li><span class="sw ln" style="--sw:${P.routeOther}"></span><span>Other trade route</span><span class="n"></span></li>`);
      if (S.layers.has("fp") && has("flashpoints")) marks.push(`<li><span class="sw" style="--sw:${P.flash};border-radius:50%"></span><span>Flashpoint</span><span class="n">${A.counts.flashpoints}</span></li>`);
      if (S.layers.has("mil") && has("military")) marks.push(`<li><span class="sw" style="--sw:${P.halo};border-radius:50%;box-shadow:inset 0 0 0 3px ${P.ink2}"></span><span>Military base</span><span class="n"></span></li>`);
      if (S.layers.has("al") && S.blocs.size) marks.push(...[...S.blocs].map((id) => `<li><span class="sw" style="--sw:${blocColour(id)}"></span><span>${esc(allianceName.get(id) || id)}</span><span class="n"></span></li>`));
      if (marks.length) body += `<ul>${marks.join("")}</ul>`;
      if (S.layers.has("cit") && has("cities")) {
        const sz = (m: number) => 2 * (2.2 + 2.4 * Math.sqrt(m)) * 0.55;
        body += `<div class="szg"><span class="lh">Cities, million people</span><div class="sizes">${[1, 5, 20].map((m) => `<span><i style="width:${sz(m).toFixed(1)}px;height:${sz(m).toFixed(1)}px"></i>${m}</span>`).join("")}</div></div>`;
      }
    } else {
      const uses = new Map<string, string>();
      for (const f of data.dist?.features || []) if (f.properties?.use) uses.set(f.properties.use, f.properties.fill || A.palette.use_colours[f.properties.use]);
      body += `<span class="lh">Districts by use · heights ${S.xh === 1 ? "true to scale" : `×${S.xh}`}</span><ul>${[...uses].map(([u, c]) => `<li><span class="sw" style="--sw:${c}"></span><span>${esc(u[0].toUpperCase() + u.slice(1))}</span><span class="n"></span></li>`).join("")}
        ${has("city_sacred") ? `<li><span class="sw" style="--sw:${P.sacred}"></span><span>The one sacred zone</span><span class="n"></span></li>` : ""}</ul>`;
      const modes = Object.entries(A.capital.transit_modes || {});
      if (modes.length && S.layers.has("tr")) body += `<span class="lh">Transit</span><ul>${modes.map(([m, n]) => `<li><span class="sw ln${m === "cable" || m === "ferry" ? " dash" : ""}" style="--sw:${P.ink2}"></span><span>${esc(MODE_LABEL[m] || m)}</span><span class="n">${n}</span></li>`).join("")}</ul>`;
      body += `<p class="fact">${esc(A.capital.name || "")}: ${num(A.capital.population_m)} million people${A.capital.area_km2 ? ` on ${num(A.capital.area_km2, 0)} km²` : ""}.</p>`;
    }
    legend.innerHTML = !body ? "" : small() ? `<details${open ? " open" : ""}><summary>Key</summary><div class="lg">${body}</div></details>` : `<div class="lg"><span class="lk">Key</span>${body}</div>`;
  }

  // ---------------------------------------------------------------- theme
  function restyle() {
    P = palette(currentTheme());
    const fresh = layers(P, accent());
    for (const l of fresh) {
      if (!map.getLayer(l.id)) continue;
      for (const [k, v] of Object.entries((l as any).paint || {})) {
        if (k === "circle-stroke-opacity" || (l.id === "flash-pulse" && k === "circle-radius")) continue;
        if (l.id === "states-fill" && k === "fill-opacity" && S.layers.has("al")) continue;
        map.setPaintProperty(l.id, k, v as any);
      }
    }
    map.setSky(skyOf(P));
    groundUnderTerrain();
    if (data.mil) src("mil")!.setData(milCol());
    src("subdiv-labels")?.setData(pts(A.labels.subdivisions || {}, (name) => ({ name, ink: currentTheme() === "dark" ? null : (data as any).subColours?.[name] ?? null })));
    syncBlocInputs();
    applyBlocs();
    renderLegend();
    if (!S.sel) select(null);
  }
  (data as any).subColours = Object.fromEntries(sub.features.map((f) => [f.properties?.name, f.properties?.colour]));
  new MutationObserver(restyle).observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme-resolved"] });

  // ---------------------------------------------------------------- motion: trade flow and flashpoint pulse
  let raf = 0, last = 0, visible = true;
  new IntersectionObserver(([e]) => { visible = e.isIntersecting; if (visible) flowLoop(); }).observe(stage);
  document.addEventListener("visibilitychange", () => flowLoop());
  const SPACING: Record<string, number> = { high: 5.5, medium: 8.5, low: 13 };
  function flowFrame(t: number) {
    raf = 0;
    if (!running()) { src("flow")?.setData(EMPTY); map.setPaintProperty("flash-pulse", "circle-stroke-opacity", 0); return; }
    if (t - last > 33) {
      last = t;
      const sec = t / 1000, feats: GeoJSON.Feature[] = [];
      for (const { p, c, d } of routes.values()) {
        const L = d[d.length - 1], sp = SPACING[p.volume] || 10, off = (sec * 2.6) % sp;
        for (let x = off; x < L; x += sp) feats.push({ type: "Feature", properties: { focus: !!p.focus, volume: p.volume }, geometry: { type: "Point", coordinates: along(c, d, x) } });
      }
      src("flow")!.setData({ type: "FeatureCollection", features: feats });
      const ph = (sec % 2.2) / 2.2;
      map.setPaintProperty("flash-pulse", "circle-radius", 9 + ph * 16);
      map.setPaintProperty("flash-pulse", "circle-stroke-opacity", S.layers.has("fp") ? 0.75 * (1 - ph) : 0);
    }
    raf = requestAnimationFrame(flowFrame);
  }
  const running = () => !reduced() && visible && !document.hidden && map.getZoom() < CITY_Z && (S.layers.has("rt") || S.layers.has("fp"));
  function flowLoop() { if (!raf && running()) raf = requestAnimationFrame(flowFrame); else if (!running()) src("flow")?.setData(EMPTY); }
  map.on("zoomend", flowLoop);
  matchMedia("(prefers-reduced-motion: reduce)").addEventListener("change", flowLoop);

  // ---------------------------------------------------------------- story: world -> region -> capital -> sacred zone
  const bar = q("[data-story-bar]")!, sk = q("[data-story-k]")!, stt = q("[data-story-t]")!;
  const playBtn = q<HTMLButtonElement>("[data-story-play]")!;
  const storyBtn = q<HTMLButtonElement>("[data-story]")!;
  let storyOn = false, step = 0, playing = false, timer = 0;
  if (!bar.querySelector(".bar")) bar.insertAdjacentHTML("beforeend", `<div class="bar"><i></i></div>`);
  const steps = [
    () => ({ k: `1 · The world in ${A.year}`, t: `${A.universe}: ${num(A.counts.states, 0)} states${A.counts.world_population_m ? ` and ${num(A.counts.world_population_m / 1000, 1)} billion people` : ""}. ${A.turning_point.year ? `The world turned in ${A.turning_point.year}.` : ""}`,
      go: () => worldView(4200) }),
    () => ({ k: `2 · ${A.focus?.name || "The Indigenous state"}`, t: `${focusFacts()}; ${A.top_partners[0] ? `first partner ${A.top_partners[0].name} (${num(A.top_partners[0].share_pct, 0)} % of trade)` : "its partners and rivals around it"}.`,
      go: () => { if (terrainOn) { terrainOn = false; map.setTerrain(null); groundUnderTerrain(); } if (A.focus?.bbox) { const cam = map.cameraForBounds(lngLatBounds(A.focus.bbox), { padding: small() ? 40 : 120 }); cam && fly({ ...cam, pitch: 20, bearing: 0, duration: 4800 }); } } }),
    () => ({ k: `3 · ${A.capital.name || "The capital"}`, t: `${num(A.capital.population_m)} million people in ${A.capital.districts} districts${A.capital.transit_lines ? `, ${A.capital.transit_lines} transit lines` : ""}. Heights ${S.xh === 1 ? "true to scale" : `×${S.xh}`}.`,
      go: () => { cityView(5200); } }),
    () => ({ k: "4 · The one sacred zone", t: `${A.capital.sacred?.name || ""}: the only sacred precinct of ${A.capital.name || "the capital"}.`,
      go: () => {
        const b = A.capital.sacred?.bbox;
        if (!b) return;
        const cam = map.cameraForBounds(lngLatBounds(b), { padding: small() ? 60 : 200, maxZoom: 15.2 });
        cam && fly({ ...cam, pitch: 56, bearing: (map.getBearing() || 0) + 40, duration: 4800 });
        if (!reduced()) map.once("moveend", () => storyOn && step === 3 && map.easeTo({ bearing: 92, duration: 14000, easing: (x) => x }));
      } }),
  ].filter((_, i) => i < 2 || (A.view.city && has("city_districts") && (i === 2 || (i === 3 && A.capital.sacred?.bbox))));
  function showStep(i: number) {
    step = Math.max(0, Math.min(steps.length - 1, i));
    const s = steps[step]();
    sk.textContent = s.k; stt.textContent = s.t;
    (bar.querySelector(".bar i") as HTMLElement).style.width = `${((step + 1) / steps.length) * 100}%`;
    clearTimeout(timer);
    s.go();
    if (playing) map.once("moveend", () => { if (storyOn && playing) timer = window.setTimeout(() => (step < steps.length - 1 ? showStep(step + 1) : setPlaying(false)), step === steps.length - 1 ? 0 : 2600); });
  }
  function setPlaying(p: boolean) {
    playing = p;
    playBtn.textContent = p ? "❚❚" : "▶";
    playBtn.setAttribute("aria-label", p ? "Pause" : "Play");
    if (!p) clearTimeout(timer);
  }
  function startStory() {
    storyOn = true;
    stage.classList.add("is-story");
    bar.hidden = false;
    storyBtn.setAttribute("aria-pressed", "true");
    tip.hidden = true;
    setPlaying(!reduced());
    showStep(0);
    playBtn.focus();
  }
  function stopStory() {
    if (!storyOn) return;
    storyOn = false;
    clearTimeout(timer);
    map.stop();
    stage.classList.remove("is-story");
    bar.hidden = true;
    storyBtn.setAttribute("aria-pressed", "false");
  }
  storyBtn.addEventListener("click", () => (storyOn ? stopStory() : startStory()));
  q("[data-story-next]")!.addEventListener("click", () => { setPlaying(false); showStep(step + 1); });
  q("[data-story-prev]")!.addEventListener("click", () => { setPlaying(false); showStep(step - 1); });
  playBtn.addEventListener("click", () => { setPlaying(!playing); if (playing) showStep(step < steps.length - 1 ? step + 1 : 0); });
  q("[data-story-close]")!.addEventListener("click", () => { stopStory(); storyBtn.focus(); });
  stage.addEventListener("keydown", (e) => { if (e.key === "Escape" && storyOn) { stopStory(); storyBtn.focus(); } });
  map.on("dragstart", () => storyOn && setPlaying(false));

  // ---------------------------------------------------------------- hash and links
  let camTimer = 0;
  function writeHash() {
    const c = map.getCenter();
    const cam = [+c.lng.toFixed(3), +c.lat.toFixed(3), +map.getZoom().toFixed(2), Math.round(map.getBearing()), Math.round(map.getPitch())];
    const h = hashOf(S, cam);
    history.replaceState(null, "", h ? `#${h}` : location.pathname);
  }
  map.on("moveend", () => { clearTimeout(camTimer); camTimer = window.setTimeout(writeHash, 250); });

  // ---------------------------------------------------------------- go
  for (const k of Object.keys(GROUPS)) applyLayer(k);
  syncMode();
  renderLegend();
  select(S.sel);
  if (intro) map.easeTo({ ...worldCam(), duration: 2600, easing: (x) => 1 - Math.pow(1 - x, 4) });
  if (startCity) cityView(reduced() ? 0 : 2400);
  applyTerrain();
  flowLoop();
}
