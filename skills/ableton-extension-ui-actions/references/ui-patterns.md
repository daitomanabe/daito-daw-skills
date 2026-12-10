# UI Pattern Notes

## Async command callback

```ts
context.commands.registerCommand("example.run", (arg: unknown) => {
  void run(arg).catch((error) => console.error("[example.run]", error));
});
```

## Context menu registration

```ts
context.ui.registerContextMenuAction(
  "AudioTrack.ArrangementSelection",
  "Build Selection",
  "example.run",
);
```

## Modal close message

In modal HTML, use the correct host bridge:

```js
const message = { method: "close_and_send", params: [JSON.stringify(result)] };
if (window.webkit?.messageHandlers?.live) {
  window.webkit.messageHandlers.live.postMessage(message);
} else if (window.chrome?.webview) {
  window.chrome.webview.postMessage(message);
}
```

## Progress with cancellation

```ts
await context.ui.withinProgressDialog("Working", { progress: 0 }, async (update, signal) => {
  await update("Phase 1", 25);
  signal.throwIfAborted();
  await update("Phase 2", 75);
});
```
