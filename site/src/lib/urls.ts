// Every URL in the site, the API and the text exports comes from here.
import { images, type Figure } from "./content";

/**
 * Origin for the API, sitemap, llms.txt, canonical and Open Graph URLs. Empty unless SITE_URL is set at build time:
 * then every URL is root-relative ("/api/v1/index.json"), so the build works on any host or port without a rebuild.
 * Set SITE_URL (e.g. https://foursuns.example) when the host is decided to get absolute URLs everywhere at once.
 */
export const SITE_URL = (process.env.SITE_URL || "").replace(/\/$/, "");
export const API = "/api/v1";
/** the hosted MCP server (a Cloudflare Worker in mcp/, rate-limited to 60 requests a minute per visitor) */
export const MCP_URL = "https://four-suns-mcp.four-suns-mcp.workers.dev/mcp";
/** Search engines and bots: closed until Laurent decides access (docs/17-web-encyclopedia.md, open decision 1). */
export const PUBLIC_INDEXING = process.env.PUBLIC_INDEXING === "true";

/** a site path as published: absolute when SITE_URL is set, root-relative otherwise */
export const abs = (path: string) => (/^https?:\/\//.test(path) ? path : SITE_URL + (path || "/"));

/** Origin that serves /img (a second Pages project, because one project holds at most 20,000 files). Empty: same host. */
export const IMG_BASE = (process.env.PUBLIC_IMG_BASE || "").replace(/\/$/, "");

export const worldUrl = (wid: string) => `/${wid}/`;
export const sectionUrl = (wid: string, sid: string) => `/${wid}/${sid}/`;
export const figureUrl = (f: Pick<Figure, "id" | "world">) => `/${f.world}/figures/${f.id}/`;
/** one panel of a grid plate, as its own page (what a shared panel link opens) */
export const panelUrl = (f: { world: string; id: string }, n: number) => `/${f.world}/figures/${f.id}/${n}/`;
export const longformAnchor = (lid: string) => `lf-${lid}`;
/** a civilisation's glossary (its own terms and the general ones), or the general glossary when no world is given */
export const glossaryUrl = (id?: string, wid?: string | null) => `${wid ? `/${wid}/glossary/` : "/glossary/"}${id ? "#" + id : ""}`;
/** a civilisation's canon card and its in-world documents */
export const canonUrl = (wid: string) => `/${wid}/canon/`;
export const documentsUrl = (wid: string, id?: string) => `/${wid}/documents/${id ? id + "/" : ""}`;
export const makingUrl = (id?: string) => `/making-of/${id ? id + "/" : ""}`;
/** a civilisation's index of plates */
export const visualUrl = (wid: string) => `/${wid}/visual/`;
export const platesUrl = (wid: string) => `/${wid}/figures/`;
export const atlasUrl = (wid?: string) => (wid ? `/atlas/${wid}/` : "/atlas/");

export const apiWorld = (wid: string) => `${API}/worlds/${wid}.json`;
export const apiSection = (wid: string, sid: string) => `${API}/worlds/${wid}/sections/${sid}.json`;
export const apiFigure = (fid: string) => `${API}/figures/${fid}.json`;
export const apiPanel = (fid: string, n: number) => `${API}/figures/${fid}/${n}.json`;
export const apiGeo = (wid: string, name: string) => `${API}/geo/${wid}/${name}.json`;
/** one GeoJSON layer of the atlas export, and the world's atlas manifest (views, palette, layer URLs, derived stats) */
export const apiGeoLayer = (wid: string, layer: string) => `${API}/geo/${wid}/${layer}.geojson`;
export const apiAtlas = (wid: string) => `${API}/geo/${wid}/atlas.json`;
/** the JSON twin of a site page, so an agent on any page finds its data (linked from the head and the footer) */
export function apiFor(path: string, wids: string[]) {
  const p = path.replace(/\/index\.html$/, "/").split("/").filter(Boolean);
  const [a, b, c] = p;
  if (a === "atlas" && b && wids.includes(b)) return apiAtlas(b);
  if (a === "making-of") return `${API}/making-of.json`;
  if (a === "glossary") return `${API}/glossary.json`;
  if (!a || !wids.includes(a)) return `${API}/index.json`;
  if (!b || b === "figures" && !c || b === "visual") return apiWorld(a);
  if (b === "figures") return p[3] ? apiPanel(c, Number(p[3])) : apiFigure(c);
  if (b === "glossary") return `${API}/glossary.json`;
  if (b === "canon") return `${API}/worlds/${a}/canon.json`;
  if (b === "documents") return `${API}/worlds/${a}/documents.json`;
  return apiSection(a, b);
}
/** map label glyphs, made locally by scripts/build-glyphs.mjs */
export const GLYPHS = "/glyphs/{fontstack}/{range}.pbf";

export const FORMATS = [
  { ext: "avif", type: "image/avif" },
  { ext: "webp", type: "image/webp" },
  { ext: "jpg", type: "image/jpeg" },
] as const;

export const imgUrl = (fid: string, w: number, ext: string) => `${IMG_BASE}/img/${fid}/${w}.${ext}`;
/** a reference sheet's image file (scripts/build-images.mjs, content/references/<wid>.json) */
export const refImgUrl = (wid: string, id: string, w: number, ext: string) => `${IMG_BASE}/img/ref-${wid}-${id}/${w}.${ext}`;

/** derivative sizes for a figure: from the image manifest, or the standard ladder computed from the master */
export function sizesOf(f: Figure) {
  const e = images()[f.id];
  if (e) return { sizes: e.sizes, color: e.color, width: e.width, height: e.height };
  const W = f.master.width, H = f.master.height;
  const sizes = [640, 1280, 1920, 2880].filter((w) => w <= W).map((w) => ({ w, h: Math.round((H * w) / W) }));
  return { sizes, color: "", width: W, height: H };
}

/** one panel of a grid as its own picture: its sizes, or null when the figure has no panel files (not a grid) */
export function panelSizes(f: Figure, n: number) {
  return images()[f.id]?.panels?.[String(n)] ?? null;
}
export const panelImgUrl = (fid: string, n: number, w: number, ext: string) => `${IMG_BASE}/img/${fid}/p${n}-${w}.${ext}`;
export function panelSrcset(f: Figure, n: number, ext: string) {
  return (panelSizes(f, n)?.sizes ?? []).map(({ w }) => `${panelImgUrl(f.id, n, w, ext)} ${w}w`).join(", ");
}
/** a grid of several pictures: shown picture by picture, never as one image */
export const isGridFig = (f: Figure) => f.form === "photo-grid" && f.cells.length > 1;
/** the first picture of a grid (what stands for the plate in lists and previews) */
export const firstPanel = (f: Figure) => (isGridFig(f) ? f.cells[0].n : 0);

export function srcset(f: Figure, ext: string) {
  return sizesOf(f).sizes.map(({ w }) => `${imgUrl(f.id, w, ext)} ${w}w`).join(", ");
}

/** what the full-screen viewer (scripts/lightbox.ts) needs to show a figure, or one panel (n) of a grid plate */
export function lightbox(f: Figure, o: { n?: number; box?: number[]; kicker: string; title: string; text?: string; href: string; go: string }) {
  // a whole grid opens on its first picture; a panel is its own image file (pre: the file prefix), not a cut of the grid
  const n = o.n ?? (firstPanel(f) || undefined);
  const p = n ? panelSizes(f, n) : null;
  if (n && p) {
    const { box, ...rest } = o;
    return JSON.stringify({ id: f.id, pre: `p${n}-`, ws: p.sizes.map((x) => x.w), w: p.width, h: p.height, cols: 1, rows: 1, form: f.form, alt: o.n ? o.title : f.alt, ...rest, n });
  }
  const s = sizesOf(f);
  return JSON.stringify({ id: f.id, ws: s.sizes.map((x) => x.w), w: s.width, h: s.height, cols: f.cols, rows: f.rows, n: o.n, form: f.form, alt: o.n ? o.title : f.alt, ...o });
}

/** the small WebP that stands for a figure in search results (a grid: its first picture) */
export function thumbUrl(f: Figure) {
  const n = firstPanel(f);
  return n && panelSizes(f, n) ? panelImgUrl(f.id, n, 640, "webp") : imgUrl(f.id, 640, "webp");
}

/** a mid-size JPEG for Open Graph and search thumbnails */
export function ogImage(f: Figure) {
  const n = firstPanel(f), p = n ? panelSizes(f, n) : null;
  if (n && p) {
    const pick = p.sizes.find((x) => x.w === 1280) || p.sizes[p.sizes.length - 1];
    return { url: panelImgUrl(f.id, n, pick.w, "jpg"), w: pick.w, h: pick.h };
  }
  const s = sizesOf(f).sizes;
  const pick = s.find((x) => x.w === 1280) || s[s.length - 1];
  return { url: imgUrl(f.id, pick.w, "jpg"), w: pick.w, h: pick.h };
}
