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

The issue does not need any particular headings, but whoever reads it must be able to tell:

- The goal of the run.
- What may be touched: the hosts, services, repositories, files or settings. The run leaves alone
  anything the issue does not mention, so if it has to delete something, spend money or stop a
  service, the issue must say so.
- The steps, in order.
- How to tell that it worked, with the expected result of each check.
- Which credentials it needs, by name and never by value, and where they come from.
- The hard ceiling, under a `## Hard ceiling` heading: a duration measured from the first change,
  after which the run starts nothing new. Agree it with me during the interview. Recommend one
  based on how long the work should take, plus some margin. There is a default of 3 hours if an
  issue does not state a ceiling, but that is only a safety net, so always state one.

If the run uses a registered tool, the issue must also follow the rules for those runs.
`antops tools ls` prints the registered tools. `ant-fleet` administers the production fleet: its node
services, volumes, Telegraf and bootstraps. `saorsa-deploy` covers testnets, the production clients
and the few `prod` commands that `ant-fleet` does not have. Where both tools have a command, use the
one in `ant-fleet`. Read this file before you write the issue, and follow it exactly:

```
/home/chris/dev/gitlab.com/autonomi-private/antops/.claude/skills/run-maintenance-from-issue/tools.md
```

It asks for an exact version of each registered tool and, when one is used to change something, for
a fixed set of headings. If there is a `tools/<name>.md` beside it for a tool the run uses, read that
too. If `tools.md` does not exist, stop and tell me to update antops by running `just install` in my
antops checkout.

Do not plan a rollback. If something goes wrong, the cause should be found and fixed forward,
either during the run or in a follow-up issue.

When the maintenance run issue has been created, add a brief comment to `LINEAR_ISSUE_NUMBER` with a
link to it and a human-readable summary of the decisions we made in this session.

I would also like us to produce a human-readable document of the agreed maintenance run. Before you
write it, read `~/projects/Prompts/reference/design-store.md`, and follow it to build the document,
save it in the design store and record it in the comment.

When I confirm that we have reached a shared understanding, also ask me whether I want the design
reviewed before any of the work starts. You can say in one line whether you think it is large or
risky enough to merit a review. Do not create a review issue unless I say yes.

If I say yes, finish the session as this prompt describes, and also create a review issue. Create it
once the maintenance run issue exists and the document has been pushed, and before you set
`LINEAR_ISSUE_NUMBER` to `Done`:

- Title it `Design review: <subject>`. The subject is a single headline-style statement with no
  punctuation, and any detail goes in the description. Put the issue in the `Planning` project, on
  the team of `LINEAR_ISSUE_NUMBER`, with the `hitl` label and no model label.
- The first line of its description is `` **Prompt to use:** `design-review` ``. After that, give the
  document's `**Document:**` line, a link to `LINEAR_ISSUE_NUMBER` and a link to the maintenance run
  issue, as the output issue.
- Make it block the maintenance run issue.

In the summary comment, name the review issue and say that the maintenance run issue waits on it.

If a comment on `LINEAR_ISSUE_NUMBER` says that a design review sent it back to planning, do not ask
about a review or create another review issue. Keep the one the comment links, make it block any
issue you add, and add that issue to the list in its description.

Finally, set `LINEAR_ISSUE_NUMBER` to `Done`.

For the document, where appropriate, prefer diagrams and tables over prose, perhaps with
some light text to describe them. Size the document to match the run: cover what will be changed
and on which systems, the order of the steps, how each is verified, and the hard ceiling, without
padding it out. The three final sections should be `Decisions`, `Delivery` and `Out of scope`. The
`Decisions` section is just a short list of all the decisions made, just to have those documented
for quick reference. The `Delivery` section should list the maintenance run issue and any blocking
relationships it has with other issues. The `Out of scope` section should list anything we
considered but decided was not appropriate for this run and may have to be addressed at some later
point.
