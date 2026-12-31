---
name: plan-testnet-grill
description: Grill the user to establish a plan for a testnet run for a set of changes that may cut
across several crates. All the crates in question will have the relevant branches checked out in
this directory. The specification for the run is a template in the antops checkout. We should
develop this specification, then create a new Linear issue in the `Testnet Runs` project. It is
worth using a more powerful model for this planning exercise, then any tooling change or specific
testnet run can be carried out by a more modest model.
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
the changes in any PRs. Try to use fairly simple prose without excessive use of parentheses. The
user may not be the author of the changes, but they will generally be familiar with the domain and
will be trying to put together the testnet from that perspective. This will help inform the user
when they are considering the questions. Also hold printing the question list until you have
gathered all your facts, including waiting for any delegated agents to finish.

---

I need to plan a testnet run for a set of changes that may span several crates. The source code for
all the crates are in this directory and the relevant branches are checked out. Read Linear issue
`LINEAR_ISSUE_NUMBER`, with its comments and relations. It is a planning issue, usually in the
`Planning` project, and it lists the relevant PRs.

If `LINEAR_ISSUE_NUMBER` is not `In Progress` you should change its status now as we begin the
planning.

I need you to look at the changes and help me plan a testnet run for them. We need to plan and reach
a shared understanding to establish a specification for the testnet run. The specification follows
the template at:

```
/home/chris/dev/gitlab.com/autonomi-private/antops/.claude/skills/run-testnet-from-issue/testnet-run-spec.md
```

Read it now, before the interview, and build the run around it. The run issue must follow it
exactly. If the file does not exist, stop and tell me to update my antops checkout with `git pull`.

It may be the case that the deployment tool itself will need changes to accommodate the run; we
should also consider those as part of this planning session.

You could also consider whether we need an A/B comparison to establish whether the change is working
well; sometimes this can be required, but not always. If a comparison is required, we need to raise
a separate Linear issues for the reference testnet run and performing the comparison. The
comparison is carried out as a maintenance run, not as a testnet run, since it deploys nothing. Put
it in the `Maintenance Runs` project, written as "Maintenance runs" below describes, so that antops
accepts it as a `maintenance-run` job.

Some things you should bear in mind:
- My deployment tool will cover the deployment of the testnet using an ant-node binary built from
  the branch we have here. You do not need to include anything about deployment in the plan, so for
  the test procedure, you can assume a running testnet.
- The deployment will provide continuous uploads and downloads for the duration of the run.
- You can look at some deployment manifests to get an idea of how the deployments are shaped.

When we have this specification, we can raise a Linear issue for it in the `Testnet Runs` project.
We need to produce the specification in such a way that it can run unattended by an agent, without
any human input. Once we have that, the `afk` label should be applied to the issue, which signifies
that it can run unattended. Agree with me during the interview which model label to apply to each
run issue and comparison issue. Recommend one based on the anticipated complexity of the run.

If we need any changes for the deployment tool, these can be raised as a Linear issue in the
`Infrastructure Extensions` project, and again these should also be written to be carried out
unattended by an agent and thus have the `afk` label applied. For this issue we should decide what
model label to apply based on how comprehensive the changes are.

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

### Maintenance runs

The plan may need work that is neither the run nor a change to the tool, such as publishing a build
or a dummy release the run depends on, proving a publishing step with a dry run first, or removing
what the run left behind. Raise each of these as a maintenance run: one issue per step, however
small, because a cleanup that is not an issue gets forgotten. A maintenance run goes in the
`Maintenance Runs` project, is `afk`, and carries the hard ceiling and the other sections that a
maintenance run needs, as `production-maintenance-issue-grill` describes. Look for them during the
interview: ask what must exist before the run starts and what must be removed after it. Agree the
model label for each with me, recommending one by how complex the step is. Block the run on the
maintenance runs that come before it, and block each cleanup on the run.

### Coordination issue

Whenever the plan produces more than one issue, propose a coordination issue as well. That includes
a plan with only a tool change and a run, because the run cannot start until the change is done.
The coordination issue is the one place that lists the chain, the order to run it in and the checks
to make by hand. I may decline it in the interview, but you must propose it.

It is a `hitl` issue in the `Infrastructure Extensions` project, titled `Coordination: <subject>`,
labelled `coordination` as well as `hitl`, and related to every issue it lists. Its first line is:

```
**Prompt to use:** `coordinate-watch`
```

Agree its model label with me during the interview, as for the others. Recommend the newest Opus in
Linear's `model` group. Its description has these sections, in this order:

- `Summary`: what the plan tests and what each issue contributes, in a few lines.
- `Issues`: a table with the columns order, issue, kind (`afk` or `hitl`), model, run with and
  blocked by. The `run with` cell is the exact `antops submit <job type> <issue>` command for an
  `afk` issue, with the job type its project calls for (`testnet-run`, `maintenance-run` or
  `repo-change`), and `hitl-task` for a `hitl` one. Give issues that can run at the same time the
  same order number. A follow-up planning issue is not in the table: name it in one line under
  the table as not part of this coordination.
- `Order`: what must happen in what order and why, and anything one issue writes into another,
  such as a commit SHA or a version number. Say where a job ends in `In Review` so that a person
  releases the next step.
- `Checks to make by hand`: a checklist, each item saying which issue it follows and what to look
  at.
- `Done means`: when the coordination can be closed.

The coordination issue lists the issues that carry out the plan. It does not list this planning
issue, a follow-up planning issue, or a change to a prompt that sits outside the run.

Once the coordination issue exists, put it on my list for today. If the `workday` command is
available, run `workday add <identifier> --source planning` with the coordination issue's identifier.
If there is no `workday` command, skip this step without mentioning it. If the command fails, say so
in your final summary and carry on; it must never stop the session.

If the session leaves a later piece of planning, such as a second run on other platforms, raise it
as its own issue in the `Planning` project. It is `hitl`, and its first line is `**Prompt to use:**`
followed by the planning prompt that suits it, by its frontmatter `name`.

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
