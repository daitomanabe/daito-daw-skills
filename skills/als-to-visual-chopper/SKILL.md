---
name: als-to-visual-chopper
description: Map slices of a single source audio file in an Ableton Live Arrangement to cuts in a source movie. Use to extract clip timing or render a matching chopped preview.
---

# ALS to Visual Chopper

Relate each clip's Arrangement time to its original sample time. Use CurrentStart and CurrentEnd for beats in the arrangement and resolve SampleRef relative to the Set. Source-time units depend on Warp. For warped or tempo-automated Sets, derive an explicit mapping from Warp Markers and the tempo map, or bounce a reference in Live before prescribing cuts.

For a single-track, constant-tempo edit with unwarped, non-looping slices of one 16-bit PCM WAV, the bundled preview maps sample-time positions to proportionate positions in one source movie. Repeated slices reuse the same area of the movie. Gaps are silence and black.

Run from the skill folder with Python, numpy, OpenCV, FFmpeg and ffprobe available:

```bash
python3 scripts/render_als_spatial_preview.py --als edit.als --video source.mov --output preview.mp4
```

The preview writes an H.264/AAC file, arrangement WAV and clip event JSON. The first Audio Track is used. The default is 25 fps; choose a frame rate that suits the intended grid. The WAV reconstructs slices and gaps without Live devices, stretch, fades or mix automation.

Choose a single source with enough visual continuity for repetition, short hard cuts and a longer release. Inspect first and last cut, one repeated slice, and the resolution, duration and frame count using ffprobe. Check this timing preview against the reference before using it for a longer edit.
