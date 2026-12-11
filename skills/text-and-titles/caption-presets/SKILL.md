---
name: caption-presets
description: Named caption treatments locked to word-level timestamps: karaoke word-fill, kinetic bounce, kinetic zoom, pastel word, typewriter HUD, spotlight word. Triggers on a preset name, or "caption style," "animated captions," "karaoke captions."
---

# Caption Presets

All presets share one foundation: a transcript with word-level timestamps. No preset is timed by eye. If the tool cannot produce word timestamps, transcribe locally with Whisper first.

## The presets

- **Karaoke Pop**: words fill with colour as they are spoken, one phrase per line, the current word biggest. For music, hype, and fast talking.
- **Kinetic Bounce**: each word lands with a small bounce, key words land harder. For influencer and comedy cuts.
- **Kinetic Zoom**: the line grows toward the viewer on the emphatic word. For claims and reveals. One zoom per line, maximum.
- **Pastel Word**: soft colour blocks behind each phrase, calm palette, nothing moves fast. For teaching and sensitive topics.
- **Typewriter HUD**: monospace type, words appearing as if typed or logged live, cursor blinking at line ends. For agent demos, coding, and documentary.
- **Spotlight Word**: plain captions, but the load-bearing word is lit in the brand colour and slightly larger. The hub benchmark treatment.

## Settings that apply to every preset

- 1 to 3 words per caption chunk for fast styles, up to a full short phrase for calm styles.
- Captions sit inside the platform safe zone: never under the TikTok, Reels, or Shorts UI.
- Contrast is checked on the actual frame behind the caption, not on a black test card.
- The caption text is the spoken words. Never cleaned up, never summarised. Fix a mis-transcribed word only against the audio.

## Workflow

1. Transcribe with word timestamps. Correct the transcript against the audio for names and technical terms.
2. Apply the named preset. If none is named, default to Spotlight Word.
3. Check three chunks: the fastest speech, the quietest speech, and the chunk over the busiest background. Fix chunking and contrast there first; the rest follows.
## Readability spec (applies to every preset, no exceptions)

- **Max 42 characters per line**, two lines maximum per chunk, and chunks break on phrase boundaries, never mid-phrase.
- **Max 20 characters per second** on screen. Fast speech gets more chunks, never faster captions.
- **Minimum 0.8 seconds** per chunk. A chunk that cannot be read in its time is re-chunked.
- Reading speed is a delivery requirement, checked by caption-qa before anything ships.

## Pace modes (which limits win)

Two modes exist, and the plan chooses one before any caption is timed:

- **Hub-strict** (the default for teaching and explainers): the limits above, no exceptions.
- **Exemplar pace** (when cloning a viral style whose captions run faster, typically around 0.5s per chunk): the sample's measured pace wins. Chunks may go to 0.45s and up to about 26 characters per second. Every chunk that breaks the hub-strict limits is counted, and the count plus the mode are written in `delivery.md`. Silent deviation is the failure, not the deviation itself.

## Two-line chunks

- A two-line chunk uses about 85 percent of the single-line type size, so the block does not grow over the picture.
- Place the block clear of known graphic bands in the footage (footers, banners, hats, name tags). Where the layout has a fixed band, the plan names the caption position for that layout instead of discovering the clash at QA.

## First chunk and proof layouts

- **Chunk 1 starts at 0.0s.** Frame one carries the claim. A first caption starting at 0.12s leaves frame 0 with picture and no claim, which fails frame-grid QA.
- **Proof layouts reserve a caption gap.** When two crops stack (for example a laptop shot over a term list), the layout includes a plain band between them that holds the caption, so the caption never sits on the first line of the thing being shown. Caption position per layout is written in the plan.
