// robots.txt. Closed until Laurent decides hosting, access and terms for bots (docs/17-web-encyclopedia.md, open
// decisions 1 and 3). Build with PUBLIC_INDEXING=true to open it.
import { PUBLIC_INDEXING, abs } from "../lib/urls";
export const GET = () =>
  new Response(
    PUBLIC_INDEXING
      ? [
          "# Four Suns. Licence: /about/#licence (CC BY-NC-SA 4.0 for the civilisations; commercial use by permission).",
          "# Reading and citing is welcome. Non-commercial use, training included, follows CC BY-NC-SA 4.0; commercial training or datasets need written permission.",
          "User-agent: GPTBot", "Disallow: /", "",
          "User-agent: CCBot", "Disallow: /", "",
          "User-agent: Google-Extended", "Disallow: /", "",
          "User-agent: ClaudeBot", "Disallow: /", "",
          "User-agent: Applebot-Extended", "Disallow: /", "",
          "User-agent: *", "Allow: /", "",
          `Sitemap: ${abs("/sitemap.xml")}`, "",
        ].join("\n")
      : [
          "# Four Suns: not open to crawlers yet.",
          "# Access, hosting and terms for bots are still to be decided by the author; until then nothing may be crawled.",
          "# The data files (/api/v1/, /llms.txt, /openapi.json) exist for review only. Rebuild with PUBLIC_INDEXING=true to open.",
          "User-agent: *",
          "Disallow: /",
          "",
        ].join("\n"),
    { headers: { "Content-Type": "text/plain; charset=utf-8" } }
  );
