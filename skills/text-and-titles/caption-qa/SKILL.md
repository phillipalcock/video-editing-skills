---
name: caption-qa
description: Verify finished captions against the audio: timing drift, readability, and wording. Triggers on "check the captions," "caption QA," before any captioned video ships.
---

# Caption QA

Captions are checked, not admired. This pass runs on every captioned delivery.

## The checks

1. **Drift.** Sample at least ten caption chunks across the video (start, middle, end, fastest speech, quietest speech). For each, compare the caption's on-screen moment to the spoken word in the audio. Drift over 200ms fails that chunk and triggers a full re-check of its section.
2. **Readability.** Every chunk passes the readability spec in caption-presets: max 42 characters per line, max 20 characters per second on screen, minimum 0.8 seconds per chunk. A chunk that cannot be read in its own duration is re-chunked, never sped up.
3. **Wording.** Caption text equals the fixed transcript, word for word, including names from the glossary. Any caption that "tidies" speech fails.
4. **Placement.** No caption covers a mouth, a name tag, the thing being demonstrated, or a platform UI zone. Check on the busiest frame.

## Report

One line per check: pass, or the timestamps that failed and what was fixed. Captions that were not QA'd are labelled as such in the delivery. Silence about captions is not a pass.
