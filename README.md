# Video Editing Skills

**You record a long video. Claude turns it into shorts. You just type what you want.**

No editing software to learn. No timeline. No rendering settings. You open Claude, paste two messages, and approve a plan. That is the whole skill.

Made by Phillip Alcock (PCA Media), a teacher who makes videos about AI.

## Do this, exactly

**1. Open Claude Code.** (The Claude desktop app works too.) Open it in any folder on your computer. An empty folder is perfect.

**2. Type this, word for word, and press enter:**

```
Set up the Video Editing Skills hub. Clone https://github.com/phillipalcock/video-editing-skills into this folder, read the README and manifest.json, and tell me when you are ready. Do not edit anything yet.
```

Wait until Claude says it is ready. You only ever do this step once.

**3. Give Claude your video.** Drag the video file into the chat. Or type where it is, like `the video is on my Desktop, it is called lesson.mp4`.

**4. Type the name of the style you want.** Pick one from the Top 10 below, and type a message like this one:

```
Use the Viral Shorts orchestra, agent demo style, on my video. Analyse the video first, then show me your plan before you edit anything.
```

**5. Say yes to the plan.** Claude shows you the clips it found and what it will do. Type `yes`, or type what you want changed. Nothing is made before you say yes.

**6. Post your clips.** Claude hands back finished clips with titles and descriptions written for you.

That is it. Setup once, then every video after that is steps 3 to 6.

## The prompt people actually use

Most people do not start with a style name. They start with two files: their raw footage, and a viral video they wish theirs felt like. Put both in one folder, open Claude in that folder, and paste this:

```
We're going to be working inside this folder. I have my raw footage (tutorial.mp4) and a viral video whose editing style I want to copy (viral-video1.mp4).

First, deeply analyse viral-video1.mp4 and break its editing style down to every exact component: the pacing and cut rhythm, the types of motion graphics, the exact keyframe animations, how smooth they are, the S-curve easing on the keyframes, the sound effects, and the music style. Show me that style sheet.

Next, analyse tutorial.mp4, the transcript and the visuals, and plan the 10 most viral Shorts we can pull from it. For each Short give me: the exact start and end timestamps, the viral angle, the opening hook, and the full editing plan in the style you extracted. If the footage honestly holds fewer than 10, say so and plan those. Show me the plan and wait for my yes.

Then edit the Shorts in that exact style. Put heavy emphasis on the first 3 to 5 seconds of every Short: ultra-high motion, high impact, that is the scroll-stopper. Match the motion graphics and the S-curve smoothness of the original, and choose the best sound effects and music for each edit. You have my permission to use the internet to source any sound effects, music, or assets you need, as long as they are licensed for use, and keep a list of what you used.
```

That one prompt is the whole hub working at full power: analysis first, a plan you approve, then edits in a cloned style with hooks built like they matter. Every Top 10 effect below also works this way: name the effect, drop in a viral video sample if you have one, and the effect takes its feel from your sample.

## Just ask for things like this

You do not need to know any style names. If you can dream it, type it in plain words and the hub works out which skills and motions to use. Zoom-ins, flashing cuts, words that pop, diagrams that draw themselves: that is the hub's problem, not yours. Start with sentences like these:

1. **Turn my long tutorial into viral clips.**
   Type: `Turn my long tutorial into viral clips. Analyse it first and show me the best moments before you cut.`
2. **Make my video look exciting.** Zoom-ins on the good lines, fast cuts, things moving when I talk.
   Type: `Make my video more exciting. Add zoom-ins, punch cuts, and motion where it helps, and show me the plan first.`
3. **Add teaching motion to my tutorial.** Diagrams that build as I explain, numbers that pop when I say them.
   Type: `Add educational motion pieces to my tutorial: diagrams that build as I talk, and my key numbers shown big.`
4. **Tidy up me talking.** Cut my mistakes, my ums, and the dead air.
   Type: `Clean up my talking video. Show me the mistakes you found before you cut any of them.`
5. **Turn my news video into shorts.** One story per clip, with the source on screen.
   Type: `Turn my AI news video into one short per story, with the source shown on screen.`
6. **Make it look like a game, an old camera, or a chalkboard.**
   Type: `Make my video look like a GTA loading screen.` (Or: `an old 2003 camcorder`, or `a chalkboard lesson`.)
7. **Show the wrong way and the right way together.**
   Type: `Show the wrong way and the right way side by side for this topic: [YOUR TOPIC].`
8. **Cut it to the music.** Every cut on the beat.
   Type: `Cut my video to the beat of this song: [SONG OR FILE]. Show me the beat map first.`
9. **Put big popping captions on it.** The important word lights up.
   Type: `Add popping captions to my video, with the key word highlighted in colour.`
10. **Zoom into my screen where it matters,** so people on phones can actually see what I clicked.
    Type: `Zoom into the important parts of my screen and label them, so it is easy to follow on a phone.`
11. **Make my podcast a video.** A moving waveform, captions, something to look at.
    Type: `Turn my podcast audio into a video with a moving waveform and captions.`
12. **Copy a clip you love.** Drop in the clip and type:
    `Copy the editing style of this viral video: its pace, captions, and motion. Make my video feel like it. Do not copy its words.`

If your idea is not on this list, type it anyway in your own words. The conductor's whole job is turning "make it pop" into the right combination of skills.

## The Top 10 orchestrations

Ten effects. Each one eats **20 to 30 seconds of raw footage** and hands back a finished short. You never learn their settings. You connect the hub, drop in a clip, and type one sentence: **"Analyse this video and create a [name] effect."** Each effect below is a real orchestration file in this library, so naming it installs exactly its skills and follows its steps.

### 1. The Showcase Effect
Split screen, 9:16. Your proof on top, you claiming it below. On the key line the top zooms hard into the evidence.
Type: `Analyse this video and create a Showcase Effect. Show me your plan before you edit.`

### 2. The GTA Drop
Your best frame becomes a painted loading screen, bar filling, then it rips into your clip and MISSION PASSED slams in at the win.
Type: `Analyse this video and create a GTA Drop effect. Show me your plan before you edit.`

### 3. The Trailer Cut
Your footage as a game trailer: a shot every 3 seconds, neon grade, slow-motion dead stop at the end.
Type: `Analyse this video and create a Trailer Cut effect. Show me your plan before you edit.`

### 4. Time Machine '03
Your clip as real 2003 home video: timestamp, focus hunting, wobble, and nothing modern left in frame.
Type: `Analyse this video and create a Time Machine '03 effect. Show me your plan before you edit.`

### 5. The Showdown
Wrong way vs right way in one frame, cross against tick, one word at a time between them.
Type: `Analyse this video and create a Showdown effect. Show me your plan before you edit.`

### 6. Drop the Beat
Every cut lands on the music. Ramps into the drop, slow motion on the big moment.
Type: `Analyse this video and create a Drop the Beat effect with this track: [TRACK]. Show me the beat map before you edit.`

### 7. The Infinite Dive
The camera dives into the screen inside your screen, level after level, and lands on the reveal.
Type: `Analyse this video and create an Infinite Dive effect. Show me your plan before you edit.`

### 8. The Living Diagram
You explain, the diagram draws itself beside you in time with your voice, numbers landing on their words.
Type: `Analyse this video and create a Living Diagram effect. Show me your plan before you edit.`

### 9. Headline Pop
You claim it, the real headline slams in above you, and the key number fills the screen on the word you say it.
Type: `Analyse this video and create a Headline Pop effect. Show me your plan before you edit.`

### 10. Chalk It Up
Your lesson chalked onto a board as you teach it. The final board is a handout your students keep.
Type: `Analyse this video and create a Chalk It Up effect. Show me your plan before you edit.`

## Two habits that make every clip better

**Always make Claude analyse your video first.** Every prompt in this library starts with analysis: transcribe it, find the strongest moments, say why they are strong, then propose the plan. An agent that has studied your video cuts your best moments. One that has not, guesses.

**Use a viral video sample when you have one.** Drop in a clip you love, named something simple like `viral-video1.mp4`, and type: `Copy the editing style of viral-video1.mp4: its pace, its captions, its motion, and how it shows proof. Do not copy its words.` This library has a built-in standard (an AI building a 3D animation on screen, result visible in the first 2 seconds, proof for every claim), but your own sample always wins.

## Built to be accurate, not just pretty

Under the styles sits a production layer that runs on every job: transcription with word-level timestamps and a correction pass (so cuts and captions land on the real words), cutting rules with real numbers, caption readability limits, motion curves with actual easing values, a sound kit and a loudness standard, export presets per platform, and a frame-by-frame final check on the exported file. You never see most of it. You just get clips that are right.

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
