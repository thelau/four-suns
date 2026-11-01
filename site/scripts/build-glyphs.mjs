// Map label glyphs for the atlas, made locally from the site's own fonts (no glyph server, no outside requests).
//   node scripts/build-glyphs.mjs [--force]
// Writes public/glyphs/<fontstack>/<start>-<end>.pbf: the MapLibre glyph protobuf (24 px signed distance fields,
// 3 px buffer, radius 8, cutoff 0.25, the same parameters as the usual glyph servers). Each glyph is drawn from the
// @fontsource WOFF files with opentype.js, rasterised by sharp, and turned into a distance field with the
// Felzenszwalb-Huttenlocher transform (the algorithm of @mapbox/tiny-sdf). Skips the work when the stamp matches.
import { readFileSync, writeFileSync, mkdirSync, existsSync, rmSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";
import { createRequire } from "node:module";
import opentype from "opentype.js";
import sharp from "sharp";

const SITE = join(dirname(fileURLToPath(import.meta.url)), "..");
const OUT = join(SITE, "public", "glyphs");
const require = createRequire(import.meta.url);
const pkgDir = (p) => dirname(require.resolve(`${p}/package.json`));
const VERSION = 2; // bump when the parameters below change

const SIZE = 24, BUFFER = 3, RADIUS = 8, CUTOFF = 0.25;
const TOP_ADJUST = 27; // baseline convention of server glyphs (MapLibre calibrates its local glyphs to 27.5)
const SUBSETS = ["latin", "latin-ext", "vietnamese"];
const STACKS = [
  { name: "AlegreyaSans-Regular", pkg: "@fontsource/alegreya-sans", file: (s) => `alegreya-sans-${s}-400-normal.woff` },
  { name: "AlegreyaSans-Medium", pkg: "@fontsource/alegreya-sans", file: (s) => `alegreya-sans-${s}-500-normal.woff` },
  { name: "AlegreyaSans-Bold", pkg: "@fontsource/alegreya-sans", file: (s) => `alegreya-sans-${s}-700-normal.woff` },
  { name: "Alegreya-Bold", pkg: "@fontsource/alegreya", file: (s) => `alegreya-${s}-700-normal.woff` },
  { name: "Alegreya-MediumItalic", pkg: "@fontsource/alegreya", file: (s) => `alegreya-${s}-500-italic.woff` },
];

const stamp = JSON.stringify({ VERSION, SIZE, BUFFER, RADIUS, CUTOFF, TOP_ADJUST, SUBSETS, stacks: STACKS.map((s) => s.name),
  fonts: STACKS.map((s) => JSON.parse(readFileSync(join(pkgDir(s.pkg), "package.json"), "utf8")).version) });
const STAMP = join(OUT, "stamp.json");
if (!process.argv.includes("--force") && existsSync(STAMP) && readFileSync(STAMP, "utf8") === stamp) {
  console.log("glyphs: up to date");
  process.exit(0);
}
rmSync(OUT, { recursive: true, force: true });

// ---------- protobuf writer (only what the glyph format needs) ----------
const varint = (n, out) => { n >>>= 0; while (n > 127) { out.push((n & 127) | 128); n >>>= 7; } out.push(n); };
const zigzag = (n) => ((n << 1) ^ (n >> 31)) >>> 0;
function field(tag, wire, out) { varint((tag << 3) | wire, out); }
function bytesField(tag, bytes, out) { field(tag, 2, out); varint(bytes.length, out); for (const b of bytes) out.push(b); }
const strBytes = (s) => [...Buffer.from(s, "utf8")];
function glyphMsg(g) {
  const o = [];
  field(1, 0, o); varint(g.id, o);
  if (g.bitmap && g.bitmap.length) bytesField(2, g.bitmap, o);
  field(3, 0, o); varint(g.width, o);
  field(4, 0, o); varint(g.height, o);
  field(5, 0, o); varint(zigzag(g.left), o);
  field(6, 0, o); varint(zigzag(g.top), o);
  field(7, 0, o); varint(g.advance, o);
  return o;
}
function pbf(name, range, glyphs) {
  const stack = [];
  bytesField(1, strBytes(name), stack);
  bytesField(2, strBytes(range), stack);
  for (const g of glyphs) bytesField(3, glyphMsg(g), stack);
  const o = [];
  bytesField(1, stack, o);
  return Buffer.from(o);
}

// ---------- signed distance field (port of @mapbox/tiny-sdf, BSD-2) ----------
const INF = 1e20;
function edt1d(grid, offset, stride, length, f, v, z) {
  v[0] = 0; z[0] = -INF; z[1] = INF; f[0] = grid[offset];
  for (let q = 1, k = 0, s = 0; q < length; q++) {
    f[q] = grid[offset + q * stride];
    const q2 = q * q;
    do { const r = v[k]; s = (f[q] - f[r] + q2 - r * r) / (q - r) / 2; } while (s <= z[k] && --k > -1);
    k++; v[k] = q; z[k] = s; z[k + 1] = INF;
  }
  for (let q = 0, k = 0; q < length; q++) {
    while (z[k + 1] < q) k++;
    const r = v[k], qr = q - r;
    grid[offset + q * stride] = f[r] + qr * qr;
  }
}
function edt(data, w, h) {
  const n = Math.max(w, h), f = new Float64Array(n), v = new Uint16Array(n), z = new Float64Array(n + 1);
  for (let x = 0; x < w; x++) edt1d(data, x, w, h, f, v, z);
  for (let y = 0; y < h; y++) edt1d(data, y * w, 1, w, f, v, z);
}
function sdf(alpha, w, h) {
  const outer = new Float64Array(w * h).fill(INF), inner = new Float64Array(w * h);
  for (let i = 0; i < w * h; i++) {
    const a = alpha[i] / 255;
    if (a === 0) continue;
    if (a === 1) { outer[i] = 0; inner[i] = INF; }
    else { const d = 0.5 - a; outer[i] = d > 0 ? d * d : 0; inner[i] = d < 0 ? d * d : 0; }
  }
  edt(outer, w, h); edt(inner, w, h);
  const out = new Uint8Array(w * h);
  for (let i = 0; i < w * h; i++) {
    const d = Math.sqrt(outer[i]) - Math.sqrt(inner[i]);
    out[i] = Math.max(0, Math.min(255, Math.round(255 - 255 * (d / RADIUS + CUTOFF))));
  }
  return out;
}

// ---------- glyphs ----------
async function drawGlyph(font, glyph, cp) {
  const scale = SIZE / font.unitsPerEm;
  const advance = Math.max(0, Math.round(glyph.advanceWidth * scale));
  const bb = glyph.getBoundingBox();
  const empty = !glyph.path || !glyph.path.commands || glyph.path.commands.length === 0 || bb.x2 <= bb.x1;
  if (empty) return { id: cp, bitmap: null, width: 0, height: 0, left: 0, top: -TOP_ADJUST, advance };
  const x0 = Math.floor(bb.x1 * scale), x1 = Math.ceil(bb.x2 * scale);
  const yTop = Math.ceil(bb.y2 * scale), yBot = Math.floor(bb.y1 * scale);
  const width = x1 - x0, height = yTop - yBot;
  const W = width + 2 * BUFFER, H = height + 2 * BUFFER;
  const d = glyph.getPath(BUFFER - x0, BUFFER + yTop, SIZE).toPathData(3);
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}"><path d="${d}" fill="#000"/></svg>`;
  const alpha = await sharp(Buffer.from(svg), { density: 72 }).ensureAlpha().extractChannel(3).raw().toBuffer();
  if (alpha.length !== W * H) throw new Error(`size mismatch for U+${cp.toString(16)}`);
  return { id: cp, bitmap: sdf(alpha, W, H), width, height, left: x0, top: yTop - TOP_ADJUST, advance };
}

let files = 0, bytes = 0;
for (const st of STACKS) {
  const fonts = SUBSETS.map((s) => join(pkgDir(st.pkg), "files", st.file(s))).filter(existsSync)
    .map((p) => { const b = readFileSync(p); return opentype.parse(b.buffer.slice(b.byteOffset, b.byteOffset + b.byteLength)); });
  // codepoint -> [font, glyph], first subset wins
  const map = new Map();
  for (const font of fonts) {
    const cmap = font.tables.cmap.glyphIndexMap;
    for (const k of Object.keys(cmap)) {
      const cp = Number(k), gi = cmap[k];
      if (gi && !map.has(cp) && cp < 65536) map.set(cp, [font, font.glyphs.get(gi)]);
    }
  }
  const blocks = new Map();
  for (const cp of [...map.keys()].sort((a, b) => a - b)) {
    const b = Math.floor(cp / 256);
    if (!blocks.has(b)) blocks.set(b, []);
    blocks.get(b).push(cp);
  }
  const dir = join(OUT, st.name);
  mkdirSync(dir, { recursive: true });
  for (const [b, cps] of blocks) {
    const glyphs = [];
    for (const cp of cps) { const [font, g] = map.get(cp); glyphs.push(await drawGlyph(font, g, cp)); }
    const range = `${b * 256}-${b * 256 + 255}`;
    const buf = pbf(st.name, range, glyphs);
    writeFileSync(join(dir, `${range}.pbf`), buf);
    files++; bytes += buf.length;
  }
  // empty ranges up to U+2FFF, so a label with a character the font lacks still renders (a missing range fails the tile)
  for (let b = 0; b < 48; b++) if (!blocks.has(b)) {
    const range = `${b * 256}-${b * 256 + 255}`;
    writeFileSync(join(dir, `${range}.pbf`), pbf(st.name, range, []));
    files++;
  }
  console.log(`glyphs: ${st.name}: ${map.size} glyphs in ${blocks.size} ranges`);
}
writeFileSync(STAMP, stamp);
console.log(`glyphs: ${files} files, ${(bytes / 1e6).toFixed(2)} MB -> public/glyphs`);
