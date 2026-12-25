---
name: review-spec
description: Use when a spec, design document or implementation plan is ready and no code is written from it yet, or when one that was reviewed earlier has been edited. Finds the decisions the document leaves open, the bad days it does not mention and the parts nobody asked for. Not for shaping a rough idea and not for reviewing code. Takes the path of the document, and optionally the commit of the last review.
---

# Reviewing a spec

A spec reads well long before it is complete. Fluent prose about behaviour hides the questions nobody answered, and each of them is answered later by whoever writes the code, alone and
without noticing. So judge a spec by **what it settles**, not by how it reads.

It can miss in three directions, and the remedies are opposite: something is **open** that must be settled, something is **written down** that belongs to the implementer, or something is
**being built** that nobody asked for.

## How it runs

You coordinate. Do not review the document yourself: one reader with everything in view talks itself into a long list and cannot cut it.

1. **Four readers, in one message**, on a mid-size model. Each gets the document's path, the repository, the path of the recorded decisions and *one* section of [questions.md](questions.md). None
   sees the others. A document that exists only as text is saved to a file first.
2. **One checker per reader that found something**, on a mid-size model, told to disprove.
3. **One editor**, on the strongest model, who reads the document, the findings and the checks, throws most of it away and writes the answer.

Everything goes through files in one temporary directory. Agents reply with paths, never with content, so nothing is retyped on the way.

No subagents available: do the four sections one after another yourself, and say in the first line of the answer that it is a single-reader review, which is weaker.

### What a reader writes

    ## <the problem in one line>
    Document: <section>, "<the sentence it rests on, quoted exactly>"
    Code: <path:line and symbol, for every claim about the code>
    What happens: <the document is built exactly as written and nobody notices: the concrete scene>
    Costs: money | data | a live caller | wrong behaviour | a wrong guess | rework | the document
    Known from: read | inferred | not checked

Readers report doubts too. The next step weeds them out, so a real problem held back is dearer than a weak one written down. "It is missing" always says where they looked. Two answers with
one cause are one finding. A section that does not apply to this document is answered with the fact that makes it so: "no schema change", not "nothing to say".

### What a checker does

For each finding, look for what makes it untrue:

- the document answers it elsewhere: quote the passage;
- the code already prevents the scene: `path:line`;
- the owner decided it, and the decision is on record (below);
- it is true and settling it would change nothing: the same owner, contract, migration and order of delivery.

**What counts as a recorded decision**: the owner's name, date or own words, or a risk they say they accept, in the document or in the decisions given to you. A plain sentence of the document is not one. "No queue library" is what the
author proposes, and that is exactly what is under review. A choice given without a reason, next to a design that rebuilds what the rejected option gives for free, stands: another choice there is another build.

A finding with a true half and a false half is split, and the true half goes on.

The verdict is **stands**, **falls** or **unclear**, with one or two sentences of evidence. A finding about the document itself stands only when it names what to cut and what remains.

### What the editor does

Mostly discards. Somebody asked to find a fault finds one, and four readers find four.

- What fell is gone, unless it fell to "already decided" without a recorded decision: then judge it yourself. What stands is still read against the document: a quote can be out of context.
- Findings are merged by cause and ordered by what they change in the build. A finding that would remove a whole mechanism comes before the defects inside that mechanism: they go with it.
- **A small change** (no migration, table, call or route added) gets at most three findings. Any other, at most ten. None is a common and useful answer.
- A decision its owner has recorded is not argued again. Two things about it may still block: a consequence it leaves unanswered, and a reason that the code shows to be false.

## What blocks

Assume that nobody catches it later.

| If it ships as written | |
|---|---|
| money or data is lost, doubled or wrong | blocks |
| something that works today breaks, during the rollout or after it | blocks |
| a screen, message or report tells people something untrue | blocks |
| two sensible developers would build it differently, and one of them wrongly | blocks |
| it runs, and somebody pays for it with rework | worth knowing |
| nothing but the text suffers | worth knowing; it blocks when a section would lead its reader to the wrong build |

A contract with a question still open always blocks. A problem whose scene cannot be told is not a finding.

## The answer

Prose, not a grid. The four sections are how the document is read, not the shape of the reply.

- One paragraph per blocking finding, at most three sentences, the most expensive first: what is open or wrong, where, and what happens if nobody settles it. When only the owner can answer, add the options and a
  recommendation.
- **Worth knowing**: at most five lines, no arguments. Left out when empty.
- **The verdict**, and it binds: `ready`, or `not ready: <what to settle first>`. There is no "approved with comments".
- The commit that was reviewed, so that the next review can start from it.

A good document gets a short review:

> Ready. The importer owns the lookup, the client stays a thin transport, and the corrected branch is named together with the job that has been failing on it. It has no ownership table and no list of
> deletions, and it needs neither.

If every paragraph has a complaint, the review has stopped telling the reader what matters.

## When the document has changed

With the commit of the last review, only the difference is reviewed: `git diff <commit>..HEAD -- <path>`. In scope are the changed passages **and the untouched ones that no longer agree with them**: when the owner
of a rule changes, the order of release, the tests and the other callers often still describe the previous one. Everything else was reviewed already.

Up to about 40 changed lines, one reader takes all four sections and one checker follows. An empty difference is the whole review: unchanged. If git does not know the commit, review everything and say why.

## Thoughts that mean the review is not done

| Thought | Answer |
|---|---|
| "It is thorough, it reads well" | Text says nothing about decisions. Which are made? |
| "It has a lot of detail" | Detail below the line of decisions is the easiest to write and the first to go stale. |
| "That is an implementation detail" | Where it lives, what it is called and what it promises are the expensive ones to change. |
| "We will settle that in code review" | By then it is built. That is rewriting, not settling. |
| "Existing users are not affected" | Who calls it today, with what, and what do they get afterwards? |
| "The open questions are minor" | Read what they block. |
| "The author knows the system" | It will get decided. The question is whether anybody agreed first. |
