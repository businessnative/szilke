# -*- coding: utf-8 -*-
import os, re, sys
from html.parser import HTMLParser
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "out")
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.hrefs=[]; s.srcs=[]; s.ids=set(); s.h1=0; s.text=[]; s.skip=0; s.imgs=[]
    def handle_starttag(s, t, a):
        a = dict(a)
        if t in ("script","style"): s.skip += 1
        if "id" in a: s.ids.add(a["id"])
        if t == "a" and "href" in a: s.hrefs.append(a["href"])
        if t in ("img","script") and a.get("src"): s.srcs.append(a["src"])
        if t == "link" and a.get("href"): s.srcs.append(a["href"])
        if t == "image" and a.get("href"): s.srcs.append(a["href"])
        if t == "img": s.imgs.append(a)
        if t == "h1": s.h1 += 1
    def handle_endtag(s, t):
        if t in ("script","style"): s.skip -= 1
    def handle_data(s, d):
        if not s.skip and d.strip(): s.text.append(d.strip())
ok = True
BANNED = []  # regexek, amelyek nem kerülhetnek a kimenetbe
for site in sorted(d for d in os.listdir(OUT) if os.path.isdir(os.path.join(OUT, d))):
    root = os.path.join(OUT, site); pages = {}
    for dp, _, fs in os.walk(root):
        for f in fs:
            if f.endswith(".html"):
                p = P(); p.feed(open(os.path.join(dp, f), encoding="utf-8").read()); pages[os.path.relpath(os.path.join(dp, f), root)] = p
    for path, p in pages.items():
        base = os.path.dirname(path)
        if p.h1 != 1: print(site, path, "H1 darab:", p.h1); ok = False
        for im in p.imgs:
            if not im.get("alt") or not im.get("width"): print(site, path, "img alt/width hiányzik", im); ok = False
        for h in p.hrefs + p.srcs:
            if h.startswith(("http", "mailto:", "tel:")): print(site, path, "külső hivatkozás:", h); continue
            f, _, frag = h.partition("#")
            tgt = os.path.normpath(os.path.join(base, f)) if f else path
            if not os.path.exists(os.path.join(root, tgt)): print(site, path, "TÖRÖTT:", h); ok = False
            elif frag and tgt in pages and frag not in pages[tgt].ids: print(site, path, "HIÁNYZÓ HORGONY:", h); ok = False
    full = "\n".join(" ".join(p.text) for p in pages.values())
    print(site, "| oldalak:", len(pages), "| felkiáltójel:", full.count("!"))
    # tiltott szavak: egy sem lehet a kimenetben (szöveg, kód, megjegyzés)
    raw = ""
    for dp, _, fs in os.walk(root):
        for f in fs:
            if f.endswith((".html", ".css", ".js", ".txt", ".svg")):
                raw += open(os.path.join(dp, f), encoding="utf-8", errors="ignore").read()
    for w in BANNED:
        n = len(re.findall(w, raw, re.I))
        if n: print("  TILTOTT:", w, n); ok = False
print("MINDEN RENDBEN" if ok else "VAN HIBA")
if len(sys.argv) > 1:
    p = pages  # utolsó site szövege fájlba
    open(sys.argv[1], "w", encoding="utf-8").write("\n\n".join(f"### {k}\n" + "\n".join(v.text) for k, v in sorted(pages.items())))
