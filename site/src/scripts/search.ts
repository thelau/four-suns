// Search with Pagefind (the index is built over dist after `astro build` by scripts/pagefind.mjs, which also adds one
// record per glossary term). The header box and /search/ share searchAll(), so both rank the same way:
//   1. glossary terms whose name matches the query (or one of its words) come first;
//   2. then pages matching every word (Pagefind's own ranking);
//   3. then, for queries of several words, pages matching only some of them, most words first ("partial" results).
export type PFResult = { url: string; excerpt: string; meta: Record<string, string>; partial?: boolean };
type PFHit = { id: string; score: number; data: () => Promise<PFResult> };
type PF = {
  options: (o: Record<string, unknown>) => Promise<void>;
  init: () => Promise<void>;
  search: (q: string, o?: Record<string, unknown>) => Promise<{ results: PFHit[] }>;
};

let pf: Promise<PF | null> | null = null;
export function loadPagefind(): Promise<PF | null> {
  if (!pf) {
    const path = "/pagefind/pagefind.js";
    pf = import(/* @vite-ignore */ path)
      .then(async (m: PF) => {
        await m.options({ excerptLength: 22 });
        m.init();
        return m;
      })
      .catch(() => null);
  }
  return pf;
}

const esc = (s: string) => s.replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]!);
const STOP = new Set(["the", "and", "of", "in", "on", "a", "an", "to", "for", "with", "at", "by", "from", "is", "its", "or", "de"]);
const norm = (s: string) => s.normalize("NFKD").replace(/[̀-ͯ]/g, "").toLowerCase().replace(/[’']/g, "'").trim();
/** accents folded ("Montréal" -> "Montreal"): the index matches both spellings either way, but ranks a word spelled as
 *  typed first, so the two spellings would order their results differently; the folded query gives one order */
const fold = (s: string) => s.normalize("NFKD").replace(/[\u0300-\u036f]/g, "").normalize("NFC");
export const queryWords = (q: string) => norm(q).split(/[^a-z0-9']+/).filter((w) => w.length > 1 && !STOP.has(w));

export function renderResults(list: PFResult[]) {
  let sep = false;
  return list
    .map((r) => {
      const w = r.meta.world_id ? ` w-${esc(r.meta.world_id)}` : "";
      const img = r.meta.image ? `<img src="${esc(r.meta.image)}" alt="" loading="lazy" width="160" height="90">` : "";
      const head = r.partial && !sep ? ((sep = true), `<li class="partial-h" role="presentation">Matching some of your words</li>`) : "";
      const cls = [img ? "" : "noimg", r.meta.kind === "term" ? "is-term" : "", w.trim()].filter(Boolean).join(" ");
      return `${head}<li><a class="${cls}" href="${esc(r.url)}">${img}<span class="rw">${esc(r.meta.kicker || r.meta.world || "Four Suns")}</span><span class="rt">${esc(r.meta.title || r.url)}</span><span class="rx">${r.excerpt}</span></a></li>`;
    })
    .join("");
}

/**
 * One ranked list for a query: matching glossary terms, then full matches, then partial matches.
 * Returns null when a newer call superseded this one (pass the same `seq` object to cancel older calls).
 */
export async function searchAll(q: string, limit: number, world = "", seq?: { n: number }) {
  const me = seq ? ++seq.n : 0;
  const stale = () => !!seq && seq.n !== me;
  const p = await loadPagefind();
  if (!p) return { ok: false as const, total: 0, full: 0, results: [] as PFResult[] };
  const filters: Record<string, unknown> = world ? { world } : {};
  const words = queryWords(q);
  const fq = fold(q);
  const [full, terms] = await Promise.all([
    p.search(fq, { filters }),
    p.search(fq, { filters: { ...filters, kind: "term" } }).catch(() => ({ results: [] as PFHit[] })),
  ]);
  if (stale()) return null;
  // glossary terms named by the query (whole query, or one of its words) go first
  const termHits: PFHit[] = [];
  const termData = await Promise.all(terms.results.slice(0, 12).map((h) => h.data().then((d) => ({ h, d }))));
  const nq = norm(q);
  const named = (t: string) => { const n = norm(t); return n === nq || words.includes(n) || n.split(/\s+/).some((x) => x === nq) || (words.length === 1 && n.startsWith(nq)); };
  termData
    .filter(({ d }) => named(d.meta.title || ""))
    .sort((a, b) => Number(norm(b.d.meta.title || "") === nq) - Number(norm(a.d.meta.title || "") === nq))
    .forEach(({ h }) => termHits.push(h));
  const first = new Set(termHits.map((h) => h.id));
  let ranked: (PFHit & { partial?: boolean })[] = [...termHits, ...full.results.filter((h) => !first.has(h.id))];
  // several words: add pages that match only some of them, most words matched first
  if (words.length > 1) {
    const per = await Promise.all(words.map((w) => p.search(w, { filters }).catch(() => ({ results: [] as PFHit[] }))));
    if (stale()) return null;
    const have = new Set(ranked.map((h) => h.id));
    const acc = new Map<string, { h: PFHit; n: number; s: number }>();
    per.forEach((r) => r.results.forEach((h) => {
      if (have.has(h.id)) return;
      const a = acc.get(h.id) || { h, n: 0, s: 0 };
      a.n++; a.s += h.score;
      acc.set(h.id, a);
    }));
    const partial = [...acc.values()].sort((a, b) => b.n - a.n || b.s - a.s).map((a) => ({ ...a.h, partial: true }));
    ranked = [...ranked, ...partial];
  }
  const results = await Promise.all(ranked.slice(0, limit).map((h) => h.data().then((d) => ({ ...d, partial: (h as { partial?: boolean }).partial }))));
  if (stale()) return null;
  return { ok: true as const, total: ranked.length, full: ranked.filter((h) => !h.partial).length, results };
}

const UNAVAILABLE = `<p class="search-note">Search isn't available in this preview.</p>`;

export function initHeaderSearch() {
  const form = document.querySelector<HTMLFormElement>("[data-search]");
  const input = form?.querySelector<HTMLInputElement>("input");
  const panel = form?.querySelector<HTMLElement>(".search-panel");
  const status = form?.querySelector<HTMLElement>("[data-search-status]");
  if (!form || !input || !panel) return;
  const seq = { n: 0 };
  // inside a civilisation the box searches that civilisation only (the form carries its name and id)
  const scope = form.dataset.world || "";
  const wq = form.dataset.wid ? `&w=${encodeURIComponent(form.dataset.wid)}` : "";
  let timer = 0;
  const links = () => Array.from(panel.querySelectorAll<HTMLAnchorElement>(".results a"));
  const open = (v: boolean) => { panel.hidden = !v; };

  input.addEventListener("focus", () => { loadPagefind(); if (panel.innerHTML && input.value.trim()) open(true); });
  input.addEventListener("input", () => {
    clearTimeout(timer);
    timer = window.setTimeout(async () => {
      const q = input.value.trim();
      if (!q) { panel.innerHTML = ""; open(false); if (status) status.textContent = ""; return; }
      const r = await searchAll(q, 8, scope, seq);
      if (r === null || input.value.trim() !== q) return;
      if (!r.ok) panel.innerHTML = UNAVAILABLE;
      else if (!r.total) panel.innerHTML = `<p class="search-note">Nothing found for “${esc(q)}”.</p>`;
      else
        panel.innerHTML =
          `<ul class="results">${renderResults(r.results)}</ul>` +
          (r.total > r.results.length ? `<a class="search-more" href="/search/?q=${encodeURIComponent(q)}${wq}">All ${r.total} results →</a>` : "");
      if (status) status.textContent = !r.ok ? "Search isn't available." : r.total ? `${r.total} result${r.total === 1 ? "" : "s"}. Press the down arrow to reach them.` : "Nothing found.";
      open(true);
    }, 160);
  });
  // arrow keys move real focus through the result links (no listbox semantics needed); Escape returns to the box
  input.addEventListener("keydown", (e) => {
    const l = links();
    if (e.key === "ArrowDown" && l.length && !panel.hidden) { e.preventDefault(); l[0].focus(); }
    else if (e.key === "Escape") { open(false); }
  });
  panel.addEventListener("keydown", (e) => {
    const l = links();
    const i = l.indexOf(document.activeElement as HTMLAnchorElement);
    if (i < 0) return;
    if (e.key === "ArrowDown") { e.preventDefault(); l[Math.min(l.length - 1, i + 1)].focus(); }
    else if (e.key === "ArrowUp") { e.preventDefault(); (i === 0 ? input : l[i - 1]).focus(); }
    else if (e.key === "Escape") { e.preventDefault(); open(false); input.focus(); }
  });
  document.addEventListener("click", (e) => { if (!form.contains(e.target as Node)) open(false); });
  form.addEventListener("focusout", (e) => { if (!form.contains(e.relatedTarget as Node)) open(false); });
  // "/" focuses the search box from anywhere except text fields
  document.addEventListener("keydown", (e) => {
    const t = e.target as HTMLElement;
    if (e.key === "/" && !e.metaKey && !e.ctrlKey && !/^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName) && !t.isContentEditable) {
      if (getComputedStyle(form).display === "none") { location.href = `/search/${wq ? `?${wq.slice(1)}` : ""}`; return; }
      e.preventDefault();
      input.focus();
    }
  });
}
