---
name: generated-layer
description: Specify and fill the generated-media slots in a plan (AI video, 3D, generated stills): exact duration and aspect, a prompt template, the stills-then-animate route, and how the edit treats the slot. Triggers on "AI video slot," "generated layer," "fill the slot," when a sample's spectacle is generated media.
---

# Generated Layer

The hub clones editing. When a sample's spectacle is generated media, the plan marks slots. This skill makes those slots fillable in minutes, by the user or by an agent with generation tools.

## The slot spec (written in the plan, per slot)

- **Timing**: start, duration, and the spoken line it plays under.
- **Frame**: aspect (usually the full 9:16 frame or the top split), and what must stay clear (caption zone, face if picture-in-picture).
- **Content**: one sentence of what happens, plus the first frame and last frame described, because generated clips are judged at their ends.
- **Sound**: whether the slot carries its own sound, the bed continues, or a matched effect lands on its key action.

## Filling a slot

1. **Stills first.** Generate the key still (the hero frame) and get it approved or self-checked against the spec before animating anything. A wrong still animated is a wrong clip with motion.
2. **Animate the still** (image-to-video) for the slot's duration, or generate directly when the tool holds character and composition well enough. Character consistency across slots beats spectacle in one slot.
3. **Prompt template**: subject and action, setting, camera move (named, matching the sample's), lighting and grade (matching grade-presets), duration, and the negatives (no text, no watermark, no extra limbs, nothing in the caption zone). Text is never generated inside the image; captions are rendered by the hub.
4. **Slot the clip in** and re-run clone-qa: the slot is scored on how the edit treats it (timing, sound, captions over it), and the generated content is scored separately and honestly.

## Rules

- A slot the user has not filled yet ships as a labelled placeholder frame in drafts, never as a silent gap or a stock clip pretending to be the thing.
- Generated media is labelled in the delivery notes: tool, prompt summary, and which seconds it occupies.
