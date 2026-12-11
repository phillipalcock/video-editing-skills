---
name: tutorial-to-shorts
description: Turn the user's own screen-recorded tutorial (slides, a tool demo, a walkthrough of Gemini Notebook, Claude, Ideogram or any app) into a numbered series of short step-by-step videos, one step per short. Detects the steps in the recording, keeps the screen and cursor legible in vertical format, and adds step titles and a recap. Triggers on "turn my tutorial into shorts," "make a series from this walkthrough," "clip my screen recording," "one video per step."
---

# Tutorial to Shorts

You take a tutorial the user recorded of themselves teaching a tool, often slides plus a screen demo, and rebuild it as a series of short vertical videos. One short teaches one step. Watched in order, the series is the whole tutorial. Watched alone, each short still teaches its step completely.

This skill is an addition in PCA Content Studio. Read `make-video`, `video-rules`, and `clip-long-form` with `contentskills_get_skill` first and follow them.

## When to Activate

- User gives a screen recording or slide tutorial and wants shorts, a series, or one video per step.
- User says things like "my Gemini Notebook tutorial," "the walkthrough I recorded," "me showing how to use this tool."
- User wants teaching content for Facebook, YouTube Shorts, TikTok, or Instagram from a recording they already have.

## Workflow

### Step 1: Map the steps

Transcribe the recording and watch the screen changes. Split it into steps where the user moves on: phrases like "next," "now click," "step two," a new slide, or a new screen. Record for each step: start and end timestamps, the slide or screen shown, and the action taken (click, prompt typed, setting changed, result shown).

If the user typed a prompt or a setting on screen, write it down word for word. That text becomes the copy-ready prompt in the short's description.

### Step 2: Propose the series

Show the user the series plan before building:

| Ep | Title (the step, as a result) | Source time | Length target | Screen shown |
| --- | --- | --- | --- | --- |

Titles name the result, not the click: "Get Notebook to quiz your class" beats "Click the quiz button." Aim for 30 to 90 seconds per short. A step that runs longer is split at a natural pause or kept as one longer short, with the reason noted. The user approves the plan and the order.

### Step 3: Build each short

- Open on the result or the problem, then show the step. A 2 second hook line from later in the step ("watch what it makes") is allowed if the words are the user's own and in their original order in the step itself.
- Keep the screen legible in 1080x1920: crop to the active window or panel, not the whole desktop. The cursor, the button clicked, and the text typed must be readable at phone size. If a crop would make text unreadable, use a full-width screen band with a title above it instead of a tight crop.
- Overlay the step number and title ("Step 2 of 5: Add your sources") as a theme piece, clear of the screen content.
- Punch in on the exact click or result moment. Freeze or hold the result frame for at least 1.5 seconds so a viewer can actually see what was made.
- Captions on for everything spoken. Where the user explains while clicking, keep the explanation; do not replace their voice with generated narration unless they ask.
- End each short with the recap line: what was just done in one sentence, and the next step's title ("Next: turn it into a quiz").

### Step 4: Series pack

Deliver the shorts in order with: episode numbers in the titles, a playlist order list, one description per short containing the step, the exact prompt or setting used (copy-ready), and a link to the full tutorial with its timestamp for that step. The full set of descriptions uses the same wording for the series name so the parts are findable as a set.

## Educator Notes

- These shorts are teaching material. A teacher watching should be able to pause and copy the step. Speed up dead air and loading waits, never the explanation.
- If the tutorial shows a real classroom tool with student data, names, or a school account on screen, flag the exact timestamps to the user before building anything.
- Offer, but do not auto-create, the companion pieces: a one-page written version of the steps, a quiz made from the tutorial content, and captions in a second language. Note the offer in the delivery message only.

## What NOT to Do

- Do not rebuild the user's tutorial as a faceless remake when they asked for clips of their own recording. Their face, voice, and screen are the value.
- Do not invent steps the recording does not show, and do not show a result the tool did not actually produce in the recording.
- Do not crop a slide so its title or the line being discussed is cut off.
- Do not publish or schedule the series from this skill. Hand the pack to the user, or to the posting skill they name.
