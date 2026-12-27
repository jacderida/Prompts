---
name: testnet-experiment-document
description: Write the human-readable document for one planned stage of a testnet experiment, in
the design store. Run it on the experiment's planning issue once its
`plan-testnet-experiment-grill` session has finished. It reads the issues from Linear and lays them
out in a fixed format, and reports any difference between the runs that the plan does not account
for. This is reading and layout, not planning, so a modest model is enough. For a single planned
run, use `testnet-plan-document` instead.
---

LINEAR_ISSUE_NUMBER=<PLACEHOLDER>

Linear issue `LINEAR_ISSUE_NUMBER` is a planning issue for a testnet experiment: several testnet
runs that together answer one question. Its planning session has finished and left a summary
comment on it. That session planned one stage of the experiment. I want a human-readable document
that explains the experiment and the stage that was planned.

The run issues are written for the agent that carries out each run, which makes them hard for a
person to read, and they are nearly identical to each other. The document explains the experiment
to a person: the question, how the runs differ, and what each result would mean. It adds nothing
the issues do not say.

## Start

1. Read `LINEAR_ISSUE_NUMBER` with its comments.
2. Look in the comments for a `**Document:**` line whose file name contains `testnet-experiment`.
   If there is one, the document has already been produced: give me the line and stop. Carry on
   only if I then ask you to regenerate it, and in that case change the same file so its path does
   not change. If the document you are regenerating has a `Review` section, which a design review
   added, keep that section as it is, before `Decisions`.
3. Find the planning session's summary comment. It has the headings `Question`, `Issues`,
   `Changes being evaluated`, `Runs`, `Controls`, `Decision table`, `Stages`, `Results so far`,
   `Decisions` and `Out of scope`. If no comment has them, tell me the planning session has not
   finished, and stop. If the comment has only `Issues`, `Changes being evaluated`, `Decisions` and
   `Out of scope`, the issue planned a single run: tell me to run `testnet-plan-document` on it,
   and stop. If the comment says the session created no issues, because the experiment had its
   answer, tell me there is no stage to document, and stop.
4. Read every issue the summary comment lists. The roles are `base run`, `run`, `comparison`,
   `tool change`, `maintenance run`, `coordination` and `follow-up planning`. Only `base run`, `run`
   and `comparison` feed the sections above the `Delivery` section. The other roles appear in
   `Delivery` only, with their role as the comment gives it. If a role is not one of these, show it
   as written and do not guess what it means.
5. If the issue's description or the summary comment names an earlier planning issue of the same
   experiment, look in that issue's comments for its `**Document:**` line. Do not read that
   document. It is only linked from this one.

## Rules

- Your only sources are the issues and comments you read in the steps above, and the `Review`
  section of a document you are regenerating. Do not read pull requests, source code or the run
  specification template.
- The run issues are authoritative. The first line under the document's title says so, links the
  base run issue, and gives the date the document was made or last regenerated.
- Do not guess and do not interview me. Where the issues do not say what a section needs, write
  "Not stated in the issue". Where the summary comment lacks a heading, write "Not recorded".
- Never edit a run issue or a comparison issue, never comment on one, and never name or attach the
  document on one. The agent that carries out the issue has no use for it. The one exception is the
  blocking relation from a review issue, described in "Design review" below.
- Do not change the status of any issue.
- The document's title is `Testnet experiment: <subject> <planning issue id>`, for example
  `Testnet experiment: rc.1 download regression INFRA-1058`. Take the subject from the question.
- Every section below appears, in this order, under these headings. A section with nothing to say
  contains "None". A `Review` section kept from an earlier version is the only one that may be
  added.
- Prefer tables and diagrams to prose. Where a section asks for prose, write a short paragraph or
  two in simple language, without heavy use of parentheses. The reader knows the domain but may
  not know the changes.
- Describe what the runs share once, from the base run. Do not repeat it for each run.
- Leave out commands, manifest YAML and queries. They stay in the issues.

## Checking the runs against each other

The experiment depends on each run differing from the base run only in what the plan says it
varies. While you read the run issues, compare each `run` with the `base run` on these: the builds,
the `saorsa-deploy` version, the manifest's shape and chain, the phases and their durations, the
acceptance criteria and what is retained. Note every difference that the summary comment's `Runs`
or `Controls` does not account for. Do not correct anything. You report these when you finish.

## Format

### 1. At a glance

A two-column table with these rows:

| Row | Content |
| -- | -- |
| Question | The question, in one sentence |
| Planning issue | Link |
| Stage | Which stage this is, and how many later stages the outline has |
| Runs in this stage | How many, with their deployment names |
| Base run | Link, and whether it runs in this stage or already ran |
| Comparison issue | Link |
| Launched | Together or one after another, and how many testnets are up at once |
| Duration | The length of one run from T0 to the end of its last phase, and the hard ceiling |
| `saorsa-deploy` | The pinned version |
| Retained afterwards | "Nothing", or what stays up and until when |
| Earlier stages | "None", or a link to each earlier planning issue with its `**Document:**` line |

### 2. The question

From the summary comment's `Question` and the base run's `Purpose`. Prose. What we are trying to
find out, why it is being asked now, and what will count as an answer. Then one line on what is
already known and one on what is only inferred, where the issues say.

### 3. Changes being evaluated

From the summary comment's `Changes being evaluated`. Prose. The candidate explanations, written for
someone who has not read the changes. Then a table of the pull requests: repository, link and a
one-line summary of each.

### 4. Runs

From the summary comment's `Runs` and each run issue's `Build under test`. A table with one row per
run in this stage, and a row for the base run if it already ran:

| Column | Content |
| -- | -- |
| Run | The deployment name, linked to its issue |
| Node build | Version, or branch and commit |
| Client build | Version, or branch and commit |
| What it varies | The one thing that differs from the run it is read against |
| Read against | The other run |

Where the runs form a grid, such as node version against client version, add a diagram of the grid
that marks which cells this stage runs, which already ran and which are not run.

### 5. Controls and confounds

From the summary comment's `Controls`. A short list of what is the same in every run. Then a table
of the confounds: what could not be held the same, and how it is handled.

### 6. Decision table

From the summary comment's `Decision table`. A table: the outcome, with its threshold, what it
means, and the next step. Then a diagram that leads from this stage's outcomes to the next steps.

### 7. Shape and procedure

From the base run issue's `Deployment manifest` and `Procedure`. A table of the shape: bootstraps,
node VMs, total nodes, the share behind NAT, uploaders, downloaders, providers and regions. Then a
timeline diagram of the phases on the T0 clock, marking the measurement window and the hard
ceiling. One sentence on why this shape answers the question. Keep this short: it is the same for
every run.

### 8. What the comparison reads

From the comparison issue. A table with one row per rule:

| Column | Content |
| -- | -- |
| Rule | Its name in the issue |
| Compares | Which run against which, and the figure |
| Threshold | The number or exact value |
| Feeds | The outcome in the decision table it bears on |

Then one or two sentences on what happens when a run was abandoned or a rule cannot be assessed.

### 9. Stages

From the summary comment's `Stages`. This stage in one line. Then a table of the later stages in the
outline: the candidate runs and the condition under which each would be run. Say that the outline is
decided again after this stage's result.

### 10. Results so far

From the summary comment's `Results so far`. A short list of what each earlier stage showed, with a
link to its comparison issue.

### 11. Stop conditions and teardown

From the base run issue's `Operator rules` and `Teardown`, and the comparison issue. A short list:
each condition that abandons a run, the hard ceiling, when compute is destroyed, what is retained
for the comparison and which issue destroys it, and anything kept for a later stage.

### 12. Decisions

From the summary comment's `Decisions`. A short list.

### 13. Delivery

From the summary comment's `Issues`. A table of every issue with its role and its blocking
relationships, and a diagram of the relationships.

### 14. Out of scope

From the summary comment's `Out of scope`.

## Finish

1. Read `~/projects/Prompts/reference/design-store.md`, and follow it to build the document and save
   it in the design store. The issue in its path is `LINEAR_ISSUE_NUMBER`, and its subject is
   `testnet-experiment-` followed by a few words for the subject in lower case, for example
   `INFRA-1058/INFRA-1058-testnet-experiment-rc1-download-regression.html`.
2. Add a comment to `LINEAR_ISSUE_NUMBER` whose first line is the document's `**Document:**` line.
   Use a comment of its own, and do not edit the planning session's summary comment. If you changed
   an existing document, add no new comment.
3. Give me the document's local path. Then list:
   - every difference between a run and the base run that the plan does not account for, from
     "Checking the runs against each other". Each one is a possible confound. Say "None found" if
     there are none.
   - every place you wrote "Not stated in the issue", because each may also be a gap for the agent
     that carries out a run.
4. Offer a design review, as below.

## Design review

If a `Design review: ...` issue already exists for this plan, do not ask about a review or create
another one. The comment with the `**Document:**` line names it, or a comment on
`LINEAR_ISSUE_NUMBER` links it. If it is still open, make it block any issue in the summary comment
that it does not block yet and that has not been started, and add that issue to the list in its
description. Then stop.

If any run issue of this stage has already been started, do not offer a review. Tell me that it is
too late for one, and stop.

Otherwise, ask me whether I want the design reviewed before the runs start. You can say in one line
whether you think the stage is large or costly enough to merit a review. Do not create a review
issue unless I say yes. If I say yes, create it:

- Title it `Design review: <subject>`. The subject is a single headline-style statement with no
  punctuation, and any detail goes in the description. Put the issue in the `Planning` project, on
  the team of `LINEAR_ISSUE_NUMBER`, with the `hitl` label and no model label.
- The first line of its description is `` **Prompt to use:** `design-review` ``. After that, give the
  document's `**Document:**` line, a link to `LINEAR_ISSUE_NUMBER` and a list of the output issues.
- The output issues are the issues the summary comment lists that have not been started, including
  any coordination issue and the follow-up planning issue. Make the review issue block every one of
  them.
- Leave out an issue that has been started or finished, such as a base run from an earlier stage, a
  tool change or a maintenance run that comes before the runs. Name those in the description, apart
  from the list, as already started and not held by the review, and tell me which they are.

Then add a line to the comment that holds the `**Document:**` line, naming the review issue and
saying that the output issues wait on it.
