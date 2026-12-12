"""Score every villa. Usage (from workspace root): python _tools/score.py <progress.xlsx> <out_dir>"""
import csv, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import sama_rules as R

src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
_, villas = R.load_villas(src)
rows, warns, bad = [], [], 0
for v in villas:
    s, w = R.score(v)
    rows.append([v["villa"], v["block"], v["type"], v["contractor"]] + [s[r] for r, _ in R.ACTIVITIES])
    warns += ["%s (row %d): %s" % (v["villa"], v["row"], m) for m in w]
    bad += sum(x not in (0, 30, 75, 100) for x in s.values())
with open(os.path.join(out, "scores.csv"), "w", newline="", encoding="utf-8-sig") as f:
    wr = csv.writer(f)
    wr.writerow(["villa", "block", "type", "contractor"] + ["row%d %s" % a for a in R.ACTIVITIES])
    wr.writerows(rows)
ok = len(villas) > 0 and bad == 0
with open(os.path.join(out, "check.md"), "w", encoding="utf-8") as f:
    f.write(("pass" if ok else "fail: %d villas, %d out-of-range scores" % (len(villas), bad)) + "\n")
    f.write("%d villas scored\n" % len(villas))
    f.write("\n".join("warning: " + w for w in warns) + "\n")
print("villas:", len(villas), "| warnings:", len(warns), "| check:", "pass" if ok else "fail")
for w in warns: print(" -", w)
