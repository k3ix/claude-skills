---
name: ticket
description: Use when working on one of our own tickets from start to merge - starting it, resuming it, or asking what comes next ("take TICKET-123", "continue", "where did we stop"). Finds the step the ticket is on, runs the skill that owns the step, and stops where the user decides. Not for reviewing someone else's pull request.
---

# Ticket

One ticket, six steps, one picture. The picture (`picture.md` in the ticket's notes) is the feature as 4-7 blocks. It is made in the first
step, decided on in the second, and every later message about the ticket is told by the same blocks. The user's time goes into the
architecture and the final check. Documents, code and details are the agent's.

## Where are we

1. Open the ticket's notes (`task-notes`), or create them. Read `README.md`, `picture.md` and `state.md`, never the whole journal.
2. The `Status:` line reads `<Step> - <what is next inside it>`. No such line: start with Picture.
3. Check the line against the live state: branch, commits, open pull request, tracker status. The live state wins; fix the line.
4. Tell the user in this order: the step, what the feature is for in one sentence, the scheme with "we are here" on the block in work, what is
   decided, what waits for them.

At every step boundary update the `Status:` line and commit the notes, so that the chat can be cleared at any moment.

## Steps

| Step | What happens | Skill, file | Ends with | Stops for the user |
|---|---|---|---|---|
| **Picture** | gather silently, then tell the area and the request as blocks | `discover`, `understand` | one message, `picture.md` | which block to open |
| **Architecture** | the 1-3 hard problems, failures and protections, blind spots | `architecture.md` | the closing page, `decisions.md` | every hard problem |
| **Plan** | spec, its review, plan in batches | `review-spec` | spec and plan | only what changed a block |
| **Build** | batches one after another, each with its tests | `build.md` | code, `decisions-impl.md` | only what changes a block or a decision |
| **Check** | known patterns, self-review, AI review, manual run | `check.md`, `deep-review`, `test-feature` | a report by blocks | the findings |
| **Ship** | pull request ready, merge, verification, handover | `ship.md` | merged, notes archived | texts for other people, the merge |

Read a file when its step begins, not at the start.

## Autonomy follows risk

When a ticket starts, propose one mode in one line. Two questions decide it: if this is wrong, does somebody lose money, data or access; and
can it be rolled back in minutes by deploying the old version?

- **Step by step**, when a mistake costs money, data or access, or cannot simply be rolled back: money movement, a migration that changes or
  deletes rows, a contract that removes something, behaviour the ticket leaves open. Stop where the table says.
- **Up to review**, when neither holds: a new nullable column, an added optional field, a screen, a read. Send the picture and run to the end
  of Check without stopping, then report the decisions made.

In both modes the user still decides everything `architecture.md` lists as always theirs, any text that other people will read, and the merge.

## Bug tickets

Architecture and Plan become:

1. **One red command first.** A test or request that drives the real path and fails on exactly the reported symptom. No hypotheses before it
   exists. If none can be built, say what was tried and what access would make one.
2. **3-5 ranked hypotheses**, each with the observation that would prove or kill it, shown to the user before probing.
3. **One variable at a time.** Every debug log carries one tag, removed before Check.
4. The fix lands with a test that fails without it.

## Small changes

The picture is three sentences, Architecture is one line saying there is no hard problem, the batch list stays in the chat. Everything else stays.
