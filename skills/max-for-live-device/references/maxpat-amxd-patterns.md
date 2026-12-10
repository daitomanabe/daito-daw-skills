# Max for Live .maxpat / .amxd Patterns

## Minimal Patcher Structure

A `.maxpat` is JSON with a top-level `patcher` object:

```json
{
  "patcher": {
    "fileversion": 1,
    "appversion": { "major": 9, "minor": 0, "revision": 5, "architecture": "x64", "modernui": 1 },
    "classnamespace": "box",
    "rect": [120.0, 120.0, 780.0, 600.0],
    "boxes": [],
    "lines": []
  }
}
```

Boxes are stored as `{ "box": { ... } }`. Patchlines are stored as `{ "patchline": { "source": ["obj-1", 0], "destination": ["obj-2", 0] } }`.

## .amxd Container

Many `.amxd` files use an `ampf` container with a `ptch` chunk containing the Max patcher JSON plus a null terminator. For simple generated devices:

1. Validate the `.maxpat` JSON.
2. Append `\0` to the JSON bytes.
3. Write the `ampf`/`aaaa`/`meta`/`ptch` header.
4. Store the patch bytes after the 32-byte header.

Use `scripts/wrap_maxpat_amxd.py` from this skill for this fallback path.

## Validation Commands

Run from the installed skill folder or use an absolute path to its script.

```bash
python3 -m json.tool device.maxpat >/dev/null
python3 scripts/wrap_maxpat_amxd.py device.maxpat device.amxd --check
```

If an existing `.amxd` must be inspected, find the `ptch` chunk and parse the JSON up to its declared chunk length, stripping a trailing null byte.

## Practical Object Notes

- `plugin~` / `plugout~`: required for audio effect pass-through.
- `metro ... @active 1`: useful for polling inside Live without a separate toggle.
- `transport`: outlet layout differs by Max version; inspect existing working devices when exact outlets matter.
- `prepend /address`: build OSC-compatible Max messages without requiring the optional/missing `oscformat` object.
- `udpsend host port`: serializes Max messages as OSC-compatible UDP packets. Use `prepend /xone/levels` or message boxes such as `/xone/clear`.
- `snapshot~ 33`: converts smoothed signal values to control rate about 30 fps.
- `speedlim 33`: prevents flooding OSC/MIDI bridges.
