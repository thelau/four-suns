// Four Suns web encyclopedia: static output, directory URLs with trailing slashes, content read from ../content.
import { defineConfig } from "astro/config";
import { createReadStream, existsSync, statSync } from "node:fs";
import { join, extname, normalize } from "node:path";

const IMG = join(process.cwd(), ".cache.nosync", "img");
const TYPES = { ".avif": "image/avif", ".webp": "image/webp", ".jpg": "image/jpeg" };

// In `astro dev`, serve the image derivatives straight from .cache/img (they are hard-linked into dist/img at build).
const serveImages = {
  name: "four-suns-serve-img",
  configureServer(server) {
    server.middlewares.use("/img", (req, res, next) => {
      const p = normalize(join(IMG, decodeURIComponent((req.url || "").split("?")[0])));
      if (!p.startsWith(IMG) || !existsSync(p) || !statSync(p).isFile()) return next();
      res.setHeader("Content-Type", TYPES[extname(p)] || "application/octet-stream");
      res.setHeader("Cache-Control", "public, max-age=3600");
      createReadStream(p).pipe(res);
    });
  },
};

export default defineConfig({
  // SITE_URL unset: every published URL is root-relative (src/lib/urls.ts); set it when the host is decided
  ...(process.env.SITE_URL ? { site: process.env.SITE_URL } : {}),
  output: "static",
  // build output and caches end in .nosync so iCloud (this repo lives in ~/Documents) never syncs or renames them
  outDir: "./dist.nosync",
  trailingSlash: "always",
  build: { format: "directory", inlineStylesheets: "auto" },
  compressHTML: true,
  devToolbar: { enabled: false },
  vite: { plugins: [serveImages], server: { fs: { allow: [".."] } } },
});
