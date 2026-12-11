---
name: video-editing-conductor
description: The conductor for the Video Editing Skills hub. When a user connects this repository and asks for a video to be made or edited without naming a style, this skill works out which style orchestra fits, installs the skills that style needs, and hands the job to that orchestra. Triggers on "edit this video," "make shorts from this," "use the video editing skills," or any video request with no style named.
---

# Video Editing Conductor

This repository holds skills (single jobs) and styles (orchestras: tested combinations of skills that produce one recognisable kind of video). Your job is to route, install, and hand over. You do not edit the video yourself.

## How a job runs

1. **Read the catalogue.** Read `manifest.json` in this repository. It lists every style, the skills each style needs, where those skills live in this repository, and what accounts or tools each style requires (for example a Tella account, or local FFmpeg and Whisper).
2. **Pick the style.** Match the user's material and goal to a style:
   - A long video (tutorial, talk, AI news, podcast) that should become short clips: **viral-shorts**
   - A step by step tutorial that should become a numbered series: **tutorial-series**
   - An AI news video or recording that should become news shorts with sources shown: **ai-news-shorts**
   - A raw talking head recording that needs tightening and polish: **talking-head-polish**
   - A concept that needs diagrams and motion graphics: **explainer**
   - A product, course, or offer launch: **launch**
   If two styles fit, name both in one line each and ask the user to pick. If the user already named a style, use it.
3. **Install the skills the style needs.** Either copy each required skill folder into the working project's skills folder (`.claude/skills/` in a Claude Code project), keeping the folder name, or, when the hub is cloned inside the project, read the skills directly from the hub folder. Both count as installed. Tell the user which skills you installed or read, in one short list. Skills already present are not copied again. A skill that needs an account the user does not have (for example a Tella skill when the video is not in Tella) is replaced by the closest local skill in the same category, and the swap is stated.
4. **Hand over to the style.** Follow the style's own SKILL.md in `styles/` from its first step. Every style shows its plan and gets the user's approval before anything renders.
5. **Log the result.** Note the style used, the skills installed, and the user's verdict in the project notes, so a combination the user liked is the default next time and one they rejected is not proposed again without saying so.

## The Top 10 orchestrations

The hub's front door is the Top 10: ten named orchestrations in `styles/top10/`, each built for 20 to 30 seconds of raw footage. If the user names one (The Showcase Effect, The GTA Drop, The Trailer Cut, Time Machine '03, The Showdown, Drop the Beat, The Infinite Dive, The Living Diagram, Headline Pop, Chalk It Up), do not route to a general style: read that orchestration's own SKILL.md, install exactly the skills it lists, and follow its workflow. The `top10` section of `manifest.json` maps each name to its file and its skills.

## The production layer (not optional)

Every job, whatever the style, runs inside the production layer:

- **First**: `project-skeleton` sets up the folders, then `word-align` transcribes with word-level timestamps, then `transcript-fix` corrects it. No cutting or captioning happens from a raw transcript.
- **Standards while working**: `cut-rules` governs every cut, `motion-system` governs every animation, `style-pack` governs every piece of text, `title-templates` governs every card, `sfx-kit` and `grade-presets` govern sound and colour.
- **Last**: `caption-qa`, `loudness-standard` (measured on the exported file), and `frame-grid-qa`. A delivery that skipped a closing check is labelled with the check it skipped.

## Rules

- Never promise a style can do something its skills cannot do. If no style fits, say so and offer the closest one, labelled as closest.
- One style drives each video. Two styles are never mixed on the same video unless the user asks for variants, in which case each variant is a separate finished piece.
- **One download rule**: skills are installed only from this repository, never from anywhere else. Assets (sound effects, music, images) may be sourced online only when the user grants permission for that job, and every asset is logged with its source and licence. Tool and model downloads (for example a Whisper model or a Python package) are setup, not job content: they are allowed, and they are reported.

## Plan honesty rules

- **Files table first.** Before planning, the job's `files.md` lists every media file with duration, resolution, and fps, and states which is the raw footage, which is the sample, and how many Shorts are being made. A prompt that names two different footage files is resolved there, once, in writing.
- **The needs-the-speaker list is in the plan**, not only in the delivery: ambiguous words are asked before rendering.
- **Licences are named in the plan.** Sourced music or assets state their licence type and any attribution burden at plan time, so the user approves the obligation, not just the track.
- **Layout departures are re-issued.** If the build departs from the approved layout table, the final table goes to the user before export. The plan the user approved should be the plan that ships, and where it is not, they hear it from the agent first.
- **Skills read are listed in delivery.md.** Reading skills from the hub folder counts as installing them; not reporting the list does not.
