# 03_update-tracking - write the tracking sheet

One job: write the scores into the SAM 02 Tracking sheet and count what changed.

## Inputs
- Working (this run): `../02_score/output/scores.csv`
- Working (this run): `../../inputs/tracking_previous.xlsx`
- Reference (every run): `../../_shared/scoring-rules.md`

Do NOT load: the Progress file, RFI and M.TR files.

## Process
1. If an input is missing, stop and say which. Stop too if `../02_score/output/check.md` does not start with `pass`.
2. Copy the previous tracking workbook. Match each villa to its column (G to WA) and each score to its row (C109:C133 labels); write the scores. Keep formulas, formats and every other cell as is.
3. Run `python _tools/diff_cells.py inputs/tracking_previous.xlsx stages/03_update-tracking/output/tracking_new.xlsx stages/03_update-tracking/output`
4. Report the changed-cell count in the reply.

## Outputs
- `tracking_new.xlsx` -> `output/`
- `diff.md` -> `output/`

## Check
A person reads the changed-cell count and spot-checks a few cells in `diff.md`. Only scored rows should differ.
