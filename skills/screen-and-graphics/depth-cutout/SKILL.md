---
name: depth-cutout
description: Cut the speaker out of their background so text, icons, and graphics can live behind them: glowing text behind the person, 3D icons orbiting the speaker, elements passing behind and in front. Triggers on "text behind me," "behind the person," "orbit icons," "cut me out."
---

# Depth Cutout

The effect that makes a talking head look produced: the person is separated from the background, and the graphic layer sits between the two.

## What it makes

- **Spotlight text**: the headline glowing behind the speaker, revealed as they say it
- **Orbit**: 3D icons or product shots circling the speaker slowly
- **Shoutout rain**: comments, names, or logos falling behind the speaker
- **Lineup**: the speaker in front of a wall of the things they are listing

## Workflow

1. Segment the speaker from the background on every frame (the editing tool's subject mask, or a segmentation model in the local pipeline). Check the mask on hair, hands, and glasses: the three places masks fail.
2. Build the behind-layer graphic at full frame size. The speaker will cover the middle of it, so key content sits in the outer thirds or is timed to reveal when the speaker moves or shrinks.
3. Composite: background, graphic layer, speaker. Add a soft shadow or rim light on the speaker so the composite reads as one scene, not a sticker.
4. For orbit: icons move slowly (a full circle takes 6 to 10 seconds), never crossing the face, and pause on the icon being talked about.
5. Check on the busiest frame and on a hand-gesture frame. Fingertips over the graphic must stay clean: no halo, no eaten edges.

## Rules

- The graphic behind the person never carries information the viewer must read in full while the person covers it. Headlines reveal as the speaker steps aside, shrinks, or the line completes.
- If the mask cannot hold the edges (busy background, fast movement), say so and use a panel layout instead. A bad cutout is worse than no cutout.
