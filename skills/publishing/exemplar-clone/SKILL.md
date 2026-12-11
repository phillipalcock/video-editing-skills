---
name: exemplar-clone
description: Clone the editing style of a viral video sample onto the user's own raw footage. Deeply analyse the sample (pacing, cut rhythm, motion graphics, keyframe easing, sound effects, music), plan the 10 most viral Shorts from the raw footage, and edit them in that exact style, with the first 3 to 5 seconds of every Short built as the scroll-stopping hook. Triggers on "clone this style," "edit mine like this viral video," "use viral-video1 as the style," or any request that supplies a style sample plus raw footage.
---

# Exemplar Clone

The user supplies two files: their raw footage (for example `tutorial.mp4`) and a viral video they want to sound and move like (for example `viral-video1.mp4`). This skill extracts the sample's editing style as measurable settings, then edits the user's footage in exactly that style. The sample's words, topic, and creator are never copied. Its construction is.

## Phase 1: Analyse the viral video sample

Break the sample down to every component. Impressions are not enough; measure.

- **Pacing and cut rhythm**: shot list with durations, average shot length, cuts per 10 seconds, where the fast and slow passages sit
- **The hook**: what is on screen at 0 to 2 seconds, the claim or question, when the result or payoff is first shown
- **Motion graphics**: every type used (captions, callouts, zooms, panels, cards, counters, grids), where each appears, and what triggers it
- **Keyframe animation**: for each recurring animation, its duration, its scale/position path, and its easing. Name the easing honestly: linear, ease-out, or an S-curve (slow in, fast middle, slow out), and how strong the curve is
- **Caption system**: words per chunk, size, position, highlight rule, font character
- **Sound**: every sound effect type and what it is attached to (whoosh on moves, pop on words, riser into reveals), and the music style, tempo, and where it sits under the voice
- **Proof pattern**: how claims are evidenced on screen (the thing itself, code, a document, a number, a render)
- **Ending device**: loop, card, punchline, or reveal

Write this as a style sheet the rest of the job follows. The user sees the style sheet before any planning.

## Phase 2: Analyse the raw footage and plan 10 Shorts

Transcribe the footage and study the visuals. Identify the 10 most viral Shorts it can yield. For each one, the plan states:

- Exact start and end timestamps in the raw footage
- The viral angle in one line (what makes a stranger stop)
- The opening hook, word for word where the footage allows
- The full editing plan in the extracted style: which motion graphics, which zooms, which sounds, mapped to the style sheet

Fewer than 10 honest Shorts is a correct answer: if the footage only holds 6, plan 6 and say why. The user approves the plan before any editing.

## Phase 3: Edit

Edit each approved Short in the extracted style, with this emphasis order:

1. **The first 3 to 5 seconds are the product.** Ultra-high motion and impact: the hook claim, the result or proof already moving, a cut or a graphic event at least every second. If the opening does not stop a scroll, the rest does not matter.
2. Match the style sheet exactly: same caption system, same easing character on keyframes (S-curves where the sample uses S-curves), same sound effect logic, same music style and level.
3. Source what is missing: the user may grant permission to use the internet for sound effects, music, and assets. Use only what is licensed for use, and log every sourced asset per Short.
4. Check each Short against the sample side by side: pacing, easing feel, caption behaviour, sound logic. Then check the content rules: the user's words in original order, captions matching speech, claims proven on screen.

## Deliver

The Shorts, the style sheet, the plan with its timestamps, and the asset log. The style sheet is reusable: save it, and the user can run it on their next video without the sample.

## Rules

- Construction travels, content does not. Never copy the sample's script, jokes, catchphrases, or the creator's persona.
- Credit the sample's creator in the style sheet.
- If the sample's style depends on something the user's footage cannot support (a render, a second camera, a location), the plan says so per Short instead of faking it.

## What can and cannot be measured (say which, in the style sheet)

Phase 1 writes its findings to `style-sheet.md` in the project, and every component is labelled one of three ways:

- **Measured**: cut points and shot lengths (frame differences), layout geometry, caption timing and chunk lengths, loudness, tempo. Layout rule: when tiling frames for a contact sheet, annotate each tile's size and the frame's aspect ratio on the sheet. Geometry misread from unlabelled tiles has already cost one run a wrong layout description.
- **Measured with a method**: easing. First try a masked tracker: isolate caption-coloured pixels (for example white fill with black stroke) and track the bounding box frame by frame, masking out bright picture regions that pollute the band. If the curve still cannot be extracted, write "easing not measurable from this sample" and use the motion-system's named curves. An honest gap beats an invented curve.
- **Inferred, never measured**: music genre and sound effect types. An agent cannot listen. Spectral and tempo analysis (librosa, or ffmpeg filters) plus anything readable on screen (a visible "lo-fi beat at 120 BPM" line is evidence) may support an inference, and the style sheet labels it inferred. Synthesised replacements built from an inference are labelled as interpretation in the delivery notes.

If the user has the sample's editable project file, ask for it: it settles easing, SFX, and music exactly, and no measurement competes with it.

## The goodness inventory (Phase 1 is incomplete without it)

Mechanics are not what make a sample good. Before planning, the style sheet must also capture the sample's persuasion structure:

- **Hook anatomy**: the exact device in the first 2 seconds. The benchmark pattern is claim plus denials ("I made this, without X, and no, it is not Y"), with the finished result already on screen. Name the device the sample actually uses.
- **Layout rhythm map**: every layout the sample uses (split, full-screen card, full-screen face, full-screen result), when each appears, and the longest any single layout is held. This map is a build target, not trivia: the clone's plan must hit a similar rhythm.
- **Proof chain**: the ordered list of evidence types shown (prompt, code, interface, progress, numbers, finished artifact). A clone plans its own chain from the raw footage's available evidence, in the same spirit, and marks any slot that needs a generated layer (3D, AI video) as the user's to supply.
- **Colour semantics**: what each caption highlight colour means in the sample (for example red for denials, teal for technical nouns, green for payoffs). The clone keeps the semantics, not just the colours.
- **Spectacle moments**: the sample's set pieces (a filling frame grid, a big number, the artifact playing full screen). The plan names the clone's equivalent moments from its own content, or states honestly that the footage holds none.
- **Ending device**: how the sample ends (the benchmark ends on the artifact itself, then the offer). The clone ends on its own strongest visual the same way.
- **Event budget**: count visual events per 5 seconds in the sample's first 15 seconds. The clone's plan targets the same density, within about 20 percent. A plan that is visibly emptier than the sample is revised before building, not after.

## Phase 3 ends with clone-qa

After the last Short is rendered, run the clone-qa skill: side-by-side contact sheets, the 10-point rubric, the two weakest points fixed and re-rendered. The scores go in the delivery. Skipping clone-qa on a clone job is not an option the plan can choose.

## Evidence standards (run 2)

- **Chance baseline for linkage claims.** "A whoosh on every cut" needs numbers: count cuts with an audio onset within 150ms and compare against the chance rate for that onset density (`tools/measure_cuts.py` prints both). Run 2 found 12 of 22, against a 54 percent chance baseline: not demonstrable, correctly labelled interpretation. Any claim of the form "X is attached to Y" carries its baseline or is labelled a guess.
- **In-shot zoom is measurable.** Feature tracking (ORB plus RANSAC, `tools/measure_zoom.py`) gives cumulative scale per shot. The benchmark's energy turned out to come from hard cuts, not animated zooms, and the style sheet should say which.
- **On-screen text about music is not evidence of the video's own music.** A visible line like "lo-fi beat at 120 BPM" describes the video's topic. The soundtrack's tempo is measured spectrally or labelled inferred.
- **Geometry is measured on this file.** Panel sizes, crop rectangles, and upscale factors come from frames of the actual footage, with the frame named. Numbers carried over from another job's log were wrong twice in run 2.
