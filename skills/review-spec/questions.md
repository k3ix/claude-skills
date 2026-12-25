# Four readers, four sets of questions

A reader gets one section. The examples show the difference between a sentence that describes and one that decides.

## 1. The owner of the system: where does it live, and does it exist already?

- **An owner for every new capability.** The part that owns the rule owns the code, not the part that happens to see the request. A gateway, a mailer or a queue consumer carries; it does not decide.
  - describes: "A reminder is sent three days before the trial ends."
  - decides: "Billing owns the reminder, because it holds the trial. The mailer gets an address and a body. If the mailer watched trials, it would have to learn about every plan."
- **New links between parts.** Draw each new call or event beside the existing ones. A new call to something that already calls back is a cycle: turn it around, or carry the data in a message that is already sent.
- **What does this job today?** Search by the job, not by the name. Building a second one needs a reason: the existing one sits across a boundary that must stay, or its shape cannot carry the case. "Cleaner to start fresh" is not
  one. The dear cases are infrastructure: a queue, scheduler, lock, cache, limiter or retry loop written by hand next to one that has run in production for years.
- **Count the mechanisms.** List each queue, lock, table, job, cache, fallback and operator command that the design adds, with the failure it prevents. Which of them exist only because of another one on the list? Would one different choice make
  several unnecessary? Then that choice is the finding.
- **Extending needs a list.** "The existing endpoints are extended" settles nothing until each endpoint, field and value is marked kept, changed or deleted. A deletion shows that its callers were searched for in every repository that
  could hold one, and whether that caller is itself still used.
- **A fallback is a second implementation.** "Read from the previous store when the new one is empty" keeps two live paths, and nobody sees the silent one fail. Which one is the truth, what retires the other, and how does anybody
  notice that the fallback is serving?
- **Nothing for later.** Each field, setting, abstraction and guard has a use on the day it ships. A field in a contract is kept for as long as somebody reads it.
- **An absence praised as a benefit** ("no new dependency", "no extra table") hides the option that was rejected. Write down what it would have given, and mark each part that the design now builds by hand.

## 2. The other team: could they build against this without asking?

- **Contracts by name.** For each call and message: the fields a caller must know, which are required, what an absent one means, which errors come back. "A suitable field will be added" gets named three times in code review.
- **Settings.** The exact key, the default, the scope, and what happens when it is unset.
  - describes: "Exports are limited."
  - decides: "`export_rows_max`, per workspace, 50,000 by default. Unset means the default, never unlimited."
- **Schema.** Every table and column with its type, whether it may be empty and what empty means, and its indexes and constraints. What do the existing rows get, and what does each reader of the table make of them? A column left optional
  out of convenience is paid for later: another migration, and a repair of everything stored in the meantime.
- **A constraint needs clean data first.** Uniqueness, "not null" and foreign keys come with the query that finds violations, who cleans them up, and the fact that this happens as a separate step before. A migration that checks and aborts is a
  failed release.
- **A change to a big or busy table.** How is it run: does it lock, rewrite or queue traffic, and what do the old instances write while it runs?
- **Words.** Search the code for the document's main nouns. A new word for something the system already names spreads into classes, files and messages. One word for two things is found later as a schema change.
- **The other side of each number.** Totals, counts and conversions: are distinct things counted once after the data is split another way? Is there one rule for converting and rounding?

Leave out what costs nothing to change later: the name of an internal class, the spelling of a value nobody has read yet.

## 3. The person on call: what happens on a bad day?

Take each step of the flow and let it fail, run twice, run late, and run next to itself. Two requests, two instances, two deliveries of one message, a scheduled job on top of a request.

- **Where does the guarantee live?** From strongest to weakest: a constraint in the database; one atomic operation that every path goes through; a lock, until it expires in the middle; "every writer remembers". The last one is a hope. If the
  document relies on it, it says so. When a hand-kept list has failed once, a longer list is not the repair.
- **Shapes that break**, most of them quieter than a classic race:
  - look, then create: both look, both create;
  - read, add, write back;
  - create on first use: two first uses;
  - take the lowest free one: both take it;
  - the same rows locked in two orders;
  - the later write wins, although it carries the older fact: whose clock is compared?
  - a repeated delivery after half of the work was done: which key makes it harmless, and is it the same on the retry?
- **Half done.** After a crash between two steps, what state is left, and which automatic path picks it up? A write to another service next to a local transaction: which goes first, and who repairs the difference?
- **Temporary or final.** For each failure of something outside: which are tried again, how often, and what does the user see meanwhile? A timeout is not an answer.
- **Safe when unset.** A limit, a permission or a check that is missing or misconfigured must not mean "allowed".
- **Who may do this**, for each new entrance, and where is it checked? Who can reach it from outside?
- **The rollout.** Old and new instances run side by side, in some order. What does each make of the other's requests, messages and rows? How is it switched on, for whom first, and how is it taken back?
- **Production size.** The query, loop, list or message at real volume, with its bound. A metric, job or lock that assumes one instance, on a service that runs several.
- **Somebody finds out.** When it quietly stops working, what shows it, and does that signal itself survive a restart?
- **The price next to the guard.** An expensive protection is accepted or dropped in one line if its cost is written down, and built, defended and deleted if it is not.

## 4. The builder: can I start, and is it one thing?

You get this document and cannot ask its author anything.

- **What would you have to guess?** List each question where a wrong guess matters and say why the answer changes the plan. Skip whatever the document leaves to you on purpose and whatever a sensible developer settles alone.
- **Is all of it covered?** Walk each flow from its entrance to the last reader: writing and reading, creating and undoing, every surface that shows it. The missing half is usually the one the author thinks of as obvious.
- **Is what it says about today's code true?** Check the claims the design rests on: "nothing else reads this", "there is no setting for that", "this is never empty".
- **Open questions.** Whoever writes the code will answer each of them alone.
- **The right height.** In: whatever somebody else depends on, such as behaviour, ownership, names in contracts, migrations, order of release, limits, deletions. Out: whatever one person can change later without telling anybody, such as
  function bodies, a walk through each file, the list of tests to write. A place named because forgetting it silently breaks something is a hazard, not a detail: it stays, in one line, by file and symbol.
- **History beside the decision.** The document argues with its earlier drafts, repeats who approved what, or keeps the working-out next to the result. Name the passages to cut. The decision stays, once.
- **One outcome.** It can be merged and shown on its own. Several independent results: split by result, and settle the shared contract in the first one. Unable to be shown without another document's work: too small.
- **Steps.** An order of parts that can be reviewed and tested one by one. One release may need several reviews.
- **The road not taken.** One line for each choice that could have gone otherwise. Most questions "why?" in code review are about an option the author weighed and never mentioned.
