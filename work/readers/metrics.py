#!/usr/bin/env python3
"""Phone pacing metrics per topic page: total words, pictures, longest stretch with no picture on screen (in screens),
share of screens with no picture, words before the first picture. usage: <venv python> work/readers/metrics.py <wid>"""
import sys, json, asyncio, urllib.request
from playwright.async_api import async_playwright
wid = sys.argv[1]; B = "http://localhost:4321"
w = json.load(urllib.request.urlopen(f"{B}/api/v1/worlds/{wid}.json"))
ids = [s["id"] for c in w["chapters"] for s in c["sections"]]
JS = """() => { const main = document.querySelector('main') || document.body; const H = innerHeight;
  const pics = [...main.querySelectorAll('img')].filter(i => i.getBoundingClientRect().width > 160).map(i => { const r = i.getBoundingClientRect(); return [r.top + scrollY, r.bottom + scrollY]; });
  const blocks = [...main.querySelectorAll('p, li, dd, h2, h3, figcaption')].filter(e => e.offsetParent && !e.closest('nav, aside.drail, .rail, header.site, footer'));
  const total = document.documentElement.scrollHeight; let words = 0, first = null; const wb = [];
  for (const b of blocks) { if (b.querySelector('p, li, dd')) continue; const r = b.getBoundingClientRect(); const y = r.top + scrollY; const n = (b.innerText || '').trim().split(/\\s+/).filter(Boolean).length; words += n; wb.push([y, n]); }
  const firstPic = pics.length ? Math.min(...pics.map(p => p[0])) : total; first = wb.filter(([y]) => y < firstPic).reduce((a, [, n]) => a + n, 0);
  // screens (85% swipes) with no picture visible; longest run
  let y = 0, run = 0, best = 0, empty = 0, k = 0;
  while (y < total) { const vis = pics.some(([a, b]) => b > y + 40 && a < y + H - 40); k++; if (!vis) { empty++; run++; best = Math.max(best, run); } else run = 0; y += H * 0.85; }
  return { words, pictures: pics.length, screens: k, empty_screens: empty, longest_no_picture_run: best, words_before_first_picture: first }; }"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={"width": 390, "height": 844}, is_mobile=True)
        rows = []
        for s in ids:
            await pg.goto(f"{B}/{wid}/{s}/", wait_until="domcontentloaded"); await pg.wait_for_timeout(150)
            r = await pg.evaluate(JS); r["topic"] = s; rows.append(r)
        json.dump(rows, open(f"work/readers/metrics_{wid}.json", "w"), indent=1)
        print(f"{'topic':14}{'words':>6}{'pics':>5}{'scr':>5}{'empty':>6}{'run':>5}{'w<pic1':>7}")
        for r in rows: print(f"{r['topic']:14}{r['words']:>6}{r['pictures']:>5}{r['screens']:>5}{r['empty_screens']:>6}{r['longest_no_picture_run']:>5}{r['words_before_first_picture']:>7}")
        await b.close()
asyncio.run(main())
