---
name: trailer-in-30-orchestra
description: Trailer in 30: a complete orchestration for 20 to 30 seconds of raw footage. Parent style: gta-cinematic variant. Triggers on "trailer in 30", or a request matching its input.
---

# Trailer in 30

An orchestration in the Video Editing Skills hub. It runs on 20 to 30 seconds of raw footage: small input, finished short. Like every hub orchestration, it analyses first, shows a plan, and edits only after the user approves.

## Skills this orchestration installs

- `skills/motion-and-effects/tella-camera-moves` (tella-camera-moves)
- `skills/motion-and-effects/camera-move-library` (camera-move-library)
- `skills/motion-and-effects/tella-transitions` (tella-transitions)
- `skills/screen-and-graphics/tella-data-callouts` (tella-data-callouts)

Input: 20 to 30 seconds of raw footage with movement in it (walking, driving, a place, a product in motion). Output: the same footage cut like a game trailer.
## Workflow
1. Map the footage onto the trailer grammar: wide opener, low tracking moment, close detail, movement peak, slow-motion stop. Flag the slots the footage cannot fill.
2. Cut at roughly 3 second intervals, grade to teal and pink neon or golden sunset, stat callouts sparingly (speed, place, name).
3. End on the slow-motion hard stop, lights or motion streaking, fade.
4. Check: the rhythm never pauses for a talking head longer than one slot.

## The prompt

Type: `Use the Trailer in 30 orchestration on this clip. Analyse it first, show me your plan, and edit only after I say yes.`
