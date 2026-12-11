# Video Editing Skills

**Turn one long video into shorts people actually watch, by telling Claude a style name.**

This is a free library of video editing skills and ready-made styles for AI agents like Claude Code. You do not need to know how to edit. You do not need to learn any software in this library. You talk, Claude edits.

Made by Phillip Alcock (PCA Media), a teacher who makes videos about AI.

## Start here: your first clip in about 5 minutes

You need three things: a computer, Claude Code (the Claude app for your computer works the same way for this), and one video you recorded. A tutorial, a talk, you explaining the news, anything long.

**Step 1. Open Claude** in an empty folder on your computer. Any folder. Make a new one called `my-videos` if you are not sure.

**Step 2. Paste this exact message into Claude:**

```
Set up the Video Editing Skills hub for me. Clone https://github.com/phillipalcock/video-editing-skills into this folder, then read its README.md and manifest.json so you know every style and skill in it. When you are ready, ask me which video I want to edit and which style I want to use. Do not edit anything yet.
```

Claude will download the library and get ready. This is the only setup you ever do. When you come back tomorrow, the library is still there.

**Step 3. Give Claude your video, and pick a style.** Drag your video file into the chat (or tell Claude where it is), then paste one of the quick start prompts below. The most popular one is Viral Shorts, so start there if you are unsure.

**Step 4. Approve the plan.** Claude will always show you a plan first: the clips it found, the style it will apply, the skills it installed. Read it, say yes or ask for changes. Nothing is rendered before you approve. That is a rule of this library, not a favour.

**Step 5. Get your clips.** Claude delivers the finished clips with titles and descriptions, ready to post.

That is the whole system: open Claude, paste one setup message, give it a video, pick a style, approve, post.

## The two habits that make the clips good

**Always ask Claude to analyse your video first.** Never say "make me shorts" with nothing else. Say "analyse this video first: transcribe it, tell me the strongest moments and why, then propose clips." The prompts below all build this in. An agent that has studied your video makes clips about your best moments. An agent that has not guesses, and guessing looks generic.

**Give it an exemplar when you can.** An exemplar is a clip you love, the kind of thing you want yours to feel like. Drop it in and say: "Use this clip as my exemplar. Match its pace, its captions, and how it shows proof on screen. Do not copy its words or its content." One exemplar teaches Claude more about your taste than ten paragraphs of description. This library was built with an exemplar: a short where a creator shows an AI building a 3D animation, with the result on screen in the first 2 seconds, the code and the render shown as proof, and real numbers throughout. That is the quality bar written into the Viral Shorts style.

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
