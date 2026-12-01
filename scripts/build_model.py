# -*- coding: utf-8 -*-
"""Build the historical financial model workbook from the transcribed data of one company.

Usage:  python scripts/build_model.py <company work dir>  e.g. python scripts/build_model.py work/Charter

Reads   <dir>/statements.py  -> REPORTS     (one block per annual report, as reported)
        <dir>/notes.py       -> NOTES       (notes, KPIs, MD&A tables, as reported)
        <dir>/spec.py        -> layout, subtotals, checks, methodology notes
        <dir>/highlights.py  -> HIGHLIGHTS  (optional: {year: [bullet, ...]})
Writes  spec.OUTPUT (xlsx): Cockpit, Assumptions, Model, Notes detail, Highlights, Valuation, Notes, Audit

House format: Calibri 10; title rows white bold on dark fill; section rows bold
on light grey-blue fill with a thin bottom border; subtotals bold on light grey fill with thin top/bottom
borders and SUM formulas; hard-coded figures from the reports in BLUE, formulas black, inputs blue on
yellow; ratios italic grey 0.0%; costs negative; one column per fiscal year; a red "Check vs reported"
row under every subtotal (formula minus the figure printed in the report).
"""
import sys, os, importlib.util, datetime, re as _re
from collections import defaultdict
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as L
from openpyxl.formatting.rule import CellIsRule

# ---------------------------------------------------------------------------------------------- load
wdir = os.path.abspath(sys.argv[1])
def load(name, optional=False):
    p = os.path.join(wdir, name + ".py")
    if optional and not os.path.exists(p): return None
    spec = importlib.util.spec_from_file_location(name, p)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
S, N, SP = load("statements"), load("notes"), load("spec")
H = load("highlights", optional=True)
REPORTS, NOTES = S.REPORTS, N.NOTES
ROOT = os.path.abspath(os.path.join(wdir, "..", ".."))
OUT = os.path.join(ROOT, SP.OUTPUT)
os.makedirs(os.path.dirname(OUT), exist_ok=True)

rep_desc = sorted(REPORTS.keys(), reverse=True)          # most recent first
# ---------------------------------------------------------------------------------------------- company hooks (defaults = PayPal)
def SPG(name, default): return getattr(SP, name, default)
REV_LABEL = SPG("REVENUE_LABEL", "Net revenues")
EBIT_LABEL = SPG("EBIT_LABEL", "Operating income")
NI_LABEL = SPG("NI_LABEL", "Net income (loss)")
TAX_LABEL = SPG("TAX_LABEL", "Income tax expense")
EPS_DIL_LABEL = SPG("EPS_DIL_LABEL", "EPS - Diluted")
WASO_DIL_LABEL = SPG("WASO_DIL_LABEL", "Weighted average shares - Diluted")
SHARES_SCALE = SPG("SHARES_SCALE", 1)                    # divide share counts by this to get millions
CF_DA_LABEL = SPG("CF_DA_LABEL", "Depreciation and amortization")
CF_SBC_LABEL = SPG("CF_SBC_LABEL", "Stock-based compensation")
CAPEX_LABEL = SPG("CAPEX_LABEL", "Purchases of property and equipment")
BUYBACK_LABEL = SPG("BUYBACK_LABEL", "Purchases of treasury stock")
OCF_LABEL = SPG("OCF_LABEL", "Net cash provided by operating activities")
SHARES_OUT_LABEL = SPG("SHARES_OUT_LABEL", "Memo: shares outstanding (millions)")
STMT_FILL_OLDER = SPG("STMT_FILL_FROM_OLDER", {})
BS_TOTAL_LE = SPG("BS_TOTAL_LE", "Total liabilities and equity")
YEARS, BS_YEARS = SP.YEARS, SP.BS_YEARS
FIRST_YEAR = YEARS[0]
COL0 = 4                                                  # column D = first year
LASTCOL = COL0 + len(YEARS) - 1
def ycol(y): return COL0 + (y - FIRST_YEAR)
def ycl(y): return L(ycol(y))

# ---------------------------------------------------------------------------------------------- styles
FONT = "Calibri"
DARK, SECT, SUBF, INPUT, GREYTXT = "343B40", "DFDFE9", "F2F2F2", "FFFFC8", "7F7F7F"
f_norm = Font(name=FONT, size=10)
f_bold = Font(name=FONT, size=10, bold=True)
f_ital = Font(name=FONT, size=10, italic=True, color=GREYTXT)
f_blue = Font(name=FONT, size=10, color="0000FF")
f_blue_b = Font(name=FONT, size=10, color="0000FF", bold=True)
f_hdr = Font(name=FONT, size=10, bold=True, color="FFFFFF")
f_title = Font(name=FONT, size=14, bold=True)
f_red = Font(name=FONT, size=10, bold=True, color="C00000")
f_grey = Font(name=FONT, size=9, italic=True, color=GREYTXT)
fill_hdr = PatternFill("solid", fgColor=DARK)
fill_sect = PatternFill("solid", fgColor=SECT)
fill_sub = PatternFill("solid", fgColor=SUBF)
fill_in = PatternFill("solid", fgColor=INPUT)
fill_ok = PatternFill("solid", fgColor="E2EFDA")
fill_bad = PatternFill("solid", fgColor="F8CBAD")
fill_warn = PatternFill("solid", fgColor="FFE699")
thin, med = Side(style="thin"), Side(style="medium")
b_sub = Border(top=thin, bottom=thin)
b_bottom = Border(bottom=thin)
b_med_bottom = Border(bottom=med)
b_box = Border(top=thin, bottom=thin, left=thin, right=thin)
NUM = '#,##0_);\\(#,##0\\);"-"_);@_)'
NUM1 = '#,##0.0_);\\(#,##0.0\\);"-"_);@_)'
DEC = '#,##0.00_);\\(#,##0.00\\);"-"_);@_)'
PCT = '0.0%_);\\(0.0%\\);"-"_);@_)'
PCT2 = '0.00%_);\\(0.00%\\);"-"_);@_)'
RIGHT = Alignment(horizontal="right")
CENTER = Alignment(horizontal="center")
RED_RULE = lambda: CellIsRule(operator="notEqual", formula=["0"], font=Font(name=FONT, size=10, bold=True, color="FF0000"), fill=PatternFill("solid", fgColor="FFC7CE"))

def is_pct(label):
    l = label.lower()
    if "notes due" in l or "(usd" in l or "(shares)" in l or "(units)" in l: return False
    if any(x in l for x in SPG("PCT_EXCLUDE", [])): return False
    return any(h.lower() in l for h in SP.PCT_HINTS) or bool(_re.search(r"\b(rate|percent)\b", l)) or "% of" in l
def is_dec(label): return any(h.lower() in label.lower() for h in SP.DEC_HINTS)
def fmt_for(label):
    l = label.lower()
    if is_pct(label):
        return PCT2 if _re.search(r"\b(expense|loss|take|interest) rate\b", l) else PCT
    if "per active account" in l: return NUM1
    if is_dec(label): return DEC
    return NUM

# ---------------------------------------------------------------------------------------------- data access
def collect(stmt):
    """{(label, year): [(report, value), ...]} most recent first; merged row order; governing report per year."""
    vals, order, gov = defaultdict(list), [], {}
    for rep in rep_desc:
        R = REPORTS[rep]
        if stmt not in R: continue
        block = R[stmt]
        years = block["years"] if stmt == "EQ" else (R["bs_years"] if stmt == "BS" else R["years"])
        for y in years: gov.setdefault(y, rep)
        prev = None
        for lab in [k for k in block.keys() if k != "years"]:
            if lab not in order:
                if prev is None: order.insert(0, lab)
                else: order.insert(order.index(prev) + 1, lab)
            prev = lab
            for y, v in zip(years, block[lab]):
                if v is not None: vals[(lab, y)].append((rep, v))
    return vals, order, gov
STMT = {s: collect(s) for s in ["IS", "CI", "BS", "CF", "EQ"]}
def latest(stmt, lab, y):
    vals, order, gov = STMT[stmt]
    rep = gov.get(y)
    lst = vals.get((lab, y), [])
    for r_, v in lst:
        if r_ == rep: return v
    if lab in STMT_FILL_OLDER.get(stmt, ()) and lst: return lst[0][1]
    return None
def src_text(stmt, lab, y):
    vals, order, gov = STMT[stmt]
    rep = gov.get(y)
    return f"{rep} p.{REPORTS[rep]['pages'].get(stmt, '')}" if rep else ""

def collect_notes():
    out, topics = {}, []
    for rep in rep_desc:
        for t in NOTES.get(rep, {}):
            if t not in topics: topics.append(t)
    for t in topics:
        vals, order, pages, gov = defaultdict(list), [], {}, {}
        for rep in rep_desc:
            blk = NOTES.get(rep, {}).get(t)
            if not blk: continue
            pages[rep] = blk.get("page")
            for y in blk["years"]: gov.setdefault(y, rep)
            prev = None
            for lab in blk["rows"]:
                if lab not in order:
                    if prev is None: order.insert(0, lab)
                    else: order.insert(order.index(prev) + 1, lab)
                prev = lab
                for y, v in zip(blk["years"], blk["rows"][lab]):
                    if v is not None: vals[(lab, y)].append((rep, v))
        out[t] = (vals, order, pages, gov)
    return out
NOTE = collect_notes()
FILL_OLDER = getattr(SP, "NOTE_FILL_FROM_OLDER", {})
def nlatest(topic, lab, y):
    if topic not in NOTE: return None
    vals, order, pages, gov = NOTE[topic]
    rep = gov.get(y)
    lst = vals.get((lab, y), [])
    for r_, v in lst:
        if r_ == rep: return v
    if lab in FILL_OLDER.get(topic, ()) and lst: return lst[0][1]
    return None
def note_pages(topic): return "; ".join(f"{r} p.{p}" for r, p in NOTE[topic][2].items())

# ---------------------------------------------------------------------------------------------- workbook / audit
wb = openpyxl.Workbook(); wb.remove(wb.active)
REF = {}        # (sheet, key, year) -> "'Sheet'!$X$n"
AUDIT = []
def setref(sheet, key, y, cell): REF[(sheet, key, y)] = f"'{sheet}'!${cell.column_letter}${cell.row}"
def R(sheet, key, y): return REF.get((sheet, key, y))
def RN(topic, lab, y):
    return R("Model", (topic, lab), y) or R("Notes detail", (topic, lab), y)
def add_audit(section, check, year, excel, reported, tol=0.5, source="", kind="check"):
    if excel is None or reported is None: return
    diff = round(excel - reported, 4)
    if kind == "cross-report": status = "OK" if abs(diff) <= tol else "RESTATED"
    elif kind == "info": status = "OK" if abs(diff) <= tol else "INFO"
    else: status = "OK" if abs(diff) <= tol else "DIFF"
    AUDIT.append(dict(section=section, check=check, year=year, excel=excel, reported=reported, diff=diff, status=status, source=source))
def getval(where, lab, y):
    if where.startswith("NOTE:"): return nlatest(where[5:], lab, y)
    return latest(where, lab, y)
def tol_kind(desc): return (30 if "approx" in desc else 0.5), ("info" if "(info" in desc else "check")

# ---------------------------------------------------------------------------------------------- sheet helpers
def year_sheet(name, title):
    ws = wb.create_sheet(name)
    ws.sheet_view.showGridLines = False
    ws.column_dimensions["A"].width = 2.9; ws.column_dimensions["B"].width = 60; ws.column_dimensions["C"].width = 1.5
    for y in YEARS: ws.column_dimensions[ycl(y)].width = 10.9
    for col in range(2, LASTCOL + 1):
        c = ws.cell(row=2, column=col); c.fill = fill_hdr; c.font = f_hdr; c.border = b_med_bottom
        d = ws.cell(row=3, column=col); d.fill = fill_sub; d.font = f_bold; d.border = b_bottom
    ws["B2"] = title
    ws["B3"] = f"{SP.COMPANY} | {SP.TICKER} | FY end {SP.FY_END}"; ws["B3"].font = f_grey
    for y in YEARS:
        c = ws.cell(row=2, column=ycol(y), value=f"FY {y}"); c.alignment = CENTER
        d = ws.cell(row=3, column=ycol(y), value=datetime.date(y, 12, 31)); d.number_format = "mmm-yy"; d.alignment = CENTER
    ws.freeze_panes = "D4"
    return ws
def section(ws, r, text, years=None):
    for col in range(2, LASTCOL + 1):
        c = ws.cell(row=r, column=col); c.fill = fill_sect; c.border = b_bottom; c.font = f_bold
    ws.cell(row=r, column=2, value=text)
    if years:
        for y in years:
            c = ws.cell(row=r, column=ycol(y), value=f"FY {y}"); c.alignment = CENTER
def subsection(ws, r, text):
    for col in range(2, LASTCOL + 1):
        ws.cell(row=r, column=col).border = b_bottom
    ws.cell(row=r, column=2, value=text).font = f_bold
def put_value(ws, r, y, v, fmt=NUM, font=f_blue):
    c = ws.cell(row=r, column=ycol(y), value=v); c.number_format = fmt; c.font = font; c.alignment = RIGHT; return c
def put_formula(ws, r, y, formula, fmt=NUM, font=f_norm):
    c = ws.cell(row=r, column=ycol(y), value=formula); c.number_format = fmt; c.font = font; c.alignment = RIGHT; return c
def style_subtotal_row(ws, r):
    for col in range(2, LASTCOL + 1):
        c = ws.cell(row=r, column=col); c.fill = fill_sub; c.border = b_sub
        c.font = Font(name=FONT, size=10, bold=True, color=(c.font.color.rgb if c.font.color is not None and c.font.color.type == "rgb" else None))
def check_row(ws, r, label, years, fn, audit=None):
    """Red-when-nonzero check row. fn(y) -> formula or None."""
    ws.cell(row=r, column=2, value=label).font = f_grey
    for y in years:
        f = fn(y)
        if f: put_formula(ws, r, y, f, NUM, f_grey)
    ws.conditional_formatting.add(f"{ycl(years[0])}{r}:{ycl(years[-1])}{r}", RED_RULE())

# ---------------------------------------------------------------------------------------------- Model (single historicals sheet)
wh = year_sheet("Model", f"{SP.SHORT} — Model ({SP.UNITS}, as reported; costs negative)")
row = 5
HROW = {}     # label -> row (first occurrence) ; (stmt,label) -> row
def href(key, y):
    r = HROW.get(key)
    return f"{ycl(y)}{r}" if r else None
def sref(stmt, lab, y): return href((stmt, lab), y)
def hline(label, fn, fmt=NUM, font=f_norm, bold=False, years=YEARS, key=None, sub=False):
    """Formula row. fn(y) -> formula or None."""
    global row
    wh.cell(row=row, column=2, value=label).font = f_bold if bold else font
    if label not in HROW: HROW[label] = row
    if key is not None: HROW[key] = row
    for y in years:
        try: f = fn(y)
        except Exception: f = None
        if f and "None" not in f:
            if "/" in f and not f.startswith("=IFERROR"): f = "=IFERROR(" + f[1:] + ',"-")'
            put_formula(wh, row, y, f, fmt, f_bold if bold else font)
    if sub: style_subtotal_row(wh, row)
    row += 1
def growth(key): return lambda y: f"=IFERROR({href(key, y)}/{href(key, y-1)}-1,\"-\")" if y > FIRST_YEAR and href(key, y) and href(key, y - 1) else None
def pct_of(key, base=None): return lambda y: f"=IFERROR({href(key, y)}/{href(base or ('IS', REV_LABEL), y)},\"-\")"

# --- note block writer (hard-coded blue rows; totals = SUM formulas + check vs reported)
sum_specs, sum_desc = defaultdict(dict), defaultdict(dict)
for item in SP.NOTE_SUMS:
    topic, tot, comps, desc = item[0], item[1], item[2], item[3]
    if isinstance(tot, str) and comps: sum_specs[topic][tot] = comps; sum_desc[topic][tot] = desc
def note_block(ws, topic, r, sheetname, with_header=True):
    """Writes a note topic at row r; returns next row. Registers REF under sheetname."""
    vals, order, pages, gov = NOTE[topic]
    if with_header:
        subsection(ws, r, topic); r += 1
    ws.cell(row=r, column=2, value=f"Source: {note_pages(topic)}").font = f_grey; r += 1
    rm = {}
    pg = note_pages(topic)
    for lab in order:
        if not any((lab, y) in vals for y in YEARS): continue
        if SPG("SKIP_EMPTY_ROWS", False) and all(nlatest(topic, lab, y) is None for y in YEARS): continue
        rm[lab] = r
        is_tot = lab in sum_specs[topic]
        ws.cell(row=r, column=2, value=lab).font = f_bold if is_tot else f_norm
        fmt = fmt_for(lab)
        for y in YEARS:
            v = nlatest(topic, lab, y)
            if is_tot:
                comps = [cp for cp in sum_specs[topic][lab] if cp in rm and nlatest(topic, cp, y) is not None]
                if comps and "(all components)" in sum_desc[topic][lab] and len(comps) < len(sum_specs[topic][lab]): comps = []
                if comps:
                    put_formula(ws, r, y, "=" + "+".join(f"{ycl(y)}{rm[cp]}" for cp in comps), fmt, f_bold)
                    tol_, kind_ = tol_kind(sum_desc[topic][lab])
                    add_audit(f"Notes — {topic}", f"{lab} = sum of components — {sum_desc[topic][lab]}", y, sum(nlatest(topic, cp, y) for cp in comps), v, tol=tol_, source=pg, kind=kind_)
                elif v is not None:
                    put_value(ws, r, y, v, fmt, f_blue_b)
            elif v is not None:
                put_value(ws, r, y, v, fmt)
            setref(sheetname, (topic, lab), y, ws.cell(row=r, column=ycol(y)))
        if is_tot:
            style_subtotal_row(ws, r); r += 1
            # red check vs reported total
            def fn(y, lab=lab, rr=r - 1):
                v = nlatest(topic, lab, y)
                comps = [cp for cp in sum_specs[topic][lab] if cp in rm and nlatest(topic, cp, y) is not None]
                if comps and "(all components)" in sum_desc[topic][lab] and len(comps) < len(sum_specs[topic][lab]): comps = []
                return f"={ycl(y)}{rr}-({v})" if (v is not None and comps) else None
            check_row(ws, r, "Check vs reported", YEARS, fn); r += 1
        else:
            r += 1
    return r + 1

TOP_TOPICS = [t for t in getattr(SP, "TOP_TOPICS", []) if t in NOTE]
# Notes detail is written first so that its cell references are available to the Model analysis rows
# ---------------------------------------------------------------------------------------------- Notes detail sheet
wk = year_sheet("Notes detail", f"{SP.SHORT} — Notes detail ({SP.UNITS}, as reported)")
krow = 5
topics = [t for t in SP.KPI_TOPIC_ORDER if t in NOTE and t not in TOP_TOPICS] + sorted(t for t in NOTE if t not in SP.KPI_TOPIC_ORDER and t not in TOP_TOPICS)
for topic in topics:
    section(wk, krow, topic, YEARS); krow += 1
    krow = note_block(wk, topic, krow, "Notes detail", with_header=False)
# note-level checks comparing with a statement line or another topic
for item in SP.NOTE_SUMS:
    topic, tot, comps, desc = item[0], item[1], item[2], item[3]
    if topic not in NOTE: continue
    vals, order, pages, gov = NOTE[topic]; pg = note_pages(topic)
    for y in YEARS:
        if comps is None:
            rx = SPG("NOTE_SUM_REGEX", {}).get((topic, tot))
            if rx is not None:
                parts = [lab for lab in order if _re.search(rx, lab) and nlatest(topic, lab, y) is not None]
                if parts and nlatest(topic, tot, y) is not None:
                    tol_, kind_ = tol_kind(desc)
                    add_audit(f"Notes — {topic}", desc, y, sum(nlatest(topic, p, y) for p in parts), nlatest(topic, tot, y), tol=tol_, source=pg, kind=kind_)
            elif topic.startswith("Debt"):
                parts = [lab for lab in order if "notes due" in lab and nlatest(topic, lab, y) is not None]
                if parts and nlatest(topic, tot, y) is not None:
                    add_audit(f"Notes — {topic}", desc, y, sum(nlatest(topic, p, y) for p in parts), nlatest(topic, tot, y), source=pg)
            elif topic.startswith("Key metrics"):
                tx, acc, per = nlatest(topic, "Number of payment transactions (millions)", y), nlatest(topic, "Active accounts at period end (millions)", y), nlatest(topic, tot, y)
                if tx and acc and per: add_audit(f"Notes — {topic}", desc, y, round(tx / acc, 1), per, tol=0.2, source=pg)
            continue
        if isinstance(tot, tuple):
            target = getval(tot[0], tot[1], y)
            cs = [nlatest(topic, cp, y) for cp in comps if nlatest(topic, cp, y) is not None]
            if target is None or not cs: continue
            if "(all components)" in desc and len(cs) < len(comps): continue
            s = sum(cs)
            if "sign ignored" in desc: s, target = abs(s), abs(target)
            tol_, kind_ = tol_kind(desc)
            add_audit(f"Notes — {topic}", desc, y, s, target, tol=tol_, source=pg, kind=kind_)


# ===== 1. KPIs and segments (on top, as requested)
section(wh, row, "KPIs and segments (as reported)", YEARS); row += 1
for t in TOP_TOPICS:
    row = note_block(wh, t, row, "Model")
# derived KPIs (formulas) — written after the statements exist? they only need note refs + IS refs (forward refs are fine in Excel)
DERIVED_AT = row
row += len(SP.DERIVED_KPIS) + 3

# ===== 2..6 statements
IS_NEG = set(SPG("IS_NEG_ROWS", SP.SUBTOTALS["IS"].get("Total operating expenses", []) + ["Total operating expenses", "Income tax expense"]))
NEG = {"IS": IS_NEG, "CI": set(), "BS": set(), "CF": set(), "EQ": set()}
def signed(stmt, lab, v): return (-v if lab in NEG[stmt] else v) if v is not None else None

def write_statement(stmt, title, years, subtotals, after=None, memo_rows=(), per_share=(), audit_title=None):
    global row
    section(wh, row, title, years); row += 1
    vals, order, gov = STMT[stmt]
    present = [lab for lab in order if any((lab, y) in vals for y in years)]
    if SPG("SKIP_EMPTY_ROWS", False): present = [lab for lab in present if lab in subtotals or any(latest(stmt, lab, y) is not None for y in years)]
    neg = NEG[stmt]
    for lab in present:
        is_sub = lab in subtotals
        fmt = DEC if (lab in per_share and "shares" not in lab.lower()) else NUM
        r = row
        wh.cell(row=r, column=2, value=lab).font = f_bold if is_sub else (f_ital if lab in memo_rows else f_norm)
        HROW[(stmt, lab)] = r
        if lab not in HROW: HROW[lab] = r
        if is_sub:
            comps = subtotals[lab]
            for y in years:
                parts, comp_sum = [], 0.0
                for comp in comps:
                    sign = 1
                    if isinstance(comp, tuple): comp, sign = comp
                    if sref(stmt, comp, y) is None or latest(stmt, comp, y) is None: continue
                    eff = sign * (-1 if comp in neg else 1) * (-1 if lab in neg else 1)
                    parts.append(("+" if eff > 0 else "-") + sref(stmt, comp, y))
                    comp_sum += sign * latest(stmt, comp, y)
                v = latest(stmt, lab, y)
                if parts:
                    put_formula(wh, r, y, "=" + "".join(parts).lstrip("+"), fmt, f_bold)
                    add_audit(f"Model — {audit_title or title}", f"{lab} = sum of components", y, comp_sum, v, source=src_text(stmt, lab, y))
                elif v is not None:
                    put_value(wh, r, y, signed(stmt, lab, v), fmt, f_blue_b)
                setref("Model", (stmt, lab), y, wh.cell(row=r, column=ycol(y)))
            style_subtotal_row(wh, r); row += 1
            def fn(y, lab=lab, rr=r, stmt=stmt):
                v = latest(stmt, lab, y)
                return f"={ycl(y)}{rr}-({signed(stmt, lab, v)})" if (v is not None and wh.cell(row=rr, column=ycol(y)).value not in (None,) and str(wh.cell(row=rr, column=ycol(y)).value).startswith("=")) else None
            check_row(wh, row, "Check vs reported", years, fn); row += 1
        else:
            for y in years:
                v = latest(stmt, lab, y)
                if v is not None: put_value(wh, r, y, signed(stmt, lab, v), fmt)
                setref("Model", (stmt, lab), y, wh.cell(row=r, column=ycol(y)))
            row += 1
        for a in (after or {}).get(lab, []):
            alab, afn, afmt, afont, *rest = a
            hline(alab, afn, afmt, afont, bold=bool(rest and rest[0] == "bold"), years=years)
    row += 1

# --- context handed to the company-specific analysis hooks in spec.py
class _Ctx: pass
ctx = _Ctx()
ctx.hline, ctx.subsection, ctx.sref, ctx.href, ctx.RN, ctx.growth, ctx.pct_of, ctx.latest, ctx.nlatest = hline, subsection, sref, href, RN, growth, pct_of, latest, nlatest
ctx.ycl, ctx.YEARS, ctx.BS_YEARS, ctx.FIRST_YEAR, ctx.HROW, ctx.SP = ycl, YEARS, BS_YEARS, FIRST_YEAR, HROW, SP
ctx.NUM, ctx.NUM1, ctx.DEC, ctx.PCT, ctx.PCT2 = NUM, NUM1, DEC, PCT, PCT2
ctx.f_norm, ctx.f_bold, ctx.f_ital, ctx.f_grey = f_norm, f_bold, f_ital, f_grey
ctx.check_row, ctx.add_audit, ctx.src_text, ctx.put_formula, ctx.put_value = check_row, add_audit, src_text, put_formula, put_value
ctx.ws = lambda: wh
def _row_get(): return row
def _row_set(v):
    global row
    row = v
ctx.row_get, ctx.row_set = _row_get, _row_set

# --- Income statement
def _default_is_after(c):
    return {
        "Net revenues": [("YoY growth %", growth(("IS", "Net revenues")), PCT, f_ital)],
        "Transaction and credit losses": [
            ("Transaction margin (net revenues − transaction expense − losses)", lambda y: f"={sref('IS','Net revenues',y)}+{sref('IS','Transaction expense',y)}+{sref('IS','Transaction and credit losses',y)}", NUM, f_bold, "bold"),
            ("Transaction margin %", lambda y: f"={href('Transaction margin (net revenues − transaction expense − losses)',y)}/{sref('IS','Net revenues',y)}", PCT, f_ital)],
        "Operating income": [("EBIT margin %", lambda y: f"={sref('IS','Operating income',y)}/{sref('IS','Net revenues',y)}", PCT, f_ital)],
        "Income tax expense": [("Effective tax rate %", lambda y: f"=IFERROR(-{sref('IS','Income tax expense',y)}/{sref('IS','Income before income taxes',y)},\"-\")", PCT, f_ital)],
        "Net income (loss)": [("Net margin %", lambda y: f"={sref('IS','Net income (loss)',y)}/{sref('IS','Net revenues',y)}", PCT, f_ital)],
        "EPS - Diluted": [("Diluted EPS growth %", growth(("IS", "EPS - Diluted")), PCT, f_ital),
                          ("Check: diluted EPS − net income / diluted shares (±0.01)", lambda y: f"=ROUND({sref('IS','EPS - Diluted',y)}-{sref('IS','Net income (loss)',y)}/{sref('IS','Weighted average shares - Diluted',y)},2)", DEC, f_grey)],
        "Weighted average shares - Diluted": [("YoY change in diluted shares %", growth(("IS", "Weighted average shares - Diluted")), PCT, f_ital)],
}
is_after = SPG("IS_AFTER", _default_is_after)(ctx)
write_statement("IS", "Income Statement", YEARS, SP.SUBTOTALS["IS"], after=is_after, per_share=SP.IS_PER_SHARE_ROWS)
for y in YEARS:
    ni, sh, eps = latest("IS", NI_LABEL, y), latest("IS", WASO_DIL_LABEL, y), latest("IS", EPS_DIL_LABEL, y)
    if ni and sh and eps: add_audit("Model — Income Statement", SPG("EPS_CHECK_DESC", "Diluted EPS = net income / diluted shares (±0.01)"), y, round(ni / (sh / SHARES_SCALE), 2), eps, tol=0.011, source=src_text("IS", EPS_DIL_LABEL, y), kind=SPG("EPS_CHECK_KIND", "check"))
HROW["Operating income (EBIT)"] = HROW[("IS", EBIT_LABEL)]
HROW["Diluted EPS (USD)"] = HROW[("IS", EPS_DIL_LABEL)]
HROW["Net revenues"] = HROW[("IS", REV_LABEL)]
HROW["Net income (loss)"] = HROW[("IS", NI_LABEL)]

def _default_is_analysis(c):
    global row
    subsection(wh, row, f"EBITDA and adjusted figures ({SP.UNITS})"); row += 1
    hline("Operating income (EBIT)", lambda y: f"={sref('IS','Operating income',y)}", bold=True)
    HROW["Operating income (EBIT)"] = HROW[("IS", "Operating income")]
    hline("D&A (cash flow statement)", lambda y: None)   # placeholder, filled after CF exists
    c.DA_ROW = row - 1
    hline("EBITDA", lambda y: f"={sref('IS','Operating income',y)}+{ycl(y)}{c.DA_ROW}", bold=True, sub=True)
    hline("EBITDA margin %", pct_of("EBITDA"), PCT, f_ital)
    hline("Stock-based compensation (cash flow statement)", lambda y: None)
    c.SBC_ROW = row - 1
    hline("EBITDA + SBC add-back", lambda y: f"={href('EBITDA',y)}+{ycl(y)}{c.SBC_ROW}", bold=True)
    hline("Restructuring and other add-back", lambda y: f"=-{sref('IS','Restructuring and other',y)}")
    hline("EBITDA excl. restructuring and other", lambda y: f"={href('EBITDA',y)}+{href('Restructuring and other add-back',y)}", bold=True)
    hline("EBITDA excl. restructuring margin %", pct_of("EBITDA excl. restructuring and other"), PCT, f_ital)
    for lab in ["Interest income", "Interest expense", "Net gains (losses) on strategic investments"]:
        hline(f"Other income (expense), net — of which {lab.lower()}", lambda y, lab=lab: f"={RN('Other income (expense), net (Note 7)', lab, y)}", font=f_ital)
    hline("Net income excl. strategic investment gains, after tax (at effective rate)", lambda y: f"={sref('IS','Net income (loss)',y)}-{href('Other income (expense), net — of which net gains (losses) on strategic investments',y)}*(1-{href('Effective tax rate %',y)})")
    row += 1
    subsection(wh, row, "Operating analysis (% of net revenues)"); row += 1
    for lab in ["Transaction expense", "Transaction and credit losses", "Customer support and operations", "Sales and marketing", "Technology and development", "General and administrative", "Restructuring and other"]:
        hline(f"{lab} % of net revenues", (lambda L_: (lambda y: f"=IFERROR(-{sref('IS',L_,y)}/{sref('IS','Net revenues',y)},\"-\")"))(lab), PCT, f_ital)
    hline("D&A % of net revenues", lambda y: f"={ycl(y)}{c.DA_ROW}/{sref('IS','Net revenues',y)}", PCT, f_ital)
    hline("Stock-based compensation % of net revenues", lambda y: f"={ycl(y)}{c.SBC_ROW}/{sref('IS','Net revenues',y)}", PCT, f_ital)
    row += 1
SPG("IS_ANALYSIS", _default_is_analysis)(ctx)
DA_ROW, SBC_ROW = ctx.DA_ROW, ctx.SBC_ROW
row = ctx.row_get()

# --- Comprehensive income
write_statement("CI", "Statement of Comprehensive Income", YEARS, SP.SUBTOTALS["CI"])

# --- Balance sheet
write_statement("BS", "Balance Sheet", BS_YEARS, SP.SUBTOTALS["BS"], memo_rows=SP.BS_MEMO_ROWS)
if ("BS", SHARES_OUT_LABEL) in HROW and SHARES_SCALE == 1: HROW["Shares outstanding at year end (m)"] = HROW[("BS", SHARES_OUT_LABEL)]
check_row(wh, row, "Check: total assets − total liabilities and equity", BS_YEARS, lambda y: f"={sref('BS','Total assets',y)}-{sref('BS',BS_TOTAL_LE,y)}" if latest("BS", "Total assets", y) is not None else None); row += 1
for y in BS_YEARS:
    add_audit("Model — Balance Sheet", "Total assets = total liabilities and equity", y, latest("BS", "Total assets", y), latest("BS", BS_TOTAL_LE, y), source=src_text("BS", "Total assets", y))
row += 1
def _default_bs_analysis(c):
    global row
    subsection(wh, row, f"Balance sheet analysis ({SP.UNITS})"); row += 1
    hline("Cash and investments (cash + short-term + long-term investments)", lambda y: f"={sref('BS','Cash and cash equivalents',y)}+{sref('BS','Short-term investments',y)}+{sref('BS','Long-term investments',y)}", bold=True, years=BS_YEARS)
    HROW["Cash and investments"] = HROW["Cash and investments (cash + short-term + long-term investments)"]
    hline("Current portion of term debt (in accrued expenses, per debt note)", lambda y: f"=-{RN('Debt (Note 12)','Less: current portion of term debt (in accrued expenses)',y)}", years=BS_YEARS)
    hline("Total financial debt (short-term debt + long-term debt + current portion of term debt)", lambda y: f"=N({sref('BS','Short-term debt / notes payable',y)})+{sref('BS','Long-term debt',y)}+N({href('Current portion of term debt (in accrued expenses, per debt note)',y)})", bold=True, years=BS_YEARS)
    HROW["Total financial debt"] = HROW["Total financial debt (short-term debt + long-term debt + current portion of term debt)"]
    hline("Net cash / (net debt) — cash and investments − financial debt", lambda y: f"={href('Cash and investments',y)}-{href('Total financial debt',y)}", bold=True, years=BS_YEARS, sub=True)
    hline("Net cash excl. long-term investments", lambda y: f"={sref('BS','Cash and cash equivalents',y)}+{sref('BS','Short-term investments',y)}-{href('Total financial debt',y)}", years=BS_YEARS)
    hline("Net customer funds position (funds receivable − funds payable)", lambda y: f"={sref('BS','Funds receivable and customer accounts',y)}-{sref('BS','Funds payable and amounts due to customers',y)}", years=BS_YEARS)
    hline("Total loans receivable (net + held for sale)", lambda y: f"={sref('BS','Loans and interest receivable, net of allowances',y)}+N({sref('BS','Loans and interest receivable, held for sale',y)})", years=BS_YEARS)
    hline("Goodwill and intangibles", lambda y: f"={sref('BS','Goodwill',y)}+{sref('BS','Intangible assets, net',y)}", years=BS_YEARS)
    hline("Tangible equity (total equity − goodwill − intangibles)", lambda y: f"={sref('BS','Total equity',y)}-{href('Goodwill and intangibles',y)}", years=BS_YEARS)
    hline("Book value per share (USD)", lambda y: f"={sref('BS','Total equity',y)}/{href('Shares outstanding at year end (m)',y)}", DEC, f_ital, years=BS_YEARS)
    hline("Net cash per share (USD)", lambda y: f"={href('Net cash / (net debt) — cash and investments − financial debt',y)}/{href('Shares outstanding at year end (m)',y)}", DEC, f_ital, years=BS_YEARS)
    hline("Treasury shares % of shares outstanding", lambda y: f"={sref('BS','Memo: treasury shares (millions)',y)}/{href('Shares outstanding at year end (m)',y)}", PCT, f_ital, years=BS_YEARS)
    hline("ROE % (net income / average total equity)", lambda y: f"=IFERROR({sref('IS','Net income (loss)',y)}/AVERAGE({sref('BS','Total equity',y)},{sref('BS','Total equity',y-1)}),\"-\")" if y - 1 in BS_YEARS else None, PCT, f_ital, years=BS_YEARS)
    hline("ROA % (net income / average total assets)", lambda y: f"=IFERROR({sref('IS','Net income (loss)',y)}/AVERAGE({sref('BS','Total assets',y)},{sref('BS','Total assets',y-1)}),\"-\")" if y - 1 in BS_YEARS else None, PCT, f_ital, years=BS_YEARS)
    hline("Net financial debt / EBITDA (x)", lambda y: f"=-{href('Net cash / (net debt) — cash and investments − financial debt',y)}/{href('EBITDA',y)}", DEC, f_ital, years=BS_YEARS)
    row += 1
SPG("BS_ANALYSIS", _default_bs_analysis)(ctx)
row = ctx.row_get()

# --- Cash flow (section totals = rows between totals)
cf_vals, cf_order, cf_gov = STMT["CF"]
cf_present = [lab for lab in cf_order if any((lab, y) in cf_vals for y in YEARS)]
flow_rows = [lab for lab in cf_present if lab not in SP.CF_NON_FLOW_ROWS]
CF_SUB, prev_end = {}, 0
for tot in SP.CF_SECTION_TOTALS:
    i = flow_rows.index(tot); CF_SUB[tot] = flow_rows[prev_end:i]; prev_end = i + 1
CF_SUB[SP.CF_NET_CHANGE] = SP.CF_SECTION_TOTALS + [SP.CF_FX]
CF_SUB[SP.CF_EOP] = [SP.CF_BOP, SP.CF_NET_CHANGE]
CF_SUB[SP.CF_RECON_TOTAL] = SP.CF_RECON_PARTS
write_statement("CF", "Cash Flow Statement", YEARS, CF_SUB, memo_rows=SP.CF_NON_FLOW_ROWS)
check_row(wh, row, "Check: cash at beginning of period − prior year cash at end of period", YEARS, lambda y: f"={sref('CF',SP.CF_BOP,y)}-{sref('CF',SP.CF_EOP,y-1)}" if y > FIRST_YEAR and latest("CF", SP.CF_BOP, y) is not None else None); row += 1
check_row(wh, row, "Check: reconciliation total − cash, equivalents and restricted cash at end of period", YEARS, lambda y: f"={sref('CF',SP.CF_RECON_TOTAL,y)}-{sref('CF',SP.CF_EOP,y)}" if latest("CF", SP.CF_RECON_TOTAL, y) is not None else None); row += 1
check_row(wh, row, "Check: reconciliation cash and cash equivalents − balance sheet cash", YEARS, lambda y: f"={sref('CF',SP.CF_RECON_PARTS[0],y)}-{sref('BS','Cash and cash equivalents',y)}" if latest("BS", "Cash and cash equivalents", y) is not None else None); row += 1
for y in YEARS:
    if y > FIRST_YEAR: add_audit("Model — Cash Flow", "Cash BoP = prior year cash EoP", y, latest("CF", SP.CF_BOP, y), latest("CF", SP.CF_EOP, y - 1), source=src_text("CF", SP.CF_BOP, y))
    add_audit("Model — Cash Flow", "Reconciliation total = cash, equivalents and restricted cash at end of period", y, latest("CF", SP.CF_RECON_TOTAL, y), latest("CF", SP.CF_EOP, y), source=src_text("CF", SP.CF_EOP, y))
row += 1
# fill the D&A / SBC placeholders now that CF rows exist
for y in YEARS:
    if sref("CF", CF_DA_LABEL, y): put_formula(wh, DA_ROW, y, f"={sref('CF',CF_DA_LABEL,y)}")
    if sref("CF", CF_SBC_LABEL, y): put_formula(wh, SBC_ROW, y, f"={sref('CF',CF_SBC_LABEL,y)}")
HROW["Purchases of property and equipment (capex)"] = HROW[("CF", CAPEX_LABEL)]
if ("CF", BUYBACK_LABEL) in HROW: HROW["Purchases of treasury stock (buybacks)"] = HROW[("CF", BUYBACK_LABEL)]
HROW["Net cash provided by operating activities"] = HROW[("CF", OCF_LABEL)]
ctx.DA_ROW, ctx.SBC_ROW = DA_ROW, SBC_ROW
def _default_cf_analysis(c):
    global row
    subsection(wh, row, f"Cash flow analysis ({SP.UNITS})"); row += 1
    hline("OCF / EBITDA %", lambda y: f"={sref('CF','Net cash provided by operating activities',y)}/{href('EBITDA',y)}", PCT, f_ital)
    hline("Memo: originations − proceeds of loans held for sale inside OCF", lambda y: f"=N({sref('CF','Originations of loans receivable, held for sale',y)})+N({sref('CF','Proceeds from repayments and sales of loans receivable, originally classified as held for sale',y)})" if sref('CF','Originations of loans receivable, held for sale',y) else None, NUM, f_grey)
    hline("Capex (purchases of property and equipment)", lambda y: f"={sref('CF','Purchases of property and equipment',y)}")
    hline("Capex % of net revenues", lambda y: f"=-{sref('CF','Purchases of property and equipment',y)}/{sref('IS','Net revenues',y)}", PCT, f_ital)
    hline("Capex / D&A (x)", lambda y: f"=-{sref('CF','Purchases of property and equipment',y)}/{ycl(y)}{c.DA_ROW}", DEC, f_ital)
    hline("Free cash flow (OCF − capex)", lambda y: f"={sref('CF','Net cash provided by operating activities',y)}+{sref('CF','Purchases of property and equipment',y)}", bold=True, sub=True)
    hline("FCF margin %", pct_of("Free cash flow (OCF − capex)"), PCT, f_ital)
    hline("FCF growth %", growth("Free cash flow (OCF − capex)"), PCT, f_ital)
    hline("FCF conversion % (FCF / net income)", lambda y: f"={href('Free cash flow (OCF − capex)',y)}/{sref('IS','Net income (loss)',y)}", PCT, f_ital)
    hline("FCF − SBC", lambda y: f"={href('Free cash flow (OCF − capex)',y)}-{ycl(y)}{c.SBC_ROW}")
    hline("FCF per diluted share (USD)", lambda y: f"={href('Free cash flow (OCF − capex)',y)}/{sref('IS','Weighted average shares - Diluted',y)}", DEC, f_ital)
    hline("Shareholder returns (buybacks + dividends)", lambda y: f"={sref('CF','Purchases of treasury stock',y)}+N({sref('CF','Payments of dividends to stockholders',y)})", bold=True)
    hline("Shareholder returns % of FCF", lambda y: f"=-{href('Shareholder returns (buybacks + dividends)',y)}/{href('Free cash flow (OCF − capex)',y)}", PCT, f_ital)
    hline("Net change in financial debt (borrowings − repayments)", lambda y: f"={sref('CF','Borrowings under financing arrangements',y)}+{sref('CF','Repayments under financing arrangements',y)}")
    hline("Cash taxes / income tax expense %", lambda y: f"=IFERROR({sref('CF','Supplemental: cash paid for income taxes, net',y)}/-{sref('IS','Income tax expense',y)},\"-\")", PCT, f_ital)
    row += 1
SPG("CF_ANALYSIS", _default_cf_analysis)(ctx)
row = ctx.row_get()

# --- Equity movements
write_statement("EQ", SPG("EQ_TITLE", "Stockholders' Equity — movements (shares in millions)"), YEARS, SP.SUBTOTALS.get("EQ", {}), memo_rows=SPG("EQ_MEMO_ROWS", ["Shares outstanding at end of period (millions)"]))
def _default_eq_checks(c):
    prev_sh = getattr(S, "SHARES_OUTSTANDING_2015", None)
    for y in YEARS:
        end = latest("EQ", "Shares outstanding at end of period (millions)", y)
        iss, rep_ = latest("EQ", "Shares issued under stock-based awards, net (millions of shares)", y), latest("EQ", "Common stock repurchased (millions of shares)", y)
        if prev_sh is not None and end is not None and iss is not None and rep_ is not None:
            add_audit("Model — Equity", "Shares outstanding roll-forward: prior + issued + repurchased (±1.5m, rounding/reissuance)", y, prev_sh + iss + rep_, end, tol=1.5, source=src_text("EQ", "Shares outstanding at end of period (millions)", y))
        prev_sh = end
SPG("EQ_CHECKS", _default_eq_checks)(ctx)
row = ctx.row_get()

# --- derived KPIs block (placed under the KPI section, formulas referencing the statements below)
r0 = DERIVED_AT
subsection(wh, r0, "Derived KPIs (formulas)"); r0 += 1
for lab, fn, fmt in SP.DERIVED_KPIS:
    wh.cell(row=r0, column=2, value=lab).font = f_ital
    if lab not in HROW: HROW[lab] = r0
    for y in YEARS:
        try: f = fn(y, sref, RN, href)
        except Exception: f = None
        if f and "None" not in f:
            if not f.startswith("=IFERROR"): f = "=IFERROR(" + f[1:] + ',"-")'
            put_formula(wh, r0, y, f, fmt, f_ital)
    r0 += 1
for lab, key in SPG("HROW_ALIASES", [("Total payment volume — TPV (USD m)", ("Key metrics (MD&A)", "Total payment volume - TPV (USD millions)")),
                 ("Active accounts (m, period end)", ("Key metrics (MD&A)", "Active accounts at period end (millions)"))]):
    rr = None
    for (sh, k, y), ref in REF.items():
        if sh == "Model" and k == key: rr = int(ref.split("$")[-1]); break
    if rr: HROW[lab] = rr

# ---------------------------------------------------------------------------------------------- Cross-statement checks
for a_s, a_l, b_s, b_l, desc in SP.CROSS_CHECKS:
    for y in YEARS:
        a, b = getval(a_s, a_l, y), getval(b_s, b_l, y)
        if a is None or b is None: continue
        if "sign ignored" in desc: a, b = abs(a), abs(b)
        if "Paidy" in desc or "(info" in desc:
            AUDIT.append(dict(section="Cross-statement", check=desc, year=y, excel=a, reported=b, diff=round(a - b, 2), status="INFO", source="")); continue
        add_audit("Cross-statement", desc, y, a, b, source=src_text(a_s, a_l, y) if not a_s.startswith("NOTE:") else "")

# ---------------------------------------------------------------------------------------------- Highlights sheet
if H is not None and getattr(H, "HIGHLIGHTS", None):
    wg = wb.create_sheet("Highlights")
    wg.sheet_view.showGridLines = False
    wg.column_dimensions["A"].width = 2.9; wg.column_dimensions["B"].width = 150
    wg["B2"] = f"{SP.SHORT} — Highlights by fiscal year (from the annual reports)"; wg["B2"].font = f_title
    wg["B3"] = getattr(H, "SOURCE_NOTE", ""); wg["B3"].font = f_grey
    r = 5
    for y in sorted(H.HIGHLIGHTS.keys(), reverse=True):
        c = wg.cell(row=r, column=2, value=f"FY {y}"); c.font = f_hdr; c.fill = fill_hdr; r += 1
        for b in H.HIGHLIGHTS[y]:
            c = wg.cell(row=r, column=2, value=f"• {b}"); c.font = f_norm; c.alignment = Alignment(wrap_text=True, vertical="top")
            wg.row_dimensions[r].height = 13.5 * (len(b) // 165 + 1) + 2
            r += 1
        r += 1

# ---------------------------------------------------------------------------------------------- Notes sheet
wn = wb.create_sheet("Notes")
wn.sheet_view.showGridLines = False
wn.column_dimensions["A"].width = 2.9; wn.column_dimensions["B"].width = 14; wn.column_dimensions["C"].width = 78; wn.column_dimensions["D"].width = 34; wn.column_dimensions["E"].width = 46
wn["B2"] = f"{SP.SHORT} — Notes, sources and methodology"; wn["B2"].font = f_title
r = 4
def ntitle(r, text):
    for col in range(2, 6): wn.cell(row=r, column=col).fill = fill_hdr
    wn.cell(row=r, column=2, value=text).font = f_hdr
ntitle(r, "Sources"); r += 1
for h, col in zip(["Report", "File (input folder)", "Years covered", "Statement pages (PDF)"], range(2, 6)):
    wn.cell(row=r, column=col, value=h).font = f_bold
r += 1
for rep in rep_desc:
    Rp = REPORTS[rep]
    for col, v in zip(range(2, 6), [rep, f"{SP.SOURCE_FOLDER}/{Rp['file']}", f"P&L/CF {min(Rp['years'])}-{max(Rp['years'])}; BS {min(Rp['bs_years'])}-{max(Rp['bs_years'])}", "; ".join(f"{k} {v}" for k, v in Rp["pages"].items())]):
        wn.cell(row=r, column=col, value=v).font = f_norm
    r += 1
r += 1
ntitle(r, "Methodology and presentation changes"); r += 1
def ntext(r, label, t):
    lc = wn.cell(row=r, column=2, value=label); lc.font = f_bold; lc.alignment = Alignment(vertical="top")
    c = wn.cell(row=r, column=3, value=t); c.font = f_norm; c.alignment = Alignment(wrap_text=True, vertical="top")
    wn.merge_cells(start_row=r, start_column=3, end_row=r, end_column=5)
    wn.row_dimensions[r].height = 14 * (len(t) // 150 + 1) + 6
for i, t in enumerate(SP.PRESENTATION_NOTES, 1):
    ntext(r, f"Note {i}", t); r += 1
r += 1
ntitle(r, "Conventions"); r += 1
for t in ["Blue font = figure transcribed from the annual report (hard-coded). Black = formula. Blue on yellow = input to be set by the analyst.",
          "Costs are shown negative. '—' in the report is entered as 0; a line not presented in a given year is left blank.",
          "Every subtotal is a SUM formula over the lines above; the grey 'Check vs reported' row underneath subtracts the figure printed in the report and turns red if it is not zero. The 'Audit' sheet lists every check with its source page.",
          "The 'Audit' sheet also compares every figure that appears in more than one annual report; any difference is flagged RESTATED with both values (the most recent report is used in the model)."]:
    ntext(r, "", t); r += 1

# ---------------------------------------------------------------------------------------------- cross-report consistency
for stmt, title in [("IS", "Income Statement"), ("CI", "Comprehensive Income"), ("BS", "Balance Sheet"), ("CF", "Cash Flow"), ("EQ", "Equity")]:
    vals, order, gov = STMT[stmt]
    for (lab, y), lst in vals.items():
        if len(lst) < 2: continue
        latest_rep, latest_v = lst[0]
        for rep, v in lst[1:]:
            tol = 0.011 if lab in SP.IS_PER_SHARE_ROWS and "EPS" in lab else 0.5
            add_audit(f"Cross-report — {title}", f"{lab}: {latest_rep} vs {rep}", y, latest_v, v, tol=tol, source=f"{latest_rep} p.{REPORTS[latest_rep]['pages'].get(stmt,'')} vs {rep} p.{REPORTS[rep]['pages'].get(stmt,'')}", kind="cross-report")
for topic, (vals, order, pages, gov) in NOTE.items():
    for (lab, y), lst in vals.items():
        if len(lst) < 2: continue
        latest_rep, latest_v = lst[0]
        for rep, v in lst[1:]:
            tol = 0.5 if not (is_pct(lab) or is_dec(lab)) else 0.051
            add_audit(f"Cross-report — Notes: {topic}", f"{lab}: {latest_rep} vs {rep}", y, latest_v, v, tol=tol, source=f"{latest_rep} p.{pages.get(latest_rep)} vs {rep} p.{pages.get(rep)}", kind="cross-report")

# ---------------------------------------------------------------------------------------------- Audit sheet
wa = wb.create_sheet("Audit")
wa.sheet_view.showGridLines = False
for col, w in zip("ABCDEFGHI", [2.9, 46, 78, 8, 14, 14, 12, 11, 46]): wa.column_dimensions[col].width = w
wa["B2"] = f"{SP.SHORT} — Audit of transcribed data"; wa["B2"].font = f_title
n_ok = sum(1 for a in AUDIT if a["status"] == "OK"); n_diff = sum(1 for a in AUDIT if a["status"] == "DIFF")
n_rest = sum(1 for a in AUDIT if a["status"] == "RESTATED"); n_info = sum(1 for a in AUDIT if a["status"] == "INFO")
for rr, (k, v) in enumerate([("Checks", len(AUDIT)), ("OK", n_ok), ("DIFF (needs review)", n_diff), ("RESTATED (figure changed in a later report; latest used)", n_rest), ("INFO", n_info)], start=4):
    wa[f"B{rr}"] = k; wa[f"C{rr}"] = v; wa[f"B{rr}"].font = f_bold; wa[f"C{rr}"].font = f_red if (k.startswith("DIFF") and v) else f_bold; wa[f"C{rr}"].alignment = Alignment(horizontal="left")
r = 10
for col, h in enumerate(["Section", "Check", "Year", "Excel / computed", "Reported", "Difference", "Status", "Source"], start=2):
    c = wa.cell(row=r, column=col, value=h); c.font = f_hdr; c.fill = fill_hdr
r += 1
order_status = {"DIFF": 0, "RESTATED": 1, "INFO": 2, "OK": 3}
for a in sorted(AUDIT, key=lambda a: (order_status[a["status"]], a["section"], a["check"], a["year"])):
    for col, v in enumerate([a["section"], a["check"], a["year"], a["excel"], a["reported"], a["diff"], a["status"], a["source"]], start=2):
        c = wa.cell(row=r, column=col, value=v); c.font = f_norm
        if col in (5, 6, 7): c.number_format = DEC; c.alignment = RIGHT
    wa.cell(row=r, column=8).fill = {"OK": fill_ok, "DIFF": fill_bad, "RESTATED": fill_warn, "INFO": fill_sub}[a["status"]]
    r += 1
wa.freeze_panes = "B11"; wa.auto_filter.ref = f"B10:I{r-1}"

# ---------------------------------------------------------------------------------------------- Cockpit / Assumptions / Valuation
FC_YEARS = [YEARS[-1] + i for i in range(1, 6)]
last = YEARS[-1]
def HREF(lab, y):
    r_ = HROW.get(lab); return f"Model!{ycl(y)}{r_}" if r_ else None
wc = wb.create_sheet("Cockpit", 0)
wc.sheet_view.showGridLines = False
for col, w in zip("ABCDEFGHIJKLM", [2.9, 38, 11, 11, 11, 11, 3, 46, 11, 11, 11, 11, 11]): wc.column_dimensions[col].width = w
wc["B2"] = f"{SP.SHORT} — Cockpit"; wc["B2"].font = f_title
wc["B3"] = f"{SP.COMPANY} | {SP.TICKER} | {SP.UNITS}"; wc["B3"].font = f_grey
def block_header(ws_, r, c1, c2, text):
    for col in range(c1, c2 + 1):
        c = ws_.cell(row=r, column=col); c.fill = fill_hdr; c.font = f_hdr; c.border = b_med_bottom
    ws_.cell(row=r, column=c1, value=text).alignment = Alignment(horizontal="left")
block_header(wc, 5, 2, 6, f"Capitalisation table ({SP.UNITS})")
rows = [("Share price (USD) — input", None, True), ("(x) Shares outstanding (m)", f"={HREF('Shares outstanding at year end (m)', last)}", False),
        ("Market cap", '=IF($D$6="","-",D6*D7)', False), ("(+) Financial debt", f"={HREF('Total financial debt', last)}", False),
        ("(−) Cash and investments", f"=-{HREF('Cash and investments', last)}", False), ("Enterprise value", '=IF($D$6="","-",SUM(D8:D10))', False)]
for i, (lab, f, inp) in enumerate(rows, start=6):
    sub = lab in ("Market cap", "Enterprise value")
    wc.cell(row=i, column=2, value=lab).font = f_bold if sub else f_norm
    c = wc.cell(row=i, column=4, value=f); c.number_format = DEC if "price" in lab else NUM; c.font = f_bold if sub else f_norm; c.alignment = RIGHT
    if sub:
        for col in range(2, 7): wc.cell(row=i, column=col).fill = fill_sub; wc.cell(row=i, column=col).border = b_sub
    if inp: c.fill = fill_in; c.font = f_blue; c.border = b_box
wc["E7"] = f"as of 31-Dec-{last}"; wc["E7"].font = f_grey
block_header(wc, 13, 2, 6, "Multiples @ current market value")
for j, y in enumerate(YEARS[-3:]):
    c = wc.cell(row=14, column=4 + j, value=f"FY {y}"); c.font = f_bold; c.alignment = RIGHT; c.fill = fill_sect; c.border = b_bottom
wc["B14"].fill = fill_sect; wc["B14"].border = b_bottom; wc["C14"].fill = fill_sect; wc["C14"].border = b_bottom
mult = [("EV / EBITDA (x)", lambda y: f"$D$11/{HREF('EBITDA', y)}"), ("EV / EBIT (x)", lambda y: f"$D$11/{HREF('Operating income (EBIT)', y)}"),
        ("P / E (x)", lambda y: f"$D$6/{HREF('Diluted EPS (USD)', y)}"), ("FCF yield % (FCF / market cap)", lambda y: f"{HREF('Free cash flow (OCF − capex)', y)}/$D$8"),
        ("EV / net revenues (x)", lambda y: f"$D$11/{HREF('Net revenues', y)}")]
mult += [(lab, (lambda L_: (lambda y: f"$D$11/{HREF(L_, y)}"))(key)) for lab, key in SPG("COCKPIT_EXTRA_MULTIPLES", [("EV / TPV %", "Total payment volume — TPV (USD m)")])]
for i, (lab, fn) in enumerate(mult, start=15):
    wc.cell(row=i, column=2, value=lab).font = f_norm
    for j, y in enumerate(YEARS[-3:]):
        c = wc.cell(row=i, column=4 + j, value=f'=IF($D$6="","-",IFERROR({fn(y)},"-"))'); c.number_format = PCT if "%" in lab else DEC; c.font = f_norm; c.alignment = RIGHT
wc["B21"] = "Enter the share price in D6 to populate market cap, EV and multiples."; wc["B21"].font = f_grey
block_header(wc, 23, 2, 6, "Valuation (to be completed by the analyst)")
for j, s in enumerate(["Downside", "Base", "Upside"]):
    c = wc.cell(row=24, column=4 + j, value=s); c.font = f_bold; c.alignment = RIGHT; c.fill = fill_sect; c.border = b_bottom
wc["B24"].fill = fill_sect; wc["B24"].border = b_bottom; wc["C24"].fill = fill_sect; wc["C24"].border = b_bottom
for i, lab in enumerate(["Levered FCF (target year)", "(/) Target FCF yield", "Equity value", "Upside / (downside) to current", "Discount rate", "Equity value (today)", "Risk / reward"], start=25):
    wc.cell(row=i, column=2, value=lab).font = f_norm
    for j in range(3):
        c = wc.cell(row=i, column=4 + j); c.fill = fill_in; c.border = b_box; c.font = f_blue
KF_YEARS = YEARS[-5:]
block_header(wc, 5, 8, 8 + len(KF_YEARS), f"Key financials ({SP.UNITS})")
for j, y in enumerate(KF_YEARS):
    c = wc.cell(row=6, column=9 + j, value=f"FY {y}"); c.font = f_bold; c.alignment = RIGHT; c.fill = fill_sect; c.border = b_bottom
wc["H6"].fill = fill_sect; wc["H6"].border = b_bottom
kf = SPG("COCKPIT_KEY_FINANCIALS", [("Net revenues", "Net revenues"), ("YoY growth %", "YoY growth %"), ("Transaction margin %", "Transaction margin %"), ("EBITDA", "EBITDA"), ("EBITDA margin %", "EBITDA margin %"),
      ("Operating income (EBIT)", "Operating income (EBIT)"), ("EBIT margin %", "EBIT margin %"), ("Net income (loss)", "Net income (loss)"), ("Diluted EPS (USD)", "Diluted EPS (USD)"),
      ("Net cash provided by operating activities", "Net cash provided by operating activities"), ("Free cash flow", "Free cash flow (OCF − capex)"), ("FCF margin %", "FCF margin %"),
      ("Purchases of treasury stock (buybacks)", "Purchases of treasury stock (buybacks)"), ("Net cash / (net debt)", "Net cash / (net debt) — cash and investments − financial debt"),
      ("Total payment volume (TPV)", "Total payment volume — TPV (USD m)"), ("TPV growth %", "TPV growth %"), ("Active accounts (m, period end)", "Active accounts (m, period end)"),
      ("Take rate % (transaction revenues / TPV)", "Take rate % (transaction revenues / TPV)")])
for i, (short, lab) in enumerate(kf, start=7):
    bold = lab in SPG("COCKPIT_BOLD", ("Net revenues", "EBITDA", "Net income (loss)", "Free cash flow (OCF − capex)"))
    wc.cell(row=i, column=8, value=short).font = f_ital if "%" in lab else (f_bold if bold else f_norm)
    for j, y in enumerate(KF_YEARS):
        rf = HREF(lab, y)
        if rf:
            c = wc.cell(row=i, column=9 + j, value=f"={rf}"); c.font = f_ital if "%" in lab else (f_bold if bold else f_norm); c.alignment = RIGHT
            c.number_format = (PCT2 if "Take rate" in lab else PCT) if "%" in lab else (DEC if ("EPS" in lab or "(x)" in lab) else NUM)
    if bold:
        for col in range(8, 9 + len(KF_YEARS)): wc.cell(row=i, column=col).fill = fill_sub; wc.cell(row=i, column=col).border = b_sub

wsa = wb.create_sheet("Assumptions", 1)
wsa.sheet_view.showGridLines = False
wsa.column_dimensions["A"].width = 2.9; wsa.column_dimensions["B"].width = 48; wsa.column_dimensions["C"].width = 2.9
wsa["B2"] = SP.SHORT; wsa["B2"].font = f_title; wsa["D2"] = "SCENARIO SELECTION ->"; wsa["D2"].font = f_bold
wsa["H2"] = 1; wsa["H2"].fill = fill_in; wsa["H2"].font = f_blue_b; wsa["H2"].border = b_box
wsa["H3"] = '=IF(H2=1,"Base Case",IF(H2=2,"Bull Case","Bear Case"))'; wsa["H3"].font = f_bold
wsa["B3"] = "Model assumptions (skeleton — drivers to be set by the analyst)"; wsa["B3"].font = f_grey
for j, h in enumerate([f"FY {last}A"] + [f"FY {y}E" for y in FC_YEARS]):
    c = wsa.cell(row=5, column=4 + j, value=h); c.font = f_hdr; c.fill = fill_hdr; c.alignment = RIGHT; c.border = b_med_bottom
    wsa.column_dimensions[L(4 + j)].width = 11
wsa["B5"] = "Assumptions P&L / cash flow"; wsa["B5"].font = f_hdr; wsa["B5"].fill = fill_hdr; wsa["C5"].fill = fill_hdr; wsa["B5"].border = b_med_bottom; wsa["C5"].border = b_med_bottom
drivers = SPG("ASSUMPTION_DRIVERS", [("TPV growth %", "TPV growth %"), ("Take rate % (transaction revenues / TPV)", "Take rate % (transaction revenues / TPV)"), ("Other value added services growth %", "Other value added services growth %"),
           ("Transaction expense rate % (of TPV)", "Transaction expense rate % (of TPV)"), ("Transaction and credit loss rate % (of TPV)", "Transaction and credit loss rate % (of TPV)"),
           ("Customer support and operations % of net revenues", "Customer support and operations % of net revenues"), ("Sales and marketing % of net revenues", "Sales and marketing % of net revenues"),
           ("Technology and development % of net revenues", "Technology and development % of net revenues"), ("General and administrative % of net revenues", "General and administrative % of net revenues"),
           ("D&A % of net revenues", "D&A % of net revenues"), ("Stock-based compensation % of net revenues", "Stock-based compensation % of net revenues"),
           ("Effective tax rate %", "Effective tax rate %"), ("Capex % of net revenues", "Capex % of net revenues"), ("Buybacks (USD m)", None), ("Dividends per share (USD)", None)])
r = 7
for lab, hist in drivers:
    wsa.cell(row=r, column=2, value=lab).font = f_bold
    if hist and HREF(hist, last):
        c = wsa.cell(row=r, column=4, value=f"={HREF(hist, last)}"); c.number_format = (PCT2 if "rate %" in lab and "tax" not in lab else PCT) if "%" in lab else (DEC if "(USD)" in lab or "(x)" in lab else NUM); c.font = f_norm; c.alignment = RIGHT
    for j in range(len(FC_YEARS)):
        c = wsa.cell(row=r, column=5 + j, value=f"=OFFSET({L(5+j)}{r},$H$2,)"); c.number_format = PCT if "%" in lab else (DEC if "(USD)" in lab or "(x)" in lab else NUM); c.font = f_norm; c.alignment = RIGHT
    for k, sc in enumerate(["Base Case", "Bull Case", "Bear Case"], start=1):
        wsa.cell(row=r + k, column=2, value=sc).font = f_norm
        for j in range(len(FC_YEARS)):
            c = wsa.cell(row=r + k, column=5 + j); c.fill = fill_in; c.border = b_box; c.number_format = PCT if "%" in lab else (DEC if "(USD)" in lab or "(x)" in lab else NUM); c.font = f_blue
    r += 5

# ---------------------------------------------------------------------------------------------- Valuation (same structure as reference/Uber Tech Model VF.xlsx)
# Left: DCF on FCF with exit multiple, WACC/multiple inputs, sensitivity data table below.
# Right: current valuation metrics (at today's price) and valuation metrics per forecast year.
from openpyxl.worksheet.formula import DataTableFormula
wv = wb.create_sheet("Valuation")
wv.sheet_view.showGridLines = False
for col, w in zip("ABCDEFGHIJKLMNOPQRSTUVW", [2.9, 40, 9, 9, 9, 9, 11, 11, 11, 11, 11, 11, 11, 3, 30, 12, 3, 30, 11, 11, 11, 11, 11]):
    wv.column_dimensions[col].width = w
VY = [last] + FC_YEARS                      # H = FY2025A, I..M = FY2026E..FY2030E
VCOL = {y: 8 + i for i, y in enumerate(VY)}
def vc(y): return L(VCOL[y])
def dark(ws_, r, c1, c2):
    for col in range(c1, c2 + 1):
        c = ws_.cell(row=r, column=col); c.fill = fill_hdr; c.font = f_hdr; c.border = b_med_bottom
# scenario header
dark(wv, 2, 2, 13); dark(wv, 3, 2, 13)
wv["B2"] = SP.SHORT; wv["F2"] = "SCENARIO SELECTION ->"; wv["H2"] = "=Assumptions!H2"; wv["H2"].alignment = RIGHT
wv["B3"] = "Valuation"; wv["B3"].font = Font(name=FONT, size=10, bold=True, italic=True, color="FFFFFF")
wv["H3"] = "=Assumptions!H3"; wv["H3"].font = Font(name=FONT, size=10, bold=True, italic=True, color="FFFFFF"); wv["H3"].alignment = RIGHT
# period index + years
for i, y in enumerate(FC_YEARS, start=1):
    c = wv.cell(row=5, column=VCOL[y], value=i); c.font = f_grey; c.alignment = RIGHT
for col in range(2, 14):
    c = wv.cell(row=6, column=col); c.fill = fill_sect; c.border = b_bottom; c.font = f_bold
wv["B6"] = f"VALUATION ({SP.UNITS})"
for y in VY:
    c = wv.cell(row=6, column=VCOL[y], value=f"FY {y}{'A' if y == last else 'E'}"); c.alignment = RIGHT
def vrow(r, label, bold=False, sub=False):
    wv.cell(row=r, column=2, value=label).font = f_bold if bold else f_norm
    if sub:
        for col in range(2, 14): wv.cell(row=r, column=col).fill = fill_sub; wv.cell(row=r, column=col).border = b_sub
def vinput(r, y, fmt=NUM):
    c = wv.cell(row=r, column=VCOL[y]); c.fill = fill_in; c.border = b_box; c.font = f_blue; c.number_format = fmt; c.alignment = RIGHT
def vlink(r, y, formula, fmt=NUM, font=f_norm):
    c = wv.cell(row=r, column=VCOL[y], value=formula); c.number_format = fmt; c.font = font; c.alignment = RIGHT
# DCF rows
vrow(7, "EBITDA", bold=True); vrow(8, "Taxes"); vrow(9, "Change in Working Capital"); vrow(10, "Other Balance Sheet Changes")
vrow(11, "Operating Cash Flow", bold=True)
vrow(13, "Maintenance CapEx"); vrow(14, "Growth CapEx")
vrow(15, "Free Cash Flow", bold=True, sub=True)
vrow(16, "WACC"); vrow(18, "Discount Factor")
vrow(20, "Terminal Value - on FCF (exit multiple)"); vrow(21, "UFCF plus TV"); vrow(22, "PV of UFCF plus TV", bold=True)
vrow(23, "Enterprise Value", bold=True); vrow(24, "Less Current Net Debt / (add net cash)")
vrow(25, "Equity Value", bold=True, sub=True); vrow(26, "Shares Outstanding (m)")
vrow(27, "Equity Value per Share in USD", bold=True); vrow(28, "Current Share Price (Cockpit)"); vrow(29, "Upside / (downside)", bold=True)
# FY2025A column: links to the Model (historical reference)
vlink(7, last, f"={HREF('EBITDA', last)}", font=f_norm)
vlink(8, last, f"={HREF(TAX_LABEL, last) or HREF('Income tax expense', last)}")
vlink(9, last, "=0"); vlink(10, last, "=0")
vlink(11, last, f"={vc(last)}7+{vc(last)}8+{vc(last)}9+{vc(last)}10", font=f_bold)
vlink(13, last, f"={HREF('Purchases of property and equipment (capex)', last)}"); vlink(14, last, "=0")
vlink(15, last, f"={vc(last)}11+{vc(last)}13+{vc(last)}14", font=f_bold)
wv.cell(row=4, column=VCOL[last], value="reference (historical)").font = f_grey
# forecast columns: inputs to be linked to the forecast built from Assumptions
for y in FC_YEARS:
    for r in (7, 8, 9, 10, 13, 14): vinput(r, y)
    vlink(11, y, f"={vc(y)}7+{vc(y)}8+{vc(y)}9+{vc(y)}10", font=f_bold)
    vlink(15, y, f"={vc(y)}11+{vc(y)}13+{vc(y)}14", font=f_bold)
    vlink(18, y, f"=1/(1+$F$16)^{vc(y)}5", DEC)
    vlink(21, y, f"={vc(y)}15+N({vc(y)}20)")
    vlink(22, y, f"={vc(y)}21*{vc(y)}18", font=f_bold)
wv["F16"] = 0.10; wv["F16"].fill = fill_in; wv["F16"].border = b_box; wv["F16"].font = f_blue; wv["F16"].number_format = "0.0%"
wv["F20"] = 15; wv["F20"].fill = fill_in; wv["F20"].border = b_box; wv["F20"].font = f_blue; wv["F20"].number_format = "0.0x"
wv["G16"] = "<- input"; wv["G16"].font = f_grey; wv["G20"] = "<- exit multiple (x FCF)"; wv["G20"].font = f_grey
yl = FC_YEARS[-1]
vlink(20, yl, f"={vc(yl)}15*$F$20")
vlink(23, yl, f"=SUM({vc(FC_YEARS[0])}22:{vc(yl)}22)", font=f_bold)
vlink(24, yl, f"=-{HREF('Net cash / (net debt) — cash and investments − financial debt', last)}")
vlink(25, yl, f"={vc(yl)}23-{vc(yl)}24", font=f_bold)
vlink(26, yl, f"={HREF('Shares outstanding at year end (m)', last)}")
vlink(27, yl, f"=IFERROR({vc(yl)}25/{vc(yl)}26,0)", DEC, f_bold)
vlink(28, yl, "=Cockpit!D6", DEC)
vlink(29, yl, f'=IF(N({vc(yl)}28)=0,"-",{vc(yl)}27/{vc(yl)}28-1)', PCT, f_bold)
wv["B31"] = "Forecast cells in yellow: link them to the forecast columns of the Model (built from Assumptions) or type them."; wv["B31"].font = f_grey

# --- sensitivity: WACC (rows) x exit multiple (columns) on equity value per share — Excel data table
SR = 33
for col in range(2, 14):
    c = wv.cell(row=SR, column=col); c.fill = fill_sect; c.border = b_bottom; c.font = f_bold
wv.cell(row=SR, column=2, value="WACC and TV Multiple Impact on Equity Value per Share")
wv.cell(row=SR + 1, column=8, value="Exit TV Multiple").font = f_bold
hdr_r, first_r = SR + 2, SR + 3
wv.cell(row=hdr_r, column=4, value=f"={vc(yl)}27").number_format = DEC
cols = list(range(5, 12))                           # E..K : 7 multiples, base in H
wv.cell(row=hdr_r, column=8, value="=$F$20").font = f_blue_b
for col in cols:
    c = wv.cell(row=hdr_r, column=col)
    if col < 8: c.value = f"={L(col+1)}{hdr_r}-1"
    elif col > 8: c.value = f"={L(col-1)}{hdr_r}+1"
    c.font = f_bold; c.fill = fill_sub; c.border = b_sub; c.number_format = "0.0x"; c.alignment = RIGHT
rows_s = list(range(first_r, first_r + 5))          # 5 WACC rows, base in the middle
mid = rows_s[2]
wv.cell(row=mid, column=4, value="=$F$16")
for r in rows_s:
    c = wv.cell(row=r, column=4)
    if r < mid: c.value = f"=D{r+1}-2.5%"
    elif r > mid: c.value = f"=D{r-1}+2.5%"
    c.font = f_bold; c.fill = fill_sub; c.border = b_sub; c.number_format = "0.0%"; c.alignment = RIGHT
wv.cell(row=mid - 1, column=3, value="WACC").font = f_bold
wv.cell(row=mid, column=3, value="Value").font = f_bold
ref = f"E{first_r}:K{rows_s[-1]}"
wv[f"E{first_r}"] = DataTableFormula(ref=ref, dt2D=True, r1="F20", r2="F16")
for r in rows_s:
    for col in cols:
        c = wv.cell(row=r, column=col); c.number_format = DEC; c.alignment = RIGHT; c.font = f_norm
wv.cell(row=mid, column=8).font = f_bold; wv.cell(row=mid, column=8).fill = fill_sub

# --- right side: current valuation metrics and per-year valuation metrics
def mhdr(r, c1, c2, text):
    for col in range(c1, c2 + 1):
        c = wv.cell(row=r, column=col); c.fill = fill_sect; c.border = b_bottom; c.font = f_bold
    wv.cell(row=r, column=c1, value=text)
mhdr(6, 15, 16, f"Current Valuation Metrics ({SP.UNITS})"); wv["P6"] = "Current"; wv["P6"].alignment = RIGHT
mhdr(6, 18, 18 + len(VY), f"Valuation Metrics ({SP.UNITS})")
MC = {y: 19 + i for i, y in enumerate(VY)}            # S.. columns
for y in VY:
    c = wv.cell(row=6, column=MC[y], value=f"FY {y}{'A' if y == last else 'E'}"); c.alignment = RIGHT
labels = [("Current Price", 7), ("Shares outstanding (m)", 9), ("Market Cap", 10), ("(+) Financial Debt", 11), ("(−)/(+) Working Capital", 12),
          ("(+) Other", 13), ("(−) Cash and investments", 14), ("EV", 15), ("EBIT LTM", 17), ("EV/EBIT", 18), ("Net Profit LTM", 20), ("PE", 21),
          ("PE Ex-Cash", 22), ("EBITDA LTM", 24), ("EV/EBITDA LTM", 25)]
for lab, r in labels:
    bold = lab in ("EV", "EV/EBIT", "PE Ex-Cash", "EV/EBITDA LTM")
    wv.cell(row=r, column=15, value=lab).font = f_bold if bold else f_norm
def pcell(r, formula, fmt=NUM, bold=False):
    c = wv.cell(row=r, column=16, value=formula); c.number_format = fmt; c.font = f_bold if bold else f_norm; c.alignment = RIGHT
pcell(7, "=Cockpit!D6", DEC); pcell(9, f"={HREF('Shares outstanding at year end (m)', last)}")
pcell(10, "=P9*P7"); pcell(11, f"={HREF('Total financial debt', last)}"); pcell(12, "=0"); pcell(13, "=0"); pcell(14, f"={HREF('Cash and investments', last)}")
pcell(15, "=P10+P11+P12+P13-P14", bold=True)
pcell(17, f"={HREF('Operating income (EBIT)', last)}"); pcell(18, '=IF(N(P7)=0,"-",P15/P17)', DEC, True)
pcell(20, f"={HREF('Net income (loss)', last)}"); pcell(21, '=IF(N(P7)=0,"-",P10/P20)', DEC); pcell(22, '=IF(N(P7)=0,"-",(P10+P14-P11)/P20)', DEC, True)
pcell(24, f"={HREF('EBITDA', last)}"); pcell(25, '=IF(N(P7)=0,"-",P15/P24)', DEC, True)
labels2 = [("Current Price", 7), ("Shares outstanding (m)", 9), ("Market Cap", 10), ("(+) Financial Debt", 11), ("(−)/(+) Working Capital", 12), ("(+) Other", 13),
           ("(−) Cash and investments", 14), ("EV", 15), ("EBIT", 17), ("EV/EBIT", 18), ("Operating Cash Flow", 20), ("EV/OCF", 21), ("EqV/OCF", 22),
           ("Normalized FCF (FCF − growth capex)", 24), ("Normalized FCF Yield", 25)]
for lab, r in labels2:
    bold = lab in ("EV", "EV/EBIT", "EqV/OCF", "Normalized FCF Yield")
    wv.cell(row=r, column=18, value=lab).font = f_bold if bold else f_norm
for y in VY:
    col = MC[y]; cl = L(col)
    def q(r, formula, fmt=NUM, bold=False, inp=False):
        c = wv.cell(row=r, column=col, value=formula); c.number_format = fmt; c.font = f_bold if bold else f_norm; c.alignment = RIGHT
        if inp: c.fill = fill_in; c.border = b_box; c.font = f_blue
    q(7, "=$P$7", DEC); q(9, "=$P$9"); q(10, f"={cl}9*{cl}7"); q(11, "=$P$11"); q(12, "=$P$12"); q(13, "=$P$13"); q(14, "=$P$14")
    q(15, f"={cl}10+{cl}11+{cl}12+{cl}13-{cl}14", bold=True)
    if y == last: q(17, f"={HREF('Operating income (EBIT)', last)}")
    else: q(17, None, inp=True)
    q(18, f'=IF(N({cl}7)=0,"-",IFERROR({cl}15/{cl}17,"-"))', DEC, True)
    q(20, f"={vc(y)}11"); q(21, f'=IF(N({cl}7)=0,"-",IFERROR({cl}15/{cl}20,"-"))', DEC); q(22, f'=IF(N({cl}7)=0,"-",IFERROR({cl}10/{cl}20,"-"))', DEC, True)
    q(24, f"={vc(y)}15-{vc(y)}14"); q(25, f'=IF(N({cl}7)=0,"-",IFERROR({cl}24/{cl}10,"-"))', PCT, True)
wv.freeze_panes = "C7"

order_names = ["Cockpit", "Assumptions", "Model", "Notes detail"] + (["Highlights"] if "Highlights" in wb.sheetnames else []) + ["Valuation", "Notes", "Audit"]
wb._sheets = [wb[n] for n in order_names]
wb.save(OUT)
print("Saved:", OUT)
print(f"Audit: {len(AUDIT)} checks | OK {n_ok} | DIFF {n_diff} | RESTATED {n_rest} | INFO {n_info}")
for a in AUDIT:
    if a["status"] == "DIFF":
        print(f"  DIFF  {a['section']} | {a['check']} | {a['year']} | excel {a['excel']} vs reported {a['reported']} (diff {a['diff']})")
for a in AUDIT:
    if a["status"] == "RESTATED":
        print(f"  RESTATED  {a['section']} | {a['check']} | {a['year']} | latest {a['excel']} vs earlier {a['reported']} (diff {a['diff']})")
