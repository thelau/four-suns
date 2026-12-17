// Prepare the Cloudflare Pages upload (limit: 20,000 files per deployment). Hard-links dist.nosync into dist-pages.nosync,
// leaving out the JPEG derivatives of /img (browsers take the AVIF or WebP <source>), except the images named in og:image
// (social previews need a JPEG). Run after `npm run build`; then `npx wrangler pages deploy dist-pages.nosync`.
import { readdirSync, mkdirSync, linkSync, copyFileSync, readFileSync, rmSync, statSync } from "node:fs";
import { join, resolve, dirname, relative } from "node:path";
import { fileURLToPath } from "node:url";

const SITE = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const SRC = join(SITE, "dist.nosync"), DST = join(SITE, "dist-pages.nosync");
const walk = (d) => readdirSync(d, { withFileTypes: true }).flatMap((e) => (e.isDirectory() ? walk(join(d, e.name)) : [join(d, e.name)]));
const files = walk(SRC);
const keep = new Set();
for (const f of files) {
  if (!f.endsWith(".html")) continue;
  for (const m of readFileSync(f, "utf8").matchAll(/<meta property="og:image" content="[^"]*?(\/img\/[^"]+\.jpg)"/g)) keep.add(m[1]);
}
rmSync(DST, { recursive: true, force: true });
let n = 0, skipped = 0, bytes = 0;
for (const f of files) {
  const rel = "/" + relative(SRC, f).split("\\").join("/");
  if (rel.startsWith("/img/") && rel.endsWith(".jpg") && !keep.has(rel)) { skipped++; continue; }
  const to = join(DST, rel);
  mkdirSync(dirname(to), { recursive: true });
  try { linkSync(f, to); } catch { copyFileSync(f, to); }
  bytes += statSync(f).size; n++;
}
console.log(`prepare-pages: ${n} files (${(bytes / 1e6).toFixed(0)} MB) in dist-pages.nosync, ${skipped} JPEGs left out, ${keep.size} kept for og:image. Limit: 20,000 files.`);
if (n > 20000) { console.error("Over the 20,000-file limit."); process.exit(1); }
