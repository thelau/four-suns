// Glossary links in reading text: the first time a part of a page (its lead, one plate, one titled part of a long text)
// uses one of its civilisation's glossary words, the word links to its entry (a tap opens the definition in place; see
// scripts/gloss.ts). Later uses in the same part stay plain text.
import { glossary } from "./content";
import { glossaryUrl } from "./urls";

interface Form { re: RegExp; id: string; def: string }
const esc = (s: string) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
const rx = (s: string) => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&").replace(/'/g, "['’]");

/** the entries for popular names (Aztecs, Incas…) explain a name, not a word of the world: never auto-linked */
const POPULAR = new Set(["mexica-aztecs", "inca-incas", "maya-mayans", "haud-iroquois"]);
const formsCache = new Map<string, Form[]>();
function forms(wid: string): Form[] {
  if (formsCache.has(wid)) return formsCache.get(wid)!;
  const out: Form[] = [];
  for (const t of glossary().filter((t) => t.world === wid)) {
    // "Quipu and tocapu" -> quipu, tocapu; "Knot-giver rule" stays whole; skip the popular-name entries ("Incas")
    if (POPULAR.has(t.id)) continue;
    const names = t.term.split(/\s+(?:and|\/)\s+|\s*\(\s*|\s*\)\s*/).map((x) => x.trim()).filter((x) => x.length > 2);
    for (const n of names)
      out.push({ re: new RegExp(`(^|[^\\p{L}'’-])(${rx(n)}(?:s|es)?)(?![\\p{L}'’-])`, "iu"), id: t.id, def: t.definition });
  }
  // longer names first, so "Great Quipu" wins over "Quipu"
  out.sort((a, b) => b.re.source.length - a.re.source.length);
  formsCache.set(wid, out);
  return out;
}

const SKIP = /^(a|h[1-6]|code|kbd|button|figcaption|summary|th|abbr)$/i;

/** link the first use of each glossary word; `seen` carries over between blocks that form one part. With perHeading,
 *  every heading (h2 to h6) of the html starts a new part. */
export function glossify(html: string, wid: string, seen: Set<string> = new Set(), opts: { perHeading?: boolean } = {}) {
  const F = forms(wid);
  if (!F.length || !html) return html;
  const parts = html.split(/(<[^>]+>)/);
  const stack: string[] = [];
  for (let i = 0; i < parts.length; i++) {
    const p = parts[i];
    if (p.startsWith("<")) {
      const m = /^<(\/?)([a-z0-9]+)/i.exec(p);
      if (opts.perHeading && m && !m[1] && /^h[2-6]$/i.test(m[2])) seen.clear();
      if (m && SKIP.test(m[2]) && !p.endsWith("/>")) m[1] ? stack.pop() : stack.push(m[2]);
      continue;
    }
    if (stack.length || !p.trim()) continue;
    const hits: { s: number; e: number; f: Form }[] = [];
    for (const f of F) {
      if (seen.has(f.id)) continue;
      const m = f.re.exec(p);
      if (!m) continue;
      const s = m.index + m[1].length, e = s + m[2].length;
      if (hits.some((h) => s < h.e && e > h.s)) continue;
      hits.push({ s, e, f });
      seen.add(f.id);
    }
    if (!hits.length) continue;
    hits.sort((a, b) => a.s - b.s);
    let out = "", at = 0;
    for (const h of hits) {
      out += p.slice(at, h.s) + `<a class="gl" href="${glossaryUrl(h.f.id, wid)}" data-def="${esc(h.f.def)}">${p.slice(h.s, h.e)}</a>`;
      at = h.e;
    }
    parts[i] = out + p.slice(at);
  }
  return parts.join("");
}
