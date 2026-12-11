---
name: time-machine-03-orchestra
description: Time Machine '03: a complete orchestration for 20 to 30 seconds of raw footage. Parent style: camcorder-old-school variant. Triggers on "time machine '03", or a request matching its input.
---

# Time Machine '03

An orchestration in the Video Editing Skills hub. It runs on 20 to 30 seconds of raw footage: small input, finished short. Like every hub orchestration, it analyses first, shows a plan, and edits only after the user approves.

## Skills this orchestration installs

- `skills/motion-and-effects/camcorder-hud` (camcorder-hud)
- `skills/motion-and-effects/retro-footage-looks` (retro-footage-looks)
- `skills/motion-and-effects/camera-move-library` (camera-move-library)

Input: any 20 to 30 seconds of raw footage. Output: the same seconds as genuine 2003 home video.
## Workflow
1. Era audit: list everything visible that did not exist in 2003. Modern phones, cars, and screens are flagged to the user, cropped out where possible, or the year is moved.
2. Apply the camcorder HUD: REC dot, running timestamp in camera format, battery icon.
3. Apply the DV grade: softness, colour bleed, exposure pumping, handheld drift.
4. Sound stays natural. No modern caption styles: period typeface or none.
5. Check: freeze any frame. If anything in it postdates 2003, it fails.

## The prompt

Type: `Use the Time Machine '03 orchestration on this clip. Analyse it first, show me your plan, and edit only after I say yes.`
