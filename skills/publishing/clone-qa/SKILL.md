---
name: clone-qa
description: Compare a finished clone against its sample, frame grid against frame grid, score both against the quality rubric, and fix the two weakest points before delivery. Runs on every exemplar-clone job and any Top 10 job that used a sample. Triggers on "clone QA," "compare it to the sample," "is it as good as the original."
---

# Clone QA

A clone is not done when it is tidy. It is done when it stands next to the sample without embarrassing itself. This check exists because the hub's first clone was well edited and still not close: one layout for 21 seconds, a small face, a tiny proof, and a plain text end card, against a sample that changed layout every 1 to 2 seconds and ended on the artifact itself.

## Workflow

1. Build two contact sheets at the same sampling (1 frame per second, tiles annotated with sizes): one from the sample, one from the finished render. Put them side by side in the delivery.
2. Score the output against the rubric below, one point each, and write the score and the evidence (frame numbers) in `delivery.md`.
3. Fix the two weakest scoring points and re-render. One iteration is mandatory on clone jobs; a second happens if any rubric point still scores zero.
4. Report the before and after scores. A clone delivered without this comparison is labelled as un-compared.

## The rubric (10 points)

1. **Hook**: a claim (not just a question) lands in the first 2 seconds, with the result or strongest proof already on screen.
2. **Layout rhythm**: the layout changes at least every 3 seconds on average, matching the sample's rhythm map. One layout held for a whole Short scores zero.
3. **Full-screen proof**: at least two moments where the proof fills the frame (a code card, a result playing, a diagram region at readable size). Proof that stays a small card throughout scores zero.
4. **Face presence**: when the speaker is the point, the face is large (half the frame or more, or full screen at emphasis lines). A small centred face card with dead space around it scores zero.
5. **No dead space**: no region of the frame is empty blur or black for more than a moment. Empty thirds are a layout failure, not a style.
6. **Proof chain**: every major claim gets its evidence on screen within 2 seconds of being spoken, in sequence, not as decoration.
7. **Caption semantics**: highlight colours mean something consistent (for example red for negations and denials, the accent for the load-bearing noun or number), and the pace mode matches the sample.
8. **Numbers on screen**: real numbers from the content (times, counts, prices, frames) appear as graphics when spoken, where the content has them.
9. **Sound on events**: graphic events carry matched sound effects, and the music has a reason to be there (matched to the sample's energy, not a default bed).
10. **Ending device**: the Short ends on its strongest visual (the finished thing, the completed diagram, the result playing) with the call to action as a caption or small card. A plain text URL card as the final frame scores zero.

## Rules

- The rubric judges editing, not generated media. If the sample's spectacle is a generated layer (3D animation, AI video), the plan marks those slots as "generated layer: user's" and the clone is scored on how the edit treats the slots it has, never penalised for the layer it was not given.
- Scores are reported honestly, including a low one. A 6 out of 10 with the two fixes named beats a claimed 10 that the grids disprove.
