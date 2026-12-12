"""Shared reading + scoring rules for the SAM 02 Progress file. One home for the rules in code;
the human-readable version is _shared/scoring-rules.md. Keep the two in step."""
import re
import openpyxl

FIRST_ROW = 3
REFIX_MARK = "محتاج ريفجن"   # counts as blank (needs revision)
TODAY_MARK = "متقدم"          # request to process and update today
# Progress file columns
COL = dict(villa=0, block=1, type=2, contractor=3, G=6, H=7, I=8, J=9, N=13, O=14, U=20)
# tracking row -> (name, rule). Columns as stated by the owner; see _shared/scoring-rules.md
ACTIVITIES = [
    (109, "Embedded sanitary pipes installation"),
    (110, "HVAC sleeves GF"),
    (111, "HVAC boxes GF"),
    (112, "Suspended sanitary pipes installation GF"),
    (113, "HVAC sleeves 1F"),
    (121, "Underground water tanks"),
]
H_FREE = {3, 5}               # blocks where B-type villas count installation (H) as done even if blank
B_TYPES = {"B", "B'"}


def text(v):
    return "" if v is None else str(v).strip()


def is_filled(v):
    t = text(v)
    if not t or t in (REFIX_MARK, TODAY_MARK) or t.startswith("="):
        return False
    return True


def load_villas(path):
    ws = openpyxl.load_workbook(path, data_only=False).active
    villas = []
    for r in ws.iter_rows(min_row=FIRST_ROW):
        name = text(r[0].value)
        if not re.match(r"^VILLA\s*\d+", name, re.I):
            continue
        block = r[1].value
        try:
            block = int(block)
        except (TypeError, ValueError):
            pass
        villas.append(dict(row=r[0].row, villa=name, block=block, type=text(r[2].value),
                           contractor=text(r[3].value).replace("\n", " + "),
                           cells={k: r[i].value for k, i in COL.items() if k in "GHIJNOU"}))
    return ws, villas


def score(v):
    c, warn = v["cells"], []
    h = is_filled(c["H"]) or (v["block"] in H_FREE and v["type"] in B_TYPES)
    i = is_filled(c["I"])
    s = {109: 100 if (h and i) else 75 if h else 0,
         110: 100 if is_filled(c["N"]) else 0,
         111: 100 if is_filled(c["J"]) else 0,
         112: 100 if is_filled(c["O"]) else 0,
         113: 100 if is_filled(c["U"]) else 0,
         121: 30 if is_filled(c["G"]) else 0}
    if i and not h:
        warn.append("test (I) filled but installation (H) blank: scored 0, check")
    if text(c["I"]) in (".", "-"):
        warn.append("I holds a placeholder '%s': counted as filled, check" % text(c["I"]))
    return s, warn


def flags(v):
    """Cells holding the today / needs-revision marks: (mark, column letter, coordinate)."""
    out = []
    for k, val in v["cells"].items():
        t = text(val)
        if t in (TODAY_MARK, REFIX_MARK):
            out.append((t, k, "%s%d" % (k, v["row"])))
    return out
