// Presentation helpers shared by pages.
import { worldFigures, world, type Figure } from "./content";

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
  "photo": "Photograph",
  "photo-grid": "Plate of photographs",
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
