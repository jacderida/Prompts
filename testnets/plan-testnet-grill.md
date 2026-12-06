---
name: plan-testnet-grill
description: Grill the user to establish a plan for a testnet run for a set of changes that may cut
across several crates. All the crates in question will have the relevant branches checked out in
this directory. There is also a reference to the directory for the testnet deployment tool, which
provides a specification for the run. We should develop this specification, then create a new Linear
issue in the `Testnet Runs` project. It is worth using a more powerful model for this planning
exercise, then any tooling change or specific testnet run can be carried out by a more modest model.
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
a shared understanding to establish a specification for the testnet run, according to the template
that is in the directory of the source code for the deployment tool, which was also added as a
working directory for this session.

It may be the case that the deployment tool itself will need changes to accommodate the run; we
should also consider those as part of this planning session.

You could also consider whether we need an A/B comparison to establish whether the change is working
well; sometimes this can be required, but not always. If a comparison is required, we need to raise
a separate Linear issues for the reference testnet run and performing the comparison.

Some things you should bear in mind:
- My deployment tool will cover the deployment of the testnet using an ant-node binary built from
  the branch we have here. You do not need to include anything about deployment in the plan, so for
  the test procedure, you can assume a running testnet.
- The deployment will provide continuous uploads and downloads for the duration of the run.
- You can look at some deployment manifests to get an idea of how the deployments are shaped.

When we have this specification, we can raise a Linear issue for it in the `Testnet Runs` project.
We need to produce the specification in such a way that it can run unattended by an agent, without
any human input. Once we have that, the `afk` label should be applied to the issue, which signifies
that it can run unattended. For the testnet run issue, apply the `claude-opus-5` label.

If we need any changes for the deployment tool, these can be raised as a Linear issue in the
`Infrastructure` project, and again these should also be written to be carried out unattended by an
agent and thus have the `afk` label applied. For this issue we should decide what model label to
apply based on how comprehensive the changes are.

When the issues have been created, add a brief comment to `LINEAR_ISSUE_NUMBER` with links to them
and a human-readable summary of the decisions we made in this session. Finally, set
`LINEAR_ISSUE_NUMBER` to `Done`.
