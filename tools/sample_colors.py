#!/usr/bin/env python3
"""Sample average colors from areas of a picture, raw and white-balanced.

The picture is first scaled to PREVIEW_W x 400 pixels; give area positions in
that preview's coordinates (make a gridded preview to find them, e.g.
ffmpeg -i in.jpg -vf "scale=300:400,drawgrid=w=25:h=25:t=1:c=red@0.5" grid.png).

Usage:
  python3 tools/sample_colors.py PICTURE PREVIEW_W name:x:y:size [name:x:y:size ...]

"balanced" uses the brightest ~3% of pixels as the white reference, to remove
the warm color cast many interior photos have. Needs ffmpeg.
"""
import subprocess
import sys

def main():
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    f, pw, ph = sys.argv[1], int(sys.argv[2]), 400
    raw = subprocess.run(
        ["ffmpeg", "-loglevel", "error", "-i", f, "-vf", f"scale={pw}:{ph}:flags=area",
         "-pix_fmt", "rgb24", "-f", "rawvideo", "-"],
        capture_output=True, check=True).stdout
    px = [tuple(raw[i:i + 3]) for i in range(0, len(raw), 3)]
    bright = sorted(px, key=sum)[int(len(px) * 0.97):int(len(px) * 0.995)]
    ref = [sum(p[k] for p in bright) / len(bright) for k in range(3)]
    gain = [max(ref) / r for r in ref]
    print("white reference #%02X%02X%02X" % tuple(int(v) for v in ref))
    for spec in sys.argv[3:]:
        name, x, y, c = spec.split(":")
        x, y, c = int(x), int(y), int(c)
        pts = [px[yy * pw + xx] for yy in range(y, y + c) for xx in range(x, x + c)]
        a = [sum(p[k] for p in pts) / len(pts) for k in range(3)]
        b = [min(255, int(a[k] * gain[k])) for k in range(3)]
        print(f"{name:16} raw #%02X%02X%02X  balanced #%02X%02X%02X" % (*map(int, a), *b))

if __name__ == "__main__":
    main()
