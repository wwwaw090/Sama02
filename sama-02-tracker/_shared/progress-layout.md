# Progress file layout - what each column means

Sheet name is the date (e.g. `16-04-2026`). Villa rows start at row 3 and end before the TOTAL row; villa names look like `VILLA 01`.

| Col | Meaning |
|---|---|
| A / B / C / D | villa name / block number / type (A, B, C, primed A' B' C') / contractor |
| G | U.G tank (`in progress` when under way) |
| H, I | GF drainage in raft: installation, test |
| J, K | GF water supply: installation, test |
| L, M | GF A/C drainage, A/C boxes |
| N | sleeves (GF slab), first-floor group starts here |
| O | suspended pipes installation (GF) |
| U | sleeves (1F slab), roof group starts here |

Cell content: request numbers (`MECH.RFI#067`, `M.TR.#108`, `MEC-463`), dates (to be replaced by request numbers), or the marks in `normalize-rules.md`.
