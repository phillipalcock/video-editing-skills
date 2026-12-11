---
name: loading-screen-legend-orchestra
description: The GTA Drop: a Top 10 orchestration in the Video Editing Skills hub, built for 20 to 30 seconds of raw footage. Triggers on "analyse this video and create a GTA Drop effect", "The GTA Drop", or a request matching what it makes.
---

# The GTA Drop

A Top 10 orchestration in the Video Editing Skills hub. Small input, finished short: 20 to 30 seconds of raw footage in, one effect out. The user asks in plain words: **"Work in this folder: [YOUR FOLDER]. Analyse [YOUR VIDEO FILE] and create a GTA Drop effect."** The agent does the rest: analyse first, show a plan, edit only after the user says yes.

## Skills this orchestration installs

- `skills/publishing/exemplar-clone` (exemplar-clone) - optional: clone the feel of a viral video sample into this effect

- `skills/text-and-titles/tella-title-cards` (tella-title-cards)
- `skills/screen-and-graphics/tella-screen-callouts` (tella-screen-callouts)
- `skills/text-and-titles/caption-presets` (caption-presets)
- `skills/publishing/tella-anti-slop` (tella-anti-slop)

WHAT IT LOOKS LIKE
Your best frame freezes and turns into a painted game poster: bold outlines, sunset panels sliding in, your name in heavy block type, a loading bar filling underneath. Then the poster RIPS away into your clip, a small game HUD lives in the corners, and at your win moment a MISSION PASSED card slams in.

THE BUILD
1. Analyse the clip: find the hero frame (confident pose, strong light) and the win moment.
2. Generate the painted poster from the hero frame. Original art in the style, never game logos, fonts, or music.
3. Build the drop: poster, loading bar, rip into the clip, corner HUD, one card only.
4. Check: the gag frames the content, it never covers your face, captions, or the point.

## With a viral video sample

This orchestration has an exemplar skill. If the user also drops in a viral video they love (for example `viral-video1.mp4`) and says "make it feel like this one," run `skills/publishing/exemplar-clone` first: extract that video's pacing, motion graphics, keyframe easing, caption system, and sound, then build this effect using those measured settings instead of the defaults. The effect stays The GTA Drop; the feel comes from their sample.

## The prompt

Type: `Work in this folder: [YOUR FOLDER]. Analyse [YOUR VIDEO FILE] and create a GTA Drop effect. Show me your plan before you edit, and only edit after I say yes.`
