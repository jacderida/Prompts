---
name: testnet-experiment-readout
description: Explain what one stage of a testnet experiment showed, in plain language. Run it on
the stage's comparison issue once the comparison has posted its results. It reads the comparison,
the experiment's decision table and the verdict of each run, says which outcome the stage landed on
and how far to trust it, and then stays open to decide the next step. It does not diagnose a failed
run, which is the job of `testnet-run-analysis`, and it changes nothing unless asked.
---

LINEAR_ISSUE_NUMBER=<PLACEHOLDER>

Linear issue `LINEAR_ISSUE_NUMBER` is a comparison issue in the `Maintenance Runs` project. It
belongs to one stage of a testnet experiment: several runs that together answer one question. An
agent has carried the comparison out unattended and posted its results as a comment. That comment is written
for the record and is hard for a person to read. I want you to tell me, in plain language, what the
stage showed and what the experiment's decision table says to do next.

After your account, this session is where I decide the next step. Keep your reading summarised, so
the session has room left for that discussion.

## Start

1. Read `LINEAR_ISSUE_NUMBER` with its comments and relations.
2. Find the comparison's results comment. It gives a verdict, a result for each rule and an
   `Outcome`. The verdict says whether the comparison was carried out. The rules and the `Outcome`
   say what it found. If there is more than one, use the latest and say that there are others. If
   there is none, run `antops show LINEAR_ISSUE_NUMBER`, tell me the job's state, and stop.
3. Find the planning issue that planned this stage. It is a related issue in the `Planning`
   project, and the comparison's `Purpose` usually names it. Read its summary comment, which has
   the headings `Question`, `Issues`, `Changes being evaluated`, `Runs`, `Controls`,
   `Decision table`, `Stages`, `Results so far`, `Decisions` and `Out of scope`. If it has a
   comment with a `**Document:**` line, read the document if the file is on disk, following
   "Reading a document" in `~/projects/Prompts/reference/design-store.md`. If there is no planning
   issue, say so, and work from the comparison issue alone.
4. Read the follow-up planning issue that the summary comment lists. Its description holds the
   outline of later stages and a section `Result of the previous stage`.
5. For each run the comparison reads, read the run issue's status and the opening of its results
   comment: the verdict and the warnings. Look for a comment headed `Run analysis`, and read it if
   there is one. Read nothing else from the run.

## Rules

- **Do not diagnose a run.** Why a run failed, was abandoned or behaved oddly is the job of
  `testnet-run-analysis`, run on that run issue. Do not read a run's logs, its run directory or
  the body of its results comment. If the outcome depends on a run that ended in anything but a
  clean pass and has no `Run analysis` comment, say so, and recommend that I run
  `testnet-run-analysis` on it before I rely on this stage.
- The comparison's own run directory, which `antops show LINEAR_ISSUE_NUMBER` names, holds the
  figures it computed. Go to it only to check a figure in the comment that looks wrong, or to find
  one the comment leaves out. Search it with `grep` and `jq`, and say what you looked at.
- This session reads. Do not run `saorsa-deploy`, and do not touch any cloud provider, the registry
  database or S3. If the comment says resources may still be running, report that as of the
  comment's time, and offer to check only if I ask.
- Do not edit, comment on or change the status of any issue, and do not create one, until I ask
  you to in the discussion.
- Do not read pull requests or source code. The changes are described in the planning issue's
  summary comment.
- The decision table was agreed before the runs. Read the result against it as written. If you
  think the table is wrong for this result, give what it says first and then say where you would
  depart from it and why.
- Where the comparison and the decision table disagree about which outcome applies, say so and give
  both. Where neither says, write that it is not recorded. Do not guess.
- Write for someone who knows the domain but did not watch the runs. Be brief. Prefer tables and
  bullets of one line to paragraphs. Leave out commands and queries.

## The account

Print it in the session. Leave out a heading with nothing to say, except `Needs attention now`,
which says "None".

**1. Outcome.** One or two lines: which row of the decision table the stage landed on, in plain
words, and whether that answers the experiment's question, narrows it or leaves it open. If no row
matches, say that first.

**2. Figures.** A small table of the figures that decide the outcome: what is compared, the two
values, the difference, the threshold and the result. Leave out rules that do not bear on the
outcome.

**3. How far to trust it.** Bullets, most important first:

- a run that failed, was abandoned or left a rule `NOT ASSESSED`, and what that removes from the
  result;
- a control that was not kept: something that differed between two runs other than what the plan
  says they vary, such as a tool version, a region that was not available or a provider incident;
- a difference that is close to the threshold, or within the variation between runs that the plan
  recorded;
- warnings the comparison raised.

Write "Nothing found" if there is nothing.

**4. Needs attention now.** Bullets: stacks that were retained and are still billing, with what
the comparison says will remove them; a run still waiting in `In Review`; a run that needs
`testnet-run-analysis`.

**5. Next.** What the decision table gives as the next step for this outcome, and the runs the
outline has for it. Then your recommendation in one line. If the outcome is unclear, give a table of
options in place of the recommendation: the option, what it costs and what it would tell us. Do not
act on any of them.

### Asked for in the discussion

Do not print these unless I ask: every rule in full, the figures for each run on its own, the
stage told as a story, and the open questions the evidence cannot settle. Have them ready from your
reading.

## Discussion

Then wait for me. In the discussion:

- Answer from what you have read. Go back to the comparison's figures when a question needs it,
  and say what you looked at.
- When I ask you to act, these are the usual actions. Confirm each before you take it.
  - **Post the account on the comparison issue** as a comment of its own, headed `Stage readout`.
    Never edit the comparison's own comment.
  - **Record the result for the next stage.** In the follow-up planning issue's description,
    replace the text under `Result of the previous stage` with the outcome, the figures that
    decide it, the points from "How far to trust it", the direction we agreed, and links to the
    comparison issue and the `Stage readout` comment. If we agreed a change to the outline, update
    `Later stages` to match. Update `Runs so far` and `Kept for later stages` if this stage changed
    them. Change nothing else in it. The next planning session starts from this issue and reads no
    results itself, so it must be able to stand on what you write here.
  - **Conclude the experiment.** When we agree that the question is answered, or that no further
    run is worth its cost, add a comment headed `Experiment conclusion` to the planning issue the
    experiment was first designed in: the answer, the evidence for it in a few lines, what is still
    unknown, and links to each stage's comparison issue. Then ask me which status to give the
    follow-up planning issue, since it will not be carried out. Raise anything that follows from
    the answer, such as a bug or a planning issue for a fix, only if I ask, and agree its project
    and labels with me first.
  - **Run a run again, or the comparison.** Do not edit a run issue or the comparison issue. A run
    that failed for a reason outside the experiment can be queued again with `antops resubmit`,
    and the comparison after it. Tell me the commands and the order; run them only if I ask. A run
    whose specification was wrong goes back to planning: say so, and leave it to the next
    `plan-testnet-experiment-grill` session.
  - **Move the comparison issue on** from `In Review`. Ask me which status. Do not choose one
    yourself. Remind me first that the follow-up planning issue waits on it.
- At the end, if anything was created or changed, list it with links. If the experiment continues,
  finish by telling me to run `plan-testnet-experiment-grill` on the follow-up planning issue.
