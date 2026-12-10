# Ableton Extensions SDK Capability Map

Historical API baseline: Extensions SDK package 1.0.0-beta.0, API 1.0.0. Check the package and Live versions before using these notes with a later release.

## Packages and layout

- `ableton-create-extension-1.0.0-beta.0.tgz`: scaffolds projects from templates.
- `ableton-extensions-cli-1.0.0-beta.0.tgz`: `extensions-cli run` and `extensions-cli package`.
- `ableton-extensions-sdk-1.0.0-beta.0.tgz`: runtime SDK and TypeScript API.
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

- The baseline CLI requires Node.js `>=24.14.1`. Inspect the current CLI package’s engine constraint before building.
- An example macOS Live app path is `/Applications/Ableton Live 12 Beta.app`.
- An example host module path is `/Applications/Ableton Live 12 Beta.app/Contents/Helpers/ExtensionHost/ExtensionHostNodeModule.node`.
- Get the packages from the official SDK download. Check the current documentation for how to install them.
