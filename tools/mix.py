#!/usr/bin/env python3
"""Mix voice + ducked music + SFX to the hub loudness standard.

Usage: python tools/mix.py VOICE.wav MUSIC.wav OUT.wav [--music-db -18] [--sfx EVENTS.json]
EVENTS.json: [{"at": 0.8, "file": "sfx/thud.wav", "db": -10}, ...]
Chain: sidechain-ducked music under the voice, two-pass loudnorm to
-14 LUFS, limiter at 0.84. Prints the measured result. Requires ffmpeg.
"""
import json, os, subprocess, sys, re

def main():
    voice, music, out = sys.argv[1], sys.argv[2], sys.argv[3]
    music_db = -18.0; events = []
    args = sys.argv[4:]
    for i, a in enumerate(args):
        if a == "--music-db": music_db = float(args[i+1])
        if a == "--sfx": events = json.load(open(args[i+1]))
    inputs = ["-i", voice, "-i", music]
    for e in events: inputs += ["-i", e["file"]]
    fc = [f"[1:a]volume={music_db}dB[mus]",
          "[mus][0:a]sidechaincompress=threshold=0.02:ratio=8:attack=150:release=300[ducked]",
          "[0:a][ducked]amix=inputs=2:duration=first:normalize=0[base]"]
    last = "base"
    for i, e in enumerate(events):
        ms = int(e["at"]*1000); db = e.get("db", -10)
        fc.append(f"[{i+2}:a]adelay={ms}|{ms},volume={db}dB[s{i}]")
        fc.append(f"[{last}][s{i}]amix=inputs=2:duration=first:normalize=0[m{i}]")
        last = f"m{i}"
    cmd = ["ffmpeg","-y","-v","info"]+inputs+["-filter_complex",";".join(fc)+f";[{last}]loudnorm=print_format=json[measured]",
           "-map","[measured]","-f","null","-"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", r.stderr, re.S)
    if not m:
        print("measurement failed:\n", r.stderr[-600:]); return
    d = json.loads(m.group(0))
    ln = (f"loudnorm=I=-14:TP=-1:LRA=11:measured_I={d['input_i']}:measured_TP={d['input_tp']}"
          f":measured_LRA={d['input_lra']}:measured_thresh={d['input_thresh']}:offset={d['target_offset']}:linear=true")
    fc.append(f"[{last}]{ln},alimiter=limit=0.84[final]")
    cmd = ["ffmpeg","-y","-v","error"]+inputs+["-filter_complex",";".join(fc),
           "-map","[final]","-ac","2","-ar","48000",out]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print("mix failed:\n", r.stderr[-600:]); return
    print("wrote", out)
    subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "loudness.py"), out])
if __name__ == "__main__":
    main()
