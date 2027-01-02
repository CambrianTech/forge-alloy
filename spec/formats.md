# The core formats

Four documents, one schema: [`schema/core.schema.json`](../schema/core.schema.json). A worked
example with proof vectors is in [`fixtures/question/`](../fixtures/question).

## Rules for every document

- It says what it is: `"forge-alloy": "1"` and `"is": "recipe" | "order" | "entry" | "trust"`.
- It may be written as JSON or YAML. Its identity is always taken over the JSON form.
- **Identity.** `id` is `sha256:` and the hex SHA-256 of the document in canonical form (RFC 8785).
- **Numbers** in core fields are integers. Money is a decimal string with a currency.
- **Use-case fields** live under `uses`, keyed by the use case's id. A stage a use case defines
  names it in `use` and carries its own `params`. The core reads neither. An unknown field
  anywhere else is an error.

## Recipe

A kind of work. `objective` (what is wanted and what counts as done, never how), `team` (seats),
`stages`, and optionally `references` and `budgets`.

- A **seat** has `does` (any of `make`, `inquire`, `review`, `attack`, `decide`), and may have a `brief`,
  `required`, `most`, `prefers`, what it `may` touch (paths, sources, commands) and what it may
  `never` do. `never` is a lock: the harness or a hook enforces it, not the brief.
- A **stage** is a name, or an entry with a `kind`: `step` (fixed, no mind), `work` (done by
  `seats`) or `gate` (someone chooses among `choices`; its `seats` are who may choose). `rounds` caps how often work may be sent
  back. `when` and `next` say in plain language when the stage applies and where work goes next.

## Order

One request. Names a `recipe`, may pin it by `recipe_id`, and gives `fill` for its blanks, the
`reader` and `budgets`. Three more fields, each there because a verifier acts on it:

- `rehearsal`: true for a simulation, a dry run or a drill. It is in the order, so it is fixed by
  the `opened` entry and cannot be added or dropped later. A rehearsal's results are never read as
  measured ones.
- `in_force`: the period in which the result applies. A verifier reports a result used outside it.
- `follows`: the id of the order before this one in a series. A verifier reports an order that
  follows one it cannot find.

## Orders within orders

An order that is part of a larger one names its `parent` by id: a chapter of a book, a sub-task of
a ticket, one line of a staged rollout, one stage of a job done by another team.

- Each order has its own run record. A record is one line and has one keeper at a time. The
  keeper is an identity, and handing the keeping to another is itself an entry. An entry never
  names more than one `prev`.
- Work done in parallel, or by people who cannot reach the same record, is separate records.
- The parent takes in a child's result by citing an id from the child's record in `parts` or
  `inputs`: its `accepted` entry, or its last entry. That fixes exactly what the child had said at
  that point.
- A child may keep growing after it is cited. The parent vouches only for the id it named.
- A verifier follows those ids into the child's record and checks it the same way. A parent that
  cites a child result which was withdrawn, replaced or never accepted is reported.
- Reopening finished work is a new order whose parent is the old one. The old record is never
  changed.

## Who did it, and with what

This is the first thing a record is for. Every entry is signed by the identity that made it, and
every act is made from a seat that identity claimed. So for anything in a record, the record says
who did it.

It also says with what. A claim states the means in `with`:

```json
{"kind": "claimed", "by": "analyst-7",
 "body": {"seat": "analyst",
          "with": {"kind": "agent", "harness": "hermes", "version": "0.16.0",
                   "model": "a-model-name", "weights": "sha256:...",
                   "brief": "sha256:...", "settings": {"effort": "high"}}}}
```

| Field | Means |
|---|---|
| `kind` | person, agent, machine, instrument, or the use case's own word |
| `harness`, `version` | the program that ran the work |
| `model`, `weights` | the model by name, and by content where the claimant holds it |
| `brief` | the instructions as the holder was given them, by content |
| `settings` | whatever else would have to be the same to do it again |

- The means in force for an act are those of the latest claim of that seat by that identity.
  When the means change, a model swapped or a harness upgraded, the identity claims the seat
  again with the new ones. The old claim is not withdrawn; work done under it keeps its means.
- One identity is one doer. Two agents do not share an identity, and a person does not sign as
  their agent. Work done for someone else is said to be so (acting for another is not yet
  written, see the object and trust parts).
- `with` is the claimant's statement. Nothing in the format proves which model ran. It is signed,
  so whoever said it is answerable for it, and a provider or a machine that can attest to it may
  sign an entry saying so.

**What a seat needs.** A seat may list abilities in `needs`, and an order may add to them by
seat: `sight`, `own-key`, `memory`, `several-at-once`, or any name the work requires. A doer lists
what it `can`, and states it again in its claim. A doer that lacks something a seat needs is not
seated, so work is refused and not done badly. The names are not defined by the core; two parties
who use one agree what it means. A verifier reports a claim that did not state an ability its seat
needs. Like the rest of `with`, what a doer says it can do is its own signed statement.

**Doing it again.** To run a piece of work again, a reader needs the recipe and order (named by
`opened`), the means (`with` on the claim), and what went in (`inputs` on the submission). A
record that gives all three for a submission can be replayed; one that does not says which is
missing. Replay is a new order whose `follows` names the old one, so the two records can be
compared entry for entry. It does not promise the same output: a model may answer differently
given the same things. It promises that what differed was not the inputs.

A verifier reports, for each accepted result: who made it, who reviewed it, who accepted it, and
the means each stated, or that none were stated.

## Private work

Whoever fills a seat may do the work however they choose, with recipes, orders and records of
their own, at any depth, and keep all of it to themselves. Nothing about it is declared in the
order they were given, and the recipe above does not know it exists.

It is still tied to the work, by ids alone:

- The private order names the order it serves as its `parent`. That is inside the private record,
  so it is hidden with it, but it fixes which work the record belonged to.
- What is handed in above names the private record's `accepted` entry, or its last entry, in
  `inputs` or `parts`. An id gives nothing away and commits to everything: each entry names the
  one before it, so one id fixes the whole private record as it stood.
- Later the holder may show the private record to someone: an auditor, a customer, a court. That
  reader recomputes the ids and finds the one that was cited. The holder cannot show a different
  record, or a changed one, and have it match.

A verifier without the private record says so: this result rests on an id that was named and not
shown. Whether that is acceptable is for whoever relies on the result, not for the format. A
verifier never treats an id it cannot open as checked.

One caution. An id hides a record, which carries times and signatures nobody could guess. It does
not hide a small document someone could guess and hash, such as a yes or a no. Content like that
is kept private by naming a record that contains it, not the content itself.

This hides whole records. Showing part of one record while the rest stays hidden is a different
problem and is not solved here.

## Run record

A file of entries, one per line, append-only. Each entry has `run`, `seq`, `prev`, `at` (UTC),
`by`, `kind` and `body`.

### Core kinds

A kind is core only if a generic verifier or a generic harness must act differently because of
it. These are all of them.

| kind | body | meaning |
|---|---|---|
| `opened` | `order`, `recipe` | the run began, on these exact documents |
| `entered`, `left` | `stage` | a stage began or ended |
| `stopped` | `reason`, `resumable` | the run stopped, and whether another invocation may continue it |
| `claimed`, `released` | `seat` | an identity took a seat, or gave it up. A seat is claimed before anything is done in it: making, reviewing and deciding alike |
| `submitted` | `seat`, `stage`, `content`, `parts`, `inputs` | work was handed in, named by the hash of its bytes; `parts` names the submissions a whole is made of; `inputs` names what it rested on |
| `reviewed` | `seat`, `submission`, `outcome`, `findings` | a review of that exact `submitted` entry |
| `accepted` | `submission`, `reason` | a named identity accepted that exact submission |
| `asked` | `question`, `to` | a question was put |
| `answered` | `ask`, `answer` | the answer to that exact `asked` entry |
| `chose` | `gate`, `choice` | which choice was taken at a gate |
| `withdrew` | `entry`, `reason` | an earlier entry is taken back, by the identity that made it or one the recipe lets decide |
| `witnessed` | `head`, `how`, `where` | another identity saw this head: `cosigned` here, or `published` outside the keeper's control |
| `vouched` | `identity`, `key`, `seat`, `for`, `until` | the signer vouches that this key is this identity's and admits it to this run: to a `seat` if one is named, `for` a qualification if one is named, `until` a time if one is given |

### Who may write to a record

The record itself says who may write to it. Nothing outside it is asked.

- **The keeper.** The identity whose key signed `opened` keeps the run. A record has exactly one
  `opened`, and it is the first entry. It names the order and the recipe, and copies from the
  recipe the seats that may decide, in `decides`, so the record alone says who besides the keeper
  may vouch. Every entry names the same run as the first.
- **A vouch admits a key.** A `vouched` entry by the keeper names an identity and its key. With a
  `seat`, that key may claim that seat. Without one, the key may write entries that need no seat
  (ask, answer, witness, a use case's own kinds) and may claim nothing. A seat that the recipe lets
  `decide`, once claimed, may also vouch. Nobody else may.
- **Every entry after the first** is by the keeper, or by a key with an earlier vouch in this
  record that still holds. An entry by any other key is refused.
- **A claim counts** only if the claimant is the keeper, or a vouch that still holds names the
  claimant's key and that seat. Everything done from the seat rests on the claim: an entry that
  names a seat its signer has not claimed is refused. A claim rests on the vouches that named the
  key and the seat when it was made, and stands while any one of them still holds. When none
  does, the claim is over: a later vouch does not revive it, and the key claims again, the new
  claim taking the old one's place.
- **A vouch stops holding** when it is withdrawn, or for entries timed after its `until`. The
  keeper may withdraw any vouch; anyone else only a vouch they issued, and a withdrawal by anyone
  else is refused. Withdrawal is the ordinary `withdrew` entry naming the vouch. From then on,
  and likewise once a vouch has lapsed, the key may claim nothing under it and may not act from a
  seat it claimed under it. Work already on the record stays, with the withdrawal reported beside
  it. A withdrawal is not itself undone: the key is vouched for again. A vouch that `replaces`
  another withdraws the old one, under the same limit on who may.
- **A vouch outlives its issuer's seat.** What a deciding seat vouched still holds after that seat
  is given up or its own vouch ends, until someone withdraws it. But a deciding seat may not vouch
  for its own key, so it cannot outlast the limit it was given.
- **One name may have more than one key** vouched; each key stands by itself.
- **Keys are compared as bytes.** `key` in a vouch is spelled as `sig.key` is: base64url with no
  padding.
- **Time does not go backwards.** An entry whose `at` is earlier than that of the entry it follows
  is refused. `at` is still only the signer's claim, but a lapsed key cannot now write an earlier
  time without every entry after its vouch also being wrong.
- **Writing follows the same rule as reading.** Before appending, a writer verifies the record to
  its head and checks that its own key is admitted. Nobody creates a record they were not handed:
  only the keeper writes `opened`. A writer sets `at` to its clock, or to the head's time if its
  clock is behind, so a clock that runs ahead elsewhere never makes an honest entry refused.
- **The trust file does not enter into this.** It says whose key the keeper's is. Who the keeper
  admitted is read from the record. A trust file that gives a different key for a name the record
  vouches is a disagreement, and a verifier refuses the run and says so.

Because a vouch sits in the run's own chain, it cannot be lifted into another run. And a verifier
then needs to be told only whose key the keeper's is: every other key is introduced by the record.

`fixtures/refused/` holds sixteen short runs, each rightly signed and each breaking one of these
rules, with the entry and the reason a verifier must give. `fixtures/admitted/` holds four that
look doubtful and must be admitted whole.

### Open kinds

Any other kind belongs to a use case. The entry names it in `use`, beside a plain `kind`, exactly
as a stage does. The core chains and signs it like any entry and reads nothing in it. An entry
with no `use` and a kind not in the table is an error.

**An open kind can never change what a core kind means.** A use case cannot revoke an acceptance,
replace a submission or stand in for a review through a kind of its own. Otherwise a verifier that
skips kinds it does not know would reach a different verdict from one that knows them.

Adding a core kind is a new version of the format, because an older reader refuses a core kind it
does not know. Open kinds never need one. That is the reason the core list is short.

### Corrections

Nothing in the record ever changes. A correction is a new entry of the same kind that names what
it `replaces`. A verifier has one rule: an entry that has been withdrawn or replaced no longer
counts, and a review or acceptance bound to it goes with it, since each names one exact id.

### What a result rested on

`inputs` is read by the core, unlike `evidence`. It lists what the work rested on: content ids, or
ids of entries in this or another record. The core reads two relations only, because a verifier
acts on them: `replaces` (the old one stops counting) and `parts` or `inputs` (this depends on
those). Each cited id may also carry a relation word in `as` and an `amount`; those mean what the
use case says and the core does not read them. An amount is a decimal string with a unit and,
where it is a measurement, an uncertainty. Two readings that disagree both stay on the record.

When an input is withdrawn or replaced, a verifier reports every entry that rests on it, at any
depth, and names the path. It does not decide for the reader: a replaced input is often a
correction that changes nothing further down, and a verifier cannot know. Whether a result that
rests on it still counts is the call of whoever relies on that result, made with the report in
hand. Direct bindings are different: a review or acceptance of a withdrawn submission goes with
it, because each names that one exact id. This is how one wrong measurement is traced to every
result built on it.

### Accepting over a return

A submission whose latest review returned it may still be accepted, by whoever may decide. The
acceptance must then carry a `reason`, and a verifier reports it as accepted over a return.

Time passing is not an entry. Nobody signs it. A verifier works out that something expired from
`at` and the stated limit.

A review or an acceptance names one submission by id. It never counts for a later one.

Any entry may carry `evidence`: a list of `kind` and `content` id, for how the work was done. The
core carries it and never reads it. What a kind means is the use case's to say.

Every entry signs `prev`, so a later entry by a different identity is a co-signature of the head it
saw. `witnessed` is for a witness with no other part in the run, or for publishing the head outside.

## Trust file

Brought by whoever checks a run, never part of it. `accepts` lists which key is taken for which
identity, optionally only for some `seats`, only between `from` and `until`, or `revoked`.
`vouchers` lists the identities whose word the verifier takes for a qualification (`for` on a
`vouched` entry). It does not limit who a record admits: that is read from the record, under "Who
may write to a record". The core is not a registry: where a verifier gets this file is its own business.

## Proof

For an entry:

1. Take the entry without `id` and `sig`. Its canonical bytes are what is hashed and signed.
2. `id` is `sha256:` and the hex SHA-256 of those bytes.
3. `sig.value` is the Ed25519 signature of those bytes by the key in `sig.key`. Both are base64url
   without padding.
4. `prev` is the `id` of the entry before. The first entry has `seq` 0 and `prev` null.

To check that the chain holds: recompute each `id`, check each `prev`, check each signature, and
check that the `opened` entry names the order and recipe in hand. The files alone are enough.

That shows the record was not altered. It does not show whose the keys are: the key in `sig.key`
says only which key signed, and must be compared with the identity's key from a source the
verifier trusts. See [trust](parts/trust.md). Binding a name to a key is not settled.
