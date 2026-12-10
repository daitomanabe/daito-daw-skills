# Resources and Analysis Notes

## Environment paths

`context.environment.storageDirectory` is for persistent per-extension state such as config, credentials, or caches.

`context.environment.tempDirectory` is for intermediate files such as rendered WAVs or analysis output.

`context.environment.language` reports Live's UI language, for example `EN`, `DE`, or `JA`.

## Strip-silence outline

1. Receive `AudioTrack.ArrangementSelection`.
2. Resolve `selected_lanes` to `AudioTrack` objects.
3. For each track, call `renderPreFxAudio(track, selectionStart, selectionEnd)`.
4. Decode the WAV.
5. Compute silent ranges using RMS windows.
6. Convert each range from seconds to beats.
7. Call `track.clearClipsInRange(startBeat, endBeat)` for each range inside one transaction.

## Loop-head outline

1. Decode the source file before or after `importIntoProject`.
2. Estimate the first meaningful onset or the first non-silent frame.
3. Convert the detected time to beats.
4. Snap to a musically reasonable beat when BPM/grid is known.
5. Create the clip with `isWarped: true` and initial `loopSettings`.

Example loop settings from an eight-beat loop:

```ts
{
  looping: true,
  startMarker: detectedHeadBeat,
  endMarker: detectedHeadBeat + 8,
  loopStart: detectedHeadBeat,
  loopEnd: detectedHeadBeat + 8,
}
```
