# -*- coding: utf-8 -*-
"""Speckled-clay texture tiles (iron-oxide specks, like speckled stoneware). Run: python3 tools/speckle.py
-> src/static/speckle.svg (dark specks for light surfaces), src/static/speckle-light.svg (light specks for terracotta)."""
import os, random
ST = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src", "static")
random.seed(7)


def tile(name, color, n, size=280, op=(0.22, 0.5)):
    dots = []
    for _ in range(n):
        x, y = random.uniform(0, size), random.uniform(0, size)
        r = random.choice([.45, .55, .65, .8, .9, 1.1, 1.4]) if random.random() < .9 else random.uniform(1.2, 1.6)
        o = round(random.uniform(*op), 2)
        ry = round(r * random.uniform(.7, 1), 2); a = random.randint(0, 180)
        dots.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r}" ry="{ry}" transform="rotate({a} {x:.1f} {y:.1f})" fill-opacity="{o}"/>')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 {size} {size}">'
           f'<g fill="{color}">{"".join(dots)}</g></svg>')
    open(os.path.join(ST, name), "w").write(svg)


tile("speckle.svg", "#5B3724", 34, op=(.16, .42))
tile("speckle-light.svg", "#FBE9DA", 40, op=(.18, .42))
print("kész: speckle.svg, speckle-light.svg")
