# SAM 02 Tracker - Progress file to tracking sheet

Turns each new "Progress - SAMA EL WROOD 02" xlsx (593 villas, 39 blocks) into an updated SAM 02 Tracking sheet, a changed-cell count, and a per-block view with today's queue.

## Where things live

| Folder | What it holds |
|---|---|
| `inputs/` | this run's files: progress, RFI, M.TR, previous tracking xlsx |
| `stages/` | the pipeline, in order (01 to 04) |
| `_shared/` | factory: the rules that never change per run |
| `_tools/` | scripts the stages call; `links.py` checks every link |
| `_archive/` | finished runs, one dated folder each |

## Route by what just happened

| If | Go to | Then stop at |
|---|---|---|
| new Progress file arrived | [01_normalize](stages/01_normalize/CONTEXT.md) | its check |
| 01 passed | [02_score](stages/02_score/CONTEXT.md) | `check.md` |
| 02 passed | [03_update-tracking](stages/03_update-tracking/CONTEXT.md) | the changed-cell count |
| 03 done | [04_by-block](stages/04_by-block/CONTEXT.md) | the today queue |
| asked "what to process today" | `stages/04_by-block/output/by_block.xlsx`, sheet Today | report it |
| asked for status | scan `stages/*/output/` and any `check.md` | report what exists |

## The one rule

Nothing moves to the next stage until the last one's check passes. Rules live in `_shared/`; never restate them in a stage.
