---
name: the-infinite-dive-orchestra
description: The Infinite Dive: a Top 10 orchestration in the Video Editing Skills hub, built for 20 to 30 seconds of raw footage. Triggers on "analyse this video and create a Infinite Dive effect", "The Infinite Dive", or a request matching what it makes.
---

# The Infinite Dive

A Top 10 orchestration in the Video Editing Skills hub. Small input, finished short: 20 to 30 seconds of raw footage in, one effect out. The user asks in plain words: **"Work in this folder: [YOUR FOLDER]. Analyse [YOUR VIDEO FILE] and create a Infinite Dive effect."** The agent does the rest: analyse first, show a plan, edit only after the user says yes.

## Skills this orchestration installs

- `skills/publishing/exemplar-clone` (exemplar-clone) - optional: clone the feel of a viral video sample into this effect

- `skills/motion-and-effects/droste-zoom` (droste-zoom)
- `skills/motion-and-effects/zoom-blur` (zoom-blur)
- `skills/motion-and-effects/tella-camera-moves` (tella-camera-moves)
- `skills/motion-and-effects/camera-move-library` (camera-move-library)

WHAT IT LOOKS LIKE
The camera pushes into the screen inside your screen. Through the monitor, into the photo on the monitor, into the detail inside the photo, deeper and deeper, until it lands on the one thing that matters. Then, if you want it, it loops back out to the start and nobody can find the join.

THE BUILD
1. Analyse the clip: find the nested frame and test whether the resolution survives the dive. If it does not, generate the inner frames and say so.
2. Build the dive: steady acceleration, zero wobble, each level a real new scene, not a blur.
3. Land on the reveal at the deepest level. Offer the seamless loop version.
4. Check: no judder, no pixel mush at the bottom of the dive.

## With a viral video sample

This orchestration has an exemplar skill. If the user also drops in a viral video they love (for example `viral-video1.mp4`) and says "make it feel like this one," run `skills/publishing/exemplar-clone` first: extract that video's pacing, motion graphics, keyframe easing, caption system, and sound, then build this effect using those measured settings instead of the defaults. The effect stays The Infinite Dive; the feel comes from their sample.

## The prompt

Type: `Work in this folder: [YOUR FOLDER]. Analyse [YOUR VIDEO FILE] and create a Infinite Dive effect. Show me your plan before you edit, and only edit after I say yes.`
