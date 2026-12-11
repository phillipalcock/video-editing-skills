---
name: headline-machine-orchestra
description: Headline Machine: a complete orchestration for 20 to 30 seconds of raw footage. Parent style: ai-news-shorts variant. Triggers on "headline machine", or a request matching its input.
---

# Headline Machine

An orchestration in the Video Editing Skills hub. It runs on 20 to 30 seconds of raw footage: small input, finished short. Like every hub orchestration, it analyses first, shows a plan, and edits only after the user approves.

## Skills this orchestration installs

- `skills/clipping/tella-short` (tella-short)
- `skills/clipping/clip-long-form` (clip-long-form)
- `skills/screen-and-graphics/tella-screen-callouts` (tella-screen-callouts)
- `skills/screen-and-graphics/tella-data-callouts` (tella-data-callouts)
- `skills/text-and-titles/tella-title-cards` (tella-title-cards)

Input: 20 to 30 seconds of you talking about one news story. Output: a news short with the source on screen.
## Workflow
1. Pull the claim out of the clip in one line. Pull the key number out too.
2. The claim is the hook, first 3 seconds. The source (publication, headline) appears on screen while you discuss it, spotlighted.
3. The key number lands as a big callout on the spoken word.
4. Title card in the series design. Description names the source.
5. Check: the claim is no stronger than the source, and the date is the story's date.

## The prompt

Type: `Use the Headline Machine orchestration on this clip. Analyse it first, show me your plan, and edit only after I say yes.`
