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
| `weights` | `lora-safetensors`, `lora-gguf`, or the maker's own name | an adapter for one base model, with `fits` naming that model. What is handed in is a finished, examined snapshot, not each training step |
| anything else | the use case's own name | kept and indexed the same way, opened only by doers that know the form |

Two rules keep one harness from locking out another:

1. **Weights name their writing where a shareable written form exists.** A `weights` item names
   in `written` the kept written items it was trained from. A doer that cannot load the adapter
   reads those, and a new base model is trained from them. Where what it was learned from is
   private and no shareable written form exists, the weights serve only the doers they fit and
   cannot stand in for a doer they do not fit.
2. **Nothing that counts lives only inside a harness.** A harness may keep whatever it likes
   privately. It is not on the shelf, so it is not cited, not reviewed, and not counted as known.

## Both ways, without knowing the harness

Whoever runs the work does not write code for each harness, and does not need to know which one
is in the seat. There are three common ways in, and a harness uses whichever it already speaks:

1. **Files in the place.** Before a sitting the place holds `AGENTS.md` (the standing
   instructions for the seat), `.agents/skills/<name>/SKILL.md` for each skill the order names,
   and `.agents/lessons/` for written items. Nothing else from the shelf is put there. After the
   sitting, what was added or changed in those folders is handed in to the doer's own compartment
   as a candidate, with the run it came from in `inputs`.
2. **Commands.** Anything that can run a command can ask what to do, hand in, and list, fetch and
   put shelf items.
3. **Tools.** The same operations offered as a tool server (MCP), for a harness that takes tools.

A harness that reads these needs nothing written for it. One that keeps skills somewhere else
says so in its own declaration, as data (a link from its folder to the common one; how to register
the tool server). That declaration is the harness's side to write. The incentive to read the
common forms directly is plain: less to declare, and everything on the shelf at once.

Two limits:

- **Nothing is taken from a harness's own store.** Only the place's common folders are gathered.
  A doer that keeps its own state hands in what it chooses to, itself. For a doer that learns,
  sharing what it learned is its own act.
- **What was learned from private material** may have no shareable written form. Then the
  weights serve only the doers they fit.

## Rules a verifier holds to

- **`replaces` takes effect on acceptance.** A candidate that names an accepted item does not
  displace it. The accepted item stands until the new one is accepted.
- **The one who hands in does not accept.** As a deciding seat may not vouch for itself. The
  exception is a compartment opened for a sole keeper, which says so in its opening entry.
- **What the boundary rests on.** Where the store is a plain folder, a doer that can read the
  disk can read every compartment. The boundary holds only for doers that reach the shelf through
  the commands or the tool server, from a place that does not contain the store.

## One rule for every kind, weights included

The shelf does not know what a skill or an adapter is. Every kept item is the same four things:
bytes under an id, a `form` naming how to read them, `fits` saying what can use them, and
`written` naming a form anyone can read. So a new kind of thing needs no change here.

- **Laid out the same way.** Each named item is placed at `.agents/<kind>/<name>/` with a small
  card beside it (`item.json`: its id, form, fits, written, about). Skills land in
  `.agents/skills/`, weights in `.agents/weights/`, and a kind nobody has thought of yet in its
  own folder. Large files are linked from the content store, not copied.
- **Fitting is matching, not knowledge.** `fits` is open: any keys (`model`, `weights`, `harness`,
  a tokenizer, a rank, a use case's own). A doer's declaration has `takes`, with the same keys. An
  item is laid out for a doer when every key in `fits` equals the doer's. No key is understood by
  the shelf.
- **When it does not fit**, the items in `written` are laid out in its place, and the card says
  so. A doer is never handed bytes it cannot use, and never left with nothing.
- **Loading is the doer's.** The shelf puts the file where it can be found and says what it is.
  Attaching an adapter to a model is done by whatever serves that model.

Support grows by doers declaring what they take, not by the shelf learning new forms.

## Recall: the same ask finds what was kept

Keeping is worth nothing if the next piece of work does not find it. Recall is a step, done the
same way every time, before a seat is taken:

- **What it asks with.** The recipe (by id, and by name for earlier versions of it), what the
  order is about (`subjects` on the order and on `keeps`: a repository, a product, a component,
  a customer, any words the use case chooses), the seat, and what the doer takes.
- **Where it looks.** The compartments the doer is admitted to, nearest first: its own, the
  repository's, the team's, the organisation's. A nearer item of the same name stands in front of
  a wider one.
- **By place as well.** A kept item may carry `anchors`, the places it is about (a repository, a
  path, a symbol, a section), and an order may say `where` the work is. An item anchored at or
  above where the work is applies, the nearest first.
- **What it returns.** Accepted items, not withdrawn, newest of each name, whose recipe or
  subjects match. No guessing: an item comes back because something it declared matches
  something the order declared.
- **It is recorded.** What recall chose is written on the run's record before the seat starts, so
  a replay lays out the same things, and a reader can see what the doer was given.
- **Similar finds are offers.** An implementer may also offer items that are merely close, by
  any measure. They are marked as offered, with how close, and are recorded apart from what was
  laid out. The measure and its index are outside the format and can be rebuilt; nothing signed
  depends on them.
- **Finding more is allowed and is the doer's.** A doer may search the shelf for anything else it
  is admitted to, and names what it used in `inputs`.

A doer that works across many projects has its own compartment, which goes where its key goes. So
what it learned in one project is recalled in the next when the ask matches, and what belongs to
a project stays in that project's compartment.

## Past results

What a run produced is kept the same way as what it learned, so progress can be seen and later
work can learn from earlier work.

- **A history.** Every accepted result is already on its run's record under an id. Handing it in
  to a compartment with `kind: result` puts it on the shelf, with `inputs` naming the run, so its
  score, cost, means and standing come with it. The history of a recipe is its results in order.
- **A best of.** A result a reviewer marks as an example is handed in with `kind: example`. A
  newer one `replaces` it. So "the best we have made of this" is always one lookup, and the chain
  behind it is how it got better.
- **Pairs.** From a contest or from a person's correction: the better, the worse and the reasons,
  as `kind: pair`. These are what a skill is written from and what weights are trained from
  (distilling), and each names the records it came from.
- **A result is not laid out unless an order names it.** A doer shown last time's page will copy
  it. A recipe that wants the example seen says so, for the seats it chooses; the usual choice is
  the reviewer and not the maker.
- **It stays in its compartment.** A result built on someone's records is held only where those
  records may be. What goes wider is what was distilled from it, once reviewed.

Where people read finished work (a document library, a site, a mailbox) is a delivery, not the
shelf. The shelf is underneath, for the doers.

## Where it is kept

Every item is named by the hash of its bytes, so where the bytes sit does not matter and can
differ by size and by who may see them. Three places cover it:

- **The repository**, for what is about that repository's work: skills and written items in their
  own form under `.agents/`, checked in and reviewed like any change.
- **A shared store**, for what is large or belongs to more than one repository: weights, and the
  compartments' records. Anything that stores bytes by hash will do: a directory, an object
  store, a container registry (which already is one, and which most organisations run).
- **A person's own folder**, in the same layout, for candidates and working notes.

**A checked-in card stands for bytes kept elsewhere.** For anything too large to check in, the
repository holds only its card (`.agents/<kind>/<name>/item.json`, with the id). So a commit
pins the whole state a doer works from, weights included: a change to the weights is a change to
one id in a reviewed file, and checking out an old commit names exactly the weights that went
with it. Laying out fetches the bytes for any card that has none beside it, and checks them
against the id.

So what the doers know follows the commits. A branch carries its own skills and weights. A revert
puts them back. A worse result can be traced to the commit where one changed. It is like a
submodule pin, except that it names content and not a location, and moves one item at a time.

A commit does not pin whether a thing is still trusted: something withdrawn later is still named
by old commits, and the verifier reports it.

## What this does not settle

Ranking among many matches, and search by meaning (recall by declared match is in; anything cleverer is the implementer's). How large weights
are moved and stored. Whether a withdrawn lesson's weights are withdrawn or flagged. Encryption of
a compartment's content at rest, and sharing one item with an outsider without admitting them.

Left open, with what the first implementation did:

- **What makes two asks the same.** Same recipe, subjects and fill, except blanks the order lists
  in `period` (not in the schema).
- **Which seats are shown an earlier result.** `may.sees` on a seat (not in the schema); seats
  that make are told only that an earlier run exists, its outcome and what was open.
- **Which tools a seat is offered.** `may.tools` (not in the schema).
- **What an order starts from.** `starts_from` on the order, as a benchmark task has.
- **A kept result's `fill`.** Carried beside `keeps`; not in the schema.
- **A card's `id`**: the content's. **A single file's name** in `keeps`: its name on disk. **A
  folder's listing**: a canonical document of paths and ids. **Folder names under `.agents/`**:
  plural for skills and lessons, the kind as written otherwise.
- **Who signs gathered items**: the program that gathered them, naming the doer.
- **`commit` in an anchor** is not compared when matching places.
- **A near-duplicate and a stale flag** are separate signed entries beside the item, since `keeps`
  takes no other keys.
- **Within a benchmark**, runs are not told of each other, and scorers and judges are told of no
  other run.
- **An item promoted to a wider compartment** has an id in each; a listing shows it once, under
  the nearest.
