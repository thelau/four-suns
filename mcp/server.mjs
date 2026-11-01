#!/usr/bin/env node
// Four Suns MCP server: read-only access to the civilisation design for AI agents. Everything comes from the site's
// static API (/api/v1/...), so the server has no data of its own and is always as current as the site it points at.
//
//   node server.mjs                       stdio (any MCP client)
//   node server.mjs --http 8787           Streamable HTTP at http://localhost:8787/mcp
//   FOUR_SUNS_URL=https://<site> node server.mjs    the site to read (default http://localhost:4321)
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { StreamableHTTPServerTransport } from "@modelcontextprotocol/sdk/server/streamableHttp.js";
import { createServer } from "node:http";
import { z } from "zod";

const BASE = (process.env.FOUR_SUNS_URL || "http://localhost:4321").replace(/\/$/, "");
const API = `${BASE}/api/v1`;
const cache = new Map();
async function get(path, kind = "json") {
  const url = path.startsWith("http") ? path : path.startsWith("/") ? BASE + path : `${API}/${path}`;
  if (cache.has(url)) return cache.get(url);
  const r = await fetch(url);
  if (!r.ok) throw new Error(`${r.status} for ${url}`);
  const v = kind === "json" ? await r.json() : await r.text();
  cache.set(url, v);
  return v;
}
const text = (v) => ({ content: [{ type: "text", text: typeof v === "string" ? v : JSON.stringify(v, null, 1) }] });
const fail = (e) => ({ content: [{ type: "text", text: `Error: ${e.message}` }], isError: true });
const wrap = (fn) => async (args) => { try { return text(await fn(args)); } catch (e) { return fail(e); } };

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
    { name: "four-suns", version: "0.1.0" },
    { instructions: "Four Suns is a civilisation design: parallel universes in which one Indigenous civilisation was never conquered, each seen in 2035. Call get_canon for a civilisation before making anything set in it. One civilisation at a time: never mix them. No writing inside pictures. Licence: CC BY-NC-SA 4.0 for the civilisations; commercial use needs permission (see get_use)." },
  );
  const civ = z.string().describe("Civilisation: id (mexica, inca, maya, haud), name, universe or popular name (e.g. Aztecs, Iroquois)");

  server.registerTool("list_civilisations", {
    title: "List civilisations",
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
    description: "Call this first before making anything set in a civilisation: what never changes, the words to paste when describing a scene, the world at four scales, key looks, the mix of local and borrowed culture, the never-list and what is handled with care.",
    inputSchema: { civilisation: civ },
  }, wrap(async ({ civilisation }) => get(`worlds/${await resolveCiv(civilisation)}/canon.json`)));

  server.registerTool("get_overview", {
    title: "Get a civilisation's overview",
    description: "Key facts, lead, turning point and the list of topics (chapters and sections) of one civilisation.",
    inputSchema: { civilisation: civ },
  }, wrap(async ({ civilisation }) => {
    const w = await get(`worlds/${await resolveCiv(civilisation)}.json`);
    return { id: w.id, name: w.name, universe: w.universe, known_as: w.known_as, turning_point: w.turning_point, lead: w.lead, core: w.core, tension: w.tension, infobox: w.infobox, canon_notes: w.canon_notes, chapters: w.chapters.map((c) => ({ title: c.title, topics: c.sections.map((s) => ({ id: s.id, title: s.title, lead: s.lead })) })) };
  }));

  server.registerTool("get_topic", {
    title: "Get one topic",
    description: "One topic of a civilisation (e.g. transport, food, justice, arts, notables): lead, key facts, plates with their panel captions, and attached long texts.",
    inputSchema: { civilisation: civ, topic: z.string().describe("Topic id, e.g. transport"), include_long_texts: z.boolean().optional().describe("Include the long texts in full (default false: titles and leads only)") },
  }, wrap(async ({ civilisation, topic, include_long_texts }) => {
    const s = await get(`worlds/${await resolveCiv(civilisation)}/sections/${topic}.json`);
    return { ...s, longform: s.longform.map((l) => (include_long_texts ? l : { id: l.id, title: l.title, lead: l.lead, url: l.url })) };
  }));

  server.registerTool("search", {
    title: "Search",
    description: "Find topics and plates whose text matches every word of the query, in one civilisation or all of them.",
    inputSchema: { query: z.string(), civilisation: civ.optional(), limit: z.number().int().min(1).max(50).optional() },
  }, wrap(async ({ query, civilisation, limit = 12 }) => {
    const words = query.toLowerCase().split(/\s+/).filter((w) => w.length > 1);
    const ids = civilisation ? [await resolveCiv(civilisation)] : (await civs()).map((w) => w.id);
    const hits = [];
    for (const wid of ids) {
      const w = await get(`worlds/${wid}.json`);
      for (const c of w.chapters) for (const s of c.sections) {
        const sec = await get(`worlds/${wid}/sections/${s.id}.json`);
        const hay = [sec.title, sec.lead.text, ...sec.specs.map((x) => `${x.label} ${x.value}`), ...sec.groups.flatMap((g) => g.figures.map((f) => `${f.title} ${f.caption}`))].join(" ").toLowerCase();
        const n = words.filter((x) => hay.includes(x)).length;
        if (n === words.length) hits.push({ civilisation: wid, topic: sec.id, title: sec.title, lead: sec.lead.text.slice(0, 240), url: sec.url, score: words.reduce((k, x) => k + hay.split(x).length - 1, 0) });
      }
    }
    return hits.sort((a, b) => b.score - a.score).slice(0, limit);
  }));

  server.registerTool("get_plate", {
    title: "Get a plate",
    description: "One plate (image): title, caption, panels with captions and positions, regeneration status, and image URLs by size.",
    inputSchema: { id: z.string().describe("Plate (figure) id, from get_topic or search") },
  }, wrap(async ({ id }) => get(`figures/${id}.json`)));

  server.registerTool("get_documents", {
    title: "Get documents from inside a civilisation",
    description: "Texts written by the civilisation's own people in 2035 (notices, school readers, news, records). Useful as voice references.",
    inputSchema: { civilisation: civ },
  }, wrap(async ({ civilisation }) => get(`worlds/${await resolveCiv(civilisation)}/documents.json`)));

  server.registerTool("get_glossary", {
    title: "Get glossary",
    description: "Glossary terms of one civilisation (and the general terms), with definitions.",
    inputSchema: { civilisation: civ.optional() },
  }, wrap(async ({ civilisation }) => {
    const g = await get("glossary.json");
    const wid = civilisation ? await resolveCiv(civilisation) : null;
    return g.terms.filter((t) => !wid || t.world === wid || !t.world).map(({ id, term, world, definition }) => ({ id, term, world, definition }));
  }));

  server.registerTool("get_open_questions", {
    title: "Get open questions",
    description: "Questions only members of the culture, speakers of its languages or specialists can answer, with the working answer used for now. Check these before treating a working answer as settled.",
    inputSchema: { civilisation: civ },
  }, wrap(async ({ civilisation }) => (await get(`worlds/${await resolveCiv(civilisation)}/open_questions.json`)).markdown));

  server.registerTool("get_making_of", {
    title: "How Four Suns is made",
    description: "The method: canon first, consistency kits and the identity test, no writing in pictures, evolution and exchange, review and regeneration, maps.",
    inputSchema: { page: z.string().optional().describe("Page id (canon-first, consistency, no-text, exchange, review, maps); omit for all") },
  }, wrap(async ({ page }) => {
    const m = await get("making-of.json");
    return page ? m.pages.find((p) => p.id === page) || `No page "${page}". Pages: ${m.pages.map((p) => p.id).join(", ")}` : m.pages;
  }));

  server.registerTool("get_use", {
    title: "Licence and use",
    description: "What you may make with Four Suns, how to credit it, canon levels, and what needs permission.",
    inputSchema: {},
  }, wrap(async () => (await get("index.json")).licence));

  server.registerTool("scene_brief", {
    title: "Brief for a new scene",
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

const httpAt = process.argv.indexOf("--http");
if (httpAt > -1) {
  const port = Number(process.argv[httpAt + 1] || 8787);
  createServer(async (req, res) => {
    res.setHeader("Access-Control-Allow-Origin", "*");
    res.setHeader("Access-Control-Allow-Headers", "*");
    res.setHeader("Access-Control-Expose-Headers", "Mcp-Session-Id");
    if (req.method === "OPTIONS") { res.writeHead(204).end(); return; }
    if (!req.url?.startsWith("/mcp")) { res.writeHead(404).end("Four Suns MCP: POST /mcp"); return; }
    let body = "";
    for await (const c of req) body += c;
    const server = build();
    const transport = new StreamableHTTPServerTransport({ sessionIdGenerator: undefined }); // stateless: one request, one server
    res.on("close", () => { transport.close(); server.close(); });
    await server.connect(transport);
    await transport.handleRequest(req, res, body ? JSON.parse(body) : undefined);
  }).listen(port, () => console.error(`Four Suns MCP on http://localhost:${port}/mcp (reading ${BASE})`));
} else {
  await build().connect(new StdioServerTransport());
}
