
# Ableton Extension Context Menu Commands

Use this for command registration and Live context menu entry points.

## Workflow

1. Choose a stable namespaced command ID, for example `myExtension.placeLoop`.
2. Register the command with `context.commands.registerCommand(commandId, callback)`.
3. Register one or more menu actions with `context.ui.registerContextMenuAction(scope, title, commandId)`.
4. Keep callback arguments `unknown` and delegate handle/selection parsing to `ableton-extension-ui-actions`.
5. For async work, call an async runner and catch errors.

## Pattern

```ts
context.commands.registerCommand("example.run", (arg: unknown) => {
  void run(arg).catch((error) => console.error("[example.run]", error));
});

context.ui.registerContextMenuAction("ClipSlot", "Run Example", "example.run");
```

## Guidance

- Register only scopes where the action makes sense.
- Use the same command for multiple scopes only if the callback branches cleanly.
- Store the unregister function only when the extension needs dynamic menu cleanup.
