---
name: drop-the-beat-orchestra
description: Drop the Beat: a complete orchestration for 20 to 30 seconds of raw footage. Parent style: beat-sync variant. Triggers on "drop the beat", or a request matching its input.
---

# Drop the Beat

An orchestration in the Video Editing Skills hub. It runs on 20 to 30 seconds of raw footage: small input, finished short. Like every hub orchestration, it analyses first, shows a plan, and edits only after the user approves.

## Skills this orchestration installs

- `skills/cutting/beat-map` (beat-map)
- `skills/motion-and-effects/tella-transitions` (tella-transitions)
- `skills/motion-and-effects/camera-move-library` (camera-move-library)

Input: 20 to 30 seconds of raw footage plus one music track the user has the rights to use. Output: every cut on the beat, ramps into the drop.
## Workflow
1. Beat map the track first (the beat-map skill): beats, accents, the drop. Show the map.
2. Assign the footage's best moments to accents, scene changes to the drop.
3. Speed ramp inside shots: slow into the big moment, fast through the ordinary, real time on the point.
4. Check with eyes closed (every cut feels inevitable) and sound off (the rhythm is visible).

## The prompt

Type: `Use the Drop the Beat orchestration on this clip. Analyse it first, show me your plan, and edit only after I say yes.`
