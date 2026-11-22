// Post-build checks over dist/ (run after `npm run build`):
//  1. links: every internal href / src / srcset in every HTML page, and every site URL inside the API JSON, resolves to
//     a file in dist/ (and #fragments to an id on the target page);
//  2. API: every file under dist/api/v1 matches a path in dist/openapi.json and validates against its response schema;
//  3. pages: one <h1>, a <title>, a meta description and og:title on every page; alt text on every content image.
// Exit code 1 on any failure.
import { readFileSync, readdirSync, statSync, existsSync } from "node:fs";
import { join, resolve, dirname, relative, sep } from "node:path";
import { fileURLToPath } from "node:url";
import Ajv2020 from "ajv/dist/2020.js";
import { spawnSync } from "node:child_process";

const SITE = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const DIST = join(SITE, "dist.nosync");
// URLs in the API and text exports are root-relative unless SITE_URL was set at build time (src/lib/urls.ts)
const SITE_URL = (process.env.SITE_URL || "").replace(/\/$/, "");
const ORIGIN = SITE_URL || "http://site.invalid";
if (!existsSync(DIST)) { console.error("dist.nosync/ is missing: run npm run build"); process.exit(1); }
// the build must ship its search index and its images (an iCloud rename once broke both while check still passed)
for (const [p, what] of [[join(DIST, "pagefind", "pagefind.js"), "search index (pagefind)"], [join(DIST, "img"), "image folder"]]) {
  if (!existsSync(p)) { console.error(`check: ${what} missing at ${p}`); process.exit(1); }
}

const walk = (d) => readdirSync(d).flatMap((f) => { const p = join(d, f); return statSync(p).isDirectory() ? (f === "img" && d === DIST ? [] : walk(p)) : [p]; });
const files = walk(DIST);
const urlOf = (file) => "/" + relative(DIST, file).split(sep).join("/");
const html = files.filter((f) => f.endsWith(".html"));
const problems = [];
const fail = (where, msg) => problems.push(`${where}: ${msg}`);

// ---------- 1. links ----------
const idsCache = new Map();
const idsOf = (file) => {
  if (!idsCache.has(file)) idsCache.set(file, new Set([...readFileSync(file, "utf8").matchAll(/\sid="([^"]+)"/g)].map((m) => m[1])));
  return idsCache.get(file);
};
function target(path) {
  path = decodeURIComponent(path);
  const p = join(DIST, path);
  if (path.endsWith("/")) return existsSync(join(p, "index.html")) ? join(p, "index.html") : null;
  if (existsSync(p) && statSync(p).isFile()) return p;
  return null;
}
let nLinks = 0;
const seen = new Set();
function checkUrl(from, raw, fromFile) {
  if (!raw || /^(mailto:|tel:|data:|javascript:)/.test(raw)) return;
  let u;
  try { u = new URL(raw, ORIGIN + urlOf(fromFile).replace(/index\.html$/, "")); } catch { return fail(from, `bad URL ${raw}`); }
  if (u.origin !== ORIGIN) return; // external
  if (u.pathname.startsWith("/search/") && u.search) u.search = "";
  const key = u.pathname + u.hash;
  nLinks++;
  if (seen.has(key + "|" + (u.hash ? fromFile : ""))) return;
  seen.add(key + "|" + (u.hash ? fromFile : ""));
  const t = target(u.pathname);
  if (!t) return fail(from, `broken link ${raw}`);
  // "#k=v" fragments are page state (the atlas's view, layers, mode), not anchors
  if (u.hash && !u.hash.includes("=") && t.endsWith(".html") && !idsOf(t).has(decodeURIComponent(u.hash.slice(1)))) fail(from, `missing anchor ${raw}`);
}
for (const f of html) {
  const s = readFileSync(f, "utf8");
  const from = urlOf(f);
  for (const m of s.matchAll(/\s(?:href|src)="([^"]*)"/g)) checkUrl(from, m[1].replace(/&amp;/g, "&"), f);
  for (const m of s.matchAll(/\ssrcset="([^"]*)"/g)) for (const part of m[1].split(",")) checkUrl(from, part.trim().split(/\s+/)[0], f);
  // pages
  const h1 = (s.match(/<h1[\s>]/g) || []).length;
  if (!from.startsWith("/pagefind/")) {
    if (h1 !== 1) fail(from, `${h1} <h1> elements`);
    if (!/<title>[^<]+<\/title>/.test(s)) fail(from, "no <title>");
    if (!/<meta name="description" content="[^"]+"/.test(s)) fail(from, "no meta description");
    if (!/<meta property="og:title" content="[^"]+"/.test(s)) fail(from, "no og:title");
    for (const m of s.matchAll(/<img\s[^>]*>/g)) if (!/\salt(=|[\s>\/])/.test(m[0])) fail(from, `img without alt: ${m[0].slice(0, 80)}`);
  }
}
for (const f of files.filter((f) => /\.(json|geojson|txt|xml)$/.test(f) && !f.includes(`${sep}pagefind${sep}`))) {
  const s = readFileSync(f, "utf8");
  // no build may carry a development origin (it broke every bot link when the site was served on another port)
  if (!SITE_URL && /https?:\/\/(localhost|127\.0\.0\.1)(:\d+)?\//.test(s)) fail(urlOf(f), "absolute localhost URL (SITE_URL is unset: URLs must be root-relative)");
  const esc = (SITE_URL || "\u0000").replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
  const found = [
    ...[...s.matchAll(new RegExp(`${esc}[^\\s"'<>)\\]]*`, "g"))].map((m) => m[0]),
    // root-relative URLs: JSON string values, Markdown links, sitemap <loc>, bare lines in llms-full.txt
    ...[...s.matchAll(/"(\/(?:api|img|[a-z]+\/)[^"\s]*)"/g)].map((m) => m[1]),
    ...[...s.matchAll(/\]\((\/[^)\s]*)\)/g)].map((m) => m[1]),
    ...[...s.matchAll(/<loc>(\/[^<]*)<\/loc>/g)].map((m) => m[1]),
    ...(f.endsWith(".txt") ? [...s.matchAll(/^(\/[a-z0-9][^\s]*)$/gm)].map((m) => m[1]) : []),
  ];
  for (const r of found) {
    const raw = r.replace(/[.,;:]+$/, "");
    if (raw.includes("{")) continue; // URI templates in the index
    if (raw.startsWith("/glyphs/") || raw.startsWith("/dem/")) continue; // tile templates
    checkUrl(urlOf(f), raw, f);
  }
}

// ---------- 2. API against OpenAPI ----------
const spec = JSON.parse(readFileSync(join(DIST, "openapi.json"), "utf8"));
const ajv = new Ajv2020({ strict: false, allErrors: true });
ajv.addFormat("uri", /^https?:\/\/[^\s]+$/);
ajv.addFormat("uri-reference", /^(https?:\/\/|\/)[^\s]*$/);
ajv.addSchema({ $id: "fs-openapi", components: spec.components });
const routes = Object.entries(spec.paths).map(([p, def]) => {
  const re = new RegExp("^" + p.replace(/[.]/g, "\\.").replace(/\{[^}]+\}/g, "([a-z0-9_-]+)") + "$");
  const ref = Object.values(def.get.responses["200"].content)[0].schema.$ref;
  return { p, re, validate: ajv.getSchema("fs-openapi" + ref) };
});
let nApi = 0;
const perRoute = {};
for (const f of files.filter((f) => f.startsWith(join(DIST, "api")) && /\.(geo)?json$/.test(f))) {
  const u = urlOf(f);
  const r = routes.find((x) => x.re.test(u));
  if (!r) { fail(u, "API file not described in openapi.json"); continue; }
  if (!r.validate) { fail(u, `schema not found for ${r.p}`); continue; }
  let data;
  try { data = JSON.parse(readFileSync(f, "utf8")); } catch (e) { fail(u, `invalid JSON: ${e.message}`); continue; }
  if (!r.validate(data)) fail(u, "schema: " + ajv.errorsText(r.validate.errors, { separator: "; " }).slice(0, 400));
  nApi++;
  perRoute[r.p] = (perRoute[r.p] || 0) + 1;
}
for (const r of routes) if (!perRoute[r.p]) fail(r.p, "no generated file for this path");

// ---------- docs never adrift: README.md and CLAUDE.md must match the repo ----------
{
  const r = spawnSync("python3", [resolve(dirname(fileURLToPath(import.meta.url)), "../../scripts/check_docs.py")], { encoding: "utf8" });
  if (r.status !== 0) for (const l of (r.stdout || r.stderr || "docs check failed").trim().split("\n")) problems.push("docs: " + l.trim());
}

// ---------- report ----------
console.log(`links: ${nLinks} internal references checked in ${html.length} pages and the text/JSON exports`);
console.log(`api: ${nApi} files validated against openapi.json (${Object.entries(perRoute).map(([p, n]) => `${p.replace("/api/v1", "")} ${n}`).join(", ")})`);
if (problems.length) {
  console.log(`\n${problems.length} problem(s):`);
  for (const p of problems.slice(0, 80)) console.log("  " + p);
  process.exit(1);
}
console.log("check: PASS");
