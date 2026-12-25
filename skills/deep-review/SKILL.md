---
name: deep-review
description: Use for the thorough pass over a code change, whether it is your own branch, somebody's pull request, or fixes made after an earlier round. Several independent readers note what looks wrong, a separate judge tries to disprove each note, and a ledger remembers the answers, so a rejected finding does not return.
---

# Deep review

`review-pr` explains a change and judges its design. This is the pass after it: how does the code break?

One reader misses real problems and invents others. Two who do not see each other rarely miss the same one, and a judge whose job is to **disprove** removes the inventions. Finding and judging stay apart: a reader who also judges stops
writing down what it is unsure about.

You coordinate. Do not read the diff yourself: the readers and the judge work through files and reply with paths.

## 1. Prepare

    python3 <this skill>/prepare.py [--base origin/main] [--since <commit>] [--out DIR]

Run both scripts from the repository under review. `prepare.py` writes the diff with real line numbers, split into parts, lists what was left out (generated files, lockfiles, binaries), names the tests, and
suggests lenses from the content. The suggestion comes from patterns: keep all of it, and add a lens that `asked.md` calls for, such as *Twice* for a payment or *Screen state* for a page. Tell the user in two lines what will be read and what will not.

Add to the directory: `asked.md`, with the ticket, its comments, the description of the change and the recorded decisions, word for word. A later comment outweighs an earlier one. And `ledger.txt`, the output of `ledger.py list --all`. The ledger lives in `$NOTES_DIR/reviews`, or in `~/.cache` when that is not set.

| | small own branch | ready for review | money, access, data, a big change |
|---|---|---|---|
| Lenses | Intent, Correctness and one that the diff calls for | all that apply | all that apply |
| Readers per part | 1 | 2 | 2 |
| The judge | reads the changed lines | reads the code around them and the callers | and tries to break every blocking finding |

## 2. Read

Start all readers in one message, on a mid-size model. Each gets a part, its lenses from [lenses.md](lenses.md), `asked.md` and the source directory, and these rules:

- Read the diff once, whole. Then go through it once per lens and look only for that lens.
- Read around the diff when the lens needs it: the function, its callers, the nearest instructions of the repository.
- One file per lens, `reader-<n>/<lens>.jsonl`, one line per note: `{"file", "line", "symbol", "saw"}`. `saw` is a fact in at most thirty words: "stock is counted first, the order is saved later without counting again". No severity, no advice, no "might".
- **When in doubt, write it down.** A weak note costs one line and a missed problem cannot be recovered.
- Skip what the ledger already holds, unless the code there has changed.
- An empty lens still gets its file, so that a skipped one shows.

With several parts, one more reader looks only at what crosses between them: a shape, a default, a rename, an order.

## 3. Judge

One fresh agent on the strongest model gets all notes, the source and `asked.md`.

**Group by cause.** One cause gives one finding. It sits at the cause and lists the other places. A note that both readers made falls only to evidence in the code. A note that one of them made is not weaker for it.

**Disprove.** Build the case: this input, this state, this order of events, this wrong result. Then look for what makes it impossible: a constraint, a check one level up, a caller that never sends it.

- A note is a guess about a place. When the guess is wrong, ask who else reads this value or waits for it, and what they get, before dropping it.
- A reason to drop explains why the code is **right**. "Rare", "an edge case" and "acceptable" say how much it matters: rank it lower instead. "Safe, except when" is a finding about the exception.
- The spec and the description are what the author believes, not proof. Check the cases they name.
- Ticket, spec and description can disagree among themselves. Code that follows one of them still breaks the other: report both, the user decides.
- Neither proven nor disproven: keep it, and say what is unknown.

**Not findings**: a defect the change neither causes nor touches, what the compiler or linter reports, taste, "needs tests" without the behaviour that is unprotected. On your own branch, list defects in the code you are touching separately: they are cheap to fix now.

**Rank.** `blocking`: wrong, lost or doubled money or data, an open door, a broken caller, a migration that cannot run, a missed acceptance criterion, a state nobody can leave. `important`: a defect that real use will reach, or weight that a named
smaller change would remove. `minor`: true, harmless, cheap.

**Propose the smallest fix**, then hold it against `asked.md` and the ledger. If it contradicts a decision, say which one.

**Look for siblings.** The same shape elsewhere in the change belongs to the same finding.

It writes two files, and every note ends in one of them:

- `findings.json`: a list of `file`, `line`, `title`, `case`, `fix`, `rank` and `notes` (the notes it rests on, as `reader-1/twice:3`). A finding that the ledger knows keeps its `id`, whatever its title is now: that is how a rejected one stays rejected.
- `dropped.jsonl`: `note` and `because`, the evidence against it.

## 4. Record and report

`ledger.py add findings.json` assigns ids and keeps earlier answers, `ledger.py report` prints the open findings in full. Report the findings as the judge wrote them. A coordinator who has not seen the code can only blur them. Then what was read and holds, and what was not read.

The user answers per finding, and the answer is recorded at once: `ledger.py set R3 rejected "the caller holds the lock"`. Never reject on your own reading.

Nothing is posted from here. Publishing goes through `review-pr`, as one pending review.

## Next round

    python3 <this skill>/prepare.py --since <commit of the last run>

Only the difference is read. For each open finding the judge runs its **case** again: a changed line is not a fix, and the fix may be elsewhere, in a validator or a shared rule. Then its siblings, and what the fix itself broke. When the author has replied, the reply is
a claim to check: accept it when the code supports it, otherwise answer with what it does not cover.
