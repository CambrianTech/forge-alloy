# Objects (proposed)

How a physical thing takes part in a record: a bale, a part, a sample, a package. A hash names
bytes. A thing has no hash.

## The shape

1. **The thing enters the record as a submission.** Its content is a description: what it is, and
   whatever lets someone holding it compare the thing in hand with the thing recorded (a weight,
   dimensions, a photograph by hash). What a description holds is the use case's to say.
2. **The thing's name is the id of that entry.** Everything later cites it like any other id: as
   an input, as a part, in a handover, in an analysis. No second kind of reference is needed.
3. **The tag on the thing carries that id.** As a plain string:

   ```
   forge-alloy:sha256:<64 hex digits>
   ```

   optionally followed by `@` and where the record can be fetched. It is short enough for a QR
   code, a label or an engraving. Whoever reads it fetches the record, recomputes the id and walks
   the chain, with nothing installed.

## What the tag proves

The tag proves the record. It does not prove it is on the right thing: a code can be copied onto
another object. That binding is always the signed claim of the identity that applied the tag, and
the description is what lets a holder check it.

A stronger binding, such as a sealed tag or one with its own key, is evidence the use case
attaches. The core does not read it.

## What follows

- **A thing that is made from others** names them in `inputs` or `parts`. A blend names the lots
  that went into it; a cut part names the stock.
- **A thing that stops existing** (melted, consumed, destroyed) is simply never cited as present
  again. What was made from it names it as an input.
- **A handover** is two entries that name the thing and each other: one from whoever gave it, one
  from whoever took it. A missing or differing second entry is the dispute, on the record.
- **A hidden or sealed thing** needs nothing more: the id commits now and the bytes are shown
  later.

## Not settled

Amounts and relation words on parts and inputs (made of, split from, sample of, variant of), so a
verifier can be told what went in and what came out. How a tag is retired or replaced when it is
damaged.
