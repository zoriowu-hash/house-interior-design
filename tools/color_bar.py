#!/usr/bin/env python3
"""Make a color bar (SVG) of named swatches with hex codes.

Usage:
  python3 tools/color_bar.py OUT.svg "Name=#RRGGBB" "Name=#RRGGBB" ...

Embed in a note with:
  <img src="images/<note>-palette.svg" alt="Color bar ..." width="1000">
"""
import sys

def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    out, items = sys.argv[1], sys.argv[2:]
    cols = []
    for it in items:
        name, hexc = it.rsplit("=", 1)
        hexc = hexc.strip().upper()
        if not hexc.startswith("#") or len(hexc) != 7:
            sys.exit(f"bad color: {it}")
        cols.append((name.strip(), hexc))
    w, h = 84, 110
    W = w * len(cols)
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" '
           f'viewBox="0 0 {W} {h}" font-family="Helvetica, Arial, sans-serif">']
    for i, (name, c) in enumerate(cols):
        r, g, b = (int(c[k:k + 2], 16) for k in (1, 3, 5))
        text = "#222222" if 0.299 * r + 0.587 * g + 0.114 * b > 150 else "#FFFFFF"
        x = i * w
        svg.append(f'<rect x="{x}" y="0" width="{w}" height="{h}" fill="{c}"/>')
        svg.append(f'<text x="{x + w / 2}" y="{h - 30}" font-size="11" text-anchor="middle" fill="{text}">{name}</text>')
        svg.append(f'<text x="{x + w / 2}" y="{h - 13}" font-size="12" font-weight="bold" text-anchor="middle" fill="{text}">{c}</text>')
    svg.append("</svg>")
    with open(out, "w") as f:
        f.write("\n".join(svg) + "\n")

if __name__ == "__main__":
    main()
