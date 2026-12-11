---
name: headline-machine-orchestra
description: Headline Pop: a Top 10 orchestration in the Video Editing Skills hub, built for 20 to 30 seconds of raw footage. Triggers on "analyse this video and create a Headline Pop effect", "Headline Pop", or a request matching what it makes.
---

# Headline Pop

A Top 10 orchestration in the Video Editing Skills hub. Small input, finished short: 20 to 30 seconds of raw footage in, one effect out. The user asks in plain words: **"Work in this folder: [YOUR FOLDER]. Analyse [YOUR VIDEO FILE] and create a Headline Pop effect."** The agent does the rest: analyse first, show a plan, edit only after the user says yes.

## Skills this orchestration installs

- `skills/publishing/exemplar-clone` (exemplar-clone) - optional: clone the feel of a viral video sample into this effect

- `skills/clipping/tella-short` (tella-short)
- `skills/clipping/clip-long-form` (clip-long-form)
- `skills/screen-and-graphics/tella-screen-callouts` (tella-screen-callouts)
- `skills/screen-and-graphics/tella-data-callouts` (tella-data-callouts)
- `skills/text-and-titles/tella-title-cards` (tella-title-cards)

WHAT IT LOOKS LIKE
You make the claim. The actual headline from the actual source SLAMS in above you, spotlight on the words you are quoting. The key number explodes to fill the screen on the word you say it. Nobody has to take your word for anything: the proof is bigger than you are.

THE BUILD
1. Analyse the clip: one story, one claim, one key number. More than one story means more than one short.
2. The claim is the hook, first 3 seconds. Source on screen while discussed, never after.
3. Number callout on the spoken word, title card in the series design.
4. Check: the claim is no stronger than the source, and the date is the story's date.

## With a viral video sample

This orchestration has an exemplar skill. If the user also drops in a viral video they love (for example `viral-video1.mp4`) and says "make it feel like this one," run `skills/publishing/exemplar-clone` first: extract that video's pacing, motion graphics, keyframe easing, caption system, and sound, then build this effect using those measured settings instead of the defaults. The effect stays Headline Pop; the feel comes from their sample.

## The prompt

Type: `Work in this folder: [YOUR FOLDER]. Analyse [YOUR VIDEO FILE] and create a Headline Pop effect. Show me your plan before you edit, and only edit after I say yes.`
