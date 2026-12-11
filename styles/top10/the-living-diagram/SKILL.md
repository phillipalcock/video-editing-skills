---
name: the-living-diagram-orchestra
description: The Living Diagram: a Top 10 orchestration in the Video Editing Skills hub, built for 20 to 30 seconds of raw footage. Triggers on "analyse this video and create a Living Diagram effect", "The Living Diagram", or a request matching what it makes.
---

# The Living Diagram

A Top 10 orchestration in the Video Editing Skills hub. Small input, finished short: 20 to 30 seconds of raw footage in, one effect out. The user asks in plain words: **"Work in this folder: [YOUR FOLDER]. Analyse [YOUR VIDEO FILE] and create a Living Diagram effect."** The agent does the rest: analyse first, show a plan, edit only after the user says yes.

## Skills this orchestration installs

- `skills/publishing/exemplar-clone` (exemplar-clone) - optional: clone the feel of a viral video sample into this effect

- `skills/screen-and-graphics/tella-explainer-graphics` (tella-explainer-graphics)
- `skills/screen-and-graphics/tella-data-callouts` (tella-data-callouts)
- `skills/motion-and-effects/tella-motion-design` (tella-motion-design)
- `skills/text-and-titles/caption-presets` (caption-presets)

WHAT IT LOOKS LIKE
You explain one idea. As you say each part, the diagram DRAWS that part, next to you, in time with your voice. Numbers do not appear, they LAND, big, on the exact word. By the end the whole idea sits on screen, built, and the viewer watched it being built.

THE BUILD
1. Analyse the clip: find the one idea. Two ideas means split the clip or pick the stronger.
2. Storyboard the diagram: which element draws on which word.
3. Build the draw-in, timed to the transcript. You stay on screen, corner or split, never replaced by your own graphic.
4. Check: sound off, the diagram alone teaches it. Screen off, your words alone teach it.

## With a viral video sample

This orchestration has an exemplar skill. If the user also drops in a viral video they love (for example `viral-video1.mp4`) and says "make it feel like this one," run `skills/publishing/exemplar-clone` first: extract that video's pacing, motion graphics, keyframe easing, caption system, and sound, then build this effect using those measured settings instead of the defaults. The effect stays The Living Diagram; the feel comes from their sample.

## The prompt

Type: `Work in this folder: [YOUR FOLDER]. Analyse [YOUR VIDEO FILE] and create a Living Diagram effect. Show me your plan before you edit, and only edit after I say yes.`
