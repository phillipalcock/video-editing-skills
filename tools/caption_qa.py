#!/usr/bin/env python3
"""Caption timing QA against acoustic onsets (the hub's primary check).

Usage: python tools/caption_qa.py AUDIO.wav CAPTIONS.json
CAPTIONS.json: [{"start": 0.0, "end": 0.8, "lines": ["HELLO"]}, ...]
Reports each caption whose onset is more than 200ms from the nearest speech
onset, plus readability violations (42 chars/line, 20 chars/sec, 0.8s min;
exemplar-pace mode: pass --exemplar for 26 chars/sec and 0.45s min).
Requires numpy.
"""
import json, sys, wave
import numpy as np

def main():
    exemplar = "--exemplar" in sys.argv
    audio, cap_path = [a for a in sys.argv[1:] if not a.startswith("--")][:2]
    with wave.open(audio) as w:
        sr = w.getframerate(); n = w.getnframes(); ch = w.getnchannels()
        raw = np.frombuffer(w.readframes(n), dtype=np.int16).astype(float) / 32768
    if ch > 1: raw = raw.reshape(-1, ch).mean(axis=1)
    win = int(sr * 0.01)
    rms = np.sqrt(np.convolve(raw**2, np.ones(win)/win, mode="same"))
    thresh = max(0.02, np.percentile(rms, 90) * 0.12)
    voiced = rms > thresh
    onsets = np.where(np.diff(voiced.astype(int)) == 1)[0] / sr
    caps = json.load(open(cap_path))
    max_cps = 26 if exemplar else 20
    min_dur = 0.45 if exemplar else 0.8
    fails = 0
    for i, c in enumerate(caps):
        text = " ".join(c.get("lines", []))
        dur = c["end"] - c["start"]
        problems = []
        if len(onsets):
            drift = min(abs(onsets - c["start"]))
            if drift > 0.2: problems.append(f"onset drift {drift*1000:.0f}ms")
        if dur < min_dur: problems.append(f"duration {dur:.2f}s < {min_dur}s")
        if dur > 0 and len(text)/dur > max_cps: problems.append(f"{len(text)/dur:.0f} chars/sec > {max_cps}")
        for line in c.get("lines", []):
            if len(line) > 42: problems.append(f"line {len(line)} chars > 42")
        if problems:
            fails += 1
            print(f"caption {i} at {c['start']:.2f}s: " + "; ".join(problems))
    print(f"{len(caps)-fails}/{len(caps)} captions pass ({'exemplar pace' if exemplar else 'hub-strict'})")
if __name__ == "__main__":
    main()
