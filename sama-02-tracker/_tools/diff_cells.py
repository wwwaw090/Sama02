"""Count changed cells between two versions of the tracking workbook.
Usage: python _tools/diff_cells.py <previous.xlsx> <new.xlsx> <out_dir> [sheet]"""
import os, sys, openpyxl
prev, new, out = sys.argv[1:4]
sheet = sys.argv[4] if len(sys.argv) > 4 else None
a, b = openpyxl.load_workbook(prev), openpyxl.load_workbook(new)
sa = a[sheet] if sheet else a.active
sb = b[sheet] if sheet else b.active
changes = []
for r in range(1, max(sa.max_row, sb.max_row) + 1):
    for c in range(1, max(sa.max_column, sb.max_column) + 1):
        x, y = sa.cell(r, c).value, sb.cell(r, c).value
        if x != y: changes.append((sb.cell(r, c).coordinate, x, y))
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "diff.md"), "w", encoding="utf-8") as f:
    f.write("# Changes vs previous version\n\n%d cells changed (sheet: %s)\n\n| Cell | Before | After |\n|---|---|---|\n" % (len(changes), sb.title))
    f.writelines("| %s | %s | %s |\n" % c for c in changes[:500])
    if len(changes) > 500: f.write("\n(first 500 of %d shown)\n" % len(changes))
print("cells changed:", len(changes))
