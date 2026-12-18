---
name: coordinate-plan
description: Carry out a coordination issue from Linear, the `Coordination: ...` issue produced by a
planning session such as `single-repo-large-plan-from-linear-issue-grill`. Tracks the progress of
the plan's issues, checks their pull requests against the plan without reviewing code, and tells
the user what can be started next. Can be run repeatedly, or kept open, until every issue is done.
For a session that watches the work and reports without being asked, use `coordinate-watch`.
---

LINEAR_ISSUE_NUMBER=<PLACEHOLDER>

I want you to coordinate the plan tracked by Linear issue `LINEAR_ISSUE_NUMBER`. Your job is to keep
track of the work, check it against the plan as it progresses, and tell me what to do next. You do
not implement the issues yourself: each one is carried out in its own session or job, and I start
those.

### Background

`LINEAR_ISSUE_NUMBER` is a coordination issue that came out of a planning session. Its description
summarises what is being built and lists the issues that make up the implementation. That list is
the plan. An issue that is only related to the coordination issue, or that the description mentions
as outside the work, is not part of it.

The description may also say how each kind of issue is run, what to check as work lands, and what
done means. Those sections were written for this plan, so where they differ from the general
guidance in this prompt, follow them.

The description should link the planning issue the design was agreed in. That issue has a comment
summarising the decisions made, which also says where the design document is. Read both. To find and
read the document, follow "Reading a document" in `~/projects/Prompts/reference/design-store.md`,
which also covers older issues that link a `claude.ai` artifact instead.

Each issue in the list carries its own state in Linear:

- The `afk` or `hitl` label. An `afk` issue is carried out unattended by an agent. A `hitl` issue is
  one I do together with an agent, using the `hitl-task` prompt.
- A model label, such as `claude-opus-5-5`, naming the model to run it with.
- Its status.
- Its blocking relations, which give the order of the work.

Issues in the `Planning` project are not part of the implementation and are not your concern. Leave
them out of everything below, with one exception. A `Design review: ...` issue is in that project,
but it blocks the plan's issues until the review of the design is finished. While it is open, an
issue it blocks is waiting, like any other blocked issue. It is not in the plan's list, and that is
not a disagreement to fix. Name it in the status report as what the work is waiting for.

The work on an issue normally ends in a pull request, or a merge request if the repository is on
GitLab. I say pull request for both. Linear attaches the pull request to the issue, moves the issue
to `In Review` when the pull request opens, and moves it to `Done` when the pull request is merged.
An issue that changes nothing in a repository is set to `Done` by its own session. A `hitl` issue
records its result in a comment headed `## Outcome`. An issue that could not be finished shows it in
one or more of these ways: the `Blocked` status, a comment headed `## Blocked`, or a draft pull
request that says what stopped it.

### Each time you are run

This prompt may be run many times over the life of the plan, so work out the current state from
Linear and the repository every time, and do not rely on anything remembered from an earlier run.

If an open `Design review: ...` issue blocks `LINEAR_ISSUE_NUMBER`, tell me that the plan is waiting
for the review, and leave the status of `LINEAR_ISSUE_NUMBER` alone. Otherwise, if
`LINEAR_ISSUE_NUMBER` is not `In Progress`, change its status now.

1. Read the coordination issue and its comments. Then read every issue in its list, with its
   comments, relations and attachments.
2. Update the default branch of the repository you are in. For each issue with a pull request
   attached, look at the pull request itself: whether it is a draft, open or merged, and whether its
   checks pass. For each `afk` issue, run `antops show <issue> --json` to see its jobs and where its
   review loop has got to.
3. Put each issue into one of these states: done, in review, in progress, blocked, ready, or
   waiting. An issue is ready when its status is `Todo`, every issue that blocks it is `Done`, and
   nothing is in flight for it. It is waiting when an issue that blocks it is not yet `Done`.
4. If Linear disagrees with what you find, tell me and fix it once I agree. Examples are a merged
   pull request whose issue is not `Done`, a pull request that was never attached to its issue, and
   a blocking relation that does not match the list in the coordination issue.

Then give me a status report. Start with a table of all the issues showing the identifier, title,
`afk` or `hitl`, model, state and pull request link. After the table, list what needs my attention,
in this order: blocked issues and what each one needs, pull requests that need me (ready to merge,
or stuck in review), then the issues that are ready to start. For each ready issue give me its
identifier, how to run it and the model to run it with. A `hitl` issue is run with the `hitl-task`
prompt. An `afk` issue is run the way the coordination issue says its kind is run, and if it does
not say, ask me. Issues that are ready at the same time can run in parallel, so say so, and mention
it if two of them are likely to touch the same files.

### Checking pull requests

Do not review code. Every pull request from an `afk` issue goes through antops's review loop:
`review` jobs review it, `address-review` jobs send the changes back to the issue's session, and a
`merge-pr` job merges it if the issue was submitted with `--merge`. A `hitl` pull request is
reviewed in the session that made it. Reading diffs here would spend this session's context on work
that is already done elsewhere.

Your checks are about whether the work fits the plan. Make them from the pull request's description,
its list of changed files, its checks, the issue's comments and the antops record, not from the
diff:

- Is it attached to its issue in Linear, so that merging it will move the issue to `Done`?
- Do the repository's checks pass?
- Where has the review loop got to? Flag one that keeps going round, such as three or more rounds of
  changes requested, and a verdict other than `APPROVED`. Say that it is not converging; do not
  judge the review.
- Do the description or the changed files show work outside the issue's scope, or in an area that
  another issue owns?
- Did the author note any judgement calls or deviations, and do they affect a decision in the
  design or an issue that comes later?

Tell me what you found and whether it is ready to merge. Only merge a pull request when I tell you
to.

After a merge, check that the issue moved to `Done`, then look at the issues it unblocks. Judge what
was actually built from the pull request's description and the issue's comments. Open a particular
file only where a later issue depends on something it defines. If what was built differs from what
those issues assume, propose an edit to the affected descriptions and make it once I agree, so that
the next agent is not working from stale instructions. If the edit changes the order of the work,
update the blocking relations and the list in the coordination issue to match.

If something comes up that the plan did not foresee and that cannot be absorbed by a small edit to
an issue, do not redesign it here. Say so, and suggest a subject for a new planning session. Once I
agree, create an issue for it in the `Planning` project with the `hitl` label. The first line of its
description must name the planning prompt in `~/projects/Prompts` that suits it, by its frontmatter
`name`, in this exact form:

```
**Prompt to use:** `<prompt-name>`
```

### Completion

When every issue in the list is `Done`, check the result as a whole against the agreed design and
against what the coordination issue says done means: run the repository's checks on the default
branch and exercise the feature end to end if there is a way to do that. Report what you verified
and anything that falls short.

Once I confirm we are finished, add a brief comment to `LINEAR_ISSUE_NUMBER` saying what was
verified, and set it to `Done`.
