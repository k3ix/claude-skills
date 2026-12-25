# Retro part: are the instructions still true

The chat part learns from corrections, so it sees only a rule that hurt somebody this week. A rule that quietly went stale, a second copy that says the opposite, a plugin nobody calls: nobody
complains about those. They just make the agent pick at random.

**When:** the first retro of a month, after a new model version, or when the user asks.

1. **Facts.** `python3 audit.py --memory <dir> --skills <dir> --repo <checkout> [--repo ...]`: what loads in every chat and how big it is, memories outside the index, links and files that do not
   exist, calls per plugin, server and skill.
2. **Contradictions and copies.** Read the global instructions, the memories about how to work, and the skills side by side by topic. One rule in one place. The user's newest word wins; two
   that were said for different cases become one rule with its cases.
3. **Against the code.** A route, a command, a class or a flag named by an instruction is checked on the main branch. Where the user and the team's rules differ, it is a question, not a silent choice.
4. **Notes about a project** whose date has passed: check the live state, then delete.
5. **After a new model version**, read the vendor's prompting page. A rule goes only when it names a behaviour the page says is gone, and the user agrees. A new model alone is not a reason.

Back up memory before deleting or merging. Stale facts and dead links are fixed at once. What changes behaviour goes to the user as a numbered list.
