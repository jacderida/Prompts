# Binder projects

Read this before you work in a binder project: setting one up, planning one of its broad items,
carrying out one of its tasks, or answering a question inside its binder.

A binder project is a way to run a project that is not software from the terminal, with Claude Code
and Linear. Selling a flat is one example; selling a collection of CDs and vinyl is another. Nothing
here assumes a property, decorating, a budget, purchases or tradesmen. A project uses the parts of
this method it needs and creates the documents it needs.

The three prompts that run a binder project, and every binder's `CLAUDE.md`, point to this file. The
rules are kept here, once.

| Prompt | Folder | Started from |
| -- | -- | -- |
| `binder-project-setup-grill` | `planning/` | A `hitl` issue in `Planning` that describes the project |
| `binder-project-item-plan-grill` | `planning/` | A broad item's parent issue, or a sub-item's issue |
| `binder-project-task` | `helpers/` | A task, which is a `hitl` sub-issue of a broad item |

## Linear holds the work; the binder holds what was learned

**Linear holds the work.** What is to be done, and whether it is done, lives in Linear and nowhere
else.

| Thing | In Linear | What it carries |
| -- | -- | -- |
| Project | One Linear project on the team, such as `Flat Sale` or `Record Sale` | A line `**Binder:** jacderida/<slug> at ~/projects/<slug>` in its description, and a target date if the project has one |
| Broad item | A parent issue in the project, such as "Paint hallway" or "Catalogue the collection" | First line `` **Prompt to use:** `binder-project-item-plan-grill` `` |
| Sub-item | A sub-issue of a broad item that is big enough to be planned on its own, such as "Decorate the main door" inside "Decorate the hallway", or "Grade the box sets" inside "Catalogue the collection". It has no `hitl` label | First line `` **Prompt to use:** `binder-project-item-plan-grill` `` |
| Task | A `hitl` sub-issue of a broad item or of a sub-item | First line `` **Prompt to use:** `binder-project-task` ``, and what done looks like |
| Research | An `afk` issue in the `Research` project, labelled `repo › personal-findings` and with a `model` label | Follows antops's research issue format, and blocks the tasks that need it |

A binder project has no coordination issue. A broad item's parent issue and its sub-issues already
show how the item is going. The parent issue stays `In Progress` while its tasks are open.

**Sub-items.** When planning a broad item turns up a part big enough to need its own plan, the
item-planning session creates it as a sub-item: a placeholder sub-issue, planned later in its own
item-planning session. A sub-item is planned and worked exactly like a broad item: its tasks are its
own `hitl` sub-issues, it has its own folder, plan and notes, and it stays `In Progress` while its
tasks are open. Two things differ:

- Its enclosing item's plan lists it as one step, and other steps can be blocked by it like any
  task.
- When it is planned, the enclosing item's `plan.html` and `[decision]` notes are read first and are
  settled for it too, such as a paint already chosen for the whole hallway. Its own plan and notes
  link back to the enclosing item.

A sub-item can hold sub-items of its own in the same way, but keep the nesting shallow. Everything
said below about a broad item applies to a sub-item.

A task that waits on the real world, such as an order waiting to be delivered or a buyer who has not
replied, stays open in Linear until it is done. It carries a `## Waiting` comment that says what is
outstanding and when it is expected.

**The binder holds reference material only.** It is a private GitHub repository,
`jacderida/<slug>`, cloned at `~/projects/<slug>`. It records what has been learned: decisions,
prices, advice, findings, plans and the documents tasks produce. It never tracks work. Do not tick
things off in a file, keep a to-do list in it, or record that something is waiting.

## Layout

```
CLAUDE.md                         standing context, layout and rules (Markdown, read by Claude Code)
.gitignore                        contains `files/`, which ignores a folder of that name at any depth
reference/                        records about the whole project, as HTML, created only when needed
items/<PARENT-ID>-<slug>/         one folder per broad item or sub-item, e.g. items/PER-80-paint-hallway/
  .gitkeep                        keeps the folder in git until it holds a document
  plan.html                       written by the item-planning session
  notes.html                      the findings log
  <document>.html                 reference documents a task produces
  files/                          photos, PDFs and scans the operator drops in (git-ignored)
```

- An item folder is named `<PARENT-ID>-<slug>`: the parent issue's identifier, then a slug of its
  title. A slug is lower case, with words joined by hyphens, such as `paint-hallway` or
  `catalogue-the-collection`. The binder's own slug follows the same rule, such as `flat-sale`.
- The setup session creates each item folder with an empty `.gitkeep` and nothing else. `notes.html`
  and `plan.html` are created by the first session that has something to put in them. The `.gitkeep`
  can stay.
- A broad item added later, as a parent issue written by hand, has no folder yet. The first session
  for it creates `items/<PARENT-ID>-<slug>/`.
- A sub-item's folder sits beside the others, never inside its enclosing item's folder, such as
  `items/PER-95-decorate-the-main-door/` beside `items/PER-80-decorate-the-hallway/`. That keeps every
  search over `items/*/` working. Its first session creates it.
- To find an item's folder, list `items/<PARENT-ID>-*`. The identifier is what identifies it; do not
  rename a folder when an issue's title changes.
- Name a task's documents by what they hold, such as `chosen-materials.html`, `order-list.html` or
  `listing-draft.html`, never by date or version.
- A record about the whole project, rather than one item, goes in `reference/`, such as
  `reference/catalogue.html` for a record collection or `reference/contacts.html` for an estate
  agent's and a solicitor's details. Create `reference/` the first time it is needed.
- `files/` holds what the operator drops in: photos, PDFs, scans and screenshots. Claude Code reads
  an image or a PDF straight from its path. Never commit anything under `files/`, and never move,
  rename or delete the operator's files.

| Example | Flat sale | Record sale |
| -- | -- | -- |
| Binder | `jacderida/flat-sale` | `jacderida/record-sale` |
| A broad item | `items/PER-80-paint-hallway/` | `items/PER-91-catalogue-the-collection/` |
| In its `files/` | Photos of the cracks in the hallway | Photos of each sleeve and label |
| A task document | `chosen-materials.html`, with links and prices | `listing-draft.html` |
| In `reference/` | `contacts.html` | `catalogue.html` |

## Finding the binder

Every session finds the binder the same way:

1. Find the Linear project the issue belongs to. For a task, that is its parent issue's project.
2. Read the `**Binder:**` line in the project's description. It gives the repository and the clone,
   such as `**Binder:** jacderida/flat-sale at ~/projects/flat-sale`.
3. Check that the session's working directory is that clone: `git rev-parse --show-toplevel` must
   print the clone's path with `~` expanded.

If the project has no `**Binder:**` line, stop and tell the operator. If the working directory is not
the clone, stop and tell the operator to relaunch with:

```
claunch new <ISSUE> -d <slug>
```

Never clone the binder yourself, and never write binder files anywhere else. Run `git pull
--ff-only` in the clone before you read it, so that you see what other sessions have pushed.

## HTML documents

Every document in the binder except `CLAUDE.md` is one self-contained HTML file, built from
`~/projects/Prompts/reference/design-document-template.html`. Follow "Writing a document" in
`~/projects/Prompts/reference/design-store.md`, and its rules for a self-contained file, with these
differences:

- The file goes in the binder, not in the design store, at the path this file gives.
- The kicker names the issue, the kind of document and the date, such as
  `PER-80 · plan · 29 December 2026`.

In short: copy the template, set `<title>`, replace everything inside `<div class="page">` with the
document's content, keep the template's styles, and delete its guidance comments and example
content. Styles are inline, diagrams are inline SVG, and any image is embedded as a data URI. No
script is needed to read it, and it holds no secret values: refer to a secret by name, and never
write down a password, an account number or a card number.

Documents are edited in place. Never copy one to make a new version, and never number or date a
file name. Git history records what changed.

## Writing standard

Every document is written for the operator to read, months later, without the conversation that
produced it. Use plain prose and short sentences. Use a table where it helps, such as a comparison of
options or a list of products with prices. Write out what you mean: no agent shorthand, no
unexplained abbreviations, no references to "the session" or "Q3 above". Give every price, date and
measurement with its unit.

## `notes.html`: the findings log

Each item has one `notes.html`. It is a log of dated entries, newest first. Every session that
learns something about the item adds entries to it.

Each entry has:

- **The date** the entry was written, as `YYYY-MM-DD`.
- **The issue** it came from, as a link to the issue in Linear. A session with no issue writes
  `no issue`.
- **One tag**, written as literal text in square brackets.
- **A title**: one line that says what the entry is about.
- **Plain prose**: one or more short paragraphs, or a small table.

| Tag | Used for | What the entry must say |
| -- | -- | -- |
| `[decision]` | A choice the operator made | What was chosen, what else was considered, and why |
| `[price]` | A price seen anywhere | What, where (a shop, a site or a person, with a link where there is one), how much, and the date it was seen |
| `[advice]` | Advice from anyone, such as an agent, a shop assistant, a guide or Claude's own judgement | What the advice is, and its source |
| `[finding]` | A fact found out, including research findings | The fact, and where it came from, with a link to the full report where there is one |

The tag must appear in the file as literal text, such as `[price]`, so that plain grep finds every
entry of one kind across the project:

```
grep -l '\[price\]' items/*/notes.html
grep -h -A3 '\[decision\]' items/*/notes.html
```

Write each entry in this form, inside one `<section id="notes">` with the heading `Notes`. The badge
holds the literal tag, so the tag appears once as text and is shown as a badge:

```html
<article class="sub">
  <div class="kicker">2026-12-29 · <a href="https://linear.app/…/issue/PER-93">PER-93</a></div>
  <h3><span class="pill warn">[price]</span> First UK pressing of the debut album, very good condition</h3>
  <p>£35 to £42 in the last ten sales on Discogs, seen on 29 December 2026. A local record shop
  offered £20 for it on the same day.</p>
</article>
```

Use `pill plan` for `[decision]`, `pill warn` for `[price]`, `pill ok` for `[advice]` and a plain
`pill` for `[finding]`. Put a new entry above the others, straight after the `Notes` heading. Do not
edit or delete an old entry to change what it says: add a new entry that says what changed. Correct
only a plain mistake, such as a typo.

The page's header has the kicker `<PARENT-ID> · notes`, the title `<Item title>: notes` and a lede of
one sentence saying what the item is.

**Open questions.** When a session finds that research or a later step is needed but no issue
exists for it, it records a `[finding]` entry whose title begins `Open question:`. The next
item-planning session looks for these with `grep -h -A3 'Open question:' items/<item>/notes.html`
and settles each one.

## `plan.html`: the item's plan

The item-planning session writes `plan.html` after its interview, in the way a planning session
writes a software design document. It has these sections:

- **The outcome:** what the item is for and what done looks like for the whole item.
- **The approach:** the approach chosen, and in brief the options that were turned down and why.
- **Steps:** the tasks in order, in a table with each task's issue identifier, linked to Linear,
  what it covers and what blocks it.
- **Before work starts:** what must be in place first, such as something to buy, someone to
  contact or a research issue to finish.
- **Decisions:** a short list of every decision made, for quick reference.

The kicker is `<PARENT-ID> · plan · <date>`.

A task session does not reopen choices the plan settled. If the approach changes during a task,
because the operator decides so or because the real world forces it, the session updates `plan.html`
in place and adds a `[decision]` entry to `notes.html` saying what changed and why.

## The findings rule

Every session ends by writing what it learned into the binder: prices, advice, decisions and
findings go into the item's `notes.html`, and anything worth keeping as a document goes into the item
folder or `reference/`. This is what stops Linear and the binder drifting apart, so it is never
skipped, whether the session finished its work, is waiting on the real world, or is blocked. A
session that learned nothing new says so in its final summary.

## Committing

Commit straight to `main` and push. There is no branch and no pull request. Commit only the files
this session changed, by name:

```
git add <files>
git commit -m "<message>" -- <files>
git push
```

The message is one short line that names the issue, such as
`PER-81: record paint prices and the chosen materials`. Add any attribution lines your session
normally uses.

- Never commit anything under `files/`. `.gitignore` already ignores it; do not force-add it.
- If the push is rejected because the remote has newer commits, run `git pull --rebase` and push
  again. If it fails for any other reason, stop and tell the operator. Never force a push.

## The outcome comment

After the push succeeds, post a comment on the issue headed `## Outcome`: a short summary of what was
done and decided, then the binder files that changed, each as its path in the binder. A session that
ends waiting or blocked posts `## Waiting` or `## Blocked` instead, as its prompt describes, and
lists the changed files in the same way.

## Research

Something that needs proper investigation, beyond what a session can look up while it runs, becomes
an `afk` research issue. Only the item-planning session creates them. They follow antops's research
issue format, at
`~/dev/gitlab.com/autonomi-private/antops/.claude/skills/run-research-from-issue/issue-format.md`,
go in the `Research` project, carry the `repo › personal-findings` label and a `model` label, and
block the tasks that need them. antops runs them and publishes the findings to
`jacderida/personal-findings` as usual.

When a task that was blocked by a research issue runs, it reads the results comment on the research
issue and the findings files it names. It records what matters for the item in `notes.html` as
`[finding]` entries, each with a link to the full report.

## Quick questions

A question that belongs to no issue, such as "what did we decide about the skirting boards?" or
"what did the record fair quote for the box sets?", is asked in a session started in the binder:

```
claunch new query -d <slug>
```

The binder's `CLAUDE.md` governs that session. It searches the binder to answer, and if it learns
anything new it writes it into the right `notes.html`, with `no issue` in place of the issue, and
commits and pushes before it ends. It creates no issues; if the question turns up work to do, it
tells the operator so they can add it to Linear.

## Searching the binder

What has been learned is spread across the items' notes, their plans and `reference/`. Search them
with grep:

```
grep -ril '<word>' items/*/notes.html items/*/plan.html reference/
grep -h -B1 -A4 '\[price\]' items/*/notes.html
```

The `files/` folders hold the operator's own photos and documents, which grep cannot read. Look at
them directly when a question is about them.
