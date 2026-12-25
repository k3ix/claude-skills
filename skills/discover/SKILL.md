---
name: discover
description: Use when a ticket is about to be started and no design exists yet - before a spec and before any code. Also when the user asks what a ticket wants or what already exists. Gathers silently into the notes; what the user reads is the picture (understand).
---

# Discover

Produce the page the work starts from: **what is asked, what already exists, what is unclear.** It feeds `understand`. It is not a design.

Without this step the design asks "what is there?" instead of "what do we decide?", and the feature reinvents something the system already has.

## Gather

In this order, and stop as soon as every section of the brief can be filled. Budget: about 40 tool calls. Past that, write the brief with what is known
and put the gaps under open questions.

1. **Ticket**, its parent, comments, linked documents.
2. **Notes** of this ticket and its neighbours. Start from what earlier tickets learned, and verify it against the code.
3. **Concept and owner.** Which module owns the area, and under which name the code already knows the thing. Grep the term and its synonyms.
4. **How it works today.** One path per flow, from the client to the table. Read windows around the hits, never whole files.
5. **Who else touches it.** The first path found is rarely the only one: grep every reader and writer of the table, method, setting and cache key. Then who
   consumes the data: screens, reports, exports, other services.
6. **Reusable pieces** and an existing feature of the same shape.
7. **Facts from data**, only when a fact changes a question. One read-only query, never on production unless asked.
8. **Traps** already known for the area.

## The brief

`discovery.md` in the ticket's notes, about 60 lines. If it is longer, it contains design.

- **What is asked**: the problem in one sentence, the acceptance criteria as written.
- **What already exists**: thing, where it lives, whether it is used today.
- **How it works today**: one hop per line, at most one `file:line` per line.
- **Who consumes the data.**
- **Reusable.**
- **Open questions**, split into "needs a person" and "decided during design", each with the fact that bears on it.
- **Traps.**

## Common mistakes

| Mistake | Instead |
|---|---|
| The brief proposes "option A (recommended)" | List the question and the fact. Options belong to Architecture. |
| A list of files to change | That is the plan. |
| Answering the ticket's open questions | List them with the bearing fact. |
| Reading whole services to be thorough | Grep, read the window, stop when the section is filled. |
| The brief pasted into the chat | The user gets the picture; the brief stays in the notes. |
