# Live and Extensions SDK compatibility

Public release notes checked on 2026-12-10. Choose a Live build and SDK from the same supported beta track. Check the version and edition in Live and verify that Settings → Extensions is present. [Official download and SDK documentation](https://ableton.github.io/extensions-sdk/) · [Ableton Extensions FAQ](https://help.ableton.com/hc/en-us/articles/27303428331420-Ableton-Extensions-FAQ)

| Live build | What the public sources establish |
| --- | --- |
| Live 12 Suite Beta 12.4.5 or later | Extensions were introduced in this beta line. Live 12 Standard, Intro and Lite are outside the documented support. |
| Live 12.4.25b3 (2026-12-03) | Newest Live 12 beta listed at this check. The 12.4.25b1 notes record Node.js 24.22.1 for the Extension Host. |
| Live 13.0b30 Beta (2026-12-09) | Newest Live 13 beta listed at this check. The 13.0b26 notes change how the SDK classifies Step Sequencer clips. Confirm the compatible SDK distribution and edition through the beta program. |
| Live 12.4.16 stable | The Extensions FAQ names beta builds for SDK support. A stable release number alone does not establish Extensions support. |

[Ableton Live 12 beta notes](https://www.ableton.com/en/release-notes/live-12-beta/) · [Ableton Live 13 beta notes](https://www.ableton.com/en/release-notes/live-13-beta/) · [Live 12 stable notes](https://www.ableton.com/en/release-notes/live-12/)

## Runtime behavior to account for

| Since the published beta note | Adjustment |
| --- | --- |
| 12.4.5b4 | Treat each modal opening as a new webview session. Initialize inputs each time and store reusable state in the extension. |
| 12.4.5b11 | Pre-FX audio is rendered at original level. Calibrate thresholds using the actual decoded signal and record the host build when comparing older results. |
| 12.4.15b1 | Ableton lists a macOS fix for intermittent `ERR_ACCESS_DENIED` on `tempDirectory`. Check the build before debugging a recurrence. |
| 12.4.15b5 | The extension context provides `performance`, `AbortSignal` and the listed web request globals `Headers`, `Request`, `Response` and `FormData`. Check other globals and package compatibility individually. |
| 13.0b26 | Ordinary MIDI clips and Step Sequencer clips require separate handling. Restrict note editing to clips resolved as `MidiClip`. Describe the behavior for Step Sequencer selections explicitly. |
| 13.0b30 | Beats Warp Mode now starts playback and loop jumps at the waveform position, including starts between transients. Check that case when comparing loop behavior across builds. |

## Identify the three versions before building

1. Record the exact Live edition and build, including the beta suffix. Check its published notes for the target behavior.
2. Read `name`, `version`, and `engines.node` from the downloaded SDK, CLI and creator packages. Compare the CLI's requirement with the shell Node version. The Node version embedded in Live describes the host, so check it separately when choosing dependencies or using globals.
3. Read the installed SDK's supported API versions. Match the manifest's `minimumApiVersion` and the extension's initialization to a version supported by the target. Type-check against the installed SDK before promising a new method or a specific support matrix.

The downloadable SDK revision and API declarations are available through Centercode with a beta-program login. The public release notes establish the host changes above. The examples in this skill collection are based on the locally inspected SDK package `1.0.0-beta.0` and API `1.0.0`. The current download and Live 13 runtime remain unverified with the examples.

The [Ableton setup guide](https://www.ableton.com/en/live/extensions/) lists Node.js 24.16.0 LTS for development. The historical package metadata declares `>=22.11.0` for the SDK, creator and CLI. Check the current package metadata when choosing shell Node, and use the target Live build’s notes for Node inside the Extension Host.
