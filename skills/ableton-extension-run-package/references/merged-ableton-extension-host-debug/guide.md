
# Ableton Extension Host Debug

Use this for launch and environment failures before changing feature code.

## Workflow

1. Inspect `package.json`, `.env`, `manifest.json`, and the run command.
2. Check Node: `node -v`; the inspected beta CLI requires `>=24.14.1`.
3. Find Live apps and host modules:
   `ls -d /Applications/Ableton\\ Live*.app`
   `find /Applications/Ableton\\ Live*.app -path '*ExtensionHostNodeModule.node' -print`
4. Prefer an explicit Live path while debugging:
   `npx extensions-cli run --live "/Applications/Ableton Live 12 Beta.app"`
5. If `.env` is used, verify `EXTENSION_HOST_PATH` points to a Live app or host module that exists.
6. Re-run `npm run build:dev` before assuming the host is at fault.

## Failure Map

- No host path: pass `--live` or write `.env`.
- Build succeeds but host fails: verify Live app path, host module, Node ABI, and SDK beta version.
- TypeScript fails first: fix source/build before host debugging.
- Extension logs disappear: wrap async command bodies with `.catch(console.error)`.

## Verification

Report the exact Live path, Node version, command, and final host/build result. Do not leave a required long-running host session active.
