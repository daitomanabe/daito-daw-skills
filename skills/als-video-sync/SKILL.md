---
name: als-video-sync
description: Build video cuts and audio-reactive controls synchronized to Ableton Live arrangement timing, SuperCollider hit logs and rendered stems.
---

# Sync a video edit to a Live Set

Use the Live Set for placement, tempo and section structure. Use an available score or SuperCollider event log for exact per-hit timing. Verify both against the audio render before cutting.

1. Read arrangement clips and locators. Resolve the tempo map, not just the initial BPM, when it is automated. Exclude disabled clips and muted tracks from event-driven controls.
2. Read hit time, amplitude, stem and muted state from the score. Onset detection is a fallback and can systematically miss soft or masked hits. Document which events came from score data and which were estimated.
3. Verify that the render corresponds to the Set. Compare several known boundaries and estimate any constant offset before converting events to frames. See [timing and edit decisions](references/timing.md).
4. Build the edit decision list and stem pulses on the output frame grid. Check the cut at one section boundary and the response to one quiet hit or muted section before the full render.
