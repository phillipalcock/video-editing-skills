# Tools

Small scripts that ship with the hub, so every agent on every machine does the measurable parts the same way.

- **doctor.py**: run at setup. Checks ffmpeg, the Python packages the hub uses, GPU VRAM, and prints which transcription route the model ladder in `skills/cutting/word-align` will take on this machine. Pure standard library, safe to run anywhere: `python tools/doctor.py`.
- **contact_sheet.py**: labelled frame grid from any video (the clone-qa and frame-grid-qa evidence).
- **loudness.py**: integrated LUFS and true peak of an exported file, pass or fail against the hub targets.
- **envelope_refine.py**: pulls word timestamps to the voiced runs in the audio.
- **caption_qa.py**: caption onsets against acoustic onsets, plus the readability limits.
- **caption_render.py**: one caption chunk as a transparent sprite in the style-pack look.
- **synth_sfx.py**: generates the sfx-kit sounds as WAV files, no downloads and no licence risk.
- **make_test_clip.py**: the synthetic clip for the five-minute test project in `examples/test-project/`.
- **render_plan.py**: the reference renderer. Reads a plan.json (segments with layouts and measured crop rects, captions, pushes) and renders the video. A Short becomes "write the plan, run the script".
- **layout_test.py**: one still per layout at start, middle, and end of its push. Read it before any full render.
- **mix.py**: voice plus sidechain-ducked music plus SFX, two-pass loudnorm to -14 LUFS, limiter ceiling.
- **measure_cuts.py**: a sample's cut rhythm, shot lengths, and the chance-baseline test for sound-to-cut claims.
- **measure_zoom.py**: in-shot zoom measured by feature tracking (needs OpenCV).
- **skeleton.py**: creates the project folders, the measured files.md, and starts delivery.md.
- **plan-template.json**: the plan format a build is written from. A build script reads a filled copy of this (ranges, caption chunks with highlights, timed events, end card, asset log) instead of hard-coding values, so the next Short is "write the plan, run the build".

## Notes from real machines

- **Absolute paths everywhere.** Working directories drift mid-job; hub scripts take absolute paths and so should yours.
- **Windows encoding**: set `PYTHONIOENCODING=utf-8` for every hub script, not just Whisper, and keep script prints ASCII. The cp1252 console crashes on arrows and ticks.
- **Background jobs**: launch the Python process itself as the background command, never a subshell chain, or the "completed" notice means the launcher exited, not the job. And Git Bash process listings cannot see Windows processes; check with PowerShell `Get-CimInstance` before assuming a job died.
- **Known-harmless noise**: ffmpeg and OpenCV may print `mmco: unref short failure` repeatedly on some files, and "broken pipe" when a test render stops reading early. Both look like failures and are not.
- **Two hub copies**: if an older hub copy sits at your folder root beside the `hub/` clone, sessions started there read stale rules. The doctor check warns about it; archive one copy and work from a single hub.

- Windows: draw text with an explicit font file (`fontfile=C\\:/Windows/Fonts/arial.ttf` in ffmpeg drawtext) or draw labels in Pillow or OpenCV. The default fontconfig route fails on some installs.
- Windows: call Whisper through its Python API with `PYTHONIOENCODING=utf-8`.
- Performance: render blurs and shadows at quarter resolution and scale up; cache static shadows. A full-resolution blur on a 1080x1920 canvas is the classic silent slowdown.
- Project build scripts (slide trackers, composers, mixers) are written per project under that project's `plans/build/` folder and generalised into this folder when a second project needs them. If you built one, add it here with a line in this README.
