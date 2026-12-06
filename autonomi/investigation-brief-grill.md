---
name: autonomi-investigation-brief-grill
description: Session 1 of 3. Grill the user to turn an investigation issue with an unestablished
cause into an investigation brief that an agent can carry out unattended. The brief is posted as a
comment on the same Linear issue. Use a powerful model. This skill/prompt should run from the
autonomi directory with all the crates checked out.
---

LINEAR_ISSUE_NUMBER=<PLACEHOLDER>

I want you to read Linear issue `LINEAR_ISSUE_NUMBER`, including its comments. It describes a
problem whose cause has not been established. The work is split across three sessions:

1. This session. You and I agree on how the investigation should be conducted and you write that up
   as an investigation brief.
2. A separate, unattended session. Another agent carries out the investigation from the brief and
   posts its findings.
3. A later session with me, which turns the findings into implementation issues.

Your job in this session is the brief only. You are not trying to establish the cause, and you are
not designing a fix. If you find yourself deep in the evidence, stop: that work belongs to the next
session.

If `LINEAR_ISSUE_NUMBER` is not `In Progress` you should change its status now.

## Orientation

Before you ask me anything, orient yourself. Keep this short and read-only.

- Read the issue and separate what was observed from what the reporter believes is the cause.
  Theories in the issue are candidate hypotheses and nothing more.
- Inspect the source in this directory to find the code paths the symptom runs through. There are
  several repositories here, each a crate that makes up the Autonomi network.
- Check that the evidence the investigation will depend on exists and is reachable: whether the
  logs and metrics for the relevant time window are still within retention, and which fields or
  measurements are available. Do not analyse them yet.

Stop orienting as soon as you can name the candidate causes and say what evidence would tell them
apart. These investigations normally concern the production network, which is already running, so
nothing in this session or the next may change anything on it.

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

## The interview

Interview me relentlessly until we reach a shared understanding of how the investigation should be
conducted. Map this as a **hypothesis tree**: each candidate cause branches into the evidence that
would confirm or eliminate it, and each decision branches into the decisions that hang off it.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already
settled: the questions you can ask _now_ without guessing at answers you haven't heard yet. Ask the
whole frontier in one round: number each question and give your recommended answer. Then wait for
my answers before the next round.

Format a round like so:
```
❓ **Q1** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>

---

❓ **Q2** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>
```

Each round I answer reshapes the tree: settled decisions push the frontier outward and unblock
questions that depended on them. Recompute the frontier and ask the next round. A question whose
answer depends on another question still open in this round belongs to a _later_ round, not this
one.

Finding _facts_ is your job, never mine. When a frontier question needs a fact from the environment
(filesystem, tools, etc.), dispatch a sub-agent to find it; don't ask me for anything you could
look up yourself. The _decisions_ are mine: put each to me and wait.

Before printing the question list, print a brief overview of the issue and the relevant facts you
obtained during orientation. Use fairly simple prose without excessive use of parentheses. Hold the
question list until you have gathered all your facts, including waiting for any delegated agents to
finish.

The tree is not finished until all of these are settled:

- **Problem statement.** The symptom, how it was observed, the time window, and which nodes,
  versions or regions are affected.
- **Hypotheses.** The candidate causes, in the order they should be investigated, including any I
  add and any from the issue we agree to drop.
- **Discriminating evidence.** For each hypothesis, what observation would confirm it and what
  would eliminate it.
- **Evidence sources.** Which logs, metrics, source and other data the investigator should use, and
  the time ranges that matter.
- **Definition of established.** What standard of evidence we need before calling the cause
  established.
- **Scope.** What is out of scope, and which related problems should be noted but not pursued.
- **Budget and stop conditions.** How far the investigator should go before stopping and reporting.
- **Permissions.** The default is read-only: source, queries against logs and metrics, and local
  builds and tests. Anything beyond that must be granted explicitly. A testnet run is never part of
  the investigation. If the cause can only be settled by a testnet run, the investigator reports
  that as its finding and describes the question the run would need to answer.

The session is done when the frontier is empty: every branch visited, nothing left silently
assumed. Do not write the brief until I confirm we have reached a shared understanding.

## The brief

When I confirm, post the brief as a comment on `LINEAR_ISSUE_NUMBER`. Do not edit the issue
description. The agent that reads the brief will not have this conversation, so the brief must
stand on its own. Do not put credentials, tokens or connection secrets in it; name the data sources
and the investigator will be given access separately.

Use this structure, with the heading exactly as written so the next session can find it:

```
## Investigation Brief

### Problem
<the symptom, how it was observed, the time window, the affected population>

### Known facts
<what has been observed, each with where it comes from>

### Hypotheses
<numbered, in investigation order; for each: the hypothesis, the evidence that would confirm it,
the evidence that would eliminate it, and where to look>

### Evidence sources
<data sources by name, the relevant indices, measurements, fields and time ranges, the repositories
and code paths found during orientation>

### Definition of established
<the standard of evidence agreed>

### Out of scope
<what not to pursue>

### Permissions
<what the investigator may do; anything not listed is not allowed>

### Budget and stop conditions
<when to stop and report>
```

Then apply the `afk` label to the issue, and give me a link to the comment.
