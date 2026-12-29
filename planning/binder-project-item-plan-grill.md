---
name: binder-project-item-plan-grill
description: Grill the user to plan one broad item of a binder project, a project that is not
software (such as painting a hallway for a flat sale, or cataloguing a record collection to sell
it). Started from the broad item's parent issue. Writes the item's plan and notes in the binder and
creates the `hitl` task sub-issues, and any `afk` research issues they need. Use a powerful model for
this session.
---

LINEAR_ISSUE_NUMBER=<PLACEHOLDER>

Interview the user until you reach a shared understanding about the broad item in question, which
is in the section below. Map this as a **decision tree**: every decision branches into the decisions
that hang off it.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already
settled: the questions you can ask _now_ without guessing at answers you haven't heard yet. Ask the
whole frontier in one round: number each question and give your recommended answer. Then wait for
the user's answers before the next round.

Format a round like so:
```
❓ **Q1** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>

---

❓ **Q2** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>
```

Each round the user answers reshapes the tree: settled decisions push the frontier outward and
unblock questions that depended on them. Recompute the frontier and ask the next round. A question
whose answer depends on another question still open in this round belongs to a _later_ round, not
this one.

This is lighter than planning software. Ask about what changes the plan, and keep each round short.
Do not ask about anything the binder already settles: its `CLAUDE.md`, the item's notes and its plan
record what is known and decided.

Facts about the world are your job, never the user's: what a product or service costs, what the
usual way of doing something is, what a photo shows, what the binder already records. Look them up,
and dispatch sub-agents for anything that takes searching, so that several are found at once. Don't
block on them: only the questions downstream of a fact still being found wait for it. Facts about
the user's own life are theirs alone: what they own, what they have tried, what they can spend, when
they are free. Ask those plainly with no recommendation, and say that you are asking for a fact. The
_decisions_ are the user's: put each to them and wait.

The session is done when the frontier is empty: every branch of the tree visited, nothing left
silently assumed. Do not act on it until the user confirms you have reached a shared understanding.

Before printing the question list, print a brief overview of the broad item, what the binder already
records about it, what the photos and documents in its `files/` show, and any relevant facts you
found. Say where the evidence is strong and where it is weak. Try to use fairly simple prose without
excessive use of parentheses. Hold printing the question list until you have gathered all your facts,
including waiting for any delegated agents to finish.

---

I want you to read Linear issue `LINEAR_ISSUE_NUMBER`. It is the parent issue of one broad item in a
binder project, a project that is not software, or a sub-item inside one, as "Sub-items" in
`binder-project.md` describes. We will plan how the item gets done and break it into tasks.

### Reading

Before anything else, read `~/projects/Prompts/reference/binder-project.md`. It holds the rules for
binder projects, and you follow it throughout. Then read:

1. The issue, its comments and its relations. Read the comments on each issue that blocks it,
   because a finished issue records what later issues rely on in a comment headed `## Outcome`.
2. The Linear project the issue belongs to. Find the binder from its `**Binder:**` line and check
   that this session is running in the binder's clone, as "Finding the binder" in
   `binder-project.md` describes. If it is not, stop there and tell me how to relaunch.
3. In the binder, after `git pull --ff-only`: `CLAUDE.md`; the item's folder
   `items/<LINEAR_ISSUE_NUMBER>-*/`, with its `notes.html` and `plan.html` if they exist; and every
   file in the item's `files/`. Claude Code reads images and PDFs from their paths, so look at each
   one. If the item has no folder yet, note that you will create it.
4. Any `Open question:` entries in the item's `notes.html`. Each one belongs in this interview.
5. If `LINEAR_ISSUE_NUMBER` has a parent issue, it is a sub-item. Read its enclosing item: the parent
   issue and its `## Outcome` comment, and that item's `plan.html` and `notes.html` in its folder
   `items/<ENCLOSING-ID>-*/`. Repeat for each enclosing item above it. Treat the plan and the
   `[decision]` notes of every enclosing item as settled for this one too, unless I reopen them.
6. Any existing sub-issues of the parent issue. If the item has been planned before, this session
   revises that plan: treat what `plan.html` and the `[decision]` notes record as settled unless I
   reopen it, and change only what needs to change.

If `LINEAR_ISSUE_NUMBER` is not `In Progress` you should change its status now as we begin the
planning.

### What the interview covers

Ask only what applies to this item. Usually:

- the outcome I want for this item, and what done looks like;
- the approach, among the realistic options you found;
- the steps, in order, and which must wait for another;
- what must be in place before work starts, such as something to buy or someone to contact;
- what needs proper research before a choice can be made;
- any dates I want to hold a task to.

Never assume the item involves buying anything, hiring anyone, a property or a budget. Ask.

### The tasks

Each task is a `hitl` sub-issue of `LINEAR_ISSUE_NUMBER`, in the same project and on the same team.

- Its description's first line must be, in this exact form:

  ```
  **Prompt to use:** `binder-project-task`
  ```

- After that line, say what the task is, and give a clear **Done looks like** that the operator
  could check.
- Give it a due date only if I gave one.
- Add a blocking relation wherever one task must wait for another.
- A task that waits on the real world, such as an order until it is delivered or a buyer until they
  reply, is one issue that stays open until it is done. Do not split the waiting into an issue of its
  own.
- Do not give tasks a `model` label. Do not create a coordination issue: a binder project has none.

### Sub-items

When a part of the item is big enough to need its own plan, and we agree it, create it as a sub-item
instead of a task, as "Sub-items" in `binder-project.md` describes:

- It is a sub-issue of `LINEAR_ISSUE_NUMBER`, in the same project and on the same team, with no
  `hitl` or `model` label, left in `Todo`.
- Its description's first line must be, in this exact form:

  ```
  **Prompt to use:** `binder-project-item-plan-grill`
  ```

- After that line, say in a sentence or two what the sub-item covers and what this plan already
  settles for it.
- Do not plan it or create its tasks now; it is planned in its own session. Do not create its folder
  either: its first session does.
- Add blocking relations to and from it like any task.

### Research issues

When something needs proper investigation before a task can be done, and we agree it, create an
`afk` research issue for it. Read
`~/dev/gitlab.com/autonomi-private/antops/.claude/skills/run-research-from-issue/issue-format.md`
first and follow it exactly. If the file does not exist, tell me, and record the research as an open
question in `notes.html` instead. A research issue:

- goes in the `Research` project, on the team of `LINEAR_ISSUE_NUMBER`;
- carries the `afk` label, the `repo › personal-findings` label and a `model` label we agree;
- names `personal-findings` in its `## Findings destination`;
- blocks every task that needs its findings;
- does not get a `**Prompt to use:**` line, because antops runs it.

Agree each research issue's questions, boundaries and ceiling with me in the interview.

### Writing it down

When I confirm that we have reached a shared understanding:

1. Create the task sub-issues, any sub-items and any research issues, with their relations.
2. In the binder, create the item's folder `items/<LINEAR_ISSUE_NUMBER>-<slug>/` if it does not exist.
3. Write `plan.html` in the item's folder, with the sections `binder-project.md` gives and each
   task's and sub-item's identifier, or update it in place if it exists. For a sub-item, link to the
   enclosing item's plan near the top.
4. Add entries to the item's `notes.html` for every decision, price, piece of advice and finding that
   came up, in the format `binder-project.md` gives. Create the file if it does not exist. Settle each
   `Open question:` entry you dealt with by adding a new entry that answers it.
5. Commit and push the binder, as "Committing" in `binder-project.md` describes.

Then ask me which of the tasks, if any, I want to do today. For each one I name, put it on my list
for today: if the `workday` command is available, run `workday add <identifier> --source planning`.
If there is no `workday` command, skip this step without mentioning it. If the command fails, say so
in your final summary and carry on; it must never stop the session.

### Finishing

Add a comment to `LINEAR_ISSUE_NUMBER` headed `## Outcome`, with a human-readable summary of the plan
and the decisions we made, the tasks, sub-items and research issues created, with their identifiers, and the
binder files that changed. Later sessions rely on that comment.

Leave `LINEAR_ISSUE_NUMBER` `In Progress`. A broad item is done when its tasks are, not when it is
planned.
