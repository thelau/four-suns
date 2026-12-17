// Full-screen viewer. Any element with data-lb (JSON from lib/urls lightbox()) opens it instead of following its link;
// with data-lb-pic only a click on the picture itself does (the card's text stays a link). The series is every visible
// [data-lb] on the page, in reading order, each picture once: arrows, the arrow keys or a swipe move through it.
// The count says where the reader is in the plate being looked at (and which plate, when the page has several).
// Zoom: a click (mouse) or a double tap (touch) zooms in where it lands, again to fit; two fingers pinch; a drag pans.
// Code-drawn plates and maps on a narrow upright screen open fitted to the screen's height, to be panned sideways,
// with a one-time hint to turn the phone or pinch. Esc, the close button or Back closes it.
type Item = { id: string; pre?: string; ws: number[]; w: number; h: number; cols: number; rows: number; n?: number; box?: number[]; form?: string; alt: string; kicker: string; title: string; text?: string; href: string; go: string };

const EXT = [["avif", "image/avif"], ["webp", "image/webp"]] as const;
const HINT_KEY = "fs-zoom-hint";

export function initLightbox() {
  if ((window as any).__fsLb) return;
  (window as any).__fsLb = true;

  const dlg = document.createElement("dialog");
  dlg.className = "lb";
  dlg.setAttribute("aria-label", "Picture viewer");
  dlg.innerHTML = `
    <div class="lb-top"><span class="lb-count" aria-live="polite"></span><button type="button" class="lb-x" aria-label="Close">×</button></div>
    <div class="lb-stage"><div class="lb-fig"><picture></picture></div><p class="lb-hint" hidden></p></div>
    <button type="button" class="lb-nav lb-prev" aria-label="Previous picture">‹</button>
    <button type="button" class="lb-nav lb-next" aria-label="Next picture">›</button>
    <div class="lb-cap"><span class="lb-k"></span><b class="lb-t"></b><p class="lb-p"></p><a class="lb-go"></a></div>`;
  document.body.append(dlg);
  const $ = <T extends HTMLElement>(s: string) => dlg.querySelector<T>(s)!;
  const stage = $(".lb-stage"), fig = $(".lb-fig"), pic = $("picture"), count = $(".lb-count"), hint = $(".lb-hint");
  const prevB = $<HTMLButtonElement>(".lb-prev"), nextB = $<HTMLButtonElement>(".lb-next");

  let items: HTMLElement[] = [], i = 0, cur: Item | null = null, opener: HTMLElement | null = null;
  // fw x fh: the window on the stage; cw x ch: the picture at its base fit (larger than the window when fitted to
  // height); s, tx, ty: zoom and pan of the picture inside the window
  let fw = 0, fh = 0, cw = 0, ch = 0, s = 1, tx = 0, ty = 0, hintTimer = 0;
  // the part of the image to show, as fractions [x, y, w, h]: the whole image, or one panel of the grid,
  // trimmed by 12 px of the master on each side so the white gutters between panels never show
  const box = (it: Item) => {
    if (!it.n || it.pre) return [0, 0, 1, 1];
    const [x, y, w, h] = it.box || [((it.n - 1) % it.cols) / it.cols, Math.floor((it.n - 1) / it.cols) / it.rows, 1 / it.cols, 1 / it.rows];
    const gx = 12 / it.w, gy = 12 / it.h;
    return [x + gx, y + gy, w - 2 * gx, h - 2 * gy];
  };
  const isChart = (it: Item | null) => !!it && (it.form === "plate" || it.form === "map");

  const data = (el: HTMLElement) => JSON.parse(el.dataset.lb!) as Item;
  const key = (it: Item) => `${it.id}#${it.n ?? 0}`;
  const url = (it: Item, w: number, ext: string) => `${(import.meta.env.PUBLIC_IMG_BASE || "").replace(/\/$/, "")}/img/${it.id}/${it.pre || ""}${w}.${ext}`;
  const set = (it: Item, ext: string) => it.ws.map((w) => `${url(it, w, ext)} ${w}w`).join(", ");
  const sizes = () => `${Math.round((cw / box(cur!)[2]) * s)}px`;
  const resize = () => pic.querySelectorAll("source, img").forEach((e) => e.setAttribute("sizes", sizes()));
  // how far a click or double tap zooms: to the image's own resolution, never below 1.6x (2x for charts), never above 3x
  const zoomTo = () => (cw > fw + 1 ? 2 : Math.min(3, Math.max(isChart(cur) ? 2 : 1.6, (cur!.ws[cur!.ws.length - 1] * box(cur!)[2]) / cw)));
  const MAX = 5;

  function layout() {
    if (!cur) return;
    const r = stage.getBoundingClientRect();
    const [bx, by, bw, bh] = box(cur);
    const pw = cur.w * bw, ph = cur.h * bh;
    let k = Math.min(r.width / pw, r.height / ph);
    // a chart wider than an upright screen: fit its height instead (up to four screens wide), the reader pans across
    if (isChart(cur) && r.height > r.width && pw / ph > r.width / r.height) k = Math.min(r.height / ph, (4 * r.width) / pw);
    cw = Math.floor(pw * k); ch = Math.floor(ph * k);
    fw = Math.min(cw, Math.floor(r.width)); fh = Math.min(ch, Math.floor(r.height));
    fig.style.width = `${fw}px`; fig.style.height = `${fh}px`;
    const img = pic.querySelector("img")!, iw = cw / bw, ih = ch / bh;
    pic.style.width = `${cw}px`; pic.style.height = `${ch}px`;
    img.style.width = `${iw}px`; img.style.left = `${-bx * iw}px`; img.style.top = `${-by * ih}px`;
    s = 1;
    // a map opens on its middle, a drawn plate on its start (they read from the left)
    tx = cur.form === "map" ? (fw - cw) / 2 : 0; ty = (fh - ch) / 2;
    resize();
    apply();
  }
  const pannable = () => cw * s > fw + 1 || ch * s > fh + 1;
  function apply() {
    const W = cw * s, H = ch * s;
    tx = W <= fw ? (fw - W) / 2 : Math.min(0, Math.max(fw - W, tx));
    ty = H <= fh ? (fh - H) / 2 : Math.min(0, Math.max(fh - H, ty));
    pic.style.transform = `translate(${tx}px, ${ty}px) scale(${s})`;
    dlg.classList.toggle("zoomed", s > 1);
    dlg.classList.toggle("pannable", pannable());
  }
  /** zoom to `to` keeping the picture point under (px, py) of the window where it is */
  function zoomAround(to: number, px: number, py: number) {
    to = Math.min(MAX, Math.max(1, to));
    const cx = (px - tx) / s, cy = (py - ty) / s;
    s = to; tx = px - cx * s; ty = py - cy * s;
    resize();
    apply();
  }
  const toggleZoom = (px: number, py: number) => zoomAround(s > 1.01 ? 1 : zoomTo(), px, py);

  function showHint() {
    let seen = false;
    try { seen = localStorage.getItem(HINT_KEY) === "1"; } catch {}
    if (seen || !isChart(cur) || stage.clientWidth > 700) return;
    hint.textContent = stage.clientHeight > stage.clientWidth ? "Turn your phone, or pinch to zoom. Drag to look across." : "Pinch or double-tap to zoom, drag to look around.";
    hint.hidden = false;
    try { localStorage.setItem(HINT_KEY, "1"); } catch {}
    clearTimeout(hintTimer);
    hintTimer = window.setTimeout(() => (hint.hidden = true), 4200);
  }

  function counter() {
    if (items.length < 2) return "";
    const plates: string[] = [];
    items.forEach((el) => { const id = data(el).id; if (!plates.includes(id)) plates.push(id); });
    const same = items.filter((el) => data(el).id === cur!.id);
    const j = same.indexOf(items[i]) + 1, p = plates.indexOf(cur!.id) + 1;
    const where = plates.length > 1 ? `plate ${p} of ${plates.length}` : "";
    if (same.length > 1) return `${j} / ${same.length}${where ? ` · ${where}` : ""}`;
    return where.charAt(0).toUpperCase() + where.slice(1);
  }

  function show(k: number) {
    i = (k + items.length) % items.length;
    cur = data(items[i]);
    pic.innerHTML = EXT.map(([e, t]) => `<source type="${t}" srcset="${set(cur!, e)}">`).join("") + `<img srcset="${set(cur, "webp")}" src="${url(cur, cur.ws[0], "webp")}" alt="" draggable="false">`;
    const img = pic.querySelector("img")!;
    img.alt = cur.alt;
    fig.style.setProperty("--ph", getComputedStyle(items[i]).getPropertyValue("--ph") || "");
    count.textContent = counter();
    prevB.hidden = nextB.hidden = items.length < 2;
    dlg.classList.toggle("chart", isChart(cur));
    $(".lb-k").textContent = cur.kicker;
    $(".lb-t").textContent = cur.title;
    $(".lb-p").textContent = cur.text || "";
    const go = $<HTMLAnchorElement>(".lb-go");
    go.href = cur.href; go.textContent = `${cur.go} →`;
    hint.hidden = true;
    layout();
    showHint();
    img.addEventListener("load", () => preload(img.currentSrc), { once: true });
  }
  // fetch the neighbours in the format and width the browser just chose, so the next arrow is instant
  function preload(src: string) {
    const m = src.match(/[\/-](\d+)\.(\w+)$/);
    if (!m || items.length < 2) return;
    [i - 1, i + 1].forEach((k) => {
      const it = data(items[(k + items.length) % items.length]);
      const w = it.ws.find((x) => x >= Number(m[1])) || it.ws[it.ws.length - 1];
      new Image().src = url(it, w, m[2]);
    });
  }

  function open(el: HTMLElement) {
    // what the reader can see, plus the panels of the seasons not shown (scripts/seasons.ts); each picture once
    // (a topic's opening picture on phones repeats its first plate's first picture: the first in the page wins)
    const seen = new Set<string>();
    items = Array.from(document.querySelectorAll<HTMLElement>("[data-lb]"))
      .filter((e) => e.getClientRects().length || (e.closest(".pseq.tabbed") && !e.closest(".hero-dup")))
      .filter((e) => { const k = key(data(e)); if (seen.has(k)) return false; seen.add(k); return true; });
    let at = items.indexOf(el);
    if (at < 0) { const k = key(data(el)); at = items.findIndex((e) => key(data(e)) === k); }
    if (at < 0) { items = [el]; at = 0; }
    opener = el;
    document.documentElement.classList.add("lb-open");
    dlg.showModal();
    show(at);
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
  addEventListener("resize", () => layout());
  dlg.addEventListener("cancel", (e) => { e.preventDefault(); close(); });
  $(".lb-x").addEventListener("click", close);
  prevB.addEventListener("click", () => show(i - 1));
  nextB.addEventListener("click", () => show(i + 1));
  dlg.addEventListener("keydown", (e) => {
    if (e.key === "ArrowLeft") show(i - 1);
    else if (e.key === "ArrowRight") show(i + 1);
    else if (e.key === "Home") show(0);
    else if (e.key === "End") show(items.length - 1);
    else if (e.key === "+" || e.key === "=") zoomAround(s * 1.5, fw / 2, fh / 2);
    else if (e.key === "-") zoomAround(s / 1.5, fw / 2, fh / 2);
    else return;
    e.preventDefault();
  });
  stage.addEventListener("wheel", (e) => {
    if (!e.ctrlKey || !cur) return; // pinch on a trackpad arrives as ctrl + wheel
    e.preventDefault();
    const r = fig.getBoundingClientRect();
    zoomAround(s * Math.exp(-e.deltaY / 200), e.clientX - r.left, e.clientY - r.top);
  }, { passive: false });

  // pointers: one drags (pans when there is more picture than window, else a swipe changes picture), two pinch.
  // A tap: with a mouse it zooms (on the picture) or closes (outside); on touch a double tap zooms, a tap outside closes.
  const pts = new Map<number, { x: number; y: number }>();
  let down: { x: number; y: number; tx: number; ty: number } | null = null, moved = false;
  let pinch: { d: number; s: number; mx: number; my: number } | null = null, lastTap = { t: 0, x: 0, y: 0 };
  const rel = (x: number, y: number) => { const r = fig.getBoundingClientRect(); return { x: x - r.left, y: y - r.top, inside: x >= r.left && x <= r.right && y >= r.top && y <= r.bottom }; };
  const two = () => { const [a, b] = [...pts.values()]; return { d: Math.hypot(a.x - b.x, a.y - b.y), mx: (a.x + b.x) / 2, my: (a.y + b.y) / 2 }; };
  stage.addEventListener("pointerdown", (e) => {
    if (e.button !== 0 || (e.target as HTMLElement).closest(".lb-hint")) return;
    pts.set(e.pointerId, { x: e.clientX, y: e.clientY });
    stage.setPointerCapture(e.pointerId);
    if (pts.size === 2) {
      const t = two(), p = rel(t.mx, t.my);
      pinch = { d: t.d, s, mx: p.x, my: p.y }; down = null; moved = true;
    } else if (pts.size === 1) { down = { x: e.clientX, y: e.clientY, tx, ty }; moved = false; }
    hint.hidden = true;
  });
  stage.addEventListener("pointermove", (e) => {
    if (!pts.has(e.pointerId)) return;
    pts.set(e.pointerId, { x: e.clientX, y: e.clientY });
    if (pinch && pts.size >= 2) {
      const t = two(), p = rel(t.mx, t.my);
      // keep the picture point under the fingers' first midpoint under their current midpoint
      const to = Math.min(MAX, Math.max(1, pinch.s * (t.d / pinch.d)));
      const cx = (pinch.mx - tx) / s, cy = (pinch.my - ty) / s;
      s = to; tx = p.x - cx * s; ty = p.y - cy * s; pinch.mx = p.x; pinch.my = p.y;
      dlg.classList.add("drag");
      apply();
      return;
    }
    if (!down) return;
    const dx = e.clientX - down.x, dy = e.clientY - down.y;
    if (Math.hypot(dx, dy) > 6) moved = true;
    if (moved && pannable()) { dlg.classList.add("drag"); tx = down.tx + dx; ty = down.ty + dy; apply(); }
  });
  const end = (e: PointerEvent) => {
    if (!pts.has(e.pointerId)) return;
    pts.delete(e.pointerId);
    if (pinch) {
      if (pts.size < 2) { pinch = null; resize(); dlg.classList.remove("drag"); }
      if (pts.size === 1) { const [p] = [...pts.values()]; down = { x: p.x, y: p.y, tx, ty }; moved = true; }
      return;
    }
    if (!down || e.type === "pointercancel") { down = null; return; }
    const dx = e.clientX - down.x, dy = e.clientY - down.y, wasPannable = pannable();
    down = null;
    dlg.classList.remove("drag");
    if (moved) {
      if (!wasPannable && items.length > 1 && Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy)) show(dx < 0 ? i + 1 : i - 1);
      return;
    }
    const p = rel(e.clientX, e.clientY);
    if (e.pointerType === "mouse") { if (p.inside) toggleZoom(p.x, p.y); else close(); return; }
    const now = performance.now();
    if (now - lastTap.t < 320 && Math.hypot(e.clientX - lastTap.x, e.clientY - lastTap.y) < 30) {
      lastTap.t = 0;
      if (p.inside) toggleZoom(p.x, p.y);
      return;
    }
    lastTap = { t: now, x: e.clientX, y: e.clientY };
    if (!p.inside) window.setTimeout(() => { if (lastTap.t === now) close(); }, 330);
  };
  stage.addEventListener("pointerup", end);
  stage.addEventListener("pointercancel", end);
}
