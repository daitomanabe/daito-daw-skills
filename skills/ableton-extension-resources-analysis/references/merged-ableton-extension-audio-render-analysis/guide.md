
# Ableton Extension Audio Render Analysis

Use this for offline audio analysis inside an extension.

## Workflow

1. Resolve selected lanes to `AudioTrack` objects.
2. Render the beat range:
   `const wavPath = await context.resources.renderPreFxAudio(track, startBeat, endBeat)`.
3. Decode the WAV with a project-approved Node package.
4. Analyze arrays offline.
5. At constant tempo, map file-relative seconds with `startBeat + elapsedSeconds * tempo / 60`. Use a verified time-to-beat map for a render with tempo changes.
6. Apply Live edits separately, preferably in one transaction.

## Good Uses

- Strip silence.
- Detect leading audio.
- Find onsets or transients.
- Summarize rendered track energy.
- Prepare data for clip placement.

## Constraints

- This is not real-time DSP.
- Pre-FX render output preserves its original level in Live 12 Beta from 12.4.5b11. Calibrate analysis thresholds against decoded audio. [Live 12 beta notes](https://www.ableton.com/en/release-notes/live-12-beta/)
- Use progress dialogs and cancellation checks for multi-track analysis.
