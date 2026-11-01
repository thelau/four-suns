// Presentation helpers shared by pages.
import { site, worldFigures, world, queueOf, type Figure } from "./content";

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
