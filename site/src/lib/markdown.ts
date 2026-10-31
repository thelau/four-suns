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
        const html = (new Marked({ gfm: true }).use({ renderer: { link: linkRenderer } }).parser([t]) as string);
        return `<div class="table-scroll" tabindex="0" role="region" aria-label="Table">${html}</div>`;
      },
    },
  });
  const html = inst.parse(src) as string;
  return { html, headings, docTitle };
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
