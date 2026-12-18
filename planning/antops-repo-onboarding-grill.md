---
name: antops-repo-onboarding-grill
description: Grill the user to onboard a repository to antops, so that `repo-change` jobs can run on
it. The agent finds the facts about the repository, agrees the text of its `antops.md` with the user
one section at a time, and writes one issue that carries out the onboarding. Works in either Linear
workspace.
---

LINEAR_ISSUE_NUMBER=<PLACEHOLDER>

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
anything you could look up yourself. The _decisions_ are the user's: put each to them and wait.

The session is done when the frontier is empty: every branch of the design tree visited, nothing
left silently assumed. Do not act on it until the user confirms you have reached a shared
understanding.

Before commencing with the interview, please fully complete your fact finding. When all the facts
are in, summarise them for the user, then print the first round of questions. Do *not* print any
questions before all the facts are in.

---

I want you to read Linear issue `LINEAR_ISSUE_NUMBER`, with its comments and relations. It is a
planning issue, usually in the `Planning` project, that names a repository I want antops to work
on. The aim is to onboard it: to get it to the point where antops can run `repo-change` jobs on it.

If `LINEAR_ISSUE_NUMBER` is not `In Progress` you should change its status now as we begin the
planning.

### What onboarding means

The "Onboarding a repository" section of the antops README lists what must be in place before a
repository's first `repo-change` job, and links to the detail of each item. That list is the
authority: read it, and the sections it links to, from the README in antops's primary checkout,
which is `[antops].checkout` in `~/.config/antops/config.toml`. Do not work from a list of your own.
Also read the README's section on each repository's `antops.md`, which says what the file's eight
sections hold, and read the `antops.md` of two or three repositories that are already in
`config.toml`, to see how others are written.

### Rules that are not up for discussion

State these to me as facts. Do not ask me about them.

- Jobs use the operator's existing checkout. There is no second clone. antops's own repository is
  the one exception, and its second clone already exists. If I have no checkout of the repository
  yet, the output issue clones it to `~/dev/<host>/<project path>`, and that clone is my checkout.
- The `[repos.<name>]` table's name, the `repo` label's name and the repository's name are the same.
- The table's `type` is `repo-change`.
- The repository's base branch must be `main`, and the repository must not be a fork. If either
  does not hold, stop: tell me that antops cannot take this repository yet, record that in a comment
  on `LINEAR_ISSUE_NUMBER`, and create no issue.

### Facts to find

Find all of these yourself before the first round:

- The forge, the project path, and the default branch.
- Whether the repository is a fork.
- Whether my checkout of it exists, and where. The usual place is `~/dev/<host>/<project path>`.
- What CI runs on a pull request, and with which pinned versions of its tools.
- How the repository is versioned, if it is.
- Its pull request template, its `CLAUDE.md` and its README.
- Which Linear workspace its issues will be in. This is the workspace of `LINEAR_ISSUE_NUMBER`
  unless the issue says otherwise.
- Whether a label of the repository's name exists in the `repo` group, on that workspace's roster
  team. The roster team is the `roster_team` of the workspace's `[linear.*]` table in
  `config.toml`.
- Whether the forge's reviewer account can reach the repository. The account is the `review_login`
  of the forge's table in `config.toml`.
- On GitHub, whether Linear's GitHub app covers the repository.

### Decisions to put to me

- **The text of `antops.md`.** Agree it one section at a time, in the order the README gives, with
  your recommended text for each. This is an exception to asking the whole frontier at once: put one
  section to me per round, and only move to the next once I have agreed the text. Base each
  recommendation on the facts you found. A section with nothing to say holds the single word
  `none`.
- **How `antops.md` reaches `main`.** Recommend a direct commit for a repository only I work in, and
  a pull request (a merge request on GitLab) for one shared with the team.
- **The project for the output issue**, when it is `hitl`.
- **The model label and the hard ceiling for the output issue**, when it is `afk`. Recommend a hard
  ceiling of 1 hour.

### The output: one issue

When we've reached a shared understanding, create one issue on the team of `LINEAR_ISSUE_NUMBER`.

It is `hitl` whenever any step needs a human. On GitLab that is always so, because adding Linear's
webhook needs admin rights on the project. On GitHub it is so when the reviewer account cannot
reach the repository, when `antops.md` reaches `main` through a pull request that someone has to
merge, or when anything else we found needs a human to fix. A `hitl` issue goes in
the project we agreed, and the first line of its description is:

```
**Prompt to use:** `hitl-task`
```

Otherwise it is `afk`, in the `Maintenance Runs` project, with the model label we agree. Like
every maintenance run, it states the hard ceiling we agree under a `## Hard ceiling` heading. It
does not get the `**Prompt to use:**` line, because antops runs it.

Either way, the issue carries everything the session that carries it out needs, so that nothing is
left to invent:

- The clone step, if I have no checkout yet.
- The full text of `antops.md`, exactly as we agreed it, and how it reaches `main`.
- The `[repos.<name>]` table to add to `config.toml`.
- The `repo` label to create, and on which team, if it does not exist yet.
- On GitLab, the step that adds Linear's webhook to the project. On GitHub, the check that Linear's
  app covers the repository.
- The daemon restart. A `hitl` session restarts the daemon itself. An `afk` run does not: it says in
  its outcome that a restart is owed, and leaves it to me.
- A "Done when" list, with a check for each item in the README's onboarding list.

When the issue has been created, add a brief comment to `LINEAR_ISSUE_NUMBER` with a link to it and
a human-readable summary of what we found and decided. Do not write a design document: the issue is
the record. Finally, set `LINEAR_ISSUE_NUMBER` to `Done`.
