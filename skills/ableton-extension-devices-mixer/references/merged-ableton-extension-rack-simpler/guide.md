
# Ableton Extension Rack Simpler

Use this for rack and sample-container objects.

## Rack Workflow

1. Resolve or find a `RackDevice` or `DrumRack`.
2. Inspect `rack.chains`.
3. Insert new chains with `rack.insertChain(index)` when needed.
4. Use chain-level `insertDevice`, `deleteDevice`, `duplicateDevice`, and `mixer`.

## Drum Rack

- `DrumRack.chains` returns `DrumChain[]`.
- `DrumChain.receivingNote` is get/set.
- Use MIDI note numbers for pad routing.

## Simpler and Sample

- `Simpler.sample` returns `Sample | null`.
- `Sample.filePath` is readable.
- `Simpler.replaceSample(filePath)` replaces the loaded sample.
- If the sample should be managed by the Live project, call `context.resources.importIntoProject(filePath)` first and use the returned path.

## Limits

Device insertion is limited to built-in Live devices in the inspected beta.
