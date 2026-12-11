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
