# Claude Code skills for engineering work

The skills I use every day to build backend and full-stack features with Claude Code. They cover a ticket from the first question to the merge, reviewing code that AI wrote, testing for real, and a
weekly retro in which the setup finds and fixes its own mistakes.

This is a cleaned-up, generic edition of a private set I use with a large TypeScript codebase.

## The problem they solve

An agent writes code faster than a person can read it. Then three things go wrong:

1. **The person loses the picture.** They approve text they have not read, and the architecture is decided by nobody.
2. **"Done" means "the tests are green".** The tests ran against mocks, and the first real request fails.
3. **The same mistakes come back.** Instructions pile up, contradict each other and quietly go stale.

## How it fits together

    discover -> understand -> architecture -> plan -> build -> check -> ship
                    |               |           |                |
               picture.md     decisions.md  review-spec     deep-review
                                                            test-feature

    task-notes   keeps the state of every step outside the chat
    review-pr    the same method for somebody else's change
    retro        what went wrong -> back into the skills and patterns

| Skill | What it does |
|---|---|
| [ticket](skills/ticket/SKILL.md) | Six steps from request to merge. The human owns the architecture, the agent owns the rest. How often it stops depends on risk: can this lose money, data or access, and can it be rolled back in minutes? |
| [discover](skills/discover/SKILL.md) | Collects what already exists before anybody designs anything. |
| [understand](skills/understand/SKILL.md) | Explains a system in 4-7 blocks, each "problem -> solution", then goes deep where asked. |
| [review-spec](skills/review-spec/SKILL.md) | Reads a spec before any code exists, as the owner of the system, the person on call and the builder. |
| [review-pr](skills/review-pr/SKILL.md) | Top-down review for AI-written code: design and placement first, lines last. |
| [deep-review](skills/deep-review/SKILL.md) | The thorough pass: two independent readers, a third that tries to disprove every finding, and a ledger so a rejected one is not raised again. |
| [test-feature](skills/test-feature/SKILL.md) | Tests over the wire with scripted cases and database read-backs. Ships with [load-guard.sh](skills/test-feature/load-guard.sh). |
| [task-notes](skills/task-notes/SKILL.md) | Keeps the state of a task in files, so a chat can be cleared at any step. |
| [retro](skills/retro/SKILL.md) | Measures the collaboration, learns patterns from reviews and incidents, audits its own instructions. |

## Ideas worth stealing

- **Decisions that are never the agent's.** A short list (who calls whom, what happens on failure, on which condition data is deleted) that it may not settle quietly and report afterwards.
- **"Ok" to a long message is not a review.** The retro counts approvals given right after a long reply. Decisions therefore go out as a numbered list, one per item.
- **Patterns, not rules.** A lesson is stored as a mechanism and how it looks in a diff, at most 25 of them, and expires when it stops occurring.
- **Every rule has a place where it fires.** One that keeps being broken moves up: memory, then a step in a skill, then a hook.
- **Instructions rot.** `audit.py` finds memories nobody reads, files that no longer exist and plugins that are never called.
- **The laptop is a workplace.** `load-guard.sh` runs heavy work under a hard memory and CPU limit and pauses it when a call starts.

## Did it help?

Numbers from my own chats, computed by `retro/stats.py`. One person, regex counts: read them as a trend. The retro started on 5 November 2026.

| | Six weeks before (21 Sep - 1 Nov) | Latest three (7 - 23 Dec) |
|---|---|---|
| Replies over 3000 characters | 10-20% per week | 4-11% |
| Quick approvals that followed a long reply | 43-71% | 33-43% |
| Times I had to ask for notes to be written | 4-21 per week | 0-6 |

What it did not fix: I still say "I don't understand" about as often as before. The cause moved, from code names in the first sentence to features explained too late.

## Install

Copy the skills you want:

    git clone https://github.com/k3ix/claude-skills
    cp -r claude-skills/skills/* ~/.claude/skills/

Set `NOTES_DIR` to a private git repository for the notes, for example in `~/.claude/settings.json`:

    { "env": { "NOTES_DIR": "/home/you/notes" } }

`load-guard.sh` needs Linux with systemd user services; Docker and `pactl` are optional. The retro scripts need Python 3.9+ and only read local transcripts: nothing leaves your machine.

## License

[MIT](LICENSE). `deep-review` and `review-spec` build on open work by Anthropic and Jesse Vincent: see [NOTICE.md](NOTICE.md).
