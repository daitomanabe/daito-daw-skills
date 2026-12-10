# CLI and Host Notes

## Host paths

Example paths for a Live 12 Suite beta on macOS. Use the corresponding installed app for Live 13 Beta or a different installation.

- Live app: `/Applications/Ableton Live 12 Beta.app`
- Host module: `/Applications/Ableton Live 12 Beta.app/Contents/Helpers/ExtensionHost/ExtensionHostNodeModule.node`

Re-check before depending on these paths:

```sh
ls -d /Applications/Ableton\ Live*.app
find /Applications/Ableton\ Live*.app -path '*ExtensionHostNodeModule.node' -print
```

## Direct commands

From the project with dependencies installed, inspect the pinned CLI before running. Set `LIVE_APP` to the chosen beta app path and use the build scripts from that project.

```sh
node --version
./node_modules/.bin/extensions-cli --help
npm run build:dev
./node_modules/.bin/extensions-cli run --live "$LIVE_APP"
npm run build
./node_modules/.bin/extensions-cli package
```

The Live 12.4.25b1 notes list embedded Node.js 24.22.1. Read the CLI package metadata for the shell Node requirement and use the beta release notes for other host builds. [Live 12 beta notes](https://www.ableton.com/en/release-notes/live-12-beta/)

Use `npm run start -- --live ...` when the project script forwards arguments correctly. Otherwise run the installed CLI directly from the extension directory.

## Debug

Use `--inspect` for VS Code or Node inspector workflows. Keep debugging flags out of packaged scripts unless the user asks.
