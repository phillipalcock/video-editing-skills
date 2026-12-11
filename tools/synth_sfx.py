#!/usr/bin/env python3
"""Generate the hub sfx-kit sounds as WAV files. No downloads, no licence risk.

Usage: python tools/synth_sfx.py [OUT_DIR]
Writes the twelve kit sounds (room tone excluded: extract it from the source
or skip it, per skills/publishing/sfx-kit). Standard library only.
"""
import math, os, random, struct, sys, wave

SR = 48000
def write(path, samples):
    peak = max(1e-6, max(abs(s) for s in samples))
    gain = 0.7 / peak
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(b"".join(struct.pack("<h", int(max(-1, min(1, s*gain))*32767)) for s in samples))
def tone(freq0, freq1, dur, shape="exp"):
    n = int(SR*dur); out = []
    for i in range(n):
        t = i/SR; f = freq0 + (freq1-freq0)*(i/n)
        env = math.exp(-3*i/n) if shape == "exp" else math.sin(math.pi*i/n)
        out.append(math.sin(2*math.pi*f*t) * env)
    return out
def noise(dur, sweep=False):
    n = int(SR*dur); out = []; last = 0.0
    for i in range(n):
        white = random.uniform(-1, 1)
        a = 0.05 + 0.6*(i/n) if sweep else 0.25
        last = last + a*(white-last)
        out.append(last * math.sin(math.pi*i/n))
    return out

SOUNDS = {
    "whoosh":      lambda: noise(0.35, sweep=True),
    "pop":         lambda: tone(700, 180, 0.12),
    "riser":       lambda: tone(200, 1600, 0.8, shape="sin"),
    "ding":        lambda: tone(1568, 1568, 0.5),
    "thud":        lambda: tone(90, 45, 0.4),
    "click":       lambda: tone(2000, 900, 0.04),
    "shutter":     lambda: noise(0.06) + [0]*int(SR*0.05) + noise(0.05),
    "sweep-up":    lambda: tone(400, 1200, 0.35, shape="sin"),
    "sweep-down":  lambda: tone(900, 220, 0.4, shape="sin"),
    "paper":       lambda: noise(0.25),
    "glitch":      lambda: [random.choice([-0.8, 0, 0.8]) if i % 97 < 40 else 0 for i in range(int(SR*0.25))],
}
def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "sfx"
    os.makedirs(out, exist_ok=True)
    for name, fn in SOUNDS.items():
        write(os.path.join(out, name + ".wav"), fn())
        print("wrote", os.path.join(out, name + ".wav"))
    print("room tone: extract 1s from your source's quiet passage, or skip and note it.")
if __name__ == "__main__":
    main()
