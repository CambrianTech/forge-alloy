# Use cases

forge-alloy does two jobs, and every use case needs one or both.

- **Orchestration.** Saying what is wanted, who may do each part, in what stages, where someone
  must choose, and what counts as done, so that any team on any harness can take the work up.
- **Provenance.** A record of what was actually done, by whom, to what, checked by whom and
  accepted by whom. Anyone can check it was not altered since it was signed, and, where others
  signed over it or witnessed it, that its keeper did not rewrite it.

Most tools do one. A pipeline tool orchestrates and leaves a log nobody can check. A signing tool
proves a file is unaltered and says nothing about the work behind it. The point here is that they
are one document set: the recipe and order say what should happen, and the run record proves what
did.

Every case below is the same six things.

| | |
|---|---|
| **Order** | what is wanted |
| **Seats** | who does each part: a person, an agent, a machine, a device |
| **Stages** | the steps, in the use case's own words |
| **Gates** | where someone chooses, and the choices |
| **Record** | what happened, hashed, chained and signed |
| **Acceptance** | a named identity takes the result |

None of these cases is in the core. Each defines its own stage kinds and fields on it.

## Work done by agents and people together

**A code change from a ticket.** Order: the ticket. Seats: researcher, planner, coder, tester,
breaker, reviewer. Gates: approve the plan (smallest reading, bigger option, change, stop), approve
the push. Locks: no push except the order's own branch. Record: each submission at its exact
commit, each review bound to that commit, who approved. What it answers later: who reviewed the
code that shipped, and was it the code that shipped.

**A report or an answered question.** Order: the question, the records, the reader. Seats: analyst,
reviewer, critic. Record: every figure traced to the records it was counted from, the findings a
reviewer raised, who accepted the page. What it answers: where a number came from, and who stood
behind it.

**A meeting.** Order: the purpose and who may speak, hear and present. Seats: note-taker,
participants, a specialist called on when needed. Record: what was said by whom, the decisions
taken as gate choices, the actions that became new orders. What it answers: what was decided, by
whom, and what followed from it.

**Research.** Order: the question and what would count as an answer. Seats: investigator,
replicator, adversary. Record: sources by hash, each claim bound to its evidence, each attempt to
break it. What it answers: can someone else reach the same result from the same inputs.

**An incident.** Order: the alert. Seats: responder, owner of the system, approver of risky
actions. Gates: approve a rollback, declare it over. Record: each action with its time and actor,
each decision and who made it. The record is the postmortem's evidence, not a reconstruction.

**Support and escalation.** Order: the request. Seats: first responder, specialist, approver for
refunds or exceptions. Gates: grant, refuse, escalate. Record: what was promised and by whom.

## Making and changing things

**Model forging.** Order: a base model and a target. Stages: prune, train, quantise, evaluate,
publish. Record: the hash of what went in and came out of each stage, the evaluation with its
data, the hardware it ran on. What it answers: is this the model the card describes, and were the
scores earned on it.

**Evaluation and benchmarks.** Order: which model, which suite, which grader, pinned. Gates: refuse
to measure on a contended machine. Record: every run including the ones that went badly, and any
help given during a run. What it answers: is this score one attempt or the best of many.

**Data curation.** Order: what the data is for. Seats: collector, cleaner, labeller, auditor.
Record: where each item came from, what was removed and why, who labelled what. What it answers:
what a model or a report was actually built on.

**Manufacturing.** Order: a design and a quantity. Stages: make, inspect, package, ship, deliver.
Seats include machines that sign what they did. Record: the design version, the settings, the
measurements, the hand-offs. A code on the package opens the record.

**Regulated production.** Order: a batch. Stages: compound, synthesise, test, package, distribute.
Gates: release or hold, by a named qualified person. The record is the batch record, and an audit
is a check of the chain.

**Maintenance and inspection.** Order: the asset and the procedure. Gates: fit for service, or
not, signed by the inspector. Record: what was checked, with what instrument, what was found.

**Construction and sign-off.** Order: the drawing revision. Gates: each inspection. Record: which
revision was built and who passed each stage.

## Proving where something came from

**Content authenticity.** The first entry is made by the camera, signed by its hardware. Each edit
is an entry: what was done and with what. Publishing is the last. What it answers: was this made
by a camera or generated, was it altered, how, and by what. A chain that begins with a generator
says so.

**Creative work.** Record, mix, master, publish, each by a named contributor. What it answers: who
made what, when, and with what, when the question is asked years later.

**Goods in trade.** The order is the delivery specification, the stages are processing and
hand-offs, the record is the certificate and the bill of lading. Each party checks the chain
without trusting the party before it.

**Documents and agreements.** Draft, review, redline, approve, sign. Gates carry the choices each
party took. The record shows which exact text each party agreed to.

**Journalism.** Order: the claim to check. Record: each source, what it supports, who verified it,
what the editor chose. A reader can follow a sentence back to its evidence.

**Science.** Order: the protocol, registered before the work. Record: the data by hash, each
analysis step, each deviation from the protocol and who approved it.

## Deciding and approving

**Spending and procurement.** Order: the request. Gates: approve, reduce, refuse, by the people
with the authority. Record: who approved what amount on what information.

**Access and permissions.** Order: who wants what, for how long. Gate: grant, limit, refuse.
Record: the grant, its use, its end.

**Assessment.** Order: the work to be marked and the criteria. Seats: marker, second marker,
moderator. Record: each mark bound to the exact submission. Applies to exams, grant reviews,
hiring panels and code review alike.

**Clinical and laboratory work.** Order: the test requested. Seats include instruments. Gates:
release a result, or repeat. Record: sample, instrument, calibration, who released it.

## Running things

**Compute for hire.** Order: the job and its limits. Record: what ran, on what, for how long. The
record is the receipt.

**Serving.** Order: the service level. Record: what was delivered against it.

**Scheduled and triggered work.** A trigger is an order nobody typed. The record shows what
started it.

## What makes a good use case

- The work passes between parties who should not have to trust each other.
- Someone will later ask who did it, who checked it, or what exactly was agreed.
- More than one kind of mind or machine must be able to take it up.
- A step needs a person's decision, and the decision should be on the record.

If none of these is true, a plain task list is enough.
