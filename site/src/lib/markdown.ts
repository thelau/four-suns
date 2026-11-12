// Markdown for section leads and long-form canon texts, plus a plain-text rendering for llms-full.txt and the API.
import { Marked, type Tokens, type Token } from "marked";

export const slug = (s: string) =>
  s
    .normalize("NFKD")
    .replace(/[̀-ͯ]/g, "")
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-+|-+$/g, "")
    .slice(0, 60) || "s";

const esc = (s: string) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");

/** links to http(s) and site paths stay links; repo-relative links (canon files) become plain text */
function linkRenderer(this: { parser: { parseInline: (t: Token[]) => string } }, t: Tokens.Link) {
  const text = this.parser.parseInline(t.tokens);
  if (/^(https?:)?\/\//.test(t.href) || t.href.startsWith("/") || t.href.startsWith("#"))
    return `<a href="${esc(t.href)}"${/^https?:/.test(t.href) ? ' rel="noopener"' : ""}>${text}</a>`;
  return `<span class="ref-link">${text}</span>`;
}

const basic = new Marked({ gfm: true, breaks: false });
basic.use({ renderer: { link: linkRenderer } });

/** a section lead or short note (block Markdown) */
export const md = (src: string) => (src ? (basic.parse(src) as string) : "");
/** a one-line text with inline Markdown only */
export const mdInline = (src: string) => (src ? (basic.parseInline(src) as string) : "");

export interface Heading { depth: number; text: string; id: string }
/** table column names that carry no information */
const GENERIC = /^(row|rows|entry|entries|item|items|value|values|tag|field|key|)$/i;

/**
 * A long-form canon text. The file's own "# Title" line is lifted out (the page shows the long-form title);
 * "##" becomes h3, "###" h4 and so on, so the page outline stays h1 > h2 > h3. Headings get ids prefixed with
 * the long-form id, and a table of contents of the h3 level is returned.
 */
export function longformHtml(src: string, prefix: string) {
  const headings: Heading[] = [];
  const used = new Set<string>();
  let docTitle = "";
  const m = /^#\s+(.+)\n+/.exec(src);
  if (m) { docTitle = m[1].trim(); src = src.slice(m[0].length); }
  const inst = new Marked({ gfm: true });
  inst.use({
    renderer: {
      link: linkRenderer,
      heading(this: { parser: { parseInline: (t: Token[]) => string } }, t: Tokens.Heading) {
        const depth = Math.min(6, t.depth + 1);
        const text = t.text.replace(/[*_`]/g, "");
        let id = `${prefix}-${slug(text)}`;
        for (let i = 2; used.has(id); i++) id = `${prefix}-${slug(text)}-${i}`;
        used.add(id);
        headings.push({ depth, text, id });
        return `<h${depth} id="${id}">${this.parser.parseInline(t.tokens)}</h${depth}>\n`;
      },
      table(this: unknown, t: Tokens.Table) {
        // let marked render the table, then wrap it so wide tables scroll inside the column
        let html = (new Marked({ gfm: true }).use({ renderer: { link: linkRenderer } }).parser([t]) as string);
        const heads = t.header.map((h) => h.text.replace(/[*_`]/g, "").trim());
        // a header that names nothing ("Row | Entry", "Item | Value | Tag") is dropped: the table reads as name, value
        // (and its tag), on phones one compact row per entry
        if (heads.every((h) => GENERIC.test(h))) {
          html = html.replace(/<thead>[\s\S]*?<\/thead>/, "");
          // the tag column keeps its place (beside the name on phones) even when it holds more than a code
          const tc = heads.findIndex((h) => /^tag$/i.test(h));
          if (tc > 0) html = html.replace(/<tr>([\s\S]*?)<\/tr>/g, (row, inner: string) => {
            let k = 0;
            return `<tr>${inner.replace(/<td(\s|>)/g, (m, c: string) => (k++ === tc ? `<td class="tagcol"${c}` : m))}</tr>`;
          });
          return `<div class="table-scroll kv" tabindex="0" role="region" aria-label="Table">${html}</div>`;
        }
        // tables of three columns or more become one card per row on phones: each cell carries its column name
        const stack = heads.length >= 3;
        if (stack) html = html.replace(/<tr>([\s\S]*?)<\/tr>/g, (row, inner: string) => {
          let k = 0;
          return inner.includes("<td") ? `<tr>${inner.replace(/<td(\s|>)/g, (_m, c: string) => { const h = heads[k++] ?? ""; return `<td data-label="${esc(GENERIC.test(h) || h === "#" ? "" : h)}"${c}`; })}</tr>` : row;
        });
        return `<div class="table-scroll${stack ? " stack" : ""}" tabindex="0" role="region" aria-label="Table">${html}</div>`;
      },
    },
  });
  const raw = inst.parse(src) as string;
  const t = tagBadges(raw);
  // in tables that become cards on phones, each cell's content is one box (so it sits beside its column name whole)
  const html = t.html.replace(/<div class="table-scroll stack"[\s\S]*?<\/div>/g, (tb) => tb.replace(/(<td[^>]*>)([\s\S]*?)(<\/td>)/g, '$1<span class="tv">$2</span>$3'));
  return { html, headings, docTitle, tagged: t.tagged, keyed: t.keyed };
}

// ---------- attested / adapted / invented markers ----------
/** the canon's three kinds of statement, as shown on badges and in the one-line key */
export const TAG_KINDS = [
  { code: "A", cls: "t-a", name: "Attested", text: "real history, geography or living practice" },
  { code: "AD", cls: "t-ad", name: "Adapted", text: "real, but changed by the turning point" },
  { code: "I", cls: "t-i", name: "Invented", text: "made for this world" },
] as const;
const TAG_OF: Record<string, (typeof TAG_KINDS)[number]> = { A: TAG_KINDS[0], ATTESTED: TAG_KINDS[0], AD: TAG_KINDS[1], ADAPTED: TAG_KINDS[1], I: TAG_KINDS[2], INVENTED: TAG_KINDS[2] };
const badge = (code: string) => {
  const parts = code.split(/\s*,\s*/);
  return parts.map((c) => {
    const on = /^(I|AD) on A$/.exec(c);
    if (on) { const k = TAG_OF[on[1]]; return `<abbr class="tag-b ${k.cls}" title="${k.name}, on an attested base">${on[1]} on A</abbr>`; }
    const k = TAG_OF[c];
    return k ? `<abbr class="tag-b ${k.cls}" title="${k.name}: ${k.text}">${k.code}</abbr>` : c;
  }).join(" ");
};
const CODE = "(?:ATTESTED|ADAPTED|INVENTED|AD|A|I)(?: on A)?";
/**
 * Turns the inline codes of the long texts ([A], [ADAPTED], (I), "A, I", a Tag column holding A / AD / I) into small
 * badges with the kind spelled out in their title, and marks the text's own "Key:" paragraph. Text inside tags is
 * left alone. Returns whether any badge was made (the page then shows the one-line key once).
 */
export function tagBadges(html: string) {
  let n = 0;
  const brackets = new RegExp(`\\[(${CODE}(?:,\\s*${CODE})*)\\]|\\((${CODE}(?:,\\s*${CODE})*)\\)`, "g");
  let out = html
    .split(/(<[^>]+>)/)
    .map((seg) => (seg.startsWith("<") ? seg : seg
      .replace(brackets, (_m, a, b) => { n++; return badge(a || b); })
      // codes inside a parenthesis among other words: "(A, Triple Alliance)", "(A site, I size)", "(2 Calli, A, ~1325)"
      .replace(/\(([^()]*)\)/g, (all, inner: string) => {
        const t = inner.replace(/(^|,\s|;\s)(AD|A|I)(?=$|[,;]|\s(?:site|size|place|form|forms|root|base|data|name|names|date|dates|figure|figures|on A)\b)/g,
          (_x: string, pre: string, c: string) => { n++; return pre + badge(c); });
        return t === inner ? all : `(${t})`;
      })))
    .join("");
  // a table cell that holds only a code (the factbooks' Tag column)
  out = out.replace(new RegExp(`<td([^>]*)>\\s*(${CODE}(?:\\s*[,/]\\s*${CODE})*)\\s*</td>`, "g"), (_m, at: string, c: string) => {
    n++;
    const a = /class="/.test(at) ? at.replace(/class="/, 'class="tagcell ') : ` class="tagcell"${at}`;
    return `<td${a}>${badge(c.replace(/\s*\/\s*/g, ", "))}</td>`;
  });
  // a bracket never ends a line on its own: "(" stays with the badge after it, ")" with the badge before it
  out = out.replace(/\((<abbr class="tag-b[^"]*"[^>]*>[^<]*<\/abbr>)/g, '<span class="tagw">($1</span>')
    .replace(/(<abbr class="tag-b[^"]*"[^>]*>[^<]*<\/abbr>)([),.;:])/g, '<span class="tagw">$1$2</span>');
  // the text's own key line: "Key: A = attested ..." / "Key to the Tag column: **A** = ..."
  let keyed = false;
  out = out.replace(/<p>(Key(?: to the Tag column)?:)([\s\S]*?)<\/p>/, (_m, k, rest) => {
    keyed = true;
    const body = rest
      .replace(/<strong>(AD|A|I)<\/strong>(\s*=)/g, (_x: string, c: string, eq: string) => badge(c) + eq)
      .replace(/(^|[\s;:])(AD|A|I)(\s*=)/g, (_x: string, pre: string, c: string, eq: string) => pre + badge(c) + eq);
    // the Tag column has no visible header on the cards, so the label is always the short one
    void k;
    return `<p class="lf-key"><b>Key:</b>${body}</p>`;
  });
  return { html: out, tagged: n > 0, keyed };
}

// ---------- plain text ----------
function inlineText(tokens: Token[] | undefined): string {
  if (!tokens) return "";
  return tokens
    .map((t) => {
      if ("tokens" in t && t.tokens && t.type !== "codespan") return inlineText(t.tokens as Token[]);
      if (t.type === "br") return "\n";
      if (t.type === "image") return (t as Tokens.Image).text;
      return "text" in t ? String((t as Tokens.Text).text) : t.raw;
    })
    .join("");
}

function blockText(tokens: Token[], depth = 0): string[] {
  const out: string[] = [];
  for (const t of tokens) {
    switch (t.type) {
      case "heading": out.push(inlineText((t as Tokens.Heading).tokens)); break;
      case "paragraph": out.push(inlineText((t as Tokens.Paragraph).tokens)); break;
      case "list": {
        const l = t as Tokens.List;
        out.push(
          l.items
            .map((it, i) => {
              const inner = blockText(it.tokens, depth + 1).join("\n");
              return "  ".repeat(depth) + (l.ordered ? `${Number(l.start || 1) + i}. ` : "- ") + inner.trimStart();
            })
            .join("\n")
        );
        break;
      }
      case "text": out.push((t as Tokens.Text).tokens ? inlineText((t as Tokens.Text).tokens) : (t as Tokens.Text).text); break;
      case "table": {
        const tb = t as Tokens.Table;
        const row = (cells: Tokens.TableCell[]) => cells.map((c) => inlineText(c.tokens)).join(" | ");
        out.push([row(tb.header), ...tb.rows.map(row)].join("\n"));
        break;
      }
      case "blockquote": out.push(blockText((t as Tokens.Blockquote).tokens, depth).map((l) => "> " + l).join("\n")); break;
      case "code": out.push((t as Tokens.Code).text); break;
      case "hr": out.push("----"); break;
      case "space": break;
      default: if ("text" in t) out.push(String((t as Tokens.Text).text));
    }
  }
  return out;
}

/** Markdown to readable plain text (no markup characters), paragraphs separated by blank lines */
export function mdToText(src: string) {
  if (!src) return "";
  const tokens = new Marked({ gfm: true }).lexer(src);
  return blockText(tokens).join("\n\n").replace(/\n{3,}/g, "\n\n").trim();
}

/** strip Markdown to one line (descriptions, meta tags) */
export const oneLine = (src: string, max = 0) => {
  const t = mdToText(src).replace(/\s+/g, " ").trim();
  if (!max || t.length <= max) return t;
  const cut = t.slice(0, max - 1);
  return cut.slice(0, cut.lastIndexOf(" ")) + "…";
};
