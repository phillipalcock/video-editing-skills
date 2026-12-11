---
name: talking-head-polish-orchestra
description: Take a raw talking head recording and return it tightened, laid out, and captioned: retakes and mistakes removed, filler tightened, punch-ins and layouts where they help. Triggers on "polish my talking head," "clean up this recording," "edit my video of me talking."
---

# Talking Head Polish Orchestra

Input: a raw talking head recording in Tella. Output: one clean, watchable video, ready for titles or export.

## Skills this orchestra installs

- `skills/cutting/tella-remove-mistakes` - find retakes and false starts, cut the approved ones
- `skills/cutting/tella-auto-cut` - tighten filler words and silent pauses, clean the seams
- `skills/cutting/tella-auto-layouts` - layout changes, punch-ins, cutaways
- `skills/motion-and-effects/tella-camera-moves` - zooms with a reason: to read, to follow, to emphasise
- `skills/cutting/tella-audio-sync` - only when lip sync is off: measure and shift
- `skills/cutting/tella` - the core Tella workflow that drives the edits

## Workflow

1. Find the mistakes and retakes. Show the list; the user approves the cuts. Nothing is cut on a guess.
2. Auto-cut the approved version: filler and pauses tightened, deliberate pauses and laughs kept.
3. Layouts and camera moves: a punch-in on the emphatic lines, a layout change when a screen or graphic joins, back out when it leaves.
4. Sync check on a spoken close-up. Fix only if it is actually off.
5. Check: no cut lands mid-word, no punch-in is too short to read, the first 10 seconds have no dead air.
6. Deliver the polished video plus a one line summary of what was cut and tightened.

## Rules

- Meaning never changes. Tightening removes time, not content.
- If the recording is not in Tella, say so and offer the local route (transcribe, cut list, FFmpeg) instead of pretending these skills apply.

## The prompt

Copy this into Claude Code (or your agent) and name your recording in Tella.

```
Use the talking head polish orchestra from the video-editing-skills hub on this Tella recording: [VIDEO NAME OR LINK]

CONTEXT
This is a raw talking head recording of me. I want it back tightened and watchable, with my meaning unchanged. Tightening removes time, never content.

WORKFLOW
1. Read the hub manifest and install only the skills this style needs. List what you installed.
2. Find the retakes, false starts, and mistakes. Show me the list with timestamps. DO NOT cut anything until I approve the list.
3. Cut the approved mistakes, then tighten filler words and silent pauses. Keep deliberate pauses, emphasis, and laughs.
4. Apply layouts and camera moves: punch in on the emphatic lines, change layout when a screen or graphic joins, come back out when it leaves. Every move needs a reason: to read, to follow, or to emphasise.
5. Check lip sync on a spoken close-up. Fix it only if it is actually off, and tell me the offset you applied.
6. Run the checks, fix what fails, then deliver.

CHECKS BEFORE YOU DELIVER
- No cut lands mid-word, and no seam sounds clipped.
- No punch-in is too short to read.
- The first 10 seconds contain no dead air.
- Nothing I said has been reordered or removed except the cuts I approved.

RULES
- If the recording is not in Tella, stop and tell me, and offer the local route (transcribe, cut list, FFmpeg) instead of improvising.

DELIVER: the polished video and a one line summary of what was cut and tightened.
```
