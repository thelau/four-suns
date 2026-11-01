// Search index (run after `astro build` and link-images): Pagefind over every built page, plus one record per
// glossary term (URL /<world>/glossary/#<term id>, or /glossary/#<term id> for general terms), so a term is found on its own and src/scripts/search.ts can rank it first.
// The glossary page itself indexes only its introduction (its term list is data-pagefind-ignore).
import { readFileSync } from "node:fs";
import { join, resolve, dirname } from "node:path";
import { fileURLToPath } from "node:url";
import * as pagefind from "pagefind";

const SITE = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const DIST = join(SITE, "dist.nosync");
const CONTENT = resolve(process.env.CONTENT_DIR || join(SITE, "..", "content"));
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);

const site = JSON.parse(readFileSync(join(CONTENT, "site.json"), "utf8"));
const W = Object.fromEntries(site.worlds.map((wid) => [wid, JSON.parse(readFileSync(join(CONTENT, "worlds", wid, "world.json"), "utf8"))]));
const names = Object.fromEntries(Object.entries(W).map(([k, w]) => [k, w.name]));
const unis = Object.fromEntries(Object.entries(W).map(([k, w]) => [k, w.universe]));
const terms = JSON.parse(readFileSync(join(CONTENT, "glossary.json"), "utf8"));

const { index, errors } = await pagefind.createIndex({});
if (!index) throw new Error(`pagefind: ${errors.join("; ")}`);
const dir = await index.addDirectory({ path: DIST });
if (dir.errors.length) throw new Error(`pagefind: ${dir.errors.join("; ")}`);

let n = 0;
for (const t of terms) {
  const wname = t.world ? names[t.world] : null;
  const html = `<!doctype html><html lang="en"><head><title>${esc(t.term)}</title></head><body>
<main data-pagefind-body${wname ? ` data-pagefind-filter="world:${esc(wname)}"` : ""}>
<span data-pagefind-filter="kind:term" hidden></span>
<span data-pagefind-meta="kicker:${esc(`${t.world ? unis[t.world] : "General"} · Glossary`)}" hidden></span>
<span data-pagefind-meta="kind:term" hidden></span>
${t.world ? `<span data-pagefind-meta="world_id:${esc(t.world)}" hidden></span>` : ""}
<h1 data-pagefind-meta="title" data-pagefind-weight="10">${esc(t.term)}</h1>
<p>${esc(t.definition)}</p>
</main></body></html>`;
  const r = await index.addHTMLFile({ url: `${t.world ? `/${t.world}/glossary/` : "/glossary/"}#${t.id}`, content: html });
  if (r.errors.length) throw new Error(`pagefind term ${t.id}: ${r.errors.join("; ")}`);
  n++;
}
const w = await index.writeFiles({ outputPath: join(DIST, "pagefind") });
if (w.errors.length) throw new Error(`pagefind: ${w.errors.join("; ")}`);
await pagefind.close();
console.log(`pagefind: ${dir.page_count} pages and ${n} glossary terms indexed -> ${w.outputPath}`);
