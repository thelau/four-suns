// Share buttons ([data-share] = a site path): the phone's share sheet where there is one, else the link is copied to the
// clipboard. Either way a short note says what happened ("Link copied"); the raw link is never printed on the page.
let toast: HTMLElement | null = null, timer = 0;
function say(text: string, near: HTMLElement) {
  if (!toast) {
    toast = document.createElement("p");
    toast.className = "toast";
    toast.setAttribute("role", "status");
    toast.setAttribute("aria-live", "polite");
    document.body.append(toast);
  }
  // inside an open dialog (the viewer), the note goes into the dialog so it shows above it
  const host = near.closest("dialog[open]") || document.body;
  if (toast.parentElement !== host) host.append(toast);
  toast.textContent = text;
  toast.classList.add("on");
  clearTimeout(timer);
  timer = window.setTimeout(() => toast?.classList.remove("on"), 2200);
}
/** copy text: the async clipboard where allowed, else a hidden field and the copy command */
async function copy(text: string) {
  try { await navigator.clipboard.writeText(text); return true; } catch {}
  const ta = document.createElement("textarea");
  ta.value = text; ta.setAttribute("readonly", ""); ta.style.cssText = "position:fixed;top:0;left:0;opacity:0;pointer-events:none";
  document.body.append(ta);
  ta.select(); ta.setSelectionRange(0, text.length);
  let ok = false;
  try { ok = document.execCommand("copy"); } catch {}
  ta.remove();
  return ok;
}
export function initShare() {
  if ((window as any).__fsShare) return;
  (window as any).__fsShare = true;
  document.addEventListener("click", async (e) => {
    const b = (e.target as HTMLElement).closest<HTMLButtonElement>("[data-share]");
    if (!b) return;
    e.preventDefault();
    const url = new URL(b.dataset.share!, location.href).href, title = b.dataset.shareTitle || document.title;
    // the system share sheet on phones and tablets (desktop browsers copy: their share dialogs are rarely what people want)
    if (navigator.share && matchMedia("(pointer: coarse)").matches) {
      try { await navigator.share({ title, url }); return; }
      catch (err) { if ((err as DOMException).name === "AbortError") return; }
    }
    say((await copy(url)) ? "Link copied" : "Copy failed: long-press the address bar to copy the link", b);
  });
}
