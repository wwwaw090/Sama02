# SAM 02 Tracker - the pipeline

The flow in one line: clean the Progress file, score each villa, write the tracking sheet and count what changed, then cut it per block with today's queue.

| Stage | Job |
|---|---|
| `01_normalize` | request numbers, primes, flags |
| `02_score` | villa scores per tracking row |
| `03_update-tracking` | write tracking sheet, count changes |
| `04_by-block` | per-block view, today queue |

Each stage's own `CONTEXT.md` holds its inputs, outputs and check.

Factory (stable, every run): `_shared/{progress-layout.md, normalize-rules.md, scoring-rules.md}`
Product (new each run): each stage's `output/`

Status is whatever exists: a stage is complete when its `output/` holds an artifact and any `check.md` there says pass.

After a finished run, move `inputs/*` and `stages/*/output/*` into `_archive/YYYY-MM-DD/` so the next run starts empty.
