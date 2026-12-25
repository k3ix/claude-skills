---
name: task-notes
description: Use when starting, resuming or wrapping up work on a ticket, and before clearing a chat mid-task. Reads and maintains per-task working notes outside the repositories, so that the state of the work survives across chats.
---

# Task notes

Long chats are expensive, cannot be searched, and get worse as they grow. The state of a task therefore lives in files, and a chat can be cleared at any step.

Notes live in one private git repository beside the code, never inside it: `$NOTES_DIR/<TICKET>-<slug>/`. `$NOTES_DIR/MAP.md` has one row per open task.

## Starting or resuming

1. Find the row in `MAP.md`, then read the task's `README.md`. It maps the directory and names what to read first.
2. Read `picture.md`, then only the files the map points at. Never the whole directory, never the whole journal.
3. Fill gaps from the live sources (git, the diff, the tracker, the code) instead of guessing, and write the answer into `state.md`.

No directory yet: create it from `template/`.

## Writing

- **Write generously, read selectively.** Reading cost is controlled by the map, so an unread note costs nothing and a missing one costs a re-derivation. Filter by
  placement, not by importance.
- **At boundaries**, not after every message: a decision lands, a step ends, something surprising turns up.
- **A decision never lives in the journal.** "Chose A over B because C" goes to `decisions.md`.
- Adding, renaming or deleting a file updates the README in the same step.
- Commit whenever notes change.

## The user never has to ask

Notes are written before the message that closes a step, and that message ends with one line saying so. A context can also be compacted in the middle of an answer:
when a question needs checks first, write the question itself into `state.md` under "Owed", and settle that section first after any compaction.

## Several tickets on one theme

`<theme>/` holds `README.md`, `decisions.md` (cross-cutting only), `later.md`, `reference.md`, and one directory per ticket. The placement test: will the next ticket of
the theme need it? Then it belongs to the theme.

## Closing

Move what outlives the task to its proper home, then archive the directory. Archive, not delete: "why was it done this way" comes up months later.
