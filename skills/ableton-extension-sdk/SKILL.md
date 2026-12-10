---
name: ableton-extension-sdk
description: Route and scope Ableton Extensions SDK work. Use to understand what the Ableton Live Extensions
  SDK can do, split an extension task into the right smaller workflow, or decide which Ableton extension child skill to load
  before implementation.
---

# Ableton Extension SDK

Use this as the router skill for Ableton Live Extensions SDK work. The SDK is a Live-internal Node.js/TypeScript extension system, not an external `.als` writer.

## First Checks

1. Download the matching SDK from [Ableton](https://ableton.github.io/extensions-sdk/) and extract it outside the public source tree. Keep the Live build, SDK package version and API version distinct.
2. Re-check the local docs, examples, tarballs, and host path before making version-sensitive claims.
3. Anchor implementation on `activate(activation) -> initialize(activation, "1.0.0") -> context.application.song / context.commands / context.ui / context.resources`.
4. Do not frame Extensions SDK work as direct `.als` generation, Max for Live, Remote Scripts, or real-time audio/MIDI routing.

## Skill Map

Load the narrowest child skill that matches the task:

- For an uncertain API, first inspect the local types using [API audit](references/merged-ableton-extension-api-audit/guide.md).
- `ableton-extension-scaffold`: create or adapt an extension project, manifest, build, TypeScript setup, or webview scaffold.
- `ableton-extension-run-package`: run in Live, debug host startup, set `EXTENSION_HOST_PATH`, or package `.ablx`.
- `ableton-extension-live-set`: create tracks, scenes, cue points, take lanes, arrangement structures, transactions.
- `ableton-extension-clips`: create audio/MIDI clips, edit notes, warp/loop clips, handle session slots and arrangement clips.
- `ableton-extension-ui-actions`: context menus, commands, handle resolution, modal dialogs, progress dialogs, webviews.
- `ableton-extension-devices-mixer`: insert native devices, edit parameters, racks, Drum Rack chains, Simpler samples, mixer state.
- `ableton-extension-resources-analysis`: import files into projects, render pre-FX audio, run Node/npm analysis, strip silence, detect loop heads.

Focused API procedures live under each owning skill’s references; load only the selected mode.

If a task crosses boundaries, load multiple child skills in implementation order. For example, a loop browser extension usually needs `scaffold`, `ui-actions`, `resources-analysis`, `clips`, then `run-package`.

## Capability Boundaries

Treat these as explicit SDK boundaries unless the current SDK proves otherwise:

- Good fit: Live Set mutation, offline/batch analysis, project import, clip creation, MIDI-note generation, native device insertion, parameter edits, context menus, modal/progress UI.
- Poor fit: real-time audio DSP, low-latency MIDI routing, native Live UI drawing, third-party plug-in loading, long-lived background services, hidden warp-marker editing APIs.
- Loop-head detection is not a built-in SDK method in the inspected beta; implement custom Node-side analysis and feed the result into clip creation.

## Reference

Read [the capability map](references/capability-map.md) to choose an API family. Treat beta-era behavior as a starting point and confirm it against the installed SDK.

## Api Audit details

For this mode, read [the focused guide](references/merged-ableton-extension-api-audit/guide.md).
