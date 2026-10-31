// Search with Pagefind (the index is built over dist/ after `astro build`). Used by the header box and /search/.
type PFResult = { url: string; excerpt: string; meta: Record<string, string> };
type PF = {
  options: (o: Record<string, unknown>) => Promise<void>;
  init: () => Promise<void>;
  debouncedSearch: (q: string, o?: unknown, ms?: number) => Promise<{ results: { data: () => Promise<PFResult> }[] } | null>;
  search: (q: string) => Promise<{ results: { data: () => Promise<PFResult> }[] }>;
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

export function renderResults(list: PFResult[]) {
  return list
    .map((r) => {
      const w = r.meta.world_id ? ` w-${esc(r.meta.world_id)}` : "";
      const img = r.meta.image ? `<img src="${esc(r.meta.image)}" alt="" loading="lazy" width="160" height="90">` : "";
      return `<li><a class="${img ? "" : "noimg"}${w}" href="${esc(r.url)}">${img}<span class="rw">${esc(r.meta.kicker || r.meta.world || "Four Suns")}</span><span class="rt">${esc(r.meta.title || r.url)}</span><span class="rx">${r.excerpt}</span></a></li>`;
    })
    .join("");
}

export async function runSearch(q: string, limit: number, debounce = true) {
  const p = await loadPagefind();
  if (!p) return { ok: false as const, total: 0, results: [] as PFResult[] };
  const s = debounce ? await p.debouncedSearch(q, {}, 180) : await p.search(q);
  if (!s) return null; // superseded by a newer keystroke
  const results = await Promise.all(s.results.slice(0, limit).map((r) => r.data()));
  return { ok: true as const, total: s.results.length, results };
}

const UNAVAILABLE = `<p class="search-note">Search is built with the site. Run <code>npm run build</code> and <code>npm run preview</code> to use it.</p>`;

export function initHeaderSearch() {
  const form = document.querySelector<HTMLFormElement>("[data-search]");
  const input = form?.querySelector<HTMLInputElement>("input");
  const panel = form?.querySelector<HTMLElement>(".search-panel");
  if (!form || !input || !panel) return;
  let active = -1;
  const links = () => Array.from(panel.querySelectorAll<HTMLAnchorElement>(".results a"));
  const open = (v: boolean) => {
    panel.hidden = !v;
    input.setAttribute("aria-expanded", String(v));
    if (!v) active = -1;
  };
  const mark = () => links().forEach((a, i) => a.setAttribute("aria-selected", String(i === active)));

  input.addEventListener("focus", () => { loadPagefind(); if (panel.innerHTML && input.value.trim()) open(true); });
  input.addEventListener("input", async () => {
    const q = input.value.trim();
    if (!q) { panel.innerHTML = ""; open(false); return; }
    const r = await runSearch(q, 8);
    if (r === null || input.value.trim() !== q) return;
    if (!r.ok) panel.innerHTML = UNAVAILABLE;
    else if (!r.total) panel.innerHTML = `<p class="search-note">Nothing found for “${esc(q)}”.</p>`;
    else
      panel.innerHTML =
        `<ul class="results">${renderResults(r.results)}</ul>` +
        (r.total > r.results.length ? `<a class="search-more" href="/search/?q=${encodeURIComponent(q)}">All ${r.total} results →</a>` : "");
    active = -1;
    open(true);
  });
  input.addEventListener("keydown", (e) => {
    const l = links();
    if (e.key === "ArrowDown" && l.length) { e.preventDefault(); active = Math.min(l.length - 1, active + 1); mark(); l[active].scrollIntoView({ block: "nearest" }); }
    else if (e.key === "ArrowUp" && l.length) { e.preventDefault(); active = Math.max(-1, active - 1); mark(); }
    else if (e.key === "Enter" && active >= 0 && l[active]) { e.preventDefault(); location.href = l[active].href; }
    else if (e.key === "Escape") { open(false); input.blur(); }
  });
  document.addEventListener("click", (e) => { if (!form.contains(e.target as Node)) open(false); });
  form.addEventListener("focusout", (e) => { if (!form.contains(e.relatedTarget as Node)) open(false); });
  // "/" focuses the search box from anywhere except text fields
  document.addEventListener("keydown", (e) => {
    const t = e.target as HTMLElement;
    if (e.key === "/" && !e.metaKey && !e.ctrlKey && !/^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName) && !t.isContentEditable) {
      if (getComputedStyle(form).display === "none") { location.href = "/search/"; return; }
      e.preventDefault();
      input.focus();
    }
  });
}
