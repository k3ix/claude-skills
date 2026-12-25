# Retro part: how we worked

## Measure

1. `python3 extract.py <since> msgs.json` - the user's own messages from every transcript since then, with the length and tail of the reply before each.
2. `python3 stats.py msgs.json corrections.txt` - one metrics row per week, and the candidate corrections. Words to look for are in `patterns.json`; put your own language there.

A metric that an earlier retro targeted and that did not move means the fix did not work. That is a finding of its own.

## Find what went wrong

Hand `corrections.txt` to one subagent. The entries were picked by a broad regex, so it first drops the false ones. It reports what the *agent* keeps doing wrong, ranked by count, with two or
three verbatim quotes each and what the agent did just before, and lists every instruction the user gave twice or more.

Verify each theme's quotes against the dump. Read the interrupts yourself: the message after one says why.

## Metrics worth watching

| Metric | What it shows | Good direction |
|---|---|---|
| `interrupts` | the user stopped the agent mid-action | down |
| `replies_over_3000_pct` | walls of text | down |
| `quick_yes_after_long_pct` | "ok" to a reply too long to have been read: approval without review | down |
| `numbered_answers` | decisions answered one by one | up |
| `re_asked` | "I already told you" | down |
| `not_understood` | an explanation that failed | down |

They are regex counts: read the trend, not the number.
