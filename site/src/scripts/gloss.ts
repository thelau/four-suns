// A tap on a glossary word (a.gl, from lib/gloss.ts) opens its definition in place, so a reader on the train keeps their
// place; the popover links on to the full glossary. Esc, a tap elsewhere or scrolling away closes it.
export function initGloss() {
  let pop: HTMLDivElement | null = null, from: HTMLElement | null = null;
  const close = () => { pop?.remove(); pop = null; from?.setAttribute("aria-expanded", "false"); from = null; };
  document.addEventListener("click", (e) => {
    const a = (e.target as HTMLElement).closest<HTMLAnchorElement>("a.gl");
    if (!a) { if (pop && !pop.contains(e.target as Node)) close(); return; }
    if (e.metaKey || e.ctrlKey || e.shiftKey) return;
    e.preventDefault();
    if (from === a) { close(); return; }
    close();
    pop = document.createElement("div");
    pop.className = "glpop"; pop.setAttribute("role", "dialog"); pop.setAttribute("aria-label", a.textContent || "Definition");
    const b = document.createElement("b"); b.textContent = a.textContent;
    const p = document.createElement("p"); p.textContent = a.dataset.def || "";
    const more = document.createElement("a"); more.href = a.href; more.textContent = "In the glossary →";
    pop.append(b, p, more);
    document.body.append(pop);
    const r = a.getBoundingClientRect(), w = Math.min(340, innerWidth - 32);
    pop.style.width = `${w}px`;
    pop.style.left = `${Math.max(16, Math.min(r.left + scrollX, scrollX + innerWidth - w - 16))}px`;
    const below = r.bottom + 8 + pop.offsetHeight < innerHeight;
    pop.style.top = `${(below ? r.bottom + 8 : r.top - 8 - pop.offsetHeight) + scrollY}px`;
    from = a; a.setAttribute("aria-expanded", "true");
  });
  document.addEventListener("keydown", (e) => { if (e.key === "Escape" && pop) { const f = from; close(); f?.focus(); } });
  addEventListener("scroll", () => { if (pop && from) { const r = from.getBoundingClientRect(); if (r.bottom < 0 || r.top > innerHeight) close(); } }, { passive: true });
}
