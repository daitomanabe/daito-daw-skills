---
name: ableton-extension-clips
description: Create and edit Ableton audio and MIDI clips through the Extensions SDK. Use when Codex needs to import files
  into clips, create session or arrangement clips, set warp mode/loop settings, edit MIDI notes, inspect warp markers, or
  manage clip slots.
---

# Ableton Extension Clips

Use this for clip-level behavior. Pair with `ableton-extension-resources-analysis` when files must be imported or analyzed first.


## Audio Clip Workflow

1. Import external files with `context.resources.importIntoProject(filePath)`.
2. Use the returned imported path, not the original path.
3. Choose placement:
   - Session View: `clipSlot.createAudioClip({ filePath, isWarped, loopSettings })`
   - Arrangement: `audioTrack.createAudioClip({ filePath, startTime, duration, isWarped, loopSettings })`
   - Take lane: `takeLane.createAudioClip(...)`
4. Set clip properties available after creation: `name`, `color`, `muted`, `looping`, `warping`, `warpMode`.
5. Treat `startMarker`, `endMarker`, `loopStart`, and `loopEnd` as initial creation settings in the inspected beta; the public class exposes them as getters.

## MIDI Clip Workflow

1. Choose placement:
   - Session slot: `clipSlot.createMidiClip(length)`
   - Arrangement track: `midiTrack.createMidiClip(startTime, duration)`
   - Take lane: `takeLane.createMidiClip(startTime, duration)`
2. On an existing clip, resolve the handle and confirm it is a `MidiClip`. Live 13 Beta from 13.0b26 classifies Step Sequencer clips separately. Restrict ordinary note edits to `MidiClip` and report skipped selections. [Live 13 beta notes](https://www.ableton.com/en/release-notes/live-13-beta/)
3. Assign `clip.notes` with the complete `NoteDescription[]` to keep.
4. Use MIDI note numbers for `pitch` and beats for `startTime` and `duration`.
5. For a partial edit, keep existing notes and preserve their relevant optional fields, including velocity, probability, and release velocity.

## Loop and Warp Rules

- `loopSettings` requires `isWarped` to be provided.
- If `isWarped` is `false`, `loopSettings.looping` must be `false`.
- `startMarker <= endMarker`.
- Loop length must be at least 0.25 beats.
- If `looping` is `false`, `loopStart` must equal `startMarker` and `loopEnd` must equal `endMarker`.
- `WarpMode` values include `Beats`, `Tones`, `Texture`, `Repitch`, `Complex`, and `ComplexPro`.

## Reference

Read `references/clip-api.md` for typed examples and safe defaults.

## Audio Clip Import details

For this mode, read [the focused guide](references/merged-ableton-extension-audio-clip-import/guide.md).

## Midi Notes details

For this mode, read [the focused guide](references/merged-ableton-extension-midi-notes/guide.md).

## Warp Loop details

For this mode, read [the focused guide](references/merged-ableton-extension-warp-loop/guide.md).
