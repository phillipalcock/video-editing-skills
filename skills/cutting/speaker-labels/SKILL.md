---
name: speaker-labels
description: Identify who is speaking in multi-voice recordings and label the transcript, so clips never start mid-answer from the wrong person. Triggers on "who is speaking," "diarize," "label the speakers," interviews and podcasts.
---

# Speaker Labels

## Workflow

1. Diarize the audio (the aligner's diarization, or pyannote where available). Output: speaker turns with timestamps, labelled SPEAKER_00, SPEAKER_01, and so on.
2. Name the speakers from evidence: introductions in the audio, the user's briefing, or the file names. Named labels (for example PHIL, GUEST) replace the numbers everywhere. A speaker you cannot name stays numbered, never guessed.
3. Merge the labels into the word-level transcript. Every word carries its speaker.
4. Boundary check: listen at five speaker changes. Diarization fails most at overlaps and laughter; fix those turns by hand.

## Rules for other skills

- Clipping skills must state the speaker in every proposed clip. A clip that starts within 0.5s of a speaker change is flagged: cold opens belong to one voice.
- Caption skills colour or prefix captions per speaker when there are two or more voices, using the style pack's speaker colours.
- In interviews, a clip of an answer without its question is allowed only when the answer restates the question. Otherwise the clip carries both.
