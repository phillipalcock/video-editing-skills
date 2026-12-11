---
name: caption-qa
description: Verify finished captions against the audio: timing drift, readability, and wording. Triggers on "check the captions," "caption QA," before any captioned video ships.
---

# Caption QA

Captions are checked, not admired. This pass runs on every captioned delivery.

## The checks

1. **Drift (acoustic first).** The primary timing check is mechanical: compare each sampled caption's onset with the speech-run onset in the voice track (an agent cannot listen, so onsets are the evidence). Sample at least ten chunks across the video (start, middle, end, fastest speech, quietest speech). Drift over 200ms fails that chunk and triggers a full re-check of its section. A second transcription (a different model) may be run as a **wording** sanity check only: a second ASR is not a timing referee, its own timestamps place pauses inside words and disagree with the voice track too often to judge drift.
2. **Readability.** Every chunk passes the readability spec in caption-presets: max 42 characters per line, max 20 characters per second on screen, minimum 0.8 seconds per chunk. A chunk that cannot be read in its own duration is re-chunked, never sped up.
3. **Wording.** Caption text equals the fixed transcript, word for word, including names from the glossary. Any caption that "tidies" speech fails.
4. **Placement.** No caption covers a mouth, a name tag, the thing being demonstrated, or a platform UI zone. Check on the busiest frame.

## Report

One line per check: pass, or the timestamps that failed and what was fixed. Captions that were not QA'd are labelled as such in the delivery. Silence about captions is not a pass.

## Which onsets count as evidence

An energy onset does not know which word it belongs to, and slurred speech produces onsets that mislead. Rank the evidence: silence gaps and speech-run onsets are strong (a caption starting inside a silence or a full run late is wrong). Onsets inside a continuous run count only when the transcription's word confidence there is above 0.9. Below that, a flagged caption is read against the energy trace by hand before it is moved, and the delivery notes say which captions were judged that way.
