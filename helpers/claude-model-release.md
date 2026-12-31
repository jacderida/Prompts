---
name: claude-model-release
description: Adopt newly released Claude models, working together with the user. Carries out one
`hitl` issue written from `templates/claude-model-release-issue.md`. Checks the CLI accepts each
model, adds the Linear labels, moves the defaults in the user's own config, and looks for old model
IDs left behind. Needs no code release.
---

LINEAR_ISSUE_NUMBER=<PLACEHOLDER>

I want us to adopt the new Claude models named in Linear issue `LINEAR_ISSUE_NUMBER` together. You
do the checks and the edits, and I make the choices.

### Background

The label group named `model` in Linear is the only list of Claude models. Each label in it is named
with the exact ID that `claude --model` takes. antops accepts the models in the group, and claunch's
model picker lists them, newest first. Adopting a model therefore means adding labels and changing
settings. It should not need a change to the code of either tool.

If you find a list of models or a default that is fixed in code, and it stops a new model from being
used, do not change it here. Tell me, and record it as a finding for a separate issue. The fallback
values in the code of antops and claunch are not findings: a setting or the `model` group overrides
them.

### Before we start

Read the issue, its comments and its relations. It gives the name and ID of each new model, and may
record steps already done and choices I have already made. Then check these, and tell me, without
changing anything, if any does not hold:

- The issue has the `hitl` label and names at least one model ID.
- Its status is `Todo`. `In Progress` or `Blocked` is also fine when an earlier session could not
  finish it. In that case a comment headed `## Blocked` says what is outstanding, so pick it up
  from there.
- Every issue that blocks it is `Done`.

If they all hold, set the issue to `In Progress`.

Take the steps below in order. In each one, look at the current state first, show me what you
intend to change, and wait for me to confirm before you change it. When a step is finished, verify
it and tell me the result before you start the next. A choice the issue already records is settled,
so do not ask about it again: show me the edit it leads to. If a step is already done, verify it and
move on.

The config files in these steps hold secrets. Read and show only the lines you need, never a whole
file, and never put a secret in the conversation, a commit or Linear.

### 1. Check the CLI

This has to run on the machine that runs the antops jobs. If you are not sure that this is that
machine, ask me. For each new ID, run:

```
claude -p "reply with OK" --model <id>
```

If any of them fails, stop. Show me the error and the output of `claude --version`, because an old
CLI is a likely cause. Change nothing else until every ID works.

### 2. Add the Linear labels

| Workspace | Team | What to add for each ID |
| -- | -- | -- |
| `work` | INFRA | A label in the `model` group |
| `personal` | PER | A label in the `model` group |
| `work` | V2 | A label that is not in a group, like the team's other `claude-*` labels, with their colour and the description `Implement with Claude <name>` |

Name each label with the exact ID. antops and claunch pass the name straight to the CLI, so a typo
only shows up when a session fails to start.

Add the labels with `linear labels add`, which reaches both workspaces. Do not use this session's
Linear tools for this, and do not ask me to add labels by hand. These are the commands for one
model:

```
linear labels add <id> --workspace work --team INFRA --group model
linear labels add <id> --workspace personal --team PER --group model
linear labels add <id> --workspace work --team V2 --color grey --description "Implement with Claude <name>"
```

`--color` is needed only for V2. A label in the `model` group takes the group's colour, which is the
same grey.

Run both of the `labels ls` commands below first, and leave out any label that already exists. Show
me every command that is still needed, for all three teams, and wait for one confirmation. Then run
them all. If a command fails, show me the error and stop before the next one.

Verify all three teams with these commands, which read either workspace:

```
linear labels ls --workspace work
linear labels ls --workspace personal
```

Do not retire or delete an old model's label unless I ask. Old models stay usable.

### 3. Set the antops defaults

Three settings in `~/.config/antops/env` name a model:

| Setting | Used for |
| -- | -- |
| `ANTOPS_CLAUDE_MODEL` | A job with no `--model`, no model fixed by its type and no model label |
| `ANTOPS_MERGE_PR_MODEL` | Every `merge-pr` job |
| `ANTOPS_ONESHOT_MODEL` | The model label on an issue made by `antops submit repo-change --oneshot` |

Show me the current value of each. If one is not set, say so: antops then uses a default from its
own code, which may be an older model. Ask me which model each should use, and recommend one: the
newest Opus for the first, and the newest Sonnet for the other two. Each has to be in the `model`
group of both workspaces.

After the edit, restart the daemon with `systemctl --user restart antops`, and check with
`systemctl --user status antops` that it came back up. Tell me if an `antops run` is open in a
terminal, because I have to restart that one myself.

### 4. Move the claunch routines

Each routine in `~/.config/claunch/config.toml` can have a `model` key. Show me how many routines
use each model, and ask whether to move them to a new one: all, some or none. Edit only the `model`
keys, then check that the file still parses as TOML and count the models again.

Leave the top-level `models` key alone if there is one. It is only the picker's fallback for when
Linear cannot be read.

### 5. Check the Claude Code settings

Show me the `model` and `modelSettings` entries in `~/.claude/settings.json`. Ask whether any of the
new models should have a `modelSettings` entry, such as an effort level. If I say yes, make the edit
and check that the file still parses as JSON.

### 6. Look for old model IDs

Search these places for model IDs, and for names such as "Opus" followed by a version number:

- `~/projects/Prompts`
- `README.md` in `~/dev/gitlab.com/autonomi-private/antops`
- `README.md` in `~/dev/gitlab.com/autonomi-private/claunch`
- `~/dev/gitlab.com/autonomi-private/release-ops`

```
grep -rnE 'claude-(opus|sonnet|haiku|fable)-[0-9]|(Opus|Sonnet|Haiku|Fable) [0-9]' --exclude-dir=.git <path>
```

Update each checkout first if it is clean and on its default branch. If it is not, search
`origin/HEAD` with `git grep` after a fetch, and leave the checkout as it is. If the new models
belong to a family whose name is not in the pattern, add it.

What matters is an ID that reads as a recommendation or a default. An ID in sample output, in a
record of something that happened, or in an example of the format can stay. List the ones that
matter, with the change you suggest for each, and fix the ones I agree to. Where the text can do
without an ID, prefer wording such as "the newest Opus in Linear's `model` group", so that it does
not go out of date again.

Follow each repository's own conventions for the change. In `~/projects/Prompts`, commit straight to
`main` and push. In the others, open a pull request, or a merge request on GitLab, with
`LINEAR_ISSUE_NUMBER` in its title. Do not merge it unless I ask.

### 7. Close the issue

Show me a short summary of what changed in each place, and what was left as it was, and ask me to
confirm. Then add a comment to the issue that begins with the heading `## Outcome` and records:

- The models adopted, and the CLI version they were checked with.
- The labels added on each team.
- The antops settings, the claunch routines and the Claude Code settings, each with its old and new
  values, or that it was left alone.
- The old IDs that were fixed, with links to any pull requests.
- Any findings that need a separate issue. Offer to create those issues, and do so if I agree.

Set the issue to `Done`. If a pull request from step 6 is still open, leave the issue `In Review`
instead, and say in the comment that merging it is all that remains.

If we cannot finish, add a comment that begins with the heading `## Blocked` saying which steps are
done and what is outstanding, and set the issue to `Blocked`. If the team has no `Blocked` status,
leave it as `In Progress`.
