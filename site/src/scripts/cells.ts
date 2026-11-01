// Cell index <-> image panels. Elements sharing data-cellgroup="<figure id>" form one group (on the figure page the
// image and its index live in different parts of the page). Hovering or focusing a name in the index lights its panel
// (others dim); moving the pointer over a panel lights its name (no dimming). Panels form a uniform rows x cols grid.
export function initCells(root: ParentNode = document) {
  const keys = new Set(Array.from(root.querySelectorAll<HTMLElement>("[data-cellgroup]")).map((g) => g.dataset.cellgroup!));
  keys.forEach((key) => {
    const parts = Array.from(root.querySelectorAll<HTMLElement>(`[data-cellgroup="${CSS.escape(key)}"]`));
    const pick = <T extends Element>(sel: string) => parts.flatMap((p) => Array.from(p.querySelectorAll<T & HTMLElement>(sel)));
    const host = pick<HTMLElement>("[data-cellhost]")[0];
    const surface = pick<HTMLElement>("[data-cellsurface]")[0] || host;
    const cells = pick<HTMLElement>(".cell[data-n]");
    const items = pick<HTMLElement>(".idx [data-n]");
    if (!host || !cells.length) return;
    const g = parts.find((p) => p.dataset.rows) || parts[0];
    const rows = Number(g.dataset.rows || 1), cols = Number(g.dataset.cols || 1);
    let cur = "";
    const set = (n: string, soft = false) => {
      host.classList.toggle("soft", soft);
      if (n === cur) return;
      cur = n;
      host.classList.toggle("has-hot", !!n);
      cells.forEach((c) => c.classList.toggle("hot", c.dataset.n === n));
      items.forEach((i) => i.classList.toggle("hot", i.dataset.n === n));
    };
    items.forEach((i) => {
      i.addEventListener("pointerenter", () => set(i.dataset.n!));
      i.addEventListener("pointerleave", () => set(""));
      i.addEventListener("focusin", () => set(i.dataset.n!));
      i.addEventListener("focusout", () => set(""));
    });
    surface.addEventListener("pointermove", (e) => {
      if (surface.classList.contains("zoomed")) return set("");
      const r = host.getBoundingClientRect();
      const x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
      if (x < 0 || y < 0 || x >= 1 || y >= 1) return set("");
      const n = String(Math.floor(y * rows) * cols + Math.floor(x * cols) + 1);
      set(cells.some((c) => c.dataset.n === n) ? n : "", true);
    });
    surface.addEventListener("pointerleave", () => set(""));
  });
}
