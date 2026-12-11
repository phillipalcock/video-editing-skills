---
name: grade-presets
description: Three named colour looks with actual settings, so hub videos share a finish: Clean Educator, Neon Agent, Warm Film. Triggers on "colour grade," "make it look," "grade presets," "LUT."
---

# Grade Presets

A grade is settings, not a vibe. Apply in the editor or in FFmpeg (the values translate: contrast and saturation are multipliers, temperature is a white balance shift).

## Clean Educator (teaching, talking head, tutorials)

- Contrast 1.05, saturation 1.05, exposure corrected to skin first
- White balance neutral: what was white in the room is white on screen
- Skin tones protected: no hue shift on faces, sharpening light (0.2) because screens and slides must stay readable
- The test: a student watching on a cheap phone in daylight can read everything

## Neon Agent (AI demos, news, hype)

- Contrast 1.15, saturation 1.2, shadows pushed toward teal, highlights toward magenta or warm white
- Blacks crushed slightly (lift minus 0.03), glow on highlights (halation at low strength)
- Screens in shot stay true: grade the room, mask the monitor if the grade bends its colours

## Warm Film (stories, nostalgia, launches with heart)

- Contrast 1.08, saturation 0.92, temperature warmer by roughly 400K
- Highlights roll off soft, grain added at low strength (fine, animated, never frozen)
- Fades go to warm black, not grey

## Rules

- One grade per video, named in the delivery. Mixed grades inside one video are a mistake, except era styles (VHS, camcorder) which are their own grade and are labelled as such.
- Grade after the cut, before captions. Captions are rendered over the graded picture and are never graded themselves.
- If the source is badly exposed or white-balanced, fix that first and say so. A preset over broken footage is lipstick, and the delivery notes name the fix.
