#!/usr/bin/env python3
"""Refine word timestamps against the audio envelope.

Large transcription models attach pauses to the previous word and start some
words late. This pulls each word's start/end to the voiced runs in the audio.

Usage: python tools/envelope_refine.py AUDIO.wav WORDS.json [OUT.json]
WORDS.json: [{"word": "hello", "start": 0.10, "end": 0.50}, ...]
Requires numpy. Audio must be a WAV (extract 16kHz mono first).
"""
import json, sys, wave
import numpy as np

def main():
    audio, words_path = sys.argv[1], sys.argv[2]
    out_path = sys.argv[3] if len(sys.argv) > 3 else words_path
    with wave.open(audio) as w:
        sr = w.getframerate(); n = w.getnframes(); ch = w.getnchannels()
        raw = np.frombuffer(w.readframes(n), dtype=np.int16).astype(float) / 32768
    if ch > 1: raw = raw.reshape(-1, ch).mean(axis=1)
    win = int(sr * 0.01)
    rms = np.sqrt(np.convolve(raw**2, np.ones(win)/win, mode="same"))
    thresh = max(0.02, np.percentile(rms, 90) * 0.12)
    voiced = rms > thresh
    words = json.load(open(words_path))
    changed = 0
    for wd in words:
        s, e = int(wd["start"]*sr), int(wd["end"]*sr)
        # end: last voiced sample at or before e (+80ms grace)
        seg = voiced[max(0, s):min(len(voiced), e + int(0.08*sr))]
        idx = np.where(seg)[0]
        if len(idx):
            new_end = (max(0, s) + idx[-1]) / sr
            if abs(new_end - wd["end"]) > 0.03: changed += 1
            wd["end"] = round(new_end, 3)
        # start: first voiced sample at or after s-150ms
        lo = max(0, s - int(0.15*sr))
        seg = voiced[lo:min(len(voiced), e)]
        idx = np.where(seg)[0]
        if len(idx):
            new_start = (lo + idx[0]) / sr
            if abs(new_start - wd["start"]) > 0.03: changed += 1
            wd["start"] = round(new_start, 3)
    json.dump(words, open(out_path, "w"), indent=1)
    print(f"refined {len(words)} words, {changed} boundaries moved >30ms -> {out_path}")
if __name__ == "__main__":
    main()
