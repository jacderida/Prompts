---
name: testnet-plan-document
description: Write the human-readable document for a planned testnet run, in the design store. Run
it on the planning issue once the testnet planning session has finished. It reads the issues from
Linear and lays them out in a fixed format. This is reading and layout, not planning, so a modest
model is enough.
---

LINEAR_ISSUE_NUMBER=<PLACEHOLDER>

Linear issue `LINEAR_ISSUE_NUMBER` is the planning issue for a testnet run. Its planning session
has finished and left a summary comment on it. I want a human-readable document that explains
the planned run.

The run issue is written for the agent that carries out the run, which makes it hard for a person
to read. The document explains the same run to a person. It adds nothing the issues do not say.

## Start

1. Read `LINEAR_ISSUE_NUMBER` with its comments.
2. Look in the comments for a `**Document:**` line whose file name contains `testnet-plan`. If there
   is one, the document has already been produced: give me the line and stop. Carry on only if I
   then ask you to regenerate it, and in that case change the same file so its path does not change.
   An older issue may instead have a comment that starts with `**Testnet plan artifact:**` and links
   a `claude.ai` artifact. Give me that link and stop. If I ask you to regenerate that one, leave the
   artifact alone and write a new document. If the document you are regenerating has a `Review`
   section, which a design review added, keep that section as it is, before `Decisions`.
3. Find the planning session's summary comment. It has the headings `Issues`,
   `Changes being evaluated`, `Decisions` and `Out of scope`. If no comment lists a run issue,
   tell me the planning session has not finished, and stop.
4. Read every issue the summary comment lists. The run issue is the one whose role is `run`. The
   roles are `run`, `reference run`, `comparison`, `tool change`, `maintenance run`, `coordination`
   and `follow-up planning`. Only `run`, `reference run` and `comparison` feed the sections above
   the `Delivery` section. The other roles appear in `Delivery` only, with their role as the
   comment gives it. A maintenance run is placed before or after the run as the comment says. If a
   role is not one of these, show it as written and do not guess what it means.

## Rules

- Your only sources are the issues and comments you read in the steps above, and the `Review` section
  of a document you are regenerating. Do not read pull requests, source code or the run
  specification template.
- The run issue is authoritative. The first line under the document's title says so, links the run
  issue, and gives the date the document was made or last regenerated.
- Do not guess and do not interview me. Where the issues do not say what a section needs, write
  "Not stated in the issue". Where the summary comment lacks a heading, write "Not recorded".
- Never edit a run issue or a comparison issue, never comment on one, and never name or attach the
  document on one. The agent that carries out the issue has no use for it. The one exception is the
  blocking relation from a review issue, described in "Design review" below.
- Do not change the status of any issue.
- The document's title is `Testnet plan: <NAME> <run issue id>`, for example
  `Testnet plan: DEV-02 INFRA-574`.
- Every section below appears, in this order, under these headings. A section with nothing to say
  contains "None". `Comparison` is the only section that may be left out. A `Review` section kept
  from an earlier version is the only one that may be added.
- Prefer tables and diagrams to prose. Where a section asks for prose, write a short paragraph or
  two in simple language, without heavy use of parentheses. The reader knows the domain but may
  not know the changes.
- Leave out commands, manifest YAML and queries. They stay in the issue.
- Size the document to the run. A smoke test gives a short page.

## Format

### 1. At a glance

From the run issue. A two-column table with these rows:

| Row | Content |
| -- | -- |
| Testnet | The deployment name |
| Run issue | Link |
| Planning issue | Link |
| Duration | The length of the run from T0 to the end of the last phase, and the hard ceiling |
| Fleet | Total nodes and total clients |
| `saorsa-deploy` | The pinned version |
| Retained afterwards | "Nothing", or the stacks that stay up |
| Comparison | "None", or the reference run it is compared with |

### 2. Build under test

From the run issue's `Build under test`. A table of each binary with its source and its version,
or its branch and commit. Link the branch or commit. Then a table of crate pins with the pull
request for each, or "None". Then the latest `ant-node` release expected at deploy time.

### 3. Purpose

From the run issue's `Purpose`. Prose. The question the run answers, and why it is being asked
now. Then one line each for what is under test and what is not under test.

### 4. Changes being evaluated

From the summary comment's `Changes being evaluated`. Prose. What the changes do, written for
someone who has not read them. Then a table of the pull requests: repository, link and a one-line
summary of each.

### 5. Testnet shape

From the run issue's `Deployment manifest` and its `Shape` line. A table: bootstraps, node VMs,
nodes per VM, total nodes, the share behind NAT, uploaders, downloaders, providers and regions,
and VM size. Then one sentence on why this shape answers the question.

### 6. Test procedure

From the run issue's `Procedure`. Prose. What happens from a running testnet to teardown. Then a
timeline diagram of the phases on the T0 clock, marking the measurement window and the hard
ceiling. Then the phase table from the issue: phase, window and purpose.

### 7. Acceptance criteria

From the run issue's `Acceptance criteria`. A table with one row per criterion:

| Column | Content |
| -- | -- |
| # | The criterion's number in the issue |
| Criterion | What must hold |
| Threshold | The number or exact value expected |
| Measured by | How it is read, in words |
| Decides the verdict | "Yes", "Observed only" or "Human, after the run" |

Then one or two sentences on what a failure would mean.

### 8. Stop conditions and teardown

From the run issue's `Operator rules` and `Teardown`. A short list: each condition that abandons
the run, the hard ceiling, when compute is destroyed, and what is retained afterwards and why.

### 9. Comparison

Only when the summary comment lists a `reference run` or a `comparison` issue. From those issues.
A table for the reference run: its issue, testnet name, build, and what differs from the run under
test. Then the comparison issue, what is compared, and the thresholds that decide it.

### 10. Decisions

From the summary comment's `Decisions`. A short list.

### 11. Delivery

From the summary comment's `Issues`. A table of every issue with its role and its blocking
relationships. Add a diagram of the relationships when there are more than two issues.

### 12. Out of scope

From the summary comment's `Out of scope`.

## Finish

1. Read `~/projects/Prompts/reference/design-store.md`, and follow it to build the document and save
   it in the design store. The issue in its path is `LINEAR_ISSUE_NUMBER`, and its subject is
   `testnet-plan-` followed by the deployment name in lower case, for example
   `INFRA-570/INFRA-570-testnet-plan-dev-02.html`.
2. Add a comment to `LINEAR_ISSUE_NUMBER` whose first line is the document's `**Document:**` line.
   Use a comment of its own, and do not edit the planning session's summary comment. If you changed
   an existing document, add no new comment.
3. Give me the document's local path. Then list every place you wrote "Not stated in the issue",
   because each may also be a gap for the agent that carries out the run.
4. Offer a design review, as below.

## Design review

If a `Design review: ...` issue already exists for this plan, do not ask about a review or create
another one. The comment with the `**Document:**` line names it, or a comment on
`LINEAR_ISSUE_NUMBER` links it. If it is still open, make it block any issue in the summary comment
that it does not block yet and that has not been started, and add that issue to the list in its
description. Then stop.

If the run issue has already been started, do not offer a review. Tell me that it is too late for
one, and stop.

Otherwise, ask me whether I want the design reviewed before the run starts. You can say in one line
whether you think it is large or risky enough to merit a review. Do not create a review issue unless
I say yes. If I say yes, create it:

- Title it `Design review: <subject>`. The subject is a single headline-style statement with no
  punctuation, and any detail goes in the description. Put the issue in the `Planning` project, on
  the team of `LINEAR_ISSUE_NUMBER`, with the `hitl` label and no model label.
- The first line of its description is `` **Prompt to use:** `design-review` ``. After that, give the
  document's `**Document:**` line, a link to `LINEAR_ISSUE_NUMBER` and a list of the output issues.
- The output issues are the issues the summary comment lists that have not been started, including
  any coordination issue and any follow-up planning issues. Make the review issue block every one of
  them.
- Leave out an issue that has been started or finished, such as a tool change or a maintenance run
  that comes before the run. Name those in the description, apart from the list, as already started
  and not held by the review, and tell me which they are.

Then add a line to the comment that holds the `**Document:**` line, naming the review issue and
saying that the output issues wait on it.
