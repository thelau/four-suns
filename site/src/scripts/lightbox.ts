// Full-screen viewer. Any element with data-lb (JSON from lib/urls lightbox()) opens it instead of following its link;
// with data-lb-pic only a click on the picture itself does (the card's text stays a link). The series is every visible
// [data-lb] on the page, in reading order: arrows, the arrow keys or a swipe move through it. Click the picture to zoom
// in where you clicked, drag to look around, click again to fit. Esc, the close button or Back closes it.
type Item = { id: string; ws: number[]; w: number; h: number; cols: number; rows: number; n?: number; box?: number[]; alt: string; kicker: string; title: string; text?: string; href: string; go: string };

const EXT = [["avif", "image/avif"], ["webp", "image/webp"]] as const;

export function initLightbox() {
  if ((window as any).__fsLb) return;
  (window as any).__fsLb = true;

  const dlg = document.createElement("dialog");
  dlg.className = "lb";
  dlg.setAttribute("aria-label", "Picture viewer");
  dlg.innerHTML = `
    <div class="lb-top"><span class="lb-count" aria-live="polite"></span><button type="button" class="lb-x" aria-label="Close">×</button></div>
    <div class="lb-stage"><div class="lb-fig"><picture></picture></div></div>
    <button type="button" class="lb-nav lb-prev" aria-label="Previous picture">‹</button>
    <button type="button" class="lb-nav lb-next" aria-label="Next picture">›</button>
    <div class="lb-cap"><span class="lb-k"></span><b class="lb-t"></b><p class="lb-p"></p><a class="lb-go"></a></div>`;
  document.body.append(dlg);
  const $ = <T extends HTMLElement>(s: string) => dlg.querySelector<T>(s)!;
  const stage = $(".lb-stage"), fig = $(".lb-fig"), pic = $("picture"), count = $(".lb-count");
  const prevB = $<HTMLButtonElement>(".lb-prev"), nextB = $<HTMLButtonElement>(".lb-next");

  let items: HTMLElement[] = [], i = 0, cur: Item | null = null, opener: HTMLElement | null = null;
  let fw = 0, fh = 0, s = 1, tx = 0, ty = 0;
  // the part of the image to show, as fractions [x, y, w, h]: the whole image, or one panel of the grid,
  // trimmed by 12 px of the master on each side so the white gutters between panels never show
  const box = (it: Item) => {
    if (!it.n) return [0, 0, 1, 1];
    const [x, y, w, h] = it.box || [((it.n - 1) % it.cols) / it.cols, Math.floor((it.n - 1) / it.cols) / it.rows, 1 / it.cols, 1 / it.rows];
    const gx = 12 / it.w, gy = 12 / it.h;
    return [x + gx, y + gy, w - 2 * gx, h - 2 * gy];
  };

  const data = (el: HTMLElement) => JSON.parse(el.dataset.lb!) as Item;
  const url = (it: Item, w: number, ext: string) => `/img/${it.id}/${w}.${ext}`;
  const set = (it: Item, ext: string) => it.ws.map((w) => `${url(it, w, ext)} ${w}w`).join(", ");
  const sizes = () => `${Math.round((fw / box(cur!)[2]) * s)}px`;
  // zoom up to the image's own resolution: never below 1.6x, never above 3x
  const zoom = () => Math.min(3, Math.max(1.6, (cur!.ws[cur!.ws.length - 1] * box(cur!)[2]) / fw));

  function layout() {
    if (!cur) return;
    const r = stage.getBoundingClientRect();
    const [bx, by, bw, bh] = box(cur);
    const pw = cur.w * bw, ph = cur.h * bh;
    const k = Math.min(r.width / pw, r.height / ph);
    fw = Math.floor(pw * k); fh = Math.floor(ph * k);
    fig.style.width = `${fw}px`; fig.style.height = `${fh}px`;
    const img = pic.querySelector("img")!, iw = fw / bw, ih = fh / bh;
    img.style.width = `${iw}px`; img.style.left = `${-bx * iw}px`; img.style.top = `${-by * ih}px`;
    pic.querySelectorAll("source, img").forEach((e) => e.setAttribute("sizes", sizes()));
    apply();
  }
  function apply() {
    tx = Math.min(0, Math.max(fw - fw * s, tx)); ty = Math.min(0, Math.max(fh - fh * s, ty));
    pic.style.transform = s === 1 ? "" : `translate(${tx}px, ${ty}px) scale(${s})`;
    dlg.classList.toggle("zoomed", s > 1);
  }
  function zoomAt(px: number, py: number) {
    if (s > 1) { s = 1; tx = ty = 0; } else { s = zoom(); tx = px * (1 - s); ty = py * (1 - s); }
    pic.querySelectorAll("source, img").forEach((e) => e.setAttribute("sizes", sizes()));
    apply();
  }

  function show(k: number) {
    i = (k + items.length) % items.length;
    cur = data(items[i]);
    s = 1; tx = ty = 0;
    pic.innerHTML = EXT.map(([e, t]) => `<source type="${t}" srcset="${set(cur!, e)}">`).join("") + `<img srcset="${set(cur, "jpg")}" src="${url(cur, cur.ws[0], "jpg")}" alt="" draggable="false">`;
    const img = pic.querySelector("img")!;
    img.alt = cur.alt;
    fig.style.setProperty("--ph", getComputedStyle(items[i]).getPropertyValue("--ph") || "");
    count.textContent = items.length > 1 ? `${i + 1} / ${items.length}` : "";
    prevB.hidden = nextB.hidden = items.length < 2;
    $(".lb-k").textContent = cur.kicker;
    $(".lb-t").textContent = cur.title;
    $(".lb-p").textContent = cur.text || "";
    const go = $<HTMLAnchorElement>(".lb-go");
    go.href = cur.href; go.textContent = `${cur.go} →`;
    layout();
    img.addEventListener("load", () => preload(img.currentSrc), { once: true });
  }
  // fetch the neighbours in the format and width the browser just chose, so the next arrow is instant
  function preload(src: string) {
    const m = src.match(/\/(\d+)\.(\w+)$/);
    if (!m || items.length < 2) return;
    [i - 1, i + 1].forEach((k) => {
      const it = data(items[(k + items.length) % items.length]);
      const w = it.ws.find((x) => x >= Number(m[1])) || it.ws[it.ws.length - 1];
      new Image().src = url(it, w, m[2]);
    });
  }

  function open(el: HTMLElement) {
    // panels of the seasons not shown (scripts/seasons.ts) stay in the series
    items = Array.from(document.querySelectorAll<HTMLElement>("[data-lb]")).filter((e) => e.getClientRects().length || e.closest(".pseq.tabbed"));
    if (!items.includes(el)) items = [el];
    opener = el;
    document.documentElement.classList.add("lb-open");
    dlg.showModal();
    show(items.indexOf(el));
    history.pushState({ lb: true }, "");
  }
  function hide() {
    if (!dlg.open) return;
    dlg.close();
    document.documentElement.classList.remove("lb-open");
    pic.innerHTML = ""; cur = null;
    const last = items[i];
    last?.dispatchEvent(new CustomEvent("lb:close", { bubbles: true }));
    (last?.getClientRects().length ? last : opener)?.focus({ preventScroll: true });
  }
  const close = () => (history.state?.lb ? history.back() : hide());

  document.addEventListener("click", (e) => {
    const t = e.target as HTMLElement;
    const el = t.closest<HTMLElement>("[data-lb]");
    if (!el || e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    if (el.hasAttribute("data-lb-pic") && !t.closest(".ph")) return;
    e.preventDefault();
    open(el);
  });
  addEventListener("popstate", hide);
  addEventListener("resize", layout);
  dlg.addEventListener("cancel", (e) => { e.preventDefault(); close(); });
  $(".lb-x").addEventListener("click", close);
  prevB.addEventListener("click", () => show(i - 1));
  nextB.addEventListener("click", () => show(i + 1));
  dlg.addEventListener("keydown", (e) => {
    if (e.key === "ArrowLeft") show(i - 1);
    else if (e.key === "ArrowRight") show(i + 1);
    else if (e.key === "Home") show(0);
    else if (e.key === "End") show(items.length - 1);
    else return;
    e.preventDefault();
  });

  // one pointer: a tap zooms (on the picture) or closes (outside it); a drag pans when zoomed, else a swipe changes picture
  let down: { x: number; y: number; tx: number; ty: number } | null = null, moved = false;
  stage.addEventListener("pointerdown", (e) => {
    if (e.button !== 0) return;
    down = { x: e.clientX, y: e.clientY, tx, ty }; moved = false;
    stage.setPointerCapture(e.pointerId);
  });
  stage.addEventListener("pointermove", (e) => {
    if (!down) return;
    const dx = e.clientX - down.x, dy = e.clientY - down.y;
    if (Math.hypot(dx, dy) > 6) moved = true;
    if (moved && s > 1) { dlg.classList.add("drag"); tx = down.tx + dx; ty = down.ty + dy; apply(); }
  });
  stage.addEventListener("pointerup", (e) => {
    if (!down) return;
    const dx = e.clientX - down.x, dy = e.clientY - down.y;
    down = null;
    dlg.classList.remove("drag");
    if (!moved) {
      const r = fig.getBoundingClientRect();
      if (e.clientX >= r.left && e.clientX <= r.right && e.clientY >= r.top && e.clientY <= r.bottom) zoomAt(e.clientX - r.left, e.clientY - r.top);
      else close();
    } else if (s === 1 && items.length > 1 && Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy)) show(dx < 0 ? i + 1 : i - 1);
  });
  stage.addEventListener("pointercancel", () => (down = null));
}
