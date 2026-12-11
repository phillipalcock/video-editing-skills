---
name: camcorder-old-school-style
description: Make a video feel like genuine early-2000s consumer DV home video: timestamp, autofocus hunting, handheld shake, era-locked props. Triggers on "old school camera," "camcorder," "2000s home video," "DV look."
---

# Old School Camcorder Style

The technique that makes this work, from the viral camcorder vlogs: name the camera, keep its flaws, and ban everything invented after the era. It must feel like genuine home video, not a modern video with a retro filter.

## Skills this style installs

- `skills/motion-and-effects/camcorder-hud` - the camcorder overlay: REC dot, timestamp, battery, tape counter
- `skills/motion-and-effects/retro-footage-looks` - the DV grade: softness, colour bleed, exposure pumping

## The era lock

- Camera language in every instruction: "early-2000s consumer DV camcorder, friend casually recording, heavy handheld shake, imperfect framing, frequent autofocus hunting, lens breathing, exposure pumping."
- Era audit: list everything in frame and remove or replace anything from after the chosen year (phones, cars, screens, packaging, clothes logos).
- Sound: natural ambient sound only for generated scenes. No music, no sound design, no narration, unless the user asks to break the rule.
- The timestamp is the scene's date, formatted as the camera would print it.

## Workflow

1. Choose the year and lock it. Write the era audit for the footage or the generation prompts.
2. Apply the HUD and the DV grade. Add shake and autofocus hunting where the tool supports it; where it does not, say so rather than faking it with a blur.
3. Check: pause on any frame. If anything in it postdates the year, the clip fails.
