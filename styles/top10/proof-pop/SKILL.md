---
name: proof-pop-orchestra
description: The Showcase Effect: a Top 10 orchestration in the Video Editing Skills hub, built for 20 to 30 seconds of raw footage. Triggers on "analyse this video and create a Showcase Effect effect", "The Showcase Effect", or a request matching what it makes.
---

# The Showcase Effect

A Top 10 orchestration in the Video Editing Skills hub. Small input, finished short: 20 to 30 seconds of raw footage in, one effect out. The user asks in plain words: **"Work in this folder: [YOUR FOLDER]. Analyse [YOUR VIDEO FILE] and create a Showcase Effect effect."** The agent does the rest: analyse first, show a plan, edit only after the user says yes.

## Skills this orchestration installs

- `skills/publishing/exemplar-clone` (exemplar-clone) - optional: clone the feel of a viral video sample into this effect

- `skills/clipping/clip-long-form` (clip-long-form)
- `skills/screen-and-graphics/tella-screen-callouts` (tella-screen-callouts)
- `skills/text-and-titles/caption-presets` (caption-presets)
- `skills/screen-and-graphics/tella-data-callouts` (tella-data-callouts)
- `skills/motion-and-effects/preset-stacks` (preset-stacks)
- `skills/publishing/tella-anti-slop` (tella-anti-slop)

WHAT IT LOOKS LIKE
9:16 split screen. The TOP half is the showcase: the screen, the demo, the result, whatever proves the point. The BOTTOM half is you, making the claim. When you say the key line, the showcase ZOOMS IN hard on the proof, your face drops to a corner, then it snaps back. Captions run across the middle join, bold words, the key word lit in colour. Every claim you make gets shown, not just said.

THE BUILD
1. Analyse the clip: list every claim, and the exact frame that proves each one. A claim with no proving frame is flagged, never faked.
2. Plan the zooms: one zoom per claim, landing on the key word.
3. Build: split, join captions, zooms, a subtle push-in on you when the energy rises.
4. When the source is low resolution, use the face-forward fallback: you fill the lower two thirds at the largest honest size, the proof runs as a strip across the top, and no empty third is left as blur. Work the proof as a sequence, not a backdrop: zoom to each region of the slide, screen, or document as it is named, so one static visual becomes four or five proof moments.
4. Check: sound off, the showcase alone tells the story. Sound on, every zoom lands on its word.

## With a viral video sample

This orchestration has an exemplar skill. If the user also drops in a viral video they love (for example `viral-video1.mp4`) and says "make it feel like this one," run `skills/publishing/exemplar-clone` first: extract that video's pacing, motion graphics, keyframe easing, caption system, and sound, then build this effect using those measured settings instead of the defaults. The effect stays The Showcase Effect; the feel comes from their sample.

## The prompt

Type: `Work in this folder: [YOUR FOLDER]. Analyse [YOUR VIDEO FILE] and create a Showcase Effect effect. Show me your plan before you edit, and only edit after I say yes.`
