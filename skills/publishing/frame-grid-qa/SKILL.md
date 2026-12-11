---
name: frame-grid-qa
description: The final visual check on every hub video: a contact sheet of frames from the finished render, checked against a written list before delivery. Triggers on "QA," "check the video," "frame grid," "final check."
---

# Frame Grid QA

An agent cannot watch a video the way a person does. It can read a grid of frames, and a grid does not lie. Every hub delivery ends here. (This is the lesson of Cole Medin's edit-video pipeline: every stage ends in a check the agent can actually read.)

## Before any full render: the layout test sheet

Run `tools/layout_test.py plan.json` and read the sheet: one still per layout at the start, middle, and end of its push. Run 2 needed eight full renders because layout problems (clipped titles, caption collisions, crop-edge fragments) were found one at a time. The test sheet finds them in one image. No full render happens before the sheet is read.

## Workflow

1. From the **finished render** (never the timeline), extract a contact sheet: one frame every second, plus the exact frames of the hook (0, 1, 2, 3 seconds), every graphic event, and the end card.
2. Check the grid against this list, item by item:
   - Hook frame: the claim or the result is visible in frame one or two
   - No frame has a graphic covering the thing being talked about
   - No half-drawn graphics, flash frames, or transition mid-states that look like errors
   - Captions are inside the safe zone in every frame they appear, and never cover a mouth
   - Faces are whole: no crop through a chin, forehead, or gesturing hand
   - Numbers and text on screen match the transcript and the plan
   - The end card is complete and readable in its frame
3. Failures are fixed in the skill that made that layer, the video is re-rendered, and a new grid is made. Checking the same render twice is not a fix.
4. The grid is delivered with the video. "I checked it" without the grid is not a check.

## Rules

- The grid comes from the exported file the user will upload, at the export preset they will use. A check on any other file checks nothing.

## Known limits, named

"Faces whole" is judged against the source: if the recording itself clips the hat or the chin, the delivery notes name it as a source limit rather than a layout failure, and the recording guide is the fix for next time.
