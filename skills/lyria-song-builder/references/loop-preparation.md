# Loop preparation and placement

## Analyze

For a known whole number of bars, compare onset periodicity with BPM = 60 × quarter-note beats / loop seconds. Inspect downbeats and decide between half- and double-time by counting beats against the target song. Use per-bar chroma to identify likely chord tones and pitch estimation on stable notes to measure tuning. Mark a weak tempo or key estimate as uncertain. For drums and noise, mark harmony as not applicable.

## Edit

- Trim the source to complete bars starting at a musical downbeat. Stretch using Rubber Band or an equivalent pitch-preserving tool. The tempo ratio is target BPM divided by measured BPM. Check the result's precise sample length against the expected bar count.
- Transpose to the target key, then check the actual chord on every placement. Correct tuning and replace or omit bars that introduce unwanted tones. Recheck the pitch after time stretching and processing. Use a tolerance of ±12 cents for pitched material.
- Use an appropriate high-pass filter if a layer competes with the bass. Match levels in context and use a short seam fade where the samples do not meet cleanly. Check a seam twice in sequence and look for a click, level step or edit that removes the next downbeat.

## Place and deliver

Store the source name, processed file, bar range, measured and target tempo, key, allowed and observed notes, tuning correction and seam result next to the prepared loop. Build stems and a stereo preview from the same section plan. Keep pads and percussion independent of the sub and kick until checking their overlap. Use a swing or pickup deliberately, and keep the bar starts consistent in the score and the Live Set.

For a local demonstration, the als-generator example creates its own audio and score with no external service. Its synthesized material can be reused to try placing sections, changing the mix and generating a separate Set. When using an actual generated loop, diagnose and correct it before placement; reserve regeneration for cases the edits cannot solve.
