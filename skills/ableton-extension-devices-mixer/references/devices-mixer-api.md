# Devices and Mixer API Notes

## Insert a native device

```ts
const device = await track.insertDevice("Auto Filter", 0);
const cutoff = device.parameters.find((param) => param.name === "Frequency");
if (cutoff) {
  await cutoff.setValue(Math.min(cutoff.max, Math.max(cutoff.min, 0.5)));
}
```

## Mixer values

```ts
const volume = track.mixer.volume;
await volume.setValue(volume.defaultValue);
```

## Drum Rack chain notes

```ts
if (device instanceof DrumRack) {
  const chain = device.chains[0];
  if (chain) chain.receivingNote = 36;
}
```

## Simpler sample replacement

Use `replaceSample(filePath)` with an absolute audio path. If the file should live with the Live project, import it first using `context.resources.importIntoProject(filePath)`.
