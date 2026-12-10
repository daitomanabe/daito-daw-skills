# Browser export checklist

1. Normalize track selection, mute state, clip bounds and export options once. Feed the rendered track count and XML writer the same prepared track list.
2. Keep Session and Arrangement placement explicit. Preserve clip names, color, loop toggles, and start/end and loop positions as separate fields. Give each emitted list member a unique ID.
3. Produce UTF-8 XML, compress the bytes with gzip, then download the resulting Blob as an .als file. If using CompressionStream, feature-detect gzip support and provide a supported fallback or a clear error.
4. Check the bytes downloaded from the browser with gzip and the bundled checker. Compare a short MIDI case and a case with muted or merged tracks against a Live-saved reference of the target version. Launch Live only with a saved work state and a disposable export.
