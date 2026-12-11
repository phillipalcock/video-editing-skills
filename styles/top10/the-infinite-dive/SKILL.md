---
name: the-infinite-dive-orchestra
description: The Infinite Dive: a complete orchestration for 20 to 30 seconds of raw footage. Parent style: droste-zoom skill-led. Triggers on "the infinite dive", or a request matching its input.
---

# The Infinite Dive

An orchestration in the Video Editing Skills hub. It runs on 20 to 30 seconds of raw footage: small input, finished short. Like every hub orchestration, it analyses first, shows a plan, and edits only after the user approves.

## Skills this orchestration installs

- `skills/motion-and-effects/droste-zoom` (droste-zoom)
- `skills/motion-and-effects/zoom-blur` (zoom-blur)
- `skills/motion-and-effects/tella-camera-moves` (tella-camera-moves)
- `skills/motion-and-effects/camera-move-library` (camera-move-library)

Input: 20 to 30 seconds of footage, or one strong still, containing a frame inside the scene: a screen, a photo, a window, a poster. Output: a zoom that dives into the frame inside the frame, forever.
## Workflow
1. Find the nested frame and confirm the footage resolution survives the dive; if not, generate the inner frames instead and say so.
2. Build the dive: steady acceleration, no wobble, the inner scene revealed as a new scene, not a blur.
3. Land the dive on the reveal: the product, the result, the punchline, at the deepest level.
4. Loop option: end the dive where it began for a seamless loop (the loop-and-sound style).
5. Check: no judder, no pixel mush at the deepest point.

## The prompt

Type: `Use the The Infinite Dive orchestration on this clip. Analyse it first, show me your plan, and edit only after I say yes.`
