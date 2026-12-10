
# Ableton Extension Device Parameters

Use this for parameter-level edits after locating a device or mixer parameter.

## Workflow

1. Get the target `DeviceParameter`.
2. Read metadata: `name`, `min`, `max`, `isQuantized`, `defaultValue`, `valueItems`.
3. Read current value with `await parameter.getValue()`.
4. Decide the new internal value.
5. Clamp to `[min, max]`.
6. Set with `await parameter.setValue(value)`.

## Lookup Guidance

- Prefer exact parameter names when known.
- For user-facing names, normalize case and whitespace before matching.
- For quantized parameters, inspect `valueItems` and choose by item name when possible.
- For mixer edits, use `track.mixer.volume`, `track.mixer.panning`, and `track.mixer.sends`.

## Safety

Await `setValue`; do not fire-and-forget parameter changes. Report parameters that were not found rather than silently skipping critical edits.
