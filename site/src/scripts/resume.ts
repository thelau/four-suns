// "Carry on where you stopped", for reading on the way to school or work. Kept only in this browser (no account): the
// last topic read in each civilisation and how far down it the reader got. Storage can be missing or blocked; then
// nothing is shown.
const KEY = (wid: string) => `fs:last:${wid}`;
const get = (k: string) => { try { return JSON.parse(localStorage.getItem(k) || "null"); } catch { return null; } };
const put = (k: string, v: unknown) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch { /* private mode */ } };

/** on a topic page: remember the place, and go back to it when opened from a "carry on" link (#resume) */
export function trackReading(wid: string, title: string) {
  const url = location.pathname;
  const last = get(KEY(wid));
  if (location.hash === "#resume" && last?.url === url && last.y > 0) {
    history.replaceState(null, "", url);
    requestAnimationFrame(() => scrollTo({ top: last.y * (document.documentElement.scrollHeight - innerHeight), behavior: "instant" as ScrollBehavior }));
  }
  let t = 0;
  const save = () => {
    const max = document.documentElement.scrollHeight - innerHeight;
    const y = max > 0 ? Math.min(1, Math.max(0, scrollY / max)) : 0;
    put(KEY(wid), { url, title, y: +y.toFixed(4), at: Date.now() });
  };
  addEventListener("scroll", () => { clearTimeout(t); t = window.setTimeout(save, 400); }, { passive: true });
  addEventListener("pagehide", save);
  save();
}

/** on contents pages and the home page: fill every [data-resume=wid] slot with a "carry on" link */
export function showResume() {
  for (const el of document.querySelectorAll<HTMLElement>("[data-resume]")) {
    const last = get(KEY(el.dataset.resume!));
    if (!last?.url || !last.title) continue;
    const pct = Math.round((last.y || 0) * 100);
    const a = document.createElement("a");
    a.href = `${last.url}#resume`;
    a.className = "resume";
    a.innerHTML = `<span class="eyebrow">Carry on</span><b></b><span class="pc"></span>`;
    a.querySelector("b")!.textContent = last.title;
    a.querySelector(".pc")!.textContent = pct >= 97 ? "finished · the next topic waits" : pct < 3 ? "opened, not started" : `${pct}% read`;
    el.replaceChildren(a);
    el.hidden = false;
  }
}
