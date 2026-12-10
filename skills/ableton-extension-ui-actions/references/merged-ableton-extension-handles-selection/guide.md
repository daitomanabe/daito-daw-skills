
# Ableton Extension Handles Selection

Use this whenever a command callback receives `unknown` arguments from Live.

## Rules

- Never construct `Handle` values manually.
- Treat command arguments as `unknown` and validate before use.
- Resolve object handles with `context.getObjectFromHandle(handle, Class)`.
- Use `DataModelObject` plus `instanceof` when the exact object class may vary.
- Handle empty selections and mixed selected lanes.

## Scope Argument Types

Handle scopes pass a `Handle`:

- `AudioClip`, `AudioTrack`, `ClipSlot`, `DrumRack`, `MidiClip`, `MidiTrack`, `Sample`, `Scene`, `Simpler`

Selection scopes pass structured objects:

- `ClipSlotSelection`: `{ selected_clip_slots: Handle[] }`
- `AudioTrack.ArrangementSelection`: `{ time_selection_start, time_selection_end, selected_lanes }`
- `MidiTrack.ArrangementSelection`: same arrangement shape

## Pattern

```ts
const obj = context.getObjectFromHandle(handle, DataModelObject);
if (obj instanceof AudioTrack) {
  // audio-track behavior
}
```

Validate selection ranges before mutating clips or tracks.
