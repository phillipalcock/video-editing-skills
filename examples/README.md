# Golden examples

What the quality rubric looks like when it is applied. Generate the grids yourself with `python tools/contact_sheet.py VIDEO.mp4` so you are always looking at real frames, not descriptions.

## The benchmark anatomy (the sample the hub was built against)

A 31-second Short: a creator claims he made a 3D animation without opening the 3D software, and that it is not an AI video either. Scored against the clone-qa rubric, it earns its points like this:

- Hook: claim plus two denials inside 2 seconds, the finished animation already playing above him.
- Layout rhythm: at least six layouts (split, full-screen code, full-screen face, render grid, GPU log, finished film, guide pages), changing every 1 to 2 seconds.
- Full-screen proof: code cards, the frame grid filling with a counter, the log, the film itself.
- Face presence: half the frame in split, full screen for "AND NO" and "FROM SCRATCH".
- Proof chain: prompt, code, interface, scene, sound code, render progress, numbers (360 frames, 15 minutes), finished artifact, guide.
- Colour semantics: red for denials, teal for technical nouns, green for payoffs.
- Ending device: the artifact playing full screen, then the offer.

## The hub's first clone (3 out of 10, kept as the warning)

A 21-second teaching Short cloned from that sample. Tidy captions, zooms, badges, and still 3 out of 10: one layout held for the whole video, a small face card, a small unreadable proof, a third of the frame empty, an opening question instead of a claim, and a plain text end card. The mechanics were cloned; the persuasion was not. That failure produced the goodness inventory in exemplar-clone and the clone-qa skill itself.

## Using these

Before a clone job, read the benchmark anatomy. After it, score the output with clone-qa and compare the score's evidence against both examples. If your grid looks like the warning, the rubric points it missed are the fix list.
