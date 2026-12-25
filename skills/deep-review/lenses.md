# Lenses

Each lens is a way code fails. Intent and Correctness always; the others when the diff calls for them. A reader takes one at a time.

## Intent
Does it do what was asked, and nothing against an earlier decision?
- List every requirement, acceptance criterion and decision, and each statement the description makes about the code. Find the code for each.
- A requirement with no code; a statement the code does not keep; behaviour nobody asked for; two sources that disagree. Name the source.
- Split work: what does this change need from another one, and does that one provide it under the same name and meaning?

## Correctness
Which input gives a wrong result?
- Inverted or joined conditions, boundaries, zero, empty, negative, absent.
- A default that hides a missing value. A result computed and not used. A copied branch that still names the old thing.
- An early return that skips what must still run: an event, a cleanup, a record.
- Time: a zone assumed, an inclusive end, two reads of the clock around one limit.

## Half done
It stops between two steps. What is left?
- Two writes that only make sense together, committed apart. A message sent before the commit, or lost after it.
- A state that no job, retry or person picks up again.
- A batch reported as done when one item failed, or thrown away because one did.
- State held only in memory or in a cache.

## Twice
The same request, message or job arrives again.
- No key, a key created during the attempt, a key without the brand, user or type it belongs to.
- A repeat that is answered differently from the first time.
- An undo that returns something else than the original took: another amount, currency, rate, or without the extras.
- A late message that moves a finished record back.

## At once
Two run together, or one runs late.
- Read, decide, write without a lock or a condition in the write. A write that trusts a check made before its transaction began.
- Look, then create. Create on first use. A cache that two callers miss together.
- Locks taken in different orders, without an expiry, or on a row that many other flows need.
- A job that every instance runs, or that overlaps its own last run. Order assumed between messages.
- A promise nobody awaits. Work started in parallel without a bound.

## Across services
One side commits and the other does not.
- A remote call inside a local transaction: nothing undoes it, and the locks wait for the network.
- A new call between parts: does the other one already call back, directly or through a third? Could the message that is already sent carry the data?
- A missing timeout. A neighbour that is down and takes this request with it.

## Transient or final
Is a temporary failure stored as an answer?
- A timeout recorded as "failed", an unknown result treated as "no".
- An error caught, logged and continued from, or replaced by a default. A catch wider than the failure it expects.
- A code that makes the caller retry what cannot succeed, or give up on what can.
- A retry without a limit or a pause.

## Callers
Who relied on what changed?
- Search every repository for each changed function, field, value, route and event. Name the caller.
- A stricter check, a new required field, a removed value, another default or error code. Read what callers really send: an empty string, a zero.
- A new value that reaches a switch or map written before it.
- Messages and rows of the old shape that are still waiting to be read.
- Tests stay green here, because they run against a stand-in.

## Access
Who may do this, and where is it checked?
- An entrance without the guard its neighbours have. A check only at the edge, while the inside is reachable another way.
- An id from the request used without asking whether it belongs to the caller. A query without the tenant filter the others have.
- A public action worth repeating a thousand times: sign-in, codes, registration.

## Input as code
Can a value from outside be executed?
- Queries, shell commands, paths, patterns, templates and outgoing addresses built from input, including column names and sort orders.
- Content shown as markup, links with an unchecked scheme. Text written by staff counts as outside.
- A new field without a type, a length or a bound that later code trusts.

## Migrations
Does it survive production: that size, that traffic, those old rows?
- A lock or rewrite of a big table. A backfill in one statement. A constraint that old rows violate.
- Code of this change that still uses what is dropped, and old instances that write while it runs.
- A half-applied state after a failure, and a way back that does not restore.
- A backfill that touches "last changed" and wakes everything that watches it.

## Real data, real size
What does production hold that tests do not?
- Rows from before the column existed, from removed features, with an empty currency or owner.
- A query per item, a filter or sort without an index, a list or an `IN` without a bound, paging without a stable order, whole rows where a count would do.

## Exact numbers
- Binary floats for money. Rounding twice, or at a different step than the neighbour. Two currencies or units added.
- A count of distinct things that is summed after grouping.
- Two arguments of one type that can trade places.

## Copies
Which copy of this rule or value goes stale?
- New code that repeats an existing helper, type or query: search by what it does and by a rare literal. A rule restated instead of imported.
- A cache that no write evicts, or whose key misses something the value depends on.
- A comment, document or alert that describes the old behaviour.
- Not a copy: similar code that would change for different reasons.

## Place and weight
Is it where it belongs, and is it the least that does the job?
- A rule decided in the transport, the client or the caller instead of by the owner of the data.
- A setting, parameter or layer with one use; an abstraction with one implementation; a table, queue or service for data that already has a home.
- A file or function with a second reason to change. A name that does not say what the thing is.
- Say what could be removed.

## Screen state
Is what the user sees true right now?
- A late answer over a newer one. A second click. A form that stays locked after an error.
- State that survives a sign-out, a switch of account or a change of page. A listener that is never removed.
- No picture for loading, empty and failed. An error that leaves old data looking current.
- The real request, with its default filters: `?only=false` read as true.

## Secrets and signals
- A token, document or whole request in a log line, an error or a response.
- A failure that nobody would notice. A log line that does not say which order, user or job it is about. A metric that assumes one instance.
- A process told to stop in the middle: what is drained, in which order?

## Tests
Would they fail if the code were wrong?
- A new branch or error path without one. A fix without a test that fails before it.
- An assertion on the stand-in's own answer. The code under test replaced by a stand-in. Expectations loosened to pass.
- Risky logic tested on the happy path only: no boundary, no repeat, no second one at the same time.
- Dependence on the clock, the order or a shared row.
