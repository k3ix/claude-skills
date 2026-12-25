# Ticket step: Ship

- **Ready means checked now.** "Ready" is said only from the checks of every pull request's current head, run after the last push, all finished and
  passing, with no conflicts and no unanswered review thread. "Running" or "green before the last merge" is not ready.
- **Merge the main branch in only when it is green**, or its failure becomes yours.
- **Texts for other people** (messages, comments that ask something) are shown in full and leave only after a yes that names the action.
- **Release steps are written down before they are mentioned.** A step promised for later ("after the release we clear it") has a home before the sentence
  goes out: a release file with runnable commands, or a ticket. A chat is not a home.
- **Verify after the merge** on the shared environment, then close: what works now, what was checked and where, what was left out.
- Archive the notes: decisions that outlive the ticket move to the shared pages, the rest goes to `_archive/`.
