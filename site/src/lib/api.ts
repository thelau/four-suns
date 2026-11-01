// The static API for bots (/api/v1/...). Built from the same loaders as the pages. Described by /openapi.json
// (src/lib/openapi.ts); scripts/check.mjs validates every generated file against it.
import {
  site, worlds, world, sections, section, readingOrder, chapterOf, worldChapters, sectionFigures, figure, figures,
  hasFigure, longform, glossary, cellBoxes, neighbours, type Figure,
} from "./content";
import {
  abs, SITE_URL, API, worldUrl, sectionUrl, figureUrl, apiWorld, apiSection, apiFigure, apiGeo, imgUrl, sizesOf, FORMATS, atlasUrl,
  glossaryUrl, longformAnchor, apiAtlas,
} from "./urls";
import { mdToText } from "./markdown";
import { plateNo } from "./present";

export const API_VERSION = "1.0.0";
export const API_SCHEMA = "four-suns-api/1";
const FMT_KEY: Record<string, string> = { avif: "avif", webp: "webp", jpg: "jpeg" };

export const json = (data: unknown) =>
  new Response(JSON.stringify(data, null, 1) + "\n", { headers: { "Content-Type": "application/json; charset=utf-8" } });

export function images(f: Figure) {
  const s = sizesOf(f);
  const out: Record<string, { width: number; height: number; url: string }[]> = {};
  for (const fm of FORMATS) out[FMT_KEY[fm.ext]] = s.sizes.map(({ w, h }) => ({ width: w, height: h, url: abs(imgUrl(f.id, w, fm.ext)) }));
  return out;
}

export function figureSummary(f: Figure) {
  return {
    id: f.id,
    title: f.title,
    caption: f.caption,
    form: f.form,
    panels: f.cells.length,
    grade: f.grade?.grade ?? null,
    thumbnail: abs(imgUrl(f.id, 640, "jpg")),
    url: abs(figureUrl(f)),
    api: abs(apiFigure(f.id)),
  };
}

export function figureJson(f: Figure) {
  const sec = f.section;
  return {
    schema: API_SCHEMA,
    id: f.id,
    world: f.world,
    section: sec,
    group: f.group,
    plate: plateNo(f),
    title: f.title,
    caption: f.caption,
    kind: f.kind,
    form: f.form,
    rows: f.rows,
    cols: f.cols,
    cells: cellBoxes(f).map((c) => ({ n: c.n, label: c.label, text: c.text ?? null, pending_rerender: !!c.pending_rerender, box: { x: +c.x.toFixed(6), y: +c.y.toFixed(6), w: +c.w.toFixed(6), h: +c.h.toFixed(6) } })),
    labels_from: f.labels_from,
    alt: f.alt,
    grade: f.grade,
    credits: f.credits,
    tags: f.tags,
    master: { width: f.master.width, height: f.master.height },
    images: images(f),
    url: abs(figureUrl(f)),
    links: {
      world: abs(apiWorld(f.world)),
      section: sec ? abs(apiSection(f.world, sec)) : null,
    },
  };
}

export function sectionJson(wid: string, sid: string) {
  const s = section(wid, sid);
  const w = world(wid);
  const order = readingOrder(wid);
  const i = order.findIndex((x) => x.id === sid);
  const { prev, next } = neighbours(order, i);
  const ch = chapterOf(sid);
  const special: Record<string, unknown> = {};
  if (sid === "history") special.turning_point = w.turning_point;
  if (sid === "dress") special.dress_code = w.people_note;
  if (sid === "grades") Object.assign(special, { canon_notes: w.canon_notes, grades: w.grades_summary, review: w.review, missing: w.missing, kit: w.kit });
  return {
    schema: API_SCHEMA,
    id: s.id,
    world: wid,
    title: s.title,
    chapter: ch ? { id: ch.id, title: ch.title } : null,
    position: i + 1,
    textual: s.textual,
    lead: { markdown: s.body, text: mdToText(s.body) },
    special,
    specs: s.specs.map(([label, value]) => ({ label, value })),
    groups: s.groups.map((g) => ({
      name: g.name,
      lead: g.lead,
      row: g.row,
      figures: g.figures.filter(hasFigure).map((fid) => figureSummary(figure(fid))),
    })),
    longform: s.longform.map((lid) => {
      const lf = longform(wid, lid);
      return { id: lf.id, title: lf.title, lead: lf.lead, sources: lf.sources, url: abs(`${sectionUrl(wid, sid)}#${longformAnchor(lid)}`), markdown: lf.body };
    }),
    to_make: s.to_make,
    url: abs(sectionUrl(wid, sid)),
    links: {
      world: abs(apiWorld(wid)),
      prev: prev ? abs(apiSection(wid, prev.id)) : null,
      next: next ? abs(apiSection(wid, next.id)) : null,
    },
  };
}

export function worldJson(wid: string) {
  const w = world(wid);
  const lfHome = new Map<string, string>();
  for (const s of sections(wid)) for (const lid of s.longform) if (!lfHome.has(lid)) lfHome.set(lid, s.id);
  const { canon_folder: _cf, to_make_notes: _tm, ...rest } = w;
  return {
    schema: API_SCHEMA,
    ...rest,
    infobox: [...w.infobox, ["Central question", w.tension]],
    infobox_figures: Object.fromEntries(Object.entries(w.infobox_figures).map(([k, fid]) => [k, hasFigure(fid) ? figureSummary(figure(fid!)) : null])),
    chapters: worldChapters(wid).map((c) => ({
      id: c.id,
      title: c.title,
      lead: c.lead,
      sections: c.items.map((s) => ({
        id: s.id,
        title: s.title,
        lead: mdToText(s.body),
        figures: sectionFigures(s).length,
        longform: s.longform,
        url: abs(sectionUrl(wid, s.id)),
        api: abs(apiSection(wid, s.id)),
      })),
    })),
    longform: w.longform.map((lid) => {
      const lf = longform(wid, lid);
      const sid = lfHome.get(lid) ?? null;
      return { id: lid, title: lf.title, lead: lf.lead, section: sid, api: sid ? abs(apiSection(wid, sid)) : null };
    }),
    figures: figures().filter((f) => f.world === wid).map((f) => f.id),
    url: abs(worldUrl(wid)),
    links: {
      atlas: abs(atlasUrl(wid)),
      world_states: abs(apiGeo(wid, "world_states")),
      city_plan: abs(apiGeo(wid, "city_plan")),
      atlas_data: abs(apiAtlas(wid)),
    },
  };
}

export function indexJson() {
  const S = site();
  const W = worlds();
  return {
    schema: API_SCHEMA,
    version: API_VERSION,
    content_schema: S.schema,
    generated: S.generated.date,
    base_url: SITE_URL || null,
    urls: SITE_URL ? "absolute" : "root-relative: resolve them against the URL you fetched this file from",
    title: `${S.title}: ${S.subtitle}`,
    description: S.eyebrow,
    intro: S.intro,
    access: "Not yet public: robots.txt disallows crawling until hosting, access and terms are decided.",
    counts: {
      worlds: W.length,
      sections: W.reduce((n, w) => n + sections(w.id).length, 0),
      figures: figures().length,
      glossary_terms: glossary().length,
    },
    worlds: W.map((w) => ({
      id: w.id,
      name: w.name,
      universe: w.universe,
      turning_point: w.turning_point,
      capital: w.capital,
      accent: w.accent,
      sections: readingOrder(w.id).map((s) => s.id),
      url: abs(worldUrl(w.id)),
      api: abs(apiWorld(w.id)),
    })),
    chapters: S.chapters.map((c) => ({ id: c.id, title: c.title, lead: c.lead, sections: c.sections })),
    endpoints: {
      index: abs(`${API}/index.json`),
      world: abs(`${API}/worlds/{world}.json`),
      section: abs(`${API}/worlds/{world}/sections/{section}.json`),
      figure: abs(`${API}/figures/{figure}.json`),
      glossary: abs(`${API}/glossary.json`),
      world_states: abs(`${API}/geo/{world}/world_states.json`),
      city_plan: abs(`${API}/geo/{world}/city_plan.json`),
      atlas: abs(`${API}/geo/{world}/atlas.json`),
      atlas_layer: abs(`${API}/geo/{world}/{layer}.geojson`),
      openapi: abs("/openapi.json"),
      llms: abs("/llms.txt"),
      llms_full: abs("/llms-full.txt"),
    },
  };
}

export function glossaryJson() {
  const terms = glossary();
  return {
    schema: API_SCHEMA,
    count: terms.length,
    terms: terms.map((t) => ({ ...t, url: abs(glossaryUrl(t.id)) })),
  };
}
