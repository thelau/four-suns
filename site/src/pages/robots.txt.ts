// robots.txt. Closed until Laurent decides hosting, access and terms for bots (docs/17-web-encyclopedia.md, open
// decisions 1 and 3). Build with PUBLIC_INDEXING=true to open it.
import { PUBLIC_INDEXING, abs } from "../lib/urls";
export const GET = () =>
  new Response(
    PUBLIC_INDEXING
      ? `User-agent: *\nAllow: /\n\nSitemap: ${abs("/sitemap.xml")}\n`
      : [
          "# Four Suns encyclopedia: not open to crawlers yet.",
          "# Access, hosting and terms for bots are still to be decided by the author; until then nothing may be crawled.",
          "# The data files (/api/v1/, /llms.txt, /openapi.json) exist for review only. Rebuild with PUBLIC_INDEXING=true to open.",
          "User-agent: *",
          "Disallow: /",
          "",
        ].join("\n"),
    { headers: { "Content-Type": "text/plain; charset=utf-8" } }
  );
