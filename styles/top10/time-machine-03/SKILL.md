---
name: time-machine-03-orchestra
description: Time Machine '03: a Top 10 orchestration in the Video Editing Skills hub, built for 20 to 30 seconds of raw footage. Triggers on "analyse this video and create a Time Machine 03 effect", "Time Machine '03", or a request matching what it makes.
---

# Time Machine '03

A Top 10 orchestration in the Video Editing Skills hub. Small input, finished short: 20 to 30 seconds of raw footage in, one effect out. The user asks in plain words: **"Work in this folder: [YOUR FOLDER]. Analyse [YOUR VIDEO FILE] and create a Time Machine '03 effect."** The agent does the rest: analyse first, show a plan, edit only after the user says yes.

## Skills this orchestration installs

- `skills/publishing/exemplar-clone` (exemplar-clone) - optional: clone the feel of a viral video sample into this effect

- `skills/motion-and-effects/camcorder-hud` (camcorder-hud)
- `skills/motion-and-effects/retro-footage-looks` (retro-footage-looks)
- `skills/motion-and-effects/camera-move-library` (camera-move-library)

WHAT IT LOOKS LIKE
Your clip, exactly as a mate would have filmed it in 2003. Timestamp running in the corner. The camera hunts for focus, breathes, wobbles. Colours bleed a little. Nothing, absolutely nothing, from after 2003 survives in frame.

THE BUILD
1. Era audit: list everything visible that postdates 2003 (phones, cars, screens, logos). Crop it, cover it, or change the year, with the user deciding.
2. Apply the camcorder HUD and the DV grade: softness, bleed, exposure pumping, handheld drift.
3. Captions, if any, in a period typeface. Modern captions kill it instantly.
4. Check: freeze any frame. One modern object and it fails.

## With a viral video sample

This orchestration has an exemplar skill. If the user also drops in a viral video they love (for example `viral-video1.mp4`) and says "make it feel like this one," run `skills/publishing/exemplar-clone` first: extract that video's pacing, motion graphics, keyframe easing, caption system, and sound, then build this effect using those measured settings instead of the defaults. The effect stays Time Machine '03; the feel comes from their sample.

## The prompt

Type: `Work in this folder: [YOUR FOLDER]. Analyse [YOUR VIDEO FILE] and create a Time Machine '03 effect. Show me your plan before you edit, and only edit after I say yes.`
