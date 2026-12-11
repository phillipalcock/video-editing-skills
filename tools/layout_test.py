#!/usr/bin/env python3
"""Layout test sheet: one still per layout at start, middle, end of its push.

Usage: python tools/layout_test.py plan.json [OUT.jpg]
Read the sheet before any full render. It catches clipped titles, caption
collisions, and crop-edge fragments at the cost of one image, not eight
renders (a lesson from run 2's eight full renders).
"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render_plan import compose, probe_size

def grab(source, t):
    sw, sh = probe_size(source)
    out = subprocess.run(["ffmpeg","-v","error","-ss",str(t),"-i",source,
        "-frames:v","1","-f","rawvideo","-pix_fmt","rgb24","-"], capture_output=True)
    return Image.frombytes("RGB", (sw, sh), out.stdout[:sw*sh*3])

def main():
    plan = json.load(open(sys.argv[1]))
    out = sys.argv[2] if len(sys.argv) > 2 else "layout-test.jpg"
    captions = plan.get("captions", [])
    tiles, t_out = [], 0.0
    for si, seg in enumerate(plan["segments"]):
        for label, frac in [("start",0.0),("mid",0.5),("end",1.0)]:
            t = seg["start"] + (seg["end"]-seg["start"])*frac
            caption = next((c for c in captions if c["start"] <= t_out+(seg["end"]-seg["start"])*frac < c["end"]), None)
            img = compose(grab(seg["source"], t), seg, frac, caption)
            tile = Image.new("RGB", (270, 502), (20,20,20))
            tile.paste(img.resize((270,480)), (0,22))
            ImageDraw.Draw(tile).text((4,4), f"seg {si} {seg.get('layout','split')} {label}", fill=(255,255,0))
            tiles.append(tile)
        t_out += seg["end"]-seg["start"]
    cols = 3; rows = (len(tiles)+cols-1)//cols
    sheet = Image.new("RGB", (cols*270, rows*502), (0,0,0))
    for i, tile in enumerate(tiles):
        sheet.paste(tile, ((i%cols)*270, (i//cols)*502))
    sheet.save(out, quality=88)
    print(f"wrote {out}: {len(tiles)} stills. Read it before rendering.")
if __name__ == "__main__":
    main()
