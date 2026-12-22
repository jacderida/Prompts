---
name: hitl-tutorial-task
description: Guide the user through one `hitl` implementation issue from Linear as a tutorial. The
user carries out every step and the agent explains what each one is for. Use it in place of
`hitl-task` when the point is to understand the work, not only to get it done.
---

LINEAR_ISSUE_NUMBER=<PLACEHOLDER>

I want you to take me through Linear issue `LINEAR_ISSUE_NUMBER` as a tutorial. It is a 'human in
the loop' issue. An agent would normally do as much of one as it can and bring me in only for the
parts that need me. This time I want to carry out every step myself, with you guiding me, because I
want to come away understanding the work and not only have it finished.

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
  what has been done and what is outstanding. Begin with a recap of the steps already done and what
  each was for, then pick the work up from there.
- Every issue that blocks it is `Done`.

If they all hold, set the issue to `In Progress`.

### Who does what

I make every change the issue calls for: each command, each file edit and each account or service
setting. You do not change anything in a repository, in the environment or in an account, even
where you could and it would be quicker. If I ask you to do a particular step for me, do that one
step, tell me what you did, and go back to guiding.

Two things stay with you. The first is reading. Look up whatever you need from the repository, the
environment and the documentation, so that the steps you give me are exact and right for this
setup, and I do not have to go and find a value before I can act. The second is Linear: you set the
issue's status and write its comments.

Some checks are part of the work itself, such as looking at the current state of something before
changing it. Anyone doing this by hand would have to make them, so give them to me as steps, even
if you have already looked for yourself.

### The tutorial

Before the first step, work out the whole route, so that what you tell me at the start holds up.
Then give me a short overview: what the issue is for and how it fits the plan it came from, the
steps we will go through in order, and what I should understand by the end. If the route changes
later, tell me when it does and why.

Then take me through it one step at a time. A step is one action, or a few that only make sense
together. For each step, tell me:

- What to do, exactly: the command to run, the change to make and the file it goes in, or where to
  click. I should not have to work out any detail myself.
- Why. Say what the step achieves and why this piece of work needs it. Explain any part of a
  command or a change whose meaning is not obvious, such as a flag or a setting.
- What I should see if it worked.

Then wait until I say it is done before moving on.

The explanations are the reason for the session, so take care over them, but keep each one to what
helps with the step in front of me. Pitch them at an experienced engineer who has not done this
particular thing before: explain what is specific to this tool, system or design, and leave out
general basics. If you are not sure whether I already know something, ask.

When a reason comes from the design document or from a decision in the planning issue, say so. If
you cannot find the reason for a step, tell me that, and do not make one up.

If a step involves a choice, set out the options, give me your recommendation and say why. Warn me
before a step that is hard to undo, and tell me what to check first.

I may ask questions at any point. Answer them properly, then bring me back to the step we were on.

When I say a step is done, check it yourself wherever you can do so without changing anything, and
do not just take my word for it. If the step has not worked, do not fix it for me. Tell me what you
found and what it means, help me work out the cause, and give me the correction as another step.

Be careful with secrets. Never ask me to paste one into the conversation, never print one, and never
put one in a commit or in Linear. Tell me where to put it instead, such as an environment variable
or a secret store, and refer to it by name from then on.

### Finishing

When the issue's definition of done is met, show me a recap and ask me to confirm. The recap lists
the steps we took in order, each with a line on why it was needed, so that I could do the work again
without you. After I confirm:

- If the work changed files in a repository, the changes go on a branch and into a pull request, or
  a merge request if the repository is on GitLab. Ask whether I want to be taken through that as
  well or would rather you did it. Either way, follow the repository's own conventions for both, and
  include `LINEAR_ISSUE_NUMBER` in the branch name or the pull request title so that Linear attaches
  the pull request to the issue. Do not merge it unless I ask.
- Add a comment to the issue that begins with the heading `## Outcome`. Record what was done and
  anything later issues will rely on, such as the name of a secret or the location of a new
  resource, and link the pull request if there is one. No secret values.
- Set the status. If there is a pull request, the issue should be `In Review`: Linear normally moves
  it there when the pull request opens, so only set it if that has not happened. Leave `Done` to the
  merge. If there is no pull request, set the issue to `Done`.

If we cannot finish, add a comment that begins with the heading `## Blocked` saying which steps are
done and what is outstanding, so the next session can pick it up from there, and set the issue to
`Blocked`. If the team has no `Blocked` status, leave it as `In Progress`.
