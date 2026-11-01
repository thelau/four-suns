#!/usr/bin/env python3
"""Phone reading helper for simulated readers: cuts a page into screens as a phone shows them.
usage: <venv python> work/readers/shoot.py <url> <outdir> [width height]
writes <outdir>/s01.png, s02.png ... (one per screen, 390x844 by default, scrolled like a thumb would, 85% per swipe)
and <outdir>/screens.json: per screen the visible text, word count and how many pictures are visible."""
import sys, json, os, asyncio
from playwright.async_api import async_playwright
url, out = sys.argv[1], sys.argv[2]
W, H = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (390, 844)
os.makedirs(out, exist_ok=True)
JS = """(h) => { const top = scrollY, bot = top + h, out = { words: 0, text: [], pictures: 0 };
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let n; while ((n = w.nextNode())) { const el = n.parentElement; if (!el || !el.offsetParent) continue;
    const r = el.getBoundingClientRect(); if (r.bottom < 0 || r.top > h) continue;
    const t = n.textContent.trim(); if (t) { out.text.push(t); out.words += t.split(/\\s+/).length; } }
  for (const i of document.querySelectorAll('img')) { const r = i.getBoundingClientRect(); if (r.bottom > 40 && r.top < h - 40 && r.width > 120) out.pictures++; }
  out.text = out.text.join(' ').slice(0, 4000); return out; }"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1, is_mobile=W < 700, has_touch=W < 700)
        await pg.goto(url, wait_until="networkidle")
        await pg.evaluate("document.querySelectorAll('img[loading=lazy]').forEach(i=>i.loading='eager')")
        await pg.wait_for_timeout(800)
        total = await pg.evaluate("document.documentElement.scrollHeight")
        y, k, screens = 0, 1, []
        while True:
            await pg.evaluate(f"window.scrollTo(0,{y})"); await pg.wait_for_timeout(250)
            await pg.screenshot(path=f"{out}/s{k:02d}.png")
            info = await pg.evaluate(JS, H); info["screen"] = k; screens.append(info)
            if y + H >= total or k >= 80: break
            y += int(H * 0.85); k += 1
        json.dump({"url": url, "viewport": [W, H], "screens": screens}, open(f"{out}/screens.json", "w"), ensure_ascii=False, indent=1)
        print(f"{url}: {k} screens -> {out}")
        await b.close()
asyncio.run(main())
