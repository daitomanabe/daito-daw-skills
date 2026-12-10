# CLI and Host Notes

## Host paths

Previously verified on this machine:

- Live app: `/Applications/Ableton Live 12 Beta.app`
- Host module: `/Applications/Ableton Live 12 Beta.app/Contents/Helpers/ExtensionHost/ExtensionHostNodeModule.node`

Re-check before depending on these paths:

```sh
ls -d /Applications/Ableton\ Live*.app
find /Applications/Ableton\ Live*.app -path '*ExtensionHostNodeModule.node' -print
```

## Direct commands

```sh
npm run build:dev
npx extensions-cli run --live "/Applications/Ableton Live 12 Beta.app"
npm run build
npx extensions-cli package
```

If `extensions-cli` is installed through the project script, prefer `npm run start -- --live ...` only if the script forwards arguments correctly. Otherwise call `npx extensions-cli run` from the extension directory.

## Debug

Use `--inspect` for VS Code or Node inspector workflows. Keep debugging flags out of packaged scripts unless the user asks.
