---
name: motion-system
description: The hub's motion physics: named easing curves with numbers, keyframe templates for the common moves, the render route per effect, and the motion budget. Every motion skill follows it. Triggers on "motion system," "easing," "keyframe," "how smooth," "animation timing."
---

# Motion System

"Smooth" is not a spec. This file is the spec: curves with numbers, templates with frame counts, and a budget that stops excitement becoming seasickness.

## The curves (cubic-bezier values, use them exactly)

- **Hub S-Curve** (the default for zooms, pans, and graphic moves): `cubic-bezier(0.45, 0, 0.15, 1)`. Slow in, fast middle, slow out. This is the curve the exemplar-clone skill measures against.
- **Ease-Out Snap** (elements arriving: callouts, cards, words): `cubic-bezier(0.16, 1, 0.3, 1)`. Fast arrival, long settle.
- **Pop** (key words, numbers, ticks and crosses): scale from 0.8 to 1.05 to 1.0 over 9 frames at 30fps, ease-out. Overshoot once, settle once.
- **Linear** (only for constant motion: tickers, slow background drift, loading bars). Never for a zoom or a pan that starts and stops in shot.
- **Cut** (no curve): hard cuts are motion too. A graphic that should feel instant gets 0 frames of animation, not a fast fade.

## Keyframe templates (at 30fps; scale proportionally at 60)

- **Punch-in**: scale 1.0 to 1.35 over 12 frames, Hub S-Curve, hold at least 30 frames before any release.
- **Rise and settle** (lower thirds, captions blocks): rise 40px and fade in over 10 frames, Ease-Out Snap.
- **Zoom to proof** (Showcase Effect): scale to the proof region over 15 frames, Hub S-Curve, **hold only while the claim is spoken**, then release. A zoom held past its sentence crops the picture for no reason (one real run cropped a slide title for 12 seconds). Snap back on the cut, not on a reverse zoom, unless the plan says otherwise.
- **Slide and lock** (panels, split screens): slide over 12 frames, Ease-Out Snap, with a 2-frame overshoot of 4px maximum.
- **Number count-up**: 20 frames, linear count, ease-out on the final digit only.
- **Draw-in** (diagrams, chalk): stroke drawn over the time the voice takes to name the element, plus 6 frames. Never faster than the words.

## Render routes

- **Captions, callouts, cards, split layouts**: Remotion or the editor's native graphics (Tella skills where the video lives in Tella). Text is always rendered as text or vector, never baked into a generated image.
- **Zooms, pans, reframes on footage**: FFmpeg zoompan or the editor's transform keyframes, using the curves above (approximate the bezier with the tool's easing presets and name the approximation in the delivery notes).
- **Diagrams and chalk**: SVG or canvas draw-in rendered to video, stroke timing from the word timestamps.

## The motion budget

- Educational cuts: at most one fast move (under 15 frames) per 3 seconds.
- Hype cuts: at most one per 1.5 seconds.
- Hooks (first 3 to 5 seconds) are exempt by design, and only there: a graphic event at least every second is the hook's job.
- Two moves at once is one too many, except a caption event plus one graphic move.

## Rules

- Every animation in a delivery can be named: its template and its curve. An animation the maker cannot name was improvised, and improvised motion is re-done to template.
- Match the sample, not this file, when exemplar-clone has produced a style sheet. The style sheet's measured curves win, and the difference is noted.

## Entrances and event timing (learned from real renders)

- **Entrances in a Short start almost settled**: entrance animations begin at about 85 percent of their final state, never from empty. Frame 0 must already show the layout, because frame-grid QA requires the claim or the layout visible in frame one or two. A build-up from nothing is a long-form device; in a Short it reads as a broken first frame.
- **Badges and overlays end on the next cut**, exactly, never on a fixed offset like "plus 0.2s". A badge that outlives its stitch by five frames sits on top of the next sentence's captions.
- **Performance**: blur and shadow effects render at quarter resolution and scale up, and static shadows are cached. A full-res blur on a 1080x1920 canvas has cost a real run 0.67s per frame before anyone noticed.

- **Pushes on legible text are capped at 2 percent** (1.00 to 1.02). A 10 percent push on a slide or list crops its own first and last lines as it grows. Bigger pushes belong on faces and pictures, never on text the viewer is reading.
