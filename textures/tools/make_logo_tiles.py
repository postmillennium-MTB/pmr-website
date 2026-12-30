#!/usr/bin/env python3
"""Write masks/pmr-logos.css: the PMR logos as repeating vector tiles.

    python3 tools/make_logo_tiles.py

The outlines are in tools/pmr-logos.json (each logo drawn 280 units wide, top left at 0,0). A tile holds two rows of
the logo, the second row moved half a tile sideways like brickwork, so the logos never stack in columns. The logo that
crosses the tile's side is drawn at both sides, so the tile wraps exactly. Change GAP_X or GAP_Y to change the spacing,
then update 'pixels' and 'inkCoverage' in patterns.json from the printed lines and run build_studio.py.
"""
import json, pathlib
from urllib.parse import quote

GAP_X, GAP_Y = 100, 60          # clear space between logos in a row, and between rows, in the logo's own units

root = pathlib.Path(__file__).resolve().parent.parent
logos = json.loads((root / "tools" / "pmr-logos.json").read_text())


def tile(w, h, d):
    W, H = w + GAP_X, round(2 * (h + GAP_Y))
    x, y = GAP_X / 2, GAP_Y / 2
    at = [(x, y), (x - W / 2, y + H / 2), (x + W / 2, y + H / 2)]
    use = "".join(f"<use xlink:href='#l' href='#l' x='{a:g}' y='{b:g}'/>" for a, b in at)
    return W, H, (f"<svg xmlns='http://www.w3.org/2000/svg' xmlns:xlink='http://www.w3.org/1999/xlink' width='{W}' height='{H}' "
                  f"viewBox='0 0 {W} {H}'><defs><path id='l' fill-rule='evenodd' d='{d}'/></defs><g fill='#fff'>{use}</g></svg>")


lines = []
for name, kinds in logos.items():
    for kind, logo in kinds.items():
        for i, d in enumerate(logo["paths"]):
            var = f"--logo-mask-{name}" + ("" if kind == "solid" else ["-stripe-1", "-stripe-2"][i])
            W, H, svg = tile(logo["width"], logo["height"], d)
            lines.append(f'  {var}: url("data:image/svg+xml,{quote(svg, safe="/:=,.-_()!*;" + chr(39))}");')
            print(f"{var}: {W} x {H}")

(root / "masks" / "pmr-logos.css").write_text("""/* =======================================================================
   PMR LOGOS: vector tiles (site artwork)
   The rounded script and rounded block logos, solid and three-stripe. Each line is one SVG mask tile (white with
   alpha = ink) as a data URI; the Texture Studio reads them by variable name. A three-stripe logo is two tiles, one per
   outer stripe; the middle stripe is clear, so the paper shows through it.
   Do not edit by hand: written by `python3 tools/make_logo_tiles.py` from tools/pmr-logos.json.
   ======================================================================= */

:root {
""" + "\n".join(lines) + "\n}\n")
