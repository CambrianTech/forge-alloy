# Fixtures

`question/` is one small order on made-up records, from opening to acceptance.

| File | What it is |
|---|---|
| `recipe.json`, `order.json` | the documents |
| `page.txt` | the work handed in |
| `query.txt` | evidence attached to the submission |
| `trust.json` | a verifier's trust file for this run |
| `run.jsonl` | the run record: ten entries, hashed, chained and signed, ending with a witness and a check |
| `vectors.json` | for every document and entry: its canonical form, its id and its signature, with the keys |

An implementation conforms to the proof part when it reproduces every `id` and accepts every
signature in `vectors.json`, and refuses the run if any byte of `run.jsonl` is changed.

The keys are public test keys from RFC 8032 section 7.1. They protect nothing.
