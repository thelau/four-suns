// Relief for the atlas, from the cartographer's local elevation cache (maps/cache/dem: terrarium PNG tiles that the
// static maps already use). No tile service is called: this only resamples files that are on disk.
//   node scripts/build-dem.mjs [--force]
// Writes public/dem/world/{z}/{x}/{y}.webp (z0-3, whole Earth, sea floor flattened to 0 m so only land is shaded),
// public/dem/<wid>/{z}/{x}/{y}.webp (z8 up to z13 around a capital where the cache has z14 detail and the land is not flat; lossless WebP) and
// public/dem/manifest.json (what exists, with bounds). Coarser data fills the edges of each city pyramid, so the
// terrain has no cliff where the detailed cache ends.
import { readFileSync, writeFileSync, mkdirSync, existsSync, readdirSync, statSync, rmSync } from "node:fs";
import { join, dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import sharp from "sharp";

const SITE = join(dirname(fileURLToPath(import.meta.url)), "..");
const CACHE = resolve(process.env.DEM_CACHE || join(SITE, "..", "maps", "cache", "dem"));
const CONTENT = resolve(process.env.CONTENT_DIR || join(SITE, "..", "content"));
const OUT = join(SITE, "public", "dem");
const T = 256;
const WORLD_MAX = 3, CITY_MIN = 8, CITY_MAX = 13, DETAIL = 14;

// ---------- inventory and stamp ----------
const have = new Set();
let sig = 0;
if (existsSync(CACHE)) for (const z of readdirSync(CACHE)) for (const x of readdirSync(join(CACHE, z))) {
  const dx = join(CACHE, z, x);
  if (!statSync(dx).isDirectory()) continue;
  for (const f of readdirSync(dx)) if (f.endsWith(".png")) { have.add(`${z}/${x}/${f.slice(0, -4)}`); sig += statSync(join(dx, f)).size; }
}
const caps = [];
const site = JSON.parse(readFileSync(join(CONTENT, "site.json"), "utf8"));
for (const wid of site.worlds) {
  const p = join(CONTENT, "geo", wid, "city_plan.json");
  if (!existsSync(p)) continue;
  const plan = JSON.parse(readFileSync(p, "utf8"));
  const c = plan.centre;
  // the built-up extent from the district rings
  let bx0 = Infinity, by0 = Infinity, bx1 = -Infinity, by1 = -Infinity;
  for (const d of plan.districts || []) for (const [lon, lat] of d.ring || []) { bx0 = Math.min(bx0, lon); bx1 = Math.max(bx1, lon); by0 = Math.min(by0, lat); by1 = Math.max(by1, lat); }
  if (c && Number.isFinite(c.lon) && Number.isFinite(c.lat)) caps.push({ wid, lon: c.lon, lat: c.lat, bbox: Number.isFinite(bx0) ? [bx0, by0, bx1, by1] : null });
}
const stamp = JSON.stringify({ v: 3, n: have.size, sig, caps });
const STAMP = join(OUT, "stamp.json");
if (!process.argv.includes("--force") && existsSync(STAMP) && readFileSync(STAMP, "utf8") === stamp) {
  console.log("dem: up to date");
  process.exit(0);
}
rmSync(OUT, { recursive: true, force: true });
mkdirSync(OUT, { recursive: true });
const manifest = { encoding: "terrarium", tileSize: T, world: null, cities: {} };
if (!have.size) {
  writeFileSync(join(OUT, "manifest.json"), JSON.stringify(manifest));
  console.log("dem: no elevation cache, relief skipped");
  process.exit(0);
}

// ---------- terrarium codec ----------
async function decode(z, x, y) {
  const { data } = await sharp(join(CACHE, String(z), String(x), `${y}.png`)).removeAlpha().raw().toBuffer({ resolveWithObject: true });
  const e = new Float32Array(T * T);
  for (let i = 0; i < T * T; i++) e[i] = data[3 * i] * 256 + data[3 * i + 1] + data[3 * i + 2] / 256 - 32768;
  return e;
}
async function encode(e, file, floor = -Infinity) {
  const buf = Buffer.alloc(T * T * 3);
  for (let i = 0; i < T * T; i++) {
    const v = Math.max(floor, e[i]) + 32768;
    const r = Math.floor(v / 256), g = Math.floor(v) % 256, b = Math.floor((v - Math.floor(v)) * 256);
    buf[3 * i] = r; buf[3 * i + 1] = g; buf[3 * i + 2] = b;
  }
  mkdirSync(dirname(file), { recursive: true });
  await sharp(buf, { raw: { width: T, height: T, channels: 3 } }).webp({ lossless: true, effort: 5 }).toFile(file);
}

// ---------- resampling pyramid ----------
const cached = (z, x, y) => have.has(`${z}/${x}/${y}`);
const realMemo = new Map();
/** true when the cache holds this tile or any descendant down to maxz */
function real(z, x, y, maxz) {
  const k = `${z}/${x}/${y}/${maxz}`;
  if (realMemo.has(k)) return realMemo.get(k);
  let r = cached(z, x, y);
  if (!r && z < maxz) for (let i = 0; i < 4 && !r; i++) r = real(z + 1, 2 * x + (i & 1), 2 * y + (i >> 1), maxz);
  realMemo.set(k, r);
  return r;
}
const coarseMemo = new Map();
/** elevation of tile z/x/y from cached data at this zoom or the nearest cached ancestor, upsampled (never children) */
async function coarse(z, x, y) {
  const k = `${z}/${x}/${y}`;
  if (coarseMemo.has(k)) return coarseMemo.get(k);
  const e = new Float32Array(T * T);
  if (cached(z, x, y)) e.set(await decode(z, x, y));
  else if (z > 0) {
    const p = await coarse(z - 1, x >> 1, y >> 1), ox = (x & 1) * 128, oy = (y & 1) * 128;
    for (let j = 0; j < T; j++) for (let i = 0; i < T; i++) {
      const px = Math.min(254.999, Math.max(0, ox + (i + 0.5) / 2 - 0.5)), py = Math.min(254.999, Math.max(0, oy + (j + 0.5) / 2 - 0.5));
      const x0 = Math.floor(px), y0 = Math.floor(py), fx = px - x0, fy = py - y0;
      const a = p[y0 * T + x0], b = p[y0 * T + x0 + 1], c = p[(y0 + 1) * T + x0], d = p[(y0 + 1) * T + x0 + 1];
      e[j * T + i] = (a * (1 - fx) + b * fx) * (1 - fy) + (c * (1 - fx) + d * fx) * fy;
    }
  }
  if (coarseMemo.size > 4000) coarseMemo.clear();
  coarseMemo.set(k, e);
  return e;
}
const memo = new Map();
/** elevation grid of tile z/x/y: cached data, else the coarse grid with any more detailed descendants pasted over it */
async function tile(z, x, y, maxz) {
  const k = `${z}/${x}/${y}/${maxz}`;
  if (memo.has(k)) return memo.get(k);
  let e;
  if (cached(z, x, y)) e = await decode(z, x, y);
  else {
    e = Float32Array.from(await coarse(z, x, y));
    if (z < maxz) for (let q = 0; q < 4; q++) {
      const cx = 2 * x + (q & 1), cy = 2 * y + (q >> 1);
      if (!real(z + 1, cx, cy, maxz)) continue;
      const c = await tile(z + 1, cx, cy, maxz), ox = (q & 1) * 128, oy = (q >> 1) * 128;
      for (let j = 0; j < 128; j++) for (let i = 0; i < 128; i++) {
        const s = 2 * j * T + 2 * i;
        e[(oy + j) * T + ox + i] = (c[s] + c[s + 1] + c[s + T] + c[s + T + 1]) / 4;
      }
    }
  }
  memo.set(k, e);
  return e;
}

const lon2x = (lon, z) => ((lon + 180) / 360) * 2 ** z;
const lat2y = (lat, z) => { const r = (lat * Math.PI) / 180; return ((1 - Math.log(Math.tan(r) + 1 / Math.cos(r)) / Math.PI) / 2) * 2 ** z; };
const x2lon = (x, z) => (x / 2 ** z) * 360 - 180;
const y2lat = (y, z) => (Math.atan(Math.sinh(Math.PI * (1 - (2 * y) / 2 ** z))) * 180) / Math.PI;

let nFiles = 0;
// ---------- world: z0..3 ----------
if ([...Array(64).keys()].every((i) => cached(3, i % 8, i >> 3))) {
  for (let z = 0; z <= WORLD_MAX; z++) for (let x = 0; x < 2 ** z; x++) for (let y = 0; y < 2 ** z; y++) {
    await encode(await tile(z, x, y, WORLD_MAX), join(OUT, "world", String(z), String(x), `${y}.webp`), 0);
    nFiles++;
  }
  manifest.world = { tiles: "/dem/world/{z}/{x}/{y}.webp", minzoom: 0, maxzoom: WORLD_MAX };
}

// ---------- capitals: where the cache has z14 detail over the built-up area, and the land is not flat ----------
const BUDGET = 160; // tiles at the top zoom of a capital
for (const c of caps) {
  if (!c.bbox) continue;
  // the districts' extent plus a margin (half its size, at least ~6 km), so a tilted camera never sees the terrain end
  const mx = Math.max((c.bbox[2] - c.bbox[0]) * 0.5, 0.06), my = Math.max((c.bbox[3] - c.bbox[1]) * 0.5, 0.06);
  const W = c.bbox[0] - mx, E = c.bbox[2] + mx, S = c.bbox[1] - my, N = c.bbox[3] + my;
  const x0 = Math.floor(lon2x(W, DETAIL)), x1 = Math.floor(lon2x(E, DETAIL)), y0 = Math.floor(lat2y(N, DETAIL)), y1 = Math.floor(lat2y(S, DETAIL));
  const detail = [];
  for (let x = x0; x <= x1; x++) for (let y = y0; y <= y1; y++) if (cached(DETAIL, x, y)) detail.push([x, y]);
  if (detail.length < 4) continue;
  // relief worth showing? (a flat plain gains nothing from terrain)
  let lo = Infinity, hi = -Infinity;
  for (const [x, y] of detail.filter((_, i) => i % Math.max(1, Math.floor(detail.length / 40)) === 0)) {
    const e = await decode(DETAIL, x, y);
    for (let i = 0; i < e.length; i += 97) { lo = Math.min(lo, e[i]); hi = Math.max(hi, e[i]); }
  }
  if (hi - lo < 150) { console.log(`dem: ${c.wid}: relief ${Math.round(hi - lo)} m, flat, no terrain`); continue; }
  let top = CITY_MAX;
  const count = (z) => { const s = 2 ** (DETAIL - z); return (Math.floor(x1 / s) - Math.floor(x0 / s) + 1) * (Math.floor(y1 / s) - Math.floor(y0 / s) + 1); };
  while (top > 11 && count(top) > BUDGET) top--;
  // inset a little, so the bounds never touch a neighbouring tile's edge (MapLibre would ask for that tile)
  const s0 = 2 ** (DETAIL - top), e = 2e-4;
  const tx0 = Math.floor(x0 / s0), tx1 = Math.floor(x1 / s0), ty0 = Math.floor(y0 / s0), ty1 = Math.floor(y1 / s0);
  const bounds = [x2lon(tx0, top) + e, y2lat(ty1 + 1, top) + e, x2lon(tx1 + 1, top) - e, y2lat(ty0, top) - e].map((v) => +v.toFixed(5));
  let k = 0;
  for (let z = CITY_MIN; z <= top; z++) {
    const s = 2 ** (DETAIL - z);
    for (let x = Math.floor(x0 / s); x <= Math.floor(x1 / s); x++) for (let y = Math.floor(y0 / s); y <= Math.floor(y1 / s); y++) {
      await encode(await tile(z, x, y, DETAIL), join(OUT, c.wid, String(z), String(x), `${y}.webp`));
      k++;
    }
  }
  memo.clear();
  nFiles += k;
  manifest.cities[c.wid] = { tiles: `/dem/${c.wid}/{z}/{x}/{y}.webp`, minzoom: CITY_MIN, maxzoom: top, bounds, relief_m: Math.round(hi - lo) };
  console.log(`dem: ${c.wid}: ${k} tiles z${CITY_MIN}-${top}, relief ${Math.round(hi - lo)} m, bounds ${bounds.join(", ")}`);
}
writeFileSync(join(OUT, "manifest.json"), JSON.stringify(manifest, null, 1));
writeFileSync(STAMP, stamp);
console.log(`dem: ${nFiles} tiles -> public/dem (world relief ${manifest.world ? "z0-" + WORLD_MAX : "none"}, capitals: ${Object.keys(manifest.cities).join(", ") || "none"})`);
