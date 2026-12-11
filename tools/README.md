# Tools

Small scripts that ship with the hub, so every agent on every machine does the measurable parts the same way.

- **doctor.py**: run at setup. Checks ffmpeg, the Python packages the hub uses, GPU VRAM, and prints which transcription route the model ladder in `skills/cutting/word-align` will take on this machine. Pure standard library, safe to run anywhere: `python tools/doctor.py`.
- **plan-template.json**: the plan format a build is written from. A build script reads a filled copy of this (ranges, caption chunks with highlights, timed events, end card, asset log) instead of hard-coding values, so the next Short is "write the plan, run the build".

## Notes from real machines

- Windows: draw text with an explicit font file (`fontfile=C\\:/Windows/Fonts/arial.ttf` in ffmpeg drawtext) or draw labels in Pillow or OpenCV. The default fontconfig route fails on some installs.
- Windows: call Whisper through its Python API with `PYTHONIOENCODING=utf-8`.
- Performance: render blurs and shadows at quarter resolution and scale up; cache static shadows. A full-resolution blur on a 1080x1920 canvas is the classic silent slowdown.
- Project build scripts (slide trackers, composers, mixers) are written per project under that project's `plans/build/` folder and generalised into this folder when a second project needs them. If you built one, add it here with a line in this README.
