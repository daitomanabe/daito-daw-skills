# From sketch to production

## Score and variations

A score keeps musical decisions reversible. Record a seed, tempo, meter, locators and clip lists in beats. Store the source and intended role of each asset. Map voice phrases, rhythm cycles and transition events to arrangement positions. For a polyrhythm, keep the cycle length independent of the bar length and choose where its phase resets.

For vocal chops, define permitted source ranges and audition at a few cut positions. Keep short fades where necessary and verify pitch and timing after stretching. Keep the source take separate from the edits.

## Output paths

For an editable Arrangement, start with the synthetic example shipped in als-generator. Run its examples/make_example.py from that skill folder and inspect one generated score JSON. Substitute user-owned media, adjust one arrangement section and rerun scripts/build_als.py and scripts/check_als.py from that folder. Keep project-relative media and preserve the original source. Collect files in Live when preparing a portable handoff.

For a stereo master, render from the chosen score in Live or an explicitly requested engine. Record the engine and avoid presenting a synthesis preview as playback-identical unless the results were compared. Check tempo, bar alignment, source-media resolution, peaks, fades and at least one changed section. Keep an editable Set and a stereo render independently versioned when both are delivered.

If a Live control bridge is configured, use its documented commands within the current project's permissions. Inspect the current Set before making changes. Use a disposable Set for opening, saving, switching devices or applying an unverified edit.
