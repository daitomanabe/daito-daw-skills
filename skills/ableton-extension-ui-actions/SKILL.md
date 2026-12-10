---
name: ableton-extension-ui-actions
description: Build Ableton Extensions SDK user interactions. Use when Codex needs context menu actions, command registration,
  handle/selection argument handling, modal dialogs, progress dialogs, webview HTML, or cancellation-aware UI flows inside
  Ableton Live.
---

# Ableton Extension UI Actions

Use this for the user-facing entry points that trigger extension behavior inside Live.


## Command and Menu Pattern

1. Register a command with a stable ID:
   `context.commands.registerCommand("myExtension.action", callback)`.
2. Register one or more context menu actions:
   `context.ui.registerContextMenuAction(scope, "Title", "myExtension.action")`.
3. In command callbacks, treat arguments as unknown and validate/resolve them.
4. For async work, start an async function and catch/log errors so Live does not swallow failures silently.

## Context Menu Scopes

Handle scopes pass a `Handle`:

- `AudioClip`, `AudioTrack`, `ClipSlot`, `DrumRack`, `MidiClip`, `MidiTrack`, `Sample`, `Scene`, `Simpler`

Selection scopes pass structured selections:

- `ClipSlotSelection`
- `AudioTrack.ArrangementSelection`
- `MidiTrack.ArrangementSelection`

Resolve handles with `context.getObjectFromHandle(handle, Class)`. Use `DataModelObject` and `instanceof` when the exact type is unknown.

## Modal Dialogs

Use `context.ui.showModalDialog(url, width, height)` for webview-style UI. Supported URL schemes in the inspected beta are `file:`, `data:`, `https:`, and `http://localhost`.

Use bundled HTML as a `data:text/html` URL for portable packaged extensions. The dialog must post `{ method: "close_and_send", params: [resultString] }` to Live's host message handler to resolve the promise.

## Progress Dialogs

Use `context.ui.withinProgressDialog(text, { progress }, async (update, abortSignal) => { ... })` for long operations. Check `abortSignal.aborted` or call `abortSignal.throwIfAborted()` between phases.

## Reference

Read `references/ui-patterns.md` for callback templates and modal host messaging.

## Handles Selection details

For this mode, read [the focused guide](references/merged-ableton-extension-handles-selection/guide.md).

## Context Menu Commands details

For this mode, read [the focused guide](references/merged-ableton-extension-context-menu-commands/guide.md).

## Webview Modal details

For this mode, read [the focused guide](references/merged-ableton-extension-webview-modal/guide.md).

## Progress Transaction details

For this mode, read [the focused guide](references/merged-ableton-extension-progress-transaction/guide.md).
