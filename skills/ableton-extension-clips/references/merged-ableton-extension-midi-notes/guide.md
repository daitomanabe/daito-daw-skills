
# Ableton Extension MIDI Notes

Use this for MIDI clip creation and note writing.

## Workflow

1. Choose placement:
   - Session slot: `clipSlot.createMidiClip(length)`
   - Arrangement MIDI track: `midiTrack.createMidiClip(startTime, duration)`
   - Take lane: `takeLane.createMidiClip(startTime, duration)`
2. Build a `NoteDescription[]`.
3. Assign `clip.notes = notes`.
4. Set clip metadata such as `name`, `color`, and `muted`.

## NoteDescription

Required:

- `pitch`: MIDI note number
- `startTime`: beat position
- `duration`: beat length

Optional:

- `velocity`
- `muted`
- `probability`
- `velocityDeviation`
- `releaseVelocity`
- `selected`

## Guidance

- Keep helpers for bar-to-beat conversion local and explicit.
- Clamp velocities and probabilities to sensible ranges.
- For generated structures, name clips by section and role.
