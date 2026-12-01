"""pg.py <FYfile.txt> <page>[-<page>]  -> print pages of an extracted report.
   pg.py <FYfile.txt> find <regex>     -> list pages whose text matches regex (case-insensitive, multiline)."""
import sys, re

path = sys.argv[1]
txt = open(path, encoding="utf-8").read()
pages = {}
for chunk in txt.split("===== PAGE ")[1:]:
    num, _, body = chunk.partition(" =====\n")
    pages[int(num)] = body

if sys.argv[2] == "find":
    pat = re.compile(sys.argv[3], re.I | re.M)
    hits = [n for n, b in pages.items() if pat.search(b)]
    print(hits)
else:
    a, _, b = sys.argv[2].partition("-")
    a = int(a); b = int(b) if b else a
    for n in range(a, b + 1):
        print(f"\n===== PAGE {n} =====")
        print(pages.get(n, "<missing>"))
