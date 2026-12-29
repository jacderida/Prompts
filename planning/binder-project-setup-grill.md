---
name: binder-project-setup-grill
description: Grill the user to set up a new binder project, a project that is not software (such as
selling a flat or selling a record collection) run with Claude Code and Linear. Started from a
`hitl` planning issue that describes the project. Creates the Linear project, one parent issue per
broad item, and the project's private binder repository. Use a powerful model for this session.
---

LINEAR_ISSUE_NUMBER=<PLACEHOLDER>

Interview the user relentlessly until you reach a shared understanding about the project in
question, which is in the section below. Map this as a **decision tree**: every decision branches
into the decisions that hang off it.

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

Facts about the world and this machine are your job, never the user's: whether a repository or a
folder already exists, what the Linear team holds. Look them up, with a sub-agent if it helps. Facts
about the user's own life and project are theirs alone: what they own, who is involved, what dates
are fixed. Ask those plainly with no recommendation, and say that you are asking for a fact. The
_decisions_ are the user's: put each to them and wait.

The session is done when the frontier is empty: every branch of the tree visited, nothing left
silently assumed. Do not act on it until the user confirms you have reached a shared understanding.

Before printing the question list, print a brief overview of the planning issue and any relevant
facts you found. Try to use fairly simple prose without excessive use of parentheses. Hold printing
the question list until you have gathered all your facts, including waiting for any delegated agents
to finish.

---

I want you to read Linear issue `LINEAR_ISSUE_NUMBER`, with its comments and relations. It describes
a project that is not software, which I want to run as a **binder project**. Read the comments on
each issue that blocks this one as well, because a finished issue records what later issues rely on
in a comment headed `## Outcome`.

Before anything else, read `~/projects/Prompts/reference/binder-project.md`. It holds the rules for
binder projects: how Linear and the binder split the work, the binder's layout, the HTML documents,
the notes format, committing and the outcome comment. Follow it throughout. Also read the two
skeleton files beside it, `binder-project-claude-md.md` and `binder-project-gitignore`, because this
session fills them in.

If `LINEAR_ISSUE_NUMBER` is not `In Progress` you should change its status now as we begin.

### What this session settles

This session sets the project up. It does not plan the work: each broad item is planned later, in
its own session, with `binder-project-item-plan-grill`. Keep the interview to what setup needs:

- **What the project is and its purpose:** what done looks like for the whole project, in my words.
  This becomes the opening of the binder's `CLAUDE.md` and the Linear project's description.
- **The Linear project's name**, and **the slug**: lower case with hyphens, such as `flat-sale` or
  `record-sale`. The slug names the repository `jacderida/<slug>` and the clone `~/projects/<slug>`.
- **A target date**, if the project has one.
- **Standing facts** for `CLAUDE.md`: what every later session should know without asking again,
  such as what I already own or have to hand, who else is involved and in what role, fixed dates,
  limits I have set, and preferences. Ask what applies to this project; do not assume any of these.
  No secret values go in the binder.
- **A first rough list of broad items.** Each is a sentence or two in my words, such as "Paint
  hallway" or "Catalogue the collection". They are planned in detail later, not now. Do not break
  them into tasks. The list does not have to be complete, because broad items can be added later.

Before the first round, check, without changing anything:

- Whether `~/projects/<slug>` exists, and whether `jacderida/<slug>` exists on GitHub
  (`gh repo view jacderida/<slug>`), for the slug you will recommend.
- Whether a Linear project with the name you will recommend already exists on the issue's team.

If the slug or name I settle on is already taken by any of these, stop and ask me what to do. Never
reuse, overwrite or delete an existing folder, repository or project.

### Creating the project

When I confirm that we have reached a shared understanding, do these in order. Check again that the
folder, the repository and the Linear project do not exist before you create each one.

1. **The Linear project**, on the team of `LINEAR_ISSUE_NUMBER`, with the name we agreed and its
   target date if there is one. Its description opens with a short summary of the project in my
   words, then this line on a line of its own:

   ```
   **Binder:** jacderida/<slug> at ~/projects/<slug>
   ```

2. **One parent issue per broad item**, in that project, on the same team. The title is the broad
   item's short name. The first line of the description must be, in this exact form:

   ```
   **Prompt to use:** `binder-project-item-plan-grill`
   ```

   After it, give a short description of the item in my words. Do not add tasks, sub-issues, a
   model label or a `hitl` or `afk` label. Leave each parent issue in `Todo`.

3. **The binder repository.** Run `gh repo create jacderida/<slug> --private`, then clone it to
   `~/projects/<slug>`. In the clone:
   - Copy `~/projects/Prompts/reference/binder-project-claude-md.md` to `CLAUDE.md` and fill in every
     `{{...}}` marker with what we agreed, including the Linear project's URL. Delete its opening
     comment and any optional part that does not apply. Check that `grep -n '{{' CLAUDE.md` prints
     nothing.
   - Copy `~/projects/Prompts/reference/binder-project-gitignore` to `.gitignore`.
   - Create `items/<PARENT-ID>-<slug>/` for each broad item, using the identifier of the parent issue
     you created and a slug of its title, with an empty `.gitkeep` in each.
   - Do not create `reference/`, `notes.html` or `plan.html`. Later sessions create them when they
     have something to put in them.
   - Commit everything with the message `<LINEAR_ISSUE_NUMBER>: set up the binder`, plus any
     attribution lines your session normally uses, and push to `main`. Follow "Committing" in
     `binder-project.md`.

If any step fails, stop and tell me what has been created so far and what has not. Do not undo the
steps that succeeded.

### Finishing

Once the push has succeeded, add a comment to `LINEAR_ISSUE_NUMBER` headed `## Outcome`, with a
human-readable summary of the project and the decisions we made, and:

- the Linear project, with its link;
- each parent issue, with its identifier and title;
- the binder: `jacderida/<slug>`, cloned at `~/projects/<slug>`;
- how to plan the first broad item: `claunch new <PARENT-ID> -d <slug>`.

Finally, set `LINEAR_ISSUE_NUMBER` to `Done`.
