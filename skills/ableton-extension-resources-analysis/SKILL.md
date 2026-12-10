---
name: ableton-extension-resources-analysis
description: Use Ableton Extensions SDK resources and Node.js audio analysis. Use when Codex needs to import files into a
  Live project, render pre-FX arrangement audio, use storage/temp directories, analyze decoded audio, strip silence, detect
  loop heads, or prepare audio metadata before creating clips.
---

# Ableton Extension Resources Analysis

Use this for filesystem, import, render, and offline analysis workflows. Pair with `ableton-extension-clips` when analysis results are used to create clips.


## File Import

1. For any external file that Live should manage, call:
   `const imported = await context.resources.importIntoProject(filePath)`.
2. Use `imported` in subsequent SDK calls.
3. Keep the original source path only for catalog metadata or re-analysis.

## Render Pre-FX Audio

Use `context.resources.renderPreFxAudio(audioTrack, startBeat, endBeat)` to render an arrangement beat range to a WAV file. The Live 12 Beta notes record source-level output from 12.4.5b11 and a macOS temp-directory access fix in 12.4.15b1. Check the host build and actual WAV levels before setting thresholds. [Live 12 beta notes](https://www.ableton.com/en/release-notes/live-12-beta/)

Common uses:

- strip silence from selected audio tracks
- analyze transients/onsets before editing clips
- build summaries or waveform-derived metadata
- compare rendered stems before applying arrangement edits

## Analysis Pattern

1. Render or read audio.
2. Decode using Node/npm packages such as `audio-decode` or a project-approved decoder.
3. Analyze offline. Do not design this as real-time DSP.
4. For a constant tempo and a render starting at `startBeat`, convert elapsed file time with `startBeat + seconds * tempo / 60`. For a changing tempo, use a verified time-to-beat map or analyze constant-tempo segments with explicit anchors.
5. Apply results through SDK mutations inside a transaction when useful.

## Loop-Head Detection

The API 1.0.0 examples use custom analysis for loop heads. Choose a method that fits the audio.

- silence trim for leading empty audio
- onset/transient detection for rhythmic material
- correlation/periodicity for loops
- grid/BPM-aware snapping when tempo is known
- perceptual/default-zero fallback for ambient or beatless material

Feed the computed beat positions into `loopSettings` during audio clip creation.

## Reference

Read `references/resources-analysis.md` for strip-silence and loop-head implementation notes.

## Audio Render Analysis details

For this mode, read [the focused guide](references/merged-ableton-extension-audio-render-analysis/guide.md).

## Loop Head details

For this mode, read [the focused guide](references/merged-ableton-extension-loop-head/guide.md).
