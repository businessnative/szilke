# -*- coding: utf-8 -*-
"""Szilke Kerámiaműhely – statikus oldalgenerátor (bemutatóoldal, kitalált vállalkozás).

Futtatás: python3 src/build.py  →  out/szilke/
Külső függőség nincs. A szöveg a content.py-ban, a látvány a tokens.css + base.css + site.css-ben,
a mozgás a site.js-ben van.

Vezérmotívum: a profilvonal. Egy edény sziluettje, amely mindenhol megrajzolódik: a nyitóképen a
korong körei, a görgetett jelenetben a bögre elkészülése a gyúrástól a mázas égetésig, az oldalfejekben
oldalanként más edény. A vonalak pathLength="1" értékkel készülnek, így a megrajzolásuk egyformán vezérelhető."""
import os, re, shutil, html, json, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import content as C

SRC = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(SRC)
OUT = os.path.join(ROOT, "out", "szilke")
FONTS = [("Fraunces", "fraunces", [(300, "normal"), (400, "normal"), (400, "italic")]),
         ("Figtree", "figtree", [(400, "normal"), (500, "normal"), (600, "normal")])]
THEME = "#F3ECE2"
e = html.escape
_SVG = 'aria-hidden="true" focusable="false"'


def paras(items):
    return "\n".join(f"<p>{t}</p>" for t in items)


def rise(text):
    """Címsor sor-maszkkal: a szöveg alulról úszik be."""
    return f'<span class="rl"><span class="rl-in">{text}</span></span>'


def stroke(cls, d, extra=""):
    return f'<path class="stk stk--{cls}" pathLength="1" d="{d}"{extra}/>'


# ---------- jelek ----------
POT = ("M10.5 7.5c0 2-.7 3.1-2.3 4.5C5.6 14.2 4.6 16.6 4.9 19.4c.5 4.2 3.7 7.1 7.7 7.1h6.8c4 0 7.2-2.9 7.7-7.1"
       ".3-2.8-.7-5.2-3.3-7.4-1.6-1.4-2.3-2.5-2.3-4.5M9 7.5h14M13 28.6h6M26.4 12.6c2.4-.9 4.4 1 3.4 3.3-.4.9-1.3 1.5-2.4 1.7")
GLAZE = "M5.4 16.2c2.6 1.3 4.2.3 5.8 1.2 1.5.8 2.8 1.4 4.8.4s3.4-1 4.9-.2c1.6.9 3.3 1 5.7-1.3"


def logo(cls=""):
    """Embléma: a szilke (hasas, füles kis fazék) profilja mázcsíkkal, alatta a név. A szöveg valódi szöveg, nem kép."""
    return (f'<span class="logo {cls}"><svg class="logo-pot" viewBox="0 0 32 32" width="32" height="32" fill="none" {_SVG}>'
            f'<path class="logo-body" d="{POT}"/><path class="logo-glaze" d="{GLAZE}"/></svg>'
            f'<span class="logo-word">Szilke</span><span class="logo-sub">kerámiaműhely</span></span>')


def mark(cls=""):
    """Kis jel: egy tál profilja; megjelenéskor megrajzolódik."""
    return (f'<svg class="mark {cls}" viewBox="0 0 40 22" width="40" height="22" fill="none" {_SVG}>'
            + stroke("ink", "M6 6c0 8 6 13 14 13s14-5 14-13") + stroke("terra", "M3 6h34")
            + stroke("glaze", "M15 19v2.2h10V19") + "</svg>")


# nagyobb rajzok: (viewBox, tartalom)
ART = {
    # nyitókép: a korong körei a fotó mögött, és egy profilvonal, amely a boltív eltolt keretét rajzolja
    "hero": ("0 0 400 500",
             stroke("terra", "M-16 520V196C-16 82 76-10 190-10S396 82 396 196V340")
             + stroke("glaze", "M412 360V520H230", ' data-late=""')),
    # záró felhívás: nagy tál; a gomb fölött a mázcsík is megrajzolódik
    "cta": ("0 0 520 360",
            stroke("ink", "M40 120c0 112 92 196 220 196s220-84 220-196")
            + stroke("terra", "M20 120h480")
            + stroke("ink", "M196 316v26h128v-26")
            + stroke("glaze", "M58 182c40 22 70 6 98 22 22 12 30 40 54 20s40-28 70-12 44 30 70 4 40-30 64-20", ' data-hover=""')
            + stroke("glaze", "M230 92c-10-16 10-26 0-42s10-26 0-42M290 92c-10-16 10-26 0-42s10-26 0-42", ' data-hover=""')),
    # színes lap: korongozási barázdák – görgetésre rajzolódnak meg
    "ridges": ("0 0 620 160",
               stroke("terra", "M0 40C60 28 110 52 170 40S280 28 340 40 450 52 510 40 590 30 620 38")
               + stroke("ink", "M0 80C60 68 110 92 170 80S280 68 340 80 450 92 510 80 590 70 620 78")
               + stroke("glaze", "M0 120C60 108 110 132 170 120S280 108 340 120 450 132 510 120 590 110 620 118")),
    # 404: elrepedt tál
    "lost": ("0 0 600 260",
             stroke("ink", "M80 60c0 100 90 170 220 170s220-70 220-170")
             + stroke("ink", "M60 60h480")
             + stroke("terra", "M300 60l-14 40 22 30-18 36 16 30-8 34")),
}
# oldalfejek: oldalanként más edény profilja (egy vonal), alatta a korong ellipszise
HEAD_POTS = {
    "kurzusok": "M120 40h60M126 40c0 30-26 40-26 92s30 88 50 88 50-36 50-88-26-62-26-92",          # váza
    "edeny": "M60 110h180M66 110c0 64 38 110 84 110s84-46 84-110",                                  # tál
    "muhely": "M92 60h96M98 60c0 18-24 26-24 70 0 48 34 90 76 90s76-42 76-90c0-44-24-52-24-70"
              "M74 120c-26 0-36 30-14 46",                                                            # kancsó
    "arak": "M96 90h108M100 90v96c0 20 14 34 34 34h32c20 0 34-14 34-34V90M200 116h18a22 22 0 0 1 0 44h-18",  # bögre
    "gyik": "M50 170c30 20 70 30 100 30s70-10 100-30M40 170h220",                                     # tányér
    "naplo": "M104 60h92M108 60c0 22-34 34-34 80 0 50 36 80 76 80s76-30 76-80c0-46-34-58-34-80",      # szilke
    "jelentkezes": "M70 100h160M76 100c0 70 30 120 74 120s74-50 74-120M120 220h60",                  # mély tál
    "jogi": "M110 80h80M114 80v110c0 16 12 30 36 30s36-14 36-30V80",                                  # pohár
}


def drip_edge(x_from, x_to, y, drips):
    """Hand-drawn glaze edge from right to left: gently waving stretches with teardrop drips hanging below
    (a soft fillet at the top, a thin neck, a round bead at the end). drips: (gap before, width, length)."""
    d, x, k = "", x_from, 0
    for gap, w, ln in drips:
        k += 1
        wave = 2.2 if k % 2 else -1.6
        d += f"Q{x - gap / 2:.1f} {y + wave:.1f} {x - gap:.1f} {y:.1f}"
        x -= gap
        n, r = w * .17, w * .21                      # neck half-width, bead radius
        cx = x - w / 2
        d += (f"C{x - w * .26:.1f} {y:.1f} {cx + n:.1f} {y + ln * .12:.1f} {cx + n:.1f} {y + ln * .4:.1f}"
              f"L{cx + n * .9:.1f} {y + ln - r * 1.2:.1f}"
              f"A{r:.1f} {r:.1f} 0 1 1 {cx - n * .9:.1f} {y + ln - r * 1.2:.1f}"
              f"L{cx - n:.1f} {y + ln * .4:.1f}"
              f"C{cx - n:.1f} {y + ln * .12:.1f} {x - w * .74:.1f} {y:.1f} {x - w:.1f} {y:.1f}")
        x -= w
    return d + f"Q{(x + x_to) / 2:.1f} {y + 2:.1f} {x_to:.1f} {y:.1f}"


# glaze pot for "Neked szól, ha…": the outline draws itself, then the celadon glaze runs down from the rim
_POT_BODY = "M84 46c0 24-38 38-38 88 0 54 40 86 84 86s84-32 84-86c0-50-38-64-38-88z"
_POT_GLAZE = ("M30 20H232V118" + drip_edge(232, 30, 118, [(6, 22, 34), (12, 16, 22), (8, 26, 50), (14, 18, 28),
                                                           (6, 24, 42), (12, 16, 20)]) + "Z")


def fit_art():
    return (f'<svg class="fit-art" viewBox="0 0 260 240" fill="none" {_SVG}>'
            f'<defs><clipPath id="fit-pot"><path d="{_POT_BODY}"/></clipPath></defs>'
            f'<path class="fit-art-shadow" d="M40 222c30 10 150 12 182 0"/>'
            f'<g clip-path="url(#fit-pot)"><path class="glaze-pool" d="{_POT_GLAZE}"/></g>'
            + stroke("ink", _POT_BODY.replace("z", "") + "M80 46h100")
            + stroke("terra", "M206 98c22-6 34 14 22 30-6 8-16 10-24 8") + "</svg>")


def quote_drips():
    """Top edge of the terracotta band: a darker glaze layer running down."""
    d = "M0 0H1440V24" + drip_edge(1440, 0, 24, [(30, 40, 66), (120, 30, 38), (70, 46, 104), (140, 32, 48), (60, 26, 30),
                                                   (120, 44, 86), (90, 30, 44), (130, 38, 70), (60, 28, 36), (110, 42, 92),
                                                   (80, 30, 40)]) + "Z"
    return (f'<svg class="drips" viewBox="0 0 1440 130" preserveAspectRatio="xMidYMin slice" {_SVG}>'
            f'<path d="{d}"/></svg>')


def art(kind, attrs=""):
    vb, body = ART[kind]
    return f'<svg class="art art--{kind}" viewBox="{vb}" fill="none" {_SVG}{attrs}>{body}</svg>'


def head_art(kind):
    return (f'<svg class="art art--head" viewBox="0 0 300 260" fill="none" {_SVG}>'
            + stroke("glaze", "M30 232a120 18 0 1 0 240 0a120 18 0 1 0-240 0")
            + stroke("terra", HEAD_POTS[kind]) + "</svg>")


# ---------- ikonok (64-es rács; .a tinta, .b terrakotta, .s szeladon részlet) ----------
ICONS = {
    "proba": '<path class="a" d="M10 46a22 6 0 1 0 44 0a22 6 0 1 0-44 0"/>'
             '<path class="b lump" d="M23 46c0-9 3.5-14 9-14s9 5 9 14"/>'
             '<path class="s" d="M32 12v12" stroke-dasharray="2.4 3.6"/>',
    "kezdo": '<path class="a" d="M14 22h28v20a10 10 0 0 1-10 10h-8a10 10 0 0 1-10-10z"/>'
             '<path class="b" d="M42 27h4a7 7 0 0 1 0 14h-4"/>'
             '<path class="s steam" pathLength="1" d="M23 16c-3-3 3-5 0-9M33 16c-3-3 3-5 0-9"/>',
    "korong-nelkul": '<path class="a" d="M22 54h20M21 54c-5-9-5-19-1-27M43 54c5-9 5-19 1-27M18 26h28"/>'
            '<path class="b coil c1" d="M22 48h20"/><path class="b coil c2" d="M21 42h22"/><path class="b coil c3" d="M21 36h22"/>'
            '<path class="s coil c4" d="M21.5 31h21"/>',
    "nyitott": '<path class="a" d="M18 54V30a14 14 0 0 1 28 0v24M10 54h44"/>'
               '<path class="b pot" d="M26 54c0-7 2.6-11 6-11s6 4 6 11M28.5 43h7"/>'
               '<path class="s" d="M41 38h-3"/>',
    "csoport": '<path class="s" d="M6 52h52"/>'
               '<path class="a cup c1" d="M11 52V40h11v12"/><path class="b cup c2" d="M27 52V35h10v17"/>'
               '<path class="a cup c3" d="M42 52V40h11v12"/>',
}


def icon(key):
    return (f'<svg class="ico ico--{key}" viewBox="0 0 64 64" width="64" height="64" fill="none" '
            f'stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" {_SVG}>{ICONS[key]}</svg>')


def hero_points():
    """A nyitókép három rövid, gyakorlati pontja (nem eredmény, nem szám-dicsekvés)."""
    items = "\n".join(f'<li><svg viewBox="0 0 16 16" width="16" height="16" fill="none" {_SVG}>'
                      f'<path d="M3 8.5l3.2 3L13 4.5"/></svg><span>{t}</span></li>' for t in C.HERO_POINTS)
    return f'<ul class="hero-points">\n{items}\n</ul>'


# ---------- „Neked szól, ha…”: kis rajzok ugyanazzal a nyelvtannal ----------
# (tinta: a helyzet, szeladon: kísérő részlet, x: ami zavar, terrakotta: ami a műhelyben lesz belőle, pöttyök)
_WHEEL = "M10 33a22 5 0 1 0 44 0a22 5 0 1 0-44 0"
FIT_GLYPHS = dict(zip(['screen', 'start', 'gift', 'team', 'wobble'], [
    # képernyő, rajta sorok – helyette: egy tál az asztalon
    ("M4 5h24a2 2 0 0 1 2 2v15a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2zM12 24v5M20 24v5M9 29h14", "",
     '<path class="x" d="M7 11h18M7 15h12M7 19h15"/>', "M36 18h24M38 18c0 7 4.5 12 10 12s10-5 10-12M45 30v3h6v-3", ""),
    # bizonytalan kezdés: billegő forma a korongon – helyette: középen álló agyag
    (_WHEEL, "M32 4v8",
     '<path class="x" d="M21 30c1-8 6-13 12-12s10 6 8 12"/>', "M25 31c0-6.5 3-10 7-10s7 3.5 7 10", ""),
    # ajándék – helyette: saját bögre, gőzzel
    ("M5 17h22v15H5zM3 12h26v5H3zM16 12v20", "M16 12c-3-5-9-5-8-1.5s5 1.5 8 1.5c3 0 7 3 8-1.5s-5-3.5-8 1.5",
     "", "M38 15h14v11a6 6 0 0 1-6 6h-2a6 6 0 0 1-6-6zM52 18h2a4 4 0 0 1 0 8h-2",
     '<g class="rs"><circle cx="42" cy="8" r="1.4"/><circle cx="46" cy="5" r="1.4"/><circle cx="50" cy="8" r="1.4"/></g>'),
    # értekezlet, grafikonnal – helyette: három bögre egy asztalon
    ("M4 34h56M10 34v5M54 34v5", "",
     '<path class="x" d="M20 3h24v14H20zM32 17v5M24 13l5-4 4 3 7-6"/>', "M14 34v-8h8v8M28 34v-11h8v11M42 34v-8h8v8", ""),
    # elszabaduló agyag – helyette: egyenes falú henger
    (_WHEEL, "M8 22c-2 3-2 6 0 9M56 22c2 3 2 6 0 9",
     '<path class="x" d="M19 31l-3-15 13-3 6 15"/>', "M25 32V16c0-2 1.5-3 3-3h8c1.5 0 3 1 3 3v16", ""),
]))


def fit_glyph(key):
    a, b, x, c, r = FIT_GLYPHS[key]
    bb = stroke("glaze", b) if b else ""
    return (f'<span class="fit-ico"><svg viewBox="0 0 64 40" width="64" height="40" fill="none" {_SVG}>'
            f'{stroke("ink", a)}{bb}{x}{stroke("terra", c)}{r}</svg></span>')


def fit_close_glyph():
    return (f'<span class="fit-ico fit-ico--done"><svg viewBox="0 0 64 40" width="64" height="40" fill="none" {_SVG}>'
            + stroke("terra", "M12 14h40M15 14c0 10 7.5 17 17 17s17-7 17-17M27 31v4h10v-4")
            + stroke("ink", "M26 9c-2-2 2-3.5 0-6M38 9c-2-2 2-3.5 0-6")
            + stroke("glaze", "M18 20c5 3 9 1 13 3s8 2 14-2") + "</svg></span>")


# ---------- így készül egy bögre: görgetett jelenet ----------
# minden szakasz egy (vagy több) vonal ugyanazzal a data-seg sorszámmal; a site.js a haladás szerint
# egymás után rajzolja meg őket, a pont mindig az éppen rajzolódó vonal végén jár
SCENE = [
    # 01 gyúrás: már az első pillanatban egész kép – a gyúródeszkán fekvő agyaggombóc a gyúrás redőivel
    [("glaze", "M14 238h122"),
     ("ink", "M40 232c-6-32 12-58 46-60s58 20 54 50c-2 8-8 10-20 10H52c-6 0-10 0-12 0z"),
     ("terra", "M64 200c10-14 30-17 44-7M60 214c13-10 36-12 54-2M92 178c7 4 10 9 10 16")],
    [("glaze", "M150 244a100 20 0 1 0 200 0a100 20 0 1 0-200 0")],                                          # központosítás
    [("terra", "M200 104c6 10 6 22 0 36-12 32-6 62 8 92h84c14-30 20-60 8-92-6-14-6-26 0-36")],            # felhúzás
    [("ink", "M224 232v10h52v-10M304 142c28 0 34 42 2 54")],                                              # esztergálás
    [("glaze", "M392 196c-8-12 8-20 0-32s8-20 0-32M422 206c-8-12 8-20 0-32s8-20 0-32M452 196c-8-12 8-20 0-32s8-20 0-32")],  # zsenge
    [("terra", "M203 168c10 6 15 2 23 8 6 4 9 14 15 6s10-10 18-4 12 10 18 2 9-8 17-4")],                    # máz
]


def story(full=False, h="h3"):
    n = len(C.STEPS)
    steps = "\n".join(
        f'<li class="story-step" data-step="{i}"><span class="step-n" aria-hidden="true">{i:02d}</span>'
        f'<div class="step-text"><p class="step-who">{who}</p><{h} class="step-title">{t}</{h}><p>{long if full else short}</p></div></li>'
        for i, (t, who, short, long) in enumerate(C.STEPS, 1))
    segs = "\n".join(f'<path class="stk stk--{c}" pathLength="1" data-seg="{i}" d="{d}"/>'
                     for i, group in enumerate(SCENE) for c, d in group)
    return f"""<div class="story" data-story>
<div class="story-scene" aria-hidden="true">
<div class="scene-card">
<p class="scene-num"><span data-story-num>01</span><span class="scene-of">/ {n:02d}</span></p>
<svg class="scene-path" viewBox="0 0 500 300" fill="none">
{segs}
<circle class="tip" data-tip cx="150" cy="244" r="7"/>
</svg>
<p class="scene-title" data-story-title>{C.STEPS[0][0]}</p>
<div class="scene-bar"><span></span></div>
</div>
</div>
<ol class="story-steps">
{steps}
</ol>
</div>"""


# ---------- közös részek ----------
def actions(primary_only=False, second=("egy-edeny-utja.html", "Hogyan készül egy edény?"), primary="Jelentkezem"):
    s = f'<div class="actions"><a class="btn btn--primary" href="@@{C.CTA_PAGE[0]}">{primary}</a>'
    if not primary_only:
        s += f'<a class="btn btn--ghost" href="@@{second[0]}">{second[1]}</a>'
    return s + "</div>"


def faq_items(idx=None, h="h3"):
    out = []
    for i, (q, a) in enumerate(C.FAQ):
        if idx is not None and i not in idx:
            continue
        out.append(f'<details class="qa"><summary><{h} class="qa-q">{q}</{h}><span class="qa-icon" aria-hidden="true"></span></summary>'
                   f'<div class="qa-body"><p>{a}</p></div></details>')
    return '<div class="qa-list">\n' + "\n".join(out) + "\n</div>"


def cta(title="Gyere el egy <em>próbaórára.</em>",
        text="Írd meg, melyik napon érnél rá, és visszaírunk a szabad helyekkel.", button="Jelentkezem"):
    return f"""<section class="section s-cta">
<div class="wrap">
<div class="cta-box">
{art("cta")}
<h2>{title}</h2>
<p>{text}</p>
{actions(primary_only=True, primary=button)}
</div>
</div>
</section>"""


def page_head(title, lede="", pot="kurzusok", crumb=""):
    l = f'\n<p class="lede">{lede}</p>' if lede else ""
    c = crumb or title
    return (f'<header class="page-head"><div class="wrap head-grid">\n<div class="head-text">\n'
            f'<p class="eyebrow"><a href="@@index.html">Szilke</a><span aria-hidden="true">/</span>{c}</p>\n'
            f'<h1>{rise(title)}</h1>{l}\n</div>\n<div class="head-art">{head_art(pot)}</div>\n</div></header>')


def photo(name, alt, w, h, lazy=True, cls=""):
    lz = ' loading="lazy"' if lazy else ' fetchpriority="high"'
    return (f'<figure class="photo {cls}">\n<img src="@@assets/img/{name}.jpg" alt="{alt}" width="{w}" height="{h}"{lz}>\n</figure>')


def course_rows(link=True):
    rows = []
    for i, (key, name, tag, _, fx) in enumerate(C.COURSES, 1):
        meta = " · ".join(v for _, v in fx)
        rows.append(f'<li><a class="course course--{key}" href="@@kurzusok.html#{key}">'
                    f'<span class="course-n" aria-hidden="true">{i:02d}</span>{icon(key)}'
                    f'<span class="course-main"><h3 class="course-name">{name}</h3><span class="course-tag">{tag}</span></span>'
                    f'<span class="course-meta">{meta}</span><span class="course-arrow" aria-hidden="true"></span></a></li>')
    return '<ul class="courses">\n' + "\n".join(rows) + "\n</ul>"


# ---------- OLDALAK ----------
def p_home():
    fit = "\n".join(f'<li>{fit_glyph(k)}<span>{s}</span></li>' for k, s in C.FIT)
    pillars = "\n".join(f'<li class="pillar"><span class="pillar-n" aria-hidden="true">{i:02d}</span><h3>{t}</h3><p>{d}</p></li>'
                        for i, (t, d) in enumerate(C.PILLARS, 1))
    mq = "".join(f'<span>{w}</span><svg viewBox="0 0 32 32" width="22" height="22" fill="none" {_SVG}><path d="{POT}"/></svg>'
                 for w in C.MARQUEE)
    return f"""<section class="hero">
<div class="hero-wash" aria-hidden="true"><span class="wash wash--a"></span><span class="wash wash--b"></span></div>
<div class="wrap hero-grid">
<div class="hero-text">
<p class="eyebrow eyebrow--hero">{C.HERO_EYEBROW}</p>
<h1 class="giant">{" ".join(rise(l) for l in C.HERO_TITLE)}</h1>
<p class="hero-sub">{C.HERO_SUB}</p>
{actions(second=C.HERO_SECOND, primary=C.HERO_PRIMARY)}
{hero_points()}
</div>
<div class="hero-art">
<svg class="rings" viewBox="0 0 600 600" fill="none" {_SVG}><g>
<circle cx="300" cy="300" r="296"/><circle cx="300" cy="300" r="246"/><circle cx="300" cy="300" r="196"/><circle cx="300" cy="300" r="146"/></g></svg>
{art("hero")}
{photo("hero", C.HERO_ALT, 928, 1152, lazy=False, cls="photo--hero")}
</div>
</div>
</section>

<div class="marquee" aria-hidden="true"><div class="marquee-track"><div class="marquee-row">{mq}</div><div class="marquee-row">{mq}</div></div></div>

<section class="section s-fit">
<div class="wrap fit">
<div class="fit-head">
<h2>{C.FIT_TITLE}</h2>
{fit_art()}
</div>
<div class="fit-body">
<ul class="fit-list">
{fit}
</ul>
<p class="fit-close">{fit_close_glyph()}<span>{C.FIT_CLOSE}</span></p>
</div>
</div>
</section>

<section class="section sheet sheet--oat s-courses">
<div class="wrap">
<div class="sec-head"><h2>{C.COURSES_TITLE}</h2><p class="sec-lede">{C.COURSES_LEDE}</p></div>
{course_rows()}
</div>
</section>

<section class="section sheet sheet--clay s-group">
<div class="wrap group">
<div class="group-photo">{photo("group", C.GROUP_ALT, 928, 1152)}</div>
<div class="group-text">
<p class="label">{mark()}{C.GROUP_LABEL}</p>
<h2>{C.GROUP_TITLE}</h2>
<ul class="group-facts">{"".join(f"<li>{x}</li>" for x in C.GROUP_FACTS)}</ul>
<div class="prose">
{paras(C.GROUP_TEXT)}
</div>
<ul class="occasions">
{chr(10).join(f"<li>{o}</li>" for o in C.GROUP_OCCASIONS)}
</ul>
<div class="actions"><a class="btn btn--primary" href="@@jelentkezes.html">{C.GROUP_CTA}</a></div>
</div>
</div>
</section>

<section class="section s-about">
<div class="wrap about">
<div class="about-photo">{photo("studio", C.STUDIO_ALT, 928, 1152)}</div>
<div class="about-text">
<p class="label">{mark()}{C.INTRO_LABEL}</p>
<p class="statement">{C.INTRO_LEAD}</p>
<div class="prose">
{paras(C.INTRO)}
</div>
<p class="more"><a class="link" href="@@a-muhely.html">{C.INTRO_MORE}</a></p>
</div>
</div>
</section>

<section class="section sheet sheet--ink s-story">
<div class="wrap">
<div class="sec-head"><h2>{C.STORY_TITLE}</h2><p class="sec-lede">{C.STORY_LEDE}</p></div>
{story()}
<p class="more"><a class="link" href="@@egy-edeny-utja.html">A lépések részletesen</a></p>
</div>
</section>

<section class="section s-pillars">
<div class="wrap">
<h2>{C.PILLARS_TITLE}</h2>
<div class="pillars-wrap">
{art("ridges", " data-draw")}
<ul class="pillars">
{pillars}
</ul>
</div>
</div>
</section>

<section class="section sheet sheet--terra s-quote">
{quote_drips()}
<div class="wrap quote-grid">
<figure class="quote">
<blockquote data-words><p>{C.QUOTE}</p></blockquote>
<figcaption>{mark()}<span>{C.QUOTE_BY}</span></figcaption>
</figure>
<div class="quote-photo">{photo("glaze", "Kézzel korongozott bögrék és tálak egy fapolcon, szeladonzöld és tört fehér mázzal, mázas lecsorgással a talpuknál", 928, 1152)}</div>
</div>
</section>

<section class="section s-faq">
<div class="wrap faq-home">
<h2>Gyakori kérdések</h2>
<div class="faq-col">
{faq_items(C.FAQ_HOME)}
<p class="more"><a class="link" href="@@gyik.html">Az összes kérdés</a></p>
</div>
</div>
</section>

{cta()}"""


def p_kurzusok():
    idx, arts = [], []
    for i, (key, name, tag, body, fx) in enumerate(C.COURSES, 1):
        idx.append(f'<li><a href="#{key}"><span class="idx-n" aria-hidden="true">{i:02d}</span>{name}</a></li>')
        dl = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in fx)
        arts.append(f"""<article class="offer offer--{key}" id="{key}">
<div class="offer-head">
<span class="offer-badge" aria-hidden="true">{icon(key)}</span>
<h2>{name}</h2>
<p class="offer-tag">{tag}</p>
</div>
<div class="offer-body">
<div class="prose">
{paras(body)}
</div>
<dl class="offer-facts">{dl}</dl>
</div>
</article>""")
    return f"""{page_head("Kurzusok", "Kezdheted egy próbaórával, folytathatod a hathetes kurzussal, de korong nélkül is formázhatsz. Csoportoknak zárt körű alkalmat tartunk. Az árakat az Árak oldalon találod.", "kurzusok")}

<section class="section s-offers">
<div class="wrap offer-layout">
<nav class="offer-index" aria-label="Kurzusaink">
<ol>
{chr(10).join(idx)}
</ol>
</nav>
<div class="offer-list">
{chr(10).join(arts)}
</div>
</div>
</section>

{cta("Nem tudod, <em>melyik</em> való neked?", "Gyere el először egy próbaórára. Írd meg, mit szeretnél, és segítünk dönteni.")}"""


def p_edeny():
    mats = "\n".join(f'<div class="material"><dt><span class="material-n" aria-hidden="true">{i:02d}</span>{t}</dt><dd>{d}</dd></div>'
                     for i, (t, d) in enumerate(C.MATERIALS, 1))
    return f"""{page_head("Hogyan készül egy bögre?", C.EDENY_LEDE, "edeny", "Hogyan készül?")}

<section class="section sheet sheet--ink s-story s-story--full">
<div class="wrap">
<div class="sec-head"><h2>A hat lépés</h2><p class="sec-lede">{C.EDENY_WHO}</p></div>
{story(full=True)}
</div>
</section>

<section class="section s-materials">
<div class="wrap materials-wrap">
<h2>Amivel dolgozunk</h2>
<dl class="materials">
{mats}
</dl>
</div>
</section>

<section class="section s-notice">
<div class="wrap notices">
<div class="notice notice--oat">
<h2>Mikor viheted haza?</h2>
<p>A darabnak először ki kell száradnia, aztán két égetésen megy át, ez általában két-három hét. Amikor kikerült a kemencéből, e-mailben szólunk, és nyitvatartási időben bármikor átveheted.</p>
</div>
<div class="notice notice--glaze">
<h2>Ha valami elreped</h2>
<p>Előfordul, főleg az elején. A repedés helyéből látszik, mi okozta. Ezt együtt megnézzük, és a kurzuson belül újra elkészítheted a darabot.</p>
</div>
</div>
</section>

{cta()}"""


def p_muhely():
    space = "\n".join(f'<li><span class="space-n">{n}</span><span>{t}</span></li>' for n, t in C.SPACE)
    values = "\n".join(f"<li>{mark()}<span>{v}</span></li>" for v in C.VALUES)
    return f"""{page_head("A műhely", C.STUDIO_LEAD, "muhely")}

<section class="section s-studio">
<div class="wrap studio">
<div class="studio-photo">{photo("studio", "A műhely belső tere: korongok az ablak előtt, munkaasztal agyaggal és szerszámokkal, polcok száradó edényekkel", 928, 1152, lazy=False)}</div>
<div class="studio-text">
<div class="prose lede-prose">
{paras(C.STUDIO)}
</div>
<ul class="space">
{space}
</ul>
</div>
</div>
</section>

<section class="section sheet sheet--oat s-values">
<div class="wrap values-wrap">
<div class="values-head">
<h2>{C.VALUES_TITLE}</h2>
{photo("glaze", "Korongozott bögrék és tálak szeladonzöld és tört fehér mázzal egy fapolcon", 928, 1152)}
</div>
<ul class="values">
{values}
</ul>
</div>
</section>

{cta("Gyere el, és <em>nézz körül.</em>", "Egy próbaórán megismerheted, milyen nálunk: két és fél óra a korongnál, előismeret nélkül. Írd meg, mikor érnél rá.")}"""


def p_arak():
    groups = []
    for title, rows in C.FEES:
        r = "\n".join(f'<div class="fee"><dt>{k}<span>{sub}</span></dt><dd>{val}</dd></div>' for k, sub, val in rows)
        groups.append(f'<div class="fee-group"><h2>{title}</h2>\n<dl class="fees">\n{r}\n</dl></div>')
    voucher = "\n".join(f"<li>{mark()}<span>{v}</span></li>" for v in C.VOUCHER)
    return f"""{page_head("Árak", C.ARAK_LEDE, "arak")}

<section class="section s-fees">
<div class="wrap fees-wrap">
{chr(10).join(groups)}
<p class="fee-note">{C.FEES_NOTE}</p>
</div>
</section>

<section class="section sheet sheet--clay s-voucher" id="utalvany">
<div class="wrap voucher">
<div class="voucher-head">
<h2>{C.VOUCHER_TITLE}</h2>
<p class="statement">{C.VOUCHER_LEAD}</p>
</div>
<div class="voucher-body">
<ul class="values">
{voucher}
</ul>
<div class="actions"><a class="btn btn--primary" href="@@jelentkezes.html">{C.VOUCHER_CTA}</a></div>
</div>
</div>
</section>

{cta("Kérdésed van az árakról vagy az időpontokról?", "Írj nekünk, és válaszolunk.", "Írok nektek")}"""


def p_gyik():
    return f"""{page_head("Gyakori kérdések", "Rövid válaszok arra, ami az első alkalom előtt felmerülhet.", "gyik", "GYIK")}

<section class="section s-faq s-faq--full">
<div class="wrap faq-layout">
<div class="faq-col">
{faq_items(h="h2")}
</div>
<aside class="faq-aside" aria-labelledby="faq-aside-cim">
<h2 id="faq-aside-cim">Nem találtad meg a választ?</h2>
<p>Írd meg a kérdésed, és válaszolunk.</p>
{actions(primary_only=True, primary="Kérdezek")}
</aside>
</div>
</section>"""


def p_naplo():
    cards = []
    for href, title, teaser, ready in C.ARTICLES:
        if ready:
            cards.append(f'<li><a class="card" href="@@{href}"><span class="card-kicker">Új bejegyzés</span><h2 class="card-title">{title}</h2>'
                         f'<p>{teaser}</p><span class="card-more">Elolvasom</span></a></li>')
        else:
            cards.append(f'<li><div class="card card--soon"><h2 class="card-title">{title}</h2><p>{teaser}</p>'
                         f'<span class="card-more">Hamarosan</span></div></li>')
    return f"""{page_head("Blog", "Rövid írások a műhelyből: agyagról, mázról, égetésről és arról, mi mehet közben félre.", "naplo")}

<section class="section s-cards">
<div class="wrap">
<ul class="cards">
{chr(10).join(cards)}
</ul>
</div>
</section>

{cta()}"""


def p_cikk():
    title = C.ARTICLES[0][1]
    return f"""<article class="article">
<header class="page-head page-head--article"><div class="wrap">
<p class="eyebrow"><a href="@@agyagnaplo.html">Blog</a><span aria-hidden="true">/</span>Száradás</p>
<h1>{title}</h1>
</div></header>
<div class="wrap">
<div class="article-body prose">
{C.ARTICLE_BODY.strip()}
</div>
</div>
</article>

{cta()}"""


def p_jelentkezes():
    opts = "\n".join(f"<option>{t}</option>" for t in C.FORM_TOPICS)
    hours = "".join(f"<div><dt>{d}</dt><dd>{t}</dd></div>" for d, t in C.HOURS)
    return f"""{page_head("Jelentkezés", "Írd meg, mire jelentkeznél, vagy kérdezz bátran. Jelezzük, hol van még szabad hely, és egyeztetjük az időpontot.", "jelentkezes")}

<!-- MINTAADAT (kitalált): a telefonszám, az e-mail-cím és a cím nem valódi, ezért nem kattintható. -->
<section class="section s-contact">
<div class="wrap contact">
<div class="contact-info">
<h2>Elérhetőség</h2>
<dl class="contact-list">
<div><dt>Telefon</dt><dd>{C.SAMPLE_PHONE}</dd></div>
<div><dt>E-mail</dt><dd>{C.SAMPLE_EMAIL}</dd></div>
<div><dt>Cím</dt><dd>{C.SAMPLE_ADDRESS}</dd></div>
</dl>
<h2 class="hours-title">Nyitvatartás</h2>
<dl class="contact-list">{hours}</dl>
</div>
<div class="contact-form">
<h2>Jelentkezés</h2>
<form id="jelentkezes-urlap" novalidate>
<p class="form-hint">A csillaggal (*) jelölt mezők kitöltése kötelező.</p>
<div class="field"><label for="f-nev">Név *</label><input id="f-nev" name="nev" type="text" autocomplete="name" required aria-describedby="e-nev"><p class="field-error" id="e-nev" hidden>Add meg a neved.</p></div>
<div class="field"><label for="f-email">E-mail-cím *</label><input id="f-email" name="email" type="email" autocomplete="email" required aria-describedby="e-email"><p class="field-error" id="e-email" hidden>Adj meg egy érvényes e-mail-címet.</p></div>
<div class="field"><label for="f-tel">Telefonszám</label><input id="f-tel" name="telefon" type="tel" autocomplete="tel"></div>
<div class="field"><label for="f-tema">Mi érdekel?</label><select id="f-tema" name="tema"><option value="">Válassz…</option>
{opts}
</select></div>
<div class="field"><label for="f-uzenet">Üzenet</label><textarea id="f-uzenet" name="uzenet" rows="5"></textarea></div>
<div class="field field--check"><input id="f-adat" name="adatkezeles" type="checkbox" required aria-describedby="e-adat"><label for="f-adat">Elolvastam és elfogadom az <a href="@@adatkezeles.html">adatkezelési tájékoztatót</a>. *</label><p class="field-error" id="e-adat" hidden>A küldéshez fogadd el az adatkezelési tájékoztatót.</p></div>
<button class="btn btn--primary" type="submit">Elküldöm</button>
</form>
<div class="form-done" id="urlap-kesz" hidden tabindex="-1" role="status">
<h3>Ez egy bemutatóoldal</h3>
<p>A Szilke Kerámiaműhely kitalált vállalkozás, ezért az űrlap nem küld el semmit. Egy valódi oldalon itt érkezne a visszaigazolás, és a jelentkezés automatikusan bekerülne a foglalási rendszerbe.</p>
</div>
</div>
</div>
</section>"""


def p_impresszum():
    return f"""{page_head("Impresszum", "Bemutatóoldal. A Szilke Kerámiaműhely kitalált vállalkozás.", "jogi")}

<section class="section s-legal">
<div class="wrap">
<div class="legal prose">
<h2>Az oldalról</h2>
<p>Ez egy bemutatóoldal. A Szilke Kerámiaműhely kitalált vállalkozás; az árak, a nyitvatartás és az elérhetőségek mintaadatok, a fotók mesterséges intelligenciával készült illusztrációk.</p>
<h2>A szolgáltató adatai egy valódi oldalon</h2>
<dl class="legal-list">
<div><dt>Név, székhely</dt><dd>a vállalkozás adatai</dd></div>
<div><dt>Nyilvántartási szám, adószám</dt><dd>a vállalkozás adatai</dd></div>
<div><dt>E-mail-cím, telefonszám</dt><dd>a vállalkozás adatai</dd></div>
<div><dt>Tárhelyszolgáltató</dt><dd>a tárhelyszolgáltató neve, székhelye és elérhetősége</dd></div>
</dl>
</div>
</div>
</section>"""


def p_adat():
    return f"""{page_head("Adatkezelési tájékoztató", "Bemutatóoldal. Az űrlap nem küld és nem tárol adatot.", "jogi", "Adatkezelés")}

<section class="section s-legal">
<div class="wrap">
<div class="legal prose">
<h2>Ezen az oldalon</h2>
<p>A jelentkezési űrlap csak a böngésződben ellenőrzi a mezőket, és semmit nem küld el. Az oldal nem használ sem sütit, sem látogatáselemző eszközt.</p>
<h2>Egy valódi oldalon</h2>
<p>A tájékoztató megnevezi az adatkezelőt, a kezelt adatokat (név, e-mail-cím, telefonszám, a választott kurzus és az üzenet), az adatkezelés célját és jogalapját, a megőrzési időt, az adatfeldolgozókat, valamint az érintett jogait. Panasszal a Nemzeti Adatvédelmi és Információszabadság Hatósághoz (naih.hu) lehet fordulni.</p>
</div>
</div>
</section>"""


def p_404():
    return f"""<section class="section s-404">
<div class="wrap e404">
<p class="e404-code" aria-hidden="true"><span>4</span><em>0</em><span>4</span>{art("lost")}</p>
<h1>Ezt az oldalt nem találjuk.</h1>
<p>Lehet, hogy elírás van a címben. Menj vissza a főoldalra, vagy nézd meg a kurzusokat.</p>
<div class="actions"><a class="btn btn--primary" href="@@index.html">Vissza a főoldalra</a><a class="btn btn--ghost" href="@@kurzusok.html">Kurzusok</a></div>
</div>
</section>"""


PAGES = [
    ("index.html", "home", "Szilke Kerámiaműhely – korongozás és kézi formázás Budapesten", C.META_DEFAULT, p_home),
    ("kurzusok.html", "kurzusok", "Kurzusok – Szilke Kerámiaműhely",
     "Próbaóra, hathetes kezdő korongozó kurzus, formázás korong nélkül és zárt körű csoportos alkalmak.", p_kurzusok),
    ("egy-edeny-utja.html", "edeny", "Hogyan készül egy bögre? – Szilke Kerámiaműhely",
     "A gyúrástól a mázas égetésig: így készül egy tál vagy egy bögre, és melyik lépést csinálod te.", p_edeny),
    ("a-muhely.html", "muhely", "A műhely – Szilke Kerámiaműhely",
     "Kis kerámiaműhely Budapesten: hat korong, két kemence és oktatók, akik melletted ülnek.", p_muhely),
    ("arak.html", "arak", "Árak – Szilke Kerámiaműhely",
     "A kurzusok, a nyitott műhely és a csoportos alkalmak árai, ajándékutalvány. Az agyag, a máz és az égetés mindig benne van.", p_arak),
    ("gyik.html", "gyik", "Gyakori kérdések – Szilke Kerámiaműhely",
     "Előismeret, mit vegyél fel, lemondás, mikor viheted haza a darabodat, étkezésre alkalmas máz, ajándékutalvány és céges számla.", p_gyik),
    ("agyagnaplo.html", "naplo", "Blog – Szilke Kerámiaműhely",
     "Rövid írások agyagról, mázról és égetésről.", p_naplo),
    ("agyagnaplo/miert-reped-meg.html", "cikk", "Miért reped meg az edény száradás közben? – Szilke",
     "A repedés szinte mindig abból ered, hogy a darab részei nem egyszerre száradnak. Így előzheted meg.", p_cikk),
    ("jelentkezes.html", "jelentkezes", "Jelentkezés – Szilke Kerámiaműhely",
     "Jelentkezz próbaórára, kurzusra vagy csoportos alkalomra, vagy kérdezz tőlünk.", p_jelentkezes),
    ("impresszum.html", "impresszum", "Impresszum – Szilke Kerámiaműhely", "Bemutatóoldal.", p_impresszum),
    ("adatkezeles.html", "adatkezeles", "Adatkezelési tájékoztató – Szilke Kerámiaműhely",
     "Az oldal nem küld és nem tárol személyes adatot.", p_adat),
    ("404.html", "p404", "Az oldal nem található – Szilke Kerámiaműhely", "A keresett oldal nem található.", p_404),
]
NAV_ACTIVE = {"cikk": "agyagnaplo.html"}


def header(path):
    key = next(k for f, k, *_ in PAGES if f == path)
    cur = NAV_ACTIVE.get(key, path)
    links = "\n".join(f'<li><a href="@@{h}"{" aria-current=\"page\"" if h == cur else ""}>{l}</a></li>' for h, l in C.NAV)
    ac = ' aria-current="page"' if cur == C.CTA_PAGE[0] else ""
    return f"""<header class="site-header" id="fejlec">
<div class="wrap header-in">
<a class="brand" href="@@index.html" aria-label="Szilke Kerámiaműhely – főoldal">{logo()}</a>
<button class="nav-toggle" type="button" aria-expanded="false" aria-controls="fomenu"><span class="nav-toggle-label">Menü</span><span class="nav-toggle-bars" aria-hidden="true"></span></button>
<nav class="nav" id="fomenu" aria-label="Főmenü">
<ul>
{links}
</ul>
<a class="btn btn--primary nav-cta" href="@@{C.CTA_PAGE[0]}"{ac}>{C.CTA_PAGE[1]}</a>
</nav>
</div>
</header>"""


def footer():
    links = "\n".join(f'<li><a href="@@{h}">{l}</a></li>' for h, l in C.NAV + [C.CTA_PAGE])
    hours = "<br>".join(f"{d}: {t}" for d, t in C.HOURS)
    return f"""<footer class="site-footer">
<div class="wrap">
<div class="footer-in">
<div class="footer-brand">
<a href="@@index.html" aria-label="Szilke Kerámiaműhely – főoldal">{logo("logo--light")}</a>
<p>{C.TAGLINE}.</p>
</div>
<nav class="footer-nav" aria-label="Láblécmenü">
<ul>
{links}
</ul>
</nav>
<div class="footer-contact">
<!-- MINTAADAT (kitalált): nem valódi elérhetőség, ezért nem kattintható. -->
<p>{C.SAMPLE_ADDRESS}<br>{C.SAMPLE_PHONE}<br>{C.SAMPLE_EMAIL}</p>
<p>{hours}</p>
</div>
</div>
<p class="footer-demo">{C.DEMO_NOTE}</p>
<div class="footer-legal">
<p>© 2026 Szilke Kerámiaműhely (bemutató)</p>
<ul><li><a href="@@impresszum.html">Impresszum</a></li><li><a href="@@adatkezeles.html">Adatkezelés</a></li></ul>
</div>
</div>
</footer>"""


def nbsp_fix(markup):
    """Egybetűs szavak (a, A, s) és a °C előtti szám után nem törő szóköz – csak szövegcsomópontokban."""
    parts = re.split(r"(<[^>]+>)", markup)
    for i in range(0, len(parts), 2):
        parts[i] = re.sub(r"(^|[\s(„–])([aAsS]) (?=\S)", lambda m: f"{m.group(1)}{m.group(2)}\u00a0", parts[i])
        parts[i] = re.sub(r"(\d) (°C|Ft|fő|óra|alkalom|hét)", "\\1\u00a0\\2", parts[i])
        parts[i] = re.sub(r"(\d) (\d{3})", "\\1\u00a0\\2", parts[i])
        # kötőjeles számpár (két-három, egy-két, hat-tíz) ne törjön a kötőjelnél
        parts[i] = re.sub(r"(?i)\b(egy|két|hat)-(két|három|tíz)\b", r'<span class="nw">\1-\2</span>', parts[i])
    return "".join(parts)


def render(path, key, title, desc, fn):
    pre = "../" * path.count("/")
    main = nbsp_fix(fn())
    jsonld = ""
    if key == "home":
        data = {"@context": "https://schema.org", "@type": "LocalBusiness", "name": C.BRAND_FULL,
                "description": C.META_DEFAULT, "inLanguage": "hu"}
        jsonld = '\n<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + "</script>"
    doc = f"""<!DOCTYPE html>
<html lang="hu">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<!-- Bemutatóoldal (kitalált vállalkozás): a keresők kizárva. -->
<meta name="robots" content="noindex, nofollow">
<meta property="og:type" content="website">
<meta property="og:locale" content="hu_HU">
<meta property="og:site_name" content="{C.BRAND_FULL}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Szilke Kerámiaműhely – Formáld meg az első bögrédet.">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="{THEME}">
<link rel="icon" href="@@favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="@@apple-touch-icon.png">
<link rel="preload" href="@@assets/fonts/fraunces-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="@@assets/css/site.css">{jsonld}
<script>document.documentElement.classList.add("js")</script>
</head>
<body class="p-{key}">
<a class="skip" href="#tartalom">Ugrás a tartalomra</a>
{header(path)}
<main id="tartalom">
{main}
</main>
{footer()}
<script src="@@assets/js/site.js" defer></script>
</body>
</html>
"""
    return doc.replace("@@", pre)


def font_css():
    out = []
    rng = {"latin": "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD",
           "latin-ext": "U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF"}
    for fam, slug, faces in FONTS:
        for w, st in faces:
            for sub in ("latin", "latin-ext"):
                out.append(f"@font-face{{font-family:'{fam}';font-style:{st};font-weight:{w};font-display:swap;"
                           f"src:url('../fonts/{slug}-{sub}-{w}-{st}.woff2') format('woff2');unicode-range:{rng[sub]}}}")
    return "\n".join(out)


FAVICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="8" fill="#2A1E17"/>'
           '<g fill="none" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" transform="translate(3.6 3.2) scale(.78)">'
           f'<path d="{POT}" stroke="#F3ECE2"/><path d="{GLAZE}" stroke="#E9946F"/></g></svg>')


def build():
    shutil.rmtree(OUT, ignore_errors=True)
    for d in ("assets/css", "assets/js", "assets/fonts", "assets/img", "agyagnaplo"):
        os.makedirs(os.path.join(OUT, d))
    open(os.path.join(OUT, "favicon.svg"), "w", encoding="utf-8").write(FAVICON)
    st = os.path.join(SRC, "static")
    for name in ("hero.jpg", "group.jpg", "studio.jpg", "glaze.jpg", "grain.png", "speckle.svg", "speckle-light.svg"):
        shutil.copy(os.path.join(st, name), os.path.join(OUT, "assets/img", name))
    for name, dst in (("apple-touch-icon.png", "apple-touch-icon.png"), ("og.png", "og-image.png")):
        if os.path.exists(os.path.join(st, name)):
            shutil.copy(os.path.join(st, name), os.path.join(OUT, dst))
    for fam, slug, faces in FONTS:
        for w, s in faces:
            for sub in ("latin", "latin-ext"):
                fn = f"{slug}-{sub}-{w}-{s}.woff2"
                shutil.copy(os.path.join(SRC, "fonts", fn), os.path.join(OUT, "assets/fonts", fn))
        shutil.copy(os.path.join(SRC, "fonts", f"LICENSE-{slug}.txt"), os.path.join(OUT, "assets/fonts", f"LICENSE-{slug}.txt"))
    css = ["/* Szilke Kerámiaműhely – bemutatóoldal */", font_css()]
    css += [open(os.path.join(SRC, f), encoding="utf-8").read() for f in ("tokens.css", "base.css", "site.css")]
    open(os.path.join(OUT, "assets/css/site.css"), "w", encoding="utf-8").write("\n".join(css))
    shutil.copy(os.path.join(SRC, "site.js"), os.path.join(OUT, "assets/js/site.js"))
    for path, key, title, desc, fn in PAGES:
        open(os.path.join(OUT, path), "w", encoding="utf-8").write(render(path, key, title, desc, fn))
    open(os.path.join(OUT, "robots.txt"), "w").write("# Bemutatóoldal: a keresők kizárva.\nUser-agent: *\nDisallow: /\n")
    print("kész:", OUT)


if __name__ == "__main__":
    build()
