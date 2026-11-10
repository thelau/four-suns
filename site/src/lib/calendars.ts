// Each civilisation's own calendar beside ours, for the year strips of seasonal plates (components/YearStrip.astro).
// The data (season bands, the date of each panel) lives in content/calendars/<world>.json, checked by the world expert;
// the conversions are computed here so every date on the site agrees.
import fs from "node:fs";
import path from "node:path";

const ROOT = path.resolve(process.cwd(), "..", "content", "calendars");

export type Band = { from: string; to: string; name: string; short?: string; kind: "dry" | "wet" | "fail" | "cold" | "warm" | "storm" | "closed" | "snow" | "green" | "harvest" };
export type Mark = { date: string; until?: string; name: string };
export type PanelDate = { date: string; until?: string; month?: boolean };
export type YearPlate = { year: number; bands: Band[]; marks?: Mark[]; panels: Record<string, PanelDate>; native_note?: string };
// the generic form of a civilisation's own calendar: its periods (months, moons) as Gregorian spans, optionally numbered
// days within them, and optionally a 260-day count fixed by one anchor day
export type Native = {
  label: string; note: string;
  months: { name: string; from: string; to: string; closed?: boolean }[];
  dayBase?: number;
  count?: { names: string[]; anchor: string; number: number; sign: number };
};
type CalendarFile = { world: string; system: string; native?: Native; plates: Record<string, YearPlate> };

const cache = new Map<string, CalendarFile | null>();
function file(wid: string) {
  if (!cache.has(wid)) {
    const p = path.join(ROOT, `${wid}.json`);
    cache.set(wid, fs.existsSync(p) ? JSON.parse(fs.readFileSync(p, "utf8")) : null);
  }
  return cache.get(wid)!;
}
export const yearPlate = (wid: string, fid: string) => file(wid)?.plates[fid] ?? null;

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

/** the last day a panel covers: the end of its range, the month's last day for a month-long panel, or its day */
function lastDay(p: PanelDate) {
  if (p.until) return p.until;
  if (!p.month) return p.date;
  const [y, m] = parse(p.date);
  return `${y}-${String(m).padStart(2, "0")}-${String(new Date(Date.UTC(y, m, 0)).getUTCDate()).padStart(2, "0")}`;
}
/**
 * The panels of a seasonal plate in reading order: by the day each one ends, then by panel number. A panel that spans
 * weeks ("18 January – 28 February") comes after the single months it covers ("January", "February"), so a season
 * reads January, February, then the whole winter, not January, the winter, February. Undated panels come last.
 */
export function panelOrder(yp: YearPlate, ns: number[]) {
  return [...ns].sort((a, b) => {
    const pa = yp.panels[String(a)], pb = yp.panels[String(b)];
    if (!pa || !pb) return pa ? -1 : pb ? 1 : a - b;
    return lastDay(pa).localeCompare(lastDay(pb)) || a - b;
  });
}

/** index of the season band a panel falls in (a range by its first day), or -1 */
export const seasonOf = (yp: YearPlate, p: PanelDate) => yp.bands.findIndex((b) => b.from <= p.date && p.date <= b.to);

function jdn(d: string) {
  const [y, m, dd] = parse(d);
  const a = Math.floor((14 - m) / 12), yy = y + 4800 - a, mm = m + 12 * a - 3;
  return dd + Math.floor((153 * mm + 2) / 5) + 365 * yy + Math.floor(yy / 4) - Math.floor(yy / 100) + Math.floor(yy / 400) - 32045;
}

// Maya: GMT correlation 584283, Classic 0-based haab' (the canon's rule; spellings as on the site)
const TZOLKIN = ["Imix", "Ik'", "Ak'b'al", "K'an", "Chikchan", "Kimi", "Manik'", "Lamat", "Muluk", "Ok", "Chuwen", "Eb'", "B'en", "Ix", "Men", "Kib'", "Kab'an", "Etz'nab'", "Kawak", "Ajaw"];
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
const mod = (a: number, b: number) => ((a % b) + b) % b;
/** one day in a generic calendar: { count: "7 Ehecatl" or "", day: "3 Toxcatl" or "Toxcatl", period index } */
function genericDay(nat: Native, d: string) {
  const k = nat.months.findIndex((m) => m.from <= d && d <= m.to);
  const m = nat.months[k];
  const day = !m ? "" : nat.dayBase === undefined ? m.name : `${jdn(d) - jdn(m.from) + nat.dayBase} ${m.name}`;
  const c = nat.count, n = c ? jdn(d) - jdn(c.anchor) : 0;
  return { count: c ? `${mod(c.number - 1 + n, 13) + 1} ${c.names[mod(c.sign + n, 20)]}` : "", day, k };
}
/** the civilisation's own date for one panel or day, or "" where no calendar is set (and for month-long panels) */
export function nativeDate(wid: string, p: PanelDate) {
  if (p.month) return "";
  const f = file(wid);
  if (f?.system === "maya") {
    const a = mayaDay(p.date);
    if (!p.until) return `${a.tzolkin} ${a.haab}`;
    const b = mayaDay(p.until);
    return a.month === b.month ? `${a.haab.split(" ")[0]}–${b.haab}` : `${a.haab} – ${b.haab}`;
  }
  const nat = f?.native;
  if (!nat) return "";
  const a = genericDay(nat, p.date);
  if (!p.until) return [a.count, a.day].filter(Boolean).join(" ");
  const b = genericDay(nat, p.until);
  if (a.k !== b.k) return `${a.day} – ${b.day}`;
  return nat.dayBase === undefined ? a.day : `${a.day.split(" ")[0]}–${b.day}`;
}
/** the own-calendar row under the strip: its periods cut to the year, its name and the reader's note */
export function nativeRow(wid: string, year: number) {
  const f = file(wid);
  if (f?.system === "maya") return {
    spans: haabSpans(year),
    label: "The haab' months",
    note: "Top row: our months. Bottom row: the haab', the 365-day year of 18 months of 20 days and the 5 closed days of the Wayeb'. Each date is given with its tzolk'in day and haab' position.",
  };
  const nat = f?.native;
  if (!nat) return null;
  const y0 = jdn(`${year}-01-01`), len = jdn(`${year + 1}-01-01`) - y0;
  const spans = nat.months
    .map((m) => ({ name: m.name, closed: !!m.closed, from: Math.max(0, jdn(m.from) - y0) / len, to: Math.min(len, jdn(m.to) + 1 - y0) / len }))
    .filter((m) => m.to > m.from);
  return { spans, label: nat.label.charAt(0).toUpperCase() + nat.label.slice(1), note: nat.note };
}
