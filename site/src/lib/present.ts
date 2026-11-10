// Presentation helpers shared by pages.
import { site, worldFigures, world, queueOf, cellBoxes, type Figure } from "./content";
import { figureUrl, panelUrl, lightbox } from "./urls";
import { yearPlate, panelOrder, ourDate, nativeDate } from "./calendars";

/** a ready-to-paste citation (pages and API alike); thelau is the author, the AI is a tool and named as such */
export const citeOf = (title: string, wid: string | null, url: string) =>
  `${site().licence!.credit}, made with AI. "${title}"${wid ? `, ${world(wid).universe}` : ""}. ${url}. ${site().licence!.content.name}.`;
/** what in a topic is real and what is invented, as a rule of thumb for the whole civilisation */
export const realityOf = (wid: string) => {
  const y = world(wid).turning_point.year;
  return `Real: the land and the past${y ? ` up to ${y}` : " before the turning point"}. Invented: everything after the turning point, including every 2035 number.`;
};

/** A+ reads as done, "pending" and "to redraw" as open work; every other grade stays neutral */
export function gradeClass(g: string | undefined | null) {
  if (!g) return "";
  if (g === "A+") return "g-top";
  if (/pending|redraw/i.test(g)) return "g-open";
  return "";
}

/** plate numbers: every figure of a world numbered in reading order (Plate 1 ... Plate n) */
const plates = new Map<string, Map<string, number>>();
export function plateNo(f: Figure) {
  if (!plates.has(f.world)) plates.set(f.world, new Map(worldFigures(f.world).map((x, i) => [x.id, i + 1])));
  return plates.get(f.world)!.get(f.id) ?? 0;
}

export const formLabel: Record<string, string> = {
  "photo": "Generated picture",
  "photo-grid": "Plate of generated pictures",
  "plate": "Plate drawn in code",
  "map": "Map drawn in code",
};

export function figureKicker(f: Figure) {
  const n = plateNo(f);
  return `${world(f.world).name} · Plate ${n}`;
}

export const fmtDate = (d: string | null | undefined) => {
  if (!d) return "";
  const t = new Date(d + "T12:00:00Z");
  return isNaN(+t) ? d : t.toLocaleDateString("en-GB", { day: "numeric", month: "short", year: "numeric", timeZone: "UTC" });
};

const list = (ns: number[]) => (ns.length === 1 ? String(ns[0]) : `${ns.slice(0, -1).join(", ")} and ${ns[ns.length - 1]}`);
/** the reader-facing regeneration note of a figure ("" when nothing waits) */
export function queueNote(f: Figure) {
  const q = queueOf(f);
  if (!q.any) return "";
  if (!f.cells.length) return "Queued for regeneration";
  if (q.whole) return `All ${f.cells.length} panels queued for regeneration`;
  if (q.panels.length > 3) return `${q.panels.length} of ${f.cells.length} panels queued for regeneration`;
  return `${q.panels.length === 1 ? "Panel" : "Panels"} ${list(q.panels)} queued for regeneration`;
}

// ---------- what a topic page shows of a plate (components/FigureBlock.astro and the topic's opening picture) ----------
const MONTH = /\b(January|February|March|April|May|June|July|August|September|October|November|December)\b/;
/** a grid plate shown panel by panel on a topic page */
export const isSeq = (f: Figure) => f.form === "photo-grid" && cellBoxes(f).length > 1;
/** a panel's name; on a seasonal plate the date prefix ("20 March: the equinox serpent") is dropped, the date line says it */
export function panelName(f: Figure, l: string) {
  if (!isSeq(f) || !yearPlate(f.world, f.id)) return l;
  const m = l.match(/^([^:]+):\s*(.+)$/);
  return m && MONTH.test(m[1]) ? m[2].charAt(0).toUpperCase() + m[2].slice(1) : l;
}
/** the date of a panel of a seasonal plate, ours and the civilisation's own, or null */
export function panelWhen(f: Figure, n: number) {
  const p = isSeq(f) ? yearPlate(f.world, f.id)?.panels[String(n)] : null;
  return p ? { ours: ourDate(p), own: nativeDate(f.world, p) } : null;
}
/** the panel numbers of a grid plate in the order the page shows them (date order on a seasonal plate) */
export function panelsShown(f: Figure) {
  const ns = cellBoxes(f).map((c) => c.n);
  const yp = isSeq(f) ? yearPlate(f.world, f.id) : null;
  return yp ? panelOrder(yp, ns) : ns;
}
/** the full-screen viewer's data for one panel of a grid plate */
export function panelLb(f: Figure, n: number) {
  const c = cellBoxes(f).find((x) => x.n === n)!;
  const w = panelWhen(f, n);
  return lightbox(f, { n, box: [c.x, c.y, c.w, c.h], kicker: w ? `${w.ours}${w.own ? ` · ${w.own}` : ""}` : `Plate ${plateNo(f)} · ${f.title}`,
    title: panelName(f, c.label), text: c.text, href: panelUrl(f, n), go: "Open this panel's page" });
}
/** the full-screen viewer's data for a whole plate */
export const plateLb = (f: Figure) => lightbox(f, { kicker: `Plate ${plateNo(f)}`, title: f.title, text: f.caption, href: figureUrl(f), go: `Open plate ${plateNo(f)}` });
