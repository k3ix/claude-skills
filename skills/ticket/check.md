# Ticket step: Check

Order: known patterns, self-review (`deep-review`), remarks of other review bots, manual run (`test-feature`), report.

## Known patterns

`patterns.md` (kept by `retro`) holds the mechanisms behind what reviewers flagged and what failed in production, each with how it looks in a diff.
Check the branch against every entry and fix what applies. Write `patterns checked: <date>, fixed: <entries or none>` into `state.md`: without that line
the retro cannot tell a miss from a skip.

## A finding is closed by its scenario, not by a changed line

Before "fixed" goes into a report or a thread, run the finding's own scenario from start to end on the fixed code, and look for its siblings: the same event
lost another way, the same late answer in another action.

## Other bots before the manual run

Their remarks change code, so they are settled first and the run tests the final version. One fix pass, one push, one CI run. Reply to every remark, the
rejected ones with the reason.

## The report goes by the blocks

People cannot read a large diff when nobody tells them which files matter. Walk `picture.md`:

- per block: built as in the picture, or what became different and why; the one or two files worth opening, each with one sentence on which failure it
  guards and the test that proves it;
- decisions that change behaviour, next to their block;
- findings, numbered, each with a proposal.

The code is the source here, not the spec: open the files before writing that a block is built as planned.
