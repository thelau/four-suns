// Prepare the Cloudflare Pages uploads. One Pages project holds at most 20,000 files, so there are two:
//   dist-pages.nosync  everything except /img            -> project "four-suns"
//   dist-img.nosync    /img only                         -> project "four-suns-img"   (build with PUBLIC_IMG_BASE=https://four-suns-img.pages.dev)
// The JPEG derivatives are left out (browsers take the AVIF or WebP <source>), except the images named in og:image
// (social previews need a JPEG). Hard links, so nothing is copied. Run after `npm run build`.
import { readdirSync, mkdirSync, linkSync, copyFileSync, readFileSync, writeFileSync, rmSync, statSync } from "node:fs";
import { join, resolve, dirname, relative } from "node:path";
import { fileURLToPath } from "node:url";

const SITE = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const SRC = join(SITE, "dist.nosync"), MAIN = join(SITE, "dist-pages.nosync"), IMG = join(SITE, "dist-img.nosync");
const walk = (d) => readdirSync(d, { withFileTypes: true }).flatMap((e) => (e.isDirectory() ? walk(join(d, e.name)) : [join(d, e.name)]));
const files = walk(SRC);
const keep = new Set();
for (const f of files) {
  if (!f.endsWith(".html")) continue;
  for (const m of readFileSync(f, "utf8").matchAll(/<meta property="og:image" content="[^"]*?(\/img\/[^"]+\.jpg)"/g)) keep.add(m[1]);
}
rmSync(MAIN, { recursive: true, force: true }); rmSync(IMG, { recursive: true, force: true });
const c = { main: 0, img: 0, skipped: 0 };
for (const f of files) {
  const rel = "/" + relative(SRC, f).split("\\").join("/");
  const isImg = rel.startsWith("/img/");
  if (isImg && rel.endsWith(".jpg") && !keep.has(rel)) { c.skipped++; continue; }
  const to = join(isImg ? IMG : MAIN, rel);
  mkdirSync(dirname(to), { recursive: true });
  try { linkSync(f, to); } catch { copyFileSync(f, to); }
  c[isImg ? "img" : "main"]++;
}
writeFileSync(join(IMG, "_headers"), "/img/*\n  Cache-Control: public, max-age=31536000, immutable\n  Access-Control-Allow-Origin: *\n");
console.log(`prepare-pages: main ${c.main} files, img ${c.img + 1} files, ${c.skipped} JPEGs left out, ${keep.size} kept for og:image. Limit: 20,000 per project.`);
if (c.main > 20000 || c.img + 1 > 20000) { console.error("Over the 20,000-file limit."); process.exit(1); }
