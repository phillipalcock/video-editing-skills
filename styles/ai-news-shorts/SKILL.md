---
name: ai-news-shorts-orchestra
description: Turn a long AI news video, briefing, or commentary recording into short news clips, one story per clip, with the source shown on screen. Triggers on "AI news shorts," "news clips from this," "one short per story."
---

# AI News Shorts Orchestra

Input: one long news or commentary recording. Output: one short per story, each with its source visible, built to the quality benchmark in the viral-shorts orchestra (claim first, proof on screen, real numbers, a new visual every 1 to 2 seconds).

## Skills this orchestra installs

- `skills/clipping/clip-long-form` - transcribe, find story boundaries, propose the clip list
- `skills/clipping/tella-short` - pick the strongest part of each story, tighten, caption, headline (Tella videos)
- `skills/screen-and-graphics/tella-screen-callouts` - spotlight the headline, figure, or quote being discussed
- `skills/screen-and-graphics/tella-data-callouts` - the story's key number, big, on the spoken word
- `skills/text-and-titles/tella-title-cards` - story title cards in one design
- `skills/publishing/tella-anti-slop` - final graphics check

## Workflow

1. Transcribe and split the recording into stories. A story is one topic with one claim.
2. Propose the clip list: story, start, end, the claim in one line, the proof that will be shown. User approves before cutting.
3. Cut each story as its own short: the claim in the first 3 seconds, the source (publication, headline, or document) shown on screen while it is discussed, the key number as a callout.
4. Check: every factual claim in the clip traces to the source shown; no claim is stronger than the source; dates are the story's dates, not the recording's.
5. Deliver: clips with titles that state the news plainly, descriptions naming the source with a link placeholder for the user to fill.

## Rules

- Never invent a figure, date, or quote. If the recording says it and no source can be shown, the clip is flagged, not shipped silently.
- Opinion is labelled as the presenter's take in the title card when a clip mixes news and opinion.

## The prompt

Copy this into Claude Code (or your agent) and name your news recording.

```
Use the AI news shorts orchestra from the video-editing-skills hub on this recording: [FILE NAME OR PATH]

CONTEXT
This is a long AI news or commentary recording I made. I want one short per story, each short carrying its source on screen, built to the hub quality benchmark: claim first, proof on screen, real numbers, a new visual every 1 to 2 seconds.

WORKFLOW
1. Read the hub manifest and install only the skills this style needs. List what you installed.
2. Transcribe the recording and split it into stories. A story is one topic with one claim.
3. Show me the story list: story, start, end, the claim in one line, and the proof you will show on screen. DO NOT cut anything until I approve the list.
4. Cut each approved story as its own short at 9:16: the claim in the first 3 seconds, the source (publication, headline, or document) visible on screen while it is discussed, the key number as a big callout timed to the spoken word.
5. Add a story title card in one consistent design across all the shorts.
6. Run the checks, fix what fails, then deliver.

CHECKS BEFORE YOU DELIVER
- Every factual claim in a short traces to the source shown on screen in that short.
- No claim is stronger than its source, and no figure, date, or quote appears that the source does not support.
- Dates are the story's dates, not the recording date.
- Where a short mixes news with my opinion, the title card marks the opinion as my take.

RULES
- Never invent a figure, date, or quote. If I say something in the recording and no source can be shown for it, flag that clip to me instead of shipping it silently.

DELIVER: the shorts, a plain news title for each, and descriptions naming the source (leave a link placeholder for me to fill).
```
