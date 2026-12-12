# 02_score - score every villa

One job: turn the normalized Progress file into one score per villa per tracking row.

## Inputs
- Working (this run): `../01_normalize/output/progress_normalized.xlsx`
- Reference (every run): `../../_shared/scoring-rules.md`

Do NOT load: RFI and M.TR files, the tracking sheet.

## Process
1. If the input is missing, stop and say so.
2. Run `python _tools/score.py stages/01_normalize/output/progress_normalized.xlsx stages/02_score/output`
3. Read the warnings it prints; list them in the reply.

## Outputs
- `scores.csv` -> `output/` (one row per villa, one column per tracking row)
- `check.md` -> `output/`

## Check
The script writes `check.md`: first line `pass` when all villas are scored with allowed values (0, 30, 75, 100), else `fail: <why>`. A person looks at the warnings.
