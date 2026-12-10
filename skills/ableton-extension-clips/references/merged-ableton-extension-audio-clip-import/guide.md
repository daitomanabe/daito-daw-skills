
# Ableton Extension Audio Clip Import

Use this for moving external audio into Live and creating audio clips.

## Workflow

1. Validate the source path exists.
2. Import it into the Live project:
   `const imported = await context.resources.importIntoProject(sourcePath)`.
3. Use `imported` for clip creation.
4. Choose target:
   - Session slot: `clipSlot.createAudioClip({ filePath: imported, isWarped, loopSettings })`
   - Arrangement track: `audioTrack.createAudioClip({ filePath: imported, startTime, duration, isWarped, loopSettings })`
   - Take lane: `takeLane.createAudioClip({ filePath: imported, startTime, duration, isWarped, loopSettings })`
5. Set post-creation properties such as `name`, `color`, `muted`, `warping`, or `warpMode`.

## Safety

- Use the imported path, not the original, when creating clips.
- Provide `isWarped` whenever `loopSettings` is provided.
- For unwarped clips, keep `loopSettings.looping` false.
- For arrangement placement, use beats for `startTime` and `duration`.
