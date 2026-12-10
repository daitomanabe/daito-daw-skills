---
name: ableton-extension-devices-mixer
description: Edit Ableton devices, racks, Simplers, Drum Racks, device parameters, and mixer controls through the Extensions
  SDK. Use when Codex needs to insert native Live devices, duplicate/delete devices, edit parameter values, replace Simpler
  samples, configure rack chains, or set volume/panning/sends.
---

# Ableton Extension Devices Mixer

Use this for device-chain and mixer work. Pair with `ableton-extension-clips` when devices are created to support generated clips.


## Device Chain Workflow

1. Get the target `Track` or `Chain`.
2. Confirm the target build has the named native device and that its installed SDK supports `insertDevice(deviceName, index)` on the chosen object. Try one insertion in a separate Set when validating a new build.
3. For existing devices, use `devices`, `deleteDevice(device)`, and `duplicateDevice(device)`.
4. After insertion, inspect `device.parameters` and set values by parameter name where possible.
5. Wrap batch edits in `context.withinTransaction` when the changes should be one undo step.

## Parameter Workflow

- Read parameter metadata: `name`, `min`, `max`, `isQuantized`, `defaultValue`, `valueItems`.
- Read current value with `await parameter.getValue()`.
- Set internal value with `await parameter.setValue(value)`.
- Clamp numeric values to `[min, max]`.
- For quantized parameters, read `valueItems` on the actual loaded device. Confirm how the labels relate to internal values and read back one write before applying a batch.

## Racks and Samples

- `RackDevice.chains` and `insertChain(index)` manage rack chains.
- `DrumRack.chains` returns `DrumChain[]`; `DrumChain.receivingNote` is get/set.
- `Simpler.sample` returns a `Sample | null`.
- `Simpler.replaceSample(filePath)` replaces the loaded sample; import/copy strategy depends on the surrounding workflow.

## Mixer

- `track.mixer.volume`, `track.mixer.panning`, and `track.mixer.sends` are `DeviceParameter` objects.
- Chain mixers expose the same shape through `chain.mixer`.

## Limits

In the inspected API 1.0.0 package, `insertDevice` accepts built-in devices by name. Check the installed SDK declaration before attempting to insert third-party plug-ins, preset files or other browser items.

## Reference

Read `references/devices-mixer-api.md` for examples and parameter safety notes.

## Device Parameters details

For this mode, read [the focused guide](references/merged-ableton-extension-device-parameters/guide.md).

## Rack Simpler details

For this mode, read [the focused guide](references/merged-ableton-extension-rack-simpler/guide.md).
