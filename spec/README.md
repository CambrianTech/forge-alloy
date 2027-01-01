# forge-alloy core: the generic description of work, first cut

forge-alloy describes work: what is wanted, the stages, who may do each, how it is checked, who accepts, the
record of what happened, and the proof over that record. That is the core. It names no domain, company,
runtime or model.

A use case (forging a model, a report, a ticket batch, a photo's chain, a meeting) defines its own stage
kinds and fields on this core and lives with whoever implements it. Model forging was the first use case
and its stages and fields are still inside this repository's types; moving them out is tracked separately
and must not change a published alloy's hash by one byte.

The files below are plain: readable and usable with no library. Canonical form, hashing, signing and
verifying are the library's part and stay optional for a harness that only does the work.

## What this project is for, and what it must not weigh

Its purpose is connecting work: one project says what it wants and another, in any language and on any
harness, takes it up, and both can check what happened. So defining work must be easy for any project:

- The project is formats, a schema and conformance fixtures. Reading and writing them needs a text editor
  or any JSON or YAML reader.
- No runtime and no compiled library is required to take part. Libraries that validate, sign and verify are
  conveniences that live with their users (a consumer's own crate or package), never a condition of use.
- Code that belongs to one use case or one consumer does not live here.

## The test of the core

The core is generic and extensible enough when model forging is expressed on it as a use case and nothing
else: its thirteen stage kinds, its model-shaped fields and its attestations defined outside the core, on
the same stage entry, record and proof every other use case gets. There is one format and no legacy reader:
alloys published in the earlier form are re-issued by the forging use case or dropped. A core that needs a special case for forging, or that forging cannot be
written on, is wrong and gets changed. A report, a code change and a meeting are held to the same test.

Status words used below:
- **proven**: one implementation runs it today.
- **open**: wanted, format not settled, nothing runs it.

A part moves from open to proven only when an implementation runs it. A part that fits only one
implementation is wrong and gets changed.

## 1. Principles

1. The recipe defines the objective. The intelligence determines how to achieve it.
2. One model for all work: a report, a question, a code change and a live conversation are the
   same request with different fields.
3. Everything is a file in version control. People and agents change it the same way, by a
   reviewed change.
4. Identity is separate from the mind. A seat is filled by an identity; which model thinks for
   it is configuration.
5. Nothing is delivered unchecked, and a named person accepts.
6. Every figure and claim traces to its evidence.
7. Commands for everything that is an act, channels only for what flows.

## 2. Layout

```
spec.yaml            what this folder is, and which version of the spec it follows
recipes/             one file per kind of work                     proven
orders/              one file per request                          proven
seats/               one brief per role                            proven
knowledge/           what sources mean, as data                    proven
readers/             who reads the result and how                  open
personas/            identities that can fill seats or join rooms  open
triggers/            what starts work without a person asking      open
adapters/            rooms, harnesses, sources, outputs            open
scorers/             criteria for grading finished runs            open
benchmarks/          past orders kept for replay                   open
```

## 3. Recipe (proven)

A recipe is one kind of work. An order names a recipe and fills in its blanks.

```yaml
recipe: question
title: "A question about {subject}, {span}"
objective:
  question: "{question}"
  audience: whoever asked, who has not seen the records
  purpose: answer in one or two sentences, with the figures behind it
  deliverables: one page
  acceptance: the answer is to the question as asked; every figure is from the records
team:
  - seat: analyst
    does: [inquire, make]
    brief: answer.md
  - seat: reviewer
    does: [review]
    required: true
  - seat: critic
    does: [review, attack]
    required: true
    prefers: {unlike: analyst}
stages:
  - intake
  - acquire
  - {stage: inquire, seats: [analyst], to: make}
  - {stage: review, seats: [reviewer, critic]}
  - accept
references:
  - name: a-good-answer
    match: [layout, voice]
    description: "The first sentence answers the question in its own terms."
  - lessons_from: ["runs:question"]
```

- **objective**: what is wanted, for whom, and what counts as done. Never how.
- **team**: seats, not agents. `does` is one or more of `make`, `inquire`, `review`, `attack`.
  `required` seats must pass. `prefers` can ask for a mind unlike another seat's.
- **stages**: an ordered list. A stage with `seats` is done by minds; one without is a fixed step.
- **references**: examples and descriptions of quality, each scoped to what it may be matched on.
  `lessons_from` feeds what reviewers sent back on earlier runs.

Open in the recipe:
- **transitions** in plain language, so a mind can route on what it found instead of following
  the list in order.
- **gates** as a named kind of stage: person approval, cost budget, latency budget.
- **mode**: project with a deliverable, or live conversation.

## 4. Order (proven)

```yaml
recipe: question
name: question-2026-12-15-late-orders
data: {source: orders-db, from: '2026-12-15', to: '2026-12-15'}
question: "What share of orders shipped late?"
```

Any key of the recipe may be overridden in the order. An order is a claimable unit of work.

## 5. Seat brief (proven)

A Markdown file: what the role is for, what it may touch, what it hands on. It does not say
which model or harness fills it.

## 6. Run record (proven)

Each run is an append-only record: order, stages entered and left, submissions by content id,
reviews bound to the exact submission they read, issues and questions with an owner and an
answer, and the person's acceptance. A review of one submission never counts for a later one.

## 7. Knowledge (proven)

What a source's fields mean and where they mislead, as data a seat is pointed to. Shared between
recipes.

## 8. Open parts

- **Reader**: a profile of who reads the result (what they know, how much they want, on what
  surface). Every order carries one. Short answer first.
- **Persona**: name, description, image, the knowledge it holds, the grants it has. Built on an
  identity that exists whether or not a mind is attached.
- **Trigger**: schedule, event from a repository or board, or a message in a room.
- **Adapter**: four kinds, all the same shape. Room (channels in and out), harness (fills seats),
  source (records in), output (rendered result out).
- **Room**: a set of channels. A participant is granted channels. Speaking is holding an
  audio-out channel.
- **Scorer**: written criteria and a judge over finished runs. It grades the recipe and its
  configuration, never a mind's ordinary work. Findings come back as proposed changes to files.
- **Benchmark**: a past order kept with its inputs pinned and its acceptance criteria, replayed
  with one thing changed: model, harness, recipe or brief.
- **Measurement rules**: a run refuses to measure on a contended machine; any number can be
  re-run by an outsider; each harness runs in its native form before a score counts; help given
  during a run is recorded and never mixed with unhelped runs.
- **Resources**: who may use which memory, GPU and disk, and when.
- **Privacy scope**: what a seat may see, per room and per source.
- **Stop and restart**: what is kept when a machine goes down.
- **Proof**: canonical form (RFC 8785), a hash over the recipe and order, and a signed chain over the run
  record. The attestation types exist in this repository today; no verify function does yet. Checking it needs canonical JSON, SHA-256 and a signature check, nothing else.

Parts written out so far, each from an implementation that runs it: [identity](parts/identity.md),
[room](parts/room.md), [resources](parts/resources.md), [stop and restart](parts/stop-restart.md),
[measurement rules](parts/measurement.md).

## 9. Reading other formats

A folder in another pipeline format is read in through an adapter as recipes, seats and
triggers. The words stage, gate, trigger and runner are kept the same where the meaning is the
same.

## 10. Implementations

| Implementation | Covers today |
|---|---|
| a report system | recipe, order, seat brief, run record, knowledge |
| a persistent-minds system | identity, rooms and media, resources, stop and restart, replay of recorded runtime scenarios |
| a work board for agents | run record (submissions by content id, reviews bound to the exact submission, acceptance refused without a review by another identity) |

Neither covers reader, trigger, scorer or benchmark as files.

## 11. Harnesses

The spec must be fillable by any harness: a coding agent in a terminal, an open locally run
agent, a persistent mind, or a person. A conformance fixture is one small order on made-up
records that each harness takes from intake to acceptance. A harness conforms when it passes
the fixture with no change to the recipe.

What a harness with no memory, no room and a definite exit needs from the spec, so the spec is not shaped
around one runtime:

- Everything a seat needs is in the order, the brief and the run record. Nothing may be assumed remembered.
- Intake, questions and hand-over work as files and commands alone. A room is an adapter.
- A stated done signal, and a resumable state in the run record, so a second invocation continues the first.
- What a seat may touch is written in terms any sandbox can enforce (paths, sources, commands), never in one
  runtime's tool names.
- The seat's identity and credentials are handed to the harness from outside; it does not own them.
- Budgets (tokens, time, cost) are stated in the order.
- No stream is required: media is given as files or descriptions where the harness cannot take a stream,
  and marked as such.

A person needs the same, plus a readable view of the run record.

## 12. Cases the spec must hold

1. **A report and question system.** Orders with a deliverable, checked against records.
2. **Persistent minds in rooms.** Identity, memory, media, resources.
3. **A ticket-driven coding pipeline.** One command per ticket, a crew of single-job helpers,
   approval cards, a draft change at the end.
4. **Model forging.** The use case this project began with, held to the test of the core above.

A case is written on the core and never in it. If a case needs a special rule in the core, the
core is wrong. If a case can only be read with a library or a running service, the core is too
heavy.

What the third case needs that sections 3 to 7 do not yet say:
- **Gates with choices.** A gate offers named options (approve the smallest reading, a bigger
  one, change, stop), not only pass or fail, and records which was taken.
- **Loops with round limits.** A stage may send work back (break to code, review to code), with
  a stated most number of rounds, enforced outside the mind.
- **Locks enforced outside the mind.** What a seat may never do is enforced by the harness or a
  hook, never by the brief alone. The spec states the lock; the adapter enforces it.
- **A workspace per order.** A separate copy of what is being changed, named in the run record.
- **Parallel seats on separate parts.** The same seat filled several times, each on its own slice.
- **Team sized to the order.** Stages and seats that apply only above a stated size.
- **Questions and decisions as records.** Each ask, its options and the answer, with who answered.
- **A trigger from a board.** A ticket is an order; the board is a source and an output.
- **Checks on outward text.** What is published under a person's name passes stated rules.
- **Time accounting.** Working, waiting on a person, waiting on a build, per run.
- **Lessons from review.** What a reviewer changed becomes a rule for the next run, and is left
  out when a past run is replayed.
