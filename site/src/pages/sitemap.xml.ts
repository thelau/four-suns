// sitemap.xml: every HTML page, generated from the same routes as the pages.
import { site, worlds, sections, figures } from "../lib/content";
import { abs, SITE_URL, worldUrl, sectionUrl, figureUrl, atlasUrl } from "../lib/urls";

export const GET = () => {
  const d = site().generated.date;
  const urls = [
    "/", "/glossary/", "/about/", "/search/", atlasUrl(),
    ...worlds().flatMap((w) => [worldUrl(w.id), atlasUrl(w.id), ...sections(w.id).map((s) => sectionUrl(w.id, s.id))]),
    ...figures().map(figureUrl),
  ];
  const body = urls.map((u) => `  <url><loc>${abs(u)}</loc><lastmod>${d}</lastmod></url>`).join("\n");
  return new Response(`<?xml version="1.0" encoding="UTF-8"?>\n${SITE_URL ? "" : "<!-- root-relative locations: set SITE_URL at build time for a publishable sitemap -->\n"}<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${body}\n</urlset>\n`, {
    headers: { "Content-Type": "application/xml; charset=utf-8" },
  });
};
