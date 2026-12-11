---
name: proof-pop-orchestra
description: Proof Pop: a complete orchestration for 20 to 30 seconds of raw footage. Parent style: viral-shorts, agent demo variant. Triggers on "proof pop", or a request matching its input.
---

# Proof Pop

An orchestration in the Video Editing Skills hub. It runs on 20 to 30 seconds of raw footage: small input, finished short. Like every hub orchestration, it analyses first, shows a plan, and edits only after the user approves.

## Skills this orchestration installs

- `skills/clipping/clip-long-form` (clip-long-form)
- `skills/screen-and-graphics/tella-screen-callouts` (tella-screen-callouts)
- `skills/text-and-titles/caption-presets` (caption-presets)
- `skills/screen-and-graphics/tella-data-callouts` (tella-data-callouts)
- `skills/publishing/tella-anti-slop` (tella-anti-slop)

Input: 20 to 30 seconds of raw footage of you showing something on a screen (a tool, an agent, a result). Output: one vertical short built to the hub benchmark.
## Workflow
1. Analyse the clip: what is the claim, and what on screen proves it? If there is no visible proof in the footage, say so and name the shot that is missing.
2. Split screen: demo on top, you below. If you are not on camera, the demo goes full frame and your best 5 seconds of face or voice carries the hook.
3. The claim is the first line, with the finished result already visible. Captions in the Spotlight Word preset: bold words, the key word lit.
4. Proof chain inside 30 seconds: the prompt or setting (2s), the thing working (10s), the result full frame (5s), the numbers on screen (3s).
5. Check: a stranger can say what happened and why it matters after one watch, sound off.

## The prompt

Type: `Use the Proof Pop orchestration on this clip. Analyse it first, show me your plan, and edit only after I say yes.`
