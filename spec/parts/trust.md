# Trust (open)

What a verified signature does and does not prove. Anything about models, datasets, enclaves or tiers of
trust belongs to the use case that needs it, never here. No format here is settled.

## A signature alone proves little

The key inside a signature says only which key signed. A verifier must get the identity's key from
somewhere it trusts and compare. A verifier that trusts the key in the signature defeats the proof.

So checking a run has two halves:

1. **The chain holds.** Ids, links and signatures, as in [the formats](../formats.md). Anyone can
   do this with the files alone.
2. **The keys are whose they claim to be.** This needs a source of keys outside the run record.

## What is already attestation

A review, an answer, a choice at a gate and an acceptance are each a signed claim by one identity
about one exact id. That is attestation, and it is the run record. Nothing below is a second
mechanism: every addition is an entry in the same record, signed and chained like the rest.

## What a signed chain cannot show, and what is added for each (proposed)

Three additions. Their shapes are in the schema and in [the fixture](../../fixtures/question);
one implementation has produced them. Each becomes settled when a second reproduces it.

**1. That this is the only chain.** Whoever holds the keys can write the whole record again and
sign it. So another identity says what it saw:

- Inside a record, witnessing is already free. Every entry signs `prev`, so a later entry by a
  different identity is a cosignature of the head it saw: a reviewer's entry witnesses everything
  before it. Rewriting history then needs the key of every later signer, and a verifier can say how
  many distinct identities have signed over a given entry.
- A `witnessed` entry is therefore for a witness with no other part in the run, or for publishing
  the head outside. It names the `head` (the id of the last entry the witness read) and `how`:
  `cosigned`, when the witness is itself an identity with a key and this entry is its signature
  over that head; or `published`, when the head id was put somewhere the keeper does not control,
  with `where` naming it.
- The two carry different weight and the entry says which it is. A cosignature fixes that the
  witness saw this head by this time. A publication is chosen by the keeper, who may publish late
  or not at all.
- A verifier checks the witness's signature, the signature on the head it names, and that the
  head is an entry of this chain. Two valid signatures with no binding between them show nothing.

**2. That the work was done the way the record says.** Inputs and outputs are named by the hash
of their bytes; a `submitted` entry already does this for what was handed in, and what was read
should be named the same way. That shows what went in and what came out. It does not show that
the stated model, code or machine produced it: that stays the doer's claim unless a device says
so. For that, any entry may carry `evidence`: a list of attachments, each a `kind` chosen by the
use case or platform and the `content` hash of its bytes. The core carries them and never reads
them. A verifier states which it had: content pinned, or content pinned and device evidence it
accepted.

**3. Whose key it is.** The core is not a registry. The verifier brings a **trust file**: for each
identity or seat, the keys it accepts and from when; and which identities it lets vouch for
others. A vouch is an entry like any other (`vouched`: the identity, its key, by whom). Rooms,
code hosts and directories can be sources for a trust file; none is required. Where a trust file
came from, and whether that can be checked, is the verifier's to settle; the core carries bytes
and ids.

**A check is itself a record.** It is not a core kind, since nothing in the core acts on it: a
verifier writes it as an open kind of its own (the fixture uses `use: verify`, `kind: checked`).
It names the `head` that was checked, the
`trust` file by the hash of its bytes and the result (`holds` or `broken`), signed by whoever checked. It has no special standing: it
is cited or not, like any entry. Without it, an acceptance that leans on a check rests on a claim
nobody can quote.

## What a verifier can say

| It had | It can say | It cannot say |
|---|---|---|
| the files alone | the record was not altered since it was signed | who signed, or that no other record exists |
| and a trust file | which identities signed | that the signer told the truth |
| and a witness it trusts | this head existed by then, as seen by someone else | what happened before the first witness |
| and device evidence it accepts | the work ran where the evidence says | what the device cannot see |

A record never states its own level. A verifier states what it had.

## A protected author

The record attributes acts to keys, never to names. Someone who must not be named, such as a
person reporting a hazard, signs with a key that a voucher the verifier trusts has vouched for
without naming them. The act is still attributable to someone accountable; the name stays with the
voucher.

## The time of an act

`at` is the signer's claim. Nothing in the record proves it. A witness bounds it from one side:
the entry existed no later than the witness saw it.

## Who may write to a record

Settled in the formats ("Who may write to a record"): the keeper is whoever signed `opened`, every
other key is admitted by a `vouched` entry in the same chain, and a claim counts only under a
vouch naming that seat. So for admission a trust file names the keeper and no more. Its `vouchers` concern
qualifications only.
What this does not give: that the keeper is who they say. That is still the reader's to know.

## Keys over time

- **Superseded** is routine rotation. What the old key signed before it was replaced still counts.
- **Revoked** means compromised. Everything the key signed is suspect, whenever it was signed.
- A verifier checks revoked first, then superseded.

## Replay

- **audience**: who the record is for. A record made for one reader is refused by another.
- **nonce**: bytes the verifier hands out before the work starts, carried in what is signed, so a
  record cannot be one of many attempts picked after the fact.
- A time alone gives order, not freshness.

## What proof cannot do

It shows the record was not altered and who signed it. It does not show the work was good, that
the inputs were honest, or that a signer with only self-attestation told the truth. Review by an
identity other than the author, and acceptance by a named person, are what the run record offers
for that.

## Not settled

Whether a witness may sit outside the run as its own record; how a nonce from the verifier is carried.
