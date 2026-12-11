# Lessons

What real runs taught this hub. One entry per job, newest first. The rule that each lesson produced lives in the skill it names; this file is the memory of why.

## Short 01, the first full run (2026-12-11)

A 21-second Short cloned from a viral sample, cut from a teacher's own tutorial, on a Windows laptop with a 4 GB GPU. What it taught:

- The setup prompt must clone into a `hub/` subfolder: the working folder already holds the user's videos, and cloning into it fails. (README)
- Large-v3 on a small GPU means transcribing clip ranges on CPU, never the whole video. The model ladder is now in word-align, and `tools/doctor.py` reports the route at setup.
- Raw word timings lie by up to 0.3 to 0.4s: pauses attach to the previous word. Envelope refinement is now a required step in word-align, and caption-qa checks timing against acoustic onsets, because a second ASR is not a timing referee.
- Hub caption limits and a fast exemplar cannot both win. Pace modes (hub-strict vs exemplar pace) are now chosen at plan time in caption-presets, and deviations are counted in the delivery notes.
- A 720p source cannot fill a vertical split inside the 150 percent upscale limit. reframe-vertical now carries the fallback layout (blurred fill, centred card) and the plan must name it before building.
- CRF is not a bitrate. export-presets now carries the exact ffmpeg line, and loudness is measured on the exported stereo file.
- Entrances in a Short start at 85 percent settled, zooms hold only while the claim is spoken, and badges end on the next cut. (motion-system)
- Easing is not always measurable from a finished video, and an agent cannot listen to a sample. exemplar-clone now labels every style-sheet component measured, measured with a method, or inferred.
- The speaker settles ambiguous words ("gonna" or "going to"), not the model. transcript-fix now produces a needs-the-speaker list at plan time.
