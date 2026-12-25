---
name: review-pr
description: Use when reviewing a pull request, a branch, or a feature spanning several repositories. Tells the change as a picture in blocks, walks it with the user block by block, verifies every finding against the code, and lands everything as one pending review for the user to submit.
---

# Reviewing a pull request

Written for a time when most code is written by AI. Its defects move from lines to structure: a second mechanism for something that exists, logic in the wrong
module, a wrapper over one call. Reading line by line misses them and tires the reviewer. A top-down look catches them.

The order is fixed: **the picture, the blocks one by one, the author's decisions, then the hard review.** Never open with findings or files.

## Before the first message

- Check the branch out into its own worktree, so the user's editor stays where it was and links open in the IDE.
- Read the ticket and its acceptance criteria, the spec if there is one, and the whole diff with the code around it. For a large change, one subagent per block.
- Do not run the tests: CI did.
- Write findings down while reading, numbered, each with `file:line` and how it was checked. The walk takes many messages.

## The picture

In the form of `understand`, plus:

- the blocks are the blocks of the system, never the files or the sections of the diff;
- each block the change touches says **was -> now**;
- a block built for a rare case first says how the normal case goes;
- when a sibling path already does the same thing, one sentence says what is reused and what differs.

If the reader has never worked with the mechanism being repaired, explain the mechanism before the change.

## The blocks, one per message

1. What changed, on the same small example.
2. Why the code sits here: which file owns this decision, and why not its neighbour.
3. What to open: one or two files, each with one sentence on which failure it guards.
4. Remarks on this block, or "none".

## The author's decisions

The 1-3 places where the design can really fail, one message each: the scene, the simple way and what breaks in it, what the author chose, the alternative
with its price, and an opinion with the reason. These are never settled inside a list of findings.

## The lens

1. **Design.** Which concept was added, and does it already exist under another name? Who decides, and in how many places? What does a new column mean on every path:
   nullable by meaning or by convenience? Rollout compatibility, reversible migration, old data.
2. **Placement.** One file, one responsibility. Two unrelated sets of imports show two files glued together. Logic about X lives in X.
3. **Shape.** Reinvented infrastructure, near-duplicate functions, two methods where one would do, an abstract base with a single child, names that do not say what the
   thing is, one term per concept across the interface, the services and the database.

## The hard review

Run `deep-review` on the change: independent readers, a separate check of every finding, and a ledger for the next round. Look at every screen the change touches,
before and after, with real data: a one-line formatter change can break a table that every test passes.

Out of scope: code the change does not touch, and remarks of other bots.

## Presenting a finding

Understood on the first read, not the second:

1. what this is about: the endpoint, the table, who calls it;
2. how it was;
3. what the change does;
4. where the problem is, step by step, with a real value;
5. the visible consequence;
6. one concrete suggestion.

Close the list with a recommended verdict and one line on why. Something that can leave a user or money stuck with only a manual way out means "request changes",
however urgent the change is.

The user's own findings are **input to verify**, not items to agree with. When one is wrong, say so and show why.

## Landing it

- One pending review, every point as an inline comment on its line. The body is a short summary.
- Include what was checked and turned out correct. It stops a clean area from reading as unreviewed.
- The user gives the verdict; only then submit.

## Re-review

`deep-review` reads only what changed and keeps the earlier answers. Check that every finding is fixed, answered, or gone because the code moved. Verify that a fix fixes it, including the consequences asserted earlier. Say which ones remain.
