---
name: the-showdown-orchestra
description: The Showdown: a Top 10 orchestration in the Video Editing Skills hub, built for 20 to 30 seconds of raw footage. Triggers on "analyse this video and create a Showdown effect", "The Showdown", or a request matching what it makes.
---

# The Showdown

A Top 10 orchestration in the Video Editing Skills hub. Small input, finished short: 20 to 30 seconds of raw footage in, one effect out. The user asks in plain words: **"Work in this folder: [YOUR FOLDER]. Analyse [YOUR VIDEO FILE] and create a Showdown effect."** The agent does the rest: analyse first, show a plan, edit only after the user says yes.

## Skills this orchestration installs

- `skills/publishing/exemplar-clone` (exemplar-clone) - optional: clone the feel of a viral video sample into this effect

- `skills/publishing/versus-card` (versus-card)
- `skills/text-and-titles/tella-kinetic-type` (tella-kinetic-type)
- `skills/text-and-titles/caption-presets` (caption-presets)
- `skills/cutting/tella-auto-layouts` (tella-auto-layouts)

WHAT IT LOOKS LIKE
Two versions of the same moment, fighting in one frame. Wrong way on the left under a red cross, right way on the right under a green tick. One white word at a time in the middle names the difference. At the end the right side takes the whole frame. Lesson landed, sound off, any language.

THE BUILD
1. Analyse the clip: pair every beat, wrong attempt and its right version. A beat with no visible wrong version does not belong here.
2. Hook: both sides up in the first 2 seconds, marks showing.
3. Build the split, the centre words, the full-frame finish.
4. Check: mute it. If it still teaches, it works.

## With a viral video sample

This orchestration has an exemplar skill. If the user also drops in a viral video they love (for example `viral-video1.mp4`) and says "make it feel like this one," run `skills/publishing/exemplar-clone` first: extract that video's pacing, motion graphics, keyframe easing, caption system, and sound, then build this effect using those measured settings instead of the defaults. The effect stays The Showdown; the feel comes from their sample.

## The prompt

Type: `Work in this folder: [YOUR FOLDER]. Analyse [YOUR VIDEO FILE] and create a Showdown effect. Show me your plan before you edit, and only edit after I say yes.`
