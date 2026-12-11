# Changelog

## 2.0.0 (2026-12-11)

The Top 10 effects are removed, at Phil's direction: they kind of sucked, and a menu makes the user choose a shape before anyone has looked at the footage. In their place, one workflow: `styles/plan-and-edit/`. The agent analyses the footage and any sample, researches what the job needs from official documentation, sources overlays and assets from the internet under the download rule, picks the skills the edit needs, plans, and builds. Named styles remain for anyone who asks by name. The README is down to two ways in: copy a viral video you love, or just ask and Claude works it out.

## 1.2.0 (2026-12-11)

Built from error log version 2, the run that proved the clone could land (median shot under a second, clone-qa 7 to 9 of 10) and still needed eight renders to get there.

- The renderer ships: render_plan.py builds a Short from plan.json (split, face, proof layouts, measured crops, S-curve pushes, caption sprites), layout_test.py catches layout faults in one sheet before any full render, mix.py carries the working loudness chain, measure_cuts.py and measure_zoom.py measure samples honestly (chance baselines, feature-tracked zoom), skeleton.py enforces the project structure and the files table.
- clone-qa: dead space defined, a no-result-footage hook branch, sound scored unverified instead of zero when the agent cannot listen.
- reframe-vertical: the user-approved upscale path, the crop-edge rule. motion-system: pushes on legible text capped at 2 percent. caption-presets: chunk 1 at 0.0s, caption gaps in proof layouts.
- exemplar-clone evidence standards: chance baselines, zoom measurement, on-screen music text is not evidence, geometry measured on this file.
- Plan honesty in the conductor: files table first, needs-the-speaker in the plan, licences named at plan time, layout departures re-issued, skills read listed in delivery.md. Music auditions are rendered, not announced.
- doctor.py warns about a second hub copy. Plan template carries unusable ranges, needs-the-speaker, licence and attribution, and upscale approval fields.

## 1.1.0 (2026-12-11)

Built from the second roast: the hub was a standards body, now it ships hands.

- Toolkit scripts that run: contact_sheet, loudness, envelope_refine, caption_qa, caption_render, synth_sfx, make_test_clip, alongside doctor and the plan template.
- Seven new skills: hook-surgery, retention-structure, music-structure, generated-layer, packaging (including second-language captions), results-log, series-bible.
- docs/RECORDING.md and docs/CONSENT.md; examples/ with the golden-example anatomy and a five-minute test project.
- The setup prompt now pulls the latest hub when one already exists.

## 1.0.0 (2026-12-11)

First public form: 86 skills, 6 style orchestras, the Top 10 effects, the production layer, exemplar-clone with the goodness inventory, and clone-qa. Built and corrected the same day from a real clone run and its error log.
