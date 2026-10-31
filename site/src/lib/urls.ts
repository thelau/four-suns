// Every URL in the site, the API and the text exports comes from here.
import { images, type Figure } from "./content";

/** Absolute origin used in the API, sitemap, llms.txt and Open Graph. Set SITE_URL when the host is decided. */
export const SITE_URL = (process.env.SITE_URL || "http://localhost:4321").replace(/\/$/, "");
export const API = "/api/v1";
/** Search engines and bots: closed until Laurent decides access (docs/17-web-encyclopedia.md, open decision 1). */
export const PUBLIC_INDEXING = process.env.PUBLIC_INDEXING === "true";

export const abs = (path: string) => SITE_URL + path;

export const worldUrl = (wid: string) => `/${wid}/`;
export const sectionUrl = (wid: string, sid: string) => `/${wid}/${sid}/`;
export const figureUrl = (f: Pick<Figure, "id" | "world">) => `/${f.world}/figures/${f.id}/`;
export const longformAnchor = (lid: string) => `lf-${lid}`;
export const glossaryUrl = (id?: string) => `/glossary/${id ? "#" + id : ""}`;
export const atlasUrl = (wid?: string) => (wid ? `/atlas/${wid}/` : "/atlas/");

export const apiWorld = (wid: string) => `${API}/worlds/${wid}.json`;
export const apiSection = (wid: string, sid: string) => `${API}/worlds/${wid}/sections/${sid}.json`;
export const apiFigure = (fid: string) => `${API}/figures/${fid}.json`;
export const apiGeo = (wid: string, name: string) => `${API}/geo/${wid}/${name}.json`;

export const FORMATS = [
  { ext: "avif", type: "image/avif" },
  { ext: "webp", type: "image/webp" },
  { ext: "jpg", type: "image/jpeg" },
] as const;

export const imgUrl = (fid: string, w: number, ext: string) => `/img/${fid}/${w}.${ext}`;

/** derivative sizes for a figure: from the image manifest, or the standard ladder computed from the master */
export function sizesOf(f: Figure) {
  const e = images()[f.id];
  if (e) return { sizes: e.sizes, color: e.color, width: e.width, height: e.height };
  const W = f.master.width, H = f.master.height;
  const sizes = [640, 1280, 1920, 2880].filter((w) => w <= W).map((w) => ({ w, h: Math.round((H * w) / W) }));
  return { sizes, color: "", width: W, height: H };
}

export function srcset(f: Figure, ext: string) {
  return sizesOf(f).sizes.map(({ w }) => `${imgUrl(f.id, w, ext)} ${w}w`).join(", ");
}

/** a mid-size JPEG for Open Graph and search thumbnails */
export function ogImage(f: Figure) {
  const s = sizesOf(f).sizes;
  const pick = s.find((x) => x.w === 1280) || s[s.length - 1];
  return { url: imgUrl(f.id, pick.w, "jpg"), w: pick.w, h: pick.h };
}
