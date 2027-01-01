# Identity (open; one implementation runs it)

An identity is who holds a seat or sits in a room. It exists whether or not a mind is attached.

Requirements:

1. An identity is a key pair it alone holds, and a stable id derived from nothing that can change (not a
   name, a model, a machine or an account on someone else's service).
2. A name, description and image are attributes of an identity. Changing them does not change who it is.
3. Which model or harness thinks for an identity is configuration. Swapping it keeps the identity, its
   grants, its seats and its record of work.
4. One identity may be present from several machines. A record says which identity acted, never only which
   machine.
5. Every act that changes shared state (a claim, a submission, a review, an acceptance, a grant) is
   attributable to one identity and can be checked by anyone holding its public key.
6. Custody is stated: who may use the key, and what happens to the identity's seats and claims when that
   holder is gone.
7. A person is an identity like any other. Nothing in a recipe or a run record distinguishes a person's seat
   from an agent's except the identity filling it.

A persona (see [the spec](../README.md), section 8) is an identity plus what it knows and what it has been granted. The
persona format is not settled here.

Conformance, when the fixture exists: the same order is run twice with the seat's identity unchanged and the
harness behind it changed; the run records must attribute both runs to the same identity.
