
# Ableton Extension Warp Loop

Use this for audio clip warp and loop behavior.

## Available Operations

- Read and set `audioClip.warping`.
- Read and set `audioClip.warpMode`.
- Read `audioClip.warpMarkers`.
- Read clip markers and loop boundaries.
- Provide initial `loopSettings` when creating an audio clip.

## ClipLoopSettings Rules

- `loopSettings` requires `isWarped`.
- `startMarker <= endMarker`.
- Loop length must be at least `0.25` beats.
- If `looping` is false, `loopStart === startMarker` and `loopEnd === endMarker`.
- If `isWarped` is false, positions must be non-negative and `looping` must be false.

## Limits

The inspected beta exposes warp markers as readable metadata but does not expose a public warp-marker setter. Treat loop marker values as creation-time settings unless a newer SDK proves otherwise.

## Warp Modes

Use `WarpMode.Beats`, `Tones`, `Texture`, `Repitch`, `Complex`, or `ComplexPro`. Pick modes by material role instead of using one global default.

Live 13.0b30 Beta adjusts Beats Warp Mode playback and loop jumps to follow the waveform position. When moving a workflow from an older host, check a loop whose start lies between transient markers and record the build used for playback verification. [Live 13 beta notes](https://www.ableton.com/en/release-notes/live-13-beta/)
