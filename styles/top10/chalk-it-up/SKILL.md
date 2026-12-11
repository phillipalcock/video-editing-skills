---
name: chalk-it-up-orchestra
description: Chalk It Up: a Top 10 orchestration in the Video Editing Skills hub, built for 20 to 30 seconds of raw footage. Triggers on "analyse this video and create a Chalk It Up effect", "Chalk It Up", or a request matching what it makes.
---

# Chalk It Up

A Top 10 orchestration in the Video Editing Skills hub. Small input, finished short: 20 to 30 seconds of raw footage in, one effect out. The user asks in plain words: **"Work in this folder: [YOUR FOLDER]. Analyse [YOUR VIDEO FILE] and create a Chalk It Up effect."** The agent does the rest: analyse first, show a plan, edit only after the user says yes.

## Skills this orchestration installs

- `skills/publishing/exemplar-clone` (exemplar-clone) - optional: clone the feel of a viral video sample into this effect

- `skills/text-and-titles/minimal-statements` (minimal-statements)
- `skills/text-and-titles/tella-title-cards` (tella-title-cards)
- `skills/screen-and-graphics/tella-explainer-graphics` (tella-explainer-graphics)
- `skills/text-and-titles/caption-presets` (caption-presets)

WHAT IT LOOKS LIKE
A dark board. Your voice teaching. Chalk lines sketch themselves as you reach each point: the diagram, the steps, the underline slashing under the key word, the circle around the answer. In the margin, the three lines a student would copy down appear one by one. The last frame is the whole lesson on one board.

THE BUILD
1. Plan the final board first, then work backwards to the drawing order.
2. Sketch-in timed to your words. Emphasis marks land as emphasis, never as decoration.
3. Deliver the final board frame as a handout image with the video.
4. Check: a student could copy the whole point from the frozen final frame.

## With a viral video sample

This orchestration has an exemplar skill. If the user also drops in a viral video they love (for example `viral-video1.mp4`) and says "make it feel like this one," run `skills/publishing/exemplar-clone` first: extract that video's pacing, motion graphics, keyframe easing, caption system, and sound, then build this effect using those measured settings instead of the defaults. The effect stays Chalk It Up; the feel comes from their sample.

## The prompt

Type: `Work in this folder: [YOUR FOLDER]. Analyse [YOUR VIDEO FILE] and create a Chalk It Up effect. Show me your plan before you edit, and only edit after I say yes.`
