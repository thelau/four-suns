// llms.txt (https://llmstxt.org): a short index of Four Suns with links.
import { site, worlds, readingOrder, glossary, figures } from "../lib/content";
import { abs, worldUrl, sectionUrl, apiWorld, API, SITE_URL, MCP_URL } from "../lib/urls";
import { oneLine } from "../lib/markdown";

export const GET = () => {
  const S = site();
  const L: string[] = [];
  L.push(`# ${S.title}: ${S.subtitle}`, "", `> ${S.eyebrow}. ${S.intro}`, "");
  L.push(
    "Every page is generated from structured content (JSON and Markdown). No image contains writing; captions and scripts are drawn in code. " +
      "Each world separates what is attested (real history) from what is invented for 2035. " +
      `${worlds().length} worlds, ${figures().length} plates, ${glossary().length} glossary terms.`,
    ""
  );
  if (S.licence) L.push(`Licence: ${S.licence.summary}`, "", `AI: ${S.licence.ai}`, "", `Credit as: ${S.licence.credit}.`, "");
  if (!SITE_URL) L.push("Links are root-relative: resolve them against the host that served this file.", "");
  L.push("## Worlds", "");
  for (const w of worlds())
    L.push(`- [${w.name} (${w.universe})](${abs(worldUrl(w.id))})${w.known_as ? `, known as ${w.known_as.names.join(", ")}` : ""}: ${w.turning_point.year != null ? `${w.turning_point.year}: ` : ""}${w.turning_point.text} Capital: ${w.capital.replace(/\.$/, "")}.`);
  L.push("");
  for (const w of worlds()) {
    L.push(`## ${w.name}: sections`, "");
    for (const s of readingOrder(w.id)) L.push(`- [${s.title}](${abs(sectionUrl(w.id, s.id))})${s.body ? `: ${oneLine(s.body, 180)}` : ""}`);
    L.push("");
  }
  L.push("## Data", "");
  L.push(`- [API index](${abs(`${API}/index.json`)}): worlds, chapters, sections and endpoints as JSON`);
  for (const w of worlds()) L.push(`- [${w.name} as JSON](${abs(apiWorld(w.id))})`);
  L.push(`- [Glossary as JSON](${abs(`${API}/glossary.json`)})`);
  L.push(`- [OpenAPI description](${abs("/openapi.json")})`, `- MCP server (Streamable HTTP, read-only, 60 requests a minute): ${MCP_URL}`, "");
  L.push("## Optional", "");
  L.push(`- [Full text](${abs("/llms-full.txt")}): all the prose of Four Suns as plain text, in reading order`);
  L.push(`- [Glossary](${abs("/glossary/")})`, `- [About, how it is made, licence](${abs("/about/")})`, "");
  return new Response(L.join("\n"), { headers: { "Content-Type": "text/plain; charset=utf-8" } });
};
