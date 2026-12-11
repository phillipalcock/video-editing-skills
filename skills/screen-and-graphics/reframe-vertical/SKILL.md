---
name: reframe-vertical
description: Convert wide footage to vertical (or any new ratio) with subject tracking, so the speaker and the action stay in frame. Triggers on "make it vertical," "reframe," "9:16 version," "crop for Shorts."
---

# Reframe Vertical

A centre crop is how speakers lose their heads. This skill reframes with intent.

## Workflow

1. **Analyse the source.** Where is the subject, and does the subject move? Use face and subject detection across the whole clip, not one frame, and build a position track.
2. **Choose the strategy per clip:**
   - Subject mostly still: a fixed crop on the subject, set once.
   - Subject moves: a tracked crop that follows, with smoothed movement (the crop window glides, it never jumps or jitters).
   - Two subjects or subject plus screen: split layout (the Top 10 Showcase Effect pattern) instead of a crop. Cropping a two-shot into one face is a loss, not a reframe.
   - Screen recordings: crop to the active region and zoom on interaction points (see tutorial-to-shorts), never shrink the whole screen.
3. **Safe zones.** Keep faces out of the top and bottom platform UI zones. Captions sit in the lower safe third, clear of the subject's mouth.
4. **Check at five frames**: the widest movement, the closest gesture, the first frame, the last frame, and any frame where a second person enters. A hand or chin cut off in any of them fails the reframe.

## Rules

- Never upscale a crop beyond 150 percent of its source pixels. A softer wide shot beats a crunchy zoom.
- The reframe is a separate deliverable. The original ratio master is always kept.

## Low-resolution sources: the fallback layout

The 150 percent upscale limit does not bend for small sources. When the subject panel is too small to fill its slot inside the limit (common with 720p recordings, where a face panel may be only 250 to 400 px wide), do not upscale past the limit and do not ship a crunchy face. Use the fallback:

- The background is the source frame itself, scaled to fill, blurred and darkened.
- The subject sits in a centred card at its honest size (up to the 150 percent limit), with the style pack's border or shadow.
- Captions go under the card, in the blurred zone, where nothing competes with them.

The plan states when the fallback is in use and why, before building, so the layout the user approves is the layout that ships.

## No dead space

Whatever the layout, the frame is full. If a fallback card leaves more than about 15 percent of the frame as empty blur or black, the layout is wrong: enlarge the face card to fill its zone, enlarge the proof region, or switch to the face-forward split (face large below, proof strip above). Dead space reads as unfinished, and it is the first thing a viewer feels without knowing why.

## The user-approved upscale

The 150 percent limit is the default, not a wall. A true full-screen face from a 1080p source is about 1.78x, and sometimes that is the right call. The path: the plan raises the factor per layout at plan time, the user approves or declines, and the approved factor is recorded in `delivery.md`. What is banned is exceeding the limit silently. Note the opposite case too: a face panel that is already 9:16 (for example 608x1080) needs no fallback at all, just scale to fill.

## Crop edges

A crop rectangle must not slice through a text line, a title underline, or a UI edge. Fragments at crop edges ("ns" of a title, a yellow sliver of an underline) were the top cause of re-renders in run 2. Check every crop by reading its edge pixels on the layout test sheet before rendering.
