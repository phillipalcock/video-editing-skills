# Lessons

What real runs taught this hub. One entry per job, newest first. The rule that each lesson produced lives in the skill it names; this file is the memory of why.

## Order of operations: manifest first, deletions last (2026-12-11)

Removing the Top 10 deleted ten files one commit at a time and updated the manifest after. A pull in between caught the repo inconsistent: the manifest listed an effect whose file was already gone, and the user's agent quite correctly reported the hub as broken. Rule: when removing anything, update the manifest and README first and delete files last, so no pull ever sees a pointer to a missing file. doctor.py now verifies manifest integrity on every setup, so an inconsistent pull is caught and named instead of discovered mid-job.

## The Top 10 are deleted (2026-12-11)

Phil's verdict on the named effects: they kind of suck. He is right about the deeper problem: a menu of shapes chosen before the footage is analysed puts the decision in the wrong place, and nine of the ten were never even run. The hub now has one default workflow, plan-and-edit: analyse first, research official documentation for what the job depends on, source overlays and assets online with licences logged, pick the skills the edit needs, plan, build, check. The standards did not move; only the menu went.

## Run 2: the clone lands, at eight renders' cost (2026-12-11)

The second clone run, with the goodness inventory and clone-qa in force, produced a Short with a median shot under a second and a self-score of 7 to 9 of 10. The quality system worked. The cost was process: eight full renders finding layout faults one at a time, captions re-timed after building from raw word times wrong by up to 0.8s, a stale second hub copy waiting to trap the next session, and a music A/B promised and not delivered.

- Version 1.2.0 answers with the renderer and the layout test sheet (faults found in one image, not eight renders), envelope refinement before planning, a doctor check for duplicate hub copies, and plan-honesty rules in the conductor.
- The rubric itself was corrected by the run: dead space defined, a hook branch for footage with no showable result, and sound scored unverified rather than zero when the agent cannot listen.

## The second roast: standards are not a studio (2026-12-11)

The hub could describe, measure, and score quality, but the building machinery was re-invented by every agent on every machine, and nine of the Top 10 effects had never been run. Version 1.1.0 answers with hands: a runnable toolkit (contact sheets, loudness, envelope refinement, caption QA and rendering, generated sounds, a synthetic test clip), hook surgery and retention structure for the edit itself, music structure, generated-layer slot recipes, packaging with second-language captions, a results log so scores meet reality, a series bible, a recording guide, consent templates, golden examples, and a changelog.

## Short 01 judged against its sample (2026-12-11)

The Short was tidy and still not close. Side-by-side frame grids showed why: the sample changed layout every 1 to 2 seconds across six layout types and ended on the artifact itself; the clone held one layout for 21 seconds, with a small face, a small unreadable proof card, and a plain text end card. The mechanics were cloned; the persuasion was not.

- exemplar-clone now requires a goodness inventory: hook anatomy, layout rhythm map, proof chain, colour semantics, spectacle moments, ending device, and an event budget the plan must match.
- A new skill, clone-qa, scores every clone against a 10-point rubric from side-by-side grids and forces one fix-and-re-render pass on the two weakest points.
- reframe-vertical now bans dead space, and the Showcase Effect has a face-forward fallback for low-resolution sources.
- Generated spectacle (the sample's 3D animation) is a layer the user supplies. The hub clones the editing around it and marks the slots in the plan.

## Short 01, the first full run (2026-12-11)

A 21-second Short cloned from a viral sample, cut from a teacher's own tutorial, on a Windows laptop with a 4 GB GPU. What it taught:

- The setup prompt must clone into a `hub/` subfolder: the working folder already holds the user's videos, and cloning into it fails. (README)
- Large-v3 on a small GPU means transcribing clip ranges on CPU, never the whole video. The model ladder is now in word-align, and `tools/doctor.py` reports the route at setup.
- Raw word timings lie by up to 0.3 to 0.4s: pauses attach to the previous word. Envelope refinement is now a required step in word-align, and caption-qa checks timing against acoustic onsets, because a second ASR is not a timing referee.
- Hub caption limits and a fast exemplar cannot both win. Pace modes (hub-strict vs exemplar pace) are now chosen at plan time in caption-presets, and deviations are counted in the delivery notes.
- A 720p source cannot fill a vertical split inside the 150 percent upscale limit. reframe-vertical now carries the fallback layout (blurred fill, centred card) and the plan must name it before building.
- CRF is not a bitrate. export-presets now carries the exact ffmpeg line, and loudness is measured on the exported stereo file.
- Entrances in a Short start at 85 percent settled, zooms hold only while the claim is spoken, and badges end on the next cut. (motion-system)
- Easing is not always measurable from a finished video, and an agent cannot listen to a sample. exemplar-clone now labels every style-sheet component measured, measured with a method, or inferred.
- The speaker settles ambiguous words ("gonna" or "going to"), not the model. transcript-fix now produces a needs-the-speaker list at plan time.
