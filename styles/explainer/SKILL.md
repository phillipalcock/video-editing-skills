---
name: explainer-orchestra
description: Build an explainer video where diagrams, numbers, and product screens animate in time with the explanation. Triggers on "explainer," "explain this with graphics," "animated diagram video."
---

# Explainer Orchestra

Input: a script, or a recorded explanation. Output: one explainer video with one consistent motion style.

## Skills this orchestra installs

- `skills/publishing/tella-plan-video` - one point, word for word script, storyboard per line
- `skills/motion-and-effects/tella-motion-design` - one look per video: typeface, palette, easing, timing
- `skills/screen-and-graphics/tella-explainer-graphics` - the diagram builds as it is explained
- `skills/screen-and-graphics/tella-data-callouts` - numbers shown big, timed to the word
- `skills/screen-and-graphics/tella-ui-redraw` - product screens redrawn natively and animated
- `skills/motion-and-effects/tella-transitions` - transitions fitted to each cut, checked for flash frames

## Workflow

1. Plan: one point for the whole video, the script word for word, a storyboard line per sentence naming what is on screen at that moment.
2. Set the motion design once: typeface, palette, easing, and how long moves take. Every graphic in the video follows it.
3. Build the graphics against the storyboard: each diagram assembles in the order the voice explains it, each number lands on its spoken word.
4. Transitions only where the topic changes. Check every transition frame by frame for flashes and half-drawn states.
5. Final check: watch with the sound off (the story still reads) and listen with the screen off (nothing essential is only visual).
6. Deliver the video, the script, and the storyboard, so the user can re-cut it later.

## Rules

- One visual look per video. A graphic that breaks the design system is rebuilt, not shipped.
- A diagram never shows a step before the voice reaches it.

## The prompt

Copy this into Claude Code (or your agent) and paste your script, or name your recorded explanation.

```
Use the explainer orchestra from the video-editing-skills hub.

INPUT: [PASTE SCRIPT, OR NAME THE RECORDED EXPLANATION]

CONTEXT
I want one explainer video where the graphics build in time with the explanation. One point, one visual look, nothing decorative that does not teach.

WORKFLOW
1. Read the hub manifest and install only the skills this style needs. List what you installed.
2. Plan first: state the one point of the whole video in one sentence, finalise the script word for word, and write a storyboard with one line per sentence naming exactly what is on screen at that moment. Show me the plan. DO NOT build anything until I approve it.
3. Set the motion design once: typeface, palette, easing curve, and move durations. Every graphic in the video follows this design. Show me one sample graphic for approval before building the rest.
4. Build the graphics against the storyboard: each diagram assembles in the order the voice explains it, each number lands on its spoken word, product screens are redrawn natively so they animate cleanly.
5. Transitions only where the topic changes. Check every transition frame by frame for flash frames and half-drawn states.
6. Run the checks, fix what fails, then deliver.

CHECKS BEFORE YOU DELIVER
- Sound off: the story still reads from the visuals alone.
- Screen off: nothing essential is only visual, the voice carries it.
- No diagram shows a step before the voice reaches it.
- Every graphic matches the one design system. A graphic that breaks it gets rebuilt, not shipped.

DELIVER: the video, the final script, and the storyboard, so I can re-cut it later.
```
