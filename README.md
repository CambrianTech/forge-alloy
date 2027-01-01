# forge-alloy

A plain-file format for work: what is wanted, who may do each part, how it is checked, who accepts
it, and a record of what happened that anyone can verify.

One project writes down what it wants. Another, in any language and on any harness, takes it up.
Both can check the result. Nothing has to be installed to take part.

It does two jobs with one set of documents:

- **Orchestration.** What is wanted, who may do each part, in what stages, where someone must
  choose, and what counts as done.
- **Provenance.** What was actually done, by whom, checked by whom and accepted by whom, in a
  record anyone can check was not altered since it was signed. Where others signed over it or
  witnessed it, they can also check that its keeper did not rewrite it.

> Zero-trust is the only path to absolute trust, proven by mathematics alone.

## What it is

- **Formats, a schema and fixtures.** Reading and writing them needs a text editor, or any JSON or
  YAML reader.
- **Generic.** It names no company, no model, no runtime and no kind of work.
- **Light.** No runtime and no compiled library is required. Code that validates, signs or verifies
  lives with whoever uses it.

## The documents

| Document | Says |
|---|---|
| **Recipe** | A kind of work: the objective, the seats, the stages, what good looks like. |
| **Order** | One request: names a recipe and fills in its blanks. A claimable unit of work. |
| **Stage entry** | One step: its kind, the seats that do it, what each does. |
| **Gate** | A point where someone chooses: the options offered, which was taken, by whom, when. |
| **Run record** | What happened, append-only: submissions by content id, reviews bound to the exact submission they read, questions with their answers, acceptance by a named identity. |
| **Proof** | A hash over each document in canonical form and a signed chain over the run record. |

The recipe defines the objective. The intelligence determines how to achieve it.

```yaml
recipe: question
objective:
  question: "{question}"
  audience: whoever asked
  acceptance: the answer is to the question as asked; every figure is from the records
team:
  - {seat: analyst,  does: [inquire, make]}
  - {seat: reviewer, does: [review], required: true}
  - {seat: critic,   does: [review, attack], required: true, prefers: {unlike: analyst}}
stages:
  - intake
  - {stage: inquire, seats: [analyst], to: make}
  - {stage: review, seats: [reviewer, critic]}
  - accept
```

A seat is a role, not an agent. Any mind can fill it: a terminal agent, a locally run open model, a
persistent mind, or a person.

## Use cases are written on it, never in it

A use case defines its own stage kinds and fields on the core and lives with whoever implements it.
Reports, code changes from a ticket, meetings, photo provenance and model forging are all use cases.

Two tests keep the core honest:

- If a use case needs a special rule in the core, the core is wrong.
- If a use case can only be read with a library or a running service, the core is too heavy.

## Proof

Each document has a hash over its canonical form. The run record is a chain: each entry names the
one before it and is signed by the identity that made it. Break a link and the chain is invalid.
Checking needs three things every language has: canonical JSON (RFC 8785), SHA-256 and Ed25519.
Proof is optional for a harness that only does the work.

A chain that holds shows the record was not altered. Whose the keys are is a separate question,
answered outside the record: see [trust](spec/parts/trust.md).

Test vectors (a document, its canonical bytes, its hash, a signature and the key) live here, so
independent verifiers provably agree.

## No legacy

There is one format. When a part is replaced, the old one is deleted in the same change. No
compatibility readers, no aliases, no second shape kept alive.

## Read more

- [Use cases](docs/USE-CASES.md): code changes, reports, meetings, model forging, manufacturing,
  content authenticity, approvals and more, each in the same six terms.
- [What a verifiable record makes possible](docs/ECONOMY.md): receipts, reputation, people and
  machines on one record.
- [The spec](spec/README.md), [the formats](spec/formats.md) and [trust](spec/parts/trust.md).

## Where it stands

| Part | State |
|---|---|
| The spec text, [`spec/`](spec/README.md) | written, under review |
| Core schema, [`schema/core.schema.json`](schema/core.schema.json), and the formats, [`spec/formats.md`](spec/formats.md) | first version, under review |
| A fixture with proof vectors, [`fixtures/question/`](fixtures/question) | written; not yet reproduced by a second implementation |
| `rust/`, `python/`, `typescript/`, `examples/`, `verify/` | the earlier model-forging form; being moved out to the model-forging use case and deleted here. The schema and docs they were written against are at commit [`2372387`](https://github.com/CambrianTech/forge-alloy/tree/2372387) |

A part of the spec is marked **proven** only when an implementation runs it, and a part that fits
only one implementation gets changed.

## Contributing

Changes go by reviewed pull request. Write a section from something that runs. Keep every example
generic.

## Licence

MIT OR Apache-2.0.
