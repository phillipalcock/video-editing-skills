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

## Copy-ready prompts

Each style ships with the full prompt inside its own file in `styles/`. These are the same prompts, collected here so you can copy one without opening the folders.

### Viral Shorts

Copy this into Claude Code (or your agent), attach or name your video, and change the style line to the variant you want: `agent demo`, `popping text`, `agent style`, `influencer`, or `clean educator`.

```
Use the viral shorts orchestra from the video-editing-skills hub on this video: [FILE NAME OR PATH]

STYLE: agent demo

CONTEXT
This is a long video I made and own. I want short vertical clips that each stand alone and send people to the full video.

WORKFLOW
1. Read the hub manifest and install only the skills this style needs. List what you installed before you do anything else.
2. Transcribe the whole video and build a moment map with timestamps.
3. Score every moment: hook in the first 3 seconds, self-contained, one idea, visual proof on screen.
4. Show me a clip list: start, end, working title, the hook line, and why it works. DO NOT cut anything until I approve the list.
5. Cut the approved clips at 9:16 and apply the style below.
6. Run your checks (below), fix what fails, then deliver.

STYLE RULES (agent demo)
- Split screen: the demo or screen on top, me presenting below. If the demo needs the full frame, put me in a corner panel, never remove the demo.
- The hook is a claim, and the finished result is already on screen while I say it. First 2 seconds decide everything.
- Captions: bold white words on a black pill, 1 to 3 words at a time, the load-bearing word highlighted in colour (tool name, number, or the negation).
- Proof chain, not promises: show the prompt, then the code or settings, then progress (a filling grid, a counter, a log), then the finished result playing.
- State real numbers and show them on screen: frames, minutes, seconds, resolution. Never round a number into hype.
- A new visual every 1 to 2 seconds. No shot outstays its point.

CHECKS BEFORE YOU DELIVER
- Hook lands in the first 3 seconds of every clip.
- Captions match the words actually spoken, word for word.
- Every clip makes sense to someone who never sees the long video.
- No graphic covers the thing being talked about.
- My words are in their original order. You have not reordered sentences to build a hook.

RULES
- Only my own recordings, or ones I confirm I have rights to.
- If a student or a minor appears (face, name, or voice), stop and flag it before shipping that clip.

DELIVER: the clips, a title and description for each, hashtags, and the source timestamp of each clip in the long video.
```

Swap the style line and the STYLE RULES change with it: **popping text** swaps in word-by-word exploding captions, data callouts for numbers, and no opening title card. **Agent style** swaps in screen callouts, redrawn UI moments, and numbered steps for demos and AI news. **Influencer** swaps in tight auto-cut, punch-in camera moves on the emphatic lines, and one hype transition at the turn of the idea. **Clean educator** swaps in plain captions, a topic title card, callouts only where the screen is discussed, and an end card naming the full video.

### Tutorial Series

Copy this into Claude Code (or your agent) and name your tutorial recording.

```
Use the tutorial series orchestra from the video-editing-skills hub on this tutorial recording: [FILE NAME OR PATH]

CONTEXT
This is my own step by step tutorial. I teach by showing slides or a screen (for example a tool like Gemini Notebook, Claude, or Ideogram). I want a numbered series of shorts, one complete step per short, that works as a playlist.

WORKFLOW
1. Read the hub manifest and install only the skills this style needs. List what you installed.
2. Transcribe the recording and detect the steps from the recording itself: a new step starts when the goal on screen changes, never at a fixed time interval.
3. Show me the step map: step number, start, end, and the one thing that step teaches. DO NOT cut anything until I approve the map.
4. Cut one short per approved step at 9:16 (or the size I confirm), keeping the screen and cursor legible at phone size. Crop or zoom to the active part of the screen rather than shrinking the whole screen.
5. Every short: opens with a title card (series name, episode number, step name), spotlights and labels the screen moments with callouts, ends with a one line recap and the name of the next step.
6. Capture every prompt, setting, or line I typed, word for word, as copy-ready text for that episode.
7. Run the checks, fix what fails, then deliver.

CHECKS BEFORE YOU DELIVER
- Each episode stands alone AND the step is complete: nothing essential is left behind in the long video.
- Captions are on and match the words spoken.
- Screen text is readable at phone size in every episode.
- Episode order follows the recording. Steps were not merged or split to hit a target count.

RULES
- Only my own recordings, or ones I confirm I have rights to.
- If student data is visible on screen (names, work, faces), stop and flag it before building that episode.

DELIVER: the episodes in playlist order, per-episode descriptions that include the copy-ready prompts and a link back to the full tutorial at the matching timestamp, and the step map.
```

### AI News Shorts

Copy this into Claude Code (or your agent) and name your news recording.

```
Use the AI news shorts orchestra from the video-editing-skills hub on this recording: [FILE NAME OR PATH]

CONTEXT
This is a long AI news or commentary recording I made. I want one short per story, each short carrying its source on screen, built to the hub quality benchmark: claim first, proof on screen, real numbers, a new visual every 1 to 2 seconds.

WORKFLOW
1. Read the hub manifest and install only the skills this style needs. List what you installed.
2. Transcribe the recording and split it into stories. A story is one topic with one claim.
3. Show me the story list: story, start, end, the claim in one line, and the proof you will show on screen. DO NOT cut anything until I approve the list.
4. Cut each approved story as its own short at 9:16: the claim in the first 3 seconds, the source (publication, headline, or document) visible on screen while it is discussed, the key number as a big callout timed to the spoken word.
5. Add a story title card in one consistent design across all the shorts.
6. Run the checks, fix what fails, then deliver.

CHECKS BEFORE YOU DELIVER
- Every factual claim in a short traces to the source shown on screen in that short.
- No claim is stronger than its source, and no figure, date, or quote appears that the source does not support.
- Dates are the story's dates, not the recording date.
- Where a short mixes news with my opinion, the title card marks the opinion as my take.

RULES
- Never invent a figure, date, or quote. If I say something in the recording and no source can be shown for it, flag that clip to me instead of shipping it silently.

DELIVER: the shorts, a plain news title for each, and descriptions naming the source (leave a link placeholder for me to fill).
```

### Talking Head Polish

Copy this into Claude Code (or your agent) and name your recording in Tella.

```
Use the talking head polish orchestra from the video-editing-skills hub on this Tella recording: [VIDEO NAME OR LINK]

CONTEXT
This is a raw talking head recording of me. I want it back tightened and watchable, with my meaning unchanged. Tightening removes time, never content.

WORKFLOW
1. Read the hub manifest and install only the skills this style needs. List what you installed.
2. Find the retakes, false starts, and mistakes. Show me the list with timestamps. DO NOT cut anything until I approve the list.
3. Cut the approved mistakes, then tighten filler words and silent pauses. Keep deliberate pauses, emphasis, and laughs.
4. Apply layouts and camera moves: punch in on the emphatic lines, change layout when a screen or graphic joins, come back out when it leaves. Every move needs a reason: to read, to follow, or to emphasise.
5. Check lip sync on a spoken close-up. Fix it only if it is actually off, and tell me the offset you applied.
6. Run the checks, fix what fails, then deliver.

CHECKS BEFORE YOU DELIVER
- No cut lands mid-word, and no seam sounds clipped.
- No punch-in is too short to read.
- The first 10 seconds contain no dead air.
- Nothing I said has been reordered or removed except the cuts I approved.

RULES
- If the recording is not in Tella, stop and tell me, and offer the local route (transcribe, cut list, FFmpeg) instead of improvising.

DELIVER: the polished video and a one line summary of what was cut and tightened.
```

### Explainer

Copy this into Claude Code (or your agent) and paste your script, or name your recorded explanation.

```
Use the explainer orchestra from the video-editing-skills hub.

INPUT: [PASTE SCRIPT, OR NAME THE RECORDED EXPLANATION]

CONTEXT
I want one explainer video where the graphics build in time with the explanation. One point, one visual look, nothing decorative that does not teach.

WORKFLOW
1. Read the hub manifest and install only the skills this style needs. List what you installed.
2. Plan first: state the one point of the whole video in one sentence, finalise the script word for word, and write a storyboard with one line per sentence naming exactly what is on screen at that moment. Show me the plan. DO NOT build anything until I approve it.
3. Set the motion design once: typeface, palette, easing curve, and move durations. Every graphic in the video follows this design. Show me one sample graphic for approval before building the rest.
4. Build the graphics against the storyboard: each diagram assembles in the order the voice explains it, each number lands on its spoken word, product screens are redrawn natively so they animate cleanly.
5. Transitions only where the topic changes. Check every transition frame by frame for flash frames and half-drawn states.
6. Run the checks, fix what fails, then deliver.

CHECKS BEFORE YOU DELIVER
- Sound off: the story still reads from the visuals alone.
- Screen off: nothing essential is only visual, the voice carries it.
- No diagram shows a step before the voice reaches it.
- Every graphic matches the one design system. A graphic that breaks it gets rebuilt, not shipped.

DELIVER: the video, the final script, and the storyboard, so I can re-cut it later.
```

### Launch

Copy this into Claude Code (or your agent), name your recording, and fill in the offer block. The offer block is not optional: the orchestra checks the video against it.

```
Use the launch orchestra from the video-editing-skills hub on this recording: [FILE NAME, PATH, OR TELLA LINK]

THE OFFER
- What it is: [PRODUCT OR COURSE NAME AND ONE LINE ON WHAT IT DOES]
- Who it is for: [AUDIENCE]
- The one action I want: [FOR EXAMPLE: buy the course / book a call / join the list]
- Price and deadline, only if I want them stated: [PRICE, DEADLINE, OR "do not state"]
- Proof I can show: [FOR EXAMPLE: results, numbers, a demo, reviews I have permission to use]

CONTEXT
This is a launch video for the offer above. Every part of the video points at the one action.

WORKFLOW
1. Read the hub manifest and install only the skills this style needs. List what you installed.
2. Plan the shape against my recording: hook in the first 5 seconds, the problem in my audience's words, the product DOING the thing (shown, not described), one piece of proof from the offer block, then the one action. Show me the plan. DO NOT cut anything until I approve it.
3. Cut and lay out the video: product moments redrawn or animated so they read at phone size, music under the voice and never over it.
4. Build the end card: the offer, the one action, and where to go, held long enough to act on.
5. Run the checks, fix what fails, then deliver.

CHECKS BEFORE YOU DELIVER
- The action in the video is exactly the one action in the offer block.
- Every claim in the video comes from the offer block or from proof I supplied. No claim, price, deadline, or testimonial has been invented or filled in.
- The product is shown working. A launch video that only talks about the product goes back to the plan stage.

DELIVER: the video, the exact text of the end card, and one suggested post caption in my voice.
```

Beyond the six orchestras, the hub carries a **catalogue of 30+ styles** in `styles/STYLES.md`: GTA loading screen and GTA cinematic, old school camcorder, 90s VHS, Y2K digicam, claymation, karaoke pop, glitch, infinite zoom, beat sync, wrong/right split (the teacher favourite), chalkboard classroom, and more. Name any of them and the conductor installs what that style needs.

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
