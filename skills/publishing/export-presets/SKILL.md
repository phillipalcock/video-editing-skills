---
name: export-presets
description: Exact export settings per platform: resolution, frame rate, bitrate, audio, and caption format. Triggers on "export," "render settings," "upload settings," "what format."
---

# Export Presets

One table, no improvisation. Export from the master timeline at these settings, per destination.

| Destination | Size | FPS | Video bitrate | Audio | Captions |
| --- | --- | --- | --- | --- | --- |
| YouTube Shorts | 1080x1920 | Match source, up to 60 | 16 to 24 Mbps, H.264 | AAC 320kbps, minus 14 LUFS | Burned in (hub style) plus the .srt uploaded alongside |
| Instagram Reels | 1080x1920 | Match source, up to 60 | 14 to 20 Mbps, H.264 | AAC 256kbps, minus 14 LUFS | Burned in |
| TikTok | 1080x1920 | Match source, up to 60 | 14 to 20 Mbps, H.264 | AAC 256kbps, minus 14 LUFS | Burned in |
| YouTube (long) | 1920x1080 or source 4K | Match source | 24 to 40 Mbps (1080p), H.264 | AAC 320kbps, minus 14 LUFS | .srt sidecar uploaded, not burned |
| Archive master | Source size | Source fps | Highest practical (ProRes or H.264 50 Mbps plus) | WAV or AAC 320kbps | .srt and the word transcript stored with it |

## Rules

- Never export a vertical from a vertical export. Every platform file renders from the master timeline, so a fix is made once.
- Frame rate matches the source. Converting 30 to 60 invents frames and smears motion; the hub does not do it.
- File names carry the preset: `title__shorts.mp4`, `title__reels.mp4`. A file named `final_v2_REAL.mp4` is a process failure.
- The loudness numbers are measured on the exported file (see loudness-standard) before anything is called delivered.
