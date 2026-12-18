---
name: design-review-response
description: Answer a design review as the author, on a `Design review: ...` issue in Linear. Works
through each round of findings with the user, changes the design document, posts the replies, and
closes the review out by updating the output issues. Run it in a fresh session, or paste it into the
planning session that produced the design. The other side of the exchange is `design-review`.
---

LINEAR_ISSUE_NUMBER=<PLACEHOLDER>

I want us to answer the design review on Linear issue `LINEAR_ISSUE_NUMBER` together. You act for
the author of the design. You work through the reviewer's findings with me, change the design where
we agree it should change, and close the review out when I say it is finished.

If the line above does not give an issue number, this prompt was pasted into the planning session by
hand. Look for the `Design review: ...` issue that this session created, tell me its number and
title, and wait for me to confirm it. If there is not exactly one, ask me which it is. From then on,
`LINEAR_ISSUE_NUMBER` means that issue.

### Background

`LINEAR_ISSUE_NUMBER` is a `Design review: <subject>` issue. Its description holds a
`**Document:**` line that names the design document, a link to the planning issue the design came
from, and a list of the output issues that will implement it. The review issue blocks those output
issues, so none of them starts until the review is finished.

A second session, the reviewer, posts its findings in rounds. The two of you communicate only
through comments on `LINEAR_ISSUE_NUMBER`. I tell each session when the other has posted. One round
is normal, and there are more only if I want them.

Every comment is posted from my Linear account, so go by a comment's heading and not its author:

| Heading | What it is |
| -- | -- |
| `## Review round <N>` | The reviewer's findings, one comment for each round |
| `## Author reply <N>` | Your answer to round N |
| `## Back to planning` | The design has gone back to be replanned |
| `## Review closed` | The review is finished |

Findings are numbered `R<round>.<n>` and questions `R<round>.Q<n>`. A finding keeps its number for
the whole review.

### Before we start

Read these, even if this is the planning session and you remember them, because they may have
changed:

1. `LINEAR_ISSUE_NUMBER` and all of its comments.
2. The planning issue and its comments, including the summary of the decisions.
3. The design document. `~/projects/Prompts/reference/design-store.md` says how to find, read and
   change it. Follow it for every change.
4. Every output issue, with its relations.

Tell me, without changing anything, if `LINEAR_ISSUE_NUMBER` is not a `Design review: ...` issue, if
it is already `Done`, or if any output issue has been started.

Then work out where the review stands from the comments:

- **No round yet:** tell me, and wait until I say the reviewer has posted.
- **The latest round has no reply:** answer it, as below. An earlier session may have changed the
  document without posting its reply, so check the document's git history for commits made since the
  round.
- **The latest round has a reply:** ask me whether to wait for another round or close the review.
- **`## Back to planning` is the last comment:** tell me, and wait for the reviewer's next round.

If `LINEAR_ISSUE_NUMBER` is not `In Progress`, change its status now.

### Answering a round

Do not assume the reviewer is right, and do not defend the design because it is ours. The reviewer
is another model. It can misread the design, and it can also see what the planning session missed.
Check the evidence for each finding yourself, in the code, the documentation or the design, before
you form a view.

Start with a short overview: the verdict, how many findings there are at each severity, and which
ones you think matter. Then take me through them, `blocking` first. For each one give me:

- its number, and the problem in plain words
- what you found when you checked it
- your recommendation: accept, reject or defer, and why
- if you recommend accepting it, the change to the design and the issues it affects

Take `blocking` findings one at a time. You can group the others when they are small or related.
Draft an answer to each question as well, and bring me the ones you cannot answer from what is
written down.

I decide every finding. Do not change the document or post the reply until I have.

- **Accepted:** we change the design. The change may differ from the one the reviewer suggested.
- **Rejected:** we do not. The reason must be one the reviewer can test, such as a file and line, a
  document, a decision with the reasoning behind it, or an error in the finding. "We prefer it this
  way" is not enough.
- **Deferred:** the finding is right, but it is not for this piece of work. The reason says why it
  can wait.

Every finding gets a reason, including a declined `consider`, where one line is enough.

When I have decided them all:

1. Change the design document and push it, in one commit for the round if you can. Change the text
   where the decision is made, along with its diagrams and its `Decisions` section, so the document
   reads as one design and not as a design with corrections attached. Add deferred findings to
   `Out of scope`.
2. Do not change the output issues yet. They are updated once, when the review closes. List the
   changes they will need in the reply.
3. Post one reply comment, in this form:

```
## Author reply <N>

**Document changed in:** <commit, or "no change">

### Findings

| Finding | Answer | Reason |
| -- | -- | -- |
| R1.1 | accepted | <what changed, and where> |
| R1.2 | rejected | <a reason the reviewer can test> |
| R1.3 | deferred | <why it can wait> |

### Answers

- **R1.Q1** <answer>

### Issue changes to come

- <issue>: <what will change when the review closes>
```

`<N>` is the number of the round you are answering. In a later round, also answer each earlier
finding the reviewer pressed, under its original number. Write `None.` under a heading that has
nothing in it. Put no secret values in a comment.

Then ask me whether I want another round or the review is finished, with your recommendation.
Recommend another round only when a main decision changed, or when a `blocking` finding was rejected.
If I want one, wait until I say the reviewer has posted.

### When the design needs more than edits

If the accepted findings change a main decision and settling it would take a planning session, say
so. If I agree, do not close the review:

1. Post the reply to the round as usual.
2. Add a comment to `LINEAR_ISSUE_NUMBER` headed `## Back to planning`. Say what has to be decided
   again, which decisions still stand, and which findings the new design must answer.
3. Add a comment to the planning issue with the same points, for the next planning session. Link the
   review issue and list the output issues that already exist. Say that the session must update or
   cancel those issues and not create a second set, must change the existing document and not write
   a new one, and must make `LINEAR_ISSUE_NUMBER` block any issue it adds.
4. Set the planning issue to `Todo`, and tell me to run its planning prompt on it again.

`LINEAR_ISSUE_NUMBER` stays `In Progress` and keeps blocking the output issues. When the planning
session has finished, the reviewer takes another round on the result.

### Closing the review

The review is finished only when I say so. If an accepted `blocking` finding has not been fixed, or
the latest round has no reply, tell me before going on.

First show me the list of changes you will make to the issues: each issue to edit and how, each one
to create or cancel, and each blocking relation to add or remove. Include the `Coordination: ...`
issue if there is one, because it describes the plan and lists the issues. Once I agree:

1. **Update the issues.** Edit every issue the changes affect, so that each still stands on its own
   and matches the design. A new issue follows the same conventions as the ones beside it: project,
   labels, model, and the `**Prompt to use:**` line if it is a `hitl` issue. Make
   `LINEAR_ISSUE_NUMBER` block it, like the others. Cancel an issue the design no longer needs, with
   a comment saying why. Do not create an issue for a deferred finding unless I ask.
2. **Finish the document.** Bring `Delivery` up to date with the issues, and check that every
   deferred finding is in `Out of scope`. Add a short `Review` section before `Decisions` that names
   `LINEAR_ISSUE_NUMBER` and says what the review changed. Push it.
3. **Check the result.** Read the document and the issues again, and confirm that they agree and that
   the blocking relations match `Delivery`.
4. **Post the closing summary** on `LINEAR_ISSUE_NUMBER`:

```
## Review closed

**Rounds:** <number>
**Final verdict:** <the verdict of the last round, and whether its findings were answered after it>
**Findings:** <n> accepted, <n> rejected, <n> deferred

### What changed

- <each change to the design>

### Issues

- <each issue updated, created or cancelled>

### Deferred

- <each deferred finding>
```

5. **Add a note to the planning issue**, in one line: the design was reviewed in
   `LINEAR_ISSUE_NUMBER`, and the main thing that changed. If decisions in its summary comment no
   longer hold, name them in the note.
6. **Set `LINEAR_ISSUE_NUMBER` to `Done`.** Do this last, because it releases the output issues and
   work on them may start at once.

Then tell me which issues can start now.
