
# Ableton Extension Arrangement Edit

Use this for arrangement-timeline actions rather than Session View slot actions.

## Workflow

1. Receive `AudioTrack.ArrangementSelection` or `MidiTrack.ArrangementSelection`.
2. Validate `time_selection_start < time_selection_end`.
3. Resolve `selected_lanes` handles to typed tracks or take lanes.
4. Use beats for all timeline operations.
5. Apply mutations inside a transaction when changing multiple clips or lanes.

## Operations

- Create MIDI clips on selected MIDI tracks.
- Create audio clips on selected audio tracks after import.
- Create take lanes with `track.createTakeLane()`.
- Create audio/MIDI clips on take lanes.
- Clear an arrangement range with `track.clearClipsInRange(startBeat, endBeat)`.

## Caution

`clearClipsInRange` truncates clips that overlap a boundary. Only use it when this behavior is intended.
