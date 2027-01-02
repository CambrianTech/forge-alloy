# The factory (proposed)

A recipe says how one kind of work is done. A factory says everything a group of doers runs from:
which recipes, what can fill their seats, where the work runs, what may be reached, what starts
work, how it is graded, and how a change is tried before it is made.

It is one document, `"is": "factory"`, kept under version control. A person or an agent changes
any part of it the same way, by a reviewed change, and the history is the rollback.

```
factory        the name, and the recipes it runs, pinned by id
sources        what may be reached; a secret is a name, never a value
places         where work runs, and how it is made ready so every run starts the same
doers          what can fill a seat: harness, version, model, weights, place, what it may touch, what it knows
defaults       the doer, place and scorer used where nothing else is said
triggers       what starts work without a person asking
scorers        how finished work is graded
benchmarks     the same tasks under different arrangements
imports        parts taken from another factory, pinned by id
```

A large factory may keep these in separate files. Its identity is the one document with
everything in it.

## Doers and places

A doer is declared once: its means (the same fields a claim states in `with`), the place it runs
in, what it may touch, what it must never do, and what it starts out knowing, as references to
kept knowledge. When a doer claims a seat, its claim states these means. A recipe says what a
seat needs; the factory says what is there to fill it. Neither names the other, so the same
recipe runs in a factory of terminal agents, of local models, of people, or of all three.

A doer lists what it `can` do beyond the ordinary: see an image, keep its own key, remember across
runs, hold several seats at once. A seat lists what it `needs`. The factory seats a doer only
where every need is met, so each harness does what it is best at and none is run where it would
fall short.

A place is where the work happens: a sandbox, a machine, a laboratory bench. It says what it has
and how it is made ready.

## Triggers

A trigger opens an order. It never does the work. Three things can fire one:

| On | Example |
|---|---|
| an event from a source | an item labelled ready in a tracker; a delivery arriving |
| a schedule | every morning; the first of the month |
| an entry on a run record | a finding against an accepted result opens a new order under the old one |

The third is how a factory reacts to its own work, and how one order leads to another without
anyone writing that into either recipe.

## Scorers

A scorer grades finished work against a stated rubric: labels, a score for each, and the score
that passes. It is filled by a doer other than the one that made the work. Its verdict is a
`reviewed` entry by a measuring seat, so a score is on the record with who gave it and with what.
A scorer grades; it does not accept. Acceptance stays with a named seat.

## Benchmarks

A benchmark is a set of tasks, each with a pinned starting point and a stated success, run under
several arrangements. An arrangement says which doer fills which seat, and may name a different
version of the recipe. Everything else is held the same.

```yaml
benchmarks:
  late-orders:
    arrangements:
      - {name: first-makes,  seats: {analyst: first,  reviewer: second}}
      - {name: second-makes, seats: {analyst: second, reviewer: first}}
      - {name: third-makes,  seats: {analyst: third,  reviewer: first}}
    tasks:
      - {task: late-share-15-dec, recipe: question, fill: {...},
         starts_from: ["sha256:..."], success: "says 87 of 1,204, 7.2%"}
    scorers: [answered-as-asked]
    repeats: 3
```

Running it opens one order for each task, arrangement and repeat. Each leaves a run record. The
comparison is read from the records: did it reach acceptance, in how many rounds, what was
returned, what it cost, how it scored. Nothing is run by hand and nothing is compared from notes.

This is how a change to the factory is tried: a new model, another harness, a reworded brief, a
stage added to a recipe. It is also the conformance test for a harness: one that cannot take the
tasks to a record that verifies does not implement the format.

## Contests

A benchmark can set its arrangements against each other, not only against a rubric.

- **Everyone takes the same task** from the same starting point. That is the benchmark as above.
- **A comparing scorer ranks the results.** A scorer marked `compares` is shown every
  arrangement's work on a task side by side, with nothing saying which is whose, and puts them in
  order. Its verdict is the result of a judging order whose `inputs` are the submissions it
  compared, each named by id. Which label stood for which arrangement is handed in beside the
  verdict and opened only after it is signed. What can be checked afterwards is that the labels
  were fixed before the verdict and not changed. That the judge could not tell whose work was
  whose is not proved by this: the judging order names the submissions by id, and an id can be
  looked up in a contestant's run. Blindness rests on the judge not looking, unless the judging
  order carries copies under fresh ids.
- **The ranks become a standing.** By `rank`, the best of n stands at 1 and the worst at 0. By
  `spread`, each is placed between the worst and the best by its graded score. Time and cost are
  ranked the same way from the records, not judged.
- **A curve needs a floor.** Ranking says who was best, not whether any was good. Work graded
  below the benchmark's `floor` by the ordinary rubric stands at 0 however the others did, so a
  weak field cannot crown a bad answer.
- **The judge is not a contestant**, is not the same doer as any maker on that task, and where
  `judges` is more than one, different doers rank and their ranks are averaged.

What this is for: every doer, and whoever maintains it, can see exactly where another beat it, on
the same work, from records nobody could shade. An improvement order then has a plain target: the
task and the arrangement that did better, with both records to read.

### The arithmetic

So that two implementations give the same numbers (`fixtures/contest/standing.json` has worked
cases):

1. **The field** is the arrangements whose graded score, by the ordinary rubric, is at or above
   the floor. The rest stand at `0.0000`, have no position, and are not counted in n.
2. **Position.** Each judge places the field from 1, the best. Work a judge cannot separate shares
   the mean of the places it covers (two tied for first are each `1.5`). With several judges, each
   arrangement's places are averaged and the field is placed again by that average.
3. **By `rank`**, standing is (n - position) / (n - 1). A field of one stands at 1.
4. **By `spread`**, standing is (graded - lowest) / (highest - lowest) over the field. Where the
   highest equals the lowest, all stand at 1.
5. **Time and cost** are their own columns, each placed by rank within the field, less being
   better. They are never folded into the judged standing: what to trade for what is the reader's.
   A doer that reported no figure has no standing in that column, which is not the same as 0.
6. **Every number is a decimal string.** A standing has four places, rounded half up.
7. **Everyone below the floor:** the field is empty and all stand at 0.

### Sealing the labels

Before judging, whoever runs the contest writes the label map (which label is which arrangement)
with a random salt, and takes its id. The judge's verdict carries that id in `sealed`. After the
verdict is signed, the map is handed in, and anyone can see its bytes give the id the verdict
named. The salt is there because a small map could otherwise be guessed and tried.

### Taking part is chosen

Nobody is entered in a contest. A doer is in the field because it claimed a seat in that order,
and a seat is only ever claimed, never assigned. The improvement order a loss opens is an offer:
the doer that lost may take it, or leave it for someone else, or for no one. For a doer that
learns, taking it is learning it chose, and is never a grade on its ordinary work: a contest's
standing is read only within the contest.

### What this does not settle

Beside each, what the first implementation did.

- **The verdict's form**, and where `sealed` sits in it: not in the schema. A submission by the
  judge's seat with `sealed` in its body and the places and reasons as its content.
- **"The benchmark's order"**: undefined. One contest run for each benchmark.
- **Where several judges come from**: a comparing scorer names one doer. More than one is refused;
  the averaging is defined above.
- **How several ordinary rubrics combine into the floor**: refused.
- **Whether a judge sees work below the floor**: no, only the field. A field of one is not judged.
- **Cost in different currencies**: no cost standing is given.
- **`standing`'s required keys and defaults**: rank, floor 0, one judge, one round.
- **A task has no `subjects` or `where`**, so recall within a benchmark is by recipe only.

### The signal a contest gives

A contest is worth running for what it leaves behind, and all of it is on signed records:

- **Who beat whom, on what, and why.** A comparing scorer gives its reasons for each place as
  findings, not only the order. A rank with no reason teaches nothing.
- **Both records, entry for entry.** The loser can read what the winner asked, what it looked at,
  how many rounds it took and where the time went.
- **Pairs to learn from.** Each task gives, for every two arrangements, the better and the worse
  piece of work with the reasons. That is the plainest material there is for writing a skill or
  training weights, and each pair names the records it came from.

- **Each other's work.** Once a round's verdict is signed, every contestant may read what the
  others handed in, and their records. Not before: a round is worked alone, or the ranks mean
  nothing. With `rounds` above one, the field then works the task again, and each may build on
  what it saw. Whatever a doer takes from another's work it names in `inputs`, so borrowing is on
  the record and the one borrowed from is credited. A later round shows who learns fastest from
  the rest, which is its own standing.

So a doer can improve itself. A trigger on a standing being handed in opens an improvement order
for each arrangement that lost: its inputs are the two records and the judge's reasons; its
deliverable is a change to what that doer runs from (its instructions, a skill it keeps, its
settings, its weights); and it is accepted when the contest, run again with some tasks the
improver never saw, puts it higher without dropping below the floor. The doer that lost may fill
the maker's seat of its own improvement order. It may not fill the judge's.

What to watch: doers tuned to please one judge and not to be right. Rotate the judges, keep some
tasks out of sight of whoever is improving, and keep the floor.

## Getting better

An improvement is an order (see knowledge): its inputs are the scores and returned reviews that
showed the need, its deliverable is a change to this document or to something it names, and its
acceptance is the benchmark before and after. A factory may trigger that order itself. It may not
merge the result itself unless a gate in the recipe says a doer may decide.

## How this compares

The Open Factory Spec (MIT) covers the same ground for software: a root file, blueprints with
stages and gates, workers, runners, automations, skills, scorers and benchmarks. The shape here is
close on purpose. The differences: nothing here assumes code, a forge or a cloud sandbox; doers
are not tied to one runtime; and every act lands on a signed record that says who did it and with
what, so a benchmark is compared from evidence and a result can be traced to what it rested on.

## Not settled

Importing part of another factory and overriding it. Rate limits across doers that share a
backend. Whether a trigger's filter needs a shared form or stays the source's own.
