---
name: trailer-in-30-orchestra
description: The Trailer Cut: a Top 10 orchestration in the Video Editing Skills hub, built for 20 to 30 seconds of raw footage. Triggers on "analyse this video and create a Trailer Cut effect", "The Trailer Cut", or a request matching what it makes.
---

# The Trailer Cut

A Top 10 orchestration in the Video Editing Skills hub. Small input, finished short: 20 to 30 seconds of raw footage in, one effect out. The user asks in plain words: **"Work in this folder: [YOUR FOLDER]. Analyse [YOUR VIDEO FILE] and create a Trailer Cut effect."** The agent does the rest: analyse first, show a plan, edit only after the user says yes.

## Skills this orchestration installs

- `skills/publishing/exemplar-clone` (exemplar-clone) - optional: clone the feel of a viral video sample into this effect

- `skills/motion-and-effects/tella-camera-moves` (tella-camera-moves)
- `skills/motion-and-effects/camera-move-library` (camera-move-library)
- `skills/motion-and-effects/tella-transitions` (tella-transitions)
- `skills/screen-and-graphics/tella-data-callouts` (tella-data-callouts)

WHAT IT LOOKS LIKE
Your footage, cut like a game trailer. A shot every 3 seconds. Neon or golden grade. Camera always moving: dives, low tracking, push-ins. Then the last shot slams into slow motion and stops dead. Silence. Fade.

THE BUILD
1. Analyse the clip: map your footage onto the trailer slots (wide opener, low movement, close detail, peak, slow stop). Missing slots are flagged, not faked.
2. Cut to the grammar, grade to the palette, stat callouts only where they thrill (speed, place, name).
3. Check: the rhythm never breaks. No shot outstays 3 seconds except the final stop.

## With a viral video sample

This orchestration has an exemplar skill. If the user also drops in a viral video they love (for example `viral-video1.mp4`) and says "make it feel like this one," run `skills/publishing/exemplar-clone` first: extract that video's pacing, motion graphics, keyframe easing, caption system, and sound, then build this effect using those measured settings instead of the defaults. The effect stays The Trailer Cut; the feel comes from their sample.

## The prompt

Type: `Work in this folder: [YOUR FOLDER]. Analyse [YOUR VIDEO FILE] and create a Trailer Cut effect. Show me your plan before you edit, and only edit after I say yes.`
