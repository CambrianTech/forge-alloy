# Trust (open)

What a verified signature does and does not prove. Carried over from the project's earlier
attestation design, with the use-case detail removed. No format here is settled.

## A signature alone proves little

The key inside a signature says only which key signed. A verifier must get the identity's key from
somewhere it trusts and compare. A verifier that trusts the key in the signature defeats the proof.

So checking a run has two halves:

1. **The chain holds.** Ids, links and signatures, as in [the formats](../formats.md). Anyone can
   do this with the files alone.
2. **The keys are whose they claim to be.** This needs a source of keys outside the run record.

## Levels

| Level | What it shows | What it does not |
|---|---|---|
| **self-attested** | Nothing was changed by accident, and who claims to have done what. | A dishonest signer. It can sign anything. |
| **verified** | A third party vouches for the signer. | Anything, unless you trust that third party. |
| **hardware-bound** | The key is held by hardware and the work ran where it says. | What the hardware itself cannot see. |

A record states its level. It is never assumed.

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

Where keys are published, who may register one, and how an identity part binds a name to a key.
