import sys, os, asyncio
from playwright.async_api import async_playwright
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "out", "szilke"); SP = sys.argv[1]
pages = sys.argv[3].split(",") if len(sys.argv) > 3 else ["index.html"]
widths = [int(w) for w in sys.argv[2].split(",")]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ["CHROME"])
        for w in widths:
            pg = await b.new_page(viewport={"width": w, "height": 900 if w > 800 else 844})
            for name in pages:
                await pg.goto(f"file://{OUT}/{name}"); await pg.wait_for_timeout(2600)
                await pg.screenshot(path=f"{SP}/shots/{name.replace('/','_')}-{w}-top.png")
                h = await pg.evaluate("document.documentElement.scrollHeight")
                for y in range(0, h, 300):
                    await pg.evaluate(f"window.scrollTo(0,{y})"); await pg.wait_for_timeout(110)
                await pg.wait_for_timeout(1800); await pg.evaluate("window.scrollTo(0,0)"); await pg.wait_for_timeout(300)
                await pg.screenshot(path=f"{SP}/shots/{name.replace('/','_')}-{w}-full.png", full_page=True)
        await b.close()
asyncio.run(main())
