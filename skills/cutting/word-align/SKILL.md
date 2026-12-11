---
name: word-align
description: The hub's transcription law. Every job that cuts, captions, or clones a style starts here: transcribe with a large model, align to word-level timestamps, label speakers. Triggers on "transcribe," "word timestamps," "align the transcript."
---

# Word Align

No skill in this hub cuts or captions from a rough transcript. This skill produces the only transcript other skills are allowed to use.

## The standard

- **Model**: Whisper large-v3 by default (or the best available equivalent). Small and medium models are for drafts only and are labelled draft. Names, tools, and technical terms are where small models fail, and those are the words that matter.
- **Model ladder (pick by the machine, report what you picked)**: 10 GB VRAM or more: large-v3 on GPU. About 6 GB: faster-whisper large-v3 int8 on GPU. Under that (for example a 4 GB laptop GPU): large-v3 on CPU, and transcribe **only the clip ranges the plan needs**, with a minute of padding each side, never the whole long video. Run the `tools/doctor.py` check at setup so the ladder choice is known before the job starts, not discovered mid-job.
- **Alignment**: word-level timestamps via WhisperX or stable-ts. Segment-level timestamps are not enough for cutting or captions.
- **Output**: three files in the project folder: `transcript.txt` (readable), `transcript.words.json` (every word with start and end), `transcript.srt` (a first caption draft).
- **Speakers**: run diarization when more than one voice is present and write speaker labels into all three files (see the speaker-labels skill).

## Workflow

1. Extract audio at 16kHz mono WAV. Note the source file and its duration in the transcript header.
2. Transcribe with large-v3, language set explicitly when known (auto-detect is a fallback, not a default).
3. Align to word timestamps, then **refine against the audio envelope**: large models attach pauses to the previous word and start some words late (errors of 0.3s are common). Pull each word's start and end to the voiced runs in the waveform: a word does not include the silence after it, and does not start after the voice does. Then run the acoustic spot-check (an agent cannot listen, so the check is mechanical): compare word onsets with speech-run onsets at three random points and at every caption boundary the plan will use. A mismatch over 200ms is fixed by the envelope step, not by ear.
4. Hand the transcript to transcript-fix for the correction pass. Nothing cuts from an unfixed transcript.

## Rules

- Report the model used in every delivery. A transcript with no model named is treated as a draft.
- Long files are chunked on silence, never mid-sentence, and chunk joins are checked for duplicated or dropped words.

## Environment notes

- On Windows, the `whisper` command line can crash printing its own help (UnicodeEncodeError under cp1252). Call the Python API instead, with `PYTHONIOENCODING=utf-8`.
- WhisperX and stable-ts are preferred aligners, not requirements. If neither is installed, large-v3's own word timestamps plus the envelope refinement above are the fallback, and the delivery notes say which route was used.

## Order of operations (learned twice)

Envelope refinement is not a cleanup step at the end. Run `tools/envelope_refine.py` on the word timestamps **before** the plan's phrase times and caption chunks are written. Run 2 built captions from raw times that were wrong by up to 0.8s and paid a second render for it. Plan which transcripts the job actually needs before starting any transcription: a background job nobody reads is pure cost on a small machine.
