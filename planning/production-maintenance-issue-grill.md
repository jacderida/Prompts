---
name: production-maintenance-issue-grill
description: Grill the user to establish a plan for a production maintenance run. The details of
what the user wants to achieve from the run will be specified in a Linear issue. The aim will be to
create a Linear issue in the `Maintenance Runs` project which an agent will then carry out in an
unattended fashion. It could be worth using a more powerful model for this planning exercise, then
the run can be carried out with a more modest model.
---

LINEAR_ISSUE_NUMBER=<PLACEHOLDER>

Interview the user relentlessly until you reach a shared understanding about the subject in
question, which is in the section below. Map this as a **design tree**: every decision branches into
the decisions that hang off it.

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

Finding _facts_ is your job, never the user's. When a frontier question needs a fact from the
environment (filesystem, tools, etc.), dispatch a sub-agent to find it; don't ask the user for
anything you could look up yourself. Don't block on it: a running exploration is an unsettled
prerequisite, so only the questions downstream of it wait for the sub-agent to report; ask the rest
of the frontier now. The _decisions_ are the user's: put each to them and wait.

The session is done when the frontier is empty: every branch of the design tree visited, nothing
left silently assumed. Do not act on it until the user confirms you have reached a shared
understanding.

Before commencing with the interview, please fully complete your fact finding. When all the facts
are in, summarise them for the user, then print the first round of questions. Do *not* print any
questions before the all the facts are in.

---

I want you to read Linear issue `LINEAR_ISSUE_NUMBER`, with its comments and relations. It is a
planning issue, usually in the `Planning` project, describing what I want to achieve from the
maintenance run.

If `LINEAR_ISSUE_NUMBER` is not `In Progress` you should change its status now as we begin the
planning.

The aim is to create a Linear issue in the `Maintenance Runs` project which will have a description
that enables an agent to carry out the maintenance in an unattended way. It should have the `afk`
label applied to it. Look at a recent issue in the same project to get an idea of how the issue
should be composed.

When the maintenance run issue has been created, add a brief comment to `LINEAR_ISSUE_NUMBER` with a
link to it and a human-readable summary of the decisions we made in this session. I would also like
us to produce a human-readable web artifact of the agreed maintenance run, and the link for that
should also be persisted in the comment. Finally, set `LINEAR_ISSUE_NUMBER` to `Done`.

For the artifact document, where appropriate, prefer diagrams and tables over prose, perhaps with
some light text to describe them. Size the document to match the run: cover what will be changed
and on which systems, the order of the steps, how each is verified, and how to roll back, without
padding it out. The three final sections should be `Decisions`, `Delivery` and `Out of scope`. The
`Decisions` section is just a short list of all the decisions made, just to have those documented
for quick reference. The `Delivery` section should list the maintenance run issue and any blocking
relationships it has with other issues. The `Out of scope` section should list anything we
considered but decided was not appropriate for this run and may have to be addressed at some later
point.
