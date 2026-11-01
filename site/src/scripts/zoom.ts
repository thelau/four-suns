// Figure page viewer: click or + to zoom, drag to pan, pinch / ctrl-scroll, arrow keys, 0 to fit, and "zoom to panel"
// from the cell index. Transform-only (no layout changes); the 2880 px derivative is requested on first zoom.
export function initZoom() {
  const vp = document.querySelector<HTMLElement>("[data-viewport]");
  const canvas = vp?.querySelector<HTMLElement>("[data-canvas]");
  if (!vp || !canvas) return;
  const root = vp.closest<HTMLElement>("[data-zoomroot]")!;
  const rows = Number(root.dataset.rows || 1), cols = Number(root.dataset.cols || 1);
  const label = document.querySelector<HTMLElement>("[data-zoomlabel]");
  const bOut = document.querySelector<HTMLButtonElement>('[data-zoom="out"]');
  const bIn = document.querySelector<HTMLButtonElement>('[data-zoom="in"]');
  const bFit = document.querySelector<HTMLButtonElement>('[data-zoom="fit"]');
  const bFs = document.querySelector<HTMLButtonElement>("[data-fullscreen]");
  const stage = root.closest<HTMLElement>(".stage") || root;
  const MAX = 6;
  let s = 1, tx = 0, ty = 0, upgraded = false;

  const size = () => ({ w: vp.clientWidth, h: vp.clientHeight });
  const clamp = () => {
    const { w, h } = size();
    tx = Math.min(0, Math.max(w - w * s, tx));
    ty = Math.min(0, Math.max(h - h * s, ty));
  };
  const apply = (animate = false) => {
    vp.classList.toggle("anim", animate);
    clamp();
    canvas.style.transform = s === 1 ? "" : `translate(${tx}px, ${ty}px) scale(${s})`;
    vp.classList.toggle("zoomed", s > 1);
    if (label) label.textContent = `${Math.round(s * 100)}%`;
    if (bOut) bOut.disabled = s <= 1;
    if (bFit) bFit.disabled = s <= 1;
    if (bIn) bIn.disabled = s >= MAX;
    if (s > 1.05 && !upgraded) {
      upgraded = true; // ask for the largest derivative once the image is magnified
      canvas.querySelectorAll<HTMLImageElement | HTMLSourceElement>("source, img").forEach((e) => (e.sizes = "2880px"));
    }
  };
  /** zoom to scale n keeping the point (px, py) in viewport coordinates fixed */
  const zoomAt = (n: number, px: number, py: number, animate = true) => {
    n = Math.min(MAX, Math.max(1, n));
    tx = px - ((px - tx) / s) * n;
    ty = py - ((py - ty) / s) * n;
    s = n;
    apply(animate);
  };
  const centre = () => { const { w, h } = size(); return [w / 2, h / 2] as const; };
  const fit = () => { s = 1; tx = 0; ty = 0; apply(true); };

  // full screen: the browser's own (desktop, Android) or, where an element cannot go full screen (iPhone), the stage
  // fixed over the page; either way the viewport takes the whole screen and pinch / drag work as before
  const isFs = () => stage.classList.contains("is-fs");
  const setFs = (on: boolean) => {
    if (on === isFs()) return;
    const cx = (-tx + vp.clientWidth / 2) / (vp.clientWidth * s), cy = (-ty + vp.clientHeight / 2) / (vp.clientHeight * s);
    stage.classList.toggle("is-fs", on);
    document.documentElement.classList.toggle("zoom-fs", on);
    bFs?.setAttribute("aria-pressed", String(on));
    const lab = bFs?.querySelector("[data-fs-label]");
    if (lab) lab.textContent = on ? "Exit full screen" : "Full screen";
    if (on && stage.requestFullscreen && !document.fullscreenElement) stage.requestFullscreen({ navigationUI: "hide" }).catch(() => {});
    if (!on && document.fullscreenElement) document.exitFullscreen().catch(() => {});
    // keep the same point of the image in the middle once the viewport has its new size
    requestAnimationFrame(() => { const { w, h } = size(); tx = w / 2 - cx * w * s; ty = h / 2 - cy * h * s; apply(false); });
    if (on) vp.focus({ preventScroll: true });
  };
  bFs?.addEventListener("click", () => setFs(!isFs()));
  document.addEventListener("fullscreenchange", () => { if (!document.fullscreenElement && isFs()) setFs(false); });

  bIn?.addEventListener("click", () => zoomAt(s * 1.6, ...centre()));
  bOut?.addEventListener("click", () => zoomAt(s / 1.6, ...centre()));
  bFit?.addEventListener("click", fit);

  // zoom to one panel of the grid
  document.querySelectorAll<HTMLButtonElement>("[data-zoomcell]").forEach((b) =>
    b.addEventListener("click", () => {
      const i = Number(b.dataset.zoomcell) - 1, r = Math.floor(i / cols), c = i % cols;
      const go = () => {
        const { w, h } = size();
        s = Math.min(cols, rows) * 0.98;
        tx = -(c / cols) * w * s + (w - (w / cols) * s) / 2;
        ty = -(r / rows) * h * s + (h - (h / rows) * s) / 2;
        apply(true);
      };
      // on a phone the panel opens full screen (the stage in the page is postcard-sized)
      if (matchMedia("(max-width: 700px)").matches && !isFs()) { setFs(true); requestAnimationFrame(() => requestAnimationFrame(go)); return; }
      go();
      vp.scrollIntoView({ block: "nearest", behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
    })
  );

  // pointer: click to zoom in, drag to pan, two fingers to pinch
  const pts = new Map<number, { x: number; y: number }>();
  let moved = 0, pinch0 = 0, s0 = 1;
  const local = (e: PointerEvent) => { const r = vp.getBoundingClientRect(); return { x: e.clientX - r.left, y: e.clientY - r.top }; };
  vp.addEventListener("pointerdown", (e) => {
    if (e.button !== 0) return;
    pts.set(e.pointerId, local(e));
    moved = 0;
    if (pts.size === 2) { const [a, b] = [...pts.values()]; pinch0 = Math.hypot(a.x - b.x, a.y - b.y); s0 = s; }
    if (s > 1 || pts.size === 2) { vp.setPointerCapture(e.pointerId); vp.classList.add("dragging"); }
  });
  vp.addEventListener("pointermove", (e) => {
    const p = pts.get(e.pointerId);
    if (!p) return;
    const q = local(e);
    if (pts.size === 2) {
      pts.set(e.pointerId, q);
      const [a, b] = [...pts.values()];
      const d = Math.hypot(a.x - b.x, a.y - b.y);
      if (pinch0) zoomAt((s0 * d) / pinch0, (a.x + b.x) / 2, (a.y + b.y) / 2, false);
      moved += 10;
      return;
    }
    const dx = q.x - p.x, dy = q.y - p.y;
    moved += Math.abs(dx) + Math.abs(dy);
    pts.set(e.pointerId, q);
    if (s > 1) { tx += dx; ty += dy; apply(false); e.preventDefault(); }
  });
  const end = (e: PointerEvent) => {
    const p = pts.get(e.pointerId);
    pts.delete(e.pointerId);
    vp.classList.remove("dragging");
    if (pts.size < 2) pinch0 = 0;
    if (p && moved < 6 && e.type === "pointerup" && s === 1 && e.pointerType === "mouse") zoomAt(2.5, p.x, p.y);
  };
  vp.addEventListener("pointerup", end);
  vp.addEventListener("pointercancel", end);
  // touch: a tap zooms in (double-tap is the browser's), handled through click
  vp.addEventListener("click", (e) => {
    if ((e as PointerEvent).pointerType === "touch" && s === 1 && moved < 6) { const r = vp.getBoundingClientRect(); zoomAt(2.5, e.clientX - r.left, e.clientY - r.top); }
  });

  // wheel: pinch on a trackpad (ctrl) or ctrl-scroll zooms; when zoomed, plain scroll pans
  vp.addEventListener("wheel", (e) => {
    const r = vp.getBoundingClientRect();
    if (e.ctrlKey || e.metaKey) { e.preventDefault(); zoomAt(s * Math.exp(-e.deltaY * 0.01), e.clientX - r.left, e.clientY - r.top, false); }
    else if (s > 1) { e.preventDefault(); tx -= e.deltaX; ty -= e.deltaY; apply(false); }
  }, { passive: false });

  // keyboard on the viewport
  vp.addEventListener("keydown", (e) => {
    const step = 60;
    if (e.key === "+" || e.key === "=") { e.preventDefault(); zoomAt(s * 1.6, ...centre()); }
    else if (e.key === "-" || e.key === "_") { e.preventDefault(); zoomAt(s / 1.6, ...centre()); }
    else if (e.key === "0" || (e.key === "Escape" && s > 1)) { e.preventDefault(); fit(); }
    else if (e.key === "Escape" && isFs()) { e.preventDefault(); setFs(false); }
    else if (e.key === "f" || e.key === "F") { e.preventDefault(); setFs(!isFs()); }
    else if (s > 1 && e.key.startsWith("Arrow")) {
      e.preventDefault();
      if (e.key === "ArrowLeft") tx += step; if (e.key === "ArrowRight") tx -= step;
      if (e.key === "ArrowUp") ty += step; if (e.key === "ArrowDown") ty -= step;
      apply(true);
    }
  });
  addEventListener("resize", () => apply(false));
}
