---
name: ableton-extension-sdk
description: Route and scope Ableton Extensions SDK work. Use to understand what the Ableton Live Extensions
  SDK can do, split an extension task into the right smaller workflow, or decide which Ableton extension child skill to load
  before implementation.
---

# Ableton Extension SDK

Use this to plan TypeScript or JavaScript extensions that run inside Live and act on the current Set.

## First Checks

1. Read the [compatibility notes](references/compatibility.md) and identify the Live edition and build. Use the official SDK archive for that beta track.
2. Read the downloaded packages and declarations for the SDK revision, CLI Node requirement and supported API versions. Check the host separately for runtime-specific globals and behavior.
3. Start from `activate(activation)` and `initialize(activation, apiVersion)`. Use an API version supported by the selected SDK and host, and match the manifest to it.
4. Route Live Set file creation to `als-generator`, real-time in-device processing to `max-for-live-device` and Link Audio to `ableton-link-audio-sdk`.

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

Use the installed SDK declarations to confirm capabilities for the target build.

- Good fit: Live Set mutation, offline/batch analysis, project import, clip creation, MIDI-note generation, native device insertion, parameter edits, context menus, modal/progress UI.
- The API 1.0.0 baseline includes native device insertion and readable Warp Marker metadata. Check the declarations for additional editing or loading capabilities.
- For loop heads, use Node-side analysis and feed the result into clip creation. Confirm any newer built-in operation in the installed SDK.

## Reference

Read [the capability map](references/capability-map.md) to choose an API family. Treat beta-era behavior as a starting point and confirm it against the installed SDK.

## Api Audit details

For this mode, read [the focused guide](references/merged-ableton-extension-api-audit/guide.md).
