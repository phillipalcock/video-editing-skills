---
name: word-align
description: The hub's transcription law. Every job that cuts, captions, or clones a style starts here: transcribe with a large model, align to word-level timestamps, label speakers. Triggers on "transcribe," "word timestamps," "align the transcript."
---

# Word Align

No skill in this hub cuts or captions from a rough transcript. This skill produces the only transcript other skills are allowed to use.

## The standard

- **Model**: Whisper large-v3 by default (or the best available equivalent). Small and medium models are for drafts only and are labelled draft. Names, tools, and technical terms are where small models fail, and those are the words that matter.
- **Alignment**: word-level timestamps via WhisperX or stable-ts. Segment-level timestamps are not enough for cutting or captions.
- **Output**: three files in the project folder: `transcript.txt` (readable), `transcript.words.json` (every word with start and end), `transcript.srt` (a first caption draft).
- **Speakers**: run diarization when more than one voice is present and write speaker labels into all three files (see the speaker-labels skill).

## Workflow

1. Extract audio at 16kHz mono WAV. Note the source file and its duration in the transcript header.
2. Transcribe with large-v3, language set explicitly when known (auto-detect is a fallback, not a default).
3. Align to word timestamps. Spot-check alignment at three random points by listening: if a word's timestamp is off by more than 200ms, re-align before anything else uses the transcript.
4. Hand the transcript to transcript-fix for the correction pass. Nothing cuts from an unfixed transcript.

## Rules

- Report the model used in every delivery. A transcript with no model named is treated as a draft.
- Long files are chunked on silence, never mid-sentence, and chunk joins are checked for duplicated or dropped words.
