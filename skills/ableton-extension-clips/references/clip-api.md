# Clip API Notes

## Imported looping audio

```ts
const imported = await context.resources.importIntoProject(sourcePath);
const clip = await track.createAudioClip({
  filePath: imported,
  startTime: 0,
  duration: 16,
  isWarped: true,
  loopSettings: {
    looping: true,
    startMarker: 0,
    endMarker: 8,
    loopStart: 0,
    loopEnd: 8,
  },
});
clip.name = "Loop";
clip.warpMode = WarpMode.Complex;
```

## MIDI notes

```ts
const clip = await midiTrack.createMidiClip(0, 16);
clip.notes = [
  { pitch: 36, startTime: 0, duration: 0.25, velocity: 110 },
  { pitch: 38, startTime: 2, duration: 0.25, velocity: 90 },
];
```

## Handle resolution

When a command receives a clip or slot handle, resolve it with the narrowest expected class:

```ts
const slot = context.getObjectFromHandle(handle, ClipSlot);
if (slot.clip) await slot.deleteClip();
```

Use `DataModelObject` plus `instanceof MidiClip` before editing notes on a mixed selection. In Live 13 Beta from 13.0b26, handle Step Sequencer input as a separate case and check the installed SDK for a supported operation. A manual conversion to a MIDI-note clip is an option when the user wants ordinary note editing. [Live 13 beta notes](https://www.ableton.com/en/release-notes/live-13-beta/)
