// After `astro build`: put the image derivatives (site/.cache.nosync/img) into dist.nosync/img as hard links, so the ~0.7 GB of
// derivatives exist once on disk. Falls back to a copy when hard links are not possible (another volume).
import { readdirSync, mkdirSync, linkSync, copyFileSync, existsSync, rmSync, statSync } from "node:fs";
import { join, resolve, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const SITE = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const SRC = join(SITE, ".cache.nosync", "img");
const DST = join(SITE, "dist.nosync", "img");
if (!existsSync(SRC)) {
  console.error("link-images: .cache.nosync/img is missing; run npm run images first");
  process.exit(1);
}
rmSync(DST, { recursive: true, force: true });
let n = 0, copied = 0, bytes = 0;
for (const fid of readdirSync(SRC)) {
  const s = join(SRC, fid);
  if (!statSync(s).isDirectory()) continue;
  mkdirSync(join(DST, fid), { recursive: true });
  for (const f of readdirSync(s)) {
    if (f.endsWith(".src")) continue;
    const a = join(s, f), b = join(DST, fid, f);
    try { linkSync(a, b); } catch { copyFileSync(a, b); copied++; }
    bytes += statSync(a).size;
    n++;
  }
}
console.log(`link-images: ${n} files (${(bytes / 1e6).toFixed(0)} MB) into dist.nosync/img${copied ? `, ${copied} copied` : ""}`);
