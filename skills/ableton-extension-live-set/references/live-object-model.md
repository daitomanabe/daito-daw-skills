# Live Object Model Notes

## Selection scopes

Arrangement context menu scopes pass selection objects, not a direct track:

- `AudioTrack.ArrangementSelection`
- `MidiTrack.ArrangementSelection`

`ArrangementSelection` contains:

- `time_selection_start`
- `time_selection_end`
- `selected_lanes`

Resolve lane handles with `context.getObjectFromHandle(handle, DataModelObject)` and branch with `instanceof AudioTrack` or `instanceof MidiTrack`.

## Beat math

- Bars are not a distinct SDK unit. Convert bars to beats using the current or assumed time signature.
- For 4/4 helpers, bar 1 starts at beat 0: `beat = (bar - 1) * 4`.
- At constant tempo, convert an elapsed duration with `seconds * song.tempo / 60` and add the anchor beat to get an Arrangement position. Use a verified tempo map when tempo changes.

## Deletion semantics

`Track.clearClipsInRange(startTime, endTime)` deletes clips within the range. Clips overlapping a boundary are truncated to the range edge rather than fully deleted.
