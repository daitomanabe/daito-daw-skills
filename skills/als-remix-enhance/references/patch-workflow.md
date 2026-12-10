# Patching a Live-saved Set

## Preserve the structure you did not edit

- Identify targets by stable IDs and resolve the current display names for reporting. Read mute, solo and track activation state before drawing conclusions from a named track.
- A new track or device needs fresh list, pointee and automation IDs. Rebuild sends against the destination Returns. Update internal references deliberately and drop references to absent Grooves, device targets, freeze data and external routing.
- For a new stock device chain, take the preset from the user's supported Live installation. Verify device classes against the document's declared version. See the als-generator skill for native devices, sample metadata and the structural checker.
- For Arrangement audio, compare CurrentStart, CurrentEnd, Loop, StartRelative and WarpMarkers in a save from the target Live build. Keep the original warp slope when moving material. Preserve source and arrangement coordinates separately.
- For volume or sends, work in dB for decisions and convert to the representation in the saved XML. Set the relevant manual values only when appropriate. Existing automation may take precedence over a changed manual value.

## Add section automation

Use locators or an explicit section plan. For an effect send, consider a rise before the boundary, a short hold and a reset at the start of the next section. For a filter or volume lane, copy the envelope shape from a working Set and bind every event to the intended target. Check the first and last event and any boundary between existing and added automation.

Leave time for delay and reverb tails. Confirm that sends feeding a Return do not form an unintended loop and that edits have a before/after baseline.

## Verify

Check gzip, XML, distinct IDs, NextPointeeId, routing, reachable sample files, clip bounds and automation target references. For one short changed section, compare pre/post levels around the transition and spot-check one clip and one automation lane. An offline fader simulation estimates balance but excludes Live-specific devices, Warp behavior and sidechain response. Label listening and Live runtime checks separately.
