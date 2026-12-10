---
name: max-for-live-device
description: Build and validate Max for Live audio and MIDI effects, .maxpat and .amxd files, OSC patches, transport polling and audio analysis.
---

# Max for Live Device

## Core Workflow

1. Decide the device type first.
   - Audio effect: include `plugin~` and `plugout~`, and pass audio through unless the user explicitly wants silence or synthesis.
   - MIDI effect: use Max MIDI objects and avoid audio-only assumptions.
   - Utility/OSC device: keep the signal path minimal and make host/port values visible or easy to edit.

2. Generate `.maxpat` as the editable source.
   - Programmatic generation should write normal Max patcher JSON first.
   - Keep boxes and patchlines deterministic so diffs remain readable.
   - Use object names Max already provides (`plugin~`, `plugout~`, `transport`, `metro`, `udpsend`, `udpreceive`, `snapshot~`, `slide~`, `svf~`, `pak`, `prepend`, `speedlim`).
   - Do not assume `oscformat` exists in the user's Max for Live environment. Prefer `prepend /osc/address -> udpsend`.

3. Produce `.amxd` only after `.maxpat` validates.
   - Prefer opening/saving through Max when a GUI validation pass is required.
   - For simple JSON patchers, use `scripts/wrap_maxpat_amxd.py` to wrap a `.maxpat` as a basic `.amxd`.
   - Always keep the `.maxpat` next to the `.amxd` as the source of truth.

4. Validate the generated artifacts.
   - Parse `.maxpat` as JSON.
   - Check `.amxd` starts with an `ampf` container and contains a `ptch` chunk.
   - If Max or Live is available, open/load the device and check the Max console for missing objects or bad connections.

## Common Patterns

For OSC output:

```text
values -> pak/list -> speedlim 33 -> prepend /namespace/message -> udpsend host port
```

For audio level analysis:

```text
plugin~ L/R -> +~ -> *~ 0.5 -> filter -> abs~ -> slide~ -> snapshot~ -> clip 0. 1.
```

For Live beat polling:

```text
metro 20 @active 1 -> button -> transport -> integer beat outlet -> change -> prepend /xone/beat
```

Read [maxpat-amxd-patterns.md](references/maxpat-amxd-patterns.md) for file-format details, validation commands, and patcher construction notes.
