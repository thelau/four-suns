// Production QA: node site/scripts/qa-prod.mjs <base-url> <out-dir>  (CRAWL_ONLY=1 for the crawl alone; IMG_SAMPLE=n images to check).
// Needs an installed headless Chromium (see EXE below). Run after every deploy and look at the screenshots in <out-dir>.
// Prod QA: crawl the sitemap, check every page and image URL, then open representative pages in a real browser
// (desktop dark, desktop light, phone) and record console errors, failed requests, broken images, overflow, screenshots.
import { createRequire } from "node:module";
import { mkdirSync, writeFileSync } from "node:fs";
const require = createRequire(import.meta.url.replace("/scripts/qa-prod.mjs", "/package.json"));
const { chromium } = require("playwright");
const BASE = process.argv[2] || "https://four-suns.pages.dev";
const OUT = process.argv[3];
import { readdirSync, existsSync } from "node:fs";
import { homedir } from "node:os";
// an installed headless Chromium (set QA_CHROMIUM to choose one); otherwise Playwright's own
function findChromium() {
  if (process.env.QA_CHROMIUM) return process.env.QA_CHROMIUM;
  const root = `${homedir()}/Library/Caches/ms-playwright`, alt = `${homedir()}/.cache/ms-playwright`;
  for (const r of [root, alt]) { if (!existsSync(r)) continue;
    for (const d of readdirSync(r).filter((x) => x.startsWith("chromium_headless_shell-")).sort().reverse()) {
      for (const sub of readdirSync(`${r}/${d}`)) { const f = `${r}/${d}/${sub}/chrome-headless-shell`; if (existsSync(f)) return f; } } }
  return undefined;
}
const EXE = findChromium();
mkdirSync(OUT, { recursive: true });
const report = { base: BASE, crawl: {}, browser: [] };

async function pool(items, n, fn) {
  let i = 0; const res = [];
  await Promise.all(Array.from({ length: n }, async () => { while (i < items.length) { const k = i++; res[k] = await fn(items[k]); } }));
  return res;
}
const get = async (u, method = "GET") => { for (let k = 0; k < 3; k++) { try { return await fetch(u, { method, redirect: "follow" }); } catch (e) { if (k === 2) return { status: 0, err: String(e), headers: new Map() }; await new Promise((r) => setTimeout(r, 400 * (k + 1))); } } };

// 1. every page in the sitemap
const sm = await (await fetch(BASE + "/sitemap.xml")).text();
const urls = [...sm.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1]);
const bad = [], imgSet = new Set(), linkSet = new Set();
await pool(urls, 16, async (u) => {
  const r = await get(u);
  if (r.status !== 200) { bad.push([u, r.status]); return; }
  const html = await r.text();
  if (!/<title>[^<]{3,}/.test(html)) bad.push([u, "no title"]);
  if (/undefined|\[object Object\]|NaN</.test(html.replace(/<script[\s\S]*?<\/script>/g, ""))) bad.push([u, "undefined/NaN in text"]);
  for (const m of html.matchAll(/(?:src|srcset|href|content)="([^"]*\/img\/[^"]+)"/g)) for (const part of m[1].split(",")) { const x = part.trim().split(" ")[0]; if (x.includes("/img/")) imgSet.add(x.startsWith("http") ? x : BASE + x); }
  for (const m of html.matchAll(/<a [^>]*href="(\/[^"#?]*)"/g)) linkSet.add(m[1]);
});
report.crawl.pages = urls.length; report.crawl.badPages = bad;

// 2. internal links found in pages but not in the sitemap
const known = new Set(urls.map((u) => new URL(u).pathname));
const links = [...linkSet].filter((l) => !known.has(l) && !/\.(zip|json|txt|xml|svg|epub|pdf)$/.test(l));
const badLinks = [];
await pool(links, 16, async (l) => { const r = await get(BASE + l, "HEAD"); if (r.status !== 200) badLinks.push([l, r.status]); });
report.crawl.extraLinks = links.length; report.crawl.badLinks = badLinks;

// 3. images
const all = [...imgSet]; const step = Math.max(1, Math.floor(all.length / (Number(process.env.IMG_SAMPLE) || 1500))); const imgs = all.filter((_, i) => i % step === 0); const badImgs = [];
await pool(imgs, 32, async (u) => { const r = await get(u, "HEAD"); if (r.status !== 200) badImgs.push([u, r.status]); });
report.crawl.imagesTotal = all.length; report.crawl.imagesChecked = imgs.length; report.crawl.badImages = badImgs.slice(0, 40); report.crawl.badImageCount = badImgs.length;

if (process.env.CRAWL_ONLY) { console.log(JSON.stringify(report.crawl, null, 1).slice(0, 3000)); process.exit(0); }
// 4. real browser on representative pages
const poolPaths = [...urls.map((u) => new URL(u).pathname), ...linkSet]; const pick = (re) => poolPaths.find((p) => re.test(p));
const pages = ["/", "/about/", "/agents/", "/use/", "/making-of/", "/atlas/", "/glossary/", "/search/", "/mexica/", "/inca/", "/maya/", "/haud/", "/does-not-exist/"];
for (const w of ["mexica", "inca", "maya", "haud"]) {
  const s = pick(new RegExp(`^/${w}/(?!figures|visual|atlas|glossary|canon|documents)[a-z0-9-]+/$`)); const vis = `/${w}/visual/`; if (!pages.includes(vis)) pages.push(vis); const f = pick(new RegExp(`^/${w}/figures/[a-z0-9-]+/$`)); const pn = pick(new RegExp(`^/${w}/figures/[a-z0-9-]+/\\d+/$`));
  for (const x of [s, f, pn]) if (x && !pages.includes(x)) pages.push(x);
}
const browser = await chromium.launch(EXE ? { executablePath: EXE } : {});
const modes = [["desk-dark", { width: 1440, height: 900 }, "dark"], ["desk-light", { width: 1440, height: 900 }, "light"], ["phone", { width: 390, height: 844 }, "dark"]];
for (const [mname, vp, scheme] of modes) {
  const ctx = await browser.newContext({ viewport: vp, colorScheme: scheme, deviceScaleFactor: 1, isMobile: mname === "phone" });
  for (const p of pages) {
    const page = await ctx.newPage(); const errs = [], failed = [];
    page.on("console", (m) => { if (m.type() === "error") errs.push(m.text().slice(0, 160)); });
    page.on("pageerror", (e) => errs.push("pageerror: " + String(e).slice(0, 160)));
    page.on("requestfailed", (r) => failed.push(r.url().slice(0, 120) + " " + (r.failure()?.errorText || "")));
    page.on("response", (r) => { if (r.status() >= 400 && !/does-not-exist/.test(page.url())) failed.push(r.status() + " " + r.url().slice(0, 120)); });
    const t0 = Date.now();
    let status = 0;
    try { const r = await page.goto(BASE + p, { waitUntil: "load", timeout: 45000 }); status = r.status(); } catch (e) { errs.push("goto: " + String(e).slice(0, 100)); }
    const loadMs = Date.now() - t0;
    // scroll through to trigger lazy images
    try { await page.evaluate(async () => { const h = document.body.scrollHeight; for (let y = 0; y < Math.min(h, 12000); y += 700) { scrollTo(0, y); await new Promise((r) => setTimeout(r, 120)); } scrollTo(0, 0); }); await page.waitForTimeout(1200); } catch {}
    const m = await page.evaluate(() => {
      const imgs = [...document.images]; const broken = imgs.filter((i) => i.complete && i.naturalWidth === 0 && i.currentSrc).map((i) => i.currentSrc.slice(-70));
      const boot = !!document.querySelector("html.fs-boot"), nav = document.documentElement.classList.contains("fs-go");
      return { broken, imgCount: imgs.length, overflowX: document.documentElement.scrollWidth - innerWidth, boot, h1: document.querySelector("h1")?.textContent?.trim().slice(0, 70) || null, bodyH: document.body.scrollHeight };
    }).catch(() => ({}));
    const name = `${mname}${p.replace(/\//g, "_")}`.slice(0, 90);
    await page.screenshot({ path: `${OUT}/${name}.png` }).catch(() => {});
    report.browser.push({ mode: mname, path: p, status, loadMs, errs: errs.slice(0, 4), failed: failed.slice(0, 4), ...m });
    await page.close();
  }
  await ctx.close();
}
await browser.close();
writeFileSync(`${OUT}/report.json`, JSON.stringify(report, null, 1));
const issues = report.browser.filter((r) => r.errs?.length || r.failed?.length || r.broken?.length || r.overflowX > 1 || r.boot || (r.status !== 200 && !/does-not-exist/.test(r.path)));
console.log(JSON.stringify({ crawl: report.crawl, browserRuns: report.browser.length, issues }, null, 1).slice(0, 9000));
