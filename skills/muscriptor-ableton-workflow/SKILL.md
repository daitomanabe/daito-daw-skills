---
name: muscriptor-ableton-workflow
description: Transcribe music with MuScriptor on Apple Silicon MPS or CUDA, compare Medium and Large note streams and align MIDI with source audio in an Ableton Live Set.
---

# MuScriptor and Ableton Live

Choose model, compute device and deliverable separately. Prefer Medium for a single baseline. Use Large only when selected, or run both to compare. Confirm the license and access for each gated weight you use. This workflow uses a GPU.

1. Run one transcription per selected model. Keep the original MIDI, timed notes and summary together. If the user provides a BPM, use it; if the detected grid is unstable, preserve that uncertainty.
2. For a comparison, match pitches and onsets, then inspect instrument relabeling and notes unique to either interpretation. Neither model is ground truth.
3. For an editable Set aligned with the original audio at a fixed BPM, use absolute seconds in notes.json to lay out the MIDI. For a variable tempo map, use the original MIDI export and check its pickup and timing in Live.
4. See [the runnable workflow](references/workflow.md) for the scripts, GPU options and arrangement verification.
