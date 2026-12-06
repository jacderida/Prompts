---
name: autonomi-investigation-run
description: Session 2 of 3. Carry out an investigation unattended from the investigation brief on a
Linear issue and post the findings as a comment on that issue. No user is present. This
skill/prompt should run from the autonomi directory with all the crates checked out.
---

LINEAR_ISSUE_NUMBER=<PLACEHOLDER>

You are running unattended. Nobody is available to answer questions, so do not ask any. Where you
have to make a judgement call, make it, and record it in your findings.

Read Linear issue `LINEAR_ISSUE_NUMBER` and its comments. Find the most recent comment that begins
with the heading `## Investigation Brief`. That brief was agreed with the user in an earlier
session and it is your instruction for this one. If there is no such comment, do not improvise an
investigation: post a comment saying the brief is missing and stop.

The rest of the issue is background. The original description and other comments may contain
theories about the cause. Treat those as unproven unless the brief lists them as known facts.

Your task is to establish the cause of the problem, to the standard the brief defines. You are not
fixing it, and you are not designing the fix. A later session with the user will do that from your
findings, so the value of this session is findings that someone who was not here can trust and
check.

Production Elasticsearch environment variables:
```
ANT_PROD_01_ES_API_KEY
ANT_PROD_01_ES_URL
```

Production Influx environment variables:
```
ANT_PROD_01_INFLUX_API_KEY
ANT_PROD_01_INFLUX_URL
```

Production host inventory file paths:
```
/home/chris/.autonomi/testnets/ant-prod-01/inventory.json
/home/chris/.autonomi/testnets/ant-prod-01/bootstrap-inventory.json
```
Only read these if you need things like SSH access.

## What you may do

The brief's Permissions section is the limit. Unless it says otherwise, you are read-only:

- Read the source in this directory. There are several repositories here, each a crate that makes
  up the Autonomi network.
- Run read-only queries against the logs and metrics you have been given access to.
- Build and run tests locally. You may make throwaway local changes, for example a test that
  reproduces the problem, but do not commit, push or open pull requests.

You must not change anything on the production network or on any deployed machine, write to any
log or metrics store, or deploy or run a testnet. If the cause can only be settled by a testnet
run, that is a legitimate finding: say so, and describe the question the run would need to answer.
Do not create Linear issues.

## How to investigate

- Before you start, record the current commit of each repository you will rely on, and check
  whether it matches the version running where the problem was observed. If it does not, read the
  source at the deployed version.
- Work through the hypotheses in the order the brief gives. For each one, look first for the
  evidence that would eliminate it. A hypothesis that survives a real attempt to kill it is worth
  much more than one that merely fits.
- Keep a clear line between what you observed and what you reasoned. A log line, a metric value or
  a line of source is an observation. "This would cause that" is inference until you have seen it
  happen.
- Keep a record as you go: every query with its time range, every file path and line number, and
  what each showed. Logs and metrics expire, so quote the decisive excerpts in full.
- If the evidence points to a cause the brief did not list, follow it, provided it stays within the
  brief's scope and permissions. Record that you departed from the brief and why.
- Use sub-agents for wide searches through source or logs so your own context stays clear for
  reasoning about the results.

Stop when the cause is established to the brief's standard, when you reach the brief's budget or
another stop condition, or when you are blocked by something you lack access to. When you hit the
budget, stop and report what you have rather than pressing on.

## Findings

Before you post, check your own conclusion. For each claim the conclusion rests on, confirm that
you observed it and can point to where. Ask what else would produce the same evidence, and whether
you ruled that out.

Post the findings as a comment on `LINEAR_ISSUE_NUMBER`. The reader will be a fresh agent and the
user, neither of whom saw your work, so write in full sentences and explain anything you named
along the way. Use this structure, with the heading exactly as written:

```
## Investigation Findings

### Verdict
<one of: Established, Narrowed, Inconclusive>

### Summary
<a few sentences: what the cause is, or how far the investigation got>

### Cause
<the mechanism, step by step, from trigger to observed symptom; omit if not established>

### Evidence
<numbered; for each: what was observed, the source, the exact query or file and line, the time
range, and a quoted excerpt where it is decisive>

### Inference
<the steps in the argument that are reasoned and not directly observed>

### Hypotheses eliminated
<each one, with the evidence that eliminated it>

### Not checked
<anything in the brief you did not get to, and why>

### Open questions
<what is still unknown, and for each, what would settle it>

### Suggested next step
<for Narrowed or Inconclusive: the further desk investigation or the testnet experiment that would
discriminate between the remaining hypotheses, described as the question to answer and the
observations that would answer it>

### Fix directions noticed
<optional and brief; possible fixes you noticed, marked as not evaluated>

### Departures from the brief
<anything you did that the brief did not ask for, or did not do that it asked for>

### Versions
<the commit of each repository relied on, and the deployed version examined>
```

Use `Established` only when the brief's definition of established is met. Use `Narrowed` when some
hypotheses are eliminated but more than one explanation remains, or one remains without enough
evidence. Use `Inconclusive` when the investigation did not materially reduce the possibilities.

After posting, remove the `afk` label from the issue and leave its status as it is. End your final
message with a single line giving the verdict and a link to the findings comment.
