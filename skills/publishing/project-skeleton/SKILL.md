---
name: project-skeleton
description: The folder structure every hub job creates, so footage, transcripts, plans, renders, and logs are always in the same place and any job can be resumed. Triggers on "set up the project," "project folder," "where do files go," at the start of any hub job.
---

# Project Skeleton

Every hub job, whatever the style, creates this structure in the working folder before anything else happens:

```
<project-name>/
  raw/            the user's original files, untouched, never edited in place
  transcripts/    transcript.txt, transcript.words.json, transcript.srt, fix log, glossary.txt
  plans/          moment maps, clip lists, storyboards, beat maps, style sheets
  assets/         sourced SFX, music, images, fonts, with assets-log.md naming source and licence for each
  renders/        working renders, named by version (v1, v2), never "final"
  exports/        platform files only, named by the export-presets convention
  qa/             frame grids, caption QA reports, loudness numbers
  delivery.md     what was delivered, with titles, descriptions, and the checks that passed
```

## Rules

- `raw/` is read-only in practice: every edit works on copies or references. If raw is damaged, the job is over, so it is never at risk.
- `delivery.md` is written as the job goes, not reconstructed at the end. A resumed job (by the user, or a different agent) starts by reading it.
- The style pack (`style-pack.md`) and glossary live at project root or in `transcripts/` respectively, and are named in `delivery.md` so the next job finds them.
- When a job finishes, `renders/` may be pruned by the user. Nothing else is deleted by the agent, ever.

## Enforcement

Run `tools/skeleton.py PROJECT_DIR [MEDIA...]` at the start of a job: it creates the folders, writes `files.md` with measured media facts, and starts `delivery.md`. The build reads a `plan.json` (the plan-template shape, extended by the renderer) rather than hard-coding values in a script, so a resumed job reconstructs from files, not from code archaeology. `delivery.md` is written as the job goes; writing it at the end from memory is how deviations get lost.
