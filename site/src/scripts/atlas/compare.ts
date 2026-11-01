// "The four worlds side by side": small multiples drawn as HTML tables with bars (one shared axis per measure).
// Pure string rendering, so the /atlas/ page renders it at build time and the map drawer renders it from the API.
export interface CompareWorld {
  world: string; name: string; universe: string; accent: string; atlas: boolean;
  links: { atlas: string | null };
  focus: { name: string; population_m: number | null; area_km2: number | null; core_label?: string | null; whole_label?: string | null;
    population_whole_m?: number | null; area_whole_km2?: number | null; area_core_km2?: number | null } | null;
  capital: { name: string | null; population_m: number | null };
  counts: { states: number; world_population_m: number | null };
  top_partners: { id: string; name: string; share_pct: number }[];
}

const esc = (s: unknown) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]!);
const fmt = (v: number, d = 1) => v.toLocaleString("en-GB", { maximumFractionDigits: d });
const path = (u: string | null) => { if (!u) return "#"; try { return new URL(u).pathname; } catch { return u; } };

interface Measure { id: string; label: string; unit: string; get: (w: CompareWorld) => number | null; d: number; missing: string; note?: (w: CompareWorld) => string }
/** the whole state where the canon counts a core and a whole (Mexica, Haudenosaunee), else the state as drawn */
const wholePop = (w: CompareWorld) => w.focus?.population_whole_m ?? w.focus?.population_m ?? null;
const coreArea = (w: CompareWorld) => w.focus?.area_core_km2 ?? w.focus?.area_km2 ?? null;
const wholeArea = (w: CompareWorld) => w.focus?.area_whole_km2 ?? coreArea(w);
const split = (w: CompareWorld) => !!(w.focus?.whole_label && (w.focus.population_whole_m != null || w.focus.area_whole_km2 != null));
const MEASURES: Measure[] = [
  { id: "cap", label: "Capital", unit: "million people", get: (w) => w.capital.population_m, d: 1, missing: "not stated" },
  { id: "pop", label: "The Indigenous state", unit: "million people, whole state", get: wholePop, d: 1, missing: "not stated",
    note: (w) => (split(w) && w.focus?.population_m != null ? `${w.focus.whole_label}; ${w.focus.core_label || "core"} ${fmt(w.focus.population_m, 1)}` : "") },
  { id: "area", label: "Its territory", unit: "million km², whole state", get: (w) => { const a = wholeArea(w); return a != null ? a / 1e6 : null; }, d: 2, missing: "map being drawn",
    note: (w) => { const c = coreArea(w); return split(w) && c != null && w.focus?.area_whole_km2 != null ? `${w.focus.whole_label}; ${w.focus.core_label || "core"} ${fmt(c / 1e6, 2)}` : ""; } },
  { id: "states", label: "States on the world map", unit: "states and stateless regions", get: (w) => w.counts.states, d: 0, missing: "–" },
  { id: "world", label: "World population", unit: "billion people", get: (w) => (w.counts.world_population_m != null ? w.counts.world_population_m / 1000 : null), d: 2, missing: "–" },
];

export function compareHTML(list: CompareWorld[], current?: string, headingLevel = 3) {
  const h = `h${headingLevel}`;
  const measures = MEASURES.map((m) => {
    const vals = list.map((w) => m.get(w));
    const max = Math.max(...vals.map((v) => v ?? 0)) || 1;
    const rows = list.map((w, i) => {
      const v = vals[i];
      const pct = v == null ? 0 : Math.max(1.5, (v / max) * 100);
      return `<tr class="w-${esc(w.world)}${w.world === current ? " is-cur" : ""}">
        <th scope="row"><a href="${esc(path(w.links.atlas))}"><span class="dot" aria-hidden="true"></span>${esc(w.name)}</a></th>
        <td><span class="bar"><i style="width:${pct.toFixed(1)}%"></i></span><span class="v">${v == null ? `<em>${esc(m.missing)}</em>` : fmt(v, m.d)}</span>${m.note?.(w) ? `<span class="vn">${esc(m.note(w))}</span>` : ""}</td>
      </tr>`;
    }).join("");
    return `<figure class="cmp-m"><figcaption><b>${esc(m.label)}</b> <span>${esc(m.unit)}</span></figcaption>
      <table><caption class="sr-only">${esc(m.label)}, ${esc(m.unit)}</caption><tbody>${rows}</tbody></table></figure>`;
  }).join("");
  const pmax = Math.max(1, ...list.flatMap((w) => w.top_partners.map((p) => p.share_pct)));
  const partners = list.map((w) => {
    const rows = w.top_partners.length
      ? w.top_partners.map((p) => `<tr${p.id === "china" ? ' class="cn"' : ""}><th scope="row">${esc(p.name)}</th>
          <td><span class="bar"><i style="width:${((p.share_pct / pmax) * 100).toFixed(1)}%"></i></span><span class="v">${fmt(p.share_pct, 0)} %</span></td></tr>`).join("")
      : `<tr><td colspan="2"><em>No trade shares in the canon yet</em></td></tr>`;
    return `<div class="cmp-p w-${esc(w.world)}${w.world === current ? " is-cur" : ""}">
      <p class="cmp-ph"><span class="dot" aria-hidden="true"></span>${esc(w.focus?.name || w.name)}</p>
      <table><caption class="sr-only">Top trade partners of ${esc(w.focus?.name || w.name)}, share of its trade</caption><tbody>${rows}</tbody></table></div>`;
  }).join("");
  return `<div class="cmp">
    <div class="cmp-grid">${measures}</div>
    <${h} class="cmp-h">Top trade partners <span>share of the Indigenous state's trade; China in vermilion, as on every map</span></${h}>
    <div class="cmp-parts">${partners}</div>
  </div>`;
}
