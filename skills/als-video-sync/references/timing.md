# Timing and edit decisions

## Inputs

- Arrangement data from the .als gzip XML includes tempo, locators, CurrentStart, CurrentEnd, warp and loop properties. Use automation and a Live render when the timeline or warp mapping is ambiguous.
- Prefer events with stem, time in seconds, musical beat, amplitude and mute state. Apply explicit clip and stem mutes even if an earlier generator logged events for them.
- Use a render with a known time zero. Verify the first strong hit and a later section marker against the audio. Constant drift suggests a shift, while changing drift suggests a wrong grid, stale edit or frame-rate mistake. Use alignment from multiple locations before applying one offset.

## Frame mapping

Use one rational frame rate throughout. Map time t to round((t + offset) × fps) for frame-centered markers and use half-open frame ranges for adjacent shots. Keep the source-frame lookup on each video's native time base. At an exact half-frame, pick a documented tie-break and keep it consistent.

For stem pulses, normalize amplitudes by stem and combine hit envelopes using a maximum or a capped sum. For a one-pole exponential tail, use amplitude × exp(-elapsed / decay). Kick and tom can use a longer decay than hats. Keep silence at zero when no valid hit is active. Detect dense rolls from inter-hit spacing when they should drive section layout.

## Edit and verify

Choose camera cuts or effects by role and section. Use the next bar boundary after a roll as one possible transition. Check actual content bounds and motion in source footage, including shots with letterboxing or dark frames. Render a short range that straddles a scene cut, then compare frame times and audio hits against the reference render.
