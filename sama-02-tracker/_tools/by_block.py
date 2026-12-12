"""Per-block workbook. Usage: python _tools/by_block.py <progress.xlsx> <scores.csv> <out.xlsx>"""
import csv, os, sys, collections
sys.path.insert(0, os.path.dirname(__file__))
import sama_rules as R
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter as L

src, scores_csv, out = sys.argv[1:4]
_, villas = R.load_villas(src)
sc = {r["villa"]: r for r in csv.DictReader(open(scores_csv, encoding="utf-8-sig"))}
acts = ["row%d %s" % a for a in R.ACTIVITIES]
blocks = collections.defaultdict(list)
for v in villas:
    blocks[v["block"]].append(v)
order = sorted(blocks, key=lambda b: (isinstance(b, str), b))

wb = Workbook()
sm = wb.active; sm.title = "Summary"
hdr = Font(bold=True); fill = PatternFill("solid", fgColor="DDEBF7")
def head(ws, cols):
    ws.append(cols)
    for c in ws[ws.max_row]: c.font = hdr; c.fill = fill
head(sm, ["Block", "Villas", "A", "B", "C"] + ["%% %s" % a[1] for a in R.ACTIVITIES] + ["Today (متقدم)", "Needs revision (محتاج ريفجن)"])
today = []
for b in order:
    vs = blocks[b]
    ty = collections.Counter(v["type"].replace("'", "") for v in vs)
    avg = [round(sum(int(sc[v["villa"]][a]) for v in vs) / len(vs), 1) for a in acts]
    fl = [(v, f) for v in vs for f in R.flags(v)]
    nt = sum(f[0] == R.TODAY_MARK for _, f in fl); nr = sum(f[0] == R.REFIX_MARK for _, f in fl)
    sm.append([b, len(vs), ty["A"], ty["B"], ty["C"]] + avg + [nt, nr])
    today += [(b, v["villa"], v["type"], v["contractor"], f[0], f[2]) for v, f in fl]
    ws = wb.create_sheet("Block %s" % b)
    head(ws, ["Villa", "Type", "Contractor"] + ["row%d %s" % a for a in R.ACTIVITIES] + ["Flags"])
    for v in vs:
        ws.append([v["villa"], v["type"], v["contractor"]] + [int(sc[v["villa"]][a]) for a in acts]
                  + [", ".join("%s@%s" % (f[0], f[2]) for f in R.flags(v))])
    ws.freeze_panes = "B2"
sm.freeze_panes = "B2"
td = wb.create_sheet("Today", 1)
head(td, ["Block", "Villa", "Type", "Contractor", "Mark", "Cell"])
for r in sorted(today, key=lambda r: (r[4] != R.TODAY_MARK, str(r[0]), r[1])): td.append(list(r))
for ws in wb:
    for i in range(1, ws.max_column + 1): ws.column_dimensions[L(i)].width = 16
os.makedirs(os.path.dirname(out), exist_ok=True)
wb.save(out)
nt = sum(r[4] == R.TODAY_MARK for r in today)
print("blocks:", len(order), "| today requests:", nt, "| needs revision:", len(today) - nt)
