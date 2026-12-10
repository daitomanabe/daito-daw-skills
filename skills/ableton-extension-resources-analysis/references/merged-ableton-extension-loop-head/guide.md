
# Ableton Extension Loop Head

Use this when the user asks whether an imported file's loop start can be found or set.

## Rule

The inspected SDK does not provide a built-in loop-head detector. Implement detection in Node.js, then pass the result into audio clip creation.

## Detection Strategy

1. Decode the source or rendered audio.
2. Detect candidate head time:
   - first non-silent window
   - strongest early onset/transient
   - periodicity/correlation start for loops
   - user/catalog metadata if available
3. Convert seconds to beats: `headBeat = headSeconds * tempo / 60`.
4. Snap to the grid only when tempo and musical intent support it.
5. Create the clip with `isWarped: true` and matching `loopSettings`.

## Fallbacks

- Rhythmic material: onset/transient first.
- Ambient material: use first perceptual rise or 0.
- Noisy/generated loops: prefer metadata or conservative 0.

Always state that detection is heuristic unless verified by listening or visual inspection.
