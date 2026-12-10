
# Ableton Extension Progress Transaction

Use this for operations that take time or mutate multiple Live objects.

## Progress Dialog

Use `context.ui.withinProgressDialog(text, { progress }, async (update, abortSignal) => { ... })`.

Rules:

- Update text and percentage between phases.
- Check `abortSignal.aborted` or call `abortSignal.throwIfAborted()`.
- Do not continue mutating Live after cancellation.
- Let the dialog close automatically by resolving or rejecting the callback.

## Transaction

Use `context.withinTransaction(fn)` to group mutations into a single undo step.

Important: the callback must be synchronous. Do not `await` inside it. Return promises:

```ts
const tracks = await context.withinTransaction(() =>
  Promise.all([song.createAudioTrack(), song.createMidiTrack()]),
);
```

## Combined Pattern

Do analysis and progress updates outside the transaction. Put only the final related Live mutations inside the transaction.
