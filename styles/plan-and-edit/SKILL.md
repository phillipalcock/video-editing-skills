---
name: plan-and-edit
description: The hub's one workflow. No named effects, no menu: the agent analyses the footage (and a sample, if given), researches what it needs from official documentation, sources overlays and assets from the internet, picks the right skills from the hub, plans the edit, and builds it. Triggers on "edit this," "make shorts from this," "plan the edit," and any video request with no style named.
---

# Plan and Edit

There used to be a menu of named effects. It was removed on purpose: a menu makes the user choose a shape before anyone has looked at the footage. This workflow looks first, then decides. The agent works it out.

## The workflow

1. **Files table.** `tools/skeleton.py` sets up the project and `files.md` states what is raw footage, what is the sample, and how many Shorts.
2. **Analyse.** Transcribe and refine the words (word-align, transcript-fix, needs-the-speaker list). Read the footage visually: layouts, proof moments, the strongest claim, what the hook can honestly be (hook-surgery). If a sample video is given, run exemplar-clone's analysis: style sheet with the goodness inventory.
3. **Research what the job needs, from official documentation.** Platform specifications (sizes, caption formats, loudness), tool and library documentation (FFmpeg filters, Remotion, the editor's own docs), and format requirements are checked against the official source at plan time, not recalled from memory. Anything the plan depends on that came from documentation is cited in the plan with its source.
4. **Source overlays and assets from the internet.** Frames, lower-thirds, stickers, backgrounds, sound effects, music, stock cutaways: the agent finds them, under the one download rule (user permission for the job, every asset logged with source and licence, attribution burden named in the plan). Generated kit sounds (`tools/synth_sfx.py`) and hub-rendered graphics are tried first; the internet fills what the hub cannot make. Overlays never cover the proof, the face, or the caption zone.
5. **Pick the skills.** From the manifest, install or read exactly the skills this edit needs (clipping, captions, motion, sound, packaging) plus the production layer that rides on every job. Report the list. There is no fixed combination: a talking-head tidy and a hype demo pull different skills, and that is the point.
6. **Plan.** Write `plan.json`: segments with layouts and measured crop rects, captions with pace mode, events, overlays and assets with licences, unusable ranges, needs-the-speaker items, the open loop and re-hook where the length needs them (retention-structure). Show the user the plan: the hook, the layout rhythm, the proof chain, the assets and their licences, any upscale approvals. Edit only after yes.
7. **Layout test sheet.** `tools/layout_test.py`, read before any full render.
8. **Build.** `tools/render_plan.py` for picture, `tools/mix.py` for sound, export presets for the platform files.
9. **Check.** Frame-grid QA on the exported file, caption QA, loudness measured on the export, and clone-qa against the sample when there is one. Packaging written into the delivery.

## What "the agent works it out" means, and does not

It means the shape of the edit comes from the footage, the sample, and the research, not from a menu. It does not mean improvising the standards: the production layer, the quality rubric, the plan-first promise, and the asset logging all still apply, every job, exactly as written in their skills.
