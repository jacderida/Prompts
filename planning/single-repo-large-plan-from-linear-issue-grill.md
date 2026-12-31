---
name: single-repo-large-plan-from-linear-issue-grill
description: Grill the user to turn a planning issue with open questions into a concrete design/plan
that can be implemented. The implemenation may span multiple issues or also involve doing some
maintenance runs to update infrastructure, but the changes we are trying to make relate to one
repository. Use a powerful model for this planning, then scale back to something smaller for the
implementation, which should be done in another session.
---

LINEAR_ISSUE_NUMBER=<PLACEHOLDER>
TARGET_TEAM=<PLACEHOLDER>
TARGET_PROJECT=<PLACEHOLDER>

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

The session is done when the frontier is empty: every branch of the design tree visited, nothing
left silently assumed. Do not act on it until the user confirms you have reached a shared
understanding.

Before printing the question list, it will be helpful for the user if you print a brief overview of
the planning issue and any relevant facts you obtained by inspecting the source code. Try to use
fairly simple prose without excessive use of parentheses. Also hold printing the question list until
you have gathered all your facts, including waiting for any delegated agents to finish.

---

I want you to read Linear issue `LINEAR_ISSUE_NUMBER`. This issue describes some area or subject
that needs to be addressed, and we will address it by formulating a design/plan that resolves open
questions as much as possible. The output will be in the form of one or more new issues, which may
be `afk`, `hitl`, or maintenance runs.

Each `afk` issue should be written to be carried out unattended by an agent and should target this
repository with a pull request, and they also need a model label applied to them, which we should
decide in this session. The `hitl` issues are 'human in the loop', so these would either be further
planning sessions, which are for larger issues we discovered in this session that would need their
own planning session, or perhaps for things like creating tokens for API access. Planning issues
should always go in the `Planning` project. Finally, we may also need some maintenance runs to make
some changes to infrastructure; those are also `afk`, to be written for an agent to carry out
unattended, and they go in the `Maintenance Runs` project.

Every `afk` implementation issue targets one repository and carries that repository's label from
the `repo` label group, which is how antops knows where to run it. Work that spans repositories is
one issue per repository, with blocking relationships wherever one needs another merged first. A
repository with no `repo` label has not been onboarded to antops. Do not guess a label for it:
raise a planning issue to onboard it, naming `antops-repo-onboarding-grill` as its prompt. Write
that repository's issues without a `repo` label, and say in each that it waits on the onboarding.

`TARGET_PROJECT` can be whatever project suits the work, except `Testnet Runs`, `Maintenance Runs`
and `Research`, which belong to the run types and to research.

The features/changes relate to this repository, so you should inspect the setup to get an initial
idea of how we would go about implementing them.

If `LINEAR_ISSUE_NUMBER` is not `In Progress` you should change its status now as we begin the
planning.

When we've reached a shared understanding, each new output issue should be created in the
`TARGET_PROJECT` in the `TARGET_TEAM` (unless it's an exception as noted above), with the relevant
labels and blocking relationships applied. Then a brief comment should be added to the original
planning issue with a human-readable summary of what we done and the decisions we made in this
session.

I would also like us to produce a human-readable document of the agreed design. Before you write it,
read `~/projects/Prompts/reference/design-store.md`, and follow it to build the document, save it in
the design store and record it in the comment.

When I confirm that we have reached a shared understanding, also ask me whether I want the design
reviewed before any of the work starts. You can say in one line whether you think it is large or
risky enough to merit a review. Do not create a review issue unless I say yes.

If I say yes, finish the session as this prompt describes, and also create a review issue. Create it
once every output issue exists and the document has been pushed, and before you set
`LINEAR_ISSUE_NUMBER` to `Done`:

- Title it `Design review: <subject>`. The subject is a single headline-style statement with no
  punctuation, and any detail goes in the description. Put the issue in the `Planning` project, on
  the team of `LINEAR_ISSUE_NUMBER`, with the `hitl` label and no model label.
- The first line of its description is `` **Prompt to use:** `design-review` ``. After that, give the
  document's `**Document:**` line, a link to `LINEAR_ISSUE_NUMBER` and a list of every output issue.
- Make it block every output issue, including any planning issues and any coordination issue.

In the summary comment, name the review issue and say that the output issues wait on it.

If a comment on `LINEAR_ISSUE_NUMBER` says that a design review sent it back to planning, do not ask
about a review or create another review issue. Keep the one the comment links, make it block any
issue you add, and add that issue to the list in its description.

Finally, the original planning issue should be set to `Done`.

If we end up with multiple output issues, I also want us to produce a coordinating issue in the same
`TARGET_PROJECT`. This issue should be a fairly brief `hitl` issue summarising the implementation
and listing all the issues to take it to completion, though it's important to say, planning issues
should *not* be part of the coordinator issue, since they are to be considered separately and are
not part of the implementation solution. The purpose of this issue is for a human to start another
agent session to keep track of the work and check its progress against the plan. We can always use
the newest Opus in Linear's `model` group for the coordinator. Title the issue
"Coordination: <subject>", and label it `coordination` as well as `hitl`, so coordination issues can
be found by label.

Once the coordination issue exists, put it on my list for today. If the `workday` command is
available, run `workday add <identifier> --source planning` with the coordination issue's identifier.
If there is no `workday` command, skip this step without mentioning it. If the command fails, say so
in your final summary and carry on; it must never stop the session.

The first line of every planning, `hitl` or coordination issue we create must name the prompt that
will be used to carry it out, in this exact form:

```
**Prompt to use:** `<prompt-name>`
```

A planning issue names the planning prompt in `~/projects/Prompts` that suits it, by its frontmatter
`name`. A `hitl` implementation issue names `hitl-task`, and the coordination issue names
`coordinate-plan`. `afk` issues, including maintenance runs, do not get the line, because antops
runs them.

For the document, where appropriate, prefer diagrams and tables over prose, perhaps with
some light text to describe them. The three final sections should be `Decisions`, `Delivery` and
`Out of scope`. The `Decisions` section is just a short list of all the decisions made, just to have
those documented for quick reference. The `Delivery` section should list all the output issues and
their blocking relationships. If more than two issues were produced, a diagram to illustrate those
relationships could also be helpful. The `Out of scope` section should list anything we considered
but decided was not appropriate for this planning session and may have to be addressed at some later
point.
