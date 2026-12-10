---
name: ableton-extension-scaffold
description: Create or adapt Ableton Live Extensions SDK projects. Use when Codex needs to scaffold a new extension, repair
  project layout, set manifest/build/tsconfig files, add optional webview bundling, or convert an example into a standalone
  SDK extension.
---

# Ableton Extension Scaffold

Use this for project creation and project-shape work before implementing feature logic.

## Workflow

1. Identify the target Live beta build and use its official SDK distribution. Read the creator and CLI package metadata for their Node requirements.
2. Prefer the bundled creator when starting from scratch:
   `npx "file:$ABLETON_CREATE_ARCHIVE"` with the absolute path to one creator archive from the official SDK.
3. If adapting an example, keep paths relative to the extracted SDK unless converting it into a standalone project.
4. For the API 1.0.0 examples, the creator uses `@ableton-extensions/sdk`, `@ableton-extensions/cli`, `esbuild`, `tsx`, and `typescript`. Use a matched set of SDK and CLI packages.
5. Follow the chosen creator template for entry format. The API 1.0.0 template bundles CommonJS for Node using `platform: "node"`.
6. Add the HTML loader only when a webview/modal interface imports `.html`.
7. Keep `.env` machine-local and gitignored; do not hard-code another developer's host path into source.

## Required Shape

Typical standalone project:

- `manifest.json`
- `src/extension.ts`
- `build.ts`
- `tsconfig.json`
- `package.json`
- optional `src/html.d.ts` and `ui/interface.html` for webviews
- optional `.vscode/launch.json` and `.vscode/tasks.json`

The entry exports `activate(activation: ActivationContext)`. Set the manifest’s `minimumApiVersion` and the version passed to `initialize` to the API level your extension uses. Check the field names in the current creator template.

## Implementation Notes

- Choose the lowest verified API level that covers the feature and require a host build with any runtime behavior it relies on. The bundled examples use API `"1.0.0"`.
- Keep source imports compatible with the repo's module resolution. Under `moduleResolution: nodenext`, runtime relative imports may need `.js`.
- Use the official SDK artifacts for the chosen Live build. Keep the archives and copied vendor docs out of the project history.
- If the user asks to add UI, scaffold a small modal/webview path and move UI-specific work to `ableton-extension-ui-actions`.

## Reference

Read `references/project-layout.md` for scaffold commands, template semantics, and common file contents.
