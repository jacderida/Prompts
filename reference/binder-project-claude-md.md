<!--
  Skeleton CLAUDE.md for a new binder. The binder-project-setup-grill session copies this file to
  the binder's CLAUDE.md and replaces every {{...}} marker with what was agreed in its interview.
  Delete a part marked "optional" when it does not apply. Delete this comment, and check that
  `grep -n '{{' CLAUDE.md` prints nothing before committing.
-->
# {{Project name}}

{{One or two short paragraphs, in the operator's words: what the project is, why it is being done,
and what done looks like for the whole project.}}

This folder is the project's **binder**: a private git repository that holds what has been learned
along the way. It never tracks work; Linear does that. The rules for binder projects are in
`~/projects/Prompts/reference/binder-project.md`. Read that file before you write anything here.

## Linear

| | |
| -- | -- |
| Workspace | {{Linear workspace, such as `personal`}} |
| Team | {{Team name and key}} |
| Project | {{Linear project name, with its URL}} |
| Target date | {{Target date, or delete this row if there is none}} |

The project's description carries this line, which is how every session finds this binder:

```
**Binder:** jacderida/{{slug}} at ~/projects/{{slug}}
```

Each broad item is a parent issue in the project, and each task is a `hitl` sub-issue of a broad
item. Work in progress, including anything waiting on the real world, is tracked there and nowhere
in this binder.

## Standing facts

{{The facts every session needs and should not ask again, as a short list in plain sentences. For
example: what the operator already owns or has to hand, people involved and their roles, fixed dates,
limits the operator has set, and preferences. No secret values: refer to a secret by name, and never
write down a password or an account number.}}

## Layout

```
CLAUDE.md                     this file
.gitignore                    ignores every folder named files/
reference/                    records about the whole project, as HTML, created when needed
items/<PARENT-ID>-<slug>/     one folder per broad item
  plan.html                   how the item will be done, from its planning session
  notes.html                  the findings log: dated entries, newest first
  <document>.html             reference documents that tasks produce
  files/                      the operator's photos, PDFs and scans (not in git)
```

Every document except this file is self-contained HTML built from
`~/projects/Prompts/reference/design-document-template.html`, written for the operator to read.

`files/` holds the operator's own photos and documents. Read them straight from their paths: Claude
Code reads images and PDFs. Never move, rename or delete them, and never commit them.

## Searching

To answer a question, search what has been learned before you look anything up:

```
grep -ril '<word>' items/*/notes.html items/*/plan.html reference/
grep -h -B1 -A4 '\[price\]' items/*/notes.html
```

Notes are tagged `[decision]`, `[price]`, `[advice]` or `[finding]`, as literal text, so grep finds
every entry of one kind.

## Rules

- **Findings rule.** Every session ends by writing what it learned into the binder: prices, advice,
  decisions and findings go into the right item's `notes.html`, in the format that
  `binder-project.md` gives. This is never skipped. A session with no issue writes `no issue` where
  an entry names its issue.
- **Commit rule.** Commit only the files you changed, straight to `main`, and push. If the push is
  rejected, run `git pull --rebase` and push again. Never force a push, and never commit anything
  under `files/`.
- **Settled choices stay settled.** An item's `plan.html` records the choices already made. Do not
  reopen one unless the operator does; if the approach changes, update `plan.html` and add a
  `[decision]` note.
- **No work tracking here.** Do not create Linear issues from a quick-question session. If a question
  turns up work to do, tell the operator.
