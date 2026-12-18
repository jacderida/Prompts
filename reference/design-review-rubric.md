# Design review rubric

Read this in full at the start of every review. It says what to judge in a design before any of
it is implemented. It does not cover code review.

Each criterion is a question about the design, followed by the kinds of design it applies to and its
source:

- **C**: a change to existing code
- **N**: a first design for a project with no code yet
- **O**: an operations solution built from existing tooling
- **T**: a test specification

`[S1]` and so on name entries in the source list at the end. `[J]` marks a rule that is this rubric's
own judgement and has no published source.

## 1. How to review

1. **Read the original issue first.** Before opening the design, note what a solution must do and
   what could go wrong. Then read the design against your notes. [S21, J]
2. **Treat the design's confidence as no evidence.** "Verified", "simple" and "standard" are claims.
   Judge the design the same way whoever wrote it. [S21, S22]
3. **Choose the kind and the depth** (section 2). Skip criteria that do not carry the kind's letter.
4. **Trace two or three scenarios through the design**, step by step: one normal use, one failure, one
   change or growth. Pick those that matter most and look hardest to achieve. [S1]
5. **Check the claims the design rests on** against code, tool documentation or published sources.
   Record what you looked at. [S7, S23]
6. **Try to refute each finding before you report it.** Look for the sentence, code or document that
   answers it. Drop the finding if you find one. [S23, J]
7. **Answer a criterion silently when the design satisfies it.** Report only problems. No findings is
   a valid result. [J]

## 2. How deep to go

Count the risk flags:

- a step that is hard or impossible to reverse
- a write to a production system, or to data that cannot be recreated
- a new or changed security boundary, credential or public interface
- spending that has no fixed limit
- a change that must land in more than one repository or system together

| Depth | When | Criteria to apply | Most `should fix` and `consider` findings |
| -- | -- | -- | -- |
| Light | no flags, and 3 output issues or fewer | those marked ★ | 3 |
| Standard | anything else | all for the kind | 7 |
| Deep | 2 or more flags, or 1 that is irreversible in production | all for the kind, and every claim in B1 checked | 12 |

Spend more inspection on decisions that are hard to reverse, and little on those that are easy to
reverse. [S2] The flags, thresholds and limits are a starting point to adjust with use. [J]

There is no limit on `blocking` findings. When over a limit, keep the findings with the worst
consequences and say how many you left out.

## 3. Criteria for every kind

### A. Problem and decisions

- **A1 ★ Does the design solve the problem the original issue states, all of it and no more?** Is
  anything dropped without being listed under `Out of scope`? — C N O T [S5, S7]
- **A2 ★ Could someone tell afterwards whether each goal was met?** Is there a number or an
  observable result, rather than "fast" or "reliable"? — C N O [S1, S3, S10]
- **A3 Does each significant decision name a real alternative and say why it lost?** Were doing
  nothing and using something that already exists considered? — C N O T [S6, S8, S9]
- **A4 Does the design state what each decision makes worse?** Where two qualities pull against each
  other, does it say which one wins? — C N O T [S1, S6]
- **A5 ★ Is there a decision the implementer will have to make that the design does not make or
  mention?** — C N O T [S1]
- **A6 ★ Which decisions are hard to reverse, and is there stronger evidence behind those?**
  — C N O T [S2]
- **A7 Is this as simple as the problem allows?** Which part could be removed with every goal still
  met? — C N O T [S3, S12]

### B. Claims

- **B1 ★ Which claims would sink the design if false, and do they hold when checked?** Look for
  claims about existing code, tool behaviour, limits, prices and versions. — C N O T [S7, S23]
- **B2 Do the numbers work?** Redo the arithmetic for load, storage, time and money from the design's
  own inputs. If it gives no inputs, is that a gap that matters? — C N O T [S1, S12]
- **B3 Where a claim cannot be settled by reading, does the plan test it early**, before the work
  that depends on it? — C N O T [S1, S8]

## 4. Quality attributes

Apply these to C, N and O as marked. For T, use section 6 instead.

- **Q1 Performance: does the design meet a stated target for latency, throughput or run time on its
  most important path?** — C N O [S3, S5]
- **Q2 Scalability: what limits the design first as load or data grows, and at what size?** Is that
  beyond the growth expected? Use ten times today's load if none is given. — C N O [S5, S11, S12]
- **Q3 Cost: what does it cost to build, to run each month, and at the expected growth?** Is there a
  spending limit, and is there a cheaper option that still meets the goals? — C N O [S3]
- **Q4 ★ Failure: for each component and dependency, what happens when it is down, slow or wrong?**
  How is that detected, and what is affected? — C N O [S3, S10, S11]
- **Q5 Recovery: can data and service be restored, how long does that take, and is the restore itself
  tested?** — C N O [S3, S11]
- **Q6 ★ Security: what can go wrong at each point where data, trust or privilege crosses a
  boundary?** Consider impersonation, tampering, untraceable actions, disclosure, denial of service
  and privilege gain. Where do secrets live, and who can read them? — C N O [S3, S14]
- **Q7 Observability: how will an operator know it is working, and what signal shows that it is
  not?** — C N O [S3, S10, S11]
- **Q8 Operability: who runs it, what is done by hand, and can it be rebuilt from what is recorded?**
  — N O, and C where operation changes [S3, S11]
- **Q9 Maintainability: can the parts most likely to change be changed and tested separately?** For O,
  how are tool upgrades handled? — C N O [S1, S5]
- **Q10 ★ Compatibility: which existing users, interfaces, data formats or systems does this affect,
  and does each keep working?** — C O, and N where it meets existing systems [S5, S10]

## 5. Delivery plan

Apply to the `Delivery` section and the issues, for every kind that has them.

- **D1 ★ Can each issue be finished and verified on its own?** Does it say how to check that it is
  done, with a command or an observable result? — C N O T [S15, S16]
- **D2 ★ Is the order right?** Does each issue need only what earlier ones deliver, and is the
  riskiest assumption tested first? — C N O T [S15, J]
- **D3 ★ Can each step that changes a running system be undone?** Does the plan say what triggers a
  rollback, and can the old version read what the new one has written? — C O, and N once it has users
  or data [S10, S17]
- **D4 Is an incompatible change split into add, migrate and remove**, with a check that the migration
  is complete before the removal? — C O [S17, S18]
- **D5 Is exposure staged**, with a signal that stops the rollout? — C O [S3, S13]
- **D6 ★ Do the issues together deliver the whole design, and do they agree with it?** Is there a
  decision no issue carries out, or an issue no decision explains? — C N O T [S19, J]
- **D7 Could an unattended agent carry out the issue from its text alone?** Does it state the context,
  the limits on what may be touched, the check for done, and what to do when blocked?
  — C N O T, for issues written for an agent [S24, J]

## 6. Test specifications

Apply these to T, with A, B and D. A plausible number from an invalid test is worse than no number, so
validity comes first.

**Validity**

- **T1 ★ What question does the test answer, and which decision depends on it?** Is there a result
  that would prove the expectation wrong? — T [S20, S25]
- **T2 ★ What is the result compared with?** Is there a control or baseline that differs only in the
  thing under test, run under the same conditions? — T [S13, S20, S26]
- **T3 Do the workload, scale and environment resemble the real case?** Are the differences listed,
  with what they mean for the conclusion? — T [S25, S26]
- **T4 Does each metric measure what the question asks, and is it stated how and where it is
  measured?** — T [S25]
- **T5 Are there enough runs, and is each long enough**, to tell an effect from normal variation? Are
  warm-up and spread handled? — T [S25, S26, S27]
- **T6 How will the tester know what limited the result?** Could the load generator, network or
  another tenant be the bottleneck? — T [S28]

**Pass, fail and repeatability**

- **T7 ★ Are the pass and fail conditions written down before the run, as numbers or observations?**
  Is it stated what counts as inconclusive? — T [S19, J]
- **T8 ★ When does the test stop early, and what must be repeated before it resumes?** — T [S19]
- **T9 Could someone else repeat it from the text?** Are versions, configuration, commands and raw
  results recorded? — T [S19, S25]

**Safety, cost and teardown**

- **T10 ★ Can the test reach or harm a production system?** Consider shared accounts, networks,
  credentials, quotas and data. What contains the damage if it does? — T [S20]
- **T11 ★ What will it cost, and what stops the spending at a limit?** — T [S3]
- **T12 ★ How is everything torn down, including when the run fails or its operator disappears?** Is
  there a check that nothing is left? — T [S29, J]

## 7. Severity

Choose the lowest level that fits. Severity follows the consequence, not how sure you feel.

**`blocking`** needs all three of these [S30, J]:

1. **A named consequence.** If built as written, the design cannot be implemented or will not solve
   the problem; loses or exposes data; harms a production system; spends without limit; takes an
   irreversible step on an unchecked claim; or, for a test, gives a result that cannot answer its
   question.
2. **A concrete path to it**: the steps or conditions that lead there.
3. **Evidence you checked**: a quotation, a file and line, a command's output or a document. If you
   could not check it, ask a question instead.

**`should fix`**: a likely and material cost, such as rework, an avoidable outage, a missed goal or an
issue that will stall. The design still works without the fix. It needs evidence as well. [S2, S31]

**`consider`**: an improvement the author is free to decline. One line of reason is enough. [S31, J]

**Never `blocking`** [S30]:

- a preference between approaches that both work
- wording, layout or style
- a problem that was there before and that the design does not make worse
- "something seems wrong here", without saying what

**Not a finding at all** [J]:

- advice that would apply to any design
- a request for more detail that would change no decision
- a missing section, unless its absence has a consequence you can name
- something the design lists as out of scope, unless the design fails without it

## 8. Verdict

Take the first line that matches. [S32, J]

| Verdict | When |
| -- | -- |
| `Rework` | A `blocking` finding can only be fixed by changing a main decision, or the design is too incomplete to judge A1, A5 or B1 |
| `Approve with changes` | Any other `blocking` or `should fix` finding. Each can be fixed by a stated edit that leaves the main decisions standing |
| `Approve` | Nothing above `consider` |

Approve a design that is sound, even if you would have done it differently. [S31] The number of
findings never decides the verdict. `Blocking` findings are fixed before any issue they affect is
started.

## 9. Writing the review

- For each finding give: the number, the severity, the decision or issue, the problem, the evidence
  and the suggested change. Settle the problem and the evidence before you write the suggestion. [S33]
- Name the criterion (such as `Q4`) so that the rubric can be tuned later. [J]
- Report one cause once, however many places it shows up.
- Put what you suspect but could not check under **Questions for the author**. [S34]
- Under **Not checked**, list the criteria you skipped and why, and the claims you could not verify.
- When the author replies, change a finding only for new evidence or a better argument, not because
  the reply is confident. [S22]

## Sources

Titles only, with no vendor named. Links and what was read are in the `autonomi-private/findings`
repository, in `INFRA-1007-design-review-rubric/findings.md`, under the same numbers. A review does
not need them. There is no S4.

| | Source | | Source |
| -- | -- | -- | -- |
| S1 | ATAM method report | S18 | Parallel change (expand and contract) |
| S2 | Cloud framework A: review process, risk levels | S19 | IEEE 829 test plan outline |
| S3 | Cloud framework B: pillar checklists | S20 | Principles of chaos engineering |
| S5 | ISO/IEC 25010:2023 quality model | S21 | Framing effect in automated code review |
| S6 | Architecture decision records; MADR | S22 | Studies of sycophancy and of AI referees |
| S7 | ADR review checklist; definition of done | S23 | Verification of reviewer findings |
| S8 | Design docs at a large engineering company | S24 | Agents' dependence on external checks |
| S9 | Rust RFC template | S25 | Empirical standard for benchmarking |
| S10 | KEP template, readiness questionnaire | S26 | Systems benchmarking crimes |
| S11 | SRE Book: launch checklist, readiness review | S27 | Statistically rigorous evaluation |
| S12 | SRE Workbook: non-abstract system design | S28 | Active benchmarking |
| S13 | SRE Workbook: canarying releases | S29 | Managing unused environments |
| S14 | Threat modelling manifesto; STRIDE | S30 | IESG DISCUSS criteria |
| S15 | DORA: working in small batches | S31 | Code review standard; comment severity |
| S16 | INVEST | S32 | ADR review process outcomes |
| S17 | Rollback safety during deployments | S33 | Overcorrection by model reviewers |
| | | S34 | Conventional Comments |
