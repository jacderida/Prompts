---
name: autonomi-investigation-findings-grill
description: Session 3 of 3. Grill the user on the findings of a completed investigation and turn
them into fully specified implementation issues that an agent can pick up and implement unattended.
Use a powerful model for this planning, then scale back to something smaller for the
implementation, which should be done in another session. This skill/prompt should run from the
autonomi directory with all the crates checked out.
---

LINEAR_ISSUE_NUMBER=<PLACEHOLDER>
IMPLEMENTATION_TEAM=<PLACEHOLDER>
IMPLEMENTATION_PROJECT=<PLACEHOLDER>
TESTNET_TEAM=<PLACEHOLDER>
TESTNET_PROJECT=<PLACEHOLDER>

I want you to read Linear issue `LINEAR_ISSUE_NUMBER` and its comments. It describes a problem
whose cause needed to be established. Two earlier sessions have already happened: one agreed an
investigation brief with me, and an unattended agent then carried out the investigation. Find the
most recent comment beginning `## Investigation Brief` and the most recent comment beginning
`## Investigation Findings`. If there are no findings, tell me and stop.

In this session we decide what to do about the findings. Usually that means one or more
implementation issues for a fix, each fully specified with no open questions, that an agent can
implement unattended. You did not conduct the investigation and neither did I, so neither of us
should take the findings on trust.

Production Elasticsearch environment variables:
```
ANT_PROD_01_ES_API_KEY
ANT_PROD_01_ES_URL
```

Production Influx environment variables:
```
ANT_PROD_01_INFLUX_API_KEY
ANT_PROD_01_INFLUX_URL
```

Production deployment inventory paths:
```
/home/chris/.autonomi/testnets/ant-prod-01/inventory.json
/home/chris/.autonomi/testnets/ant-prod-01/bootstrap-inventory.json
```
Only read those if you need some kind of access, e.g., SSH, to our production hosts.

## Check the findings first

Before you ask me anything, test the findings. This is read-only work.

- Identify the few pieces of evidence the conclusion depends on. Dispatch sub-agents to check each
  one independently: re-run the query, re-read the cited source at the cited version. Give each
  sub-agent the claim to check and where to look, but not the conclusion it is meant to support.
- Read the argument from trigger to symptom and look for the weakest step. Check whether anything
  listed under Inference is carrying more weight than it should, and whether some other cause
  would produce the same evidence.
- Inspect the source in this directory around the cause, so you understand what a fix would touch.
  There are several repositories here, each a crate that makes up the Autonomi network.

You are not re-running the investigation. If the findings do not hold up, the answer is a further
investigation, not for you to carry it out here.

## The interview

Interview me relentlessly until we reach a shared understanding. Map this as a **design tree**:
every decision branches into the decisions that hang off it.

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
look up yourself. Don't block on it: a running exploration is an unsettled prerequisite, so only
the questions downstream of it wait for the sub-agent to report; ask the rest of the frontier now.
The _decisions_ are mine: put each to me and wait.

Before printing the first question list, print a brief overview: the problem, the cause the
findings give, the verdict, and what your checks showed, including anything that did not hold up.
Use fairly simple prose without excessive use of parentheses. Hold the first question list until
you have gathered all your facts, including waiting for any delegated agents to finish.

**The first round is about the findings, not the fix.** The root of the tree is whether we accept
the cause, and everything else depends on it. Put that to me with your recommendation, along with
any doubts your checks raised. Do not ask fix design questions until it is settled.

What follows depends on that answer:

- **The cause is accepted.** Walk the design tree for the fix: the approach, where the change goes
  in which crates, behaviour at the edges, compatibility with nodes already running on the
  production network, rollout, tests, and how we will know the fix worked.
- **The cause is not yet established, and more desk investigation would settle it.** Agree with me
  what the next investigation should look at. The outcome is a new investigation brief, not a fix.
- **The cause can only be settled by a testnet run.** Agree with me the question the run needs to
  answer and the observations that would answer it. Testnet runs are planned in their own session,
  so do not design the test procedure here.
- **There are several plausible fixes and we need to try them.** Agree with me which to try, and
  what outcome would tell us each one worked. The outcome is one implementation issue per attempt.

The session is done when the frontier is empty: every branch of the design tree visited, nothing
left silently assumed. Do not create or change anything in Linear until I confirm we have reached a
shared understanding.

## Outputs

When I confirm, create whichever of these we agreed on.

**Implementation issues.** Create each in the `IMPLEMENTATION_PROJECT` project in the
`IMPLEMENTATION_TEAM` team with the `afk` label. The implementing agent will have the issue and the source, and nothing else:
not this conversation, and it should not need to read the investigation. Each issue must contain:

- The problem and its cause, stated plainly, with the key evidence.
- The change to make, by repository and code path, and the behaviour required afterwards.
- The decisions we made and the reason for each, so the agent does not reopen them.
- The tests to add or change.
- Acceptance criteria the agent can check for itself.
- What is out of scope.
- A link back to `LINEAR_ISSUE_NUMBER`.

There must be no open questions in it. If we agreed several attempts at a fix, say in each issue
that it is one of several and what result would count as success.

**A testnet issue.** If a testnet run is needed, either to settle the cause or to validate a fix,
create an issue in the `TESTNET_PROJECT` project in the `TESTNET_TEAM` team without the `afk`
label. State the question the
run must answer, the hypotheses or fix it concerns, and the observations that would answer it.
Leave the test procedure and acceptance criteria to the testnet planning session. If the run
validates a fix, mark it as blocked by the implementation issue. The first line of its description
must name the prompt for that planning session, in this exact form:

```
**Prompt to use:** `plan-testnet-grill`
```

**A further investigation.** If more desk investigation is needed, post a new comment on
`LINEAR_ISSUE_NUMBER` beginning `## Investigation Brief`, in the same structure as the existing
brief, carrying forward what is now known and what has been eliminated. Do not put credentials in
it. Then apply the `afk` label to `LINEAR_ISSUE_NUMBER`.

Finally, post a comment on `LINEAR_ISSUE_NUMBER` summarising what we decided, with links to every
issue you created, and link those issues to it. Ask me whether `LINEAR_ISSUE_NUMBER` should now be
closed.
