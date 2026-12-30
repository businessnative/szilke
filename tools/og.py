# -*- coding: utf-8 -*-
"""OG-kép (1200×630) és apple-touch-icon (180×180) a kész oldal betűivel és fotójával. Futtatás a build után:
CHROME=... python3 tools/og.py  →  src/static/og.png, src/static/apple-touch-icon.png"""
import os, sys, asyncio
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src"))
import build
from playwright.async_api import async_playwright
OUT, ST = build.OUT, os.path.join(build.SRC, "static")
CSS = open(os.path.join(OUT, "assets/css/site.css"), encoding="utf-8").read().replace("../fonts/", f"file://{OUT}/assets/fonts/").replace("../img/", f"file://{OUT}/assets/img/")
OG = f"""<!doctype html><html lang="hu"><head><meta charset="utf-8"><style>{CSS}
body{{width:1200px;height:630px;margin:0;overflow:hidden;background:var(--bisque) url(file://{OUT}/assets/img/speckle.svg)}} body::after{{display:none}}
.og{{position:relative;height:630px;display:grid;grid-template-columns:1fr 380px;gap:48px;padding:64px 72px;align-items:center;overflow:hidden}}
.og h1{{font-size:64px;white-space:nowrap;font-weight:300;line-height:1;letter-spacing:-.025em}} .og h1 em{{font-weight:400}} .og h1 em{{color:var(--terra-deep)}}
.og p{{margin-top:28px;font-size:24px;color:var(--muted);max-width:30ch}}
.og .photo{{height:500px;border-radius:999px 999px 14px 14px}}
.og .logo{{position:absolute;left:72px;top:52px}}
.og .rings{{position:absolute;right:-120px;top:50%;width:640px;translate:0 -50%;animation:none}} .og .rings circle{{animation:none}}
</style></head><body><div class="og">{build.logo()}
<div><h1>Formáld&nbsp;meg<br><em>az&nbsp;első bögrédet.</em></h1><p>Korongozás és kézi formázás kis csoportokban, Budapest belvárosában.</p></div>
<div style="position:relative"><svg class="rings" viewBox="0 0 600 600" fill="none"><g><circle cx="300" cy="300" r="296"/><circle cx="300" cy="300" r="246"/><circle cx="300" cy="300" r="196"/><circle cx="300" cy="300" r="146"/></g></svg>
<figure class="photo"><img src="file://{OUT}/assets/img/hero.jpg" alt=""></figure></div></div></body></html>"""
ICON = f"""<!doctype html><html><body style="margin:0;width:180px;height:180px">{build.FAVICON.replace('<svg ', '<svg width="180" height="180" ')}</body></html>"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ.get("CHROME"))
        pg = await b.new_page(viewport={"width": 1200, "height": 630})
        tmp = os.path.join(OUT, "_og.html"); open(tmp, "w", encoding="utf-8").write(OG)
        await pg.goto("file://" + tmp); await pg.wait_for_timeout(800); os.remove(tmp)
        await pg.screenshot(path=os.path.join(ST, "og.png"))
        pg2 = await b.new_page(viewport={"width": 180, "height": 180})
        await pg2.set_content(ICON); await pg2.screenshot(path=os.path.join(ST, "apple-touch-icon.png"), omit_background=True)
        await b.close()
asyncio.run(main())
print("kész: og.png, apple-touch-icon.png")
