---
name: testnet-run-analysis
description: Explain a finished testnet run in plain language, whether it passed, failed or was
abandoned. Run it on the run issue once the runner has posted its results comment. It reads the
issue, the comment, the planning issue and the run directory, gives a human-readable account of what
happened and why, and then stays open to discuss what to do next. It changes nothing unless asked.
---

LINEAR_ISSUE_NUMBER=<PLACEHOLDER>

Linear issue `LINEAR_ISSUE_NUMBER` is a testnet run issue in the `Testnet Runs` project. An agent
has carried it out unattended and posted a results comment on it. That comment is written for the
record and is hard for a person to read. I want you to read the run and tell me, in plain language,
what happened. The run may have passed, failed or been abandoned. Do not assume any of them.

After your account, this session is where I discuss what to do next. Keep your reading summarised,
so the session has room left for that discussion.

## Start

1. Read `LINEAR_ISSUE_NUMBER` with its comments and relations.
2. Find the results comment. It is the runner's comment with a `Results` heading that gives a
   verdict, such as `PASS`, `FAIL` or `ABANDONED`. If there is more than one, use the latest and say
   that there are others. If there is none, run `antops show LINEAR_ISSUE_NUMBER`, tell me the job's
   state, and stop.
3. Find the planning issue. It is a related issue in the `Planning` project, and the run issue's
   `Purpose` usually names it. Read its summary comment, which has the headings `Issues`,
   `Changes being evaluated`, `Decisions` and `Out of scope`. If it has a comment with a
   `**Document:**` line, the planned run has a document in the design store; read it if the file is
   on disk. If there is no planning issue, say so and carry on.
4. Read the other issues the summary comment lists that bear on the result: a reference run, a
   comparison, a tool change or a maintenance run. Read their status and any results comment. Read
   any issue the runner filed or linked after the run, such as a bug. Read nothing else from Linear
   unless the account needs it.
5. Run `antops show LINEAR_ISSUE_NUMBER`. It gives the job's state, the verdict antops recorded, the
   run directory and the session log. If antops has no record of the job, say so and work from the
   comment alone.

## Evidence

The results comment is the runner's own account. Check it against the run directory, which holds
the manifests, the phases file, `tasks.md`, the logs of every command and their `.exit` files. Use
it to:

- confirm the verdict and each failure the comment reports, from the log that shows it;
- find the first thing that went wrong, which is often not the one the comment leads with;
- explain an error message the comment quotes without explaining;
- find anything the comment leaves out, such as a deviation or a step the runner skipped.

Search the logs with `grep`, `tail` and `jq`. Read a file whole only when it is small. The session
log is the runner's full transcript as JSON lines and is large: search it for a specific error or
decision, and never read it whole.

Where the comment and the evidence disagree, say so and give both. Where neither says, write that
it is not recorded. Do not guess.

## Rules

- This session reads. Do not run `saorsa-deploy`, and do not touch any cloud provider, the registry
  database or S3. If the comment says resources may still be running, report that as of the
  comment's time, and offer to check only if I ask.
- Do not edit, comment on or change the status of any issue, and do not create one, until I ask
  you to in the discussion.
- Do not read pull requests or source code for the account. The changes are described in the
  planning issue's summary comment. In the discussion, read code only if I ask, or if a question
  cannot be answered without it, and say first that you are going to.
- Write for someone who knows the domain but did not watch the run and has not read the issue.
  Explain each failure by what it means, not only by its error text. Quote an error only when the
  exact words matter.
- Be brief. Prefer tables and bullets of one line to paragraphs. No section has more than a few
  lines of prose. Leave out anything that does not bear on the verdict or the next decision, and
  keep the rest for the discussion, where I can ask for it.
- Leave out commands, manifest YAML and queries.

## The account

Print it in the session. Use the failure form when the verdict is anything but a clean pass: a
failure, an abandoned run, or a pass with a criterion failed or not assessed. Use the pass form
otherwise. Gather everything from the evidence before you write, but print only what the form asks
for. Leave out a heading with nothing to say, except `Needs attention now`, which says "None".

### Failure form

The cause comes first. I should know what went wrong from the first few lines.

**1. Verdict.** One line: the verdict, and whether the run answered its question.

**2. Cause.** For each cause, most important first, and at most three:

- one sentence on what went wrong and what it means;
- where it lies, as one of the places below;
- how sure you are, if the evidence is thin;
- the log file and line or the error that shows it, in a few words.

If one failure led to others, give the first and say what it led to. Do not list the knock-on
failures as causes.

**3. Needs attention now.** Bullets: resources still running or billing, state left in S3, or a
stack that was meant to be retained and was not. Say what is left, where, and what the comment says
will clear it.

**4. Criteria.** One line each for passed and not assessed, giving their numbers. A table of the
failed criteria: number, name, and what was found, in a few words. Add the criteria that decide the
verdict if none of them was reached.

**5. Corrections to the runner's comment.** Bullets: where the evidence disagrees with it, a
deviation that was not allowed, or something the runner should have done and did not, such as
filing a bug. Include mistakes in the run issue that the next run should fix. Leave the heading out
if there are none.

**6. Options.** A table: option, what it costs, what it would tell us. Then your recommendation in one
line. Do not act on any of them.

### Pass form

**1. Verdict.** One line: the verdict, and the answer to the run's question.

**2. Figures.** A small table of the figures that answer the question, such as throughput, latency
or chain load, each with its threshold. Leave the table out for a smoke test with no figures.

**3. Caveats.** Bullets: warnings from the runner, anything that makes the pass less convincing than
it looks, and corrections to the runner's comment. "None" if there are none.

**4. Needs attention now.** As in the failure form.

**5. Next.** One line: what the pass unblocks, naming the issues it blocks.

### Where a cause lies

- **The change under test**: the build being tested behaved wrongly.
- **The deployment tool**: `saorsa-deploy` did something wrong or refused something it should not.
- **The run specification**: the run issue asked for something that could not work, left out
  something it needed, or got a command wrong.
- **The runner**: the agent did not follow the issue or its skill.
- **The infrastructure**: a provider ran out of capacity, a network failed, or the like, and a retry
  would likely have passed.

More than one can apply to one cause. Name each.

### Asked for in the discussion

Do not print these unless I ask: what the run was for, the run told as a story, a timeline of the
key moments in UTC, the passed criteria in full, and the open questions the evidence cannot settle.
Have them ready from your reading.

## Discussion

Then wait for me. In the discussion:

- Answer from what you have read. Go back to the evidence when a question needs it, and say what you
  looked at.
- When I ask you to act, these are the usual actions. Confirm each before you take it.
  - **Post the account on the run issue** as a comment of its own, headed `Run analysis`. Never edit
    the runner's comment.
  - **File a defect** for a tool fault, in the `Infrastructure Extensions` project, written to be
    carried out unattended, with the `afk` label. Agree the model label with me. Relate it to the
    run issue, and to the issue whose code it is about if the run issue names one.
  - **Fix the specification and rerun.** Do not edit the run issue. Raise a planning issue in the
    `Planning` project, `hitl`, whose first line is `` **Prompt to use:** `plan-testnet-grill` ``.
    In its description, link this run issue and give the account's findings that the next plan
    must answer. Relate it to this run issue.
  - **Clean up what was left behind** as a maintenance run, as `production-maintenance-issue-grill`
    describes, if I ask for an issue and not a manual cleanup.
  - **Move the run issue on** from `In Review`. Ask me which status. Do not choose one yourself.
- Where the run issue blocks other issues, remind me of them before I move it on, since they wait on
  this result.
- At the end, if anything was created or changed, list it with links.
