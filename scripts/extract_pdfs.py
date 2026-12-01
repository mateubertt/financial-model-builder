# -*- coding: utf-8 -*-
"""extract_pdfs.py <input company folder> <output txt folder>
Dumps every PDF to <output>/FY<year>.txt with '===== PAGE n =====' markers (fiscal year taken from
'fiscal year ended December 31, YYYY' on the cover; falls back to the file name). Reports whether the
text layer is usable (if a file has almost no text it needs OCR)."""
import pymupdf, os, re, sys
src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
for f in sorted(os.listdir(src)):
    if not f.lower().endswith(".pdf"): continue
    doc = pymupdf.open(os.path.join(src, f))
    fy, parts, nchars = None, [], 0
    for i, p in enumerate(doc):
        t = p.get_text(); nchars += len(t)
        parts.append(f"\n\n===== PAGE {i+1} =====\n{t}")
        if fy is None:
            m = re.search(r"(fiscal )?year ended\s+(December|March|June|September) \d{1,2},\s*(\d{4})", t, re.I)
            if m and i < 8: fy = m.group(3)
    name = f"FY{fy}" if fy else os.path.splitext(f)[0][:30]
    open(os.path.join(out, name + ".txt"), "w", encoding="utf-8").write("".join(parts))
    print(f"{f[:60]:60} -> {name}.txt  pages={len(doc)}  chars/page={nchars // max(1, len(doc))}{'  ** LOW TEXT: OCR needed' if nchars / max(1, len(doc)) < 300 else ''}")
