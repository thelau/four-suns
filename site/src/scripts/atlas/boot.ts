// Atlas page bootstrap: wires the controls that work without the map (world links, the comparison drawer), checks
// WebGL, then loads MapLibre and the map code on demand (a separate chunk, fetched only on atlas pages).
import { compareHTML, type CompareWorld } from "./compare";

export interface Atlas {
  world: string; name: string; universe: string; year: number; accent: string; atlas: boolean;
  focus: { id: string; name: string; population_m: number | null; area_km2: number | null; bbox: number[] | null; capital: string | null;
    core_label: string | null; whole_label: string | null; population_whole_m: number | null; area_whole_km2: number | null; area_core_km2: number | null } | null;
  capital: { name: string | null; population_m: number | null; districts: number; district_pop_k: number | null; area_km2: number | null;
    max_height_m: number | null; transit_lines: number; transit_modes: Record<string, number>; stations: number; landmarks: number;
    bbox: number[] | null; sacred: { name: string; bbox: number[] | null } | null };
  counts: { states: number; world_population_m: number | null; alliances: number; trade_routes: number; flashpoints: number; relations: Record<string, number> };
  top_partners: { id: string; name: string; share_pct: number; relation: string | null }[];
  alliances: { id: string; name: string; kind: string | null; members: number }[];
  view: { world: { center: [number, number]; zoom: number }; city: { center: [number, number]; zoom: number } | null };
  palette: { focus_fill: string; china_fill: string; use_colours: Record<string, string> };
  labels: { states: Record<string, [number, number, number]>; subdivisions: Record<string, [number, number]>; districts: Record<string, [number, number]> };
  relief: { encoding?: string; world: { tiles: string; minzoom: number; maxzoom: number } | null;
    city: { tiles: string; minzoom: number; maxzoom: number; bounds: number[] } | null };
  glyphs: string;
  layers: Record<string, { url: string; bytes: number | null }>;
  links: Record<string, string | null>;
  turning_point: { year: number | null; text: string };
}

/** a site URL as a path on the current origin (the API carries absolute URLs of the configured SITE_URL) */
export const local = (u: string | null | undefined) => {
  if (!u) return "";
  try { const x = new URL(u, location.href); return x.pathname + x.search + x.hash; } catch { return u; }
};

function hasWebGL() {
  try {
    const c = document.createElement("canvas");
    return !!(c.getContext("webgl2") || c.getContext("webgl"));
  } catch { return false; }
}

export function boot() {
  const slot = document.getElementById("atlas-map");
  const data = document.getElementById("atlas-json");
  const stage = slot?.closest<HTMLElement>(".atlas");
  const ui = stage?.querySelector<HTMLElement>(".am-ui");
  if (!slot || !data || !stage || !ui) return;
  const A = JSON.parse(data.textContent || "{}") as Atlas;
  // the stage fills the viewport under the sticky site header
  const hdr = document.querySelector<HTMLElement>("header.top");
  const fit = () => document.documentElement.style.setProperty("--hdr", `${hdr?.offsetHeight ?? 61}px`);
  fit();
  if (hdr) new ResizeObserver(fit).observe(hdr);
  ui.hidden = false;

  // ---- the comparison drawer (needs no map) ----
  const drawer = stage.querySelector<HTMLElement>("#am-compare")!;
  const cmpBtn = stage.querySelector<HTMLButtonElement>("[data-compare]")!;
  let loaded = false;
  async function openCompare(open: boolean) {
    drawer.hidden = !open;
    cmpBtn.setAttribute("aria-expanded", String(open));
    if (open) {
      drawer.querySelector<HTMLButtonElement>("[data-compare-close]")?.focus();
      if (!loaded) {
        loaded = true;
        const ids = [...stage!.querySelectorAll<HTMLAnchorElement>("[data-world-link]")].map((a) => a.dataset.worldLink!);
        const body = drawer.querySelector<HTMLElement>("[data-compare-body]")!;
        try {
          const list = await Promise.all(ids.map((id) => fetch(`/api/v1/geo/${id}/atlas.json`).then((r) => (r.ok ? r.json() : null))));
          body.innerHTML = compareHTML(list.filter(Boolean) as CompareWorld[], A.world);
        } catch {
          body.innerHTML = `<p class="muted">The comparison could not be loaded.</p>`;
          loaded = false;
        }
      }
    } else cmpBtn.focus();
  }
  cmpBtn.addEventListener("click", () => openCompare(drawer.hidden));
  drawer.querySelector("[data-compare-close]")?.addEventListener("click", () => openCompare(false));
  drawer.addEventListener("keydown", (e) => { if (e.key === "Escape") openCompare(false); });

  // ---- without a map: keep the world links and the comparison, hide the rest ----
  const mapless = (state: "missing" | "nogl") => {
    slot.dataset.ready = state;
    for (const el of stage.querySelectorAll<HTMLElement>(".am-layers, .am-info, .am-legend, [data-story], [data-layers-toggle], .am-tools .seg")) el.hidden = true;
  };
  if (!A.atlas) return mapless("missing");
  if (!hasWebGL()) return mapless("nogl");

  import("./map")
    .then((m) => m.initMap(stage, slot, A))
    .catch((e) => { console.error(e); mapless("nogl"); });
}
