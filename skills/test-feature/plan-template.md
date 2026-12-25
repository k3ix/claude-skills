# <TICKET> - test run <date> (<env>)

<!-- TOP: this is what the user reads and approves. Keep it to one screen. -->

**Feature.** <one or two sentences: what changes for whom>

**Touched flows.** <numbered, one line each: the flow and the surface — endpoint / RPC / screen / event / migration>
1. …

**Regression around it.** <flows not in the diff that share the changed code; from the callers, the
notes and the written test cases of the area>
1. …

**How.** env <local | staging | production, read-only>; services <list>; frontends <list>; tools <curl, grpcurl, a browser,
published events, migrations up/down>.

**What I will create.** <numbered; every user, row, setting, flag; where; why; how removed>
| # | What | Where | Why | Removed by |
|---|---|---|---|---|
| 1 | | | | |

**Set up to test.** <services, seeds or sandboxes the hard flows need, with the cost>

**Cannot test.** <only what no environment can produce: what, why, what covers it instead — usually empty>

---

<!-- BELOW: my case list. Each case gets ✅ / ❌ with evidence as the run goes. -->

## Cases

### 1. <flow>
| Case | Expected | Evidence | Result |
|---|---|---|---|
| | | | |

## Findings
<!-- severity, what, repro, where in code, proposed fix -->

## Created and left behind
<!-- copy of "What I will create" with the cleanup state of each item -->
