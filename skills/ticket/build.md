# Ticket step: Build

## Batches run without stops

The architecture is decided, so batches run one after another. After each: checks, commit if the user has allowed commits on this branch, notes, one
line in the chat on what it built.

## Where the spec and the work disagree

Departing from the spec (keeping what it removes, adding a rounding, a layer, a fallback) is the user's decision. Stop before working around it: one
numbered question, shown by its block, how it was and how it becomes. A red test is often the place where the plan contradicts the spec.

Every other choice the spec did not fix goes into `decisions-impl.md` as it is made: what, why, what it costs if wrong. Those that change behaviour
are told at Check.

## Before each commit

- Read the diff against the lenses of `deep-review` and the repository's own conventions. Fix what fails, touched older code included.
- A design bent to make a test easy is a defect: correct code first, tests follow it.
- **A batch that narrows an interface** (a refusal, a field made required, a stricter match, a cap) is not committed until its callers are listed: grep
  every service, frontend and end-to-end suite, and read the literal argument each call sends (`''`, `0`, a default). Their unit tests stay green,
  because they run against a fake that does not validate.
