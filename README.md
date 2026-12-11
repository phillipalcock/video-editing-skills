# Video Editing Skills

**You record. Claude edits. You just type what you want.**

No editing software to learn. No timeline. No render settings. You open Claude, paste one setup message, drop in a video, approve a plan, and get finished clips back with titles and descriptions written for you.

Made by Phillip Alcock (PCA Media), a teacher who makes videos about AI.

## Contents

- [Start here: setup (2 minutes, once)](#start-here-setup-2-minutes-once)
- [Then pick your way in](#then-pick-your-way-in)
- [What good actually looks like](#what-good-actually-looks-like)
- [Way 1: Copy a viral video you love](#way-1-copy-a-viral-video-you-love)
- [Way 2: The Top 10 effects](#way-2-the-top-10-effects)
- [Way 3: Just ask in plain words](#way-3-just-ask-in-plain-words)
- [Two habits that make every clip better](#two-habits-that-make-every-clip-better)
- [If something goes wrong](#if-something-goes-wrong)
- [Why the clips come out accurate](#why-the-clips-come-out-accurate)
- [How the hub is organised](#how-the-hub-is-organised)
- [What you need](#what-you-need)
- [For educators](#for-educators)
- [Licence](#licence)

## Start here: setup (2 minutes, once)

**1. Open Claude Code** (the Claude desktop app works too) in any folder on your computer. An empty folder is perfect.

**2. Paste this, word for word:**

```
Set up the Video Editing Skills hub. Clone https://github.com/phillipalcock/video-editing-skills into a subfolder called hub inside this folder (my videos are already here; do not move, rename, or overwrite anything). If a hub subfolder already exists, pull the latest version of it instead. Read hub/README.md and hub/manifest.json, run hub/tools/doctor.py and tell me what it reports, then tell me when you are ready. Do not edit anything yet.
```

**3. Wait** until Claude says it is ready. It will also tell you what the doctor check found: your machine's transcription speed route, so there are no surprises mid-job.

That is the whole setup, and you only do it once. From now on, every video is just: drop the video in, type what you want, approve the plan, get your clips.

## Then pick your way in

There are three ways to use the hub. Pick the one that sounds like you:

- **"I have a viral video I wish mine felt like"** → Way 1, below. This is what most people use.
- **"I want a specific cool effect"** → Way 2, the Top 10 effects. One sentence each.
- **"I just want clips from my long video"** → Way 3, plain words. No style names needed.

Whichever way you pick, the same promise holds: **Claude analyses your video first, shows you a plan, and edits nothing until you say yes.**

## What good actually looks like

This hub was built against one benchmark video, and its first clone taught us the difference between tidy and good. A tidy edit has zooms, captions, and icons. A good one has these, all measurable, all now built into the hub's rules:

- **The first 2 seconds carry a claim and the result.** Not a question, not a warm-up. The finished thing is on screen while the claim is spoken.
- **The layout never sits still.** The benchmark changes layout every 1 to 2 seconds: split screen, full-screen proof, full-screen face for the big lines, the result playing full screen. One layout held for a whole video is the most common way clones fall short.
- **Every claim gets proof within 2 seconds**, in a chain: the prompt, the working, the numbers, the finished thing. Proof is full screen when it is being examined, not a small card in a corner.
- **The face is big when the face is the point**, and no part of the frame is left as empty blur. Dead space reads as unfinished.
- **Colours mean things.** In the benchmark, red is for denials, teal for the technical nouns, green for the payoff. The hub keeps the meanings, not just the colours.
- **It ends on the strongest visual**, the finished thing itself, with the call to action as a caption. Not a plain text card.

Every clone job now ends with a comparison: your video's frame grid next to the sample's, scored against these points, with the two weakest fixed before delivery. You see the score. So do we.

One honest boundary: the hub clones **editing**. If a sample's spectacle is generated media (a 3D animation, an AI video), the plan marks those slots for you to supply, with the exact moments and durations, and the edit is built around them. The editing will be ready for your layer the moment you drop it in.

## Way 1: Copy a viral video you love

Put two files in one folder: your raw footage, and a viral video whose editing you want to clone. Open Claude in that folder and paste this, swapping the two file names in brackets for your own:

```
Okay, we're going to be working inside this folder that I've attached. I have my raw footage ([YOUR RAW FOOTAGE FILE]) and a sample of the viral editing style I want you to clone ([YOUR SAMPLE VIDEO FILE]).

First, deeply analyze [YOUR SAMPLE VIDEO FILE] and break its viral editing style down to every exact component: the pacing and cut rhythm, the type of motion graphics, the exact keyframe animations, animation smoothness, S-curve curvature and easing on the keyframes, sound effects, and music style.

Next, analyze [YOUR RAW FOOTAGE FILE] (both the transcript and the visuals) to identify the most viral Shorts we can pull from it. For each one, map out the exact start/end timestamps, the viral angle, the opening hook, and the full viral editing plan, using the exact editing style you extracted from [YOUR SAMPLE VIDEO FILE].

Then, edit the Shorts in that exact same viral editing style. Put heavy emphasis on the first 3 to 5 seconds of every Short to be ultra-high motion and high impact, because that's the scroll-stopping hook that grabs people. Match every detail of the motion graphics and the S-curve keyframe smoothness, and always choose the best sound effects and music across each edit. You have full permission to use the skills you have, and to use the internet to source any assets, SFX, or music you need.
```

What happens next: you get a style sheet, then a plan of Shorts with timestamps and hooks. Approve it (or change it), and Claude edits. The hub's rules ride along automatically: the layout rhythm gets matched, not just the graphics, and the finished Shorts are compared against your sample and scored before delivery. The style is copied. The words and content are never copied; they are yours.

## Way 2: The Top 10 effects

Each effect takes **20 to 30 seconds of raw footage** and returns a finished short. Every line below starts by saying where to work: swap **[YOUR FOLDER]** for the folder your video is in, and **[YOUR VIDEO FILE]** for your clip's name. Then type the line as it stands.

**1. The Showcase Effect.** Split screen, 9:16: your proof on top, you claiming it below, hard zooms into the evidence on the key line.
`Work in this folder: [YOUR FOLDER]. Analyse [YOUR VIDEO FILE] and create a Showcase Effect. Show me your plan before you edit.`

**2. The GTA Drop.** Your best frame becomes a painted loading screen, bar filling, then it rips into your clip and MISSION PASSED slams in at the win.
`Work in this folder: [YOUR FOLDER]. Analyse [YOUR VIDEO FILE] and create a GTA Drop effect. Show me your plan before you edit.`

**3. The Trailer Cut.** Your footage as a game trailer: a shot every 3 seconds, neon grade, slow-motion dead stop at the end.
`Work in this folder: [YOUR FOLDER]. Analyse [YOUR VIDEO FILE] and create a Trailer Cut effect. Show me your plan before you edit.`

**4. Time Machine '03.** Your clip as real 2003 home video: timestamp, focus hunting, wobble, nothing modern left in frame.
`Work in this folder: [YOUR FOLDER]. Analyse [YOUR VIDEO FILE] and create a Time Machine '03 effect. Show me your plan before you edit.`

**5. The Showdown.** Wrong way vs right way in one frame, cross against tick, one word at a time between them.
`Work in this folder: [YOUR FOLDER]. Analyse [YOUR VIDEO FILE] and create a Showdown effect. Show me your plan before you edit.`

**6. Drop the Beat.** Every cut lands on the music. Ramps into the drop, slow motion on the big moment.
`Work in this folder: [YOUR FOLDER]. Analyse [YOUR VIDEO FILE] and create a Drop the Beat effect with this track: [YOUR MUSIC FILE]. Show me the beat map before you edit.`

**7. The Infinite Dive.** The camera dives into the screen inside your screen, level after level, and lands on the reveal.
`Work in this folder: [YOUR FOLDER]. Analyse [YOUR VIDEO FILE] and create an Infinite Dive effect. Show me your plan before you edit.`

**8. The Living Diagram.** You explain, the diagram draws itself beside you in time with your voice, numbers landing on their words.
`Work in this folder: [YOUR FOLDER]. Analyse [YOUR VIDEO FILE] and create a Living Diagram effect. Show me your plan before you edit.`

**9. Headline Pop.** You claim it, the real headline slams in above you, and the key number fills the screen on the word you say it.
`Work in this folder: [YOUR FOLDER]. Analyse [YOUR VIDEO FILE] and create a Headline Pop effect. Show me your plan before you edit.`

**10. Chalk It Up.** Your lesson chalked onto a board as you teach it. The final board is a handout your students keep.
`Work in this folder: [YOUR FOLDER]. Analyse [YOUR VIDEO FILE] and create a Chalk It Up effect. Show me your plan before you edit.`

Got a viral video sample in the same folder? Add one line to any of the above: `Take the feel from [YOUR SAMPLE VIDEO FILE].` The effect keeps its shape and takes its pace, captions, and motion from your sample.

## Way 3: Just ask in plain words

No style names. Type what you want, the hub works out the skills. Copy any of these and make them yours:

- **Clips from a long video:** `Turn my long tutorial into viral clips. Analyse it first and show me the best moments before you cut.`
- **More exciting:** `Make my video more exciting. Add zoom-ins, punch cuts, and motion where it helps, and show me the plan first.`
- **Teaching motion:** `Add educational motion pieces to my tutorial: diagrams that build as I talk, and my key numbers shown big.`
- **Tidy talking head:** `Clean up my talking video. Show me the mistakes you found before you cut any of them.`
- **News into shorts:** `Turn my AI news video into one short per story, with the source shown on screen.`
- **A look:** `Make my video look like a GTA loading screen.` (Or `an old 2003 camcorder`, or `a chalkboard lesson`.)
- **Wrong vs right:** `Show the wrong way and the right way side by side for this topic: [YOUR TOPIC].`
- **Cut to music:** `Cut my video to the beat of this song: [SONG OR FILE]. Show me the beat map first.`
- **Captions:** `Add popping captions to my video, with the key word highlighted in colour.`
- **Screen zooms:** `Zoom into the important parts of my screen and label them, so it is easy to follow on a phone.`
- **Podcast to video:** `Turn my podcast audio into a video with a moving waveform and captions.`
- **Copy a style:** `Copy the editing style of this viral video: its pace, captions, and motion. Make my video feel like it. Do not copy its words.`

Your idea not on the list? Type it anyway. Turning "make it pop" into the right combination of skills is the conductor's whole job.

## Two habits that make every clip better

**Analyse first, always.** Every prompt above starts with analysis for a reason: an agent that has studied your video cuts your best moments. One that has not, guesses.

**Bring a sample when you can.** A clip you love, named something simple like `viral-video1.mp4`, beats any description of a style. The hub has a built-in quality standard (result on screen in the first 2 seconds, proof for every claim), but your sample always wins.

## If something goes wrong

- **Claude started editing without a plan.** Stop it and type: `Stop. Show me the plan first and wait for my yes.` Every workflow in this hub is plan-first; an edit without a plan is off-script.
- **The style is not what you meant.** Name the effect or drop in a sample video. Plain descriptions drift; examples do not.
- **A name or word is wrong in the captions.** Say which word. The transcript gets fixed in the project's glossary, and that fix applies to every clip after it.
- **The clip feels slow.** Type: `Tighten it: cut the silences and fillers, keep my meaning exactly.` The hub's cut rules do the rest.
- **Claude seems to be following old rules.** You may have two copies of the hub: an old one at your folder root and the current one in `hub/`. The doctor check warns about this. Archive the old copy and work from one hub.
- **A render is taking forever, or you want to see it before committing.** Type: `Render only the first 5 seconds and show me the frame grid.` A cheap test render catches layout, caption, and hook problems before a full render spends your time.

## Why the clips come out accurate

Under the styles sits a production layer that runs on every job: transcription with word-level timestamps and a correction pass, so cuts and captions land on the real words; cutting rules with real numbers; caption readability limits; motion curves with actual easing values; a sound kit and a loudness standard; export presets per platform; and a frame-by-frame final check on the exported file. You never see most of it. You just get clips that are right.

## How the hub is organised

- `orchestrator/` - the conductor. It routes your request to a style and installs what the style needs.
- `styles/` - one folder per style, each a complete orchestrated workflow, plus the Top 10 effects in `styles/top10/`.
- `skills/` - the individual skills, organised by job: `clipping`, `cutting`, `text-and-titles`, `screen-and-graphics`, `motion-and-effects`, `publishing`.
- `manifest.json` - the machine-readable catalogue: every style, the skills it needs, and where they live. Agents read this, not the README.
- `tools/` - the toolkit: scripts that ship with the hub and run the measurable parts the same way on every machine (doctor check, contact sheets, loudness, caption QA and rendering, sound generation, the plan template).
- `docs/` - `RECORDING.md` (record it right, the cheapest quality there is) and `CONSENT.md` (the educator checklist and release wording).
- `examples/` - golden examples for calibrating quality, and a five-minute test project to verify a fresh setup.
- `lessons.md` - what real runs taught the hub, appended after every job.
- `SOURCES.md` - where every skill came from and its licence.

## What you need

- An AI agent that can use skills (for example Claude Code).
- Some styles drive **Tella** through its MCP server and need your own Tella account. The clipping styles also have a local route using FFmpeg and Whisper. Each style states what it needs before it starts.

## For educators

The hub was built by a teacher. The clipping styles carry educator rules by default: captions always on, one complete idea per clip, student faces and names flagged before anything ships, and only your own recordings or ones you have the rights to.

## Licence

MIT for the original material in this repository. Third-party skills keep their own licences; see `SOURCES.md`.
