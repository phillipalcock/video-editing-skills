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
