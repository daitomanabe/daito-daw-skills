
# Ableton Extension Webview Modal

Use this for modal UI. Use context menus or commands from another skill to trigger the dialog.

## Workflow

1. Add `src/html.d.ts` and `ui/interface.html` if importing HTML.
2. Configure esbuild with `loader: { ".html": "text" }`.
3. Import the HTML string and pass a `data:text/html` URL to `showModalDialog`.
4. Keep modal dimensions modest and task-specific.
5. Return a string result from the webview and parse it in the extension.

## Supported URLs

The inspected beta supports `file:`, `data:`, `https:`, and `http://localhost`.

For packaged extensions, prefer bundled `data:` HTML over a local server unless the UI genuinely needs a dev server.

## Close Message

The modal resolves when the page posts:

```js
{ method: "close_and_send", params: [resultString] }
```

Use `window.webkit.messageHandlers.live.postMessage` on macOS and `window.chrome.webview.postMessage` on Windows.
