---
name: drop-the-beat-orchestra
description: Drop the Beat: a Top 10 orchestration in the Video Editing Skills hub, built for 20 to 30 seconds of raw footage. Triggers on "analyse this video and create a Drop the Beat effect", "Drop the Beat", or a request matching what it makes.
---

# Drop the Beat

A Top 10 orchestration in the Video Editing Skills hub. Small input, finished short: 20 to 30 seconds of raw footage in, one effect out. The user asks in plain words: **"Work in this folder: [YOUR FOLDER]. Analyse [YOUR VIDEO FILE] and create a Drop the Beat effect."** The agent does the rest: analyse first, show a plan, edit only after the user says yes.

## Skills this orchestration installs

- `skills/publishing/exemplar-clone` (exemplar-clone) - optional: clone the feel of a viral video sample into this effect

- `skills/cutting/beat-map` (beat-map)
- `skills/motion-and-effects/tella-transitions` (tella-transitions)
- `skills/motion-and-effects/camera-move-library` (camera-move-library)

WHAT IT LOOKS LIKE
Your clip welded to the music. Cuts land on beats like drum hits. Motion speeds up through the ordinary bits, slows into the big moment, and the drop hits with a scene change and a crash zoom together.

THE BUILD
1. Beat map the track first: beats, accents, the drop. The user sees the map before any cutting.
2. Assign the footage's best moments to accents, scene changes to drops.
3. Ramp inside the shots, cut on the marks.
4. Check eyes closed (every cut feels inevitable), then sound off (the rhythm is still visible).

## With a viral video sample

This orchestration has an exemplar skill. If the user also drops in a viral video they love (for example `viral-video1.mp4`) and says "make it feel like this one," run `skills/publishing/exemplar-clone` first: extract that video's pacing, motion graphics, keyframe easing, caption system, and sound, then build this effect using those measured settings instead of the defaults. The effect stays Drop the Beat; the feel comes from their sample.

## The prompt

Type: `Work in this folder: [YOUR FOLDER]. Analyse [YOUR VIDEO FILE] and create a Drop the Beat effect with this track: [YOUR MUSIC FILE]. Show me the beat map and your plan before you edit, and only edit after I say yes.`
