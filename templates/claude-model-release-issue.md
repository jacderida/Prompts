# Template: issue to adopt new Claude models

This is the shape of an issue that the `claude-model-release` prompt carries out. Use it when
Anthropic releases a Claude model that you want to use in claunch and antops.

Write the issue by copying the template below and filling it in. The issue goes in the `Tooling`
project on the INFRA team in the work workspace, and has the `hitl` label and no model label. One
issue can cover several models released together.

## How to fill it in

- **New models** needs the exact ID that `claude --model` takes, because the Linear labels are named
  with it. The name is used in label descriptions.
- **Defaults already decided** is optional. The session asks about anything left out, so delete the
  lines you have not decided, or the whole section.
- **Already done** is optional too. The session verifies what it lists and does not repeat it.

## The template

````markdown
**Prompt to use:** `claude-model-release`

Adopt the Claude models below, following the `claude-model-release` procedure.

## New models

| Name | ID |
| -- | -- |
| Claude <name and version> | `<model ID>` |

## Defaults already decided

* `ANTOPS_CLAUDE_MODEL`: `<model ID>`
* `ANTOPS_MERGE_PR_MODEL`: `<model ID>`
* `ANTOPS_ONESHOT_MODEL`: `<model ID>`
* claunch routines: <all, some or none move, and to which model>
* Claude Code `modelSettings`: <an entry for a new model, or none>
* Models to retire: <none, unless there is a reason>

## Already done

* <a step that is finished, such as a label that exists>
````
