#!/usr/bin/env python3
"""Contact sheet from a video: one frame per second, tiles annotated.

Usage: python tools/contact_sheet.py VIDEO.mp4 [OUT.jpg] [--fps 1] [--cols 5]
Each tile is labelled with its second and the source frame size, so layout
geometry cannot be misread (a lesson from the hub's first clone).
Requires ffmpeg and Pillow.
"""
import subprocess, sys, tempfile, os
from PIL import Image, ImageDraw

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    fps = 1.0; cols = 5
    for a in sys.argv[1:]:
        if a.startswith("--fps="): fps = float(a.split("=")[1])
        if a.startswith("--cols="): cols = int(a.split("=")[1])
    video = args[0]; out = args[1] if len(args) > 1 else "contact-sheet.jpg"
    probe = subprocess.run(["ffprobe","-v","error","-select_streams","v:0",
        "-show_entries","stream=width,height","-of","csv=p=0",video],
        capture_output=True, text=True)
    w, h = probe.stdout.strip().split(",")
    with tempfile.TemporaryDirectory() as td:
        subprocess.run(["ffmpeg","-y","-v","error","-i",video,"-vf",
            f"fps={fps},scale=270:-2",os.path.join(td,"f%04d.png")], check=True)
        frames = sorted(os.listdir(td))
        tiles = []
        for i, name in enumerate(frames):
            im = Image.open(os.path.join(td, name)).convert("RGB")
            label_h = 22
            tile = Image.new("RGB", (im.width, im.height + label_h), (20,20,20))
            tile.paste(im, (0, label_h))
            d = ImageDraw.Draw(tile)
            d.text((4, 4), f"{i/fps:.0f}s  src {w}x{h}", fill=(255,255,0))
            tiles.append(tile)
        rows = (len(tiles) + cols - 1) // cols
        tw, th = tiles[0].size
        sheet = Image.new("RGB", (cols*tw, rows*th), (0,0,0))
        for i, tile in enumerate(tiles):
            sheet.paste(tile, ((i % cols)*tw, (i // cols)*th))
        sheet.save(out, quality=88)
    print(f"wrote {out}: {len(tiles)} tiles at {fps} fps, source {w}x{h}")

if __name__ == "__main__":
    main()
