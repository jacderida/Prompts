# The design store

Read this before you write, read or change a planning document.

Every document a planning prompt produces is kept in a design store: designs, breakdowns,
maintenance plans and testnet plans. A design store is a private git repository, and each document
in it is one self-contained HTML file. Documents are not published to the web. A comment in Linear
says where the file is.

## Which store

There is one store for each Linear workspace. `LINEAR_WORKSPACE` in the environment names the
workspace, and the store is cloned at `~/designs/<workspace>`.

| `LINEAR_WORKSPACE` | Local clone | Repository URL |
| -- | -- | -- |
| `work` | `~/designs/work` | https://gitlab.com/autonomi-private/designs |
| `personal` | `~/designs/personal` | https://github.com/jacderida/personal-designs |

Stop and tell the operator if `LINEAR_WORKSPACE` is not set, if it is not in the table, or if the
clone does not exist. Do not guess the workspace, clone the store yourself, or save the document
somewhere else.

## Layout and file names

Each planning issue has one directory, named by its identifier. A document's file name is the
identifier, then a short description of the subject in lower case with hyphens:

```
<ISSUE>/<ISSUE>-<subject>.html
INFRA-1005/INFRA-1005-design-review-process.html
```

The name has to make sense to someone who receives the file as an attachment. Do not put a date, a
version or a word such as `final` in it.

A second document for the same issue goes in the same directory, with a subject of its own that says
how it differs:

```
INFRA-1005/INFRA-1005-design-review-rubric.html
```

Do not number documents. A new version of an existing document is not a second document: change the
existing file, as described below.

## Writing a document

The prompt you are running says which sections the document has and what goes in them. This section
says how the file is built.

1. Update the clone with `git pull --ff-only`.
2. Copy `design-document-template.html`, which is in the same directory as this file, to the
   document's path in the store.
3. Set `<title>`, and replace everything inside `<div class="page">` with the document's content.
   The template shows each part a document can use: diagrams, tables, callouts, code blocks, cards
   and lists. Leave out the parts you do not need.
4. Keep the template's styles, so that all documents look alike. Add a style only when no existing
   part will do, and use the template's colour variables so that it works in both themes.
5. Delete the template's guidance comments and its example content.

The file must stay self-contained:

- Styles are inline in the file, and diagrams are inline SVG. Embed any image as a data URI.
- No script is needed to read it.
- The template's web fonts are the only thing it loads from elsewhere.
- Text uses the full width of the page's column. Do not give it a narrower maximum width.
- It holds no secret values. Refer to a secret by its name.

Before you commit, check the file in a browser if you can, in the light and dark themes. Look for
text that overflows its box in a diagram.

## Committing

Commit straight to `main` and push. There is no branch and no pull request. Other sessions use the
same clone, so commit only your own document:

```
git add <ISSUE>/<file>
git commit -m "docs: add <ISSUE> <subject>" -- <ISSUE>/<file>
git push
```

The message names the issue, for example `docs: add INFRA-1005 design review process`. Add any
attribution lines your session normally uses.

If the push is rejected because the remote has newer commits, run `git pull --rebase` and push
again. If it fails for any other reason, stop and tell the operator. Never force a push.

## Recording it in Linear

Once the push has succeeded, put this line in the summary comment on the planning issue, on a line
of its own:

```
**Document:** `<path within the store>` in <repository URL>
```

For example:

```
**Document:** `INFRA-1005/INFRA-1005-design-review-process.html` in https://gitlab.com/autonomi-private/designs
```

Use the repository URL from the table above. Write one line for each document. When a prompt asks
for the document to be recorded somewhere else too, such as in a coordination issue, use the same
line there.

## Reading a document

1. Find the `**Document:**` line in the planning issue's comments, or in the issue you were given.
2. Match its repository URL to the table above to get the local clone. Use the URL, not
   `LINEAR_WORKSPACE`, because the line says which store the document is in.
3. Update the clone with `git pull --ff-only`. If your session must not write to disk, skip this.
4. Read the file at that path in the clone. Do not fetch it from the GitLab or GitHub website or
   API, because your token may not be allowed to read it.

If the repository URL is not in the table, or the clone or the file is not there, tell the operator.
If you skipped the pull or it failed, read the local copy and say that it may be out of date.

Older issues link a `claude.ai` artifact instead. Those stay where they are. If you cannot open one,
tell the operator and carry on from the summary comment, which records the decisions.

## Changing a document later

Pull, edit the file in place, then commit and push as above. Say what changed in the message:

```
docs: update INFRA-1005 design review process with the review findings
```

Git history is the record of what changed, so do not keep old copies or rename the file. The path
stays the same, so the line in Linear needs no change.
