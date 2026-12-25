---
name: test-feature
description: Use when asked to manually test a feature, a branch or a pull request end to end, or to retest a fix. Not for code review and not for running the unit tests that CI already runs.
---

# Testing a feature

A flow that was not exercised is a bug somebody finds later, so every touched flow is tested for real, end to end, before anything is said to work. "Not tested" is
not an outcome of a run: it is either tested, or agreed in the plan before the run starts.

## 1. Recon

- The whole diff, the ticket and its acceptance criteria.
- Every place the change reaches: callers of each changed function, other paths through shared code, consumers of a changed event or field, every screen that reads
  it. This is the regression scope.
- Written test cases are a reference for what to cover, never a script. The case list is built from the code.

## 2. Plan, then stop

Fill `plan-template.md` and show its top part. It names the touched flows, the regression around them, and **everything the run will create**, with how it is removed. Wait for
a yes.

A flow that needs a service, a sandbox or a flag goes in as "set up X to test Y" with the cost. "Cannot test" is only for what no environment can produce.

## 3. Run

- **Cases are scripts, not hand-driven calls.** Each group is one script: every request, every database read-back and its expected value, ending in a PASS/FAIL table. A case
  driven call by call costs a model turn per step; a script runs in seconds, and a retest is the same script again.
- **Over the wire only**: HTTP, gRPC, a real browser, real events. Never a service method called from a script, never a row inserted instead of the flow that makes it.
- **Each case**: request -> response -> rows read back. Boundaries exactly at, just under and just over; zero; the same request twice; two at once where money or a lock is
  involved; the error path and its code.
- **A check that something is absent** also asserts that the place it reads holds what it should. An empty log passes every "not in the log".
- **A screen that holds state gets its own browser cases.** API checks do not see what a page keeps in memory: the same action twice in a row, the connection cut and back, the
  first request failing, a second tab, logout while a request is running, every field emptied and saved.
- **Replay the request the screen really sends**, copied from the browser, with its default filters. A list with a filter is checked with a row the filter should hide.
- **A race, or a fix a wire case may not hit, runs once against the old code too.** Green there as well means the case proves nothing about the fix: say so.
- Save the state of every setting before the first write, once. A rerun after a crash restores from that file, never from what it reads at its own start.

## The machine is somebody's workplace

Everything heavy starts through `load-guard.sh run <cmd>`. It puts the work under a hard memory and CPU limit, refuses to start when memory is short or the user is on a call
(a microphone in use), pauses all of it when a call starts, and stops it before the machine runs out. Exit code 75 means "not now": wait, never go around it.

## 4. Report

The plan file becomes the report: every case with its evidence. In the chat: what was covered, then each finding with a grade.

- **blocker**: money or data wrong, a main flow broken, an acceptance criterion failed;
- **major**: a secondary flow broken, a 500 where a clear 4xx belongs;
- **minor**: copy, display, a rare edge with a workaround.

Remove what the plan listed as created, and say what was removed.

## Red flags

| Thought | Reality |
|---|---|
| "This flow needs another service, I'll mock it" | Set it up. |
| "No time, it ships tomorrow" | Time changes the order, never the coverage. |
| "Seed the row and call the handler directly" | That tests the seed. |
| "CI passed" | CI mocked the wire. This run exists for the wire. |
| "Only the changed lines" | Every caller of a changed function is in scope. |
