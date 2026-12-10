---
name: ableton-extension-run-package
description: Run, debug, verify, and package Ableton Live Extensions SDK projects. Use when Codex needs to launch an extension
  in Ableton Live, set or override EXTENSION_HOST_PATH, use extensions-cli, debug Extension Host startup, or produce a .ablx
  archive.
---

# Ableton Extension Run Package

Use this after an extension project exists and needs to be built, launched, debugged, or packaged.


## Workflow

1. Inspect `package.json`, `manifest.json`, `build.ts`, and `.env` before running anything.
2. Compare `node --version` with the installed CLI’s `engines.node`. Check the embedded Node version separately for the Extension Host.
3. Verify that the installed Live build has Settings → Extensions, and point the CLI to that exact app or its host module.
4. Check the installed CLI help before passing host, storage, temp, inspector or packaging flags. Run the project's development build first.
5. Run the production build and package script. Inspect the generated archive for `manifest.json`, its declared `entry` and the files the extension needs.

## CLI baseline

The locally inspected CLI supports `run [dir] --live <path>` and `package [dir] -o <path>`. Run `extensions-cli --help` against the installed binary to check the options for both commands. The API 1.0.0 CLI accepts the Live app or host module with `--live`, or reads `EXTENSION_HOST_PATH` from its environment or `.env`.

## Verification

- Report the commands used, Live edition and build, SDK and CLI package versions, and generated `.ablx` path. Confirm the action appears and runs on a disposable Set when the matching beta host is available.
- If Live startup is interactive, verify as far as the CLI/host output allows and state what could not be programmatically confirmed.
- Do not leave required long-running shell sessions active at final response time.

## Common Failures

- `No Extension Host path provided`: pass `--live` or set `.env`/`EXTENSION_HOST_PATH`.
- TypeScript or bundling failure under `nodenext`: check missing `.js` suffixes in relative runtime imports.
- Missing `.ablx`: run the package script after a clean build and check `manifest.entry`.

## Reference

Read `references/cli-host.md` for host discovery and command variants.

## Host Debug details

For this mode, read [the focused guide](references/merged-ableton-extension-host-debug/guide.md).

## Packaging details

For this mode, read [the focused guide](references/merged-ableton-extension-packaging/guide.md).
