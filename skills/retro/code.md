# Retro part: what others said about the code

- **Review.** Every human comment on the user's pull requests merged in the period. For each one worth learning from, find its mechanism in `patterns.md`: a known one gets the date, a new one
  goes through the entry rules. A known pattern that came back means the Check step did not catch it: sharpen its "how it looks in a diff", or propose a lint rule.
- **Returns from QA.** What was found, and why the manual run missed it. A lesson about testing goes into `test-feature`, not into `patterns.md`.
- **Hotfixes.** What broke, and the mechanism behind it.
- **A new or sharpened entry is run at once** against the pull requests that are merged and not yet released. This is the last look before production.
