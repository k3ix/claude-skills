# Retro part: what failed in production

Not to fix anything: to learn which way of writing code produced the failure. Read-only throughout.

Read the incidents, escalations, hotfixes and new error groups of the period, and which changes shipped in it. For each failure:

1. Is it worth learning from? A provider outage, a wrong alert, a known recurring one gets one line.
2. Find the cause far enough to name the mechanism. Not "a bug in X" but what in the way it was written let it happen: a side effect before the state it depends on, a cache with no eviction, a
   retry without an idempotency key, a query that is fine on test volume.
3. Which step should have caught it: a pattern that was there and missed, one that was not there, a regression check, a check on release day.
