
# Ableton Extension API Audit

Use this before making version-sensitive claims or implementing against uncertain SDK methods.

## Workflow

1. Record the exact Live beta build and locate its extracted official SDK. Start with the [compatibility notes](../compatibility.md) for documented host changes.
2. Read the package version and build requirements from each archive, for example `tar -xOzf "$SDK_ARCHIVE" package/package.json`.
3. Prefer the SDK type definition over rendered HTML noise:
   Use `tar -tzf "$SDK_ARCHIVE"` to find the declaration file, then `tar -xOzf "$SDK_ARCHIVE" package/dist/index.d.mts` if that path exists.
4. Search the type definition for the exact class, method, type, or enum.
5. Cross-check the creator template, public types and build notes. Use the host release notes for behavior that the declarations cannot express.
6. Report absent APIs explicitly. Do not invent hidden setters or Live Object Model methods.

## Useful Checks

- API versions: search `EXTENSIONS_API_VERSIONS`.
- Init flow: search `initialize`, `ActivationContext`, `ExtensionContext`.
- UI: search `ContextMenuScope`, `showModalDialog`, `withinProgressDialog`.
- Clips: search `createAudioClip`, `createMidiClip`, `ClipLoopSettings`, `WarpMode`.
- Devices: search `insertDevice`, `DeviceParameter`, `Simpler`, `DrumRack`.
- Files: search `importIntoProject`, `renderPreFxAudio`, `Environment`.

## Output Standard

State what was verified from the local SDK, what remains inferred, and which local file or tarball was inspected.
