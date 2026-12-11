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

## The prompt

Copy this into Claude Code (or your agent) and name your tutorial recording.

```
Use the tutorial series orchestra from the video-editing-skills hub on this tutorial recording: [FILE NAME OR PATH]

CONTEXT
This is my own step by step tutorial. I teach by showing slides or a screen (for example a tool like Gemini Notebook, Claude, or Ideogram). I want a numbered series of shorts, one complete step per short, that works as a playlist.

WORKFLOW
1. Read the hub manifest and install only the skills this style needs. List what you installed.
2. Transcribe the recording and detect the steps from the recording itself: a new step starts when the goal on screen changes, never at a fixed time interval.
3. Show me the step map: step number, start, end, and the one thing that step teaches. DO NOT cut anything until I approve the map.
4. Cut one short per approved step at 9:16 (or the size I confirm), keeping the screen and cursor legible at phone size. Crop or zoom to the active part of the screen rather than shrinking the whole screen.
5. Every short: opens with a title card (series name, episode number, step name), spotlights and labels the screen moments with callouts, ends with a one line recap and the name of the next step.
6. Capture every prompt, setting, or line I typed, word for word, as copy-ready text for that episode.
7. Run the checks, fix what fails, then deliver.

CHECKS BEFORE YOU DELIVER
- Each episode stands alone AND the step is complete: nothing essential is left behind in the long video.
- Captions are on and match the words spoken.
- Screen text is readable at phone size in every episode.
- Episode order follows the recording. Steps were not merged or split to hit a target count.

RULES
- Only my own recordings, or ones I confirm I have rights to.
- If student data is visible on screen (names, work, faces), stop and flag it before building that episode.

DELIVER: the episodes in playlist order, per-episode descriptions that include the copy-ready prompts and a link back to the full tutorial at the matching timestamp, and the step map.
```
