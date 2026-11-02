// Each civilisation's own calendar beside ours, for the year strips of seasonal plates (components/YearStrip.astro).
// The data (season bands, the date of each panel) lives in content/calendars/<world>.json, checked by the world expert;
// the conversions are computed here so every date on the site agrees.
import fs from "node:fs";
import path from "node:path";

const ROOT = path.resolve(process.cwd(), "..", "content", "calendars");

export type Band = { from: string; to: string; name: string; kind: "dry" | "wet" | "fail" | "cold" | "warm" | "storm" | "closed" };
export type Mark = { date: string; until?: string; name: string };
export type PanelDate = { date: string; until?: string; month?: boolean };
export type YearPlate = { year: number; bands: Band[]; marks?: Mark[]; panels: Record<string, PanelDate>; native_note?: string };
type CalendarFile = { world: string; system: string; plates: Record<string, YearPlate> };

const cache = new Map<string, CalendarFile | null>();
function file(wid: string) {
  if (!cache.has(wid)) {
    const p = path.join(ROOT, `${wid}.json`);
    cache.set(wid, fs.existsSync(p) ? JSON.parse(fs.readFileSync(p, "utf8")) : null);
  }
  return cache.get(wid)!;
}
export const yearPlate = (wid: string, fid: string) => file(wid)?.plates[fid] ?? null;
export const systemOf = (wid: string) => file(wid)?.system ?? "";

const MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
const parse = (d: string) => d.split("-").map(Number) as [number, number, number];
/** 0..1 position of a date in its year (noon), for placing marks on the strip */
export function yearPos(d: string) {
  const [y, m, dd] = parse(d);
  const start = Date.UTC(y, 0, 1), len = Date.UTC(y + 1, 0, 1) - start;
  return (Date.UTC(y, m - 1, dd, 12) - start) / len;
}
export const monthName = (d: string) => MONTHS[parse(d)[1] - 1];
/** "20 March", "23–27 March", "1 July" or, for a month-long panel, "January" */
export function ourDate(p: PanelDate) {
  const [, m, d] = parse(p.date);
  if (p.month) return MONTHS[m - 1];
  if (!p.until) return `${d} ${MONTHS[m - 1]}`;
  const [, m2, d2] = parse(p.until);
  return m2 === m ? `${d}–${d2} ${MONTHS[m - 1]}` : `${d} ${MONTHS[m - 1]} – ${d2} ${MONTHS[m2 - 1]}`;
}

/** index of the season band a panel falls in (a range by its first day), or -1 */
export const seasonOf = (yp: YearPlate, p: PanelDate) => yp.bands.findIndex((b) => b.from <= p.date && p.date <= b.to);

function jdn(d: string) {
  const [y, m, dd] = parse(d);
  const a = Math.floor((14 - m) / 12), yy = y + 4800 - a, mm = m + 12 * a - 3;
  return dd + Math.floor((153 * mm + 2) / 5) + 365 * yy + Math.floor(yy / 4) - Math.floor(yy / 100) + Math.floor(yy / 400) - 32045;
}

// Maya: GMT correlation 584283, Classic 0-based haab' (the canon's rule; spellings as on the site)
const TZOLKIN = ["Imix", "Ik'", "Ak'b'al", "K'an", "Chikchan", "Kimi", "Manik'", "Lamat", "Muluk", "Ok", "Chuwen", "Eb'", "B'en", "Ix", "Men", "K'ib'", "Kab'an", "Etz'nab'", "Kawak", "Ajaw"];
export const HAAB = ["Pop", "Wo'", "Sip", "Sotz'", "Sek", "Xul", "Yaxk'in", "Mol", "Ch'en", "Yax", "Sak", "Keh", "Mak", "K'ank'in", "Muwan", "Pax", "K'ayab'", "Kumk'u", "Wayeb'"];
const md = (d: string) => jdn(d) - 584283;
export function mayaDay(d: string) {
  const n = md(d);
  const tz = `${((n + 3) % 13 + 13) % 13 + 1} ${TZOLKIN[((n + 19) % 20 + 20) % 20]}`;
  const h = ((n + 348) % 365 + 365) % 365;
  return { tzolkin: tz, haab: `${h % 20} ${HAAB[Math.floor(h / 20)]}`, month: Math.floor(h / 20) };
}
/** the haab' months as spans of the given year: [{name, from (0..1), to (0..1)}], cut at the year's edges */
export function haabSpans(year: number) {
  const out: { name: string; from: number; to: number; closed: boolean }[] = [];
  const start = jdn(`${year}-01-01`), len = jdn(`${year + 1}-01-01`) - start;
  let k = 0;
  while (k < len) {
    const n = start + k - 584283, h = ((n + 348) % 365 + 365) % 365, mi = Math.floor(h / 20);
    const left = (mi === 18 ? 5 : 20) - (h % 20);
    const to = Math.min(len, k + left);
    out.push({ name: HAAB[mi], from: k / len, to: to / len, closed: mi === 18 });
    k = to;
  }
  return out;
}
/** the civilisation's own date for one panel, or "" where no calendar is set */
export function nativeDate(system: string, p: PanelDate) {
  if (system !== "maya") return "";
  if (p.month) return "";
  const a = mayaDay(p.date);
  if (!p.until) return `${a.tzolkin} ${a.haab}`;
  const b = mayaDay(p.until);
  return a.month === b.month ? `${a.haab.split(" ")[0]}–${b.haab}` : `${a.haab} – ${b.haab}`;
}
