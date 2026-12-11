#!/usr/bin/env python3
"""Measure integrated loudness and true peak of an exported file.

Usage: python tools/loudness.py FILE.mp4
Hub target: -14 LUFS integrated, true peak no higher than -1 dBTP,
measured on the exported stereo file (see skills/publishing/loudness-standard).
"""
import subprocess, sys, json, re

def main():
    f = sys.argv[1]
    out = subprocess.run(["ffmpeg","-i",f,"-af","loudnorm=print_format=json",
        "-f","null","-"], capture_output=True, text=True)
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", out.stderr, re.S)
    if not m:
        print("could not measure; ffmpeg output tail:\n", out.stderr[-500:]); return
    d = json.loads(m.group(0))
    i, tp = float(d["input_i"]), float(d["input_tp"])
    print(f"integrated: {i:.1f} LUFS (target -14, {'PASS' if -15 <= i <= -13 else 'FAIL'})")
    print(f"true peak:  {tp:.1f} dBTP (ceiling -1, {'PASS' if tp <= -1 else 'FAIL'})")

if __name__ == "__main__":
    main()
