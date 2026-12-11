---
name: era-packs
description: Generation prompt specs for the looks that are generated, not filtered: PS2 retro 3D, anime cel, Frutiger Aero, claymation. Triggers on "PS2 style," "anime style," "claymation," "Frutiger Aero," "make it look generated in the style of."
---

# Era Packs (Generation Styles)

These four looks cannot be graded onto real footage convincingly. They are generated: stills or clips produced from prompt specs, then edited with the hub's normal skills. Each spec is written to paste into an image or video generator, with the style block kept identical across a whole video so the look does not drift.

## PS2 Retro 3D
Style block: "low-poly 3D render, sixth-generation console graphics, flat bilinear textures, vertex wobble, draw-distance fog, 4:3 frame, muted colour, no anti-aliasing." Best for: characters, cars, liminal spaces, game nostalgia. Keep motion slow: fast motion exposes the trick.

## Anime Cel
Style block: "theatrical anime, hand-inked linework, flat cel shading in two tones, painted sky with visible brush texture, film grain, 24fps with held frames on twos." Best for: portraits, scenic storytelling, mascot characters. Faces drift between generations: generate a character sheet first and reuse it as the reference for every shot.

## Frutiger Aero
Style block: "mid-2000s tech optimism, glossy aqua glass, sky blue and lime gradients, water droplets and bokeh, tropical fish and green leaves in tech spaces, bright clean light." Best for: product shots, hopeful tech, wellness. This is the anti-grunge: nothing dark, nothing worn.

## Claymation
Style block: "handmade polymer clay stop motion, matte clay with subtle fingerprints, miniature studio set, soft practical lighting, stepped movement at 12fps, slightly imperfect joins." Best for: mascots, pets, whimsical explainers, food. The imperfections are the style: a too-clean render fails the look.

## Workflow for all four

1. Generate a reference still and get the user's approval of the look before generating shots.
2. Lock the style block. Every generation in the video uses it word for word, plus the shot description.
3. Generate shots short (3 to 5 seconds). Long generations drift in style and face.
4. Edit the shots with hub skills as normal footage: captions, callouts, and checks from the chosen orchestra apply unchanged.
5. Check consistency across shots: same character, same palette, same texture. A drifting shot is regenerated, not graded over.
