# Ticket step: Architecture

The centre of the ticket. The expensive mistakes are made here, and they are made when the agent settles something quietly.

## What is always the user's

Never decided by the agent and reported afterwards, in any mode, under any heading:

- who calls whom: a new call or event between services, and its direction;
- a new service, table, queue, scheduled job, cache or alert that carries the feature;
- a condition on which data is deleted, moved, skipped or frozen;
- what happens on failure: retry, repair, a person, nobody;
- locks, order and idempotency where two things can happen at once.

The agent's: names, defaults, error codes, file layout, where a check lives. They go into `decisions-impl.md`.

## The hard problems, one per message

Pick the 1-3 problems where the design can really fail: two at once, lost on the way, too much at once, half done. One message each, up to about
1500 characters:

1. **A small scene that breaks**, with names and times: worker 1, worker 2, order 17, 10:00:00.
2. **The simple way** and what goes wrong with it.
3. **Two real options**, each with its price. Check an option against the code it replaces before offering it.
4. **The recommendation and why**, and what follows from it.

Nothing else goes into that message. It is not a quiz: never ask the user to guess.

## Two checks of the whole design

- **Call graph.** Draw every call and event the design adds next to the ones that exist. A new A to B where B already calls A is a cycle: turn
  it around, so that the service holding the knowledge drives and the owner of the data only acts.
- **Mechanism count.** List each check, table, job and alert with the failure it prevents. When one placement of the work makes several of them
  unnecessary, that placement wins. Each condition on data is listed with the requirement it comes from; one without a source is dropped or asked.

## Blind spots

Before the closing page, go over everything gathered as somebody who sees it for the first time: a goal nobody stated, a user nobody named, a
cheaper path, a case the blocks do not cover. Sort the questions:

- answered by the notes or the code: not asked;
- the agent's to decide: decided and written down;
- the user's, and the answer changes what gets built: all in one numbered message, each with a recommendation.

Nothing in the last pile is a good result, said in one line. It is not a reason to invent a question.

## The closing page

One message: the scheme with the calls drawn, one row's path through it, and a table **failure -> protection**. A line with "nobody" on the right
is a decision still open. Then, apart from it, one numbered list of what people will see (labels, columns, rules) with a default for each.

## Recording

`decisions.md` holds the decision, the rejected option and the user's own words with the date. A "yes" to a message that only mentioned the thing
is not a decision about it.
