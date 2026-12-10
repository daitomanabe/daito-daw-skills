
# Ableton Extension Audio Render Analysis

Use this for offline audio analysis inside an extension.

## Workflow

1. Resolve selected lanes to `AudioTrack` objects.
2. Render the beat range:
   `const wavPath = await context.resources.renderPreFxAudio(track, startBeat, endBeat)`.
3. Decode the WAV with a project-approved Node package.
4. Analyze arrays offline.
5. Convert seconds to beats with `seconds * context.application.song.tempo / 60`.
6. Apply Live edits separately, preferably in one transaction.

## Good Uses

- Strip silence.
- Detect leading audio.
- Find onsets or transients.
- Summarize rendered track energy.
- Prepare data for clip placement.

## Constraints

- This is not real-time DSP.
- Rendered audio is pre-FX.
- Use progress dialogs and cancellation checks for multi-track analysis.
