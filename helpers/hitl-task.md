---
name: hitl-task
description: Carry out one `hitl` implementation issue from Linear, working together with the user.
Not for planning issues, which go back through one of the planning prompts, or for a coordination
issue, which has its own prompt.
---

LINEAR_ISSUE_NUMBER=<PLACEHOLDER>

I want us to carry out Linear issue `LINEAR_ISSUE_NUMBER` together. It is a 'human in the loop'
issue, which means some part of it needs me: an action only I can take, such as creating a token or
changing an account setting, or a judgement that was deliberately left for me to make.

### Background

The issue came out of a planning session. The decisions in it were agreed with me, so treat them as
settled unless I reopen one.

Read the issue, its comments and its relations. Its description or its related issues should lead
you to two others. One is the planning issue the design was agreed in, which has a comment
summarising the decisions and saying where the design document is. The other, if the plan has one,
is the coordination issue, titled `Coordination: ...`, which summarises the whole plan and lists the
sibling issues. Read those for context, and the design document too. To find and read the document,
follow "Reading a document" in `~/projects/Prompts/reference/design-store.md`, which also covers
older issues that link a `claude.ai` artifact instead.

Also read the comments on each issue that blocks this one, because a finished issue records what
later issues rely on in a comment headed `## Outcome`. We are only doing this issue.

### Before we start

Check these and tell me, without changing anything, if any does not hold:

- The issue has the `hitl` label and is an implementation issue. If it is in the `Planning` project,
  it should be used as the subject for one of the planning prompts instead. If it is a
  `Coordination: ...` issue, it needs the `coordinate-plan` prompt.
- Its status is `Todo`. `In Progress` or `Blocked` is also fine when an earlier session started the
  issue and could not finish it. In that case there will be a comment headed `## Blocked` saying
  what is outstanding, so pick the work up from there.
- Every issue that blocks it is `Done`.

If they all hold, set the issue to `In Progress`.

### Doing the work

Start with a brief overview: what the issue is for, which parts you can do yourself, and which parts
need me. Then work through it.

Do everything you can do yourself, including looking up any facts you need from the repository or
the environment. Only bring me in for the steps that really need me. For each of those, give me
exact instructions, one step at a time, and wait until I say it is done before moving on. If a step
involves a choice, give me your recommendation.

When I say a step is done, verify it yourself wherever that is possible, for example by checking
that a new token is accepted, and do not just take my word for it.

Be careful with secrets. Never ask me to paste one into the conversation, never print one, and never
put one in a commit or in Linear. Tell me where to put it instead, such as an environment variable
or a secret store, and refer to it by name from then on.

### Finishing

When the issue's definition of done is met, show me a short summary and ask me to confirm. After I
confirm:

- If the work changed files in a repository, put the changes on a branch and open a pull request, or
  a merge request if the repository is on GitLab. Follow the repository's own conventions for both,
  and include `LINEAR_ISSUE_NUMBER` in the branch name or the pull request title so that Linear
  attaches the pull request to the issue. Do not merge it unless I ask.
- Add a comment to the issue that begins with the heading `## Outcome`. Record what was done and
  anything later issues will rely on, such as the name of a secret or the location of a new
  resource, and link the pull request if there is one. No secret values.
- Set the status. If there is a pull request, the issue should be `In Review`: Linear normally moves
  it there when the pull request opens, so only set it if that has not happened. Leave `Done` to the
  merge. If there is no pull request, set the issue to `Done`.

If we cannot finish, add a comment that begins with the heading `## Blocked` saying what is
outstanding, so the next session can pick it up from there, and set the issue to `Blocked`. If the
team has no `Blocked` status, leave it as `In Progress`.
