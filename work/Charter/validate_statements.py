# -*- coding: utf-8 -*-
"""Arithmetic check of every report block in statements.py (Charter): each subtotal printed in the report
must equal the sum of its components as transcribed. Any failure = transcription error."""
import importlib.util, sys, os

spec = importlib.util.spec_from_file_location("statements", os.path.join(os.path.dirname(__file__), "statements.py"))
S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)

IS_COSTS = ["Operating costs and expenses (exclusive of items shown separately below)", "Depreciation and amortization",
            "Other operating (income) expenses, net"]
IS_OTHER = ["Interest expense, net", "Loss on extinguishment of debt", "Gain (loss) on financial instruments, net",
            "Other pension benefits (costs), net", "Other expense, net (pre-2021 presentation)", "Other income (expenses), net"]
BS_CA = ["Cash and cash equivalents", "Accounts receivable, less allowance for doubtful accounts", "Prepaid expenses and other current assets"]
BS_CABLE = ["Property, plant and equipment, net", "Customer relationships, net", "Franchises", "Goodwill"]
BS_NCA = ["Restricted cash (noncurrent)", "Total investment in cable properties, net", "Operating lease right-of-use assets (FY2019 report only)", "Other noncurrent assets"]
BS_CL = ["Accounts payable, accrued and other current liabilities", "Operating lease liabilities, current (FY2019 report only)", "Current portion of long-term debt"]
BS_LTL = ["Long-term debt", "Equipment installment plan financing facility", "Deferred income taxes", "Long-term operating lease liabilities (FY2019 report only)", "Other long-term liabilities"]
BS_CEQ = ["Class A common stock", "Class B common stock", "Preferred stock", "Additional paid-in capital", "Retained earnings (accumulated deficit)", "Accumulated other comprehensive loss"]

CF_OP_END = "Net cash flows from operating activities"
CF_INV_END = "Net cash flows from investing activities"
CF_FIN_END = "Net cash flows from financing activities"
CF_NET = "Net increase (decrease) in cash, cash equivalents and restricted cash"
CF_BOP = "Cash, cash equivalents and restricted cash, beginning of period"
CF_EOP = "Cash, cash equivalents and restricted cash, end of period"
CF_NONFLOW = ["Supplemental: cash paid for interest", "Supplemental: cash paid for taxes",
              "Reconciliation: cash and cash equivalents (balance sheet)", "Reconciliation: restricted cash (noncurrent, balance sheet)",
              "Reconciliation: restricted cash included in prepaid expenses and other current assets",
              "Reconciliation: total cash, cash equivalents and restricted cash"]

fails = 0
def check(rep, stmt, label, got, exp, tol=0.5):
    global fails
    for y, g, e in zip(years, got, exp):
        if g is None or e is None: continue
        if abs(round(g - e, 2)) > tol:
            fails += 1
            print(f"  FAIL {rep} {stmt} {label} {y}: computed {g} vs reported {e}")

def sumrows(d, rows, n):
    out = [0.0] * n
    for r in rows:
        if r in d:
            out = [a + (b or 0) for a, b in zip(out, d[r])]
    return out

for rep, R in S.REPORTS.items():
    print("==", rep)
    # --- IS
    years = R["years"]; n = len(years); IS = R["IS"]
    check(rep, "IS", "Total costs and expenses", sumrows(IS, IS_COSTS, n), IS["Total costs and expenses"])
    check(rep, "IS", "Income from operations", [a - b for a, b in zip(IS["Revenues"], IS["Total costs and expenses"])], IS["Income from operations"])
    check(rep, "IS", "Total other income (expenses)", sumrows(IS, IS_OTHER, n), IS["Total other income (expenses), net"])
    check(rep, "IS", "Income before taxes", [a + b for a, b in zip(IS["Income from operations"], IS["Total other income (expenses), net"])], IS["Income before income taxes"])
    check(rep, "IS", "Consolidated net income", [a + b for a, b in zip(IS["Income before income taxes"], IS["Income tax benefit (expense)"])], IS["Consolidated net income"])
    check(rep, "IS", "NI to Charter", [a + b for a, b in zip(IS["Consolidated net income"], IS["Less: Net income attributable to noncontrolling interests"])], IS["Net income attributable to Charter shareholders"])
    check(rep, "IS", "EPS basic (±0.01)", [round(a / b * 1e6, 2) for a, b in zip(IS["Net income attributable to Charter shareholders"], IS["Weighted average common shares outstanding - Basic (shares)"])], IS["EPS - Basic"], tol=0.011)
    # --- CI
    if "CI" in R:
        CI = R["CI"]
        oci = [k for k in CI if k not in ("Consolidated net income", "Consolidated comprehensive income", "Less: Comprehensive income attributable to noncontrolling interests", "Comprehensive income attributable to Charter shareholders")]
        check(rep, "CI", "Comprehensive income", [a + b for a, b in zip(CI["Consolidated net income"], sumrows(CI, oci, n))], CI["Consolidated comprehensive income"])
        check(rep, "CI", "CI to Charter", [a + b for a, b in zip(CI["Consolidated comprehensive income"], CI["Less: Comprehensive income attributable to noncontrolling interests"])], CI["Comprehensive income attributable to Charter shareholders"])
        check(rep, "CI", "NI = IS NI", CI["Consolidated net income"], IS["Consolidated net income"])
    # --- BS
    years = R["bs_years"]; n = len(years); BS = R["BS"]
    check(rep, "BS", "Total current assets", sumrows(BS, BS_CA, n), BS["Total current assets"])
    check(rep, "BS", "Total investment in cable properties", sumrows(BS, BS_CABLE, n), BS["Total investment in cable properties, net"])
    check(rep, "BS", "Total assets", [a + b for a, b in zip(BS["Total current assets"], sumrows(BS, BS_NCA, n))], BS["Total assets"])
    check(rep, "BS", "Total current liabilities", sumrows(BS, BS_CL, n), BS["Total current liabilities"])
    check(rep, "BS", "Total Charter equity", sumrows(BS, BS_CEQ, n), BS["Total Charter shareholders' equity"])
    check(rep, "BS", "Total equity", [a + b for a, b in zip(BS["Total Charter shareholders' equity"], BS["Noncontrolling interests"])], BS["Total shareholders' equity"])
    check(rep, "BS", "Total L&E", [a + b + c for a, b, c in zip(BS["Total current liabilities"], sumrows(BS, BS_LTL, n), BS["Total shareholders' equity"])], BS["Total liabilities and shareholders' equity"])
    check(rep, "BS", "Assets = L&E", BS["Total assets"], BS["Total liabilities and shareholders' equity"])
    # --- CF
    years = R["years"]; n = len(years); CF = R["CF"]
    keys = [k for k in CF.keys() if k not in CF_NONFLOW]
    i_op, i_inv, i_fin = keys.index(CF_OP_END), keys.index(CF_INV_END), keys.index(CF_FIN_END)
    check(rep, "CF", "OCF", sumrows(CF, keys[:i_op], n), CF[CF_OP_END])
    check(rep, "CF", "ICF", sumrows(CF, keys[i_op + 1:i_inv], n), CF[CF_INV_END])
    check(rep, "CF", "FCF", sumrows(CF, keys[i_inv + 1:i_fin], n), CF[CF_FIN_END])
    check(rep, "CF", "Net change", [a + b + c for a, b, c in zip(CF[CF_OP_END], CF[CF_INV_END], CF[CF_FIN_END])], CF[CF_NET])
    check(rep, "CF", "EoP = BoP + net", [a + b for a, b in zip(CF[CF_BOP], CF[CF_NET])], CF[CF_EOP])
    check(rep, "CF", "NI = IS NI", CF["Consolidated net income"], IS["Consolidated net income"])
    check(rep, "CF", "D&A = IS D&A", CF["Depreciation and amortization"], IS["Depreciation and amortization"])
    rec_parts = [k for k in CF_NONFLOW if k.startswith("Reconciliation") and "total" not in k]
    check(rep, "CF", "Reconciliation sum = total", sumrows(CF, rec_parts, n), CF["Reconciliation: total cash, cash equivalents and restricted cash"])
    check(rep, "CF", "Reconciliation total = EoP", CF["Reconciliation: total cash, cash equivalents and restricted cash"], CF[CF_EOP])
    check(rep, "CF", "Recon cash = BS cash (yr0)", CF["Reconciliation: cash and cash equivalents (balance sheet)"][:1], BS["Cash and cash equivalents"][:1])
    for j in range(n - 1):
        if abs(CF[CF_BOP][j] - CF[CF_EOP][j + 1]) > 0.5:
            fails += 1; print(f"  FAIL {rep} CF BoP {years[j]} != EoP {years[j+1]}")
    # --- EQ: roll-forward of total equity; end balances vs BS
    EQ = R["EQ"]; years = EQ["years"]; n = len(years)
    flows = [k for k in EQ if k != "years" and not k.startswith("  of which") and "at end of period" not in k and "at beginning of period" not in k]
    roll = [a + b for a, b in zip(EQ["Total shareholders' equity at beginning of period"], sumrows(EQ, flows, n))]
    check(rep, "EQ", "Total equity roll-forward", roll, EQ["Total shareholders' equity at end of period"])
    for j in range(n - 1):
        if abs(EQ["Total shareholders' equity at end of period"][j] - EQ["Total shareholders' equity at beginning of period"][j + 1]) > 0.5:
            fails += 1; print(f"  FAIL {rep} EQ end {years[j]} != begin {years[j+1]}")
    # Charter equity components at end = total Charter equity
    for j, y in enumerate(years):
        parts = [EQ.get(k, [None] * n)[j] for k in ("Additional paid-in capital at end of period", "Retained earnings (accumulated deficit) at end of period", "Accumulated other comprehensive loss at end of period")]
        s = sum(p for p in parts if p is not None)
        if abs(s - EQ["Total Charter shareholders' equity at end of period"][j]) > 0.5:
            fails += 1; print(f"  FAIL {rep} EQ Charter equity components {y}: {s} vs {EQ["Total Charter shareholders' equity at end of period"][j]}")
        if abs(EQ["Total Charter shareholders' equity at end of period"][j] + EQ["Noncontrolling interests at end of period"][j] - EQ["Total shareholders' equity at end of period"][j]) > 0.5:
            fails += 1; print(f"  FAIL {rep} EQ Charter + NCI {y}")
        # 'of which' splits add to the total line
        for tot, a, b in [("Consolidated net income (total)", "  of which: net income attributable to Charter shareholders", "  of which: net income attributable to noncontrolling interests"),
                          ("Purchases and retirement of treasury stock (incl. excise tax from 2023)", "  of which: charged to additional paid-in capital", "  of which: charged to retained earnings (accumulated deficit)"),
                          ("Purchase of noncontrolling interest, net of tax (total)", "  of which: Charter shareholders' equity (APIC)", "  of which: noncontrolling interests"),
                          ("Change in noncontrolling interest ownership, net of tax (total)", "  of which: Charter shareholders' equity (APIC), change in NCI ownership", "  of which: noncontrolling interests, change in NCI ownership"),
                          ("Exchange of Charter Holdings units held by A/N, net of tax and TRA effects (total)", "  of which: Charter shareholders' equity (APIC), A/N exchange", "  of which: noncontrolling interests, A/N exchange"),
                          ("Partnership formation and change in ownership, net of tax (total)", "  of which: Charter shareholders' equity (APIC), partnership formation", "  of which: noncontrolling interests, partnership formation")]:
            if tot in EQ and EQ[tot][j] is not None:
                s = (EQ[a][j] or 0) + (EQ[b][j] or 0)
                if abs(s - EQ[tot][j]) > 0.5:
                        fails += 1; print(f"  FAIL {rep} EQ split {tot} {y}: {s} vs {EQ[tot][j]}")
        if y in R["bs_years"]:
            jb = R["bs_years"].index(y)
            if abs(EQ["Total shareholders' equity at end of period"][j] - BS["Total shareholders' equity"][jb]) > 0.5:
                fails += 1; print(f"  FAIL {rep} EQ end equity {y} != BS")
        if y in R["years"]:
            ji = R["years"].index(y)
            if abs(EQ["Consolidated net income (total)"][j] - IS["Consolidated net income"][ji]) > 0.5:
                fails += 1; print(f"  FAIL {rep} EQ NI {y} != IS")
            cfv = CF["Purchase of treasury stock"][ji]; eqv = EQ["Purchases and retirement of treasury stock (incl. excise tax from 2023)"][j]
            if abs(cfv - eqv) > 0.5: print(f"  info {rep} buybacks {y}: equity stmt {eqv} vs CF {cfv} (diff {eqv-cfv}; excise tax / timing)")

print("\nTOTAL FAILS:", fails)
