# -*- coding: utf-8 -*-
"""Automatikus ellenőrzés: túlcsordulás, konzolhibák, kontraszt (WCAG AA), mobil menü, űrlap."""
import sys, os, asyncio
from playwright.async_api import async_playwright

PAGES = ["index.html", "kurzusok.html", "egy-edeny-utja.html", "a-muhely.html", "arak.html", "gyik.html", "agyagnaplo.html",
         "agyagnaplo/miert-reped-meg.html", "jelentkezes.html", "impresszum.html", "adatkezeles.html", "404.html"]
CONTRAST_JS = r"""
() => {
  const lum = c => { const a = c.map(v => { v/=255; return v<=.03928? v/12.92 : Math.pow((v+.055)/1.055,2.4)}); return .2126*a[0]+.7152*a[1]+.0722*a[2]; };
  const parse = s => { const m = s.match(/rgba?\(([^)]+)\)/); if(!m) return null; const p = m[1].split(',').map(parseFloat); return {rgb:p.slice(0,3), a: p.length>3? p[3]:1}; };
  const bgOf = el => { let e = el; while (e) { const cs = getComputedStyle(e); const c = parse(cs.backgroundColor); if (c && c.a > .95) return c.rgb; if (cs.backgroundImage !== 'none' && e !== document.body) return null; e = e.parentElement; } return [255,255,255]; };
  const out = []; const seen = new Set();
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  while (w.nextNode()) {
    const n = w.currentNode; if (!n.textContent.trim()) continue; const el = n.parentElement;
    if (el.closest('script,style,[hidden],.sr-only,.skip,svg')) continue;
    const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.display === 'none') continue;
    const r = el.getBoundingClientRect(); if (!r.width) continue;
    const fg = parse(cs.color); const bg = bgOf(el); if (!fg || !bg) continue;
    const l1 = lum(fg.rgb), l2 = lum(bg); const cr = (Math.max(l1,l2)+.05)/(Math.min(l1,l2)+.05);
    const px = parseFloat(cs.fontSize); const bold = parseInt(cs.fontWeight) >= 600; const large = px >= 24 || (px >= 18.66 && bold);
    if (cr < (large ? 3 : 4.5)) { const k = cs.color + bg + el.className; if (!seen.has(k)) { seen.add(k); out.push(`${cr.toFixed(2)} ${cs.color} / rgb(${bg}) <${el.tagName.toLowerCase()} class="${el.className}"> "${n.textContent.trim().slice(0,40)}"`); } }
  }
  return out;
}"""

async def main(folder):
    base = folder if folder.startswith("http") else f"file://{folder}"  # http-n a betű-előtöltés is ellenőrizhető
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ.get("CHROME", "/usr/bin/google-chrome"), args=["--no-sandbox"])
        problems = 0
        for w in (360, 375, 768, 1024, 1280, 1440, 1920):
            ctx = await b.new_context(viewport={"width": w, "height": 900})
            pg = await ctx.new_page(); errs = []
            pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
            pg.on("pageerror", lambda e: errs.append(str(e)))
            pg.on("requestfailed", lambda r: errs.append("FAILED " + r.url))
            for name in PAGES:
                await pg.goto(f"{base}/{name}"); await pg.wait_for_timeout(120)
                sw = await pg.evaluate("document.documentElement.scrollWidth")
                if sw > w + 1: print(f"  TÚLCSORDULÁS {name} @{w}: {sw}"); problems += 1
                if w in (375, 1280):
                    await pg.wait_for_timeout(1500)
                    for line in await pg.evaluate(CONTRAST_JS): print(f"  KONTRASZT {name} @{w}: {line}"); problems += 1
            if errs: print(f"  HIBÁK @{w}:", errs[:5]); problems += 1
            await ctx.close()
        # mobil menü + űrlap + GYIK
        ctx = await b.new_context(viewport={"width": 375, "height": 760}); pg = await ctx.new_page()
        await pg.goto(f"{base}/index.html"); await pg.click(".nav-toggle"); await pg.wait_for_timeout(400)
        exp = await pg.get_attribute(".nav-toggle", "aria-expanded"); vis = await pg.is_visible("#fomenu a[href='kurzusok.html']")
        await pg.screenshot(path=f"/tmp/menu-{folder.split('/')[-1]}.png")
        for line in await pg.evaluate(CONTRAST_JS): print("  KONTRASZT menü:", line); problems += 1
        await pg.keyboard.press("Escape"); await pg.wait_for_timeout(300)
        exp2 = await pg.get_attribute(".nav-toggle", "aria-expanded")
        print(f"  menü: nyitva={exp}/{vis}, Esc után={exp2}")
        await pg.goto(f"{base}/jelentkezes.html"); await pg.click("#jelentkezes-urlap button[type=submit]"); await pg.wait_for_timeout(1800)  # a belépő animáció végéig
        e1 = await pg.is_visible("#e-nev"); foc = await pg.evaluate("document.activeElement.id")
        for line in await pg.evaluate(CONTRAST_JS): print("  KONTRASZT űrlaphiba:", line); problems += 1
        await pg.fill("#f-nev", "Teszt Elek"); await pg.fill("#f-email", "teszt@example.hu"); await pg.check("#f-adat")
        await pg.click("#jelentkezes-urlap button[type=submit]"); await pg.wait_for_timeout(200)
        done = await pg.is_visible("#urlap-kesz")
        print(f"  űrlap: hibaüzenet={e1}, fókusz={foc}, kész-állapot={done}")
        await pg.goto(f"{base}/gyik.html"); await pg.click(".qa summary >> nth=0"); await pg.wait_for_timeout(350)
        for line in await pg.evaluate(CONTRAST_JS): print("  KONTRASZT nyitott GYIK:", line); problems += 1
        print(f"  GYIK nyitható: {await pg.is_visible('.qa[open] .qa-body')}")
        # csökkentett mozgás
        ctx2 = await b.new_context(viewport={"width": 1280, "height": 800}, reduced_motion="reduce"); p2 = await ctx2.new_page()
        await p2.goto(f"{base}/index.html"); await p2.wait_for_timeout(300)
        run = await p2.evaluate("document.getAnimations().filter(a => a.playState === 'running' && a.effect.getComputedTiming().duration > 50).length")
        print(f"  csökkentett mozgás: futó animációk száma = {run}")
        await b.close(); print("  problémák:", problems)

asyncio.run(main(sys.argv[1]))
