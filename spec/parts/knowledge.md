# What is kept (proposed)

Work that leaves nothing behind has to be figured out again every time. The point of running work
as a factory is that it does not: what one run worked out, the next run starts with, whoever or
whatever does it.

This part says how that is written with what the core already has. It adds one thing to the
schema: a reference may name what it points at by `id`.

## What a run can leave behind

| Kept | What it is | Example |
|---|---|---|
| a lesson | something a reviewer sent back, or a finding after the fact, stated so it applies again | "a share is never given without its count" |
| a method | how a question was answered, once it was accepted | the query and the steps that produced an accepted table |
| a skill | instructions a doer can follow to do a kind of thing | how to read one kind of record; how to build one codebase |
| an understanding | what was worked out about a subject | what each field of a log means, and which cannot be trusted |
| weights | a model, or an adapter for one, trained on any of the above | an adapter trained on accepted answers about one subject |
| a score | how well a run did against stated criteria | rounds to acceptance, findings returned, cost |

These are not new kinds of document. Each is the content of a submission.

## The four rules

1. **What is kept is handed in.** A lesson, a skill or a set of weights is a `submitted` entry
   like any other, with `inputs` naming what it was learned from: the runs, the returned reviews,
   the accepted results, the records.
2. **It is reviewed and accepted before it counts.** Something nobody checked is not knowledge,
   it is a note. A recipe that wants to keep what it learns has a stage for it, with a reviewer.
3. **It is used by naming it.** A later recipe lists it in `references` by `id`, and a submission
   that used it names it in `inputs`. So every result says what knowledge it rested on, and every
   piece of knowledge says where it came from.
4. **It can be wrong, and then everything built on it is known.** When a lesson, a skill or a set
   of weights is withdrawn, a verifier reports every result that rested on it, at any depth.
   Whether each still counts is for whoever relies on it.

```yaml
references:
  - {name: reading-the-records, kind: skill, id: "sha256:..."}
  - {name: earlier-findings,   kind: lesson, id: "sha256:..."}
  - {name: subject-adapter,    kind: weights, id: "sha256:..."}
```

## The same thing for every doer

What is kept belongs to the work, not to the doer that learned it. A skill written down by one
harness is read by another. Weights are the exception: they fit one model. So a recipe that
offers weights also offers the written form they were trained from, and a doer that cannot load
the weights reads that instead. Which one a doer used is on its claim (`with`) and in its
submission's `inputs`.

## Getting better, on the record

- **A score** is a review by a seat whose job is to measure, not to pass or return. Its findings
  are measured values (see measurement).
- **A benchmark** is a set of orders with fixed inputs and known good results, run again whenever
  something changes. Each run is an order that `follows` the last.
- **An improvement** is itself an order. Its deliverable is a changed recipe, skill or set of
  weights; its inputs are the runs that showed the need; its acceptance is the benchmark run
  before and after. Nothing improves itself off the record.

Where kept things live, who may see them and how a harness reads and writes them is the shelf.

## What this does not settle

How knowledge is found when nobody names it (search is outside the format). When a lesson is too
old to apply. Whether weights trained on withdrawn inputs must themselves be withdrawn, or only
flagged. Who owns what was learned on someone else's data: see resources.
