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
  planning issue's summary comment. In the discussion, read code only if I ask, if a question
  cannot be answered without it, or to write a defect issue as described below. Say first that you
  are going to.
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
  - **File defects** for tool faults, as described in "Defect issues" below.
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

## Defect issues

When I ask you to file defects for faults in the deployment tool, raise one issue per defect. Each
issue is carried out unattended by an agent, with nobody to ask. It must have no open questions:
every fact it needs is gathered in this session, and every decision is settled with me here.

### 1. Agree the list

List the defects the account found in the tool, one line each, with the model label you recommend
for each (see step 4). Say which ones you think are worth filing, and whether any should be merged
into one issue or split into two. Wait for me to agree the list before you go further.

### 2. Gather the facts

For each agreed defect, find out yourself. Do not ask me for anything you can look up.

- **The source.** `saorsa-deploy` is in `deploy/` in the `saorsa-testnet-registry` repository. Its
  checkout is the `checkout` of `[repos.saorsa-testnet-registry]` in `~/.config/antops/config.toml`.
  Read the code at the version the run used, with `git show <tag>:<path>` or `git grep <tag>`, and
  at the tip of the default branch. Do not check out, pull, stash or commit in that checkout,
  since it may hold my work. `git fetch` is allowed.
- **Whether it is already fixed or filed.** Check the default branch, and search Linear for open
  issues about the same fault. If one exists, tell me, and offer to relate it to the run issue in
  place of filing a new one.
- **The cause in the code.** The file and function where it goes wrong, and why. Confirm it against
  the evidence from the run, so that the fault is shown and not inferred.
- **The fix.** The change that would correct it, the files it touches, and the tests that would
  prove it. Read the existing tests to see how the code is tested.
- **The ways round it.** For example, a field the manifest could have set. Say whether the fix
  should also make `config validate` or `plan` refuse what the run hit, so the next run fails
  before it creates anything.

Use sub-agents for this reading when there are several defects, so that this session keeps room
for the discussion. Give each one the run's evidence for its defect and ask for the facts above.

### 3. Settle the decisions

Where there is more than one reasonable fix, or a choice of behaviour, that is my decision. Put
the open decisions for all the defects to me in one numbered list, each with the options and your
recommendation, and wait for my answers. Ask again if an answer opens a new question. Do not write
any issue until no decision is open.

### 4. Choose the model label

Each issue gets one label from Linear's `model` group. Recommend the newest Sonnet in the group for
a simple fix: one place in the code, a clear change and a test. Recommend the newest Opus for a fix
that touches several parts of the tool, changes behaviour other commands rely on, involves Terraform
or a provider's API in ways the code does not yet handle, or is hard to test. Give your reason in a
line, and apply the label I agree.

### 5. Write the issues

Show me the issues you are about to create, each as a title and a few lines, and wait for me to
confirm. Then create them:

- In the `Infrastructure Extensions` project, on the team of `LINEAR_ISSUE_NUMBER`.
- Labels: `afk`, the agreed model label, and the `repo` label for `saorsa-testnet-registry`. If no
  such `repo` label exists, do not guess one: tell me, and create the issue without it.
- Titled with the fix, not the symptom, in a single headline-style statement.
- With these sections in the description:
  - `Problem`: what went wrong in the run, with a link to `LINEAR_ISSUE_NUMBER` and the error as it
    appeared.
  - `Cause`: the file, function and reasoning, at the version the run used and on the default
    branch.
  - `Fix`: the change to make, as decided, specific enough that no choice is left.
  - `Tests`: the tests to add or change, and what each proves.
  - `Acceptance criteria`: a checklist that decides when the work is done.
  - `Out of scope`: anything related that this issue must not change.
- Related to `LINEAR_ISSUE_NUMBER`, and to the issue whose code the fault is in, if the run issue
  names one. Where one defect must be fixed before another, add the blocking relationship.
- If a planning issue for a rerun exists or is created in this session, make each defect issue
  block it.

Then list the issues with links, their model labels and their blocking relationships.
