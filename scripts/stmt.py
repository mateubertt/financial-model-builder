"""stmt.py <FYfile.txt> <page>[-<page>] -> compact view of statement pages:
blank lines dropped, runs of numeric-only lines joined onto the preceding label line."""
import sys, re

path = sys.argv[1]
txt = open(path, encoding="utf-8").read()
pages = {}
for chunk in txt.split("===== PAGE ")[1:]:
    num, _, body = chunk.partition(" =====\n")
    pages[int(num)] = body

NUM = re.compile(r"^[\s$€£]*[\(\-—–]?[\d,\.]+\)?%?\s*$|^[\s$]*[—–\-]\s*$|^\s*\$\s*$|^\s*\)\s*$|^\s*\(\s*$")

a, _, b = sys.argv[2].partition("-")
a = int(a); b = int(b) if b else a
for n in range(a, b + 1):
    print(f"\n===== PAGE {n} =====")
    body = pages.get(n, "<missing>")
    out = []
    for line in body.splitlines():
        s = line.strip()
        if not s:
            continue
        if NUM.match(s) and out:
            out[-1] = out[-1] + " | " + s.replace(" ", "")
        else:
            out.append(s)
    print("\n".join(out))
