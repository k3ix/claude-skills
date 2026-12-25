---
name: retro
description: Use only when the user runs /retro or asks for a retro in a chat opened for it. A weekly look at how the user and the agent worked, what reviewers flagged and what failed in production, and once a month whether the instructions themselves are still true. Never start it or suggest it in a working chat.
disable-model-invocation: true
---

# Retro

The goal is learning, not fixing. Bugs arrive anyway; what a retro adds is the pattern behind a mistake, written so that it is recognised before it is made again.

State lives in `$NOTES_DIR/retro/`: `metrics.md`, `patterns.md`, `runs/<date>.md`. This chat never touches code, branches or tickets. What it finds in a ticket goes out as a text for that
ticket's own chat.

## Parts, in this order

1. `chat.md` - how we worked: friction in the chats, fixed in the skills and memory.
2. `code.md` - what reviewers and QA said about the code.
3. `prod.md` - what failed in production.
4. `instructions.md` - whether the instructions are still true and agree with each other. In full once a month.

Read everything of the period, keep only what teaches. Noise gets one line in the run file. Most weeks most items teach nothing.

## Patterns, not rules

An entry of `patterns.md` teaches a mechanism, not "do B instead of A":

- **Why it breaks**: what goes wrong, under which condition.
- **How it looks in a diff.**
- **What to do instead.**
- **Seen in**, with the date last seen.

It stays small on purpose. An entry joins on its second sighting, or on its first when money or data was lost. One mechanism, one entry. At most 25: to add past that, merge two or drop
the weakest. Unseen for six months, it is archived.

## Rules go where they fire

A rule belongs in the step of the skill whose workflow it concerns, otherwise in memory. One that is written and still repeats moves up: memory -> a step in a skill -> a hook. One the user
contradicts is rewritten in every place it is written: grep the topic first.

A new step added to a skill gets a date and a test: after three uses, did it find anything? Nothing in all three means it goes.

## Apply

The user's own skills, memory and notes: edit and commit. Team files, shared plugins, settings and messages: proposals only, with the exact text.

## Report

In the chat, short: what is needed from the user, the metrics against last time, one line per lesson, then the proposals as a numbered list, one decision each.
