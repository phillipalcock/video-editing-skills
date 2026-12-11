---
name: beat-map
description: Detect the beats, accents, and drops in a music track and produce a beat map an edit can be cut against, so beat sync needs no manual tapping. Triggers on "beat map," "find the beats," "map the music."
---

# Beat Map

Input: one music track. Output: a beat map file and a plain summary an editor or agent can cut against.

## Workflow

1. Analyse the track (librosa, aubio, or the editing tool's beat detection). Extract: tempo (BPM), every beat timestamp, the downbeats, and the energy curve.
2. Mark the structure: intro, builds, drops, breakdowns, outro, from the energy curve and the downbeat groups. A drop is an energy jump after a build, not just a loud moment.
3. Mark accents: the hits a viewer would nod to, which are not always the downbeats.
4. Write the map as data (JSON or CSV: timestamp, type: beat / downbeat / accent / drop / section) and as a one page summary: BPM, section list with timestamps, the three best drop moments.
5. Sanity check: tap along to 20 seconds of the track against the map. If your taps drift from the marks, the detection is wrong (usually half or double tempo); fix the tempo octave and re-mark.

## Rules

- The map is a deliverable on its own. The user sees it before any cutting starts (the Beat Sync style depends on it).
- Report the detection confidence honestly. Live recordings and rubato tracks beat-map badly; say so and offer manual marking of just the drops.
- Rights: mapping a track does not license it. The Beat Sync style carries the rights check.
