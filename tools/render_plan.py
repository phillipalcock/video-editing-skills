#!/usr/bin/env python3
"""Render a Short from a plan.json: the hub's reference renderer.

Usage: python tools/render_plan.py plan.json OUT.mp4
Plan shape (see tools/plan-template.json):
  segments: [{source, start, end, layout: split|face|proof,
              proof_rect: [x,y,w,h], face_rect: [x,y,w,h], push: 1.05}]
  captions: [{start, end, lines: ["..."], highlight: "WORD"}]  (output time)
  fps: 30
Layouts: split = proof top half, face bottom half, captions on the seam.
face/proof = that rect full frame. Rects are source pixels, measured on
this file. Push is a slow S-curve zoom (cap 1.02 on legible text).
Audio is mixed separately with tools/mix.py, then muxed (two-step export
is allowed). Requires ffmpeg, Pillow, numpy.
"""
import json, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from caption_render import load_font

W, H = 1080, 1920
def s_curve(t):
    return t*t*(3-2*t) if t < 0.5 else 1 - ((-2*t+2)**2)/2

def probe_size(path):
    out = subprocess.run(["ffprobe","-v","error","-select_streams","v:0",
        "-show_entries","stream=width,height","-of","csv=p=0",path],
        capture_output=True, text=True)
    w, h = out.stdout.strip().split(",")
    return int(w), int(h)

def crop_cover(img, rect, tw, th, push_t=0.0, push=1.0):
    x, y, w, h = rect
    scale = 1.0 + (push - 1.0) * s_curve(push_t)
    cw, ch = w/scale, h/scale
    cx, cy = x + (w-cw)/2, y + (h-ch)/2
    crop = img.crop((int(cx), int(cy), int(cx+cw), int(cy+ch)))
    s = max(tw/crop.width, th/crop.height)
    resized = crop.resize((int(crop.width*s)+1, int(crop.height*s)+1), Image.LANCZOS)
    ox = (resized.width-tw)//2; oy = (resized.height-th)//2
    return resized.crop((ox, oy, ox+tw, oy+th))

def caption_sprite(lines, highlight):
    size = int(W*0.058)
    font = load_font(size)
    probe = ImageDraw.Draw(Image.new("RGBA", (10,10)))
    rendered, maxw = [], 0
    for line in lines:
        words = line.split()
        widths = [probe.textlength(w, font=font) for w in words]
        space = probe.textlength(" ", font=font)
        total = sum(widths) + space*(len(words)-1)
        maxw = max(maxw, total)
        rendered.append((words, widths, space, total))
    pad_x, pad_y, line_h = int(size*0.45), int(size*0.26), int(size*1.18)
    img = Image.new("RGBA", (int(maxw+pad_x*2), int(line_h*len(lines)+pad_y*2)), (0,0,0,0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0,0,img.width-1,img.height-1], radius=int(size*0.32), fill=(0,0,0,204))
    for li, (words, widths, space, total) in enumerate(rendered):
        x = (img.width-total)/2; y = pad_y + li*line_h - int(size*0.06)
        for w, ww in zip(words, widths):
            colour = (0,229,190,255) if highlight and w.strip("?.!,").upper() == highlight.upper() else (255,255,255,255)
            d.text((x, y), w, font=font, fill=colour)
            x += ww + space
    return img

def compose(frame_img, seg, push_t, caption=None):
    layout = seg.get("layout", "split")
    canvas = Image.new("RGBA", (W, H), (10,10,16,255))
    if layout == "split":
        canvas.paste(crop_cover(frame_img, seg["proof_rect"], W, H//2, push_t, seg.get("push",1.0)), (0,0))
        canvas.paste(crop_cover(frame_img, seg["face_rect"], W, H//2, push_t, seg.get("push",1.0)), (0,H//2))
        cap_y = H//2
    elif layout == "face":
        canvas.paste(crop_cover(frame_img, seg["face_rect"], W, H, push_t, seg.get("push",1.0)), (0,0))
        cap_y = int(H*0.78)
    else:
        canvas.paste(crop_cover(frame_img, seg["proof_rect"], W, H, push_t, seg.get("push",1.0)), (0,0))
        cap_y = int(H*0.82)
    if caption:
        sprite = caption_sprite(caption["lines"], caption.get("highlight"))
        canvas.alpha_composite(sprite, ((W-sprite.width)//2, cap_y - sprite.height//2))
    return canvas.convert("RGB")

def segment_frames(seg, fps):
    sw, sh = probe_size(seg["source"])
    n = int((seg["end"]-seg["start"])*fps)
    proc = subprocess.Popen(["ffmpeg","-v","error","-ss",str(seg["start"]),"-i",seg["source"],
        "-vf",f"fps={fps}","-frames:v",str(n),"-f","rawvideo","-pix_fmt","rgb24","-"],
        stdout=subprocess.PIPE)
    size = sw*sh*3
    while True:
        buf = proc.stdout.read(size)
        if len(buf) < size: break
        yield Image.frombytes("RGB", (sw, sh), buf)
    proc.wait()

def main():
    plan = json.load(open(sys.argv[1])); out = sys.argv[2]
    fps = plan.get("fps", 30)
    captions = plan.get("captions", [])
    if captions: captions[0]["start"] = 0.0
    proc = subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24",
        "-s",f"{W}x{H}","-r",str(fps),"-i","-","-c:v","libx264","-b:v","19M",
        "-maxrate","24M","-bufsize","48M","-pix_fmt","yuv420p",out], stdin=subprocess.PIPE)
    t_out = 0.0
    for seg in plan["segments"]:
        frames = list(segment_frames(seg, fps))
        for i, frame in enumerate(frames):
            t = t_out + i/fps
            caption = next((c for c in captions if c["start"] <= t < c["end"]), None)
            proc.stdin.write(np.array(compose(frame, seg, i/max(1,len(frames)-1), caption)).tobytes())
        t_out += seg["end"]-seg["start"]
    proc.stdin.close(); proc.wait()
    print(f"wrote {out} ({t_out:.1f}s at {fps}fps, video only; mux audio next)")
if __name__ == "__main__":
    main()
