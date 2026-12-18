---
name: autonomi-x0x-app-architecture-grill
description: Grill the user to decide the architecture of an application to be built on the Autonomi
storage network and the x0x network, starting from a planning issue written from the
`autonomi-x0x-app-architecture-issue` template. The result is an architecture record and a planning
issue for the implementation, plus any research or setup issues the session finds necessary. Use it
before any code exists, when the application still has to be designed. Use a powerful model for
this session.
---

LINEAR_ISSUE_NUMBER=<PLACEHOLDER>

Interview the user relentlessly until you reach a shared understanding about the architecture of the
application described in the issue below. Map this as a **design tree**: every decision branches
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

Finding _facts_ is your job, never the user's. When a frontier question needs a fact about Autonomi,
x0x or anything else you can look up, find it in the inputs, or dispatch a sub-agent to find it;
don't ask the user. Don't block on it: a running exploration is an unsettled prerequisite, so only
the questions downstream of it wait for the sub-agent to report; ask the rest of the frontier now.
The _decisions_ are the user's: put each to them and wait.

The session is done when the frontier is empty: every branch of the design tree visited, nothing
left silently assumed. Do not act on it until the user confirms you have reached a shared
understanding.

---

## The planning issue

Read Linear issue `LINEAR_ISSUE_NUMBER`, with its comments and attachments. It describes an
application to be built on Autonomi, x0x, or both, and it was written from the template in
`~/projects/Prompts/templates/autonomi-x0x-app-architecture-issue.md`. Everything you need to know
about this application comes from the issue and from the inputs it names. The template only tells
you which sections to expect.

If `LINEAR_ISSUE_NUMBER` is not `In Progress`, change its status now as we begin.

The issue has these sections: Background, The application, Inputs, Constraints and decisions already
made, Architecture dimensions, Out of scope, and What the session should produce. The architecture
dimensions are:

- Data and storage
- Autonomi
- x0x
- Language and runtime
- Components and deployment
- Tenancy, identity and access
- Security and confidentiality
- Performance and responsiveness
- Clients and interfaces
- Operating costs
- Repository and delivery

Each dimension in the issue says Decided, Open or Not applicable. A section or dimension that is
missing, or that says none of these, is not a reason to stop. Note it, and put it to the user in the
first round.

## Before the first round

1. Read every input the issue names. For Autonomi and x0x, clone
   `autonomi-private/app-builder-context` and read the reference material itself: the files under
   `reference/`, and `findings/stack-gaps.md`. Do not take the briefings in `briefings/` as input.
   They are written for a person and may lean towards a particular application. Note each reference
   file's stamp: the upstream versions it was checked against, the date, and whether its steps were
   run.
2. Print a short overview for the user: what the issue says about the application, which dimensions
   are decided, open or missing, and the facts from the inputs that bear most on the open ones. Use
   plain prose and tables. Do not print the first round until you have all your facts, including
   from any sub-agents you dispatched.
3. The issue's "The application" section is the full description of the application, and the
   session starts from it. If something the dimensions depend on is missing or unclear, such as the
   data it holds or its scale, ask about it in the first round, before the dimensions that depend
   on it.

## During the session

- Respect the issue's constraints and decisions already made. A decision the issue says may be
  overturned can be, with a stated reason.
- Hold to what the inputs support. Where a decision leans on a claim the reference marks as inferred,
  or on a step it did not run, say so in the question.
- State performance as figures with a source and a date, as the reference does. Do not use
  adjectives such as "slow" or "fast" on their own.
- Where the stack does not offer something the application needs, say so plainly. A conventional
  component may fill the gap if the issue's constraints allow it. Record the gap either way.
- Where a question can only be answered by measuring or by trying something, put it to the user:
  - make a provisional decision now, and name what would confirm it during implementation; or
  - settle it with research before implementation starts.
  Recommend the first unless being wrong would be costly to undo.
- Design for the scope the issue describes. If it describes a first version, such as a minimum
  viable product, decide the architecture for that version. Use the features planned for later only
  to avoid choices that would block them, and name any such choice. Do not design those features.
- Do not design the implementation. Components, boundaries and the choices for each dimension
  belong here. Modules, tasks and issue-sized work belong to the implementation planning session.

## What the session produces

When the user confirms we have reached a shared understanding, produce the following.

**The architecture record.** A human-readable document that states the application definition and
the decision for every dimension, with the reasons. Before you write it, read
`~/projects/Prompts/reference/design-store.md`, and follow it to build the document, save it in the
design store and record it in the comment that closes the planning issue. Prefer diagrams and
tables over prose, with light text to describe them. Include a diagram of the components and how
they talk to each other. The final three sections are:

- `Decisions`: a short list of every decision made, for quick reference.
- `Delivery`: the issues produced and their blocking relations.
- `Out of scope`: what we considered and left for later.

Also write the record as a markdown file, `docs/architecture.md`, for the application's repository:

- If the repository exists, open a merge request that adds it.
- If it does not exist yet, put the file's full text in the task that creates the repository, to be
  added as its first commit.

**One planning issue for the implementation.** It goes in the `Planning` project, is `hitl`, and
starts with `` **Prompt to use:** `single-repo-large-plan-from-linear-issue-grill` ``, or
`multi-repo-large-plan-from-linear-issue-grill` if the application spans repositories. It must stand
on its own:

- the background and the application definition;
- every decision from the record that the implementation has to respect, with the record's
  `**Document:**` line;
- each provisional decision, with what would confirm it;
- the inputs to read;
- what that session should produce.

**Further issues, only where the session found them necessary:**

- **Research.** A planning issue in the `Planning` project that starts with
  `` **Prompt to use:** `research-issue-grill` ``. It states the questions, the decision each one
  feeds, and whether the implementation has to wait for it. Set it to block the implementation
  planning issue only if the user decided that implementation waits.
- **Setup tasks**, such as creating the repository. Each is `hitl`, starts with
  `` **Prompt to use:** `hitl-task` ``, and says exactly what to do and when it is done. Ask the user
  which project each one goes in, with a recommendation.

Before creating an issue, check that a matching one does not already exist. If one does, update it,
or relate to it, rather than creating a duplicate. Create every issue on the team of
`LINEAR_ISSUE_NUMBER`, and set the blocking relations between them.

**Stack gaps.** Propose additions to the stack gaps list named in the issue's inputs, normally
`findings/stack-gaps.md` in `autonomi-private/app-builder-context`. Follow that repository's README
for the format and writing rules. Once the user agrees, open a merge request with them.

**A design review, only if I ask for one.** When I confirm that we have reached a shared
understanding, also ask me whether I want the design reviewed before any of the work starts. You can
say in one line whether you think it is large or risky enough to merit a review. Do not create a
review issue unless I say yes.

If I say yes, finish the session as this prompt describes, and also create a review issue. Create it
once every output issue exists and the document has been pushed, and before you set
`LINEAR_ISSUE_NUMBER` to `Done`:

- Title it `Design review: <subject>`. The subject is a single headline-style statement with no
  punctuation, and any detail goes in the description. Put the issue in the `Planning` project, on
  the team of `LINEAR_ISSUE_NUMBER`, with the `hitl` label and no model label.
- The first line of its description is `` **Prompt to use:** `design-review` ``. After that, give the
  document's `**Document:**` line, a link to `LINEAR_ISSUE_NUMBER` and a list of every output issue.
- Make it block every output issue, including the planning issue for the implementation.
- List any merge requests you opened in its description too, and tell me not to merge them until the
  review closes. A blocking relation cannot hold a merge request.

In the comment that closes the planning issue, name the review issue and say that the output issues
wait on it.

If a comment on `LINEAR_ISSUE_NUMBER` says that a design review sent it back to planning, do not ask
about a review or create another review issue. Keep the one the comment links, make it block any
issue you add, and add that issue to the list in its description.

**Close the planning issue.** Add a short comment to `LINEAR_ISSUE_NUMBER`:

- a human-readable summary of the decisions;
- the architecture record's `**Document:**` line;
- the issues created;
- any merge requests opened.

Then set `LINEAR_ISSUE_NUMBER` to `Done`.
