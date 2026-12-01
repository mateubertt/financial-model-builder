# -*- coding: utf-8 -*-
"""edgar_10k.py <CIK> <Input/Company folder> <first FY> [<last FY>] [--prefix "Charter"]

Downloads every Form 10-K of an SEC registrant from EDGAR (primary HTML document of each filing, incl. the
older filings index) and prints each one to PDF with headless Microsoft Edge, so that extract_pdfs.py can
read it like any other annual report. Files are named "<prefix> FY<year> 10-K.pdf" (year = fiscal year end).

Example:  python edgar_10k.py 1091667 Input/Charter 2016 2025 --prefix Charter
Notes: SEC asks for a descriptive User-Agent; a generic client name is used (no personal data is sent)."""
import json, os, subprocess, sys, time, urllib.request

UA = {"User-Agent": "research-client/1.0"}
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

def get(url, binary=False):
    req = urllib.request.Request(url, headers=UA)
    data = urllib.request.urlopen(req, timeout=120).read(); time.sleep(0.3)      # stay under SEC rate limits
    return data if binary else json.loads(data)

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    prefix = sys.argv[sys.argv.index("--prefix") + 1] if "--prefix" in sys.argv else os.path.basename(os.path.normpath(args[1]))
    cik = int(args[0]); out = os.path.abspath(args[1]); fy0 = int(args[2]); fy1 = int(args[3]) if len(args) > 3 else 2100
    os.makedirs(out, exist_ok=True); html_dir = os.path.join(out, "_html"); os.makedirs(html_dir, exist_ok=True)
    sub = get(f"https://data.sec.gov/submissions/CIK{cik:010d}.json")
    rows = []
    def harvest(f):
        for i, form in enumerate(f["form"]):
            if form == "10-K": rows.append((f["reportDate"][i], f["accessionNumber"][i], f["primaryDocument"][i]))
    harvest(sub["filings"]["recent"])
    for extra in sub["filings"].get("files", []):
        harvest(get("https://data.sec.gov/submissions/" + extra["name"]))
    rows = sorted({r for r in rows if fy0 <= int(r[0][:4]) <= fy1})
    for rep, acc, doc in rows:
        fy = rep[:4]
        url = f"https://www.sec.gov/Archives/edgar/data/{cik}/{acc.replace('-', '')}/{doc}"
        htm = os.path.join(html_dir, f"{prefix}_FY{fy}_10-K.htm")
        if not os.path.exists(htm): open(htm, "wb").write(get(url, True))
        pdf = os.path.join(out, f"{prefix} FY{fy} 10-K.pdf")
        if not os.path.exists(pdf):
            subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={pdf}", "file:///" + htm.replace("\\", "/")],
                           check=False, capture_output=True)
        print(fy, acc, doc, "->", os.path.basename(pdf), os.path.getsize(pdf) if os.path.exists(pdf) else "PDF FAILED")

if __name__ == "__main__":
    main()
