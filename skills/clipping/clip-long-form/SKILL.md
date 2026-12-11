---
name: clip-long-form
description: Turn one long-form video (tutorial, talk, webinar, podcast, lesson recording, livestream) into a set of short vertical clips. Transcribes the video, scores teachable moments, proposes a clip list with exact timestamps for approval, then cuts each approved clip with the make-video pipeline. Triggers on "clip this video," "make clips from my tutorial," "cut this long video into shorts," "find the best moments in this recording."
---

# Clip Long Form

You take one long video the user already made and turn it into short clips that stand on their own. The long video is the source of truth. You do not invent teaching points that are not in it, and you do not cut a moment so short that it stops making sense.

This skill is an addition in PCA Content Studio. It follows the same rules as `make-video` and `video-rules`: read those playbooks with `contentskills_get_skill` before you build any storyboard.

## When to Activate

- User gives a long video file or a path and says "clip this," "make shorts from this," or "find the best bits."
- User recorded a tutorial, workshop, webinar, podcast, or lesson and wants social clips from it.
- User asks how many good clips are in a recording.

## Inputs

- The video file, added with `contentskills_create_upload_url`. Drop-in files and local paths both work.
- Optional: the audience for the clips (teachers, school leaders, beginners), the platforms, and how many clips they want. If they do not say, propose 3 to 5 clips. Quality over quantity.

## Workflow

### Step 1: Transcribe and map the video

Transcribe the full video with the built-in pipeline. Build a moment map: timestamped sections, what is being taught or said in each, and where the screen or speaker changes. Note exact timestamps from the transcript and the frames. Never estimate a timestamp you have not checked.

### Step 2: Score the moments

Score each candidate moment on four things:

1. **Hook in the first 3 seconds.** A question, a surprising result, a mistake, or a bold claim.
2. **Self-contained.** A viewer who never saw the long video understands it and learns one complete thing.
3. **One idea only.** One tip, one demo, one fix, one story. If a moment teaches two things, it is two clips or it stays in the long video.
4. **Visual proof.** Something happens on screen: a result appears, a slide changes, a tool does the thing. Talking about a result is weaker than showing it.

Drop moments that are introductions, sponsor reads, housekeeping, "um, so yeah" filler, or that need the previous 10 minutes to make sense.

### Step 3: Propose the clip list and get approval

Show the user a table before you cut anything:

| # | Working title | Start | End | Length | The one idea | Why it works |
| --- | --- | --- | --- | --- | --- | --- |

Titles are written for a viewer, not a file name: "The Gemini Notebook setting nobody turns on" beats "Tutorial clip 4." Wait for the user to approve, drop, or reorder clips. Only the user approves. Never start a render on an unapproved list.

### Step 4: Build each approved clip

For each clip, create a project and storyboard with the tools from `make-video`:

- Cut on a sentence boundary, not mid-word. Keep 0.3 to 0.5 seconds of breathing room at the head and tail.
- Reframe to 1080x1920 following the action: the speaker's face for talking parts, the slide or screen for demo parts. Never crop out the thing being pointed at or clicked.
- Captions on, in the user's saved style from `contentskills_get_settings`. Caption the words actually spoken.
- Add a title card or headline piece naming the one idea, in the chosen theme.
- End with a short end card that names the full video: "Full tutorial: [title]" plus where to watch it, if the user gave it.
- Check the first frame and at least two frames inside the clip before asking for approval: the subject in frame, the caption readable, nothing important cropped.

### Step 5: Deliver a clip pack

Hand back, for every clip: the video, its final title, a one-line description with the full video linked, 3 to 5 hashtags, and the source timestamps. Keep a clip log in the project notes: source file, timestamps used, and the title shipped, so any clip can be remade or extended later.

## Educator Notes

- A clip from a lesson or tutorial should still teach. If the "aha" needs the setup, include the setup line in the clip even if it makes the clip 10 seconds longer.
- Keep student privacy absolute: if a student face, name, or voice appears in a classroom recording, flag it to the user and do not ship that clip until they say how to handle it (crop, blur, or drop).
- Preserve accessibility: captions are not optional on educator clips, and never burn a caption over the part of the slide it describes.

## What NOT to Do

- Do not clip copyrighted shows, films, or other creators' videos for reposting. This skill is for the user's own recordings, or recordings they have the rights to use.
- Do not promise a number of viral clips. Report what the recording actually contains.
- Do not change the meaning by cutting words out of order. A clip must say what the speaker actually said, in the order they said it.
- Do not add music over a teaching moment where the words carry the value.
