# -*- coding: utf-8 -*-
"""render_sheets.py <workbook.xlsx> <out dir> [sheet names...]
Exports each sheet to PDF through Excel (COM) and renders the pages to PNG (pymupdf) so the layout
can be reviewed visually. Requires Excel and pywin32."""
import sys, os
import win32com.client as win32
import pymupdf

path, out = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
only = sys.argv[3:]
os.makedirs(out, exist_ok=True)
xl = win32.DispatchEx("Excel.Application")
xl.Visible = False; xl.DisplayAlerts = False
try:
    wb = xl.Workbooks.Open(path)
    for ws in wb.Worksheets:
        if only and ws.Name not in only: continue
        import time
        for attempt in range(6):          # Excel occasionally rejects COM calls while busy
            try:
                ps = ws.PageSetup
                ps.Orientation = 2            # landscape
                ps.Zoom = False
                ps.FitToPagesWide = 1
                ps.FitToPagesTall = False
                ps.PrintGridlines = False
                pdf = os.path.join(out, ws.Name.replace(" ", "_").replace("&", "and") + ".pdf")
                ws.ExportAsFixedFormat(0, pdf)
                break
            except Exception as e:
                if attempt == 5: raise
                time.sleep(2)
        doc = pymupdf.open(pdf)
        for i, page in enumerate(doc):
            if i >= 12: break
            pix = page.get_pixmap(dpi=110)
            png = pdf[:-4] + f"_{i+1}.png"
            pix.save(png)
            print(png)
    wb.Close(False)
finally:
    xl.Quit()
