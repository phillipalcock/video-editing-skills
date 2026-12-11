#!/usr/bin/env python3
"""Measure a sample's cut rhythm and test sound-to-cut claims honestly.

Usage: python tools/measure_cuts.py VIDEO.mp4 [--threshold 0.4]
Prints cut timestamps, shot lengths, and a chance-baseline test: how many
cuts have an audio onset within 150ms, versus how many chance alone predicts.
A linkage claim ("whoosh on every cut") needs to beat the baseline clearly.
Requires ffmpeg and numpy.
"""
import subprocess, sys, wave, os, tempfile
import numpy as np

def cuts(video, threshold):
    out = subprocess.run(["ffmpeg","-i",video,"-filter:v",
        f"select='gt(scene,{threshold})',showinfo","-f","null","-"],
        capture_output=True, text=True)
    times = []
    for line in out.stderr.splitlines():
        if "showinfo" in line and "pts_time:" in line:
            times.append(float(line.split("pts_time:")[1].split()[0]))
    return times

def onsets(video):
    with tempfile.TemporaryDirectory() as td:
        wav = os.path.join(td, "a.wav")
        subprocess.run(["ffmpeg","-y","-v","error","-i",video,"-vn","-ar","16000","-ac","1",wav], check=True)
        with wave.open(wav) as w:
            sr = w.getframerate(); raw = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(float)/32768
    win = int(sr*0.01)
    rms = np.sqrt(np.convolve(raw**2, np.ones(win)/win, mode="same"))
    rise = rms[4:] / (rms[:-4] + 1e-6)
    idx = np.where(rise > 2.24)[0]
    times, last = [], -1
    for i in idx:
        t = i*0.01
        if t - last > 0.12: times.append(t); last = t
    return times, len(raw)/sr

def main():
    video = sys.argv[1]
    threshold = 0.4
    for a in sys.argv[2:]:
        if a.startswith("--threshold="): threshold = float(a.split("=")[1])
    c = cuts(video, threshold)
    ons, dur = onsets(video)
    print(f"duration {dur:.1f}s, cuts {len(c)}, onsets {len(ons)}")
    if c:
        shots = np.diff([0]+c+[dur])
        print("shot lengths: median %.2fs, mean %.2fs, longest %.2fs" % (np.median(shots), shots.mean(), shots.max()))
        print("cuts at:", ", ".join(f"{t:.2f}" for t in c))
    if c and ons:
        hits = sum(1 for t in c if min(abs(np.array(ons)-t)) <= 0.15)
        chance = 1 - np.exp(-len(ons)/dur*0.3)
        print(f"cuts with onset within 150ms: {hits}/{len(c)} ({hits/len(c):.0%}); chance baseline {chance:.0%}")
        print("linkage claim supported" if hits/len(c) > chance + 0.2 else "linkage NOT demonstrable above chance; label it interpretation")
if __name__ == "__main__":
    main()
