# Prompts

Prompts for planning and carrying out work tracked in Linear. Each takes a Linear issue number and
reads everything else from the issue.

## Placeholders

`claunch` sends a prompt file whole as the first message of a session. The only thing it fills in is
a line of the exact form `NAME=<PLACEHOLDER>`:

- `LINEAR_ISSUE_NUMBER=<PLACEHOLDER>` is filled with the issue the session is started for.
- Any other `NAME=<PLACEHOLDER>`, such as `TARGET_TEAM`, is given with `--set NAME=VALUE` or asked
  for at launch.

Don't use any other placeholder form, and don't leave a filled-in value behind. claunch refuses a
prompt that still contains `PLACEHOLDER` anywhere after filling. Anything a session needs beyond
these values comes from the issue. Every prompt also starts with frontmatter that gives its `name`
and `description`, which the claunch picker shows.

## `Prompt to use:` line

Every planning, `hitl` or coordination issue starts with a line that names the prompt to run it
with. claunch reads it to suggest that prompt:

```
**Prompt to use:** `<prompt-name>`
```

| Issue type | Prompt it names |
| -- | -- |
| Planning issue | The planning prompt that suits it |
| Issue that holds a half-formed idea or a brain dump | `idea-brainstorm-from-linear-issue` |
| Planning issue to onboard a repository to antops | `antops-repo-onboarding-grill` |
| Planning issue for a written personal plan, such as routines or habits | `personal-plan-from-linear-issue-grill` |
| Planning issue to set up a project that is not software, as a binder project | `binder-project-setup-grill` |
| A binder project's broad-item parent issue | `binder-project-item-plan-grill` |
| A task in a binder project | `binder-project-task` |
| `hitl` issue that is not a planning issue | `hitl-task` |
| `hitl` issue to adopt new Claude models | `claude-model-release` |
| `Coordination: ...` issue | `coordinate-plan`; `coordinate-watch` can also be run on it (below) |
| `Coordination: ...` issue written by a testnet planning prompt | `coordinate-watch` |
| `Planning coordination: ...` issue | `coordinate-breakdown` |
| `Design review: ...` issue | `design-review`; `design-review-response` is run on it too (below) |
| Testnet issue from `investigation-findings-grill` | `plan-testnet-grill` |
| Planning issue for an experiment of several testnet runs, and the follow-up planning issue for each later stage | `plan-testnet-experiment-grill` |
| `afk` issue | None, because antops runs them |

`coordinate-watch` is a companion to `coordinate-plan`, not a replacement. It is kept open while the
work runs, follows the plan's antops jobs and Linear, and reports progress and problems without
being asked. It never reviews code, and it hands anything that needs more reading back to
`coordinate-plan`.

`testnet-plan-document` is not named by any issue. Run it on a testnet planning issue once its
planning session has finished. It reads the run issue and the planning session's summary comment,
and writes a human-readable document of the planned run to the design store. It records the document
in a comment on the planning issue, and does nothing if that comment is already there. It then offers
a design review.

`testnet-run-analysis` is not named by any issue either. Run it on a testnet run issue once the
runner has posted its results comment, whether the run passed, failed or was abandoned. It reads the
issue, the comment, the planning issue and the run directory that `antops show` names, and gives a
short account that leads with the cause of any failure, then the options that follow. A pass gets a
shorter form: the verdict, the figures and any caveats. It changes nothing on
its own. The session then stays open to discuss the run, and it posts the account, files defects or
raises a new planning issue only when asked. Use it in place of going back to the planning session,
which has usually used much of its context by then.

`testnet-experiment-document` and `testnet-experiment-readout` are not named by any issue. See
"Testnet experiments" below for when to run them.

`afk-task` is not named by any issue either. Run it on an `afk` issue for a repository that antops
does not support yet, to start by hand work that antops would otherwise run. The issue is still
written to be carried out unattended; the prompt only tells the agent to read it, set it to
`In Progress` and do the work.

`hitl-tutorial-task` is not named by any issue. Run it on a `hitl` implementation issue in place of
`hitl-task` when you want to understand the work and not only get it done. You carry out every step
yourself. The agent tells you exactly what to do and what each step is for, checks it afterwards,
and keeps Linear up to date. The issue still names `hitl-task`, so claunch will suggest that one:
choose this prompt in its place.

`design-review-response` is not named by any issue. It is the author's side of a design review, and
is run on the same `Design review: ...` issue as `design-review`. See "Design reviews" below.

The prompt is named by the `name` in its frontmatter. Every prompt that creates one of these issues
tells the agent to write the line.

## Design reviews

A design review is optional. The planning prompts that produce a design ask whether you want one,
`testnet-plan-document` asks for a testnet plan, and `testnet-experiment-document` asks for a stage
of a testnet experiment. `open-subject-breakdown-from-linear-issue-grill`
does not ask, because a breakdown is not a design. On a yes, the session creates a
`Design review: ...` issue that blocks the output issues, so none of them starts until the review is
closed.

Two sessions are open side by side on the review issue and exchange rounds as comments on it. You
tell each one when the other has posted.

| Session | Prompt | How to start it |
| -- | -- | -- |
| Reviewer | `design-review` | A fresh session, with a model from a different vendor than the one that planned the design |
| Author | `design-review-response` | `claunch` on the review issue, or paste the prompt into the planning session that produced the design |

When you paste the author prompt, put the review issue's number in its `LINEAR_ISSUE_NUMBER` line. If
you leave the line as it is, the session looks for the review issue it created and asks you to
confirm it.

The reviewer judges against `reference/design-review-rubric.md`, which is maintained by hand. Each
finding names the criterion it came from, so you can see which criteria earn their place.

### Starting a Codex reviewer by hand

`claunch` cannot start Codex yet. Run this in bash or fish, with the review issue in place of
`INFRA-1234` and the repository the design is about in place of `<dir>`. If there is no repository,
any directory will do.

```
codex --no-daemon -C <dir> -s read-only -a on-request --search -- "$(sed 's/^LINEAR_ISSUE_NUMBER=.*/LINEAR_ISSUE_NUMBER=INFRA-1234/' ~/projects/Prompts/helpers/design-review.md)"
```

- `LINEAR_API_KEY` must be set in the shell to the key of the workspace the issue is in. Codex reads
  it from there, because `~/.codex/config.toml` names it as the token for the `linear` server.
- `--no-daemon` is what makes Codex use that key. Without it, the session may run in a shared
  background server that holds the other workspace's key, or none.
- `-s read-only` lets the session read the whole disk and write nothing. Its shell commands have no
  network, but Linear and web search still work. `--search` makes web search live.
- Add `-m <model>` to use a model other than the default in `~/.codex/config.toml`.
- Codex asks you to approve each comment it posts. In a git repository it has not seen before, it
  first asks whether you trust the directory.

## Testnet experiments

Use these prompts for an experiment: several testnet runs that together answer one question, such
as which change caused a regression. For a single run, use `plan-testnet-grill`.

An experiment runs in stages. A stage is a set of runs that can all be specified now, because none
of them depends on the result of another. You do not work the stages out beforehand:

- List the runs you have in mind in the planning issue. Grouping them is optional.
- The first `plan-testnet-experiment-grill` session proposes the stages, and you agree them in the
  interview. It creates issues for the first stage only, and records the later stages as an outline
  in the follow-up planning issue.
- Each later session decides its stage again from the result of the stage before it, so the outline
  can change.

For each stage:

1. Run `plan-testnet-experiment-grill` on the planning issue. It creates the run issues, a
   comparison issue, a coordination issue and a follow-up planning issue for the next stage.
2. Run `testnet-experiment-document` on the same issue. It writes the stage's document and offers a
   design review.
3. Submit the runs with `antops submit testnet-run <issue>` and the comparison with
   `antops submit maintenance-run <issue>`. The comparison is a maintenance run, not a testnet
   run. The coordination issue gives each command. Then start `coordinate-watch` on the
   coordination issue, and keep it open while the runs execute.
4. Each run stops in `In Review`. If it ended in anything but a clean pass, run
   `testnet-run-analysis` on it. Move it to `Done` to accept it. antops holds the comparison in
   its queue until every run is `Done`, then starts it.
5. When the comparison has posted its results, run `testnet-experiment-readout` on the comparison
   issue. It records the result in the follow-up planning issue, or concludes the experiment.
6. If the experiment continues, run `plan-testnet-experiment-grill` on the follow-up planning
   issue, and repeat from step 2.

### Coordinating a stage

Use `coordinate-watch` on the stage's coordination issue, not `coordinate-plan`.

- `coordinate-watch` reports each verdict in one line and names the prompt to run next. It does not
  diagnose a failed run.
- Do not run `coordinate-plan` when the stage finishes. The readout in step 5 finishes it.
- Run `coordinate-plan` only when `coordinate-watch` tells you to, which is when a tool change's
  merged pull request changes what a run issue should say.

## Binder projects

A binder project is a project that is not software, such as selling a flat or selling a record
collection, run with Claude Code and Linear. Linear holds the work: each project is a Linear project,
each broad item is a parent issue, and each task is a `hitl` sub-issue. A private repository for
each project, called its binder and cloned at `~/projects/<slug>`, holds what has been learned:
plans, dated and tagged notes, and the documents tasks produce, as HTML.

| Prompt | What it does |
| -- | -- |
| `binder-project-setup-grill` | Sets a project up from a planning issue: the Linear project, a parent issue per broad item, and the binder |
| `binder-project-item-plan-grill` | Plans one broad item, writes its plan and notes, and creates its tasks |
| `binder-project-task` | Carries out one task with you, and writes what it learned into the binder |

Start each session in the binder with `claunch new <ISSUE> -d <slug>`, and ask a quick question that
belongs to no issue with `claunch new query -d <slug>`. The rules are in
`reference/binder-project.md`. A new binder starts from the skeletons beside it,
`reference/binder-project-claude-md.md` and `reference/binder-project-gitignore`.

## Adopting a new Claude model

The label group named `model` in Linear is the list of Claude models. antops accepts the models in
it, and claunch's model picker lists them, newest first. Each label is named with the exact ID that
`claude --model` takes. Adopting a model needs no release of either tool.

When a model you want to use is released:

1. Create a `hitl` issue in the `Tooling` project from `templates/claude-model-release-issue.md`,
   with the name and ID of each new model.
2. Start it with `claunch new <ISSUE>` on the machine that runs the antops jobs, and accept the
   `claude-model-release` prompt.

The session goes through these steps with you, and asks before it changes anything:

1. Check that the `claude` CLI accepts each new ID.
2. Add the labels: to the `model` group on INFRA (work) and PER (personal), and as a plain label on
   V2. Old models are kept unless you ask to retire one.
3. Set the default models for antops in `~/.config/antops/env`, and restart its daemon.
4. Move the claunch routines to a new model, if you want to.
5. Add a `modelSettings` entry to the Claude Code settings, if you want one.
6. Find old model IDs in these prompts, the antops and claunch READMEs and `release-ops`, and fix
   the ones you agree to.
7. Record what changed on the issue, and close it.

Do not name a model ID in a prompt as a recommendation or a default, because it goes out of date.
Write "the newest Opus in Linear's `model` group" for coordinators and complex work, or "the newest
Sonnet" for simple fixes.

## Issue templates

Some prompts expect their issue to have a set shape. The shape is kept as a template in
`templates/`, which a person or a breakdown session copies and fills in to write the issue. The
prompt reads the issue, not the template.

| Template | Prompt that carries out the issue |
| -- | -- |
| `templates/autonomi-x0x-app-architecture-issue.md` | `autonomi-x0x-app-architecture-grill` |
| `templates/claude-model-release-issue.md` | `claude-model-release` |

## Workspaces

There are two Linear workspaces: work and personal. The personal workspace mirrors the work
conventions exactly: the same statuses, the same `afk` and `hitl` labels, the same `model` and
`repo` label groups, and the same project names. A prompt that names only those conventions, and
not a particular team, works unchanged in either workspace.

| Folder | Workspace |
| -- | -- |
| `planning/` | Either. Issues are created on the team of the issue being planned, or on `TARGET_TEAM`. |
| `helpers/` | Either. |
| `autonomi/` | Work only. These prompts are about the Autonomi network. |
| `testnets/` | Work only. These prompts plan Autonomi testnets and analyse their runs. |
| `templates/` | Either. Not prompts: issue templates. |
| `reference/` | Either. Not prompts: files that prompts tell a session to read, such as the rules for the design store, the template its documents start from, the design review rubric, and the rules for binder projects with the skeleton `CLAUDE.md` and `.gitignore` a new binder starts from. |
| `scripts/` | Either. Not prompts: scripts that prompts run, such as the watcher behind `coordinate-watch`. |

Work-only prompts are not made workspace-aware; use them only in work sessions.

Outside this folder, the `weekly-report` skill (`~/.claude/skills/weekly-report`) is also work-only.
It hard-codes the `v2.0` team and its work projects.
