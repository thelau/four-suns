// The static API for bots (/api/v1/...). Built from the same loaders as the pages. Described by /openapi.json
// (src/lib/openapi.ts); scripts/check.mjs validates every generated file against it.
import {
  site, worlds, world, sections, section, readingOrder, chapterOf, worldChapters, sectionFigures, figure, figures,
  hasFigure, longform, glossary, cellBoxes, neighbours, queueOf, promptItems, canonCard, documents, openQuestions, makingOf, references, type Figure,
} from "./content";
import {
  abs, refImgUrl, SITE_URL, API, worldUrl, sectionUrl, figureUrl, panelUrl, apiPanel, apiWorld, apiSection, apiFigure, apiGeo, imgUrl, sizesOf, panelSizes, panelImgUrl, FORMATS, atlasUrl,
  glossaryUrl, longformAnchor, apiAtlas,
} from "./urls";
import { mdToText } from "./markdown";
import { plateNo, queueNote, citeOf, realityOf } from "./present";

export const API_VERSION = "1.0.0";
export const API_SCHEMA = "four-suns-api/1";
const FMT_KEY: Record<string, string> = { avif: "avif", webp: "webp", jpg: "jpeg" };

export const json = (data: unknown) =>
  new Response(JSON.stringify(data, null, 1) + "\n", { headers: { "Content-Type": "application/json; charset=utf-8" } });

/** the terms, carried by every file, so an agent can answer "may I use this?" from the data alone */
export function licence() {
  const L = site().licence!;
  return {
    name: L.content.name, url: L.content.url, credit: L.credit, terms: abs("/use/"),
    commercial: `Anything commercial (a monetised channel or sponsorship, paid products, commercial AI training) needs written permission: ${L.contact}.`,
    ai: L.ai,
  };
}
const cite = citeOf;
/** what waits for regeneration, in words ("final" when nothing does) */
const status = (f: Figure) => {
  const q = queueNote(f);
  return q ? `${q} after review; captions describe the pictures shown now.` : "final";
};

export function images(f: Figure) {
  const s = sizesOf(f);
  const out: Record<string, { width: number; height: number; url: string }[]> = {};
  for (const fm of FORMATS.filter((x) => x.ext !== "jpg")) out[FMT_KEY[fm.ext]] = s.sizes.map(({ w, h }) => ({ width: w, height: h, url: abs(imgUrl(f.id, w, fm.ext)) }));
  return out;
}

export function figureSummary(f: Figure) {
  return {
    id: f.id,
    title: f.title,
    caption: f.caption,
    form: f.form,
    panels: f.cells.length,
    queued: queueOf(f).any,
    thumbnail: abs(imgUrl(f.id, 640, "webp")),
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
    alt: f.alt,
    status: status(f),
    queue: { panels: queueOf(f).panels, whole: queueOf(f).whole },
    credits: f.credits,
    tags: f.tags,
    master: { width: f.master.width, height: f.master.height },
    images: images(f),
    url: abs(figureUrl(f)),
    panel_api: f.form === "photo-grid" && f.cells.length > 1 ? abs(apiPanel(f.id, 1)).replace(/1\.json$/, "{n}.json") : null,
    licence: licence(),
    cite: cite(f.title, f.world, abs(figureUrl(f))),
    links: {
      world: abs(apiWorld(f.world)),
      section: sec ? abs(apiSection(f.world, sec)) : null,
    },
    prompts: promptItems(f).map((p) => ({ panel: p.n, prompt: p.text })),
  };
}

/** one panel of a grid plate: what a shared panel link shows, as data */
export function panelJson(f: Figure, n: number) {
  const boxes = cellBoxes(f);
  const c = boxes.find((x) => x.n === n)!;
  const largest = sizesOf(f).sizes.at(-1)!;
  const pr = promptItems(f).find((p) => p.n === n || p.n === null);
  return {
    schema: API_SCHEMA,
    figure: f.id,
    world: f.world,
    section: f.section,
    plate: plateNo(f),
    plate_title: f.title,
    panel: n,
    of: boxes.length,
    label: c.label,
    text: c.text ?? null,
    status: c.pending_rerender ? "Queued to be remade after review; the caption describes the picture shown now." : "final",
    box: { x: +c.x.toFixed(6), y: +c.y.toFixed(6), w: +c.w.toFixed(6), h: +c.h.toFixed(6) },
    image: { url: abs(imgUrl(f.id, largest.w, "webp")), width: largest.w, height: largest.h, note: "The whole plate; the panel is its box (fractions of the width and height)." },
    picture: (() => { const p = panelSizes(f, n); const l = p?.sizes.at(-1); return p && l ? { url: abs(panelImgUrl(f.id, n, l.w, "webp")), width: l.w, height: l.h, full_size: p.full, note: "This panel as its own picture, at its largest size." } : null; })(),
    url: abs(panelUrl(f, n)),
    plate_api: abs(apiFigure(f.id)),
    licence: licence(),
    cite: cite(`${c.label}, ${f.title}`, f.world, abs(panelUrl(f, n))),
    prompt: pr ? pr.text : null,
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
  if (sid === "grades") Object.assign(special, {
    canon_notes: w.canon_notes,
    missing: w.missing,
    regeneration_queue: figures().filter((f) => f.world === wid && queueOf(f).any).map((f) => ({ ...figureSummary(f), panels: queueOf(f).panels, whole: queueOf(f).whole })),
  });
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
      figures: g.figures.filter(hasFigure).map((fid) => {
        const f = figure(fid);
        return { ...figureSummary(f), cells: cellBoxes(f).map((c) => ({ n: c.n, label: c.label, text: c.text ?? null })) };
      }),
    })),
    longform: s.longform.map((lid) => {
      const lf = longform(wid, lid);
      return { id: lf.id, title: lf.title, lead: lf.lead, sources: lf.sources, url: abs(`${sectionUrl(wid, sid)}#${longformAnchor(lid)}`), markdown: lf.body };
    }),
    to_make: s.to_make,
    url: abs(sectionUrl(wid, sid)),
    reality: `Alternate history. ${realityOf(wid)}`,
    licence: licence(),
    cite: cite(s.title, wid, abs(sectionUrl(wid, sid))),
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
  const { canon_folder: _cf, to_make_notes: _tm, grades_summary: _gs, review: _rv, kit: _kt, ...rest } = w;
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
    licence: licence(),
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
    licence: S.licence ? { summary: S.licence.summary, content: S.licence.content, code: S.licence.code, credit: S.licence.credit, ai: S.licence.ai, url: abs("/use/") } : null,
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
      known_as: w.known_as?.names ?? [],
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
      panel: abs(`${API}/figures/{figure}/{n}.json`),
      glossary: abs(`${API}/glossary.json`),
      world_states: abs(`${API}/geo/{world}/world_states.json`),
      city_plan: abs(`${API}/geo/{world}/city_plan.json`),
      atlas: abs(`${API}/geo/{world}/atlas.json`),
      atlas_layer: abs(`${API}/geo/{world}/{layer}.geojson`),
      canon: abs(`${API}/worlds/{world}/canon.json`),
      documents: abs(`${API}/worlds/{world}/documents.json`),
      open_questions: abs(`${API}/worlds/{world}/open_questions.json`),
      making_of: abs(`${API}/making-of.json`),
      skill: abs("/skill/four-suns-skill.zip"),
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
    terms: terms.map((t) => ({ ...t, url: abs(glossaryUrl(t.id, t.world)) })),
  };
}

export function canonJson(wid: string) {
  const w = world(wid);
  const c = canonCard(wid)!;
  const { edited: _e, ...card } = c as typeof c & { edited?: boolean };
  return {
    schema: API_SCHEMA, world: wid, universe: w.universe, name: w.name, known_as: w.known_as?.names ?? [],
    turning_point: w.turning_point,
    how_to_use: "Call this first before making anything set in this civilisation. Keep the constants; paste in_words when describing a scene; never break the never-list; respect what is handled with care. One civilisation at a time: never mix it with the others. No writing inside pictures. Licence: /use/.",
    licence: licence(),
    never: card.never, respect: card.respect, in_words: card.in_words, mix: card.mix,
    ...card,
    scales: card.scales.map((s) => ({ ...s, plate: s.figure && hasFigure(s.figure) ? abs(apiFigure(s.figure)) : null })),
    looks: card.looks.map((l) => ({ ...l, plate: l.figure && hasFigure(l.figure) ? abs(apiFigure(l.figure)) : null })),
    reference_sheets: (references(wid)?.items ?? []).map((r) => ({
      id: r.id, kind: r.kind, title: r.title, text: r.text, width: r.width, height: r.height,
      image: abs(refImgUrl(wid, r.id, r.sizes[r.sizes.length - 1].w, "webp")),
      use: r.kind === "ornament" ? "Attach as a reference for any locally made pattern; foreigners wear their own." : "Attach as the last reference when the picture shows this structure; it fixes form only, render real things.",
    })),
    url: abs(`/${wid}/canon/`),
  };
}
export function documentsJson(wid: string) {
  return {
    schema: API_SCHEMA, world: wid,
    note: "Documents from inside the world, written by its own people in 2035. Invented; their facts follow the canon.",
    documents: documents(wid).map((d) => ({ id: d.id, title: d.title, kind: d.kind, voice: d.voice, date: d.date, place: d.place, summary: d.summary, markdown: d.body, url: abs(`/${wid}/documents/${d.id}/`) })),
  };
}
export function openQuestionsJson(wid: string) {
  return { schema: API_SCHEMA, world: wid, note: "Questions only members of the culture, speakers of its languages or specialists can answer, each with the working answer used for now. Answers: see /use/.", markdown: openQuestions(wid) };
}
export function makingJson() {
  return { schema: API_SCHEMA, pages: makingOf().map((p) => ({ id: p.id, title: p.title, lead: p.lead, markdown: p.body, url: abs(`/making-of/${p.id}/`) })) };
}

/** every topic as one searchable record, so a client (the hosted MCP server) can search all civilisations with one request */
export function searchIndexJson() {
  const entries = worlds().flatMap((w) => sections(w.id).map((s) => {
    const j = sectionJson(w.id, s.id) as any;
    const text = [j.title, j.lead.text, ...j.specs.map((x: any) => `${x.label} ${x.value}`), ...j.groups.flatMap((g: any) => g.figures.map((f: any) => `${f.title} ${f.caption}`))].join(" ");
    return { civilisation: w.id, topic: s.id, title: j.title, lead: String(j.lead.text).slice(0, 240), url: j.url, text };
  }));
  return { schema: API_SCHEMA, count: entries.length, entries };
}
