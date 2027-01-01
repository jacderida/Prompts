---
name: rollout-watch-prep-grill
description: Grill the user to plan the rollout watch for a production release. Reads the release
issue for its PRs, looks at the changes in each, and agrees verification instructions that agents
can follow using ant-fleet, saorsa-deploy, Elasticsearch logs and Influx metrics. The result is
written into the description of the rollout watch issue.
---

Grill the user relentlessly about a plan for the release rollout watch.

Interview the user relentlessly until you reach a shared understanding. Map this as a **design
tree**: every decision branches into the decisions that hang off it.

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

The subject for the plan will be detailed in the section below.

---

Shortly we will have a new release going out to production.

We have what we call a 'rollout watch' for the release. The purpose of this is to observe and verify
whether the features for the release are working in production.

There is a Linear issue, `V2-1291`, you can read to get a list of all the PRs in the release. Then
have a look at the changes for each PR, with a view to helping me define what should be part of the
rollout watch. The directory we are currently in contains the source code for the release in various
crates, with the RC branches checked out.

For verification, we may need to develop some ad-hoc tools or use commands in `ant-fleet` or
`saorsa-deploy`, or just provide instructions agents can use to perform the verification. The source
code for both tools has been added to this session.

`ant-fleet` administers the production fleet. Where both tools have a command, use the one in
`ant-fleet`. These commands only read:

- `ant-fleet rollout-watch` reports how far the rollout has got, and how the new version compares
  with the old.
- `ant-fleet webrtc-coverage`, `webrtc-handshake-warns` and `sctp-association-errors` each check one
  aspect of the new version.
- `ant-fleet rss-slope` reports how fast the nodes' memory is growing. It is a record, not a check.
- `ant-fleet bootstrap status` reports on the production bootstraps.

Its `README.md` describes each command and what its results mean.

The logs for our own fleet are available in an Elasticsearch instance. That can be accessed via this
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

We can potentially use both of these data sources as part of any verification processes.

What we will be aiming to do is update the description of the rollout watch issue, `V2-1297`, with
our verification instructions.
