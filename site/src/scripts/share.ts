// Share buttons ([data-share] = a site path): the phone's share sheet where there is one, else copy the link. The button
// always says what happened.
export function initShare() {
  if ((window as any).__fsShare) return;
  (window as any).__fsShare = true;
  document.addEventListener("click", async (e) => {
    const b = (e.target as HTMLElement).closest<HTMLButtonElement>("[data-share]");
    if (!b) return;
    const url = new URL(b.dataset.share!, location.href).href, title = b.dataset.shareTitle || document.title;
    const label = b.textContent;
    const say = (t: string) => { b.textContent = t; setTimeout(() => (b.textContent = label), 1600); };
    if (navigator.share) {
      try { await navigator.share({ title, url }); say("Shared"); return; }
      catch (err) { if ((err as DOMException).name === "AbortError") return; }
    }
    try { await navigator.clipboard.writeText(`${title}\n${url}`); say("Link copied"); }
    catch { say(url.replace(/^https?:\/\//, "")); }
  });
}
