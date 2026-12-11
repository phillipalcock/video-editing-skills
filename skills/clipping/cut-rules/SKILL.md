---
name: cut-rules
description: The hub's cutting numbers: where cuts may land, how much air to keep, which silences and fillers are cut candidates. Every clipping and tightening skill follows these. Triggers on "cut rules," "tighten," "remove silences," "remove filler."
---

# Cut Rules

Taste decides what to cut. These numbers decide how.

## The numbers

- **Word boundaries only.** A cut lands between words, never inside one. The word-level transcript is the map.
- **Air at the edges.** Keep 80ms of natural audio before the first word and after the last word of every clip. Clips that start mid-breath sound broken.
- **Silence.** A pause of 0.7s or longer inside a clip is a cut candidate. A pause of 0.4 to 0.7s is shortened to 0.35s, not removed, unless the user asked for maximum tightness. Deliberate pauses before a reveal or a punchline are content: if the transcript or the plan marks a pause as deliberate, it stays whole.
- **Fillers.** Cut candidates: um, uh, er, repeated first words ("I, I think"), false starts abandoned mid-sentence, and throat clears. Never cut: fillers inside a quoted phrase, or a filler whose removal changes the rhythm of a joke or a story beat.
- **Retakes.** When the speaker repeats a line, the last complete take wins by default. Earlier takes are listed in the plan, not silently deleted.
- **Breaths.** Keep natural breaths at sentence starts. Remove only breaths that peak louder than the words around them.

## Workflow

1. Generate the candidate list from the word transcript: silences, fillers, retakes, each with timestamps.
2. The plan shows candidates by category with counts. The user approves categories, not individual cuts, unless they ask otherwise.
3. Apply approved cuts, then listen to every join. A join that clicks, clips a word tail, or changes the speaker's energy gets 40ms of crossfade or gets reverted.

## Rules

- Meaning is untouchable. If removing a filler changes what a sentence claims, the filler stays and the plan notes why.
- Report the before and after durations in every delivery. Tightening that removes less than 5 percent was probably not worth doing, and the report says so.
