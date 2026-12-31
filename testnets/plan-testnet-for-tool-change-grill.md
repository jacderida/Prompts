---
name: plan-testnet-for-tool-change-grill
description: Grill the user to establish a plan for a testnet run to test changes made to the
saorsa-deploy tool. This prompt should be used from the `saorsa-testnet-registry` repository. The
specification for a testnet run is a template in the antops checkout. We should develop this
specification, then create a new Linear issue in the `Testnet Runs` project. It is worth using a
more powerful model for this planning exercise, then any tooling change or specific testnet run can
be carried out by a more modest model.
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

Before printing the question list, it will be very helpful for the user if you print an overview of
the changes in the PR. Try to use fairly simple prose without excessive use of parentheses. The user
may not be the author of the changes, but they will generally be familiar with the domain and will
be trying to put together the testnet from that perspective. This will help inform the user when
they are considering the questions. Also hold printing the question list until you have gathered all
your facts, including waiting for any delegated agents to finish.

---

I need to plan a testnet run for a change that was made to this deployment tool, for the purpose of
testing the change before it is used in the larger testnet run for which the change/feature was
made. Read Linear issue `LINEAR_ISSUE_NUMBER`, with its comments and relations. It is a planning
issue, usually in the `Planning` project, and it gives the number of the PR that implemented the
change in question.

If `LINEAR_ISSUE_NUMBER` is not `In Progress` you should change its status now as we begin the
planning.

I need you to look at the changes and help me plan an appropriate testnet run for them. We need to
plan and reach a shared understanding to establish a specification for the testnet run. The
specification follows the template at:

```
/home/chris/dev/gitlab.com/autonomi-private/antops/.claude/skills/run-testnet-from-issue/testnet-run-spec.md
```

Read it now, before the interview, and build the run around it. The run issue must follow it
exactly. If the file does not exist, stop and tell me to update my antops checkout with `git pull`.

Generally a small testnet will be adequate for these tooling changes, something like 100-200 nodes,
and it won't need a long duration. We just need to establish that the change works OK; this is like
a smoke test for the larger run for which the change was made.

Some things you should bear in mind:
- The deployment tool will cover the deployment of the testnet generally using a released ant-node
  binary since we only want to test a tooling change. You do not need to include anything about
  deployment in the plan, so for the test procedure, you can assume a running testnet.
- The deployment will provide continuous uploads and downloads for the duration of the run.
- You can look at some deployment manifests to get an idea of how the deployments are shaped.

When we have this specification, we can raise a Linear issue for it in the `Testnet Runs` project.
We need to produce the specification in such a way that it can run unattended by an agent, without
any human input. Once we have that, the `afk` label should be applied to the issue, which signifies
that it can run unattended. Agree with me during the interview which model label to apply to the run
issue. Recommend one based on the anticipated complexity of the run.

### Issue titles

A title is a short headline with no punctuation except the colon that ends its prefix. Everything
else, such as builds, versions, commits, shape, durations, retention and the runs a comparison
reads, goes in the description. Do not copy the titles of older issues in the project: many of
them are not in this style.

- A run issue is titled `Testnet run <deployment name>: <headline>`, for example
  `Testnet run GEO-01: first repeat on the geographic staging network`.
- A comparison issue is titled `Comparison: <the question it answers>`, for example
  `Comparison: how much the three GEO repeat runs differ`.
- A coordination issue is titled `Coordination: <subject>`.
- A run that repeats an earlier one keeps its title and ends it with `second attempt`,
  `third attempt` and so on.
- Deployment names and identifiers such as `DEV-01`, `V2-1359` and `ADR-0026` keep their hyphens.

Usually the run is the only issue. If the plan needs more, such as a maintenance run before it to
prepare something or after it to clean up, raise each as its own issue however small. A maintenance
run goes in the `Maintenance Runs` project, is `afk`, and carries the hard ceiling and the other
sections that `production-maintenance-issue-grill` describes. Agree its model label with me.

Whenever the plan produces more than one issue, also propose a coordination issue: a `hitl` issue in
the `Infrastructure Extensions` project, titled `Coordination: <subject>`, labelled `coordination` as
well as `hitl`, related to every issue it lists, whose first line is:

```
**Prompt to use:** `coordinate-watch`
```

Agree its model label with me, recommending the newest Opus in Linear's `model` group. Its
description has these sections: a `Summary`; an `Issues` table with order, issue, kind (`afk` or
`hitl`), model, the exact `antops submit <job type> <issue>` command and blockers; `Order`;
`Checks to make by hand`; and `Done means`. I may decline it, but you must propose it.

Once the coordination issue exists, put it on my list for today. If the `workday` command is
available, run `workday add <identifier> --source planning` with the coordination issue's identifier.
If there is no `workday` command, skip this step without mentioning it. If the command fails, say so
in your final summary and carry on; it must never stop the session.

When the issues have been created, add a comment to `LINEAR_ISSUE_NUMBER` with a human-readable
summary of the session. A later session builds the run's document from this comment, so give
it exactly these four headings:

- `Issues`: each issue we created, with a link, its role and any blocking relationships between
  them. The role is one of `run`, `reference run`, `comparison`, `tool change`, `maintenance run`,
  `coordination` or `follow-up planning`. Say whether a maintenance run comes before or after the
  `run`. Use these words exactly and do not invent others.
- `Changes being evaluated`: the overview of the changes that you printed before the interview, in
  simple prose, corrected for anything we learned since, with a link to each PR.
- `Decisions`: the decisions we made in this session.
- `Out of scope`: anything we considered and left out of this run.

Then set `LINEAR_ISSUE_NUMBER` to `Done`. Do not write that document yourself. Finish by telling me
to run the `testnet-plan-document` prompt on `LINEAR_ISSUE_NUMBER`, which produces it in its own
session.
