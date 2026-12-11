#!/usr/bin/env python3
"""Render one caption chunk as a transparent PNG sprite (style-pack defaults).

Usage: python tools/caption_render.py "MAKE PANCAKES?" PANCAKES out.png [--width 1080]
Arguments: full caption text, the highlighted word (or - for none), output.
White heavy type on a black pill at 80 percent, highlight in the accent.
Fonts: looks for Archivo Black, Montserrat ExtraBold, Anton, then common
system bold fonts. Install one of the named fonts (free on Google Fonts)
for the hub look on every machine. Requires Pillow.
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont

FONT_CANDIDATES = [
    "ArchivoBlack-Regular.ttf", "Montserrat-ExtraBold.ttf", "Anton-Regular.ttf",
    "C:/Windows/Fonts/arialbd.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
]
def load_font(size):
    for name in FONT_CANDIDATES:
        for base in ["", os.path.expanduser("~/fonts/"), "C:/Windows/Fonts/"]:
            try:
                return ImageFont.truetype(base + name, size)
            except Exception:
                continue
    return ImageFont.load_default()

def main():
    text, highlight, out = sys.argv[1], sys.argv[2], sys.argv[3]
    width = 1080
    for a in sys.argv[4:]:
        if a.startswith("--width="): width = int(a.split("=")[1])
    size = int(width * 0.062)
    font = load_font(size)
    words = text.split()
    probe = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    widths = [probe.textlength(w, font=font) for w in words]
    space = probe.textlength(" ", font=font)
    tw = sum(widths) + space * (len(words) - 1)
    pad_x, pad_y = int(size*0.45), int(size*0.28)
    img = Image.new("RGBA", (int(tw + pad_x*2), int(size + pad_y*2)), (0,0,0,0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, img.width-1, img.height-1], radius=int(size*0.32), fill=(0,0,0,204))
    x = pad_x
    for w, ww in zip(words, widths):
        colour = (0, 229, 190, 255) if highlight != "-" and w.strip("?.!,").upper() == highlight.upper() else (255,255,255,255)
        d.text((x, pad_y - int(size*0.08)), w, font=font, fill=colour)
        x += ww + space
    img.save(out)
    print(f"wrote {out} {img.size[0]}x{img.size[1]}")
if __name__ == "__main__":
    main()
