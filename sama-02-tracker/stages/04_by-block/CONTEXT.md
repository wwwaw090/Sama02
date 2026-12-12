# 04_by-block - per-block view and today queue

One job: organize the progress per block and list what must be processed today.

## Inputs
- Working (this run): `../01_normalize/output/progress_normalized.xlsx`
- Working (this run): `../02_score/output/scores.csv`

Do NOT load: the tracking sheet, RFI and M.TR files, `_shared/` rules.

## Process
1. If an input is missing, stop and say which.
2. Run `python _tools/by_block.py stages/01_normalize/output/progress_normalized.xlsx stages/02_score/output/scores.csv stages/04_by-block/output/by_block.xlsx`
3. Report the number of `متقدم` requests for today, by block.

## Outputs
- `by_block.xlsx` -> `output/` (sheets: Summary per block, Today, one sheet per block)

## Check
A person opens sheet Today and confirms it matches the `متقدم` cells in the Progress file.
