
# Ableton Extension Webview Modal

Use this for modal UI. Use context menus or commands from another skill to trigger the dialog.

## Workflow

1. Add `src/html.d.ts` and `ui/interface.html` if importing HTML.
2. Configure esbuild with `loader: { ".html": "text" }`.
3. Import the HTML string and pass a `data:text/html` URL to `showModalDialog`.
4. Keep modal dimensions modest and task-specific.
5. Return a string result from the webview and validate the decoded data before editing the Set. Initialize each dialog with current state and keep reusable data in the extension. Live 12.4.5b4 removed persistence between calls. [Live 12 beta notes](https://www.ableton.com/en/release-notes/live-12-beta/)

## Supported URLs

The inspected beta supports `file:`, `data:`, `https:`, and `http://localhost`.

For packaged extensions, prefer bundled `data:` HTML over a local server unless the UI genuinely needs a dev server.

## Close Message

The modal resolves when the page posts:

```js
{ method: "close_and_send", params: [resultString] }
```

Use `window.webkit.messageHandlers.live.postMessage` on macOS and `window.chrome.webview.postMessage` on Windows.
