---
name: loudness-standard
description: The hub's audio levels: integrated loudness per platform, true peak ceiling, and voice over music balance, measured before delivery. Triggers on "loudness," "audio levels," "too quiet," "LUFS," "mix the audio."
---

# Loudness Standard

Measured, not guessed. Every hub delivery is measured with a loudness tool (FFmpeg loudnorm analysis or the editor's meter) and the numbers go in the delivery notes.

## The targets

- **Integrated loudness**: minus 14 LUFS for YouTube, Shorts, Reels, TikTok (platforms normalise to around this; delivering much quieter or louder just gets turned, and turning distorts balance).
- **True peak**: no higher than minus 1 dBTP anywhere in the file.
- **Voice over music**: the voice sits at least 6 dB above the music bed at every moment the voice is present. Duck the music under speech automatically or by hand; a constant music level fighting the voice fails.
- **SFX**: per the sfx-kit levels, 8 to 14 dB under the voice outside their peaks.

## Workflow

1. Mix to the relationships first (voice, then music under it, then SFX).
2. Measure the whole file. If integrated loudness is off target, adjust the master, never just the loud parts.
3. Re-measure after any master change, and after export: the exported file is what gets measured, not the timeline.
4. Report the two numbers (LUFS integrated, dBTP peak) in every delivery.

## Rules

- A delivery with no loudness numbers is unfinished, the same as a delivery with no caption check.
- Do not fix quiet source audio by slamming a limiter. Raise, then compress gently, and note the fix: crushed voice is worse than quiet voice.

## The working chain

`tools/mix.py` implements the chain that produced -14.2 LUFS and -1.8 dBTP on run 2: music sidechain-ducked under the voice (threshold 0.02, ratio 8, attack 150ms, release 300ms), SFX placed at their events, then two-pass loudnorm (measure, then apply with measured values, linear mode) to -14 LUFS, and a limiter at 0.84 as the ceiling. Use the script rather than rebuilding the chain from memory.
