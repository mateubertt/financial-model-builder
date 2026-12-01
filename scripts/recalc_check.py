# -*- coding: utf-8 -*-
"""recalc_check.py <workbook.xlsx>
Opens the workbook in Excel (COM), forces a full recalculation, saves, and reports every cell whose
value is an Excel error (#REF!, #DIV/0!, #VALUE!, #NAME?, #N/A) plus the 'Check' rows of the Reported
sheet that are not zero. Requires Excel and pywin32."""
import sys, os
import win32com.client as win32

path = os.path.abspath(sys.argv[1])
ERRCODES = (-2146826281, -2146826246, -2146826259, -2146826288, -2146826273, -2146826252, -2146826265)
xl = win32.DispatchEx("Excel.Application")
xl.Visible = False; xl.DisplayAlerts = False
errors, checks = [], []
try:
    wb = xl.Workbooks.Open(path)
    xl.CalculateFullRebuild()
    for ws in wb.Worksheets:
        ur = ws.UsedRange
        vals = ur.Value
        forms = ur.Formula
        if vals is None: continue
        r0, c0 = ur.Row, ur.Column
        if not isinstance(vals, tuple): vals, forms = ((vals,),), ((forms,),)
        for i, row in enumerate(vals):
            for j, v in enumerate(row):
                f = forms[i][j]
                # COM returns Excel errors as negative ints (e.g. -2146826252 = #REF!)
                if isinstance(f, str) and f.startswith("=") and isinstance(v, int) and not isinstance(v, bool) and v in ERRCODES:
                    errors.append((ws.Name, f"{chr(64 + c0 + j) if c0 + j <= 26 else c0 + j}{r0 + i}", f, v))
        if ws.Name in ("Reported", "Historicals", "Model", "Notes detail"):
            for i, row in enumerate(vals):
                lab = row[1] if len(row) > 1 else None
                if isinstance(lab, str) and lab.startswith("Check"):
                    for j, v in enumerate(row):
                        if isinstance(v, (int, float)) and not isinstance(v, bool) and abs(v) > 0.5:
                            checks.append((f"row {r0 + i} col {c0 + j}", lab, v))
    wb.Save(); wb.Close(False)
finally:
    xl.Quit()
ERR = {-2146826281: "#DIV/0!", -2146826246: "#N/A", -2146826259: "#NAME?", -2146826288: "#NULL!", -2146826273: "#NUM!", -2146826252: "#REF!", -2146826265: "#VALUE!"}
print(f"Recalculated: {path}")
print(f"Formula errors: {len(errors)}")
for e in errors[:60]: print("  ", e[0], e[1], ERR.get(e[3], e[3]), e[2][:90])
print(f"Non-zero 'Check' cells (Model / Notes detail): {len(checks)}")
for c in checks[:40]: print("  ", c)
