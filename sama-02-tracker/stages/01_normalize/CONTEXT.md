# 01_normalize - clean the Progress file

One job: replace dates with request numbers and list the marks, without touching anything else.

## Inputs
- Working (this run): `../../inputs/progress.xlsx`
- Working (this run): `../../inputs/rfi.xlsx`, `../../inputs/mtr.xlsx`
- Reference (every run): `../../_shared/normalize-rules.md`
- Reference (every run): `../../_shared/progress-layout.md`

Do NOT load: the tracking sheet, scoring rules, earlier runs in `_archive/`.

## Process
1. If an input is missing or empty, stop and say which.
2. Apply `normalize-rules.md` to a copy of the progress file. Keep every other cell, format and fill as is.
3. Write the list of unresolved items (dates with no request, `متقدم` not found) to `output/unresolved.md`, grouped by block.

## Outputs
- `progress_normalized.xlsx` -> `output/`
- `unresolved.md` -> `output/`

## Check
A person scans `unresolved.md` and the primes column, fixes anything in place, and saves. The next stage reads whatever is here.
