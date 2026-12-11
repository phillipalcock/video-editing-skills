---
name: transcript-fix
description: The correction pass every hub transcript takes before use: low-confidence words re-checked, names and terms fixed against the project glossary, and hallucinated words in silence hunted down. Triggers on "fix the transcript," "correct the transcript," "transcript QA."
---

# Transcript Fix

Whisper is a good listener and a confident liar. This pass is where its lies get caught.

## The three checks

1. **Low-confidence words.** Pull every word under the aligner's confidence threshold. Re-listen to each one. Fix it, or mark it `[unclear]` in the transcript. An `[unclear]` is honest; a confident wrong word ships in captions and embarrasses everyone.
2. **Glossary.** The project keeps a `glossary.txt`: people's names, product names, technical terms, the user's own vocabulary (for example: Tella, Ideogram, Gemini Notebook, PBL). Every occurrence is checked against the glossary spelling. New terms the user corrects are added to the glossary the same day.
3. **Hallucination guard.** Whisper invents sentences in silence, music, and applause. List every transcript segment that overlaps a silent or music-only passage in the audio. Any words found there are deleted unless a listen proves them real. Repeated phrases ("thank you for watching" five times in a silent outro) are always hallucinations.

## Workflow

1. Run the three checks in order. Keep a fix log: word, timestamp, what it was, what it became.
2. The fixed transcript replaces the raw one as the working copy. The raw one is kept, named `transcript.raw`, never deleted.
3. Report: how many words were fixed, how many marked unclear, how many hallucinations removed. Zero fixes on a long transcript is a red flag, not a triumph: say the pass was run and what it sampled.

## Rules

- Never silently "improve" wording. Fixing recognition is the job; editing what the person said is not. Fillers and grammar stay exactly as spoken at this stage. Cutting them is a later, approved decision.

## The "needs the speaker" list

Some words no model can settle: "going to" or "gonna" at low confidence, a phrase two models hear differently, a sentence that makes no sense as transcribed. Do not guess these, and do not bury them.

- Collect them during the fix pass into a short list: timestamp, what the transcript says, the alternative it might be, confidence if known.
- The list goes to the user **at plan time**, before any render. One blocked Short waiting on a ten-second answer is cheaper than a re-render.
- Until the speaker answers, captions use the higher-confidence reading and the plan marks the clip as carrying an open question.
