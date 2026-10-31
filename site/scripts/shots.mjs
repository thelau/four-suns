// QA screenshots of the built site: node scripts/shots.mjs [baseURL] [outDir]
// Needs `npm run preview` running (default http://localhost:4321). Pages x widths (1440, 390) x themes (light, dark).
import { chromium } from "playwright";
import { mkdirSync } from "node:fs";
import { join } from "node:path";

const BASE = process.argv[2] || "http://localhost:4321";
const OUT = process.argv[3] || "shots";
const MAXH = Number(process.env.MAXH || 4200);
const PAGES = (process.env.PAGES || "hub=/,world=/mexica/,section-transport=/mexica/transport/,section-dress=/inca/dress/,figure=/mexica/figures/mexica-vehicles/,glossary=/glossary/")
  .split(",").map((p) => p.split("="));
const WIDTHS = (process.env.WIDTHS || "1440,390").split(",").map(Number);
const THEMES = (process.env.THEMES || "light,dark").split(",");
mkdirSync(OUT, { recursive: true });

const browser = await chromium.launch();
for (const theme of THEMES) for (const width of WIDTHS) {
  const ctx = await browser.newContext({ viewport: { width, height: width < 600 ? 844 : 900 }, deviceScaleFactor: width < 600 ? 2 : 1, colorScheme: theme });
  const page = await ctx.newPage();
  const errors = [];
  page.on("pageerror", (e) => errors.push(String(e)));
  page.on("console", (m) => m.type() === "error" && errors.push(m.text()));
  for (const [name, path] of PAGES) {
    await page.goto(BASE + path, { waitUntil: "networkidle" });
    // scroll to load lazy images, then back to the top
    await page.evaluate(async (maxh) => {
      for (let y = 0; y < Math.min(document.body.scrollHeight, maxh); y += 600) { window.scrollTo({ top: y, behavior: "instant" }); await new Promise((r) => setTimeout(r, 60)); }
      window.scrollTo({ top: 0, behavior: "instant" });
    }, MAXH);
    await page.waitForLoadState("networkidle");
    await page.waitForTimeout(250);
    const h = await page.evaluate(() => document.documentElement.scrollHeight);
    const cls = await page.evaluate(() => new Promise((res) => {
      let v = 0; new PerformanceObserver((l) => { for (const e of l.getEntries()) if (!e.hadRecentInput) v += e.value; }).observe({ type: "layout-shift", buffered: true });
      setTimeout(() => res(v), 100);
    }));
    const overflow = await page.evaluate(() => document.documentElement.scrollWidth > window.innerWidth + 1);
    const file = join(OUT, `${name}_${width}_${theme}.png`);
    await page.screenshot({ path: file, fullPage: true, clip: { x: 0, y: 0, width, height: Math.min(h, MAXH) } });
    console.log(`${file}  height=${h}  CLS=${cls.toFixed(3)}${overflow ? "  HORIZONTAL OVERFLOW" : ""}`);
  }
  if (errors.length) console.log(`  console errors (${theme} ${width}):`, [...new Set(errors)].slice(0, 5));
  await ctx.close();
}
await browser.close();
