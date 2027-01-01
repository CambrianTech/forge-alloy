# Fixtures

`question/` is one small order on made-up records, from opening to acceptance.

| File | What it is |
|---|---|
| `recipe.json`, `order.json` | the documents |
| `page.txt` | the work handed in |
| `run.jsonl` | the run record: eight entries, hashed, chained and signed |
| `vectors.json` | for every document and entry: its canonical form, its id and its signature, with the keys |

An implementation conforms to the proof part when it reproduces every `id` and accepts every
signature in `vectors.json`, and refuses the run if any byte of `run.jsonl` is changed.

The keys are the public test keys of RFC 8032 section 7.1. They protect nothing.
