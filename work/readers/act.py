#!/usr/bin/env python3
"""Do things on a page like a visitor and screenshot the result.
usage: <venv python> work/readers/act.py <url> <out.png> <width> <height> [action ...]
actions, in order: click:<css or text=Visible text>  type:<css>=<text>  press:<Key>  scroll:<px>  wait:<ms>  full (whole-page shot)
prints the final URL and the visible text near the top of the viewport (first 600 chars)."""
import sys, asyncio
from playwright.async_api import async_playwright
url, out, W, H, *acts = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), *sys.argv[5:]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": W, "height": H}, is_mobile=W < 700, has_touch=W < 700)
        await pg.goto(url, wait_until="networkidle")
        full = False
        for a in acts:
            k, _, v = a.partition(":")
            if k == "click": await pg.locator(v).first.click(timeout=5000)
            elif k == "type": sel, _, t = v.partition("="); await pg.locator(sel).first.fill(t)
            elif k == "press": await pg.keyboard.press(v)
            elif k == "scroll": await pg.evaluate(f"scrollBy(0,{int(v)})")
            elif k == "wait": await pg.wait_for_timeout(int(v))
            elif k == "full": full = True
            await pg.wait_for_timeout(350)
        await pg.screenshot(path=out, full_page=full)
        print(pg.url)
        print((await pg.evaluate("document.body.innerText"))[:600])
        await b.close()
asyncio.run(main())
