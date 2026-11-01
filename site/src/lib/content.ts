// Reads ../content (schema four-suns-content/1) at build time. Every page, API file and text export goes through
// here, so the site, the API and llms-full.txt can never disagree. Ids are stable slugs; URLs derive from ids only.
import { readFileSync, readdirSync, existsSync } from "node:fs";
import { join, resolve } from "node:path";
import { parse as parseYaml } from "yaml";

export const CONTENT_DIR = resolve(process.env.CONTENT_DIR || join(process.cwd(), "..", "content"));
const GENERATED = resolve(process.cwd(), "src", "generated", "images.json");

const cache = new Map<string, unknown>();
function memo<T>(key: string, fn: () => T): T {
  if (!cache.has(key)) cache.set(key, fn());
  return cache.get(key) as T;
}
const readJson = <T>(p: string): T => JSON.parse(readFileSync(p, "utf8")) as T;

// ---------- types (schema v1 as built, docs/17-web-encyclopedia.md) ----------
export interface Named { name: string; text: string }
export interface Chapter { id: string; title: string; lead: string; sections: string[] }
export interface SiteSection { id: string; title: string; chapter: string; groups: string[]; textual: boolean }
export interface Site {
  schema: string; title: string; subtitle: string; eyebrow: string; intro: string; how_to_read: string[];
  credits: Named[]; images_note: string; canon_general: { intro: string; kinds: Named[]; note: string };
  worlds: string[]; chapters: Chapter[]; sections: SiteSection[];
  generated: { by: string; date: string; sources: string[] };
}
export interface GradeItem { item: string; grade: string; note: string }
export interface World {
  id: string; order: number; name: string; universe: string;
  turning_point: { year: number | null; text: string };
  capital: string; core: string; tension: string; accent: string; pattern: string; lead: string;
  infobox: [string, string][];
  infobox_figures: { map?: string; factboard?: string; hero?: string };
  sections: string[]; longform: string[]; canon_folder: string;
  canon_notes: Record<string, string>; people_note: string;
  review: { verdict: string; text: string }[];
  grades_summary: { items: GradeItem[]; fixes: string[] };
  missing: { priority: string; item: string; why: string }[];
  kit: { item: string; done: boolean }[];
  gaps: string[]; to_make_notes: Record<string, string>;
}
export interface Group { name: string; lead: string; row: boolean; figures: string[] }
export interface Section {
  id: string; world: string; title: string; chapter: string; order: number; textual: boolean;
  groups: Group[]; longform: string[]; to_make: string[];
  /** reader-facing specifications from the canon (liveries, building types, palettes): [label, value] */
  specs: [string, string][];
  body: string; // the section lead, Markdown
}
export interface Longform { id: string; world: string; title: string; lead: string; sources: string[]; body: string }
/** one panel of a grid: label (drawn into the image), reader caption (content/panels/<wid>.json, 1-2 sentences),
 *  pending_rerender: a held re-render will replace the picture; the text describes the current one */
export interface Cell { n: number; label: string; text?: string; pending_rerender?: boolean }
export interface Figure {
  id: string; world: string; section: string | null; group: string | null; title: string; caption: string;
  kind: string; form: "photo" | "photo-grid" | "plate" | "map"; rows: number; cols: number; cells: Cell[];
  labels_from: string | null; master: { path: string; width: number; height: number }; bible_url?: string;
  alt: string; grade: { grade: string; note: string; after_fixes: string | null; date: string; source: string } | null;
  credits: { made_with: string; date: string }; tags: string[];
}
export interface Term { id: string; term: string; world: string | null; definition: string; see_also: string[] }
export interface ImageEntry {
  width: number; height: number; sizes: { w: number; h: number }[]; color: string;
  bytes: Record<string, Record<string, number>>;
}

// ---------- front matter ----------
function frontMatter<T>(path: string): T & { body: string } {
  const raw = readFileSync(path, "utf8");
  const m = /^---\n([\s\S]*?)\n---\n?([\s\S]*)$/.exec(raw);
  if (!m) throw new Error(`no front matter: ${path}`);
  return { ...(parseYaml(m[1]) as T), body: m[2].trim() };
}

// ---------- loaders ----------
export const site = () => memo("site", () => readJson<Site>(join(CONTENT_DIR, "site.json")));

export const worlds = () =>
  memo("worlds", () => site().worlds.map((wid) => readJson<World>(join(CONTENT_DIR, "worlds", wid, "world.json"))));
export const world = (wid: string) => {
  const w = worlds().find((x) => x.id === wid);
  if (!w) throw new Error(`unknown world ${wid}`);
  return w;
};

export const sections = (wid: string) =>
  memo(`sections:${wid}`, () => {
    const dir = join(CONTENT_DIR, "worlds", wid, "sections");
    const byId = new Map<string, Section>();
    for (const f of readdirSync(dir)) if (f.endsWith(".md")) {
      const s = frontMatter<Section>(join(dir, f));
      byId.set(s.id, { ...s, groups: s.groups || [], longform: s.longform || [], to_make: s.to_make || [], specs: (s.specs || []).filter((r) => Array.isArray(r) && r.length === 2).map(([k, v]) => [String(k), String(v)] as [string, string]) });
    }
    // page order = world.json "sections"; anything not listed follows by its order field
    const listed = world(wid).sections.filter((sid) => byId.has(sid)).map((sid) => byId.get(sid)!);
    const rest = [...byId.values()].filter((s) => !world(wid).sections.includes(s.id)).sort((a, b) => a.order - b.order);
    return [...listed, ...rest];
  });
export const section = (wid: string, sid: string) => {
  const s = sections(wid).find((x) => x.id === sid);
  if (!s) throw new Error(`unknown section ${wid}/${sid}`);
  return s;
};

export const longform = (wid: string, lid: string) =>
  memo(`lf:${wid}:${lid}`, () => {
    const p = join(CONTENT_DIR, "worlds", wid, "longform", `${lid}.md`);
    return frontMatter<Longform>(p) as Longform;
  });

export const figures = () =>
  memo("figures", () => {
    const out: Figure[] = [];
    for (const wid of site().worlds) {
      const dir = join(CONTENT_DIR, "figures", wid);
      if (!existsSync(dir)) continue;
      for (const f of readdirSync(dir).sort()) if (f.endsWith(".json")) out.push(readJson<Figure>(join(dir, f)));
    }
    return out;
  });
const figIndex = () => memo("figIndex", () => new Map(figures().map((f) => [f.id, f])));
export const figure = (fid: string) => {
  const f = figIndex().get(fid);
  if (!f) throw new Error(`unknown figure ${fid}`);
  return f;
};
export const hasFigure = (fid: string | undefined | null) => !!fid && figIndex().has(fid);

export const glossary = () => memo("glossary", () => readJson<Term[]>(join(CONTENT_DIR, "glossary.json")));

export const geoFile = (wid: string, name: "world_states" | "city_plan") =>
  readFileSync(join(CONTENT_DIR, "geo", wid, `${name}.json`), "utf8");

// ---------- atlas (the cartographer's GeoJSON export, maps/src/export_atlas.py -> atlas/data/<folder>/) ----------
export const ATLAS_DIR = resolve(process.env.ATLAS_DIR || join(process.cwd(), "..", "atlas", "data"));
/** the layers the atlas knows, in drawing order; a world may lack any of them */
export const ATLAS_LAYERS = [
  "states", "subdivisions", "alliances", "routes", "flashpoints", "military", "cities",
  "city_districts", "city_water", "city_sacred", "city_landmarks", "transit_lines", "transit_stations",
] as const;
export type AtlasLayer = (typeof ATLAS_LAYERS)[number];
export interface AtlasIndex {
  world: string; universe: string; year: number; focus: string; focus_fill: string; china_fill: string;
  world_view: { center: [number, number]; zoom: number }; city: string | null;
  city_view: { center: [number, number]; zoom: number } | null;
  layers: Partial<Record<AtlasLayer, { file: string; bytes: number }>>; total_bytes: number;
  use_colours: Record<string, string>; meta?: Record<string, unknown>; source: string;
}
/** the export folder of a world: atlas/data/<wid>, else the world's canon folder name (haud -> haudenosaunee) */
export const atlasDir = (wid: string) =>
  memo(`atlasDir:${wid}`, () => {
    const names = [wid, world(wid).canon_folder?.split("/").pop()].filter(Boolean) as string[];
    for (const n of names) if (existsSync(join(ATLAS_DIR, n, "index.json"))) return join(ATLAS_DIR, n);
    return null;
  });
export const atlasIndex = (wid: string) =>
  memo(`atlasIndex:${wid}`, () => { const d = atlasDir(wid); return d ? readJson<AtlasIndex>(join(d, "index.json")) : null; });
/** layers of a world that exist on disk */
export const atlasLayers = (wid: string): AtlasLayer[] => {
  const d = atlasDir(wid), ix = atlasIndex(wid);
  if (!d || !ix) return [];
  return ATLAS_LAYERS.filter((l) => existsSync(join(d, ix.layers[l]?.file || `${l}.geojson`)));
};
export const atlasLayerText = (wid: string, layer: AtlasLayer) =>
  readFileSync(join(atlasDir(wid)!, atlasIndex(wid)!.layers[layer]?.file || `${layer}.geojson`), "utf8");
export const atlasLayer = (wid: string, layer: AtlasLayer) =>
  memo(`atlasLayer:${wid}:${layer}`, () => JSON.parse(atlasLayerText(wid, layer)) as GeoFC);
export interface GeoFC { type: "FeatureCollection"; features: { type: "Feature"; geometry: { type: string; coordinates: any } | null; properties: Record<string, any> }[] }

export const images = () =>
  memo("images", () => (existsSync(GENERATED) ? readJson<Record<string, ImageEntry>>(GENERATED) : {}));

// ---------- structure helpers ----------
export const chapterOf = (sid: string) => site().chapters.find((c) => c.sections.includes(sid));

/** chapters of one world, in site order, with that world's sections that exist */
export function worldChapters(wid: string) {
  const have = new Map(sections(wid).map((s) => [s.id, s]));
  return site()
    .chapters.map((c) => ({ ...c, items: c.sections.filter((sid) => have.has(sid)).map((sid) => have.get(sid)!) }))
    .filter((c) => c.items.length);
}

/** sections in reading order (chapter order, then section order within the chapter) */
export function readingOrder(wid: string) {
  return worldChapters(wid).flatMap((c) => c.items);
}

/** figures of a section in page order (groups in order, figures in order) */
export function sectionFigures(s: Section) {
  return s.groups.flatMap((g) => g.figures.filter(hasFigure).map(figure));
}
export function worldFigures(wid: string) {
  const seen = new Set<string>();
  const out: Figure[] = [];
  for (const s of readingOrder(wid)) for (const f of sectionFigures(s)) if (!seen.has(f.id)) { seen.add(f.id); out.push(f); }
  for (const f of figures()) if (f.world === wid && !seen.has(f.id)) out.push(f); // infobox-only (fact board)
  return out;
}

export function neighbours<T>(list: T[], i: number) {
  return { prev: i > 0 ? list[i - 1] : null, next: i < list.length - 1 ? list[i + 1] : null };
}

/** the turning-point year as shown (the year, or the label when there is none) */
export const yearLabel = (w: World) => (w.turning_point.year != null ? String(w.turning_point.year) : "Turning point");

/** short capital name: "Qosqo (Cusco), 4 million, in its valley ..." -> "Qosqo (Cusco)" */
export function capitalName(w: World) {
  const row = w.infobox.find(([k]) => k === "Capital");
  return row ? row[1] : w.capital.split(",")[0];
}
export const infoRow = (w: World, key: string) => w.infobox.find(([k]) => k === key)?.[1];

/** "Capital about 30 million; nation about 150 million (whole Federation; ...)" -> { capital: "30 million", nation: "150 million" } */
export function peopleOf(w: World) {
  const row = infoRow(w, "Population") || "";
  const cap = /capital about ([\d.,]+ (?:million|thousand))/i.exec(row)?.[1] || /([\d.,]+ million) \(capital\)/i.exec(row)?.[1] || null;
  const nat = /nation about ([\d.,]+ (?:million|thousand))/i.exec(row)?.[1] || /about ([\d.,]+ million) \((?:confederacy|nation|whole)[^)]*\)/i.exec(row)?.[1] || null;
  return { capital: cap, nation: nat };
}

/** cell boxes as fractions of the image (uniform grid; captions are drawn into the masters) */
export function cellBoxes(f: Figure) {
  return f.cells.map((c) => {
    const i = c.n - 1, r = Math.floor(i / f.cols), col = i % f.cols;
    return { ...c, x: col / f.cols, y: r / f.rows, w: 1 / f.cols, h: 1 / f.rows };
  });
}
