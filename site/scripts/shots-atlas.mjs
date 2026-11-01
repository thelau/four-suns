// QA screenshots of the atlas: node scripts/shots-atlas.mjs [baseURL] [outDir]
// Needs `npm run preview` running. For each world (WORLDS env, default all four) x width (1440, 390) x theme
// (light, dark): the world view, and the capital in 3D. Waits for the map to be idle; reports console errors.
import { chromium } from "playwright";
import { mkdirSync } from "node:fs";
import { join } from "node:path";

const BASE = process.argv[2] || "http://localhost:4321";
const OUT = process.argv[3] || "shots/atlas";
const WORLDS = (process.env.WORLDS || "mexica,inca,maya,haud").split(",");
const WIDTHS = (process.env.WIDTHS || "1440,390").split(",").map(Number);
const THEMES = (process.env.THEMES || "light,dark").split(",");
const VIEWS = (process.env.VIEWS || "world,city").split(",");
mkdirSync(OUT, { recursive: true });

const idle = (page, ms = 90000) => page.evaluate((ms) => new Promise((res) => {
  const m = window.__atlas;
  if (!m) return res("nomap");
  const t = setTimeout(() => res("timeout"), ms);
  const done = () => { clearTimeout(t); setTimeout(() => res("idle"), 400); };
  if (!m.isMoving() && m.loaded() && m.areTilesLoaded()) m.once("idle", done), m.triggerRepaint();
  else m.once("idle", done);
}), ms);

const browser = await chromium.launch({ args: ["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"] });
for (const theme of THEMES) for (const width of WIDTHS) {
  const ctx = await browser.newContext({ viewport: { width, height: width < 600 ? 844 : 900 }, deviceScaleFactor: width < 600 ? 2 : 1, colorScheme: theme, reducedMotion: "reduce" });
  const page = await ctx.newPage();
  page.setDefaultTimeout(900000);
  const errors = [];
  page.on("pageerror", (e) => errors.push(String(e)));
  page.on("console", (m) => m.type() === "error" && errors.push(m.text()));
  for (const wid of WORLDS) {
    await page.goto(`${BASE}/atlas/${wid}/`, { waitUntil: "load", timeout: 180000 });
    const ready = await page.waitForFunction(() => { const s = document.getElementById("atlas-map")?.dataset.ready; return s && s !== "pending" ? s : null; }, null, { timeout: 180000 }).then((h) => h.jsonValue()).catch(() => "timeout");
    const top = await page.evaluate(() => document.querySelector(".atlas").getBoundingClientRect().top + scrollY);
    await page.evaluate((y) => scrollTo(0, y - (document.querySelector(".top")?.offsetHeight || 0)), top);
    for (const view of VIEWS) {
      if (ready !== "ok" && view === "city") continue;
      if (view === "city") {
        await page.click('[data-mode="city"]');
        await page.waitForTimeout(300);
      }
      const st = ready === "ok" ? await idle(page) : ready;
      const overflow = await page.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1);
      const file = join(OUT, `${wid}_${view}_${width}_${theme}.png`);
      await page.screenshot({ path: file });
      console.log(`${file}  map=${ready}/${st}${overflow ? "  HORIZONTAL OVERFLOW" : ""}`);
    }
  }
  if (errors.length) console.log(`  console errors (${theme} ${width}):`, [...new Set(errors)].slice(0, 8));
  await ctx.close();
}
await browser.close();
