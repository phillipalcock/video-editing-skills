---
name: viral-shorts-orchestra
description: Turn one long video (a tutorial, a talk, an AI news recording, a podcast) into short vertical clips in a chosen viral style. Triggers on "viral shorts," "make shorts from this long video," "clip this into shorts," or a style name: popping text, agent style, influencer, clean educator.
---

# Viral Shorts Orchestra

Input: one long video the user made or has the rights to, plus a style choice. Output: a pack of vertical shorts, each one a complete moment that stands alone.

## Skills this orchestra installs

- `skills/clipping/clip-long-form` - transcribe, score moments, propose the clip list
- `skills/cutting/tella-auto-cut` - tighten filler and pauses inside each clip (Tella videos)
- `skills/text-and-titles/tella-kinetic-type` - word-timed animated text
- `skills/text-and-titles/tella-title-cards` - opening and end cards
- `skills/screen-and-graphics/tella-data-callouts` - numbers shown big on the spoken word
- `skills/screen-and-graphics/tella-screen-callouts` - spotlights and labels on screen moments
- `skills/publishing/tella-anti-slop` - final check that graphics do not look machine-made
- `skills/publishing/every-format-delivery` - sizes and exports per platform

Local alternative when the video is not in Tella: `clip-long-form` runs the whole clipping job locally with FFmpeg and Whisper, and the style is applied with local captions and titles instead. Say which route you are using before you start.

## The styles

### Popping text
For punchy, fast clips. Big word-by-word captions timed to the voice, key lines exploding as kinetic type, numbers as data callouts, a hard cut every few seconds, no title card at the start (the first spoken line is the hook). Skills: clip-long-form, kinetic-type, data-callouts, anti-slop.

### Agent style
For AI news, tool demos, and screen tutorials. The screen is the star: callouts spotlight what the agent or the cursor is doing, UI moments are redrawn or parallaxed so they read at phone size, steps are numbered on screen, captions stay clean and lower third. Skills: clip-long-form, screen-callouts, ui-redraw or ui-parallax, title-cards, anti-slop.

### Influencer
For personality-led clips. Tight auto-cut with retakes and filler removed, punch-in camera moves on the emphatic lines, warm title cards, one hype transition at the turn of the idea, captions in short chunks with the key word emphasised. Skills: clip-long-form, auto-cut, camera-moves, title-cards, hype-reel for the transition feel, anti-slop.

### Clean educator
For teaching clips that must stay calm and credible. One complete idea per clip, plain captions, a title card naming the topic, screen callouts only where the screen is being discussed, an end card naming the full video. Skills: clip-long-form, title-cards, screen-callouts, every-format-delivery.


## Quality benchmark

The standard for every clip this orchestra ships is the "Claude made a 3D film in Blender" short by Nate Herk (AI Automation Society), which the hub owner supplied as the reference. Study its construction:

- **Hook is a claim with proof promised**: "I made this 3D animation without ever opening Blender" in the first 2 seconds, with the finished animation already on screen.
- **Split screen**: the top half shows the thing being made or demonstrated, the bottom half is the presenter talking to camera. The demo never leaves the screen for more than a few seconds.
- **Captions carry the argument**: bold white words on a black pill, one to three words at a time, with the load-bearing word highlighted in colour (the tool name, the number, the negation).
- **Proof chain, not promises**: the prompt is shown, then the code, then the render frames filling a grid, then the render log with real timings, then the finished piece playing. Every claim gets its evidence on screen within seconds.
- **Real numbers**: 360 frames, about 15 minutes on the GPU, 12 seconds, 1080p. Numbers are stated and shown, never rounded into hype.
- **Pace**: a new visual every 1 to 2 seconds. No shot outstays its point.

A clip that does not meet this standard on hook, proof, and pace is not finished, whatever style it uses.

### Agent demo (the benchmark style)
For AI tools, agents, and anything made on a screen. Split screen with the demo on top and the presenter below (or full-screen demo with the presenter in a corner panel), popping captions with the key word highlighted, the prompt and the code or settings shown as part of the proof chain, progress shown as a filling grid or a counter, and the finished result replayed at the end next to its numbers. Skills: clip-long-form, screen-callouts, ui-redraw, ui-parallax, kinetic-type, data-callouts, anti-slop.

## Workflow

1. Transcribe the long video and build a moment map.
2. Score the moments: hook in the first 3 seconds, self-contained, one idea, visual proof on screen.
3. Show the clip list (start, end, title, why it works) and the chosen style. Nothing is cut until the user approves the list.
4. Cut the approved clips vertical, tighten inside each clip, apply the style's text, graphics, and moves.
5. Check every clip: hook lands in 3 seconds, captions match the words, the clip makes sense with no other context, graphics never cover the thing being talked about.
6. Deliver the pack: clips, titles, descriptions, hashtags, and the source timestamp of each clip in the long video.

## Rules

- The speaker's words stay in their original order. Never reorder sentences to manufacture a hook.
- Only the user's own recordings, or recordings they confirm they have rights to.
- Faces, names, or voices of students or minors in the footage are flagged to the user before any clip ships.
