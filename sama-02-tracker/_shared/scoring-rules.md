# Scoring rules - Progress file to tracking sheet

"Filled" means a non-empty cell that is not `محتاج ريفجن`, not `متقدم`, and not a formula. Blank cells score 0, never an empty cell. Tracking rows are C109:C133; villas run across columns G to WA.

| Row | Activity | Progress col | Score |
|---|---|---|---|
| 109 | Embedded sanitary pipes installation | H, I | 100 if both filled, 75 if only H, else 0 |
| 110 | HVAC sleeves GF | N | 100 if filled, else 0 |
| 111 | HVAC boxes GF | J | 100 if filled, else 0 |
| 112 | Suspended sanitary pipes installation GF | O | 100 if filled, else 0 |
| 113 | HVAC sleeves 1F | U | 100 if filled, else 0 |
| 121 | Underground water tanks | G | 30 if filled, else 0 |

Exception: villas of type B and B' in blocks 3 and 5 count H (installation only, not the test) as done even if blank.

Code home: `_tools/sama_rules.py`. If a rule changes, change it here and there in the same edit.

## Confirmed decisions
- Row 111 reads Progress col J (confirmed by the owner, even though the header names J "WS (installation)").
- Test (I) filled but installation (H) blank scores 0 and is warned. Code: `score()` in `_tools/sama_rules.py`; the warning prints in stage 02 and is listed in `stages/02_score/output/check.md`.
- A placeholder such as `.` in a test cell counts as filled and is warned (same place). VILLA 192 (I194) is the current case.
