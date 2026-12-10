
# Ableton Extension Song Structure

Use this for generated arrangement scaffolds and guide material.

## Workflow

1. Define sections with name, start bar, bar count, energy, and optional harmonic/drum metadata.
2. Convert bars to beats explicitly. For 4/4, `beat = (bar - 1) * 4`.
3. Create cue points for section starts.
4. Create guide MIDI tracks, for example sections, drums, and bass.
5. Insert native devices only when useful and failure-tolerant.
6. Create named/color-coded MIDI clips per section.
7. Wrap long generation in a progress dialog.

## Safety

- Do not delete existing user material unless explicitly requested.
- Prefer appending guide tracks.
- Keep generated patterns simple and legible unless the user asks for dense composition.
- Log failures to insert optional devices instead of aborting the full structure build.
