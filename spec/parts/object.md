# Objects (proposed)

How a physical thing takes part in a record: a bale, a part, a sample, a package. A hash names
bytes. A thing has no hash.

## The shape

1. **The thing enters the record as a submission.** Its content is a description: what it is, and
   whatever lets someone holding it compare the thing in hand with the thing recorded (a weight,
   dimensions, a photograph by hash). What a description holds is the use case's to say.
2. **The thing's name is the id of that entry.** Everything later cites it like any other id: as
   an input, as a part, in a handover, in an analysis. No second kind of reference is needed.
3. **The tag on the thing carries that id.** As a URI with its own scheme and the whole id:

   ```
   forge-alloy:sha256:<64 hex digits>
   ```

   optionally followed by `?at=` and a place the record may be fetched from. The place is a hint
   and is never trusted: whoever reads the tag recomputes the id from what they fetched. The
   string is short enough for a QR code, a label or an engraving, and needs nothing installed.
4. **Whoever applies the tag says so on the record.** An entry of the use case's own kind, signed
   by them, naming the thing's id, with evidence such as a photograph by hash. Without that entry
   nobody is answerable for the tag being on the right thing.

## What the tag proves

The tag proves the record. It does not prove it is on the right thing: a code can be copied onto
another object. That binding is always the signed claim of the identity that applied the tag, and
the description is what lets a holder check it.

The number of tags proves nothing either. One thing may carry the tags of several records, and one
record may be printed on many tags.

A stronger binding, such as a sealed tag or one with its own key, is evidence the use case
attaches. The core does not read it.

## What follows

- **A thing that is made from others** names them in `inputs` or `parts`. A blend names the lots
  that went into it; a cut part names the stock. Each may carry a relation word (`made-of`,
  `split-from`, `sample-of`, `variant-of`) and an amount with its unit and uncertainty. The core
  reads only the ids. Whether what went in equals what came out is the use case's arithmetic.
- **A thing that stops existing** (melted, consumed, destroyed) is simply never cited as present
  again. What was made from it names it as an input.
- **A handover** is two entries that name the thing and each other: one from whoever gave it, one
  from whoever took it. A missing or differing second entry is the dispute, on the record.
- **A hidden or sealed thing** needs nothing more: the id commits now and the bytes are shown
  later.

## Not settled

How a tag is retired or replaced when it is damaged. A shared list of relation words, if use
cases turn out to need the same ones.
