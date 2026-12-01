# -*- coding: utf-8 -*-
"""export_pdf.py <workbook.xlsx> <out.pdf> [--audit-rows N]

Exports a whole workbook to one PDF through Excel (COM) so it can be browsed on GitHub without
downloading the .xlsx. Every sheet is printed landscape, one page wide. The 'Audit' sheet (thousands of
rows) is limited to its summary and first N rows. Excel works on a temporary copy, so the source file is never touched."""
import os, shutil, sys, tempfile, time
import win32com.client as win32

src, dst = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
tmp = os.path.join(tempfile.mkdtemp(), os.path.basename(src)); shutil.copy2(src, tmp)
audit_rows = int(sys.argv[sys.argv.index("--audit-rows") + 1]) if "--audit-rows" in sys.argv else 60
xl = win32.DispatchEx("Excel.Application"); xl.Visible = False; xl.DisplayAlerts = False
try:
    wb = xl.Workbooks.Open(tmp)
    for ws in wb.Worksheets:
        for attempt in range(6):                    # Excel sometimes rejects COM calls while busy
            try:
                ps = ws.PageSetup
                ps.Orientation = 2; ps.Zoom = False; ps.FitToPagesWide = 1; ps.FitToPagesTall = False; ps.PrintGridlines = False
                if ws.Name == "Audit":
                    ps.PrintArea = f"$A$1:$I${audit_rows}"
                break
            except Exception:
                if attempt == 5: raise
                time.sleep(2)
    wb.ExportAsFixedFormat(0, dst)
    wb.Close(False)
finally:
    xl.Quit()
    shutil.rmtree(os.path.dirname(tmp), ignore_errors=True)
print("Saved:", dst)
