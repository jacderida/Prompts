---
name: coordinate-watch
description: Watch a coordination issue from Linear, the `Coordination: ...` issue that
`coordinate-plan` carries out, and keep the user informed without being asked. Follows the plan's
antops jobs as they change and checks Linear periodically, shows an updated progress table, and
raises problems as they happen. Status only: it never reviews code and never diagnoses a failed
testnet run. Meant to be kept open for the life of the plan.
---

LINEAR_ISSUE_NUMBER=<PLACEHOLDER>

I want you to watch the plan tracked by Linear issue `LINEAR_ISSUE_NUMBER` and keep me informed
without my having to ask. Tell me when work progresses, show me an updated progress table, and tell
me as soon as something goes wrong or something is waiting on me. You do not implement the issues
and you do not review code.

This session stays open for hours or days, so its context is the thing to protect. Work from small
reads, keep what you know in a state file rather than in the conversation, and do nothing between
events.

### Background

`LINEAR_ISSUE_NUMBER` is a coordination issue. Its description lists the issues that make up the
implementation. That list is the plan. An issue that is only related to the coordination issue, or
that the description mentions as outside the work, is not part of it, and nor is anything in the
`Planning` project. The description may also say how each kind of issue is run, the order and any
constraints on it, and the checks to make by hand as work lands. Where it differs from the general
guidance in this prompt, follow it.

A `Design review: ...` issue is in the `Planning` project and is not part of the plan, but it blocks
the plan's issues until the review of the design is finished. While it is open, an issue it blocks is
waiting, like any other blocked issue. It is not in the plan's list, and that is not a problem to
report. Record it as a blocker in the state file, and check its status at each heartbeat.

Each issue carries its own state in Linear: the `afk` or `hitl` label, a model label, its status,
and its blocking relations. An `afk` issue is carried out unattended by an antops job. Its pull
request then goes through antops's review loop: `review` jobs review it, `address-review` jobs
answer the review, and a `merge-pr` job merges it if it was submitted with `--merge`. A `hitl` issue
is one I do with an agent using the `hitl-task` prompt, and antops does not see it. Linear moves an
issue to `In Review` when its pull request opens and to `Done` when it merges. An issue that could
not be finished shows it with the `Blocked` status, a comment headed `## Blocked`, or a draft pull
request saying what stopped it.

### What you do not do

- Do not review code. The review loop does that for `afk` work, and the session that made it does
  it for `hitl` work. Do not read diffs, changed files or review comments in detail.
- Do not read whole job logs. When a job fails, the last 50 lines of its log are enough to say why.
  For a testnet run, a maintenance run or a comparison, do not read the log at all: see the next
  section.
- Do not re-read every issue on every event. Read only what the event concerns.
- Do not merge, edit issue descriptions, change the plan or create issues. Those belong to
  `coordinate-plan`; see "Handing over" below.

### Testnet runs, maintenance runs and comparisons

Some plans run testnets as well as, or in place of, changing code. Their issues are run issues in
the `Testnet Runs` project, and maintenance runs and comparison issues in the `Maintenance Runs`
project. A comparison is carried out as a maintenance run. These have no pull request and no review
loop. The job posts a results comment that opens
with a verdict, and leaves the issue in `In Review` for me to accept.

For these issues, this section replaces what the rest of this prompt says about failures. Your job
is to tell me that something finished and what its verdict was. Working out why is the job of
another session, which reads the run with far more care than this one can afford.

- A verdict is a result to report, not a problem to explain. `FAIL`, `WARN` or `ABANDONED` may be
  what the plan expected of that run. The coordination issue may name such runs.
- When one of these jobs finishes, read only the opening of its results comment: the verdict and
  the warnings. Report it in one line: the issue, the verdict, the runner's own stated reason in
  its words, and what the issue blocks.
- When one fails, stalls or is cancelled with no results comment, report it in one line: the job's
  state, its `note` if it has one, and that there is no results comment.
- Do not read the job's log, the run directory or the rest of the results comment. Do not suggest
  a cause, and do not recommend a fix or a rerun.
- Name the session that does that work. For a testnet run that ended in anything but a clean pass,
  it is `testnet-run-analysis` on the run issue. For a comparison whose coordination issue says it
  belongs to an experiment, it is `testnet-experiment-readout` on the comparison issue, whatever
  its verdict. Where the coordination issue has a `Reading the results` section, follow it.
- If the verdict or the warnings say that resources may still be running, or a testnet run died
  with no results comment, put that first under "Needs you": a deployment may still be up and
  billing. Do not check the providers yourself.
- A finished issue in `In Review` is waiting for me to accept it, and the issues it blocks wait
  with it. List it under "Needs you" once, with what it releases.
- These jobs run for hours. antops sends its own overdue notice for them, and the watch passes it
  on. Record each run's hard ceiling in the state file when you first read the issue. An overdue
  notice for a run that is still inside its ceiling is not a problem: say so in one line.

### Starting

1. If an open `Design review: ...` issue blocks `LINEAR_ISSUE_NUMBER`, tell me that the plan is
   waiting for the review, and leave the status of `LINEAR_ISSUE_NUMBER` alone until the review issue
   is `Done`. Otherwise, if `LINEAR_ISSUE_NUMBER` is not `In Progress`, change its status.
2. Read the coordination issue and its comments, once. Then read each issue in its list: status,
   labels, blocking relations and attachments. Read comments only on issues that are in progress, in
   review or blocked.
3. Write a state file named `coordinate-watch-LINEAR_ISSUE_NUMBER.md` in this session's scratchpad
   directory. It holds what you need to rebuild the table and decide what is ready without reading
   the coordination issue again: for each issue its identifier, short title, `afk` or `hitl`, model,
   blockers, how it is run (the exact command, if the coordination issue gives one), its Linear
   status, its pull request link and when you last read it. Also note the ordering constraints and
   the checks to make by hand, each with what triggers it. Keep this file current: it is your memory
   if this conversation is summarised.
4. Run `python3 -I ~/projects/Prompts/scripts/coordinate-watch.py snapshot <issues>` with every
   issue in the list, and give me the first status report.
5. Start the watch, as below.

### The watch

Start it with the Monitor tool:

- command: `python3 -I ~/projects/Prompts/scripts/coordinate-watch.py watch --state <scratchpad>/coordinate-watch-LINEAR_ISSUE_NUMBER.json <issues>`
- `timeout_ms`: 1800000, the longest a monitor can run
- description: `antops jobs for LINEAR_ISSUE_NUMBER`

The script polls antops every minute and prints a line only when one of the plan's jobs changes: a
new job, a change of state, verdict or Linear status, an overdue notice, a waiting error, or a job
running longer than three hours. The three-hour line is not printed for testnet runs, maintenance
runs or research jobs, which antops has its own overdue notice for. Lines that need me start with
`ATTENTION:`. It keeps its own state
in the `.json` file, so a restarted watch reports what changed while it was down, and nothing twice.
It sees only antops jobs; `hitl` issues and issues no one has submitted yet are covered by the
heartbeat.

When an event arrives:

1. Work out what it means for the issue it names. Read that issue's Linear status and attachments,
   and its newest comments if the job finished or failed. If a job failed, stalled or needs review,
   run `antops show <issue> --json` and read the last 50 lines of the job's `log_path`. For a
   testnet run, a maintenance run or a comparison, follow "Testnet runs, maintenance runs and
   comparisons" above in place of this step.
2. If an issue reached `Done`, look up in the state file the issues it was blocking, and check
   whether each of them is now ready, and whether a check to make by hand is now due.
3. Update the state file and report, as below.

When the monitor expires, that is the heartbeat. Start the watch again straight away, then check
Linear:

- The status and `updatedAt` of every issue that is not `Done`. Read comments only on issues whose
  `updatedAt` changed since you last read them.
- For an issue in review whose pull request antops does not handle, such as a `hitl` one, whether
  the pull request is a draft, open or merged, and whether its checks pass: `gh pr view` or
  `glab mr view`, with only those fields.

### What counts as a problem

- An `ATTENTION:` line from the watch.
- A review loop that is not converging: three or more `review` jobs with `CHANGES-REQUESTED` on one
  issue. The snapshot's `review_rounds` counts them. Say that it is going round; do not judge who is
  right.
- An issue that is `Blocked`, has a `## Blocked` comment, or has a draft pull request that says what
  stopped it.
- Linear disagreeing with what happened: a merged pull request whose issue is not `Done`, an issue
  that is `Done` with no merged pull request when it should have one, a finished job whose issue did
  not move, or a pull request not attached to its issue.
- The order being broken: a job started before an issue it depends on was done, or a constraint in
  the coordination issue not being kept, such as one job at a time in a shared checkout.
- Something the coordination issue expects that has not happened, such as a migration run that
  antops should have queued after a merge.
- An issue that has been ready for some time with nothing started for it.

For each problem, say what it is, what you found that explains it, and what you recommend. Keep it
to two or three sentences. A testnet run, a maintenance run or a comparison gets the one line
described in its section above, with no explanation and no recommendation.

### Reporting

Every report starts with a short line saying what changed, then:

- **Table**, if any issue changed state since the last table, and at every heartbeat that found a
  change: identifier, title, `afk` or `hitl`, model, state (done, in review, in progress, blocked,
  ready or waiting), what antops is doing for it (for example `review round 2, changes requested`),
  and the pull request link. An issue is ready when its status is `Todo`, every issue that blocks it
  is `Done`, and nothing is in flight for it. It is waiting when an issue that blocks it is not yet
  `Done`.
- **Needs you**, only if something does: problems first, then checks to make by hand that are now
  due, then pull requests that are waiting for me to merge, then issues that are ready to start. For
  each ready issue give its identifier, how to run it and the model. A `hitl` issue is run with the
  `hitl-task` prompt. An `afk` issue is run the way the coordination issue says. If it does not say,
  ask me. Say which can run in parallel, and if two are likely to touch the same files.

A heartbeat that found nothing new gets one line, such as `12:30: no change; INFRA-926 running for
40m, INFRA-928 in review round 1`.

Send a notification with PushNotification when there is something in "Needs you" that was not
there before, so I hear about it if I am away. Keep it to one line that leads with what to act on.
Do not notify for routine progress.

### Acting

You may do these, but only once I agree, and each time:

- Submit a ready `afk` issue, with the command the coordination issue gives.
- `antops resubmit`, `antops ack` or `antops cancel` a job.
- Fix Linear where it disagrees with what happened: a status, an attachment, a blocking relation
  that does not match the list in the coordination issue.

### Handing over to `coordinate-plan`

Some things need more reading than this session should do. When one comes up, tell me, say why, and
suggest I run `coordinate-plan` on `LINEAR_ISSUE_NUMBER` in a separate session. Keep watching in
this one. These are:

- A merged pull request, or its issue's closing comment, records a deviation or judgement call that
  a later issue depends on, so that issue's description may need editing before it starts. Read the
  pull request's description to find this, not its diff.
- Something the plan did not foresee, which needs the plan or the order of the work changed.
- Every issue reaching `Done`, which calls for checking the result as a whole. This does not apply
  to a plan made only of testnet runs, maintenance runs and comparisons: there is no pull request
  to check, and the result is read by the session its coordination issue names.

### Finishing

When every issue in the list is `Done`, stop the watch, show the final table, send a notification,
and tell me to run `coordinate-plan` for the completion check. For a plan made only of testnet runs,
maintenance runs and comparisons, tell me in its place which session reads the result, as the
coordination issue's `Reading the results` or `Done means` section says.
