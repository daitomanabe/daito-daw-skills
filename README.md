# Daito DAW Skills

Agent skills for Ableton Live by Daito Manabe. Build Extensions and Max for Live devices, generate Live Sets, and use Live's arrangement data for music and video workflows.

[日本語](README.ja.md)

## Install

From the project where you want to use the skills, run this with Node.js and npm installed:

```sh
npx skills add daitomanabe/daito-daw-skills --skill '*' --agent codex claude-code -y
```

Omit one agent name if you use only one client. Replace `'*'` with a skill name to install just that entry. Some workflows also use the companion `als-generator` skill. Project installs can be restored from the generated lockfile with `npx skills install`. [Installer documentation](https://github.com/vercel-labs/skills).

## Skills

| Use | Skills |
| --- | --- |
| Start an Extension | [SDK guide](skills/ableton-extension-sdk/SKILL.md), [project scaffold](skills/ableton-extension-scaffold/SKILL.md), [run and package](skills/ableton-extension-run-package/SKILL.md) |
| Develop an Extension | [Live Set](skills/ableton-extension-live-set/SKILL.md), [audio and MIDI clips](skills/ableton-extension-clips/SKILL.md), [devices and mixer](skills/ableton-extension-devices-mixer/SKILL.md), [resources and audio analysis](skills/ableton-extension-resources-analysis/SKILL.md), [UI and commands](skills/ableton-extension-ui-actions/SKILL.md) |
| Generate or edit a Set | [ALS generator](skills/als-generator/SKILL.md), [remix and arrangement edits](skills/als-remix-enhance/SKILL.md) |
| Derive visuals from an arrangement | [Visual chopper](skills/als-to-visual-chopper/SKILL.md), [video timing and stem cues](skills/als-video-sync/SKILL.md) |
| Build a device or connect audio | [Max for Live](skills/max-for-live-device/SKILL.md), [Link Audio SDK](skills/ableton-link-audio-sdk/SKILL.md) |
| Go from audio or an idea to a Set | [MuScriptor](skills/muscriptor-ableton-workflow/SKILL.md), [prompt to Live](skills/prompt-to-live/SKILL.md), [arrange Lyria loops](skills/lyria-song-builder/SKILL.md) |

The browser-export notes are included in [ALS generator](skills/als-generator/references/browser-export.md).

## Try it on synthesized audio

Clone this repository and run the demo from its root using Python 3 and a Live 12 installation with the required stock presets. The demo synthesizes five WAVs, builds 4/4 and 13/16 arrangements, and checks references, timing and the Set structure. It reads the Core Library from your own Live installation. Set `ABLETON_CORE_LIBRARY` when Live is installed in a custom location.

```sh
git clone https://github.com/daitomanabe/daito-daw-skills.git
cd daito-daw-skills
python3 skills/als-generator/examples/make_example.py
```

After saving any open work, open `skills/als-generator/examples/out/Example Project/Example 4-4.als` in Live to inspect the result. The source intentionally generates the project locally, so the release can be used without sharing any recordings or factory presets.

## Requirements

- **Extensions SDK** uses a supported Live beta build and its matching [Ableton SDK](https://ableton.github.io/extensions-sdk/). See the [compatibility notes](skills/ableton-extension-sdk/references/compatibility.md) for checked Live 12 and 13 beta builds, Node toolchain requirements and changes affecting the API 1.0.0 examples.
- **Max for Live** requires access to Max for Live for device loading. The bundled wrapper checks simple container structure.
- **Link Audio** needs compatible Link-enabled apps on an allowed local network. Use the [official Link SDK](https://github.com/Ableton/link) and its license.
- **Video preview** uses Python, NumPy, OpenCV and FFmpeg. **MuScriptor** uses an MPS or CUDA environment and separately licensed model weights. See each skill for its constraints.

## License and provenance

The original skills and scripts are MIT-licensed. [ALS generator](https://github.com/daitomanabe/als-generator/tree/955c9545b416c28de8edf076e0e7b26c136dc847) was imported from the pinned MIT upstream revision with browser-export guidance added here. Ableton and Live are trademarks of Ableton AG. This is an independent project by Daito Manabe. See [LICENSE](LICENSE).
