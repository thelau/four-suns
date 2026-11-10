// Season tabs of a year strip (components/YearStrip.astro): the panels of a seasonal plate show one season at a time.
// Click a season on the strip (or the arrow keys on it) to switch; a pin opens its season and marks its panel;
// the links under the panels step to the seasons either side. A #p-<plate>-<n> address opens that panel's season,
// and closing the full-screen viewer leaves the strip on the season of the last picture seen.
export function initSeasons() {
  if ((window as any).__fsSeasons) return;
  (window as any).__fsSeasons = true;

  const strips = Array.from(document.querySelectorAll<HTMLElement>(".ys[data-ys]"));
  const parts = (ys: HTMLElement) => {
    const fid = ys.dataset.ys!;
    return { tabs: Array.from(ys.querySelectorAll<HTMLButtonElement>("[role=tab]")), list: document.getElementById(`pseq-${fid}`) };
  };

  function select(ys: HTMLElement, k: number, focus = false) {
    const { tabs, list } = parts(ys);
    if (!list) return;
    tabs.forEach((t) => {
      const on = Number(t.dataset.season) === k;
      t.setAttribute("aria-selected", String(on));
      t.tabIndex = on ? 0 : -1;
      if (on && focus) t.focus();
    });
    ys.querySelectorAll<HTMLElement>(".ys-p [data-season]").forEach((e) => e.classList.toggle("off", Number(e.dataset.season) !== k));
    list.querySelectorAll<HTMLElement>(":scope > li").forEach((li) => li.classList.toggle("on", Number(li.dataset.season) === k || li.dataset.season === "-1"));
  }
  const current = (ys: HTMLElement) => Number(parts(ys).tabs.find((t) => t.getAttribute("aria-selected") === "true")?.dataset.season ?? 0);
  const stripOf = (el: Element) => {
    const list = el.closest<HTMLElement>(".pseq");
    return list ? strips.find((ys) => `pseq-${ys.dataset.ys}` === list.id) : undefined;
  };
  // bring the strip back into view when it has scrolled off the top (after the links under the panels)
  const reveal = (ys: HTMLElement) => {
    if (ys.getBoundingClientRect().top < 0) ys.scrollIntoView({ block: "start", behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
  };

  // each band shows the longest of its names that fits it whole, or none (the heading under the strip names the season)
  const fit = (ys: HTMLElement) => ys.querySelectorAll<HTMLButtonElement>(".ys-b > button[data-labels]").forEach((btn) => {
    const b = btn.querySelector("b");
    if (!b) return;
    btn.classList.remove("nolabel");
    for (const l of JSON.parse(btn.dataset.labels!) as string[]) {
      b.textContent = l;
      if (b.scrollWidth <= b.clientWidth + 1 && b.scrollHeight <= b.clientHeight + 1) return;
    }
    btn.classList.add("nolabel");
  });
  document.fonts?.ready.then(() => strips.forEach(fit));
  let fitTimer = 0;
  addEventListener("resize", () => { clearTimeout(fitTimer); fitTimer = window.setTimeout(() => strips.forEach(fit), 120); });

  for (const ys of strips) {
    fit(ys);
    // the lettered days: a tap shows what the letter marks, in the line under the strip
    const tip = ys.querySelector<HTMLElement>(".ys-tip");
    ys.querySelectorAll<HTMLButtonElement>(".ys-mk").forEach((m) => m.addEventListener("click", () => {
      if (!tip) return;
      const on = m.getAttribute("aria-pressed") === "true";
      ys.querySelectorAll(".ys-mk").forEach((x) => x.setAttribute("aria-pressed", "false"));
      tip.hidden = on;
      if (!on) { tip.textContent = m.dataset.tip || ""; m.setAttribute("aria-pressed", "true"); }
    }));
    const { tabs, list } = parts(ys);
    if (!list) continue;
    list.classList.add("tabbed");
    ys.classList.add("live");
    select(ys, current(ys));

    ys.addEventListener("click", (e) => {
      const t = e.target as HTMLElement;
      const tab = t.closest<HTMLButtonElement>("[role=tab]");
      if (tab && !tab.disabled) return select(ys, Number(tab.dataset.season));
      const pin = t.closest<HTMLAnchorElement>(".ys-p a[data-season]");
      if (!pin) return;
      e.preventDefault();
      select(ys, Number(pin.dataset.season));
      const li = document.querySelector<HTMLElement>(pin.hash);
      if (!li) return;
      li.classList.remove("hit");
      void li.offsetWidth;
      li.classList.add("hit");
      if (li.getBoundingClientRect().bottom > innerHeight) li.scrollIntoView({ block: "nearest", behavior: "smooth" });
    });
    // arrow keys move along the seasons that have pictures
    ys.querySelector(".ys-b")!.addEventListener("keydown", (e) => {
      const ev = e as KeyboardEvent;
      const live = tabs.filter((t) => !t.disabled);
      const at = live.findIndex((t) => Number(t.dataset.season) === current(ys));
      const to = ev.key === "ArrowRight" ? at + 1 : ev.key === "ArrowLeft" ? at - 1 : ev.key === "Home" ? 0 : ev.key === "End" ? live.length - 1 : null;
      if (to === null) return;
      ev.preventDefault();
      select(ys, Number(live[(to + live.length) % live.length].dataset.season), true);
    });
    list.addEventListener("click", (e) => {
      const b = (e.target as HTMLElement).closest<HTMLButtonElement>(".pq-nav [data-go]");
      if (!b) return;
      select(ys, Number(b.dataset.go));
      reveal(ys);
    });
  }

  // an address straight to a panel opens its season
  const fromHash = () => {
    const li = location.hash.startsWith("#p-") ? document.getElementById(decodeURIComponent(location.hash.slice(1))) : null;
    const ys = li && stripOf(li);
    if (ys && li!.dataset.season) { select(ys, Number(li!.dataset.season)); li!.scrollIntoView({ block: "start" }); }
  };
  fromHash();
  addEventListener("hashchange", fromHash);

  // the viewer steps through every season; on closing, show the season of the picture it ended on
  document.addEventListener("lb:close", (e) => {
    const li = (e.target as HTMLElement).closest<HTMLElement>(".pseq > li");
    const ys = li && stripOf(li);
    if (ys && li!.dataset.season && Number(li!.dataset.season) !== current(ys)) select(ys, Number(li!.dataset.season));
  });
}
