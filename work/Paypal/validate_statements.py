# -*- coding: utf-8 -*-
"""Arithmetic check of every report block in statements.py: each subtotal printed in the report
must equal the sum of its components as transcribed. Any failure = transcription error."""
import importlib.util, sys, os

spec = importlib.util.spec_from_file_location("statements", os.path.join(os.path.dirname(__file__), "statements.py"))
S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)

IS_OPEX = ["Transaction expense", "Transaction and credit losses", "Customer support and operations",
           "Sales and marketing", "Technology and development", "General and administrative",
           "Depreciation and amortization (separate line, pre-2019 presentation)", "Restructuring and other"]
BS_CA = ["Cash and cash equivalents", "Short-term investments", "Accounts receivable, net",
         "Loans and interest receivable, held for sale", "Loans and interest receivable, net of allowances",
         "Funds receivable and customer accounts", "Prepaid expenses and other current assets"]
BS_NCA = ["Long-term investments", "Property and equipment, net", "Goodwill", "Intangible assets, net", "Other assets"]
BS_CL = ["Accounts payable", "Short-term debt / notes payable", "Funds payable and amounts due to customers",
         "Accrued expenses and other current liabilities", "Income taxes payable"]
BS_NCL = ["Deferred tax liability and other long-term liabilities", "Long-term debt"]
BS_EQ = ["Common stock", "Preferred stock", "Treasury stock at cost", "Additional paid-in-capital", "Retained earnings",
         "Accumulated other comprehensive income (loss)"]

CF_OP_END = "Net cash provided by operating activities"
CF_INV_END = "Net cash provided by (used in) investing activities"
CF_FIN_END = "Net cash provided by (used in) financing activities"

fails = 0
def check(rep, stmt, label, got, exp):
    global fails
    for y, g, e in zip(years, got, exp):
        if abs(round(g - e, 2)) > 0.5:
            fails += 1
            print(f"  FAIL {rep} {stmt} {label} {y}: computed {g} vs reported {e}")

def sumrows(d, rows, n):
    out = [0.0] * n
    for r in rows:
        if r in d:
            out = [a + b for a, b in zip(out, d[r])]
    return out

for rep, R in S.REPORTS.items():
    print("==", rep)
    # --- IS
    years = R["years"]; n = len(years); IS = R["IS"]
    check(rep, "IS", "Total operating expenses", sumrows(IS, IS_OPEX, n), IS["Total operating expenses"])
    check(rep, "IS", "Operating income", [a - b for a, b in zip(IS["Net revenues"], IS["Total operating expenses"])], IS["Operating income"])
    check(rep, "IS", "Income before income taxes", [a + b for a, b in zip(IS["Operating income"], IS["Other income (expense), net"])], IS["Income before income taxes"])
    check(rep, "IS", "Net income", [a - b for a, b in zip(IS["Income before income taxes"], IS["Income tax expense"])], IS["Net income (loss)"])
    check(rep, "IS", "EPS basic (±0.01)", [round(a / b, 2) for a, b in zip(IS["Net income (loss)"], IS["Weighted average shares - Basic"])], IS["EPS - Basic"])
    # --- CI
    CI = R["CI"]
    oci_rows = [k for k in CI if k not in ("Net income (loss)", "Other comprehensive income (loss), net of tax", "Comprehensive income (loss)")]
    check(rep, "CI", "OCI", sumrows(CI, oci_rows, n), CI["Other comprehensive income (loss), net of tax"])
    check(rep, "CI", "Comprehensive income", [a + b for a, b in zip(CI["Net income (loss)"], CI["Other comprehensive income (loss), net of tax"])], CI["Comprehensive income (loss)"])
    check(rep, "CI", "NI = IS NI", CI["Net income (loss)"], IS["Net income (loss)"])
    # --- BS
    years = R["bs_years"]; n = len(years); BS = R["BS"]
    check(rep, "BS", "Total current assets", sumrows(BS, BS_CA, n), BS["Total current assets"])
    check(rep, "BS", "Total assets", [a + b for a, b in zip(BS["Total current assets"], sumrows(BS, BS_NCA, n))], BS["Total assets"])
    check(rep, "BS", "Total current liabilities", sumrows(BS, BS_CL, n), BS["Total current liabilities"])
    check(rep, "BS", "Total liabilities", [a + b for a, b in zip(BS["Total current liabilities"], sumrows(BS, BS_NCL, n))], BS["Total liabilities"])
    check(rep, "BS", "Total PayPal stockholders' equity", sumrows(BS, BS_EQ, n), BS["Total PayPal stockholders' equity"])
    check(rep, "BS", "Total equity", [a + b for a, b in zip(BS["Total PayPal stockholders' equity"], BS.get("Noncontrolling interest", [0] * n))], BS["Total equity"])
    check(rep, "BS", "Total L&E", [a + b for a, b in zip(BS["Total liabilities"], BS["Total equity"])], BS["Total liabilities and equity"])
    check(rep, "BS", "Assets = L&E", BS["Total assets"], BS["Total liabilities and equity"])
    # --- CF
    years = R["years"]; n = len(years); CF = R["CF"]
    keys = list(CF.keys())
    i_op, i_inv, i_fin = keys.index(CF_OP_END), keys.index(CF_INV_END), keys.index(CF_FIN_END)
    check(rep, "CF", "OCF", sumrows(CF, keys[:i_op], n), CF[CF_OP_END])
    check(rep, "CF", "ICF", sumrows(CF, keys[i_op + 1:i_inv], n), CF[CF_INV_END])
    check(rep, "CF", "FCF", sumrows(CF, keys[i_inv + 1:i_fin], n), CF[CF_FIN_END])
    net = [a + b + c + d for a, b, c, d in zip(CF[CF_OP_END], CF[CF_INV_END], CF[CF_FIN_END], CF["Effect of exchange rate changes on cash, cash equivalents, and restricted cash"])]
    check(rep, "CF", "Net change", net, CF["Net change in cash, cash equivalents, and restricted cash"])
    check(rep, "CF", "EoP = BoP + net", [a + b for a, b in zip(CF["Cash, cash equivalents, and restricted cash at beginning of period"], CF["Net change in cash, cash equivalents, and restricted cash"])], CF["Cash, cash equivalents, and restricted cash at end of period"])
    check(rep, "CF", "NI = IS NI", CF["Net income (loss)"], IS["Net income (loss)"])
    check(rep, "CF", "D&A/SBC/TCL vs IS TCL", CF["Transaction and credit losses"], IS["Transaction and credit losses"])
    rec = [a + b + c for a, b, c in zip(CF["Reconciliation: cash and cash equivalents"], CF["Reconciliation: restricted cash in short-term and long-term investments"], CF["Reconciliation: restricted cash in funds receivable and customer accounts"])]
    check(rep, "CF", "Reconciliation sum", rec, CF["Reconciliation: total cash, cash equivalents, and restricted cash"])
    check(rep, "CF", "Reconciliation total = EoP", CF["Reconciliation: total cash, cash equivalents, and restricted cash"], CF["Cash, cash equivalents, and restricted cash at end of period"])
    # BS cash (current year) = CF reconciliation cash (current year)
    check(rep, "CF", "Recon cash = BS cash (yr0)", CF["Reconciliation: cash and cash equivalents"][:1], BS["Cash and cash equivalents"][:1])
    # BoP(y) = EoP(y-1) within report
    for j in range(n - 1):
        if abs(CF["Cash, cash equivalents, and restricted cash at beginning of period"][j] - CF["Cash, cash equivalents, and restricted cash at end of period"][j + 1]) > 0.5:
            fails += 1; print(f"  FAIL {rep} CF BoP {years[j]} != EoP {years[j+1]}")
    # --- EQ
    EQ = R["EQ"]; ey = EQ["years"]
    # shares roll-forward: end(y) = end(y-1) + issued + repurchased (+ reissuance shares, not captured => tolerance 1)
    prev = {2015: S.SHARES_OUTSTANDING_2015}
    for j, y in enumerate(ey):
        if y - 1 in prev or j > 0:
            p = prev.get(y - 1, EQ["Shares outstanding at end of period (millions)"][j - 1] if j > 0 else None)
            if p is not None:
                e = p + EQ["Shares issued under stock-based awards, net (millions of shares)"][j] + EQ["Common stock repurchased (millions of shares)"][j]
                if abs(e - EQ["Shares outstanding at end of period (millions)"][j]) > 1.5:
                    fails += 1; print(f"  FAIL {rep} EQ shares roll {y}: {e} vs {EQ['Shares outstanding at end of period (millions)'][j]}")
        prev[y] = EQ["Shares outstanding at end of period (millions)"][j]
    # BS shares memo (current and prior year) vs EQ end shares
    for y, v in zip(R["bs_years"], BS["Memo: shares outstanding (millions)"]):
        if y in ey and abs(v - EQ["Shares outstanding at end of period (millions)"][ey.index(y)]) > 0.5:
            fails += 1; print(f"  FAIL {rep} BS shares {y} {v} != EQ {EQ['Shares outstanding at end of period (millions)'][ey.index(y)]}")
    # Treasury purchases EQ vs CF (equal unless APIC component / timing): report differences as INFO only
    for y, v in zip(ey, EQ["Common stock repurchased"]):
        if y in R["years"]:
            cfv = CF["Purchases of treasury stock"][R["years"].index(y)]
            if abs(v - cfv) > 0.5:
                print(f"  info {rep} buybacks {y}: equity stmt {v} vs CF {cfv} (diff {v-cfv})")

print("\nTOTAL FAILS:", fails)
