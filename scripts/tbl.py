"""tbl.py <FYfile.txt> <regex> [lines=40] [maxpages=3] [minpage=0]
Prints, for each page matching regex (case-insensitive), the compacted lines from the first match
onwards (up to `lines` lines). Numeric-only lines are joined to the preceding label."""
import sys, re

path, pat = sys.argv[1], sys.argv[2]
nlines = int(sys.argv[3]) if len(sys.argv) > 3 else 40
maxpages = int(sys.argv[4]) if len(sys.argv) > 4 else 3
minpage = int(sys.argv[5]) if len(sys.argv) > 5 else 0
txt = open(path, encoding="utf-8").read()
NUM = re.compile(r"^[\s$€£]*[\(\-—–]?[\d,\.]+\)?%?\s*$|^[\s$]*[—–\-]\s*$|^\s*\$\s*$|^\s*\)\s*$|^\s*\(\s*$")
rx = re.compile(pat, re.I)
shown = 0
for chunk in txt.split("===== PAGE ")[1:]:
    num, _, body = chunk.partition(" =====\n")
    if int(num) < minpage:
        continue
    lines = [l.strip() for l in body.splitlines() if l.strip()]
    out = []
    for s in lines:
        if NUM.match(s) and out:
            out[-1] = out[-1] + " | " + s.replace(" ", "")
        else:
            out.append(s)
    idx = next((i for i, l in enumerate(out) if rx.search(l)), None)
    if idx is None:
        continue
    print(f"\n===== {path} PAGE {num} =====")
    print("\n".join(out[max(0, idx - 1): idx + nlines]))
    shown += 1
    if shown >= maxpages:
        break
