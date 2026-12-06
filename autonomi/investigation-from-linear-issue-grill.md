---
name: autonomi-investigation-from-linear-issue-grill
description: Grill the user to turn a investigation issue with open questions or an unestablished
cause into a fully specified implementation issue that can be picked up by an agent to be
implemented in an unattended fashion. Use a powerful model for this planning, then scale back to
something smaller for the implementation, which should be done in another session. This skill/prompt
should run from the autonomi directory with all the crates checked out.
---

LINEAR_ISSUE_NUMBER=<PLACEHOLDER>
TARGET_TEAM=<PLACEHOLDER>
TARGET_PROJECT=<PLACEHOLDER>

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

Before printing the question list, it will be helpful for the user if you print a brief overview of
the issue and any relevant facts you obtained by inspecting the source code. Try to use fairly
simple prose without excessive use of parentheses. Also hold printing the question list until you
have gathered all your facts, including waiting for any delegated agents to finish.

---

I want you to read Linear issue `LINEAR_ISSUE_NUMBER`. This issue describes an investigation that
needs to be conducted to establish the cause of a problem. After we've established the cause, we
will want to provide a fix. For the fix we will create a new, fully specified implementation issue
without any open questions, that can be picked up by an agent to be implemented in an unattended
way. We need to conduct the investigation in this session and reach a shared understanding. It could
be the case we may have to try out some different fixes, in which case we could end up with multiple
issues.

If `LINEAR_ISSUE_NUMBER` is not `In Progress` you should change its status now as we begin the
investigation.

The issue relates to the code in this directory, so you should inspect the source to get an initial
idea of what may be causing the problem. There are several repositories in this directory, each
representing a different crate that makes up the solution for the Autonomi network.

The logs for our own fleet are available in an Elasticsearch instance. That can be accessed via these
environment variables:
```
ANT_PROD_01_ES_API_KEY
ANT_PROD_01_ES_URL
```
We also collect some metrics in Influx that can be accessed via these environment variables:
```
ANT_PROD_01_INFLUX_API_KEY
ANT_PROD_01_INFLUX_URL
```

When we've reached a shared understanding, the implementation issue should be created in the
`TARGET_PROJECT` in the `TARGET_TEAM` team and have the `afk` label applied.
