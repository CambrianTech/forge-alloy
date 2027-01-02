# Fixtures

One full run, and three more recipes that hold the format to unlike kinds of work.

`question/` is one small order on made-up records, from opening to acceptance.

| File | What it is |
|---|---|
| `recipe.json`, `order.json` | the documents |
| `page.txt` | the work handed in |
| `records.csv` | what the submission rested on, named in its `inputs` |
| `answer.md`, `reviewer.md` | the briefs as given to the two seats, named by content in each claim's `with` |
| `query.txt` | evidence attached to the submission |
| `trust.json` | a verifier's trust file for this run: the keeper's key and nothing else, since the record vouches for the rest |
| `run.jsonl` | the run record: sixteen entries, hashed, chained and signed: seats claimed, a question asked and answered, work submitted with evidence, reviewed, chosen at a gate, accepted, witnessed, and a check recorded as an open kind |
| `vectors.json` | for every document and entry: its canonical form, its id and its signature, with the keys |

An implementation conforms to the proof part when it reproduces every `id` and accepts every
signature in `vectors.json`, and refuses the run if any byte of `run.jsonl` is changed.

The keys are public test keys from RFC 8032 section 7.1. They protect nothing.

## Recipes only

These have no run record yet. Each validates against the schema and is here to keep the core
honest: if a kind of work cannot be written without bending the core, the core is wrong.

| Recipe | The work | What it exercises |
|---|---|---|
| `ticket/` | a code change from a ticket, by a coordinator's crew of single-job helpers | three gates with named choices, a gate that applies only sometimes, round limits, locks, the same seat filled several times, a workspace step the use case defines |
| `card/` | one change landed on a shared branch from a board | a review bound to one exact commit by someone other than the author, a merge gate, locks against reviewing or merging your own work |
| `simulated-film/` | a physics simulation and its renderer written from nothing, filmed at several settings on rented hardware (with its own factory file) | a spending gate before anything is rented, hardware as a place that is rented and must be given back, a long step that resumes, one part per variant, a stranger rebuilding it from an empty machine, a statement of what is calculated against what is chosen, cost on the record, a closing stage that hands in what was learned |
| `lot/` | a physical lot: blended from others, tagged, sampled, analysed, released, delivered | parts with amounts, a sample standing for the whole, a second analyst, a releaser who must be qualified, a receiver who may dispute |

## A factory

`factory/factory.json` is one factory document for the question recipe: a source with its secret by
name, a place, four doers (two harnesses on one model among them), three triggers (a schedule, an
event, an entry on a record), a scorer, and a benchmark that runs one task under three arrangements.
It validates against the schema. Nothing runs it yet.

## Runs that must be refused

`refused/` holds sixteen short runs on the same order, recipe and keys. Each is well formed and rightly
signed, and breaks one rule of "Who may write to a record" at its last entry. `refused/index.json`
gives, for each, the entry and the reason: a claim with no vouch, a claim for a seat the vouch does
not name, a claim under a withdrawn vouch, an act after the vouch was withdrawn, a claim after the
vouch lapsed, a time that goes backwards, a second `opened`, a vouch by one who may not, an entry
by a key the record never admitted, an act from a seat never claimed, a vouch withdrawn by someone
whose it is not, an entry naming another run, an act after the vouch lapsed, a deciding seat vouching for its own key,
a vouch replaced by someone whose it is not, and an act under a claim that a later vouch did not
revive.

`admitted/` holds four runs that must be admitted whole: a deciding seat that is not the keeper
vouching for another, a vouch replaced by its issuer, a claim standing on the second of two vouches
after the first is withdrawn, and a key that is vouched again and claims again.

## A contest's numbers

`contest/standing.json` has seven small fields with their standings worked out, so two
implementations can agree: one below the floor, a tie, a field of one, everyone below the floor,
spread, spread where best equals worst, and two judges who disagree. It also has a sealed label map
with its canonical bytes and id.
