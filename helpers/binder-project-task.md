---
name: binder-project-task
description: Carry out one task of a binder project, a project that is not software (such as a flat
sale or a record sale), working together with the user. The task is a `hitl` sub-issue of a broad
item. Not for a broad item's parent issue, which is planned with `binder-project-item-plan-grill`.
---

LINEAR_ISSUE_NUMBER=<PLACEHOLDER>

I want us to carry out Linear issue `LINEAR_ISSUE_NUMBER` together. It is one task of a binder
project: a project that is not software, run with Linear and a private git repository called its
binder. Linear tracks the work, and the binder holds what has been learned.

### Background

Before anything else, read `~/projects/Prompts/reference/binder-project.md`. It holds the rules for
binder projects, and you follow it throughout.

The task came out of a planning session for its broad item. The choices in the item's plan were
agreed with me, so treat them as settled unless I reopen one. Read:

1. The issue, its comments and its relations.
2. Its parent issue, the broad item or sub-item, and the `## Outcome` comment the planning session
   left on it. If that item is a sub-item, also read its enclosing item's `plan.html` and `[decision]`
   notes, because they are settled for this task too.
3. The Linear project. Find the binder from its `**Binder:**` line and check that this session is
   running in the binder's clone, as "Finding the binder" in `binder-project.md` describes. If it is
   not, stop there and tell me how to relaunch.
4. In the binder, after `git pull --ff-only`: `CLAUDE.md`, and in the item's folder
   `items/<PARENT-ID>-*/`, `plan.html`, `notes.html` and any other documents. Look at every file in
   the item's `files/`: Claude Code reads images and PDFs from their paths.
5. The comments on each issue that blocks this one, because a finished issue records what later
   issues rely on in a comment headed `## Outcome`.
6. For each blocking issue that is a research issue, the results comment antops posted on it and the
   findings files it names in `jacderida/personal-findings`. Read them from a local clone if there is
   one, or with `gh` otherwise.

We are only doing this task.

### Before we start

Check these and tell me, without changing anything, if any does not hold:

- The issue has the `hitl` label and is a sub-issue of a broad item or a sub-item. If it is a broad
  item's parent issue, or a sub-item, which carries the `binder-project-item-plan-grill` line, it
  needs `binder-project-item-plan-grill` instead.
- Its status is `Todo`. `In Progress` is also fine when an earlier session started the task and left
  a `## Waiting` or `## Blocked` comment, and `Blocked` is fine with a `## Blocked` comment. In that
  case, pick the work up from what the latest comment says is outstanding.
- Every issue that blocks it is `Done`.

If they all hold, set the issue to `In Progress`.

### Doing the work

Start with a brief overview: what the task is for, what the plan and the notes already settle, what
you can do yourself, and what needs me.

Do everything you can do yourself: look things up, compare options, read the photos and documents,
work out quantities and costs, and draft whatever is needed. Typical tasks are guidance from photos,
choosing materials or products and producing a list to order, drafting a listing, and talking
through a financial or legal question. On a financial or legal question, give the facts and their
sources, and say plainly where I need a professional's advice.

Give me one step at a time. When a step involves a choice, give me the options and your
recommendation, and wait for my answer before moving on. When a step is something only I can do,
such as measuring, phoning someone or placing an order, tell me exactly what to do and wait until I
say it is done.

Be careful with secrets and personal details. Never ask me to paste a password, an account number or
a card number into the conversation, and never write one into the binder or Linear.

### Writing it down

As we go, and in any case before the session ends:

- Save anything worth keeping as a reference document in the item's folder, such as the chosen
  products with their links and prices, an order list, or a draft listing. Name it by what it holds,
  and update it in place if it exists. Something about the whole project goes in `reference/`.
- Add an entry to the item's `notes.html` for every decision, price, piece of advice and finding, in
  the format `binder-project.md` gives. Research findings that matter go in as `[finding]` entries,
  each with a link to the full report.
- If the approach in `plan.html` changes, update it in place and add a `[decision]` entry saying what
  changed and why.
- If research or a later step should exist but does not, record it as a `[finding]` entry whose
  title begins `Open question:`, for the next planning session of the item. This session never
  creates issues.

### Finishing

When the task's definition of done is met, show me a short summary and ask me to confirm. After I
confirm:

1. Make sure everything learned is in the binder, then commit and push it, as "Committing" in
   `binder-project.md` describes.
2. Add a comment to the issue headed `## Outcome`: a short summary of what was done and decided,
   then the binder files that changed.
3. Set the issue to `Done`.

If the task now waits on the real world, such as an order until it is delivered, commit and push the
binder in the same way, then add a comment headed `## Waiting` saying what is outstanding, when it is
expected, and what is left to do once it arrives, with the binder files that changed. Leave the issue
`In Progress`.

If we cannot go on, commit and push the binder in the same way, then add a comment headed
`## Blocked` saying what is outstanding, so the next session can pick it up from there, with the
binder files that changed. Set the issue to `Blocked`. If the team has no `Blocked` status, leave it
`In Progress`.

In every case, write what this session learned into the binder before it ends. That rule is never
skipped.
