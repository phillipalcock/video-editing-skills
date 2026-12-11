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
