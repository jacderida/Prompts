---
name: plan-testnet-experiment-grill
description: Grill the user to design an experiment made of several testnet runs that together
answer one question, such as which change caused a regression. Tests whether each proposed run earns
its place, groups the runs into stages, and creates the issues for one stage: a base run written in
full, the other runs derived from it, one comparison issue and a follow-up planning issue for the
next stage. Run it on the experiment's planning issue, and again on each follow-up planning issue.
For a single run, with or without one reference run, use `plan-testnet-grill` instead. Use a
powerful model for this session.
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

Facts are found by reading. Do not build, cherry-pick or deploy anything in this session to find
one, such as whether a set of changes applies cleanly to an older version. Where a run depends on
a fact like that, propose an issue that establishes it and blocks the run.

The session is done when the frontier is empty: every branch of the design tree visited, nothing
left silently assumed. Do not act on it until the user confirms you have reached a shared
understanding.

The interview goes in phases, set out under "The phases" below. I cannot judge a whole experiment
in one sitting, so show me only what the current phase needs. These rules take precedence over
asking the whole frontier in one round:

- Do not start a phase until I have agreed the one before it. When a phase is settled, say so in
  one line and move on.
- Keep each round to the current phase, and to five questions at most. If the frontier is larger,
  ask first the questions that the others depend on.
- Put at most one table in a message, and keep it to what that message asks me to decide. A message
  that asks me to decide something should fit on one screen.
- Do not show a draft of something a later phase settles, such as outcomes or thresholds while we
  are still agreeing the runs. Keep it in your notes until its phase.

Use fairly simple prose without excessive use of parentheses. I know the domain but may not have
written the changes involved. Hold your first message until you have gathered the facts the first
phase needs, including waiting for any delegated agents to finish.

---

I need to plan an experiment: several testnet runs that together answer one question. Read Linear
issue `LINEAR_ISSUE_NUMBER`, with its comments and relations. It is a planning issue, usually in the
`Planning` project. It gives the question, what is known so far and usually a list of proposed runs.
The source code for the crates involved is in this directory. A run may use a released version, a
branch, or a set of changes applied to an older version.

If `LINEAR_ISSUE_NUMBER` is not `In Progress` you should change its status now as we begin the
planning.

Each run needs a specification that follows the template at:

```
/home/chris/dev/gitlab.com/autonomi-private/antops/.claude/skills/run-testnet-from-issue/testnet-run-spec.md
```

Read it now, before the interview. Every run issue must follow it exactly. If the file does not
exist, stop and tell me to update my antops checkout with `git pull`.

### Terms

- A **run** is one testnet deployment with one build. Each run differs from the run it is read
  against in one thing only.
- The **base run** is the run the others are copied from. It is usually the baseline that the
  others are compared with.
- The **decision table** lists, for each run or pair of runs, the outcomes it can have, what each
  outcome would mean, and what we would do next.
- A **stage** is a set of runs that can all be specified now, because none of them depends on the
  result of another run in the set. A stage ends when its results have been read and used to decide
  the next stage, if there is one.

### Which session this is

This prompt plans one stage. Work out which from the issue:

- **The first stage.** The issue describes the problem and proposes runs. Design the whole
  experiment, as below, and create the issues for the first stage only.
- **A later stage.** The issue is a follow-up planning issue that an earlier session of this prompt
  created. Its description carries the question, the runs so far, the controls, the decision table,
  an outline of later stages and a section `Result of the previous stage`. If that section still
  says the stage has not been read, stop and tell me to run `testnet-experiment-readout` on the
  comparison issue first. Otherwise start from that result. Do not read the earlier runs' results
  comments or run directories: the readout has done that. Read the earlier planning issue's summary
  comment, and its document if it has a `**Document:**` line, following "Reading a document" in
  `~/projects/Prompts/reference/design-store.md`.

  The outline is a proposal, not a decision. Decide the next stage with me from the result: confirm
  the outline, change it, add a run nobody anticipated, or conclude that the experiment has its
  answer. If no run is needed, create no issues, say so in the summary comment and finish.
  Otherwise go through the phases below for the runs of this stage. Phase 1 starts from the
  outline's runs for the result we got, and what earlier sessions settled is not asked again.

### The phases

**Phase 1: the runs.** This phase only establishes what the runs are. Open with the question in one
or two sentences, then one table of the runs the issue proposes: a short name for each, the build
of each binary, what the run varies and the run it is read against. Under the table, give one line
for each run whose build does not exist yet or that you could not make sense of. Show nothing else:
no outcomes, thresholds, stages or controls, and no view yet on whether a run is worth having. The
rounds in this phase are about whether the table describes the runs I have in mind. Check by
reading that each build exists, that a released client can talk to the node version it is paired
with, and that the tool can deploy the combination. The phase ends when I agree the list.

**Phase 2: the stages.** One table: each run, whether it belongs in this stage or a later one, and
the reason in a few words. Apply one rule to each run. It belongs in this stage if it is worth
running whatever the other runs show, and everything needed to specify it is known today. Otherwise
it belongs to a later stage. If the issue already groups the runs, test that grouping against the
rule. I may move a run forward to save a round trip, at the risk of wasting it. Then settle whether
the runs of this stage are launched together or one after another, with the number of testnets
that may be up at once and what that costs.

A run in a later stage gets one line only: the condition under which it would be run. Do not
evaluate or specify it. That is for the session that plans its stage.

**Phase 3: whether each run earns its place.** Take the runs of this stage one at a time. For each
run, in one message:

- its possible outcomes, four at most, with what each would mean and what we would do next;
- any figure an outcome needs, such as how much slower counts as slower, as a question with your
  recommendation, so that the result is not argued over afterwards;
- your recommendation: keep it, drop it or change it. A run whose outcomes all lead to the same
  next step tells us nothing we would act on, so recommend dropping it.

Wait for my answer before the next run. Runs that are repeats of each other can share a message.

After the last run, raise what is missing, one gap at a time, each as a question with your
recommendation: add a run, or accept not knowing.

- An outcome with no next step. One that is often missed is the effect not reproducing at all.
- Two candidate explanations that no run tells apart, including ones outside the builds, such as
  the environment or the measurement itself.
- A missing cell where the runs form a grid, such as node version against client version.

A run we add goes back through phase 2 and this phase. The decision table is the record of what we
agreed run by run. Do not show it whole for approval. Write it into the issues and the summary
comment at the end, and show it only if I ask.

**Phase 4: controls, confounds and noise.** Everything that is not being varied is the same in
every run: the profile and shape, the `saorsa-deploy` version, the chain, the durations and
windows, the client load, the regions and providers. Give the list of what is held the same for me
to confirm. Then take what cannot be held the same, such as the time of day or a provider's
condition, one question each: running the runs at the same time, repeating a run, or accepting it
and saying so. Find what earlier runs of the same shape show about the difference between two runs
of the same build, and settle whether any run needs repeating before a difference can be believed.

**Phase 5: what the comparison reads.** Which figures answer the question, from which window of
each run, and how they are read. What makes a run unusable, such as a chain restart or an upgrade
part way through. What each run retains for the comparison, and what a later stage will need from
this stage's runs, such as the base run's registry id or a retained stack. Anything kept for a
later stage bills until that stage is over, so agree it explicitly.

Then specify the stage, as the sections below describe. A build that does not exist yet needs an
issue that makes it, as under "Other issues".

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

### Limits of this session

This session designs the experiment and specifies one stage. It does not specify later stages.

If the stage as agreed has more runs than this session can derive and check with care, say so. As
a guide, that is more than four. Propose moving the least valuable run to the next stage.

### Run issues

Each run is an issue in the `Testnet Runs` project, written to run unattended, with the `afk` label
and a model label. Agree the model label for each with me, recommending one by the anticipated
complexity of the run. Title them as "Issue titles" describes.

Some things to bear in mind for the specification:

- The deployment tool deploys the testnet with the builds the issue names. You do not need to
  include anything about deployment in the procedure, so you can assume a running testnet.
- The deployment provides continuous uploads and downloads for the duration of the run.
- You can look at some deployment manifests to get an idea of how the deployments are shaped.

**The base run.** Write it in full with me, as a single run would be planned. Its `Purpose` names
the experiment's question and `LINEAR_ISSUE_NUMBER`. In a later stage the base run already exists:
read it from Linear and do not rewrite it.

**The derived runs.** Every other run in the stage is a copy of the base run with agreed changes.

1. For each derived run, show me the list of what will differ from the base: the deployment name
   and what follows from it, the build, and anything else the run needs. Wait for me to agree it.
   Anything on the list beyond the name and the thing being varied is a confound: say so.
2. Save the base run's description, as it is in Linear, to a file in the scratchpad. For each
   derived run, copy the file and make only the agreed replacements. Do not write a derived run
   from memory.
3. Run `diff` on the copy against the base. If it shows anything that is not on the agreed list,
   fix it before you create the issue.
4. Create the issue from the copy.

In a later stage, a derived run may need a change to something that was controlled, such as a
newer `saorsa-deploy` version. That breaks its comparison with the earlier runs. Put it to me as a
decision: accept it and record the confound, or run the base again.

**A run that needs planning of its own.** A run that cannot be derived from the base by a few
agreed changes, because it needs a different shape, a different procedure or a tool change of its
own, is not planned here. Raise it as a `hitl` issue in the `Planning` project whose first line is
`` **Prompt to use:** `plan-testnet-grill` ``. Its brief names the base run issue, what must stay
identical to it, and the question the run answers. Leave it out of this stage's comparison, and name
it in the follow-up planning issue so that the next session reads its result.

### The comparison issue

Each stage has one comparison issue. It is carried out unattended once the stage's runs have
finished. It deploys nothing: it reads the runs, evaluates the rules and reports which outcome in
the decision table the results match.

A comparison is carried out as a maintenance run, not as a testnet run. antops refuses a
`maintenance-run` job for an issue outside the `Maintenance Runs` project, and the runner abandons
an issue that lacks the sections it needs, so:

- It goes in the `Maintenance Runs` project, with the `afk` label and a model label agreed with me,
  and is titled `Comparison: <the question it answers>`, as "Issue titles" describes. Its command
  in the coordination issue is `antops submit maintenance-run <issue>`.
- It runs `saorsa-deploy`, so it must meet what the maintenance runner asks of such an issue. Read
  these two files before you write it, and follow them exactly. The first has the rules for any
  registered tool, and the second has the facts about `saorsa-deploy`:

  ```
  /home/chris/dev/gitlab.com/autonomi-private/antops/.claude/skills/run-maintenance-from-issue/tools.md
  /home/chris/dev/gitlab.com/autonomi-private/antops/.claude/skills/run-maintenance-from-issue/tools/saorsa-deploy.md
  ```

  If either file does not exist, stop and tell me to update antops by running `just install` in my
  antops checkout. The rules ask for an exact `saorsa-deploy` version, which is the one the runs
  used. A comparison can destroy retained stacks, so it counts as a run that changes something, and
  needs the headings `## Purpose`, `## Target`, `## Procedure`, `## Preconditions`,
  `## Validation`, `## Stop conditions` and `## Hard ceiling`. Agree the hard ceiling with me.
- `## Target` names the deployments the comparison reads and the retained stacks it may destroy.
  The runner touches nothing the issue does not name.
- `## Procedure` gives every command literally, checked against the tool's `--help`. Add a
  `## Rules` section: each rule compares one run with the run it is read against, using the
  threshold from the decision table, and is `PASS`, `FAIL` or `NOT ASSESSED`.
- A run that was abandoned, or that did not produce its measurement, makes the rules it feeds
  `NOT ASSESSED`. The comparison still runs.
- `## Validation` checks that the comparison was carried out, not what it found: every figure was
  computed or recorded as not assessed, the comment was posted, and what was to be destroyed is
  gone. A rule that fails is a finding, not a failed check. The job's verdict then says whether the
  comparison completed, and the rules say what it showed.
- Tell the runner what its results comment must hold beyond the usual: the result of each rule
  with its measured value and threshold, and then, under a heading `Outcome`, the row of the
  decision table that the results match, or that no row matches. It does not recommend what to do
  next. That is for the readout.
- It destroys what the runs retained for it, unless a later stage needs it. The runner destroys
  only what the issue states exactly, so give each destroy command and what to verify afterwards.
- Every run in the stage blocks it.

An earlier `Comparison: ...` issue in `Testnet Runs` shows the kind of inputs, rules and commands a
comparison needs. Do not copy its project or its headings.

### Other issues

- **Tool changes.** If the deployment tool needs a change, raise it in the `Infrastructure
  Extensions` project, written to be carried out unattended, with the `afk` label and a model label
  chosen by how comprehensive the change is.
- **Maintenance runs.** Work that is neither a run nor a tool change, such as publishing a build a
  run depends on or removing what a run left behind, is a maintenance run: one issue per step,
  however small. It goes in the `Maintenance Runs` project, is `afk`, and carries the hard ceiling
  and the other sections that `production-maintenance-issue-grill` describes. Ask what must exist
  before each run starts and what must be removed after it. Agree the model label for each.
- **A build that takes a person.** If a build is better made with me, such as changes carried
  through several crates onto an older version, raise it as a `hitl` issue whose first line is
  `` **Prompt to use:** `hitl-task` ``.

Block each run on the issues that must come before it. Where one of them writes a value into a run
issue, such as a commit SHA, say so in the coordination issue.

### The follow-up planning issue

Every stage ends with a decision about what comes next, so always raise this issue, unless I
decline it. It is a `hitl` issue in the `Planning` project, blocked by the comparison issue, and its
first line is:

```
**Prompt to use:** `plan-testnet-experiment-grill`
```

The next session starts with no knowledge of this one, so the issue must stand on its own. Give its
description these sections, in this order:

- `Experiment`: the question and what counts as an answer, with a link to `LINEAR_ISSUE_NUMBER` and
  to any earlier planning issue of the experiment.
- `Runs so far`: a table of every run of the experiment, with its issue, deployment name, what it
  varies and the run it is read against. Say which is the base run.
- `Controls`: what every later run must keep the same, and the confounds already accepted.
- `Decision table`: as agreed, with thresholds.
- `Later stages`: the outline. Each candidate run and the condition under which it would be run.
- `Kept for later stages`: anything retained and still billing, with the command that removes it.
  "Nothing" if there is nothing.
- `Result of the previous stage`: write "Not read yet. Run `testnet-experiment-readout` on
  <comparison issue> when it has finished." The readout session replaces this.

### The coordination issue

Propose a coordination issue for the stage. I may decline it, but you must propose it. It is a
`hitl` issue in the `Infrastructure Extensions` project, titled `Coordination: <subject>`, labelled
`coordination` as well as `hitl`, and related to every issue it lists. Its first line is:

```
**Prompt to use:** `coordinate-watch`
```

Agree its model label with me. Recommend the newest Opus in Linear's `model` group. Its description
has these sections, in this order:

- `Summary`: the question, the runs in this stage and what each contributes, in a few lines.
- `Issues`: a table with the columns order, issue, kind (`afk` or `hitl`), model, run with and
  blocked by. The `run with` cell is the exact `antops submit <job type> <issue>` command for an
  `afk` issue, with the job type its project calls for (`testnet-run`, `maintenance-run` or
  `repo-change`), and `hitl-task` for a `hitl` one. The comparison's job type is
  `maintenance-run`. Give issues that can run at the same time the
  same order number. The follow-up planning issue is not in the table: name it in one line under
  the table as not part of this coordination.
- `Order`: what must happen in what order and why, how many testnets may be up at once, and
  anything one issue writes into another. Say that each run ends in `In Review`, and that I move it
  to `Done` to accept it as a run of the experiment, which is what releases the comparison.
- `Reading the results`: three lines. A run that ends in anything but a clean pass is read with
  `testnet-run-analysis` on that run issue. The comparison is read with
  `testnet-experiment-readout` on the comparison issue. The coordinator reports verdicts and does
  not explain them. Then name any run whose expected verdict is not `PASS`, such as a run that is
  expected to reproduce a regression.
- `Checks to make by hand`: a checklist, each item saying which issue it follows and what to look
  at.
- `Done means`: the comparison is `Done` and the readout has been posted.

The coordination issue lists the issues that carry out this stage. It does not list
`LINEAR_ISSUE_NUMBER`, the follow-up planning issue, or a run that went to planning of its own.

Once the coordination issue exists, put it on my list for today. If the `workday` command is
available, run `workday add <identifier> --source planning` with the coordination issue's identifier.
If there is no `workday` command, skip this step without mentioning it. If the command fails, say so
in your final summary and carry on; it must never stop the session.

### Finishing

When the issues have been created, add a comment to `LINEAR_ISSUE_NUMBER` with a human-readable
summary of the session. A later session builds the experiment's document from this comment, so give
it exactly these headings, in this order:

- `Question`: the question, and what counts as an answer.
- `Issues`: each issue we created, with a link, its role and any blocking relationships between
  them. The role is one of `base run`, `run`, `comparison`, `tool change`, `maintenance run`,
  `coordination` or `follow-up planning`. Say whether a maintenance run comes before or after the
  runs. Use these words exactly and do not invent others. In a later stage, list the existing base
  run too, and say that it already ran.
- `Changes being evaluated`: the candidate explanations and the changes or versions behind each, in
  simple prose, corrected for anything we learned in the session, with a link to each PR.
- `Runs`: a table of the runs in this stage: the run, its issue, its deployment name, the build of
  each binary, what it varies and the run it is read against.
- `Controls`: what is held the same in every run, then each confound and how it is handled.
- `Decision table`: each outcome, what it means and the next step, with thresholds.
- `Stages`: this stage, then the outline of later stages with the condition for each.
- `Results so far`: what earlier stages showed, with a link to each comparison issue. "None" in
  the first stage.
- `Decisions`: the decisions we made in this session.
- `Out of scope`: anything we considered and left out of the experiment.

Then set `LINEAR_ISSUE_NUMBER` to `Done`. Do not write the document yourself. Finish by telling me
to run the `testnet-experiment-document` prompt on `LINEAR_ISSUE_NUMBER`, which produces it in its
own session, and `coordinate-watch` on the coordination issue once the runs are submitted.
