# Ableton Extensions SDK Capability Map

API examples were inspected against SDK package 1.0.0-beta.0, API 1.0.0. Read the [compatibility notes](compatibility.md) for newer host behavior and check the current declarations before using these examples.

## Packages and layout

- The creator archive scaffolds projects from templates.
- The CLI archive provides `extensions-cli run` and `extensions-cli package`.
- The SDK archive contains the runtime library and TypeScript declarations.
- `docs/`: local rendered guide.
- `api/`: TypeDoc HTML.
- `examples/`: working examples for arrangement selections, clips, context menu, modal dialog, progress dialog, strip silence, warp mode.

## Core API

- Initialize: `initialize(activation, "1.0.0")`.
- Context: `application`, `commands`, `environment`, `resources`, `ui`, `getObjectFromHandle`, `withinTransaction`.
- Object model: `Application`, `Song`, `Track`, `AudioTrack`, `MidiTrack`, `ClipSlot`, `TakeLane`, `Clip`, `AudioClip`, `MidiClip`, `Scene`, `CuePoint`, `Device`, `DeviceParameter`, `RackDevice`, `DrumRack`, `DrumChain`, `Simpler`, `Sample`.
- UI: `registerContextMenuAction`, `showModalDialog`, `withinProgressDialog`.
- Files: `Resources.importIntoProject`, `Resources.renderPreFxAudio`.

## Examples as patterns

- `examples/context-menu`: minimal command plus context menu registration.
- `examples/arrangementselection`: resolve selected lanes and create MIDI clips at selection bounds.
- `examples/audio-clips`: import files, create session and arrangement audio clips, set initial warp/loop options.
- `examples/warpMode`: read and write `AudioClip.warpMode`.
- `examples/modal-dialog`: inline HTML with `showModalDialog`.
- `examples/progress-dialog`: cancellation-aware progress UI.
- `examples/strip-silence`: render pre-FX audio, analyze with npm audio packages, clear arrangement ranges inside a transaction.

## Skill routing

- Verify unknown API first: `ableton-extension-sdk`.
- Create/adapt project shape: `ableton-extension-scaffold`.
- Run, debug and package with `ableton-extension-run-package`. See the SDK entrypoint for task-specific routing.

## Host and tooling

- Inspect the current CLI package’s `engines.node` before building. Compare that constraint with shell Node and check the embedded host Node version separately.
- An example macOS Live app path is `/Applications/Ableton Live 12 Beta.app`.
- An example host module path is `/Applications/Ableton Live 12 Beta.app/Contents/Helpers/ExtensionHost/ExtensionHostNodeModule.node`.
- Get the packages from the official SDK download. Check the current documentation for how to install them.
