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
2. Verify Node version against the local SDK requirement. The inspected CLI requires `>=24.14.1`.
3. Locate a Live build with SDK support or its Extension Host module. Example app path on macOS:
   `/Applications/Ableton Live 12 Beta.app`
4. Prefer explicit launch when host path issues are likely:
   `extensions-cli run --live "/Applications/Ableton Live 12 Beta.app"`
5. Build before run: `npm run build:dev` for development, `npm run build` for package validation.
6. Package with `npm run package` or `extensions-cli package`, then verify the `.ablx` exists under `dist/` or the requested output path.

## CLI Facts

- `extensions-cli run [dir] --live <path> --storage-directory <path> --temp-directory <path> --inspect`
- `extensions-cli package [dir] -o <path> -i <include...>`
- `run` reads `EXTENSION_HOST_PATH` from environment or `.env`.
- `--live` can point at the Ableton Live app path or the `ExtensionHostNodeModule.node` file.

## Verification

- Report the exact command used, Live path, and generated `.ablx` path.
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
