import sys, asyncio
from playwright.async_api import async_playwright
src,out,tab=sys.argv[1:4]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        pg=await b.new_page(viewport={"width":1200,"height":900})
        await pg.goto("file://"+src,wait_until="load")
        await pg.wait_for_timeout(500)
        await pg.click(f"#t-{tab}")
        await pg.wait_for_timeout(500)
        await pg.evaluate("document.querySelectorAll('img[loading=lazy]').forEach(i=>i.loading='eager')")
        await pg.wait_for_timeout(1500)
        await pg.locator(f"#p-{tab}").screenshot(path=out)
        await b.close()
asyncio.run(main())
