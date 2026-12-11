---
name: style-pack
description: The hub's shared visual identity for text: named fonts, sizes, colours, and speaker colours, so every video a user makes looks like it came from the same studio. Triggers on "style pack," "fonts," "caption look," "brand text."
---

# Style Pack

One user, one look. Before the first captioned video, set the pack. Every caption, title, and callout skill reads it.

## The defaults (change once, applies everywhere)

- **Caption font**: a heavy grotesque (Archivo Black, Montserrat ExtraBold, or Anton, all free on Google Fonts; install one so every machine renders the same captions, `tools/caption_render.py` looks for them by name). One font for captions, a different voice is a different channel.
- **Caption size**: sized to the frame, not fixed pixels. Cap height about 4.5 percent of frame height at 1080x1920. Key-word highlight in the pack's accent colour.
- **Colours**: text white, pill or shadow black at 80 percent, accent one colour only (the user's brand colour). Speaker colours for multi-voice captions: accent for the host, a second fixed colour for guests.
- **Titles**: the same family at display weight. Title cards use the pack's background colour or the footage grade, never a third look.
- **Numbers and callouts**: the accent colour and the caption font. A callout in a new font is a bug.

## Workflow

1. If the project has a `style-pack.md`, read it and follow it exactly.
2. If not, propose the defaults with the user's brand colour, show one sample frame, and save the approved pack as `style-pack.md` in the project.
3. Every text skill states which pack it used in its delivery notes.

## Rules

- A style pack changes only when the user changes it, and the change is dated in the file. Mid-series changes make a series look broken.
