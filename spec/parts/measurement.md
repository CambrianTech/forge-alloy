# Measurement rules (open; one implementation runs it)

A figure is only as honest as the conditions it was taken under and the path by which a stranger can
take it again. These rules govern every run whose result is a number that will be published or
compared against another number.

Requirements:

1. A measuring run first asks the machine's state from live resource data, not from a declaration:
   clean, contended, or unknown. It measures when clean; on contention it stops unless the operator
   explicitly accepts, and every number taken under accepted contention carries that stamp with it.
2. The failure mode this exists for is silent contamination: a number printed beside other work still
   looks like a number, and nothing downstream says it was wrong. The machine reports which condition
   it made; the record keeps the report.
3. Any published number can be re-run by an outsider: one command, prerequisites checked up front and
   named if missing, runnable without the implementing stack and without operator-specific paths. A
   replication path that requires the original runtime is not a replication.
4. Each harness runs in its native form before any score counts. Every participant gets its best shot
   — native tool format, real context window — and no cell from a misconfigured harness enters the
   board; whatever delta remains after that is honestly the harness's, never a configuration artifact.
5. Help given during a run is recorded — what was said, by whom, when — and never conflated with
   unhelped runs: published cells are solo unless the cell says otherwise. A hint is a defect report
   against the thing being measured; it is filed and fixed, never laundered into a score.
6. Every figure traces to an append-only ledger: each run appends its configuration, inputs and result
   as a row that cannot be silently edited or removed. Rendered boards and published claims are
   projections of the ledger, never the source.
7. When two runs are compared — one model against another, one configuration against another — the
   tasks and the grader are held identical and exactly one thing changes. Deltas are read from the
   accumulated rows, so a fix that moves a number shows as a delta beside the row it moved.

Not settled: how "clean" is expressed portably across machine kinds (one implementation reads live
accelerator state); whether unknown should block by default or proceed stamped.