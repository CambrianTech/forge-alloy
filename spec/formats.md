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

- A **seat** has `does` (any of `make`, `inquire`, `review`, `attack`), and may have a `brief`,
  `required`, `most`, `prefers`, what it `may` touch (paths, sources, commands) and what it may
  `never` do. `never` is a lock: the harness or a hook enforces it, not the brief.
- A **stage** is a name, or an entry with a `kind`: `step` (fixed, no mind), `work` (done by
  `seats`) or `gate` (someone chooses among `choices`). `rounds` caps how often work may be sent
  back. `when` and `next` say in plain language when the stage applies and where work goes next.

## Order

One request. Names a `recipe`, may pin it by `recipe_id`, and gives `fill` for its blanks, the
`reader` and `budgets`.

## Run record

A file of entries, one per line, append-only. Each entry has `run`, `seq`, `prev`, `at` (UTC),
`by`, `kind` and `body`.

| kind | body | meaning |
|---|---|---|
| `opened` | `order`, `recipe` | the run began, on these exact documents |
| `entered`, `left` | `stage` | a stage began or ended |
| `submitted` | `seat`, `stage`, `content` | work was handed in, named by the hash of its bytes |
| `reviewed` | `seat`, `submission`, `outcome`, `findings` | a review of that exact `submitted` entry |
| `asked` | `question`, `to` | a question was put |
| `answered` | `ask`, `answer` | the answer to that exact `asked` entry |
| `chose` | `gate`, `choice` | which choice was taken at a gate |
| `accepted` | `submission` | a named identity accepted that exact submission |
| `stopped` | `reason`, `resumable` | the run stopped, and whether another invocation may continue it |
| `witnessed` | `head`, `how`, `where` | another identity saw this head: `cosigned` here, or `published` outside the keeper's control |
| `vouched` | `identity`, `key` | the signer vouches that this key is this identity's |
| `checked` | `head`, `trust`, `result` | a verifier checked the run up to `head` against a trust file, and it `holds` or is `broken` |

A review or an acceptance names one submission by id. It never counts for a later one.

Any entry may carry `evidence`: a list of `kind` and `content` id, for how the work was done. The
core carries it and never reads it. What a kind means is the use case's to say.

Every entry signs `prev`, so a later entry by a different identity is a co-signature of the head it
saw. `witnessed` is for a witness with no other part in the run, or for publishing the head outside.

## Trust file

Brought by whoever checks a run, never part of it. `accepts` lists which key is taken for which
identity, optionally only for some `seats`, only between `from` and `until`, or `revoked`.
`vouchers` lists the identities whose `vouched` entries the verifier will accept. The core is not a
registry: where a verifier gets this file is its own business.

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
