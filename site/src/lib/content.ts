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
  /** how the project is made: the agent team by role, and the steps every image goes through */
  how_made?: { intro: string; roles: Named[]; steps: string[] };
  /** licence and permissions (LICENSE.md, NOTICE.md at the repository root) */
  licence?: { holder: string; summary: string; content: { name: string; url: string }; code: { name: string; url: string };
    credit: string; name_policy: string; cultural: string; ai: string; contact: string; url?: string };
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
  /** the names the wider world knows this civilisation by (the Aztecs, the Iroquois), and a short note on them */
  known_as?: { names: string[]; note: string };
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
  /** a one-panel image waiting in the regeneration queue (grid panels carry cells[].pending_rerender) */
  queued?: boolean;
}
export interface Term { id: string; term: string; world: string | null; definition: string; see_also: string[] }
export interface ImageEntry {
  width: number; height: number; sizes: { w: number; h: number }[]; color: string;
  bytes: Record<string, Record<string, number>>;
  /** a grid's panels as pictures of their own (p<n>-<w>.<ext>); full: made from the full-size single render */
  panels?: Record<string, { width: number; height: number; sizes: { w: number; h: number }[]; full: boolean }>;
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

/** the reference sheets new pictures are made from (content/references/<wid>.json), with their image sizes
 *  (src/generated/references.json, written by scripts/build-images.mjs); only items whose files were built */
export interface RefItem { id: string; kind: "ornament" | "drawing"; title: string; text: string; path: string; width: number; height: number; sizes: { w: number; h: number }[] }
export const references = (wid: string): { intro: string; items: RefItem[] } | null =>
  memo(`refs:${wid}`, () => {
    const p = join(CONTENT_DIR, "references", `${wid}.json`), g = resolve(process.cwd(), "src", "generated", "references.json");
    if (!existsSync(p) || !existsSync(g)) return null;
    const r = readJson<{ intro: string; items: Omit<RefItem, "width" | "height" | "sizes">[] }>(p), built = readJson<Record<string, Record<string, Pick<RefItem, "width" | "height" | "sizes">>>>(g)[wid] || {};
    const items = r.items.filter((i) => built[i.id]).map((i) => ({ ...i, ...built[i.id] }));
    return items.length ? { intro: r.intro, items } : null;
  });

/** the visual edition of one civilisation (content/album/<wid>.json, sequenced by its world expert), or null */
export interface AlbumItem { fid: string; n: number | null; kind: "photo" | "map" | "plate"; title: string; caption: string }
export interface Album { world: string; title: string; intro: string; chapters: { id: string; title: string; intro?: string; items: AlbumItem[] }[] }
export const album = (wid: string): Album | null =>
  memo(`album:${wid}`, () => {
    const p = join(CONTENT_DIR, "album", `${wid}.json`);
    return existsSync(p) ? readJson<Album>(p) : null;
  });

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

/** what of a figure waits for regeneration: the queued panels of a grid, or the whole single image */
export function queueOf(f: Figure) {
  const panels = f.cells.filter((c) => c.pending_rerender).map((c) => c.n);
  const whole = f.cells.length ? panels.length === f.cells.length : !!f.queued;
  return { panels, whole, any: whole || panels.length > 0 };
}

/** "Mexica, known as the Aztecs" style label part: the popular name, or "" */
export const popularName = (w: World) => w.known_as?.names?.[0] ?? "";
/** the popular name as a gloss beside the people's name: "" when it only repeats that name ("Maya, the Maya") */
export const popularGloss = (w: World) => (popularName(w).replace(/^the /i, "").toLowerCase() === w.name.toLowerCase() ? "" : popularName(w));

// ---------- canon cards and in-world documents (content/worlds/<wid>/canon_card.json, documents/*.md) ----------
export interface CanonCard {
  constants: { name: string; text: string }[];
  in_words: { wide: string; close: string };
  scales: { name: string; text: string; figure?: string; panel?: number | null }[];
  looks: { name: string; who: string; text: string; figure?: string; panel?: number | null }[];
  mix: string; never: string[]; respect: string[];
}
export const canonCard = (wid: string) =>
  memo(`card:${wid}`, () => {
    const p = join(CONTENT_DIR, "worlds", wid, "canon_card.json");
    return existsSync(p) ? readJson<CanonCard>(p) : null;
  });
export interface WorldDocument { id: string; world: string; title: string; kind: string; voice: string; date: string; place: string; summary: string; body: string }
export const documents = (wid: string) =>
  memo(`docs:${wid}`, () => {
    const dir = join(CONTENT_DIR, "worlds", wid, "documents");
    if (!existsSync(dir)) return [] as WorldDocument[];
    return readdirSync(dir).filter((f) => f.endsWith(".md")).sort()
      .map((f) => ({ ...frontMatter<WorldDocument>(join(dir, f)), world: wid }))
      .map((d) => ({ ...d, id: String(d.id || ""), date: String(d.date ?? ""), place: String(d.place ?? ""), voice: String(d.voice ?? ""), kind: String(d.kind ?? ""), summary: String(d.summary ?? "") }));
  });

// ---------- making-of pages (content/making_of/*.md) ----------
export interface MakingPage { id: string; title: string; order: number; lead: string; body: string }
export const makingOf = () =>
  memo("making", () => {
    const dir = join(CONTENT_DIR, "making_of");
    if (!existsSync(dir)) return [] as MakingPage[];
    return readdirSync(dir).filter((f) => f.endsWith(".md")).map((f) => frontMatter<MakingPage>(join(dir, f))).sort((a, b) => a.order - b.order);
  });

// ---------- image prompts (content/prompts/<wid>.json), traced to the pixels in use ----------
interface PromptRec { prompt: string; round?: string; match?: string }
interface FigPrompts { whole?: PromptRec | null; cells?: Record<string, PromptRec> }
export interface PromptView {
  /** sentences every panel shares, shown once */
  head: string; tail: string;
  items: { n: number | null; label: string; text: string; queued: boolean }[];
}
const promptFile = (wid: string) =>
  memo(`prompts:${wid}`, () => {
    const p = join(CONTENT_DIR, "prompts", `${wid}.json`);
    return existsSync(p) ? readJson<Record<string, FigPrompts>>(p) : {};
  });
const sentences = (s: string) => s.trim().split(/(?<=[.!?:])\s+(?=[A-Z0-9"'(])/);
/** the prompts behind a figure, with the opening and closing sentences shared by every panel pulled out once */
/** the full prompts behind a figure: one per panel where panels were made apart, else one for the whole picture */
export const promptItems = (f: Figure): PromptView["items"] => {
  const r = promptFile(f.world)[f.id];
  if (!r) return [];
  return f.cells.length && r.cells && Object.keys(r.cells).length
    ? f.cells.filter((c) => r.cells![String(c.n)]).map((c) => ({ n: c.n, label: c.label, text: r.cells![String(c.n)].prompt, queued: !!c.pending_rerender }))
    : r.whole ? [{ n: null, label: "", text: r.whole.prompt, queued: !!f.queued }] : [];
};
export const promptsOf = (f: Figure): PromptView | null => {
  const items = promptItems(f);
  if (!items.length) return null;
  if (items.length === 1) return { head: "", tail: "", items };
  const S = items.map((i) => sentences(i.text));
  const min = Math.min(...S.map((s) => s.length));
  let a = 0, b = 0;
  while (a < min - 1 && S.every((s) => s[a] === S[0][a])) a++;
  while (b < min - a - 1 && S.every((s) => s[s.length - 1 - b] === S[0][S[0].length - 1 - b])) b++;
  return {
    head: S[0].slice(0, a).join(" "), tail: b ? S[0].slice(-b).join(" ") : "",
    items: items.map((it, k) => ({ ...it, text: S[k].slice(a, S[k].length - b).join(" ") })),
  };
};

/** questions only members of the culture can answer (content/open_questions/<wid>.md), Markdown */
export const openQuestions = (wid: string) =>
  memo(`oq:${wid}`, () => {
    const p = join(CONTENT_DIR, "open_questions", `${wid}.md`);
    return existsSync(p) ? readFileSync(p, "utf8") : "";
  });
