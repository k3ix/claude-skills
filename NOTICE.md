# Notice

Two skills build on open work. The rest is original.

- `skills/deep-review` adapts the method of the `code-review` plugin by Anthropic (independent reviewers in parallel, then a separate validation of every issue, and its list of false
  positives). Apache License 2.0, see `licenses/anthropic-code-review-Apache-2.0.txt`. Changed: readers that only take notes, lenses by failure mechanism, two
  readers per part, one judge, a ledger that survives between runs, and nothing is posted by the skill.
- `skills/review-spec` adapts the builder check of `superpowers` by Jesse Vincent. MIT License, see `licenses/superpowers-MIT.txt`. Changed: it is one of four readers, each finding is checked
  separately, and an editor cuts the list.
