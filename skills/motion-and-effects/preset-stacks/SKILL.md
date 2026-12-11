---
name: preset-stacks
description: Chain small video effects into named stacks: one depth effect, one typography style, one film finish, applied in a single request. Triggers on "preset stack," "stack effects," "apply a look stack," or a stack name.
---

# Preset Stacks

Modern short-form looks are stacks, not single effects: something behind the person, a caption treatment, and a finish over everything. This skill is the router: the user names a stack (or individual presets), and it applies them in the fixed order below, because order changes the result.

## The order, always

1. **Depth layer** (behind the subject): spotlight text, orbiting icons, shoutout rain, lineup
2. **Typography layer** (the words): karaoke pop, kinetic zoom, kinetic bounce, pastel word, typewriter HUD, glitch title
3. **Data layer** (the proof): stats split, comparison grid, split headline, checklist, timeline
4. **Finish layer** (over everything): film noise, halation glow, film burn, VHS CRT, cinema bars, moody LUT
5. **Motion joins** (between shots): whip pan, crash zoom, parallax push, beat flash

A stack has at most one preset per layer. Two finishes or two typography styles in one stack is a mess, not a look.

## Named stacks

- **Agent Demo Stack**: spotlight text + karaoke pop + stats split + cinema bars. The hub benchmark look.
- **Teacher Stack**: lineup + pastel word + checklist + no finish. Calm, legible, nothing behind the words that matters.
- **Hype Stack**: orbiting icons + kinetic bounce + comparison grid + halation glow + crash zooms.
- **Documentary Stack**: no depth + typewriter HUD + timeline + film noise + cinema bars.
- **Music Stack**: shoutout rain + glitch title + no data + VHS CRT + beat flashes.

## Workflow

1. Name the stack or the presets. If a preset does not exist in the hub yet, say so and offer the closest one.
2. Transcribe and get word-level timestamps first. Every typography preset locks to real timestamps, never to guesses.
3. Render at 1080x1920, 60fps where the tool supports it, with platform safe zones respected: no hook text where TikTok, Reels, or Shorts put their own UI.
4. Check the stack on three frames (opening, busiest moment, end card): subject readable, words readable, finish not eating detail.
5. Deliver with the stack named in the file name, so stacks can be compared side by side.

## Rules

- Captions are timed to the transcript. A preset that drifts from the spoken word is rebuilt, not shipped.
- The finish layer is always last and always the lightest touch that reads.
