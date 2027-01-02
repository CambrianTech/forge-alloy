# The shelf: shared state that compounds (proposed)

Every harness keeps things its own way: skill folders, memory files, adapters, caches. Left there,
what one learns is lost to the others, and lost altogether when the harness is swapped. The shelf
is the shared place for what should outlast any one of them. It does not replace how a harness
works. It sits beside it and moves things both ways.

## One idea: a compartment is a run

A compartment is a long-lived run. Nothing new is needed to say what is on a shelf, who may put
things there or who may read them:

- **Its keeper opened it** and vouches for who may hand things in and who may review them.
- **Putting something on the shelf is handing it in.** A `submitted` entry with `keeps` saying
  what it is, and `inputs` naming what it was learned from.
- **It counts once it is accepted**, by a seat the compartment's recipe names. Until then it is a
  note.
- **Taking something off is a withdrawal**, and everything that named it is reported.
- **A newer version `replaces` the older.**

So the list of what a compartment holds is read from its record, by anyone, with the same
verifier as any other run. The bytes sit in a content store beside it, each under its id.

```
shelf/
  content/sha256/<id>          every file or listing, by the hash of its bytes
  <compartment>/run.jsonl      who is admitted, what was handed in, reviewed, accepted, withdrawn
```

## Compartments

A compartment is a boundary: a person, a team, a project, a company, a customer, the public.
Each has its own keeper and its own members, so what is in one is not seen from another unless
it is put there.

- **Moving up is handing in again.** A lesson that proved itself in a person's compartment is
  submitted to the team's, naming the original accepted entry in `inputs`. It is reviewed there by
  that compartment's reviewers. Nothing is promoted by copying.
- **Reading across is naming.** A recipe lists what it uses in `references` by id. A doer is
  given those and no more.
- **What was learned on someone's data stays with the compartment that may hold that data.** A
  generic method can go up to a wider compartment. What it was learned from cannot follow unless
  that compartment may hold it too (see resources).

## What goes on it, and in what form

The shelf does not invent file formats. It keeps things in the forms already in wide use, so a
harness that reads one today reads it from the shelf with nothing changed.

| `kind` | `form` (reserved names) | What it is |
|---|---|---|
| `skill` | `agent-skill` | a folder with a `SKILL.md`: a name, when to use it, and the instructions; other files beside it |
| `lesson`, `method`, `understanding` | `markdown` | plain writing, one subject to a file |
| `weights` | `lora-safetensors`, `lora-gguf` | an adapter for one base model, with `fits` naming that model |
| anything else | the use case's own name | kept and indexed the same way, opened only by doers that know the form |

Two rules keep one harness from locking out another:

1. **Weights come with their writing.** A `weights` item names in `written` the kept written
   items it was trained from. A doer that cannot load the adapter reads those. A new base model
   is trained from them. The writing is what is owned; the weights are a fast copy of it for one
   model.
2. **Nothing that counts lives only inside a harness.** A harness may keep whatever it likes
   privately. It is not on the shelf, so it is not cited, not reviewed, and not counted as known.

## Both ways, with the harness left alone

A doer's declaration says where its harness already looks (`keeps_in`): the skills folder it
reads, where it loads adapters from.

- **Laying out.** Before a sitting, what the order's references name is placed there in the
  harness's own form, and nothing else from the shelf is. The harness works as it always does.
- **Gathering.** After the sitting, what the harness wrote or changed there is handed in to the
  doer's own compartment as a candidate, with the run it came from in `inputs`. Nothing is put on
  a wider shelf without review.

A harness with its own store can do both itself and skip the folder: read the compartment's
record, fetch by id, and hand in with the same entries. Either way, what it learned compounds for
everyone admitted to the compartment, on any harness, and what others learned is there for it.

## What this does not settle

Finding the right thing among many (search and ranking are outside the format). How large weights
are moved and stored. Whether a withdrawn lesson's weights are withdrawn or flagged. Encryption of
a compartment's content at rest, and sharing one item with an outsider without admitting them.
