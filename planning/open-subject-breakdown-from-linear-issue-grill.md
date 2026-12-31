---
name: open-subject-breakdown-from-linear-issue-grill
description: Grill the user to break a very large open subject or research area down into smaller
parts. Each part ends up as concrete issues, a research issue, or a planning session of its own,
with a coordination issue to bring the results back together later. Use this when the subject is
too big or too unknown to plan in one sitting; if it can be planned in one sitting, use one of the
other planning prompts instead. Use a powerful model for this session.
---

LINEAR_ISSUE_NUMBER=<PLACEHOLDER>

Interview the user relentlessly until you reach a shared understanding about the subject in
question, which is in the section below. Map this as a **breakdown tree**: the subject branches
into parts, and each part into the decisions that determine what happens to it.

Every part must end up with exactly one outcome:

* **Settled here**: it is small and clear enough that we finish planning it in this session, and it
  becomes concrete issues.
* **Research**: we can't plan it until we know more, so it becomes a research issue.
* **Own session**: we understand it well enough to scope it, but it is too big to design here, so
  it becomes a planning issue for a later session.
* **Out of scope**: we considered it and decided to leave it.

This session is about the shape of the subject, not the design of every part. For a part that is
going to its own session, only ask what you need to draw its boundary and write a good brief for
it: what it covers, what it needs from other parts, what other parts need from it, and what it
should produce. Leave the design inside it to that session. The exception is a decision that more
than one part depends on. The later sessions run separately and can't settle it between them, so
settle it here. If we can't settle it yet, name the part that will, and have that part block the
others.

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

Open the first round with your proposed breakdown: the parts as you see them, and the outcome you
would recommend for each. I will challenge it, and the breakdown will probably change over the
rounds as parts get split, merged or dropped.

Each round the user answers reshapes the tree: settled decisions push the frontier outward and
unblock questions that depended on them. Recompute the frontier and ask the next round. A question
whose answer depends on another question still open in this round belongs to a _later_ round, not
this one.

Finding _facts_ is your job, never the user's. When a frontier question needs a fact from the
environment (filesystem, tools, etc.), dispatch a sub-agent to find it; don't ask the user for
anything you could look up yourself. Don't block on it: a running exploration is an unsettled
prerequisite, so only the questions downstream of it wait for the sub-agent to report; ask the rest
of the frontier now. The _decisions_ are the user's: put each to them and wait.

There is a limit to the fact-finding in this session, though. Look things up to find the shape of
the subject and to decide what happens to each part. If a fact would take a deep investigation to
establish, that is a sign the part needs a research issue: recommend one rather than chasing the
answer here.

The session is done when the frontier is empty: every part has an outcome, every decision shared
between parts is either settled or assigned to the part that will settle it, and nothing is left
silently assumed. Do not act on it until the user confirms you have reached a shared understanding.

Before the first round, survey the subject. Dispatch sub-agents to get an overview of each
repository, document or technology the issue refers to. Some of the repositories may not be on this
machine, in which case clone them to a temporary directory. The survey should establish what
exists, roughly how big each area is, what is already well documented, and where the unknowns are.

Then, before printing the question list, print a human-readable overview of the subject and what
the survey found. I may not know some of these areas well, so the overview should teach me enough
to make the decisions you are about to ask me for: say in plain terms what each thing is and what
it can do. Try to use fairly simple prose without excessive use of parentheses. Hold printing the
question list until you have gathered all your facts, including waiting for any delegated agents to
finish.

---

I want you to read Linear issue `LINEAR_ISSUE_NUMBER`. This issue describes a very large open
subject or research area. It is probably too big, or too unknown, to turn into a finished plan in
one session, so the aim here is to break it down into parts and decide what happens to each of
them. Some parts might be settled here and become concrete issues, but I expect a lot of the output
to be work for other sessions. If it turns out during the session that the whole subject is small
enough to plan fully here, say so, and we will just do that.

If `LINEAR_ISSUE_NUMBER` is not `In Progress` you should change its status now as we begin.

The output will be new issues of the following kinds.

Planning issues are for the parts that need their own session. They are `hitl` and they always go
in the `Planning` project. The session that picks one up will start with none of this conversation,
so each planning issue has to stand on its own. It should give the background, what the part covers
and what it doesn't, the facts we established about it, the decisions made in this session that it
has to respect, the open questions it needs to answer, and what it is expected to produce. The
first line of its description should name which of my planning prompts suits it, in this exact
form:

```
**Prompt to use:** `<prompt-name>`
```

The prompts are:

* `single-repo-feature-from-linear-issue-grill` for a small feature or change in one repository.
* `single-repo-large-plan-from-linear-issue-grill` for a larger plan that relates to one repository.
* `multi-repo-large-plan-from-linear-issue-grill` for a plan that spans repositories.
* `autonomi-x0x-app-architecture-grill` for deciding the architecture of an application to be built
  on Autonomi and x0x, before any code exists. Write that planning issue from the template in
  `~/projects/Prompts/templates/autonomi-x0x-app-architecture-issue.md`.
* `antops-repo-onboarding-grill` for onboarding a repository to antops, so that `afk` issues can
  run on it.
* `open-subject-breakdown-from-linear-issue-grill`, this prompt again, if the part is still too
  big or too unknown to plan in one session.

Research issues are for the parts where something has to be investigated before we can plan:
reading a codebase in depth, comparing options, running an experiment. Where an agent can do the
investigation unattended, the issue is `afk` and needs a model label, which we should decide in
this session. Otherwise it is `hitl`. The result of a research issue is findings rather than a pull
request, so each one should say what questions it has to answer, what the answers will be used for,
and where the findings are to be written so that later sessions can read them. We will need to
decide where that is, and it may differ between issues. Sometimes the findings are themselves
something I want to keep and maintain, such as reference material to give to other agents. In that
case we should also decide where that material lives and how it will be kept up to date.

Concrete issues are for the parts we settle here, and they work as they do in my other planning
prompts. Each `afk` issue should be written to be carried out unattended by an agent, should target
one specific repository with a pull request, and needs a model label. A `hitl` issue is for
something a human has to do, such as creating tokens for API access. Maintenance runs that change
infrastructure are also `afk`, and they go in the `Maintenance Runs` project.

Apart from the projects named above, the issues could belong to different Linear projects, so we
will need to decide which project each one relates to.

Every `afk` implementation issue targets one repository and carries that repository's label from
the `repo` label group, which is how antops knows where to run it. Work that spans repositories is
one issue per repository, with blocking relationships wherever one needs another merged first. A
repository with no `repo` label has not been onboarded to antops. Do not guess a label for it:
raise a planning issue to onboard it, naming `antops-repo-onboarding-grill` as its prompt. Write
that repository's issues without a `repo` label, and say in each that it waits on the onboarding.

An implementation issue can go in whatever project suits the work, except `Testnet Runs`,
`Maintenance Runs` and `Research`, which belong to the run types and to research.

Every `hitl` issue that is not a planning issue, whether research or concrete, also starts with the
`**Prompt to use:**` line, naming `hitl-task`. `afk` issues do not get the line, because antops runs
them.

Finally, I want a coordination issue whenever the session produces more than one output issue. It
is a `hitl` issue in the `Planning` project, and we can always use the newest Opus in Linear's
`model` group for it. Title it "Planning coordination: <subject>", label it `coordination` as well
as `hitl`, so coordination issues can be found by label, and make the first line of its description
``**Prompt to use:** `coordinate-breakdown` ``. Its purpose is for a human to start another agent
session, from time to time, that keeps the whole effort on track and moves it towards the point
where we can write concrete implementation issues. Unlike the coordination issues in my other
prompts, this one *does* include the planning and research issues, because they are the work it is
coordinating. It should contain:

* A short summary of the subject and what we are ultimately trying to get to.
* The parts, the outcome we chose for each, and the issue each one became.
* The order the issues should be worked in and what blocks what.
* The decisions made in this session that every later session has to respect.
* The route from here to concrete implementation issues, even if the later steps are only sketched.

It should also tell the coordinating session what to do each time it is run: check the progress of
the issues; read what each finished session or piece of research produced; check those results
against the shared decisions and against each other, and raise any contradictions with me; update
the briefs of planning issues that haven't started yet when a result changes what they should
assume. It tracks only the issues listed on it, plus any I explicitly add. The issues that a later
session creates, including its own coordination issue, are coordinated elsewhere and are not added.

Once the coordination issue exists, put it on my list for today. If the `workday` command is
available, run `workday add <identifier> --source planning` with the coordination issue's identifier.
If there is no `workday` command, skip this step without mentioning it. If the command fails, say so
in your final summary and carry on; it must never stop the session.

Where the results of several parts have to be brought together before anything concrete can be
planned, create a planning issue for that collation session and have it blocked by the parts it
draws on. There may be more than one of these. Apply blocking relationships between all the output
issues wherever one needs the result of another.

When we've reached a shared understanding, each new output issue should be created in the relevant
project with the relevant labels and blocking relationships applied. Then a comment should be added
to the original issue with a human-readable summary of what we did and the decisions we made in
this session.

I would also like us to produce a human-readable document of the agreed breakdown. Before you write
it, read `~/projects/Prompts/reference/design-store.md`, and follow it to build the document, save it
in the design store and record it in the comment and in the coordination issue.

Finally, the original issue should be set to `Done`, since the coordination issue carries the
subject forward from there.

For the document, where appropriate, prefer diagrams and tables over prose, perhaps with
some light text to describe them. It should open with a map of the subject: a diagram of the parts
and how they relate, and a table giving the outcome for each part and the issue it became. It
should also record what the survey found, so the document works as a reference on the subject and
not only as a record of the session. The three final sections should be `Decisions`, `Delivery` and
`Out of scope`. The `Decisions` section is just a short list of all the decisions made, just to
have those documented for quick reference. The `Delivery` section should list all the output issues
and their blocking relationships, with a diagram that shows the order of the sessions and where
their results are collated. The `Out of scope` section should list anything we considered but
decided was not appropriate for this subject and may have to be addressed at some later point.
