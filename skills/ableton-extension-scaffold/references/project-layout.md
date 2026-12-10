# Project Layout Notes

## Creator

The bundled creator prompts for extension name, author, Ableton Live path, and whether to include UI. It writes `EXTENSION_HOST_PATH` to a gitignored `.env`, installs dependencies, and can add VS Code launch/tasks.

Typical command:

```sh
mkdir my-extension
cd my-extension
npx "file:$ABLETON_CREATE_ARCHIVE"
```

## Package scripts

This sample is for the API 1.0.0 toolchain. Keep the project's working scripts or use the scripts from the selected creator.

```json
{
  "type": "module",
  "scripts": {
    "build": "tsc --noEmit && tsx build.ts --production",
    "build:dev": "tsc --noEmit && tsx build.ts",
    "start": "npm run build:dev && extensions-cli run",
    "package": "npm run build && extensions-cli package"
  }
}
```

## Build script

Use `esbuild` with `bundle: true`, `format: "cjs"`, `platform: "node"`, and `outfile` from `manifest.entry`. Add `loader: { ".html": "text" }` only when importing HTML.

## Extension entry

This example pairs `initialize(activation, "1.0.0")` with `"minimumApiVersion": "1.0.0"` in the manifest. Use the installed SDK declarations to select the API version.

```ts
import { initialize, type ActivationContext } from "@ableton-extensions/sdk";

export function activate(activation: ActivationContext) {
  const context = initialize(activation, "1.0.0");
  console.log(context.application.song.tempo);
}
```
