---
name: sfx-kit
description: The twelve sound effects every hub short needs, what each one attaches to, and where to source them legally. Triggers on "sound effects," "SFX," "add sounds," "whoosh," "pop sound."
---

# SFX Kit

Sound is half the motion. These twelve cover nearly every hub edit. If a sound is not on this list, the plan says why the edit needs it.

| Sound | Attaches to | Rule |
| --- | --- | --- |
| Whoosh | Zooms, whip pans, panel slides | Matched to the move's duration; a 12-frame move gets a short whoosh |
| Pop | Key words, ticks, crosses, icons landing | One pop per event, never a machine gun |
| Riser | Building into a reveal or a drop | Ends exactly on the reveal frame |
| Ding | Numbers landing, correct answers, results | Bright and short; one per number |
| Thud | Big statements, end cards, the final board | Low and single; never under speech |
| Click | Screen taps, cursor actions, settings changing | The real sound of the thing where possible |
| Shutter | Freeze frames, poster moments, photo reveals | One per freeze |
| Sweep up | Good news, wins, level-ups | Paired with the motion, not instead of it |
| Sweep down | Fails, mistakes, WASTED moments | The Showdown's wrong side lives here |
| Paper | Cards, documents, chalk and board moments | Quiet, under everything |
| Glitch burst | Glitch transitions and titles only | Nowhere else; it dates fast |
| Room tone | Under everything, when available | Extract a clean second from the source's own quiet passages and loop it. If the source has no clean passage, skip it and note the skip in the delivery notes. Never synthesise a fake room. |

## Sourcing

- **First choice: generate them.** `python tools/synth_sfx.py sfx` writes the kit as WAV files from recipes in the repo: identical on every machine, no licence questions, no downloads. Reach for a library only when a generated sound is not good enough for the moment, and log why.

- Use openly licensed or platform library sounds (for example the YouTube Audio Library, Pixabay, or Freesound with its licence terms followed per file). Log every sound in the project's asset log: file, source, licence.
- Levels: SFX sit 8 to 14 dB under the voice, except the thud and the riser peak, which may touch the voice level for their moment only.
- Never ship a sound you cannot name the source of. "Found it online" is not a source.
