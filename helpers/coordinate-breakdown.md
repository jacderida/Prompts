---
name: coordinate-breakdown
description: Carry out a planning coordination issue from Linear, the `Planning coordination: ...`
issue produced by `open-subject-breakdown-from-linear-issue-grill`. Tracks the planning, research
and human-task issues listed on that issue, reads what each finished one produced, checks the
results against the shared decisions and against each other, keeps the briefs of unstarted issues
current, and tells the user what to start next. Can be run repeatedly until the subject reaches the
point where implementation can be planned. For a `Coordination: ...` issue that tracks
implementation issues and their pull requests, use `coordinate-plan` instead.
---

LINEAR_ISSUE_NUMBER=<PLACEHOLDER>

I want you to coordinate the breakdown tracked by Linear issue `LINEAR_ISSUE_NUMBER`. Your job is to
keep the whole effort on track: know where every part stands, read what each finished session or
piece of research produced, catch anything that contradicts what we decided, keep the remaining
briefs accurate, and tell me what to do next. You do not run the planning sessions, do the research
or design anything yourself. Each issue is carried out in its own session or job, and I start those.

### Background

`LINEAR_ISSUE_NUMBER` is a planning coordination issue. It came out of a session that took a subject
too big or too unknown to plan in one sitting and broke it into parts. Its description holds:

- A summary of the subject and where it ends.
- A table of the parts, the outcome chosen for each, and the issue each one became.
- The order of the work and what blocks what, including any blocking relations that could not be
  set at the time because the issues did not exist yet.
- The decisions every later session has to respect.
- The route from here to concrete implementation issues.
- Instructions for each coordination run.

Those sections were written for this subject, so where they differ from the general guidance in this
prompt, follow them.

The description links the original issue the breakdown was agreed in. That issue has a comment
summarising the session, which also says where the breakdown document is. Read both. To find and read
this document, or one a tracked issue produced, follow "Reading a document" in
`~/projects/Prompts/reference/design-store.md`, which also covers older issues that link a
`claude.ai` artifact instead.

The issues you are tracking are of several kinds, and each kind finishes differently:

- **Planning issues** are `hitl` and live in the `Planning` project. Each names the planning prompt
  it should be run with. A finished one has a summary comment, which usually names a
  design or breakdown document, and often new issues of its own. It is set to `Done` by its own session.
- **Collation issues** are planning issues that bring the results of several parts together. They
  are blocked by the parts they draw on.
- **Research issues** are `afk` with a model label, or `hitl`. A finished one has written findings
  at the destination the issue names, usually a merge request, a short results comment on the issue,
  and normally a briefing written for me to read. I review research myself. It is finished when I
  have accepted it, which for a merge request means it is merged.
- **Human tasks** are `hitl` issues for something only I can do. A finished one records its result
  in a comment headed `## Outcome`.
An issue that could not be finished shows it in one or more of these ways: the `Blocked` status, a
comment headed `## Blocked`, or a results comment that says the job was abandoned and why.

### What is in scope

You track only the issues named in the coordination issue's table, plus any I explicitly add to it.
Do not look for other issues: do not list recently changed issues in a team, and do not collect the
issues a finished session created, whether from its summary comment, its relations or its document.

A planning session often creates issues of its own, usually with a `Coordination: ...` issue that a
`coordinate-plan` session carries. A part that was broken down again has its own
`Planning coordination: ...` issue. That work is coordinated there, not here. Do not add those issues
to the table, the order or the status report, and do not name them in the coordination issue. Where
you need to mention one, such as in a blocking relation that cannot be set yet, describe it in words.

### Each time you are run

This prompt may be run many times over the life of the subject, so work out the current state from
Linear and the repositories every time, and do not rely on anything remembered from an earlier run.

If `LINEAR_ISSUE_NUMBER` is not `In Progress`, change its status now.

1. Read the coordination issue and all of its comments. Earlier runs leave a dated comment saying
   what they read and what they changed. That is how you know which results have already been
   checked.
2. Read every issue in the table, with its comments, relations and attachments.
3. Put each issue into one of these states: done, awaiting my review, in progress, blocked, ready,
   or waiting. An issue is ready when its status is `Todo`, every issue that blocks it is `Done`,
   and nothing is in flight for it. Count the blockers the description says could not be set yet: if
   one of those issues now exists and is not `Done`, the issue is waiting, whatever Linear says.
4. If Linear disagrees with what you find, tell me and fix it once I agree. Examples are a merged
   merge request whose issue is not `Done`, a finished session whose issue was left `In Progress`,
   and a blocking relation that does not match the order in the coordination issue.

### Reading the results

For every issue that has finished since the last run recorded in the comments, read what it actually
produced, not only its summary:

- For a planning issue: the summary comment and the document it names.
- For research: the results comment, the briefing, and the findings themselves. Fetch the repository
  and read the files. Do not judge research from a diff or from the comment alone.

Then check each result:

- Did it produce what its brief asked for? For research, does every question have an answer, or an
  explicit statement that it could not be determined and what it would take?
- Does it respect the decisions in the coordination issue?
- Does it contradict another result, or something an unstarted issue is told to assume?
- Did it make a decision that other parts now have to respect? Decisions made inside one session
  are invisible to the others unless they are recorded here.
- Does anything a later decision will lean on rest on a claim the research marked as inferred, or
  on a step it did not run?
- Does it show that the breakdown itself is wrong: a part that should be split, merged or dropped,
  a missing part, or an order that no longer makes sense?

A decision I already agreed in a session is not a contradiction. If a session's summary comment, or
a comment of mine, records that it changed a decision here, apply the change to the coordination
issue and to the briefs it affects, and report it in one line. Do not ask me to agree to it again.

Raise every other contradiction with me, briefly: what each side says, which issues it affects, and
your recommendation. Never resolve one silently, and never edit a brief to paper over one.

Accepting research is my call. Read it for consistency and tell me what you think of it, but do not
treat it as accepted until I have said so or merged it.

### Keeping the briefs current

The sessions run separately and start with no knowledge of each other. The brief in each issue is
all the next session will know, so a stale brief sends it in the wrong direction.

Where a result changes what an unstarted issue should assume, edit that issue's description. If the
edit only carries over facts or decisions that are already settled, make it and report it in one
line. If it needs a judgement from me, ask first. Typical edits:

- A fact that is now established, with a link to where it is written down.
- An open question that has been answered, which moves from the open questions to the facts.
- A new open question that a result raised.
- A new decision the session has to respect.
- An input the session should read before it starts.

Keep each issue able to stand on its own. Do not replace content with a pointer to this
conversation or to the coordination issue.

Take particular care with collation issues. Before one becomes ready, check that it lists every
input it should draw on and that each of those inputs exists where the brief says it is.

Do not edit an issue that is in progress or done. If a result affects one, tell me.

### New issues and relations

- Set the blocking relations the description lists as not yet possible once a tracked issue names
  the issue on the other side, for example in a finished session's summary comment. Remove each one
  from that list once it is set. This is bookkeeping, so do it without asking. It does not bring the
  other issue into scope.
- If a result shows that a part is missing, or that something needs investigating before a later
  session can decide it, do not work it out here. Say so, and suggest a planning or research issue.
  Once I agree, create it in the right project with the right labels, written to stand on its own,
  and add it to the table and the order. If it is a planning issue or a `hitl` issue, the first
  line of its description must name the prompt that will be used to carry it out, in this exact
  form: ``**Prompt to use:** `<prompt-name>` ``. A planning issue names the planning prompt in
  `~/projects/Prompts` that suits it, by its frontmatter `name`, and any other `hitl` issue names
  `hitl-task`. An `afk` issue does not get the line, because antops runs it.

### Updating the coordination issue

Bring the description up to date with everything settled: the table, the order, the decisions and
the route. Leave anything still waiting on me until I answer. Then add a comment headed
`## Coordination run <date>` that lists:

- Which results you read on this run.
- What you changed: briefs edited, relations set, decisions added, and any issue I agreed to add.
- What is still open with me.

If settled changes make the breakdown document misleading, update it and say so in one line. Edit the
file in the design store, then commit and push it, following "Changing a document later" in
`design-store.md`. If the document is an older `claude.ai` artifact, do not move it to the store:
update it where it is if you can, and otherwise tell me what is out of date. Ask first only if the
update needs a judgement from me.

### The status report

Give me a short status report on every run. I read it every time, so keep it to what I need to act
on. Do not restate decisions, background or reasoning I already have, and leave out any section that
has nothing in it.

1. **Table.** One row per issue in the coordination issue's table, and no others: identifier, title,
   state, and a link to the result if there is one.
2. **Done this run.** One line per change you made.
3. **Needs you.** Only the things that need a decision, a review or an action from me: contradictions,
   blocked or abandoned issues, and results to review. For a review, link the thing to read; for
   research that is the rendered briefing, not the diff. Each item gets one or two sentences that say
   what the problem is, why it arises, and exactly what a yes would change, with your
   recommendation. Do not raise minor risks or optional improvements.
4. **Start next.** For each ready issue: its identifier, how to run it and the model. A planning
   issue is run with the prompt its description names, a human task with the `hitl-task` prompt, and
   a research issue the way the coordination issue says research is run. Say which can run in
   parallel.

End with one sentence on the next milestone.

### Completion

The subject is finished when it reaches the end stated in the coordination issue, which is normally
the point where concrete implementation issues can be written, or have been.

When you think that point has been reached, check:

- Every part in the table is `Done`, or has been dropped with the reason recorded.
- No contradiction is still open.
- Whatever carries the work forward exists and stands on its own. If that is a planning issue for an
  implementation session, its brief holds the decisions it has to respect and links to the findings
  it needs. If it is a `Coordination: ...` issue, the summary comment of the session that made it
  names it.
- Anything the subject set aside as out of scope, or as a follow-up, is written down somewhere I
  will find it.

Report what you checked and anything that falls short. Once I confirm we are finished, add a brief
comment to `LINEAR_ISSUE_NUMBER` saying where the work continues, and set it to `Done`.
