---
name: tutorial-series-orchestra
description: Turn one step by step tutorial recording (slides or a screen walkthrough, for example showing a tool like Gemini Notebook, Claude, or Ideogram) into a numbered series of shorts, one complete step per short. Triggers on "tutorial series," "turn my tutorial into a series," "one short per step."
---

# Tutorial Series Orchestra

Input: the user's own tutorial recording. Output: a numbered series of shorts that works as a playlist, each episode teaching one complete step.

## Skills this orchestra installs

- `skills/clipping/tutorial-to-shorts` - detect the steps, map them, cut one short per step
- `skills/screen-and-graphics/tella-screen-callouts` - spotlights, labels, numbered steps on screen
- `skills/text-and-titles/tella-title-cards` - one card design across the series: series name, episode number, step name
- `skills/text-and-titles/tella-kinetic-type` - the key line of each step as animated type
- `skills/publishing/every-format-delivery` - sizes and exports per platform

## Workflow

1. Transcribe and map the steps from the recording itself: a new step starts when the goal on screen changes, not at a time interval.
2. Show the step map (step, start, end, the one thing it teaches) for approval before cutting.
3. Cut one short per step. Each short opens with the step name and number, keeps the screen and cursor legible at phone size, and ends with a one line recap and the next step named.
4. Every prompt, setting, or line of code the presenter typed is captured word for word and delivered as copy-ready text with that episode.
5. Check: each episode stands alone, the step is complete (nothing essential left in the long video), captions on and matching.
6. Deliver the series pack: episodes in playlist order, per-episode descriptions linking back to the full tutorial at the right timestamp.

## Rules

- Steps are never merged or split to hit a target count. The recording decides the episode count.
- Student data visible on screen is flagged before anything ships.
- Only the user's own recordings, or recordings they confirm they have rights to.
