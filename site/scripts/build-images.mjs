// Four Suns site: image derivatives from the 4K masters named in content/figures/<wid>/<fid>.json.
//
// For every figure: AVIF + WebP + JPEG at 640 / 1280 / 1920 / 2880 px wide, written to site/.cache.nosync/img/<fid>/<w>.<ext>
// (outside public/, so the masters and derivatives never pass through Vite). After `astro build`,
// scripts/link-images.mjs hard-links .cache.nosync/img into dist.nosync/img; in `astro dev` a small middleware serves it.
// Also writes src/generated/images.json: per figure, the derivative sizes and a dominant colour (the placeholder
// behind the image while it loads).
//
// Incremental: a figure is skipped when all 12 files exist and are newer than its master. Use --force to redo all,
// --quick to only write the manifest for files that exist (dev start-up), --only=<fid,fid> to limit.
import { readFileSync, readdirSync, existsSync, mkdirSync, statSync, writeFileSync, rmSync } from "node:fs";
import { join, resolve, dirname } from "node:path";
import { fileURLToPath } from "node:url";
import { cpus } from "node:os";
import sharp from "sharp";

const HERE = dirname(fileURLToPath(import.meta.url));
const SITE = resolve(HERE, "..");
const REPO = resolve(SITE, "..");
const CONTENT = join(REPO, "content");
const OUT = join(SITE, ".cache.nosync", "img");
const MANIFEST = join(SITE, "src", "generated", "images.json");
export const WIDTHS = [640, 1280, 1920, 2880];
// one picture on its own (a single photograph, a drawn plate, a map, or one panel of a grid) also gets its full size
const WIDTHS_ONE = [640, 960, 1280, 1920, 2880, 3840];
// the full-size single render behind a grid panel, where one exists (work/match_panel_masters.py); renders/full is
// local, so a missing file falls back to the panel cut out of the grid
const PM_FILE = join(CONTENT, "panel_masters.json");
const PANEL_MASTERS = existsSync(PM_FILE) ? JSON.parse(readFileSync(PM_FILE, "utf8")) : {};
// real gutters of grids whose row or column lines sit off the even split (work/grid_gutters.py, 15 Nov 2026):
// { fid: { xs: [x0, x1, ...], ys: [...], size: [W, H] } }, each column/row spanning xs[2c]..xs[2c+1]
const GG_FILE = join(REPO, "content/grid_geometry.json");
const GRID_GEOMETRY = existsSync(GG_FILE) ? JSON.parse(readFileSync(GG_FILE, "utf8")) : {};
const isGrid = (fig) => fig.form === "photo-grid" && (fig.cells || []).length > 1;
const ladder = (W, list) => { const l = list.filter((w) => w <= W); if (!l.length || W > l[l.length - 1] * 1.08) l.push(W); return l; };
const FORMATS = {
  avif: (s) => s.avif({ quality: 52, effort: 4, chromaSubsampling: "4:2:0" }),
  webp: (s) => s.webp({ quality: 78, effort: 4, smartSubsample: true }),
  jpg: (s) => s.jpeg({ quality: 80, mozjpeg: true, progressive: true }),
};

// the largest file of a picture shown on its own is what a reader zooms into: encoded with less compression
const FORMATS_TOP = {
  avif: (s) => s.avif({ quality: 64, effort: 4, chromaSubsampling: "4:4:4" }),
  webp: (s) => s.webp({ quality: 86, effort: 4, smartSubsample: true }),
  jpg: (s) => s.jpeg({ quality: 88, mozjpeg: true, progressive: true }),
};

const args = process.argv.slice(2);
const FORCE = args.includes("--force");
const QUICK = args.includes("--quick");
const ONLY = (args.find((a) => a.startsWith("--only=")) || "").slice(7).split(",").filter(Boolean);

sharp.concurrency(2);
sharp.cache(false);

function figures() {
  const out = [];
  for (const wid of readdirSync(join(CONTENT, "figures")).sort()) {
    const dir = join(CONTENT, "figures", wid);
    if (!statSync(dir).isDirectory()) continue;
    for (const f of readdirSync(dir).sort()) if (f.endsWith(".json")) out.push(JSON.parse(readFileSync(join(dir, f), "utf8")));
  }
  return out;
}

const hex = (r, g, b) => "#" + [r, g, b].map((v) => Math.round(v).toString(16).padStart(2, "0")).join("");

// Photographs are served from the uncaptioned master when it exists: on the web the panel names and captions are set
// in HTML under the image, so labels burned into the picture would only repeat them (the book keeps the captioned files).
const webSource = (fig) => {
  const un = fig.master.path.replace("_captioned", "");
  return (fig.form === "photo-grid" || fig.form === "photo") && un !== fig.master.path && existsSync(join(REPO, un)) ? un : fig.master.path;
};

async function one(fig, prev) {
  const src = join(REPO, webSource(fig));
  if (!existsSync(src)) throw new Error(`${fig.id}: master missing: ${fig.master.path}`);
  const dir = join(OUT, fig.id);
  mkdirSync(dir, { recursive: true });
  const mt = statSync(src).mtimeMs;
  const meta = await sharp(src).metadata();
  const W = meta.width, H = meta.height;
  const sizes = (isGrid(fig) ? WIDTHS.filter((w) => w <= W) : ladder(W, WIDTHS_ONE)).map((w) => ({ w, h: Math.round((H * w) / W) }));
  const files = sizes.flatMap(({ w }) => Object.keys(FORMATS).map((ext) => join(dir, `${w}.${ext}`)));
  const fresh = !FORCE && files.every((p) => existsSync(p) && statSync(p).mtimeMs >= mt);
  let made = 0;
  if (!fresh && !QUICK) {
    for (const { w } of sizes) {
      // one resize per width, then three encodes from the same buffer
      const base = await sharp(src).rotate().resize({ width: w, kernel: "lanczos3" }).toColourspace("srgb").toBuffer();
      const top = !isGrid(fig) && w === sizes[sizes.length - 1].w;
      await Promise.all(Object.entries(top ? FORMATS_TOP : FORMATS).map(([ext, enc]) => enc(sharp(base)).toFile(join(dir, `${w}.${ext}`))));
      made += 3;
    }
  }
  let color = prev?.color;
  if (!color || !fresh) {
    const { dominant } = await sharp(src).resize(64).stats();
    color = hex(dominant.r, dominant.g, dominant.b);
  }
  const bytes = {};
  for (const ext of Object.keys(FORMATS)) {
    bytes[ext] = Object.fromEntries(sizes.map(({ w }) => [w, existsSync(join(dir, `${w}.${ext}`)) ? statSync(join(dir, `${w}.${ext}`)).size : 0]));
  }
  const entry = { width: W, height: H, sizes, color, bytes };
  if (isGrid(fig)) {
    entry.panels = {};
    for (const c of fig.cells) {
      const r = await panel(fig, c.n, src, W, H, dir);
      entry.panels[c.n] = r.entry;
      made += r.made;
    }
  }
  return { entry, made };
}

// One panel of a grid as its own picture: p<n>-<w>.<ext> beside the grid's files. Source: the full-size single render
// when there is one, else the panel cut out of the grid (12 px of a 3840 master trimmed on each side: the gutters).
async function panel(fig, n, gridSrc, W, H, dir) {
  const pm = PANEL_MASTERS[fig.id]?.[n];
  const single = pm && existsSync(join(REPO, pm.path)) ? join(REPO, pm.path) : null;
  const src = single || gridSrc;
  let box = null, pw, ph;
  if (single) {
    const m = await sharp(single).metadata();
    pw = m.width; ph = m.height;
  } else {
    const i = n - 1, cw = W / fig.cols, ch = H / fig.rows, g = Math.round((12 * W) / 3840);
    box = { left: Math.round((i % fig.cols) * cw) + g, top: Math.round(Math.floor(i / fig.cols) * ch) + g, width: Math.round(cw) - 2 * g, height: Math.round(ch) - 2 * g };
    const gg = GRID_GEOMETRY[fig.id];
    if (gg && gg.size[0] === W && gg.size[1] === H) {
      // cut inside the real gutters: g at the outer frame, a few pixels off each inner gutter's edge
      const c = i % fig.cols, r = Math.floor(i / fig.cols), t = Math.round((4 * W) / 3840);
      const x0 = gg.xs[2 * c] + (c === 0 ? g : t), x1 = gg.xs[2 * c + 1] - (c === fig.cols - 1 ? g : t);
      const y0 = gg.ys[2 * r] + (r === 0 ? g : t), y1 = gg.ys[2 * r + 1] - (r === fig.rows - 1 ? g : t);
      box = { left: x0, top: y0, width: x1 - x0, height: y1 - y0 };
    }
    pw = box.width; ph = box.height;
  }
  const sizes = ladder(pw, WIDTHS_ONE).map((w) => ({ w, h: Math.round((ph * w) / pw) }));
  const tag = join(dir, `p${n}.src`), want = `${single ? `single:${src}:${pw}x${ph}` : `grid:${src}:${box.left},${box.top},${box.width},${box.height}`}`;
  const files = sizes.flatMap(({ w }) => Object.keys(FORMATS).map((ext) => join(dir, `p${n}-${w}.${ext}`)));
  const mt = statSync(src).mtimeMs;
  const fresh = !FORCE && existsSync(tag) && readFileSync(tag, "utf8") === want && files.every((p) => existsSync(p) && statSync(p).mtimeMs >= mt);
  let made = 0;
  if (!fresh && !QUICK) {
    for (const f of readdirSync(dir)) if (f.startsWith(`p${n}-`)) rmSync(join(dir, f));
    const cut = box ? await sharp(src).rotate().extract(box).toBuffer() : null;
    for (const { w } of sizes) {
      const base = await sharp(cut || src).rotate().resize({ width: w, kernel: "lanczos3" }).toColourspace("srgb").toBuffer();
      const top = w === sizes[sizes.length - 1].w;
      await Promise.all(Object.entries(top ? FORMATS_TOP : FORMATS).map(([ext, enc]) => enc(sharp(base)).toFile(join(dir, `p${n}-${w}.${ext}`))));
      made += 3;
    }
    writeFileSync(tag, want);
  }
  return { entry: { width: pw, height: ph, sizes, full: !!single }, made };
}

// The reference sheets shown on each civilisation's Essentials page (content/references/<wid>.json): the drawings and
// ornament sheets new pictures are made from. Files at .cache.nosync/img/ref-<wid>-<id>/<w>.<ext>; sizes in
// src/generated/references.json.
const REF_MANIFEST = join(SITE, "src", "generated", "references.json");
async function references() {
  const dir = join(CONTENT, "references"), out = {};
  if (!existsSync(dir)) return out;
  for (const f of readdirSync(dir).filter((f) => f.endsWith(".json")).sort()) {
    const { world, items } = JSON.parse(readFileSync(join(dir, f), "utf8"));
    out[world] = {};
    for (const it of items) {
      const src = join(REPO, it.path);
      if (!existsSync(src)) { console.warn(`  reference missing: ${it.path}`); continue; }
      const d = join(OUT, `ref-${world}-${it.id}`);
      mkdirSync(d, { recursive: true });
      const m = await sharp(src).metadata(), mt = statSync(src).mtimeMs;
      const sizes = ladder(m.width, [640, 1280, 1920]).map((w) => ({ w, h: Math.round((m.height * w) / m.width) }));
      const files = sizes.flatMap(({ w }) => Object.keys(FORMATS).map((ext) => join(d, `${w}.${ext}`)));
      if (FORCE || !files.every((p) => existsSync(p) && statSync(p).mtimeMs >= mt)) {
        if (QUICK) { out[world][it.id] = { width: m.width, height: m.height, sizes }; continue; }
        for (const { w } of sizes) {
          const base = await sharp(src).resize({ width: w, kernel: "lanczos3" }).flatten({ background: "#ffffff" }).toColourspace("srgb").toBuffer();
          await Promise.all(Object.entries(FORMATS).map(([ext, enc]) => enc(sharp(base)).toFile(join(d, `${w}.${ext}`))));
        }
      }
      out[world][it.id] = { width: m.width, height: m.height, sizes };
    }
  }
  return out;
}

async function main() {
  const t0 = Date.now();
  if (!ONLY.length) {
    mkdirSync(dirname(REF_MANIFEST), { recursive: true });
    writeFileSync(REF_MANIFEST, JSON.stringify(await references(), null, 1) + "\n");
  }
  let all = figures();
  if (ONLY.length) all = all.filter((f) => ONLY.includes(f.id));
  const prev = existsSync(MANIFEST) ? JSON.parse(readFileSync(MANIFEST, "utf8")) : {};
  const manifest = ONLY.length ? { ...prev } : {};
  let made = 0, done = 0;
  const queue = [...all];
  const workers = Math.max(2, Math.min(6, Math.floor(cpus().length / 2)));
  await Promise.all(
    Array.from({ length: workers }, async () => {
      while (queue.length) {
        const fig = queue.shift();
        const r = await one(fig, prev[fig.id]);
        manifest[fig.id] = r.entry;
        made += r.made;
        done++;
        if (r.made) process.stdout.write(`  [${done}/${all.length}] ${fig.id}\n`);
      }
    })
  );
  mkdirSync(dirname(MANIFEST), { recursive: true });
  const sorted = Object.fromEntries(Object.keys(manifest).sort().map((k) => [k, manifest[k]]));
  writeFileSync(MANIFEST, JSON.stringify(sorted, null, 1) + "\n");
  const missing = QUICK ? Object.values(sorted).filter((e) => Object.values(e.bytes.jpg).some((b) => !b)).length : 0;
  console.log(
    `images: ${all.length} figures, ${made} files written, ${((Date.now() - t0) / 1000).toFixed(1)} s` +
      (missing ? ` (${missing} figures have no derivatives yet: run npm run images)` : "")
  );
}

main().catch((e) => {
  console.error(e);
  process.exit(1);
});
