---
name: ableton-extension-live-set
description: Manipulate Ableton Live Set structure through the Extensions SDK. Use when Codex needs to create or edit tracks,
  scenes, cue points, take lanes, arrangement selections, tempo/grid/scale state, or grouped undo transactions.
---

# Ableton Extension Live Set

Use this for Live Set object model work. Pair with `ableton-extension-ui-actions` when exposing these operations through context menus or dialogs.


## Workflow

1. Initialize the SDK and read `const song = context.application.song`.
2. Work in beats for arrangement time, clip positions, and cue points.
3. Create or edit the minimum necessary set objects.
4. Group multi-object mutations with `context.withinTransaction` when the user should see one undo step.
5. Wrap longer operations in `context.ui.withinProgressDialog` from `ableton-extension-ui-actions`.

## Core Operations

- Song: read and set `tempo`; read `tracks`, `returnTracks`, `mainTrack`, `scenes`, `cuePoints`, grid, root note, scale name/mode/intervals.
- Song creation/deletion: `createAudioTrack`, `createMidiTrack`, `createScene(index)`, `createCuePoint(time)`, `deleteTrack`, `deleteScene`, `deleteCuePoint`, `duplicateTrack`, `duplicateScene`.
- Track state: `name`, `mute`, `solo`, `mutedViaSolo`, `arm`, `groupTrack`, `clipSlots`, `takeLanes`, `arrangementClips`, `devices`, `mixer`.
- Track editing: `createTakeLane`, `deleteClip`, `clearClipsInRange`.
- Take lanes: create arrangement MIDI/audio clips on a take lane.
- Scenes and cue points: set `name`; scene tempo/signature fields are readable in the inspected beta.

## Transaction Pattern

`withinTransaction` must receive a synchronous callback. Do not `await` inside it. Return promises and await them outside:

```ts
const tracks = await context.withinTransaction(() =>
  Promise.all([song.createAudioTrack(), song.createMidiTrack()]),
);
```

## Reference

Read `references/live-object-model.md` for object capabilities and selection handling.

## Arrangement Edit details

For this mode, read [the focused guide](references/merged-ableton-extension-arrangement-edit/guide.md).

## Song Structure details

For this mode, read [the focused guide](references/merged-ableton-extension-song-structure/guide.md).
