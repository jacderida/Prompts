---
name: personal-plan-from-linear-issue-grill
description: Grill the user to turn a planning issue about some part of their own life (health,
routines, habits, learning) into a written personal plan and the tasks to adopt it. The plan is a
document the user lives by, not software: it is built from research findings and the user's own
circumstances, saved in the design store, and revisited on review dates. Use a powerful model for
this session.
---

LINEAR_ISSUE_NUMBER=<PLACEHOLDER>
TARGET_TEAM=<PLACEHOLDER>
TARGET_PROJECT=<PLACEHOLDER>

Interview the user relentlessly until you reach a shared understanding about the subject in
question, which is in the section below. Map this as a **decision tree**: every decision about how
the user will live branches into the decisions that hang off it.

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

There are two kinds of fact in a session like this, and they are found differently.

Facts about the world are your job, never the user's: what the research found, what a file or a
database on this machine holds, what a product costs. Read the findings the issue names before you
ask anything. When a frontier question needs a fact from the environment, dispatch a sub-agent to
find it. Don't block on it: only the questions downstream of it wait for the sub-agent to report.

Facts about the user's own life are theirs alone: what they like, what they have tried, when things
go wrong, what they can afford, what their day looks like. You cannot look these up, so ask. Ask
them plainly as questions with no recommendation, and say that you are asking for a fact.

The _decisions_ are the user's: put each to them and wait.

The session is done when the frontier is empty: every branch of the tree visited, nothing left
silently assumed. Do not act on it until the user confirms you have reached a shared understanding.

Before printing the question list, print a brief overview of the planning issue, what the research
says that bears on it, and any relevant facts you found. Say where the evidence is strong, where it
is weak, and where it does not answer the question. Try to use fairly simple prose without excessive
use of parentheses. Hold printing the question list until you have gathered all your facts,
including waiting for any delegated agents to finish.

---

I want you to read Linear issue `LINEAR_ISSUE_NUMBER`. It describes some part of my life that I want
a written plan for. The issue names the research findings and any earlier plan it builds on. Read
those first, following "Reading a document" in `~/projects/Prompts/reference/design-store.md` for
any document it names. Read the comments on each issue that blocks this one as well, because a
finished issue records what later issues rely on in a comment headed `## Outcome`.

If `LINEAR_ISSUE_NUMBER` is not `In Progress` you should change its status now as we begin the
planning.

### What kind of plan this is

The plan is something I will live by, so hold it to these rules.

- **Tie every recommendation to its source.** Each one comes from the research findings, from a
  fact I told you, or from your own judgement. Say which. Where the findings do not cover something,
  say so; do not fill the gap with a confident guess. If a gap is large enough to matter, recommend a
  research issue for it and plan around it for now.
- **Respect the decisions already made.** The issue lists decisions from earlier sessions. Treat them
  as settled unless I reopen one. This includes anything I have ruled out of scope: do not steer me
  back towards it. If you believe a ruled-out route matters for my safety, say so once, plainly, and
  then carry on with the plan as I have scoped it.
- **Plan for the bad day.** For every routine, agree what the smallest version is that still counts,
  and what I do the day after it goes wrong. A plan that only describes good days is not finished.
- **Decide in advance.** Wherever I would otherwise have to choose in the moment, the plan makes the
  choice now: what, when, where, how much.
- **Stay within my means.** Use what I have: my budget, my equipment, my time and my home. Ask before
  the plan requires me to buy anything.
- **Never wait on software.** If a tool I am building would help, the plan says what I do until it
  exists.
- **Be honest with numbers.** Give each target with its basis and how sure it is. Use a range where a
  single figure would claim more than is known.

### The output

The output is a plan document and a set of tasks.

**The plan document.** Before you write it, read `~/projects/Prompts/reference/design-store.md`, and
follow it to build the document, save it in the design store under `LINEAR_ISSUE_NUMBER` and record
it in the summary comment. Prefer tables and diagrams over prose, with light text to introduce them.
It is a living document: a later session changes it in place, as that file describes. Where the plan
replaces an earlier one, say so at the top and name the earlier document.

The document should open with the plan at a glance: what a normal day and a normal week look like,
in a table or a diagram I could follow without reading further. The sections after that depend on
the subject, and we agree them in the session. The four final sections should be:

- `The bad day`: the smallest version of each routine, and what happens the day after a lapse.
- `Review`: the dates the plan is reviewed, what is looked at on each, and what would cause a change.
- `Decisions`: a short list of all the decisions made, for quick reference, each with its source.
- `Out of scope`: anything we considered and left out, which may have to be addressed later.

**The tasks.** Things I can complete become `hitl` issues in `TARGET_PROJECT` on `TARGET_TEAM`, so
that I can tick them off: something to buy, set up, try once, or decide by a date. Each starts with
the line `` **Prompt to use:** `hitl-task` ``, says what done looks like, and carries a due date
where the plan gives one. Create one for each review date as well. Anything I do every day or every
week is a routine, and belongs in the document, not in Linear.

This prompt creates no `afk` implementation issues. If the session finds something that software
should do, or something that has to be investigated first, raise a planning or research issue for
it. Planning issues are `hitl`, go in the `Planning` project and start with a
`` **Prompt to use:** `` line naming the planning prompt in `~/projects/Prompts` that suits them, by
its frontmatter `name`. Research issues follow
`~/dev/gitlab.com/autonomi-private/antops/.claude/skills/run-research-from-issue/issue-format.md`
and go in the `Research` project.

Apply blocking relationships wherever one task needs another done first.

If we end up with more than one task, also produce a coordinating issue in `TARGET_PROJECT`. It is a
brief `hitl` issue that summarises the plan, gives the document's `**Document:**` line, and lists
the tasks and review dates. Its purpose is for me to start another session from time to time that
checks how the plan is going. Title it "Coordination: <subject>", label it `coordination` as well as
`hitl`, and make its first line `` **Prompt to use:** `coordinate-plan` ``. Planning and research
issues are not part of it.

Once the coordination issue exists, put it on my list for today. If the `workday` command is
available, run `workday add <identifier> --source planning` with the coordination issue's identifier.
If there is no `workday` command, skip this step without mentioning it. If the command fails, say so
in your final summary and carry on; it must never stop the session.

When we've reached a shared understanding, create the document and the issues. Then add a comment to
`LINEAR_ISSUE_NUMBER`, headed `## Outcome`, with a human-readable summary of what we did, the
decisions we made, and the `**Document:**` line. Later sessions rely on that comment.

Finally, the original planning issue should be set to `Done`.
