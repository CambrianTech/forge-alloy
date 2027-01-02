# forge-alloy

A factory for any kind of work, written as plain files. Everything a group of people, agents and
machines runs from is in version control: the kinds of work and their stages, what can do each
part, what starts it, how it is graded, what it has learned, and how a change is tried before it
is made. Every act lands on a signed record of who did it and with what, so work can be checked,
done again, and compared.

> Zero-trust is the only path to absolute trust, proven by mathematics alone.

## The questions it answers

Months after the work was done, somebody asks one of these. Usually nobody can answer.

- Who reviewed this, and was it the version that went out?
- Who approved it, what were they choosing between, and what did they pick?
- What was asked along the way, and what was the answer?
- Who was doing the work at that point, and were they the one meant to?
- Are these the weights that were evaluated, and what were they trained on?
- Has this record been changed since?
- Was it accepted over a reviewer's objection?

forge-alloy makes the answers a matter of reading a file, for any kind of work.

## Two jobs, one set of documents

- **Orchestration.** What is wanted, who may do each part, in what stages, where someone must
  choose, and what counts as done. Written so any team on any tooling can take the work up.
- **Provenance.** What was actually done, by whom, checked by whom and accepted by whom, in a
  record anyone can check was not altered since it was signed. Where others signed over it or
  witnessed it, they can also check that its keeper did not rewrite it.

Together they give a third thing: **work that repeats and improves.** The same order can be run
again by another doer and the two records compared; what a run worked out is kept and named by
the next; and a change to the factory is tried on a benchmark before it is made.

A pipeline tool does the first and leaves a log nobody can check. A signing tool proves a file is
unaltered and says nothing of the work behind it. Here the recipe and order say what should happen,
and the run record proves what did.

## Any kind of work is the same six things

| The work | The order | Who decides, and between what | What the record answers later |
|---|---|---|---|
| A change to a running production line | the change, the one line it applies to, what counts as better | the line's owner: go, hold, roll back | who approved it, on what evidence, and what ran |
| Maintenance on a machine | the asset and the procedure | the inspector: fit for service or not | what was checked, with what, and who signed it off |
| A trained model and its weights | the base model, the data and the target | the releaser: publish, hold, retrain | which data and base produced these exact weights, and that the scores were earned on them |
| A physical delivery | the goods, the quantity, the specification | the receiver: take, dispute, refuse | that the thing in hand is the thing recorded, by the code on it, and who handed it to whom |
| A certificate sent with a shipment | the lot and its specification | the releaser: release or hold | that this lot is the one tested, and who released it |
| A spending decision | the options and their costs | whoever holds the authority: approve, reduce, refuse | what was known when it was decided, and whether it went against advice |
| A report or an answered question | the question, the records, the reader | the person who asked: accept or return | where each figure came from and who stood behind it |
| A code change from a ticket | the ticket | the author of the ticket: approve the plan, approve the push | who reviewed the code that shipped |
| A meeting | its purpose and who may speak, hear and present | the people in it | what was decided, by whom, and what followed |
| A book | the book and its reader | the editor, chapter by chapter | who wrote and changed what, across every draft |

The six things: an **order**, **seats**, **stages**, **gates**, a **record**, and **acceptance** by a
named identity. A seat is a role, not an agent. A person, an agent, a locally run model, a machine
or a device can fill it. More cases, in the same terms: [use cases](docs/USE-CASES.md).

## The documents

| Document | Says |
|---|---|
| **Recipe** | A kind of work: the objective, the seats, the stages and gates, what good looks like. |
| **Order** | One request: names a recipe and fills in its blanks. May be part of a larger order. |
| **Run record** | What happened, one entry per line, append-only. Each entry is hashed, names the one before it, and is signed by whoever made it. |
| **Factory** | Everything a group of doers runs from: recipes, doers and where they run, what may be reached, triggers, scorers, benchmarks. |
| **Trust file** | Brought by whoever checks a run: which keys they accept for which identity, and who may vouch for others. |

The recipe defines the objective. The intelligence determines how to achieve it.

```yaml
recipe: question
objective:
  question: "{question}"
  audience: whoever asked
  acceptance: the answer is to the question as asked; every figure is from the records
team:
  - {seat: analyst,  does: [inquire, make], never: [write to the source]}
  - {seat: reviewer, does: [review], required: true, prefers: {unlike: analyst}}
  - {seat: owner,    does: [decide], required: true}
stages:
  - intake
  - {stage: inquire, kind: work, seats: [analyst], rounds: 2}
  - {stage: review,  kind: work, seats: [reviewer]}
  - stage: accept
    kind: gate
    seats: [owner]
    choices:
      - {choice: accept, means: the page is taken as the answer}
      - {choice: return, means: it goes back with a reason}
      - {choice: stop,   means: the order is closed unanswered}
```

And the record of one run of it, from [the fixture](fixtures/question):

```
 0  opened     by person     on this exact order and recipe; person keeps the run
 1  vouched    by person     analyst's key, for the analyst seat
 2  vouched    by person     reviewer's key, for the reviewer seat
 3  vouched    by person     witness's key, for no seat
 4  claimed    by analyst    the analyst seat, with: harness, version, model, brief
 5  entered    by analyst    stage: inquire
 6  asked      by analyst    "Late against the promised date or the requested date?"
 7  answered   by person     "The promised date."
 8  submitted  by analyst    the page, by the hash of its bytes, resting on the records
 9  claimed    by reviewer   the reviewer seat, with another harness and model
10  reviewed   by reviewer   that exact submission: passed
11  claimed    by person     the owner seat
12  chose      by person     at the accept gate: accept
13  accepted   by person     that exact submission
14  witnessed  by witness    the head it saw
15  checked    by witness    against a trust file: holds
```

The record says who may write to it: whoever opened it keeps it, and admits every other key by
vouching for it, for a seat or for none. A reader needs to be told only whose key the keeper's is.
A review or an acceptance names one submission by id. It never counts for a later one.

## A small core that stays small

**A kind of entry is in the core only if a generic verifier or a generic harness must act
differently because of it.** There are fifteen. Everything else belongs to a use case, which names
itself beside the kind. The core chains and signs those entries like any other and reads nothing
in them.

- **A use case is written on the core, never in it.** If a use case needs a special rule in the
  core, the core is wrong.
- **An open kind can never change what a core kind means.** A use case cannot revoke an
  acceptance or stand in for a review through a kind of its own.
- **Nothing in a record changes.** A correction is a new entry that names what it replaces.
- **Time is never signed.** A verifier works out that something expired.

The same holds for stages: a recipe uses the stage kinds its use case defines. Model forging,
manufacturing and publishing each bring their own. The core knows none of them.

## Nothing to install

- **Formats, a schema and fixtures.** Reading and writing them needs a text editor, or any JSON or
  YAML reader.
- **No runtime and no compiled library.** Code that validates, signs or verifies lives with
  whoever uses it. If a use case can only be read with a library or a running service, the core
  is too heavy.
- **Proof needs three things every language has**: canonical JSON (RFC 8785), SHA-256 and Ed25519.
  It is optional for a harness that only does the work.
- **Test vectors are here**: every document and entry of the fixture with its canonical form, id
  and signature. Two independent implementations have reproduced them.
- **What a run works out is kept.** A lesson, a method, a skill, an understanding of a subject,
  or weights trained on them is handed in, reviewed and accepted like any other work, then named
  by later recipes. The next run starts with it, whoever does it, and if it turns out wrong,
  everything that rested on it is known.
- **Who did what, and with what, comes first.** Every act is signed by the identity that did it,
  from a seat it claimed, and the claim states the means: which program, which model, which
  instructions. That is what lets work be done again and the two runs compared.
- **How the work is done stays the doer's business.** Whoever fills a seat may use recipes and
  records of their own, at any depth, and keep them private. What they hand in names one id that
  commits to all of it, and they can show it later to whoever they choose.
- **Nothing is assumed of whoever does the work**: no memory between runs, no chat room, no media.
  Everything a seat needs is in the order, its brief and the record.

## What it does not claim

A chain that holds shows the record was not altered. It does not show:

- whose the keys are. That comes from a trust file the verifier brings.
- that this is the only record. That takes another identity signing over it or witnessing it.
- that the work was done the way it says. Inputs and outputs are pinned by hash; the rest is the
  doer's claim unless a device signs for it.
- that the work was good. Review by someone other than the author, and acceptance by a named
  person, are what the record offers for that.

A record never states its own level of trust. A verifier states what it had.
[Trust](spec/parts/trust.md) sets this out.

## No legacy

There is one format. When a part is replaced, the old one is deleted in the same change. No
compatibility readers, no aliases, no second shape kept alive.

## Where it stands

| Part | State |
|---|---|
| [The spec](spec/README.md) and its parts (identity, room, resources, stop and restart, measurement, trust, objects) | written; each part marked proven or open |
| [The formats](spec/formats.md) and [the schema](schema/core.schema.json) | in place for recipe, order, run record and trust file |
| [The fixture](fixtures/question) with proof vectors | reproduced by two independent implementations |
| Saying what a result rested on, so a bad input can be traced to everything built on it | in the schema; no verifier computes the tracing yet |
| Marking a run as a rehearsal; a period in force; a series of runs; orders within orders | in the schema |
| Who did each act and with what (harness, model, weights, brief, settings), stated on the claim; doing it again | in the schema and the fixture |
| Contests: arrangements ranked against each other on the same task, judged blind, with a floor | proposed, in `spec/parts/factory.md`; `compares` on a scorer, `standing` on a benchmark |
| The factory: one document for recipes, doers, places, sources, triggers, scorers and benchmarks | proposed, `spec/parts/factory.md`; in the schema, with an example |
| The shelf: shared state in compartments, in the common file forms, laid out for and gathered from any harness | proposed, `spec/parts/shelf.md`; `keeps` on a submission |
| What is kept from a run (lessons, methods, skills, understanding, weights), scores, benchmarks and improvement as orders | proposed, `spec/parts/knowledge.md`; a reference may name an `id` |
| Private work: a seat's own recipes and records, hidden, tied to the result by an id that commits to all of it | in the formats; needs no field of its own |
| [Physical things](spec/parts/object.md): named by the id of the entry that describes them, carried on a tag or QR code | proposed |
| Acting for another identity; a gate that opens only after a stated time | open |
| Showing part of a record while it still verifies | unsolved |
| `rust/`, `python/`, `typescript/`, `examples/`, `verify/` | the earlier model-forging form, being moved out to that use case and deleted here. The schema and docs they were written against are at commit [`2372387`](https://github.com/CambrianTech/forge-alloy/tree/2372387) |

A part of the spec is marked **proven** only when an implementation runs it, and a part that fits
only one implementation gets changed.

## Read more

- [Use cases](docs/USE-CASES.md): about two dozen, each in the same six terms.
- [What a verifiable record makes possible](docs/ECONOMY.md): receipts, reputation, people and
  machines on one record.
- [The spec](spec/README.md), [the formats](spec/formats.md) and [trust](spec/parts/trust.md).

## Contributing

Changes go by reviewed pull request, reviewed by someone other than the author. Write a section
from something that runs. Keep every example generic. Test the core against a new kind of work
before adding to it: if the gap shows up in only one field, it belongs to that use case.

## Licence

MIT OR Apache-2.0.
