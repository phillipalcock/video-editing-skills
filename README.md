# Video Editing Skills

A hub of video editing skills and style orchestras, by Phillip Alcock (PCA Media).

Skills are single jobs: cut the mistakes, animate the titles, spotlight the screen. **Styles are orchestras**: tested combinations of skills that produce one recognisable kind of video. You do not pick skills. You pick a style, and the orchestra installs the skills it needs and runs them in order.

## Use it in 30 seconds

1. Connect this repository to your AI agent (in Claude Code, add the repo to your project, or clone it).
2. Give the agent a video and name a style:

> "Use the **viral shorts** orchestra, agent demo style, on this recording of my AI news show."

3. The conductor reads the catalogue, installs the skills that style needs into your project, shows you the plan, and edits once you approve.

## The styles

| Style | Give it | Get back |
| --- | --- | --- |
| **viral-shorts** | One long video: a tutorial, a talk, an AI news recording | A pack of vertical shorts in your chosen variant: popping text, agent demo, agent style, influencer, or clean educator |
| **tutorial-series** | Your step by step tutorial recording | A numbered series of shorts, one complete step each, with the prompts you typed as copy-ready text |
| **ai-news-shorts** | A long AI news or commentary recording | One short per story, source shown on screen, key number as a callout |
| **talking-head-polish** | A raw talking head recording in Tella | The same video tightened: mistakes out, filler trimmed, punch-ins and layouts where they help |
| **explainer** | A script or a recorded explanation | An explainer where diagrams and numbers animate in time with the voice |
| **launch** | A launch recording plus the offer details | A launch video built around one action, with a matching end card |

The quality bar for shorts is written into the viral-shorts orchestra: a claim in the first 2 seconds with the proof already on screen, evidence shown for every claim, real numbers, a new visual every 1 to 2 seconds.

## How it is organised

- `orchestrator/` - the conductor. It routes your request to a style and installs what the style needs.
- `styles/` - one folder per style, each a complete orchestrated workflow.
- `skills/` - the individual skills, organised by job: `clipping`, `cutting`, `text-and-titles`, `screen-and-graphics`, `motion-and-effects`, `publishing`.
- `manifest.json` - the machine-readable catalogue: every style, the skills it needs, and where they live. Agents read this, not the README.
- `SOURCES.md` - where every skill came from and its licence.

## What you need

- An AI agent that can use skills (for example Claude Code).
- Some styles drive **Tella** through its MCP server and need your own Tella account. The clipping styles also have a local route using FFmpeg and Whisper. Each style states what it needs before it starts.

## For educators

The hub was built by a teacher. The clipping styles carry educator rules by default: captions always on, one complete idea per clip, student faces and names flagged before anything ships, and only your own recordings or ones you have the rights to.

## Licence

MIT for the original material in this repository. Third-party skills keep their own licences; see `SOURCES.md`.
