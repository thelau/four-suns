// Four Suns MCP tools, shared by the local server (server.mjs) and the hosted Worker (worker.mjs).
// Everything comes from the site's static API (/api/v1/...): no data of its own, always as current as the site it reads.
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { z } from "zod";

const cache = new Map();

/** a fresh MCP server (all tools) reading the Four Suns site at `base` */
export function makeServer(base) {
const BASE = String(base).replace(/\/$/, "");
const API = `${BASE}/api/v1`;
async function get(path, kind = "json") {
  const url = path.startsWith("http") ? path : path.startsWith("/") ? BASE + path : `${API}/${path}`;
  if (cache.has(url)) return cache.get(url);
  const r = await fetch(url);
  if (!r.ok) throw new Error(`${r.status} for ${url}`);
  const v = kind === "json" ? await r.json() : await r.text();
  if (cache.size > 300) cache.delete(cache.keys().next().value);
  cache.set(url, v);
  return v;
}
const text = (v) => ({ content: [{ type: "text", text: typeof v === "string" ? v : JSON.stringify(v, null, 1) }] });
const fail = (e) => ({ content: [{ type: "text", text: `Error: ${e.message}` }], isError: true });
const wrap = (fn) => async (args) => { try { return text(await fn(args)); } catch (e) { return fail(e); } };

/** the licence block repeats in every file; get_use returns it once, so tool answers carry a one-line pointer instead */
/** every tool only reads the Four Suns site: nothing is written, deleted or sent anywhere else */
const READ_ONLY = { readOnlyHint: true, destructiveHint: false, idempotentHint: true, openWorldHint: false };
const LICENCE_NOTE = "CC BY-NC-SA 4.0, non-commercial; call get_use for the terms.";
const lean = (o, drop = []) => { if (!o || typeof o !== "object" || Array.isArray(o)) return o; const c = { ...o }; for (const k of ["licence", ...drop]) delete c[k]; c.licence_note = LICENCE_NOTE; return c; };
async function civs() {
  const ix = await get("index.json");
  return ix.worlds;
}
async function resolveCiv(q) {
  const s = String(q || "").toLowerCase().trim();
  for (const w of await civs()) {
    const names = [w.id, w.name, w.universe, ...(w.known_as || [])].map((x) => String(x).toLowerCase().replace(/^the /, ""));
    if (names.some((n) => n === s.replace(/^the /, "") || n.startsWith(s))) return w.id;
  }
  const W = await Promise.all((await civs()).map((w) => get(`worlds/${w.id}.json`)));
  const hit = W.find((w) => (w.known_as?.names || []).some((n) => n.toLowerCase().includes(s)));
  if (hit) return hit.id;
  throw new Error(`Unknown civilisation "${q}". Call list_civilisations.`);
}

function build() {
  const server = new McpServer(
    { name: "four-suns", title: "Four Suns", version: "0.1.1", websiteUrl: "https://four-suns.pages.dev", icons: [{ src: "https://four-suns.pages.dev/favicon.svg", mimeType: "image/svg+xml", sizes: ["any"] }] },
    { instructions: "Four Suns is a civilisation design: parallel universes in which one Indigenous civilisation was never conquered, each seen in 2035. Call get_canon for a civilisation before making anything set in it. One civilisation at a time: never mix them. No writing inside pictures. Licence: CC BY-NC-SA 4.0 for the civilisations; commercial use needs permission (see get_use)." },
  );
  const civ = z.string().describe("Civilisation: id (mexica, inca, maya, haud), name, universe or popular name (e.g. Aztecs, Iroquois)");

  server.registerTool("list_civilisations", {
    title: "List civilisations",
    annotations: READ_ONLY,
    description: "Every civilisation with its universe, popular name, turning point and capital.",
    inputSchema: {},
  }, wrap(async () => {
    const W = await civs();
    return Promise.all(W.map(async (w) => {
      const x = await get(`worlds/${w.id}.json`);
      return { id: w.id, name: w.name, universe: w.universe, known_as: x.known_as?.names || [], turning_point: w.turning_point, capital: w.capital, lead: x.lead };
    }));
  }));

  server.registerTool("get_canon", {
    title: "Get a civilisation's canon card",
    annotations: READ_ONLY,
    description: "Call this first before making anything set in a civilisation: what never changes, the words to paste when describing a scene, the world at four scales, key looks, the mix of local and borrowed culture, the never-list and what is handled with care.",
    inputSchema: { civilisation: civ, include_reference_sheets: z.boolean().optional().describe("Also list the code-drawn reference sheets (image files for picture work; default false)") },
  }, wrap(async ({ civilisation, include_reference_sheets }) => lean(await get(`worlds/${await resolveCiv(civilisation)}/canon.json`), include_reference_sheets ? [] : ["reference_sheets"])));

  server.registerTool("get_overview", {
    title: "Get a civilisation's overview",
    annotations: READ_ONLY,
    description: "Key facts, lead, turning point and the list of topics (chapters and sections) of one civilisation.",
    inputSchema: { civilisation: civ },
  }, wrap(async ({ civilisation }) => {
    const w = await get(`worlds/${await resolveCiv(civilisation)}.json`);
    return { id: w.id, name: w.name, universe: w.universe, known_as: w.known_as, turning_point: w.turning_point, lead: w.lead, core: w.core, tension: w.tension, infobox: w.infobox, canon_notes: w.canon_notes, chapters: w.chapters.map((c) => ({ title: c.title, topics: c.sections.map((s) => ({ id: s.id, title: s.title, lead: String(s.lead || "").slice(0, 140) })) })), licence_note: LICENCE_NOTE };
  }));

  server.registerTool("get_topic", {
    title: "Get one topic",
    annotations: READ_ONLY,
    description: "One topic of a civilisation (e.g. transport, food, justice, arts, notables): lead, key facts, plates with their panel captions, and attached long texts.",
    inputSchema: { civilisation: civ, topic: z.string().describe("Topic id, e.g. transport"), include_long_texts: z.boolean().optional().describe("Include the long texts in full (default false: titles and leads only)") },
  }, wrap(async ({ civilisation, topic, include_long_texts }) => {
    const s = await get(`worlds/${await resolveCiv(civilisation)}/sections/${topic}.json`);
    return lean({ ...s, longform: s.longform.map((l) => (include_long_texts ? l : { id: l.id, title: l.title, lead: l.lead, url: l.url })) });
  }));

  server.registerTool("search", {
    title: "Search",
    annotations: READ_ONLY,
    description: "Find topics and plates whose text matches every word of the query, in one civilisation or all of them.",
    inputSchema: { query: z.string(), civilisation: civ.optional(), limit: z.number().int().min(1).max(50).optional() },
  }, wrap(async ({ query, civilisation, limit = 12 }) => {
    const words = query.toLowerCase().split(/\s+/).filter((w) => w.length > 1);
    const wid = civilisation ? await resolveCiv(civilisation) : null;
    const idx = await get("search-index.json");
    const hits = [];
    for (const e of idx.entries) {
      if (wid && e.civilisation !== wid) continue;
      const hay = e.text.toLowerCase();
      if (!words.every((x) => hay.includes(x))) continue;
      hits.push({ civilisation: e.civilisation, topic: e.topic, title: e.title, lead: e.lead, url: e.url, score: words.reduce((k, x) => k + hay.split(x).length - 1, 0) });
    }
    return hits.sort((a, b) => b.score - a.score).slice(0, limit);
  }));

  server.registerTool("get_plate", {
    title: "Get a plate",
    annotations: READ_ONLY,
    description: "One plate (image): title, caption, panels with captions and positions, regeneration status, and image URLs by size.",
    inputSchema: { id: z.string().describe("Plate (figure) id, from get_topic or search"), include_prompts: z.boolean().optional().describe("Also return the picture prompts of every panel (large, about 17 KB; default false)") },
  }, wrap(async ({ id, include_prompts }) => lean(await get(`figures/${id}.json`), include_prompts ? [] : ["prompts"])));

  server.registerTool("get_documents", {
    title: "Get documents from inside a civilisation",
    annotations: READ_ONLY,
    description: "Texts written by the civilisation's own people in 2035 (notices, school readers, news, records). Useful as voice references.",
    inputSchema: { civilisation: civ },
  }, wrap(async ({ civilisation }) => lean(await get(`worlds/${await resolveCiv(civilisation)}/documents.json`))));

  server.registerTool("get_glossary", {
    title: "Get glossary",
    annotations: READ_ONLY,
    description: "Glossary terms of one civilisation (and the general terms), with definitions. Definitions are cut to 200 characters unless full_definitions is true; use query to look up one term.",
    inputSchema: { civilisation: civ.optional(), query: z.string().optional().describe("Only terms whose name or definition contains this text"), full_definitions: z.boolean().optional().describe("Return complete definitions (default false: first 200 characters)") },
  }, wrap(async ({ civilisation, query, full_definitions }) => {
    const g = await get("glossary.json");
    const wid = civilisation ? await resolveCiv(civilisation) : null;
    const q = query ? query.toLowerCase() : "";
    return g.terms
      .filter((t) => !wid || t.world === wid || !t.world)
      .filter((t) => !q || `${t.term} ${t.definition}`.toLowerCase().includes(q))
      .map(({ id, term, world, definition }) => ({ id, term, world, definition: full_definitions || String(definition).length <= 200 ? definition : String(definition).slice(0, 200).trimEnd() + "…" }));
  }));

  server.registerTool("get_open_questions", {
    title: "Get open questions",
    annotations: READ_ONLY,
    description: "Questions only members of the culture, speakers of its languages or specialists can answer, with the working answer used for now. Check these before treating a working answer as settled.",
    inputSchema: { civilisation: civ },
  }, wrap(async ({ civilisation }) => (await get(`worlds/${await resolveCiv(civilisation)}/open_questions.json`)).markdown));

  server.registerTool("get_making_of", {
    title: "How Four Suns is made",
    annotations: READ_ONLY,
    description: "The method: canon first, consistency kits and the identity test, no writing in pictures, evolution and exchange, review and regeneration, maps.",
    inputSchema: { page: z.string().optional().describe("Page id (canon-first, consistency, no-text, exchange, review, maps); omit for all") },
  }, wrap(async ({ page }) => {
    const m = await get("making-of.json");
    return page ? m.pages.find((p) => p.id === page) || `No page "${page}". Pages: ${m.pages.map((p) => p.id).join(", ")}` : m.pages;
  }));

  server.registerTool("get_use", {
    title: "Licence and use",
    annotations: READ_ONLY,
    description: "What you may make with Four Suns, how to credit it, canon levels, and what needs permission.",
    inputSchema: {},
  }, wrap(async () => (await get("index.json")).licence));

  server.registerTool("scene_brief", {
    title: "Brief for a new scene",
    annotations: READ_ONLY,
    description: "Compose a brief for writing or picturing a new scene in one civilisation, from its canon card: the words to paste, the constants that apply, the mix, and the never-list. Tool-neutral: use it to write a picture prompt, a story passage or a game description.",
    inputSchema: { civilisation: civ, subject: z.string().describe("What the scene shows, e.g. 'a night market by a canal' or 'two judges hearing a water case'"), distance: z.enum(["wide", "close"]).optional().describe("wide for cities and landscapes, close for people (default close)") },
  }, wrap(async ({ civilisation, subject, distance = "close" }) => {
    const c = await get(`worlds/${await resolveCiv(civilisation)}/canon.json`);
    return [
      `Scene in ${c.universe}, 2035: ${subject}.`, "",
      `In words (${distance}): ${c.in_words[distance]}`, "",
      "Keep these constants:", ...c.constants.map((k) => `- ${k.name}: ${k.text}`), "",
      `The mix: ${c.mix}`, "",
      "Never:", ...c.never.map((n) => `- ${n}`), "",
      "Handle with care:", ...c.respect.map((n) => `- ${n}`), "",
      "No writing, letters, numbers, logos or flags inside a picture. One civilisation only.",
    ].join("\n");
  }));

  return server;
}

return build();
}
