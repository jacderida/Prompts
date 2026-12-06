---
name: research-issue-grill
description: Grill the user to turn a planning issue describing some research into one or more
fully specified research issues in the `Research` project, which antops `research` jobs carry out
unattended. Use a powerful model for this planning; the research itself runs with the model the
user chooses for each issue.
---

LINEAR_ISSUE_NUMBER=<PLACEHOLDER>

Interview the user relentlessly until you reach a shared understanding about the research described
in Linear issue `LINEAR_ISSUE_NUMBER`. Map this as a **design tree**: every decision branches into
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
environment (filesystem, tools, Linear, source repositories, the web), dispatch a sub-agent to find
it; don't ask the user for anything you could look up yourself. The _decisions_ are the user's: put
each to them and wait.

The session is done when the frontier is empty: every branch of the design tree visited, nothing
left silently assumed. Do not act on it until the user confirms you have reached a shared
understanding.

Before printing the first round, complete your fact finding, then give the user a brief overview of
the planning issue and the relevant facts, in plain prose without excessive parentheses. Do not
print any questions before all the facts are in.

---

## Start

1. Read Linear issue `LINEAR_ISSUE_NUMBER`, with its comments and relations. It is a planning issue
   describing research to be done. If it is not `In Progress`, set it to `In Progress` now.
2. Read the research issue format at
   `/home/chris/dev/gitlab.com/autonomi-private/antops/.claude/skills/run-research-from-issue/issue-format.md`.
   Every issue you create must follow it exactly. If the file does not exist, stop and tell the
   user: the antops `research` job type (INFRA-847) has not landed yet.
3. Read the skill beside it, `SKILL.md`, so you know what the job already fixes and do not ask about
   it: the results comment, the evidence standard, the deviations record, "Further questions", the
   secret rules, cloud teardown, and the default boundaries.

## Facts to find before the first round

- The current state of each source the planning issue mentions: the repository's existence, its
  latest release tag or commit, and the docs worth pointing at.
- Which research destinations are configured: the `[repos.*]` tables with `type = "research"` in
  `~/.config/antops/config.toml`, and the labels in Linear's `repo` label group. The catch-all is
  `chris-oneil-findings` (`jacderida/findings`). A destination the user wants that is not configured
  must be raised: it needs onboarding (a repository, a label, a table) before the job can run.
- Any other issues in the `Research` project that overlap with this research.
- Which variable names exist in `~/.config/antops/research.env`. Check them only with
  `grep -o '^NAME=' ~/.config/antops/research.env` or a count; never print the file or a value.

## The design tree must cover

- **How many research issues.** One per coherent question set; split when the parts have different
  boundaries, models, destinations or would exceed a sensible ceiling together.
- **Purpose**: the decision or understanding each issue feeds.
- **Questions**: numbered, each answerable. Push back on vague ones.
- **Sources**: repositories (with refs), docs and URLs, or `none`.
- **Experiments**, stated as goals. For each: the goal, the decision it feeds, what each possible
  outcome would mean, and a suggested setup and measurements. Remind the user that the setup is not
  binding: the agent adapts it to reach the goal, so the issue should not over-specify steps. Or
  `none`.
- **A dedicated boundaries and grants round.** Walk every default boundary one by one and ask keep
  or grant:
  1. production writes;
  2. real funds;
  3. cloud resources;
  4. credentials;
  5. `sudo` and system-wide installs.
  For each grant, settle its exact scope, its cap (spend, count, size), and any credential by
  variable name. Confirm each named variable exists in `research.env` with the safe check above. If
  it does not, the user must add it before the job is submitted; say so in the final summary.
  Prefer goals and caps over enumerated actions: the agent needs room to use judgement, and an
  over-tight grant makes the run fail. Then ask for any extra boundaries specific to this research.
- **Ceiling**: one wall-clock duration for the whole job, with a short justification. With cloud
  resources granted, the ceiling also bounds how long they can live.
- **Findings destination**: the `repo` label (the catch-all unless something fits better), the
  file paths, and which questions each file answers. In the catch-all the default is
  `<ISSUE>-<short-slug>/`.
- **Briefing**: audience, length, and what the reader should be able to do afterwards.
- **Optional sections** where useful: What is already known, Scope, Writing rules.
- **Model**: recommend a model label from Linear's `model` group for each issue, with a reason, and
  let the user choose.
- **Relations**: what each research issue blocks or is blocked by.

## When the user confirms a shared understanding

1. Create each research issue in the `Research` project on the team of `LINEAR_ISSUE_NUMBER`,
   written exactly in the format, with the labels `afk`, the chosen model, and the destination's
   `repo` label. Put detail meant only for the agent in a collapsible `Agent notes` section at the
   end.
2. Add the blocking relations agreed.
3. Comment on `LINEAR_ISSUE_NUMBER` with a short human-readable summary: the issues created, the
   decisions made, the grants given, and anything the user must do before submitting (a credential
   to add to `research.env`, a destination to onboard).
4. Set `LINEAR_ISSUE_NUMBER` to `Done`.
5. Finish by printing, for each issue, the command that submits it. Do not run it:

   ```
   antops submit research <ISSUE>
   ```
