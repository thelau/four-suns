// Before/after re-run of the failing user-test tasks. node tasks.mjs <before|after>
// One browser, sequential. Base http://127.0.0.1:4630. Shots -> reviews/ux_shots/fixes/<phase>/
import { createRequire } from "module";
import fs from "fs";
const require = createRequire("/Users/laurentthevenet/Documents/four-suns/site/package.json");
const { chromium } = require("playwright");
const PHASE = process.argv[2] || "before";
const BASE = "http://127.0.0.1:4630";
const SHOTS = `/Users/laurentthevenet/Documents/four-suns/reviews/ux_shots/fixes/${PHASE}`;
const OUT = `/private/tmp/claude-501/-Users-laurentthevenet-Documents-four-suns/49af5947-fa22-417b-87b9-1e0da33c1732/scratchpad/uxfix/${PHASE}.json`;
const AXE = fs.readFileSync("/private/tmp/claude-501/-Users-laurentthevenet-Documents-four-suns/49af5947-fa22-417b-87b9-1e0da33c1732/scratchpad/uxqa/node_modules/axe-core/axe.min.js", "utf8");
fs.mkdirSync(SHOTS, { recursive: true });
const browser = await chromium.launch();
const log = {};
const W = [1440, 390];

async function ctxFor(w) {
  const phone = w < 600;
  return browser.newContext({ viewport: { width: w, height: phone ? 844 : 900 }, isMobile: phone, hasTouch: phone, deviceScaleFactor: 1 });
}
async function go(page, path) { await page.goto(BASE + path, { waitUntil: "load" }); await page.waitForTimeout(700); }
const shot = (page, name, opts = {}) => page.screenshot({ path: `${SHOTS}/${name}.png`, ...opts }).catch((e) => console.log("shot fail", name, String(e).slice(0, 120)));
async function el(page, sel, name) { const l = page.locator(sel).first(); if (await l.count()) { await l.scrollIntoViewIfNeeded().catch(() => {}); await l.screenshot({ path: `${SHOTS}/${name}.png` }).catch(() => {}); return true; } return false; }

for (const w of W) {
  const ctx = await ctxFor(w);
  const page = await ctx.newPage();
  const L = (log[w] = {});

  // T1 contradictory figures: world infobox, atlas comparison
  await go(page, "/mexica/");
  L.mexica_infobox = await page.locator(".infobox dl").first().innerText().catch(() => "");
  await el(page, ".infobox", `t1-mexica-infobox-${w}`);
  await go(page, "/haud/");
  L.haud_infobox = await page.locator(".infobox dl").first().innerText().catch(() => "");
  await go(page, "/atlas/");
  L.atlas_compare = (await page.locator(".atlas-compare").first().innerText().catch(() => "")).slice(0, 900);
  await el(page, ".atlas-compare .cmp-grid", `t1-atlas-compare-${w}`);

  // T2 search: chinampa, quipu, multi-word (full page, then header dropdown on desktop)
  for (const q of ["chinampa", "quipu", "night street tenochtitlan", "livery"]) {
    await go(page, `/search/?q=${encodeURIComponent(q)}`);
    await page.waitForTimeout(1200);
    L[`search_${q}`] = {
      count: await page.locator("#scount").innerText().catch(() => ""),
      top: await page.locator("#sres li .rt").evaluateAll((a) => a.slice(0, 5).map((x) => x.textContent)).catch(() => []),
    };
    if (q !== "quipu") await shot(page, `t2-search-${q.replace(/ /g, "_")}-${w}`);
  }
  if (w === 1440) {
    await go(page, "/");
    await page.locator("#q").click();
    await page.keyboard.type("night street", { delay: 20 });
    await page.waitForTimeout(1500);
    L.dropdown_night_street = await page.locator(".search-panel .rt").evaluateAll((a) => a.slice(0, 5).map((x) => x.textContent)).catch(() => []);
    await shot(page, `t2-dropdown-night_street-${w}`);
  }

  // T3 phone: contents on first screen, header overflow, fullscreen zoom
  await go(page, "/inca/");
  L.inca_first_screen_contents = await page.evaluate(() => {
    const vis = (e) => { if (!e) return null; const r = e.getBoundingClientRect(); return r.top < innerHeight && r.bottom > 0 && r.width > 0 ? Math.round(r.top) : `off (${Math.round(r.top)})`; };
    return { contentsHeading: vis(document.querySelector("#contents-h")), jump: vis(document.querySelector("[data-jump], .jump, .toc-jump, .railm.on-world summary")) };
  });
  await shot(page, `t3-inca-first-screen-${w}`);
  L.header_links = await page.evaluate(() => [...document.querySelectorAll("header.top a, header.top button, header.top summary")].filter((a) => a.offsetParent).map((a) => { const r = a.getBoundingClientRect(); return `${(a.textContent || a.getAttribute("aria-label") || "").trim().slice(0, 18)}@${Math.round(r.left)}-${Math.round(r.right)}${r.right > innerWidth ? " CUT" : ""}`; }));
  const jm = page.locator(".railm.on-world summary").first();
  if (await jm.count()) { await jm.click(); await page.waitForTimeout(500); await shot(page, `t3-inca-contents-menu-open-${w}`); }
  if (w < 600) {
    const more = page.locator(".more-m summary").first();
    if (await more.count() && await more.isVisible()) { await more.click(); await page.waitForTimeout(400); await shot(page, `t3-header-more-menu-${w}`); }
  }
  await go(page, "/inca/architecture/");
  await shot(page, `t3-inca-section-first-screen-${w}`);
  await go(page, "/haud/figures/haud-vehicles/");
  const panel = page.locator("[data-zoomcell='2']").first();
  if (await panel.count()) { await panel.scrollIntoViewIfNeeded(); w < 600 ? await panel.tap() : await panel.click(); await page.waitForTimeout(900); }
  const fs1 = page.locator("[data-fullscreen]").first();
  L.fullscreen_control = await fs1.count();
  const already = await page.evaluate(() => !!document.querySelector(".stage.is-fs"));
  L.fs_after_panel_tap = already;
  if (L.fullscreen_control && !already) { await fs1.click(); await page.waitForTimeout(900); }
  L.viewport_px = await page.evaluate(() => { const v = document.querySelector("[data-viewport]"); if (!v) return null; const r = v.getBoundingClientRect(); return `${Math.round(r.width)}x${Math.round(r.height)} fs=${!!document.fullscreenElement || document.documentElement.classList.contains("zoom-fs")}`; });
  await shot(page, `t3-haud-vehicles-zoom-${w}`);

  // T4 atlas card "Qosqo in 3D"
  await go(page, "/atlas/");
  const card = page.locator(".atlas-card.w-inca").first();
  L.atlas_card_text = await card.innerText().catch(() => "");
  // the visible "Qosqo in 3D" promise: its own link when there is one, else the card
  const c3d = card.locator(".ac-3d");
  if (await c3d.count()) await c3d.click(); else await card.click();
  await page.waitForTimeout(6500);
  L.atlas_card_lands = { url: page.url().replace(BASE, ""), cityPressed: await page.locator("[data-mode='city']").getAttribute("aria-pressed").catch(() => null) };
  await shot(page, `t4-atlas-qosqo-${w}`);

  // T6 attested vs invented: Haudenosaunee government, Mexica factbook table, Inca timeline
  await go(page, "/haud/");
  L.haud_real_note = await page.locator(".realnote").count();
  await go(page, "/haud/government/");
  await shot(page, `t6-haud-government-${w}`);
  await go(page, "/mexica/overview/");
  const tbl = page.locator(".lfb table").first();
  if (await tbl.count()) { await tbl.scrollIntoViewIfNeeded(); await page.evaluate(() => scrollBy(0, -120)); await shot(page, `t6-mexica-factbook-table-${w}`); }
  L.tag_badges_mexica_overview = await page.locator(".tag-b").count();
  await go(page, "/inca/history/");
  const tl = page.locator(".lfb li").first();
  if (await tl.count()) { await tl.scrollIntoViewIfNeeded(); await page.evaluate(() => scrollBy(0, -160)); await shot(page, `t6-inca-timeline-${w}`); }

  // T8 Maya rail livery
  await go(page, "/maya/transport/");
  L.maya_transport_has_livery = (await page.evaluate(() => document.body.innerText)).match(/turquoise[^.]{0,80}/i)?.[0] || null;
  const sp = page.locator(".specs").first();
  if (await sp.count()) await el(page, ".specs", `t8-maya-transport-specs-${w}`); else await shot(page, `t8-maya-transport-${w}`, { fullPage: false });

  // T7 accessibility probes (axe on 4 pages, selected rules) and labels
  const pages = ["/", "/mexica/transport/", "/mexica/figures/mexica-vehicles/", "/atlas/"];
  L.axe = {};
  for (const p of pages) {
    await go(page, p);
    await page.addScriptTag({ content: AXE });
    const r = await page.evaluate(async () => {
      // @ts-ignore
      const res = await axe.run(document, { runOnly: { type: "rule", values: ["aria-allowed-attr", "label-content-name-mismatch", "target-size", "landmark-unique", "skip-link", "image-alt", "link-name", "button-name"] } });
      return res.violations.map((v) => `${v.id}:${v.nodes.length}`);
    });
    L.axe[p] = r;
  }
  await go(page, "/mexica/transport/");
  L.skip_target = await page.evaluate(() => { const a = document.querySelector("a.skip"); const t = a && document.querySelector(a.getAttribute("href")); return a ? `${a.getAttribute("href")} -> ${t ? t.tagName + "." + t.className : "missing"}` : null; });
  await ctx.close();
}

// T5 API absolute URLs
{
  const ctx = await browser.newContext();
  const page = await ctx.newPage();
  const j = async (p) => JSON.parse(await (await page.request.get(BASE + p)).text());
  const ix = await j("/api/v1/index.json");
  const fig = await j("/api/v1/figures/maya-vehicles.json");
  const oa = await j("/openapi.json");
  const llms = await (await page.request.get(BASE + "/llms.txt")).text();
  log.api = { base_url: ix.base_url, endpoint_index: ix.endpoints.index, figure_img: fig.images.jpeg[0].url, figure_url: fig.url, servers: oa.servers, llms_first_link: (llms.match(/\]\(([^)]+)\)/) || [])[1] };
  await ctx.close();
}
await browser.close();
fs.writeFileSync(OUT, JSON.stringify(log, null, 1));
console.log(JSON.stringify(log, null, 1).slice(0, 6000));
