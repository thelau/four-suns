// llms-full.txt: all the prose of Four Suns as plain text, in reading order (worlds, chapters, sections,
// plate captions and panel names, long texts), then the glossary and credits.
import { site, worlds, readingOrder, chapterOf, hasFigure, figure, longform, glossary, world } from "../lib/content";
import { abs, worldUrl, sectionUrl } from "../lib/urls";
import { mdToText } from "../lib/markdown";
import { plateNo } from "../lib/present";

const rule = (t: string, ch = "=") => `${t}\n${ch.repeat(Math.min(78, t.length))}`;

export const GET = () => {
  const S = site();
  const out: string[] = [];
  out.push(rule(`${S.title}: ${S.subtitle}`.toUpperCase()), S.eyebrow + ".", "", S.intro, "", `Source: ${abs("/")}`, "");
  out.push(rule("How to read", "-"), ...S.how_to_read.map((t, i) => `${i + 1}. ${t}`), "");
  out.push(rule("Attested, adapted, invented", "-"), S.canon_general.intro, "", ...S.canon_general.kinds.map((k) => `${k.name}: ${k.text}`), "", S.canon_general.note, "");

  for (const w of worlds()) {
    out.push("", rule(`${w.name.toUpperCase()} (${w.universe})`), `${abs(worldUrl(w.id))}`, "");
    out.push(`Turning point${w.turning_point.year != null ? `, ${w.turning_point.year}` : ""}: ${w.turning_point.text}`, "", mdToText(w.lead), "");
    out.push(`The idea: ${w.core}`, `Central question: ${w.tension}`, "");
    for (const [k, v] of w.infobox) out.push(`${k}: ${v}`);
    out.push("");
    let lastCh = "";
    for (const s of readingOrder(w.id)) {
      const ch = chapterOf(s.id);
      if (ch && ch.title !== lastCh) { lastCh = ch.title; out.push("", rule(`${w.name}: ${ch.title}`, "-")); if (ch.lead) out.push(ch.lead); out.push(""); }
      out.push(`## ${s.title}`, abs(sectionUrl(w.id, s.id)), "");
      if (s.body) out.push(mdToText(s.body), "");
      if (s.specs.length) out.push("Specifications:", ...s.specs.map(([k, v]) => `- ${k}: ${v}`), "");
      if (s.id === "history") out.push(`Turning point: ${w.turning_point.text}`, "");
      if (s.id === "dress" && w.people_note) out.push(`The 2035 dress code: ${w.people_note}`, "");
      if (s.id === "grades") {
        for (const [k, v] of Object.entries(w.canon_notes)) out.push(`${k[0].toUpperCase() + k.slice(1)}: ${v}`);
        out.push("");
        for (const g of world(w.id).grades_summary.items) out.push(`- ${g.item}: ${g.grade}. ${g.note}`);
        if (w.review.length) out.push("", ...w.review.map((r) => `- Review (${r.verdict}): ${r.text}`));
        if (w.missing.length) out.push("", ...w.missing.map((m) => `- Still missing (${m.priority}): ${m.item}. ${m.why}`));
        out.push("");
      }
      for (const g of s.groups) {
        const figs = g.figures.filter(hasFigure).map(figure);
        if (!figs.length) continue;
        if (g.name) out.push(`### ${g.name}`);
        if (g.lead) out.push(g.lead);
        for (const f of figs) {
          out.push(`[Plate ${plateNo(f)}] ${f.title}${f.caption ? `: ${f.caption}` : ""}`);
          if (f.cells.length) {
            out.push("  Panels:");
            for (const c of f.cells) out.push(`    ${c.n}. ${c.label}${c.text ? `: ${c.text}` : ""}`);
          }
        }
        out.push("");
      }
      for (const lid of s.longform) {
        const lf = longform(w.id, lid);
        out.push(rule(`${w.name}: ${lf.title}`, "-"));
        if (lf.lead) out.push(lf.lead, "");
        out.push(mdToText(lf.body), "");
      }
    }
  }

  out.push("", rule("GLOSSARY"));
  for (const t of glossary()) out.push(`${t.term} (${t.world ? world(t.world).name : "general"}): ${t.definition}`);
  out.push("", rule("CREDITS"), ...S.credits.map((c) => `${c.name}: ${c.text}`), "");
  return new Response(out.join("\n").replace(/\n{3,}/g, "\n\n"), { headers: { "Content-Type": "text/plain; charset=utf-8" } });
};
