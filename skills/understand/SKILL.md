---
name: understand
description: Use after discover and before any design, when the user should get the whole picture of a ticket or an area - "explain the domain", "I am lost", "give me the picture". Tells the area in the chat as 4-7 blocks, each a problem and its solution, then goes deep only where the user points. Not a design session and not a quiz.
---

# Understand

People decide well once they see the whole, and lose it when they no longer write the code themselves. A full scheme with a list of components does not work,
and neither does one item walked through the entire system. What works is a handful of blocks, each told as "problem -> solution", in one message.

## The picture: one message

Up to about 2800 characters, in this order:

1. **What it is for**: two sentences, who does what and what goes wrong without it, on one real example.
2. **The scheme**: a small text drawing, 4-7 boxes and arrows, plain words. What the ticket changes is marked. One line above says whose path it is (an order, a
   message). Something that is not a step of that path, such as monitoring, is drawn apart.
3. **The blocks**: two or three sentences each. What would go wrong without this block, and how it copes.
4. **What is hard here**: one line per problem that waits for Architecture, named and not solved.
5. "Which one do we open?"

Rules of the form:

- No class, table or file names. They come when a block is opened. At most two new terms, each explained where it stands.
- No numbers to hold in one's head, no questions that test the reader, no decisions.
- One word keeps one meaning. A name the reader asks about twice was the wrong name.

## Then, one block per message

1. **The things the block works on**, each named by its word in the code and shown on one tiny example.
2. **The scene that breaks** without the block.
3. **Every action of the block, numbered, in the order the code runs them**: each read, each early exit, each write, each call out, what is one transaction. Read
   from the code for this message. A branch is told as a case that happened, with times, not as a condition.
4. **Why the disputable actions sit here** and not in the next block: who else reads what they write.
5. **How loaded it is**, measured.
6. File links.

Research runs in subagents, one per block, all started right after the picture is sent, so the user waits once. Each writes its facts with `file:line` into the
notes and returns one page. Raw output never lands in the chat.

When the user is lost, do not add detail to the same text. Go back to the scheme, take their own words for what they understood, and add one idea.

## After

- `picture.md`: the scheme, a table of the blocks (problem -> solution, files to read, state), the hard problems, what is open. It changes the moment a block does.
- The area's page in the system map: what this ticket established. The next ticket starts there.
