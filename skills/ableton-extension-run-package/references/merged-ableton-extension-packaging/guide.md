
# Ableton Extension Packaging

Use this when the requested output is a packaged `.ablx`, not just a local dev run.

## Workflow

1. Inspect `manifest.json` and confirm `entry` matches the build output.
2. Run the production build first: `npm run build`.
3. Package with the project script or CLI: `npm run package` or `npx extensions-cli package`.
4. Use `-o` only when the user requested a specific output path.
5. Use `-i, --include` for required non-bundled assets.
6. Verify the archive exists and report its path and size.

## Packaging Checks

- Webview HTML should normally be bundled into the JS via esbuild loader.
- Large catalogs or external assets must either be generated into source, bundled, or explicitly included.
- Keep `.env`, local temp files, and machine-specific host paths out of packaged output.
- Run `tsc --noEmit` as part of build validation.

## Completion Standard

Done means the `.ablx` exists, the build command succeeded, and the final path is clear.
