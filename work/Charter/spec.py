# -*- coding: utf-8 -*-
"""Company-specific layout spec for the historical model builder (Charter Communications, Inc.)."""
import importlib.util as _ilu, os as _os
_here = _os.path.dirname(_os.path.abspath(__file__))
_s = _ilu.spec_from_file_location("labels", _os.path.join(_here, "labels.py")); L = _ilu.module_from_spec(_s); _s.loader.exec_module(L)
globals().update({k: v for k, v in L.__dict__.items() if not k.startswith("_")})

COMPANY = "Charter Communications, Inc."
SHORT = "Charter"
TICKER = "CHTR (NASDAQ)"
UNITS = "USD m"
FY_END = "31-Dec"
YEARS = list(range(2016, 2026))
BS_YEARS = list(range(2016, 2026))
SOURCE_FOLDER = "Input/Charter"
OUTPUT = "output/Charter/Charter Model.xlsx"

# ---------------------------------------------------------------------------------------------- statement labels used by the builder
REVENUE_LABEL = "Revenues"
EBIT_LABEL = "Income from operations"
NI_LABEL = "Net income attributable to Charter shareholders"
TAX_LABEL = "Income tax benefit (expense)"
EPS_DIL_LABEL = "EPS - Diluted"
WASO_DIL_LABEL = "Weighted average common shares outstanding - Diluted (shares)"
SHARES_SCALE = 1e6                       # share counts are printed as actual shares
CF_DA_LABEL = "Depreciation and amortization"
CF_SBC_LABEL = "Stock compensation expense"
CAPEX_LABEL = "Purchases of property, plant and equipment"
BUYBACK_LABEL = "Purchase of treasury stock"
OCF_LABEL = "Net cash flows from operating activities"
SHARES_OUT_LABEL = "Memo: Class A shares issued and outstanding (shares)"
BS_TOTAL_LE = "Total liabilities and shareholders' equity"
STMT_FILL_FROM_OLDER = {"CF": ["Supplemental: cash paid for taxes"]}     # FY2025 report dropped the line; 2024 kept from the FY2024 report
EPS_CHECK_KIND = "info"
EPS_CHECK_DESC = "Diluted EPS vs net income to Charter / diluted shares (info: Charter's diluted EPS uses the if-converted method — net income is adjusted for A/N exchangeable units and preferred units, so the simple ratio differs in 2016, 2017 and 2021)"
PCT_EXCLUDE = ["interest rate derivative", "tax rate changes", "floating rate", "related to rate"]

IS_COSTS = ["Operating costs and expenses (exclusive of items shown separately below)", "Depreciation and amortization", "Other operating (income) expenses, net"]
IS_NEG_ROWS = IS_COSTS + ["Total costs and expenses"]
IS_PER_SHARE_ROWS = ["EPS - Basic", "EPS - Diluted", "Weighted average common shares outstanding - Basic (shares)", "Weighted average common shares outstanding - Diluted (shares)"]
BS_MEMO_ROWS = ["Memo: Class A shares issued and outstanding (shares)", "Memo: allowance for doubtful accounts", "Memo: accumulated depreciation"]

EQ_FLOWS = ["Consolidated net income (total)", "Stock compensation expense", "Accelerated vesting of equity awards", "Settlement of restricted stock units",
            "Equity issued pursuant to employee stock purchase plan", "Exercise of stock options", "Issuance of equity",
            "Changes in accumulated other comprehensive loss, net", "Cumulative effect of accounting changes (total)",
            "Purchases and retirement of treasury stock (incl. excise tax from 2023)", "Issuance of shares to Liberty Broadband for cash",
            "Converted TWC awards in the TWC Transaction", "Issuance of shares in TWC Transaction",
            "Issuance of subsidiary equity in Bright House Transaction (noncontrolling interests)", "Partnership formation and change in ownership, net of tax (total)",
            "Purchase of noncontrolling interest, net of tax (total)", "Exchange of Charter Holdings units held by A/N, net of tax and TRA effects (total)",
            "Change in noncontrolling interest ownership, net of tax (total)", "Distributions to noncontrolling interest", "Noncontrolling interests assumed in acquisitions"]
EQ_TITLE = "Shareholders' Equity — movements (total shareholders' equity column; 'of which' rows = Charter / noncontrolling split)"
EQ_MEMO_ROWS = ["Additional paid-in capital at end of period", "Retained earnings (accumulated deficit) at end of period", "Accumulated other comprehensive loss at end of period",
                "Total Charter shareholders' equity at end of period", "Noncontrolling interests at end of period"]

SUBTOTALS = {
    "IS": {
        "Total costs and expenses": IS_COSTS,
        "Income from operations": [("Revenues", 1), ("Total costs and expenses", -1)],
        "Total other income (expenses), net": ["Interest expense, net", "Loss on extinguishment of debt", "Gain (loss) on financial instruments, net",
                                               "Other pension benefits (costs), net", "Other expense, net (pre-2021 presentation)", "Other income (expenses), net"],
        "Income before income taxes": ["Income from operations", "Total other income (expenses), net"],
        "Consolidated net income": ["Income before income taxes", "Income tax benefit (expense)"],
        "Net income attributable to Charter shareholders": ["Consolidated net income", "Less: Net income attributable to noncontrolling interests"],
    },
    "CI": {
        "Consolidated comprehensive income": ["Consolidated net income", "Net impact of interest rate derivative instruments", "Foreign currency translation adjustment"],
        "Comprehensive income attributable to Charter shareholders": ["Consolidated comprehensive income", "Less: Comprehensive income attributable to noncontrolling interests"],
    },
    "BS": {
        "Total current assets": ["Cash and cash equivalents", "Accounts receivable, less allowance for doubtful accounts", "Prepaid expenses and other current assets"],
        "Total investment in cable properties, net": ["Property, plant and equipment, net", "Customer relationships, net", "Franchises", "Goodwill"],
        "Total assets": ["Total current assets", "Restricted cash (noncurrent)", "Total investment in cable properties, net", "Operating lease right-of-use assets (FY2019 report only)", "Other noncurrent assets"],
        "Total current liabilities": ["Accounts payable, accrued and other current liabilities", "Operating lease liabilities, current (FY2019 report only)", "Current portion of long-term debt"],
        "Total Charter shareholders' equity": ["Class A common stock", "Class B common stock", "Preferred stock", "Additional paid-in capital", "Retained earnings (accumulated deficit)", "Accumulated other comprehensive loss"],
        "Total shareholders' equity": ["Total Charter shareholders' equity", "Noncontrolling interests"],
        "Total liabilities and shareholders' equity": ["Total current liabilities", "Long-term debt", "Equipment installment plan financing facility", "Deferred income taxes",
                                                      "Long-term operating lease liabilities (FY2019 report only)", "Other long-term liabilities", "Total shareholders' equity"],
    },
    "CF": {},
    "EQ": {"Total shareholders' equity at end of period": ["Total shareholders' equity at beginning of period"] + EQ_FLOWS},
}
CF_SECTION_TOTALS = ["Net cash flows from operating activities", "Net cash flows from investing activities", "Net cash flows from financing activities"]
CF_NET_CHANGE = "Net increase (decrease) in cash, cash equivalents and restricted cash"
CF_FX = "n/a (Charter has no FX line)"
CF_BOP = "Cash, cash equivalents and restricted cash, beginning of period"
CF_EOP = "Cash, cash equivalents and restricted cash, end of period"
CF_RECON_TOTAL = "Reconciliation: total cash, cash equivalents and restricted cash"
CF_RECON_PARTS = ["Reconciliation: cash and cash equivalents (balance sheet)", "Reconciliation: restricted cash (noncurrent, balance sheet)",
                  "Reconciliation: restricted cash included in prepaid expenses and other current assets"]
CF_NON_FLOW_ROWS = ["Supplemental: cash paid for interest", "Supplemental: cash paid for taxes"] + CF_RECON_PARTS + [CF_RECON_TOTAL]

# ---------------------------------------------------------------------------------------------- cross-statement checks
NT = lambda t: "NOTE:" + t
CROSS_CHECKS = [
    ("IS", "Consolidated net income", "CF", "Consolidated net income", "Consolidated net income: income statement = cash flow statement"),
    ("IS", "Consolidated net income", "CI", "Consolidated net income", "Consolidated net income: income statement = comprehensive income"),
    ("IS", "Consolidated net income", "EQ", "Consolidated net income (total)", "Consolidated net income: income statement = equity statement"),
    ("IS", "Net income attributable to Charter shareholders", "EQ", "  of which: net income attributable to Charter shareholders", "Net income to Charter: income statement = equity statement"),
    ("IS", "Depreciation and amortization", "CF", "Depreciation and amortization", "D&A: income statement = cash flow statement"),
    ("CF", "Stock compensation expense", "EQ", "Stock compensation expense", "Stock compensation: cash flow statement = equity statement"),
    ("BS", "Cash and cash equivalents", "CF", "Reconciliation: cash and cash equivalents (balance sheet)", "Cash: balance sheet = CF reconciliation"),
    ("BS", "Restricted cash (noncurrent)", "CF", "Reconciliation: restricted cash (noncurrent, balance sheet)", "Restricted cash: balance sheet = CF reconciliation"),
    ("BS", "Total shareholders' equity", "EQ", "Total shareholders' equity at end of period", "Total equity: balance sheet = equity statement"),
    ("BS", "Total Charter shareholders' equity", "EQ", "Total Charter shareholders' equity at end of period", "Charter equity: balance sheet = equity statement"),
    ("BS", "Noncontrolling interests", "EQ", "Noncontrolling interests at end of period", "Noncontrolling interests: balance sheet = equity statement"),
    ("BS", "Additional paid-in capital", "EQ", "Additional paid-in capital at end of period", "APIC: balance sheet = equity statement"),
    ("BS", "Retained earnings (accumulated deficit)", "EQ", "Retained earnings (accumulated deficit) at end of period", "Retained earnings: balance sheet = equity statement"),
    ("IS", "Revenues", NT(T_REV), R_TOT, "Revenues: income statement = revenue note"),
    ("IS", "Operating costs and expenses (exclusive of items shown separately below)", NT(T_OPEX), O_TOT, "Operating costs and expenses: income statement = note"),
    ("IS", "Other operating (income) expenses, net", NT(T_OTHOP), G_TOT, "Other operating (income) expenses, net: income statement = note"),
    ("IS", "Other income (expenses), net", NT(T_OTHINC), I_TOT, "Other income (expenses), net: income statement = note"),
    ("IS", "Gain (loss) on financial instruments, net", NT(T_FIN), F_TOT, "Gain (loss) on financial instruments: income statement = derivatives note (pre-2021 presentation)"),
    ("IS", "Loss on extinguishment of debt", NT(T_EXT), E_TOT, "Loss on extinguishment of debt: income statement = note (pre-2021 presentation)"),
    ("IS", "Income tax benefit (expense)", NT(T_TAX), TX_TOT, "Income tax: income statement = tax note"),
    ("IS", "Revenues", NT(T_AEBITDA), "__none__", "placeholder"),
    ("CF", "Net cash flows from operating activities", NT(T_AEBITDA), A_OCF, "Operating cash flow: cash flow statement = MD&A free cash flow table"),
    ("CF", "Purchases of property, plant and equipment", NT(T_AEBITDA), A_CAPEX, "Capex: cash flow statement = MD&A free cash flow table"),
    ("CF", "Change in accrued expenses related to capital expenditures", NT(T_AEBITDA), A_ACCR, "Change in accrued capex: cash flow statement = MD&A free cash flow table"),
    ("CF", "Purchases of property, plant and equipment", NT(T_CAPEX), X_TOT, "Capex: cash flow statement = NCTA capex table (sign ignored)"),
    ("CF", "Depreciation and amortization", NT(T_AEBITDA), A_DA, "D&A: cash flow statement = Adjusted EBITDA reconciliation"),
    ("CF", "Stock compensation expense", NT(T_AEBITDA), A_SBC, "Stock compensation: cash flow statement = Adjusted EBITDA reconciliation"),
    ("IS", "Interest expense, net", NT(T_AEBITDA), A_INT, "Interest expense: income statement = Adjusted EBITDA reconciliation (sign ignored)"),
    ("IS", "Net income attributable to Charter shareholders", NT(T_AEBITDA), A_NI, "Net income to Charter: income statement = Adjusted EBITDA reconciliation"),
    ("CF", "Purchase of treasury stock", NT(T_BUYBACK), B_TOTUSD, "Treasury stock purchases: cash flow statement = share repurchase note (sign ignored)"),
    ("CF", "Purchase of noncontrolling interest", NT(T_NCI), Q_USD, "Purchase of noncontrolling interest: cash flow statement = A/N note (sign ignored)"),
    ("CF", "Distributions to noncontrolling interest", NT(T_NCI), Q_DIST, "Distributions to NCI: cash flow statement vs pro rata tax distributions to A/N (info: CF also includes other distributions) (sign ignored)"),
    ("CF", "Supplemental: cash paid for taxes", NT(T_TAX), TX_CASH, "Cash taxes: cash flow statement vs tax note (info: CF figure includes non-income taxes)"),
    ("BS", "Property, plant and equipment, net", NT(T_PPE), P_NET, "PP&E, net: balance sheet = PP&E note"),
    ("BS", "Memo: accumulated depreciation", NT(T_PPE), P_ACC, "Accumulated depreciation: balance sheet caption = PP&E note (sign ignored)"),
    ("BS", "Franchises", NT(T_INT), N_FR, "Franchises: balance sheet = intangibles note"),
    ("BS", "Goodwill", NT(T_INT), N_GW, "Goodwill: balance sheet = intangibles note"),
    ("BS", "Customer relationships, net", NT(T_INT), N_CRN, "Customer relationships, net: balance sheet = intangibles note"),
    ("BS", "Accounts payable, accrued and other current liabilities", NT(T_AP), L_TOT, "Accounts payable and accrued liabilities: balance sheet = note"),
    ("BS", "Deferred income taxes", NT(T_DTA), D_NET, "Deferred income taxes: balance sheet = deferred tax note"),
    ("BS", "Long-term debt", NT(T_DEBTA), "Long-term debt", "Long-term debt: balance sheet = debt note (accreted value, reports up to FY2021)"),
    ("BS", "Memo: allowance for doubtful accounts", NT(T_ALLOW), AL_E, "Allowance for doubtful accounts: balance sheet caption = allowance roll-forward (info: the FY2021 report restated the 2019 allowance 151 -> 180 with the receivables reclassification)"),
    ("BS", "Memo: Class A shares issued and outstanding (shares)", NT(T_BUYBACK), B_END, "Class A shares outstanding: balance sheet = common stock note"),
    ("BS", "Current portion of long-term debt", NT(T_DEBTA), "Less: current portion of long-term debt", "Current portion of debt: balance sheet = debt note (sign ignored)"),
]
CROSS_CHECKS = [c for c in CROSS_CHECKS if c[3] != "__none__"]

# ---------------------------------------------------------------------------------------------- note-internal sum checks
NOTE_SUMS = [
    (T_CUST, C_TOT_CR, [C_RES_CR, C_SB_CR], "Customer relationships: residential + small business"),
    (T_CUST, C_TOT_CONN, [C_RES_CONN, C_SB_CONN], "Connectivity customers: residential + small business"),
    (T_CUST, C_TOT_INT, [C_RES_INT, C_SB_INT], "Internet customers: residential + small business"),
    (T_CUST, C_TOT_VID, [C_RES_VID, C_SB_VID], "Video customers: residential + small business"),
    (T_CUST, C_TOT_VOI, [C_RES_VOI, C_SB_VOI], "Voice customers: residential + small business"),
    (T_CUST, C_TOT_MOB, [C_RES_MOB, C_SB_MOB], "Mobile lines: residential + small business"),
    (T_CUST, C_RES_PSU, [C_RES_VID, C_RES_INT, C_RES_VOI], "Residential PSUs = video + Internet + voice"),
    (T_CUST, C_SB_PSU, [C_SB_VID, C_SB_INT, C_SB_VOI], "Small business PSUs = video + Internet + voice"),
    (T_REV, R_CONN, [R_INT, R_MOB], "Connectivity = Internet + mobile service (all components)"),
    (T_REV, R_RES, [R_INT, R_MOB, R_VID, R_VOI], "Residential revenue = Internet + mobile service + video + voice (FY2023+ presentation)"),
    (T_REV, R_COM, [R_SB, R_ENT], "Commercial revenue = small business + mid-market & large business"),
    (T_REV, R_TOT, [R_RES, R_COM, R_ADV, R_OTH], "Total revenues = residential + commercial + advertising + other (FY2023+ presentation) (all components)"),
    (T_REV, R_RES_OLD, [R_INT, R_VID, R_VOI], "Residential revenue (pre-FY2023) = Internet + video + voice"),
    (T_REV, R_COM_OLD, [R_SB_OLD, R_ENT], "Commercial revenue (pre-FY2023) = SMB + enterprise (all components)"),
    (T_REV, ("IS", "Revenues"), [R_RES_OLD, R_COM_OLD, R_ADV, R_MOB_OLD, R_OTH_OLD], "Revenue by product (pre-FY2023 presentation) adds to revenues (all components)"),
    (T_OPEX, O_TOT, [O_PROG, O_OCR, O_FTO25, O_CO25, O_MKT25, O_SBC, O_TRANS25, O_OTH25, O_FTO24, O_CO24, O_OTH24, O_SM, O_CTSC23, O_OTH23,
                     O_REG, O_CTSC, O_MKT, O_MOBILE, O_OTH, O_CTSC17, O_MKT17, O_TRANS17, O_OTH17], "Operating costs by type add to total operating costs and expenses"),
    (T_AEBITDA, A_EBITDA, [A_NI, A_NCI, A_CNI, A_INT, A_TAX, A_DA, A_SBC, A_EXT, A_FIN, A_PEN, A_OTH_OLD, A_OTH, A_OTH16], "Adjusted EBITDA reconciliation adds up"),
    (T_AEBITDA, A_FCF, [A_OCF, A_CAPEX, A_ACCR], "Free cash flow = OCF − capex + change in accrued capex"),
    (T_CAPEX, X_EXLE, [X_CPE, X_SI, X_UR, X_SC], "Capex excluding line extensions = CPE + scalable infrastructure + upgrade/rebuild + support capital"),
    (T_CAPEX, X_LE, [X_RURAL, X_OTHLE], "Line extensions = subsidized rural + other (all components)"),
    (T_CAPEX, X_TOT, [X_CPE, X_SI, X_UR, X_SC, X_LE], "Total capex = categories"),
    (T_OTHOP, G_TOT, [G_SPECIAL, G_MA, G_MR, G_DISP, G_PEN16], "Other operating (income) expenses components"),
    (T_OTHINC, I_TOT, [I_EXT, I_FIN, I_PEN, I_EQ], "Other income (expenses) components"),
    (T_FIN, F_TOT, [F_IR, F_CC, F_FX, F_TERM, F_AOCI], "Financial instruments components"),
    (T_EXT, E_TOT, [E_CCOH, E_TWC, E_CCO, E_CF], "Loss on extinguishment components"),
    (T_TAX, TX_C, [TX_CF, TX_CS], "Current tax = federal + state"),
    (T_TAX, TX_D, [TX_DF, TX_DS], "Deferred tax = federal + state"),
    (T_TAX, TX_TOT, [TX_C, TX_D], "Income tax = current + deferred"),
    (T_TAX, (NT(T_TAX), TX_TOT), [TX_STAT, TX_STATE, TX_UTP, TX_ND, TX_NCI, TX_SBC, TX_CRED, TX_RATE, TX_VA, TX_ORG, TX_OTH], "Effective tax rate reconciliation adds to income tax"),
    (T_TAX, TX_CASH, [TX_CASHF, TX_CASHS], "Cash taxes = federal + state"),
    (T_DTA, D_GROSS, [D_CF, D_ACC], "Gross deferred tax assets"),
    (T_DTA, D_DTA, [D_GROSS, D_VA], "Deferred tax assets net of valuation allowance"),
    (T_DTA, D_DTL, [D_PART, D_LACC], "Deferred tax liabilities"),
    (T_DEBTSUM, S_TP, [S_UP, S_SP, S_CP], "Total debt principal = unsecured + secured + credit facilities"),
    (T_DEBTSUM, S_TC, [S_UC, S_SC, S_CC], "Total debt carrying value = unsecured + secured + credit facilities"),
    (T_DEBTSUM, S_TF, [S_UF, S_SF, S_CF], "Total debt fair value = unsecured + secured + credit facilities"),
    (T_DEBTP, "Total debt", None, "Total principal = sum of instruments"),
    (T_DEBTP, "Long-term debt", ["Total debt", "Less: current portion of long-term debt"], "Long-term debt = total − current portion"),
    (T_DEBTA, "Total debt", None, "Total accreted value = sum of instruments (approx: instrument values are individually rounded)"),
    (T_DEBTA, "Long-term debt", ["Total debt", "Less: current portion of long-term debt"], "Long-term debt = total − current portion"),
    (T_MAT, M_PTOT, [M_P % 1, M_P % 2, M_P % 3, M_P % 4, M_P % 5, M_PT], "Principal maturities add to total (all components)"),
    (T_MAT, (NT(T_MAT), M_PTOT), [M_P1, M_P13, M_P35, M_P5], "Contractual-obligation buckets add to total principal (all components)"),
    (T_MAT, M_ITOT, [M_I % 1, M_I % 2, M_I % 3, M_I % 4, M_I % 5, M_IT], "Interest payments add to total (all components)"),
    (T_PPE, P_GROSS, [P_CDS, P_CPE, P_VEH, P_BLD, P_FFE], "PP&E gross by class"),
    (T_PPE, P_NET, [P_GROSS, P_ACC], "PP&E net = gross − accumulated depreciation"),
    (T_INT, N_INDEF, [N_FR, N_GW, N_SPEC, N_TM, N_OTHI], "Indefinite-lived intangibles"),
    (T_INT, N_CRN, [N_CRG, N_CRA], "Customer relationships net"),
    (T_INT, N_ON, [N_OG, N_OA], "Other finite-lived intangibles net"),
    (T_INT, N_FG, [N_CRG, N_OG], "Finite-lived gross"),
    (T_INT, N_FA, [N_CRA, N_OA], "Finite-lived accumulated amortization"),
    (T_INT, N_FN, [N_FG, N_FA], "Finite-lived net"),
    (T_INT, N_EXPTOT, [N_EXP % 1, N_EXP % 2, N_EXP % 3, N_EXP % 4, N_EXP % 5, N_EXPT], "Expected amortization adds to finite-lived net"),
    (T_AP, L_TOT, [L_AP, L_DEF, L_PROG, L_LAB, L_CAPEX, L_INT, L_TAX, L_PC, L_OL, L_STB, L_OTH], "Accounts payable and accrued liabilities components"),
    (T_LEASE, LE_TOT, [LE_CUR, LE_LT], "Operating lease liabilities current + long-term"),
    (T_LEASE, LE_UND, [LE_M % 1, LE_M % 2, LE_M % 3, LE_M % 4, LE_M % 5, LE_MT], "Lease maturities add to undiscounted commitments (all components)"),
    (T_LEASE, (NT(T_LEASE), LE_TOT), [LE_UND, LE_DISC], "Undiscounted commitments − discounting = lease liabilities (all components)"),
    (T_LEASE, LE_NETEXP, [LE_EXP, LE_FIN_AM, LE_FIN_INT, LE_SUB], "Total lease related expenses (FY2019)"),
    (T_SBC, K_OE, [K_OB, K_OG, K_OC, K_OX, K_OCAN], "Stock option roll-forward"),
    (T_SBC, K_RE, [K_RB, K_RG, K_RC, K_RV, K_RCAN], "RSU roll-forward"),
    (T_BUYBACK, B_TOTSH, [B_SH, B_TWSH, B_EXSH], "Treasury shares purchased = buybacks + tax withholding + exercise cost (all components)"),
    (T_BUYBACK, B_TOTUSD, [B_USD, B_TWUSD], "Treasury stock purchases USD = buybacks + tax withholding (all components)"),
    (T_PENSION, PN_NET, [PN_SVC, PN_INT, PN_RET, PN_CURT, PN_REM], "Net periodic pension benefit components"),
    (T_ALLOW, AL_E, [AL_B, AL_C, AL_W], "Allowance roll-forward"),
    (T_INV, V_TOT, [V_EQ, V_OTH], "Investments = equity method + other"),
    (T_MA, "TWC Transaction — Total purchase price", ["TWC Transaction — " + r for r in MA_ROWS[:-1]], "TWC purchase price allocation adds up"),
    (T_MA, "Bright House Transaction — Total purchase price", ["Bright House Transaction — " + r for r in MA_ROWS[:-1]], "Bright House purchase price allocation adds up"),
]
NOTE_SUM_REGEX = {(T_DEBTP, "Total debt"): r"notes due|debentures due|credit facilities", (T_DEBTA, "Total debt"): r"notes due|debentures due|credit facilities"}
NOTE_FILL_FROM_OLDER = {T_CUST: [C_MEMO_OLD]}
SKIP_EMPTY_ROWS = True

TOP_TOPICS = [T_CUST, T_REV, T_OPEX, T_AEBITDA, T_CAPEX, T_EMPL]
KPI_TOPIC_ORDER = [T_CUST, T_REV, T_OPEX, T_AEBITDA, T_CAPEX, T_EMPL, T_OTHOP, T_OTHINC, T_FIN, T_EXT, T_TAX, T_DTA, T_DEBTSUM, T_DEBTP, T_DEBTA, T_MAT,
                   T_PPE, T_INT, T_AP, T_LEASE, T_SBC, T_BUYBACK, T_NCI, T_PENSION, T_ALLOW, T_INV, T_MA]
HROW_ALIASES = [("Total customer relationships (thousands)", (T_CUST, C_TOT_CR)), ("Total Internet customers (thousands)", (T_CUST, C_TOT_INT)),
                ("Total mobile lines (thousands)", (T_CUST, C_TOT_MOB)), ("Total video customers (thousands)", (T_CUST, C_TOT_VID)),
                ("Adjusted EBITDA (company)", (T_AEBITDA, A_EBITDA)), ("Free cash flow (company)", (T_AEBITDA, A_FCF)), ("Programming costs", (T_OPEX, O_PROG))]

PCT_HINTS = ["Percent", "Effective tax rate", "weighted average interest rate", "discount rate", "rate of return", "ownership", "% of", "fixed rate"]
DEC_HINTS = ["(USD)", "(years)", "per unit", "USD bn", "(x)", "(millions)", "leverage ratio"]

PF = '0.0%_);\\(0.0%\\);"-"_);@_)'
NF = '#,##0_);\\(#,##0\\);"-"_);@_)'
DF = '#,##0.00_);\\(#,##0.00\\);"-"_);@_)'
D1 = '#,##0.0_);\\(#,##0.0\\);"-"_);@_)'
def _avg(n, topic, lab, y): return f"AVERAGE({n(topic, lab, y)},{n(topic, lab, y - 1)})"
DERIVED_KPIS = [
    ("Total customer relationships growth %", lambda y, s, n, h: f"={n(T_CUST, C_TOT_CR, y)}/{n(T_CUST, C_TOT_CR, y-1)}-1", PF),
    ("Internet customers net adds (thousands)", lambda y, s, n, h: f"={n(T_CUST, C_TOT_INT, y)}-{n(T_CUST, C_TOT_INT, y-1)}", NF),
    ("Internet customers growth %", lambda y, s, n, h: f"={n(T_CUST, C_TOT_INT, y)}/{n(T_CUST, C_TOT_INT, y-1)}-1", PF),
    ("Video customers net adds (thousands)", lambda y, s, n, h: f"={n(T_CUST, C_TOT_VID, y)}-{n(T_CUST, C_TOT_VID, y-1)}", NF),
    ("Mobile lines net adds (thousands)", lambda y, s, n, h: f"={n(T_CUST, C_TOT_MOB, y)}-{n(T_CUST, C_TOT_MOB, y-1)}", NF),
    ("Video customers / Internet customers (video attach rate)", lambda y, s, n, h: f"={n(T_CUST, C_TOT_VID, y)}/{n(T_CUST, C_TOT_INT, y)}", PF),
    ("Mobile lines per Internet customer", lambda y, s, n, h: f"={n(T_CUST, C_TOT_MOB, y)}/{n(T_CUST, C_TOT_INT, y)}", DF),
    ("Total revenue per customer relationship per month (USD)", lambda y, s, n, h: f"={s('IS','Revenues',y)}/{_avg(n, T_CUST, C_TOT_CR, y)}/12*1000", DF),
    ("Internet revenue per Internet customer per month (USD)", lambda y, s, n, h: f"={n(T_REV, R_INT, y)}/{_avg(n, T_CUST, C_TOT_INT, y)}/12*1000", DF),
    ("Video revenue per video customer per month (USD)", lambda y, s, n, h: f"={n(T_REV, R_VID, y)}/{_avg(n, T_CUST, C_TOT_VID, y)}/12*1000", DF),
    ("Mobile service revenue per mobile line per month (USD)", lambda y, s, n, h: f"={n(T_REV, R_MOB, y)}/{_avg(n, T_CUST, C_TOT_MOB, y)}/12*1000", DF),
    ("Programming cost per video customer per month (USD)", lambda y, s, n, h: f"={n(T_OPEX, O_PROG, y)}/{_avg(n, T_CUST, C_TOT_VID, y)}/12*1000", DF),
    ("Programming costs % of revenues", lambda y, s, n, h: f"={n(T_OPEX, O_PROG, y)}/{s('IS','Revenues',y)}", PF),
    ("Programming costs growth %", lambda y, s, n, h: f"={n(T_OPEX, O_PROG, y)}/{n(T_OPEX, O_PROG, y-1)}-1", PF),
    ("Adjusted EBITDA growth % (company)", lambda y, s, n, h: f"={n(T_AEBITDA, A_EBITDA, y)}/{n(T_AEBITDA, A_EBITDA, y-1)}-1", PF),
    ("Adjusted EBITDA margin % (company)", lambda y, s, n, h: f"={n(T_AEBITDA, A_EBITDA, y)}/{s('IS','Revenues',y)}", PF),
    ("Capex % of revenues", lambda y, s, n, h: f"={n(T_CAPEX, X_TOT, y)}/{s('IS','Revenues',y)}", PF),
    ("Capex excl. line extensions % of revenues", lambda y, s, n, h: f"=({n(T_CAPEX, X_TOT, y)}-{n(T_CAPEX, X_LE, y)})/{s('IS','Revenues',y)}", PF),
    ("Free cash flow (company) % of Adjusted EBITDA", lambda y, s, n, h: f"={n(T_AEBITDA, A_FCF, y)}/{n(T_AEBITDA, A_EBITDA, y)}", PF),
    ("Revenues per employee (USD k)", lambda y, s, n, h: f"={s('IS','Revenues',y)}/{n(T_EMPL, 'Active full-time equivalent employees (approx.)', y)}*1000", NF),
]

# ---------------------------------------------------------------------------------------------- analysis hooks (Model sheet)
def IS_AFTER(c):
    sref, href, growth, PCT, DEC, f_ital, f_grey = c.sref, c.href, c.growth, c.PCT, c.DEC, c.f_ital, c.f_grey
    return {
        "Revenues": [("YoY growth %", growth(("IS", "Revenues")), PCT, f_ital)],
        "Income from operations": [("EBIT margin %", lambda y: f"={sref('IS','Income from operations',y)}/{sref('IS','Revenues',y)}", PCT, f_ital)],
        "Income tax benefit (expense)": [("Effective tax rate %", lambda y: f"=IFERROR(-{sref('IS','Income tax benefit (expense)',y)}/{sref('IS','Income before income taxes',y)},\"-\")", PCT, f_ital)],
        "Net income attributable to Charter shareholders": [("Net margin % (to Charter shareholders)", lambda y: f"={sref('IS','Net income attributable to Charter shareholders',y)}/{sref('IS','Revenues',y)}", PCT, f_ital)],
        "EPS - Diluted": [("Diluted EPS growth %", growth(("IS", "EPS - Diluted")), PCT, f_ital)],
        WASO_DIL_LABEL: [("YoY change in diluted shares %", growth(("IS", WASO_DIL_LABEL)), PCT, f_ital),
                         ("Check: diluted EPS − net income to Charter / diluted shares (if-converted method: differences expected)", lambda y: f"=ROUND({sref('IS','EPS - Diluted',y)}-{sref('IS','Net income attributable to Charter shareholders',y)}/({sref('IS',WASO_DIL_LABEL,y)}/1000000),2)", DEC, f_grey)],
    }

def IS_ANALYSIS(c):
    hline, sref, href, RN, PCT, DEC, f_ital, f_grey, ycl = c.hline, c.sref, c.href, c.RN, c.PCT, c.DEC, c.f_ital, c.f_grey, c.ycl
    r = c.row_get(); c.subsection(c.ws(), r, f"EBITDA and Adjusted EBITDA ({UNITS})"); c.row_set(r + 1)
    hline("Operating income (EBIT)", lambda y: f"={sref('IS','Income from operations',y)}", bold=True)
    hline("D&A (cash flow statement)", lambda y: None); c.DA_ROW = c.row_get() - 1
    hline("EBITDA", lambda y: f"={sref('IS','Income from operations',y)}+{ycl(y)}{c.DA_ROW}", bold=True, sub=True)
    hline("EBITDA margin %", c.pct_of("EBITDA"), PCT, f_ital)
    hline("Stock compensation expense (cash flow statement)", lambda y: None); c.SBC_ROW = c.row_get() - 1
    hline("Other operating (income) expenses, net add-back", lambda y: f"=-{sref('IS','Other operating (income) expenses, net',y)}")
    hline("Adjusted EBITDA (calc.: EBITDA + SBC + other operating exp., net)", lambda y: f"={href('EBITDA',y)}+{ycl(y)}{c.SBC_ROW}+{href('Other operating (income) expenses, net add-back',y)}", bold=True)
    hline("Adjusted EBITDA (company, MD&A reconciliation)", lambda y: f"={RN(T_AEBITDA, A_EBITDA, y)}", font=f_ital)
    hline("Check: calculated − company Adjusted EBITDA (= other items in 'other, net')", lambda y: f"={href('Adjusted EBITDA (calculated: EBITDA + stock compensation + other operating expenses, net)',y)}-{href('Adjusted EBITDA (company, MD&A reconciliation)',y)}", font=f_grey)
    hline("Adjusted EBITDA margin % (company)", lambda y: f"={href('Adjusted EBITDA (company, MD&A reconciliation)',y)}/{sref('IS','Revenues',y)}", PCT, f_ital)
    hline("Programming costs (note)", lambda y: f"={RN(T_OPEX, O_PROG, y)}", font=f_ital)
    hline("Operating costs excl. programming", lambda y: f"=-{sref('IS','Operating costs and expenses (exclusive of items shown separately below)',y)}-{href('Programming costs (note)',y)}")
    c.row_set(c.row_get() + 1)
    r = c.row_get(); c.subsection(c.ws(), r, "Operating analysis (% of revenues)"); c.row_set(r + 1)
    hline("Operating costs and expenses % of revenues", lambda y: f"=-{sref('IS','Operating costs and expenses (exclusive of items shown separately below)',y)}/{sref('IS','Revenues',y)}", PCT, f_ital)
    hline("Programming costs % of revenues (note)", lambda y: f"={href('Programming costs (note)',y)}/{sref('IS','Revenues',y)}", PCT, f_ital)
    hline("Operating costs excl. programming % of revenues", lambda y: f"={href('Operating costs excl. programming',y)}/{sref('IS','Revenues',y)}", PCT, f_ital)
    hline("D&A % of revenues", lambda y: f"={ycl(y)}{c.DA_ROW}/{sref('IS','Revenues',y)}", PCT, f_ital)
    hline("Stock compensation % of revenues", lambda y: f"={ycl(y)}{c.SBC_ROW}/{sref('IS','Revenues',y)}", PCT, f_ital)
    hline("Other operating (income) expenses, net % of revenues", lambda y: f"=-{sref('IS','Other operating (income) expenses, net',y)}/{sref('IS','Revenues',y)}", PCT, f_ital)
    hline("Interest expense, net % of revenues", lambda y: f"=-{sref('IS','Interest expense, net',y)}/{sref('IS','Revenues',y)}", PCT, f_ital)
    hline("EBITDA / interest expense (x)", lambda y: f"=-{href('EBITDA',y)}/{sref('IS','Interest expense, net',y)}", DEC, f_ital)
    hline("Noncontrolling interest share of consolidated net income %", lambda y: f"=-{sref('IS','Less: Net income attributable to noncontrolling interests',y)}/{sref('IS','Consolidated net income',y)}", PCT, f_ital)
    c.row_set(c.row_get() + 1)

def BS_ANALYSIS(c):
    hline, sref, href, RN, PCT, DEC, f_ital, BS_YEARS = c.hline, c.sref, c.href, c.RN, c.PCT, c.DEC, c.f_ital, c.BS_YEARS
    r = c.row_get(); c.subsection(c.ws(), r, f"Balance sheet analysis ({UNITS})"); c.row_set(r + 1)
    hline("Cash and investments (cash and cash equivalents + noncurrent restricted cash)", lambda y: f"={sref('BS','Cash and cash equivalents',y)}+N({sref('BS','Restricted cash (noncurrent)',y)})", bold=True, years=BS_YEARS)
    c.HROW["Cash and investments"] = c.HROW["Cash and investments (cash and cash equivalents + noncurrent restricted cash)"]
    hline("Total financial debt (current portion + long-term debt + EIP financing facility)", lambda y: f"={sref('BS','Current portion of long-term debt',y)}+{sref('BS','Long-term debt',y)}+N({sref('BS','Equipment installment plan financing facility',y)})", bold=True, years=BS_YEARS)
    c.HROW["Total financial debt"] = c.HROW["Total financial debt (current portion + long-term debt + EIP financing facility)"]
    hline("Net cash / (net debt) — cash and investments − financial debt", lambda y: f"={href('Cash and investments',y)}-{href('Total financial debt',y)}", bold=True, years=BS_YEARS, sub=True)
    hline("Net financial debt / EBITDA (x)", lambda y: f"=-{href('Net cash / (net debt) — cash and investments − financial debt',y)}/{href('EBITDA',y)}", DEC, f_ital, years=BS_YEARS)
    hline("Net financial debt / Adjusted EBITDA (company) (x)", lambda y: f"=-{href('Net cash / (net debt) — cash and investments − financial debt',y)}/{href('Adjusted EBITDA (company, MD&A reconciliation)',y)}", DEC, f_ital, years=BS_YEARS)
    c.HROW["Net debt / Adjusted EBITDA (company) (x)"] = c.HROW["Net financial debt / Adjusted EBITDA (company) (x)"]
    hline("Total debt principal (debt note)", lambda y: f"={RN(T_DEBTSUM, S_TP, y) or RN(T_DEBTP, 'Total debt', y)}", font=f_ital, years=BS_YEARS)
    hline("Shares outstanding at year end (m)", lambda y: f"={sref('BS','Memo: Class A shares issued and outstanding (shares)',y)}/1000000", D1, years=BS_YEARS)
    hline("Book value per share — Charter shareholders' equity (USD)", lambda y: f"={sref('BS',chr(84)+'otal Charter shareholders'+chr(39)+' equity',y)}/{href('Shares outstanding at year end (m)',y)}", DEC, f_ital, years=BS_YEARS)
    hline("Net debt per share (USD)", lambda y: f"=-{href('Net cash / (net debt) — cash and investments − financial debt',y)}/{href('Shares outstanding at year end (m)',y)}", DEC, f_ital, years=BS_YEARS)
    hline("Franchises + goodwill + customer relationships", lambda y: f"={sref('BS','Franchises',y)}+{sref('BS','Goodwill',y)}+{sref('BS','Customer relationships, net',y)}", years=BS_YEARS)
    hline("Tangible equity (total equity − franchises − goodwill − customer relationships)", lambda y: f"={sref('BS',chr(84)+'otal shareholders'+chr(39)+' equity',y)}-{href('Franchises + goodwill + customer relationships',y)}", years=BS_YEARS)
    hline("Gross PP&E (net + accumulated depreciation)", lambda y: f"={sref('BS','Property, plant and equipment, net',y)}+{sref('BS','Memo: accumulated depreciation',y)}", years=BS_YEARS)
    hline("Accumulated depreciation % of gross PP&E", lambda y: f"={sref('BS','Memo: accumulated depreciation',y)}/{href('Gross PP&E (net + accumulated depreciation)',y)}", PCT, f_ital, years=BS_YEARS)
    hline("Working capital (current assets − current liabilities excl. current debt)", lambda y: f"={sref('BS','Total current assets',y)}-{sref('BS','Total current liabilities',y)}+{sref('BS','Current portion of long-term debt',y)}", years=BS_YEARS)
    hline("ROE % (net income to Charter / average Charter shareholders' equity)", lambda y: f"=IFERROR({sref('IS','Net income attributable to Charter shareholders',y)}/AVERAGE({sref('BS',chr(84)+'otal Charter shareholders'+chr(39)+' equity',y)},{sref('BS',chr(84)+'otal Charter shareholders'+chr(39)+' equity',y-1)}),\"-\")" if y - 1 in BS_YEARS else None, PCT, f_ital, years=BS_YEARS)
    hline("ROA % (consolidated net income / average total assets)", lambda y: f"=IFERROR({sref('IS','Consolidated net income',y)}/AVERAGE({sref('BS','Total assets',y)},{sref('BS','Total assets',y-1)}),\"-\")" if y - 1 in BS_YEARS else None, PCT, f_ital, years=BS_YEARS)
    hline("Return on invested capital % (EBIT × (1 − 21%) / (total equity + net debt), average)", lambda y: f"=IFERROR({sref('IS','Income from operations',y)}*(1-0.21)/AVERAGE({sref('BS',chr(84)+'otal shareholders'+chr(39)+' equity',y)}-{href('Net cash / (net debt) — cash and investments − financial debt',y)},{sref('BS',chr(84)+'otal shareholders'+chr(39)+' equity',y-1)}-{href('Net cash / (net debt) — cash and investments − financial debt',y-1)}),\"-\")" if y - 1 in BS_YEARS else None, PCT, f_ital, years=BS_YEARS)
    hline("Interest expense, net / average total financial debt % (approx. cost of debt)", lambda y: f"=IFERROR(-{sref('IS','Interest expense, net',y)}/AVERAGE({href('Total financial debt',y)},{href('Total financial debt',y-1)}),\"-\")" if y - 1 in BS_YEARS else None, PCT, f_ital, years=BS_YEARS)
    c.row_set(c.row_get() + 1)

def CF_ANALYSIS(c):
    hline, sref, href, RN, PCT, DEC, f_ital, f_grey, ycl = c.hline, c.sref, c.href, c.RN, c.PCT, c.DEC, c.f_ital, c.f_grey, c.ycl
    r = c.row_get(); c.subsection(c.ws(), r, f"Cash flow analysis ({UNITS})"); c.row_set(r + 1)
    hline("OCF / EBITDA %", lambda y: f"={sref('CF',OCF_LABEL,y)}/{href('EBITDA',y)}", PCT, f_ital)
    hline("Capex (purchases of property, plant and equipment)", lambda y: f"={sref('CF',CAPEX_LABEL,y)}")
    hline("Capex % of revenues (cash flow statement)", lambda y: f"=-{sref('CF',CAPEX_LABEL,y)}/{sref('IS','Revenues',y)}", PCT, f_ital)
    hline("Capex / D&A (x)", lambda y: f"=-{sref('CF',CAPEX_LABEL,y)}/{ycl(y)}{c.DA_ROW}", DEC, f_ital)
    hline("Free cash flow (OCF − capex)", lambda y: f"={sref('CF',OCF_LABEL,y)}+{sref('CF',CAPEX_LABEL,y)}", bold=True, sub=True)
    hline("Free cash flow (company definition: OCF − capex + change in accrued capex)", lambda y: f"={sref('CF',OCF_LABEL,y)}+{sref('CF',CAPEX_LABEL,y)}+{sref('CF','Change in accrued expenses related to capital expenditures',y)}", bold=True)
    hline("Free cash flow (company, MD&A)", lambda y: f"={RN(T_AEBITDA, A_FCF, y)}", font=f_ital)
    hline("Check: calculated − company free cash flow", lambda y: f"={href('Free cash flow (company definition: OCF − capex + change in accrued capex)',y)}-{href('Free cash flow (company, MD&A)',y)}", font=f_grey)
    hline("FCF margin % (OCF − capex)", c.pct_of("Free cash flow (OCF − capex)"), PCT, f_ital)
    c.HROW["FCF margin %"] = c.HROW["FCF margin % (OCF − capex)"]
    hline("FCF growth % (OCF − capex)", c.growth("Free cash flow (OCF − capex)"), PCT, f_ital)
    hline("FCF (company) per diluted share (USD)", lambda y: f"={href('Free cash flow (company definition: OCF − capex + change in accrued capex)',y)}/({sref('IS',WASO_DIL_LABEL,y)}/1000000)", DEC, f_ital)
    hline("Purchases of treasury stock (buybacks)", lambda y: f"={sref('CF',BUYBACK_LABEL,y)}", bold=True)
    hline("Buybacks + purchases of noncontrolling interest (A/N units)", lambda y: f"={sref('CF',BUYBACK_LABEL,y)}+{sref('CF','Purchase of noncontrolling interest',y)}", bold=True)
    hline("Buybacks + NCI purchases % of free cash flow (company definition)", lambda y: f"=-{href('Buybacks + purchases of noncontrolling interest (A/N units)',y)}/{href('Free cash flow (company definition: OCF − capex + change in accrued capex)',y)}", PCT, f_ital)
    hline("Net change in debt (borrowings − repayments, incl. EIP facility)", lambda y: f"={sref('CF','Borrowings of long-term debt',y)}+N({sref('CF','Borrowings of equipment installment plan financing facility',y)})+{sref('CF','Repayments of long-term debt',y)}")
    hline("Cash interest paid / interest expense, net %", lambda y: f"=IFERROR({sref('CF','Supplemental: cash paid for interest',y)}/-{sref('IS','Interest expense, net',y)},\"-\")", PCT, f_ital)
    hline("Cash taxes paid / income tax expense %", lambda y: f"=IFERROR({sref('CF','Supplemental: cash paid for taxes',y)}/-{sref('IS','Income tax benefit (expense)',y)},\"-\")", PCT, f_ital)
    c.row_set(c.row_get() + 1)

def EQ_CHECKS(c):
    n, add_audit = c.nlatest, c.add_audit
    for y in c.YEARS:
        # Class A shares roll-forward from the common stock note
        end, prev = n(T_BUYBACK, B_END, y), n(T_BUYBACK, B_END, y - 1)
        if end is not None and prev is not None:
            flows = sum((n(T_BUYBACK, k, y) or 0) for k in (B_OPT, B_RS, B_RSU, B_ESPP, B_ISS, B_ANX, B_TWC, B_LBI, B_REORG)) - (n(T_BUYBACK, B_TOTSH, y) or 0)
            add_audit("Notes — " + T_BUYBACK, "Class A shares roll-forward: prior year end + issuances − treasury purchases = year end", y, prev + flows, end, tol=0.5, source="common stock note")
        # allowance roll-forward continuity
        b, e_prev = n(T_ALLOW, AL_B, y), n(T_ALLOW, AL_E, y - 1)
        if b is not None and e_prev is not None:
            add_audit("Notes — " + T_ALLOW, "Allowance beginning of year = prior year end (info: FY2021 report reclassified the 2020 allowance)", y, b, e_prev, kind="info", source="allowance note")
        # equity statement: beginning of year = prior year end
        b, e_prev = c.latest("EQ", "Total shareholders' equity at beginning of period", y), c.latest("EQ", "Total shareholders' equity at end of period", y - 1)
        if b is not None and e_prev is not None:
            add_audit("Model — Equity", "Total equity beginning of period = prior year end", y, b, e_prev, source=c.src_text("EQ", "Total shareholders' equity at end of period", y))
        # intangibles roll-forward: customer relationships net(y) = net(y-1) − amortization (approx, USD bn stated)
        # pension: note total vs IS line (pre-2021)
        pn, is_pn = n(T_PENSION, PN_NET, y), c.latest("IS", "Other pension benefits (costs), net", y)
        if pn is not None and is_pn is not None:
            add_audit("Notes — " + T_PENSION, "Net periodic pension benefit (note) vs 'Other pension benefits (costs), net' in the income statement (info: 2016 service cost of 86 sits in operating costs)", y, pn, is_pn, kind="info", source="pension note")

# ---------------------------------------------------------------------------------------------- Cockpit / Assumptions
COCKPIT_EXTRA_MULTIPLES = [("EV / Adjusted EBITDA (company) (x)", "Adjusted EBITDA (company)"), ("EV / total customer relationships (USD k per customer)", "Total customer relationships (thousands)")]
COCKPIT_KEY_FINANCIALS = [("Revenues", "Net revenues"), ("YoY growth %", "YoY growth %"), ("Adjusted EBITDA (company)", "Adjusted EBITDA (company)"), ("Adjusted EBITDA margin %", "Adjusted EBITDA margin % (company)"),
                          ("EBITDA (EBIT + D&A)", "EBITDA"), ("Operating income (EBIT)", "Operating income (EBIT)"), ("EBIT margin %", "EBIT margin %"),
                          ("Net income attributable to Charter", "Net income (loss)"), ("Diluted EPS (USD)", "Diluted EPS (USD)"),
                          ("Net cash flows from operating activities", "Net cash provided by operating activities"), ("Free cash flow (company)", "Free cash flow (company)"),
                          ("Free cash flow (OCF − capex)", "Free cash flow (OCF − capex)"), ("Capex", "Purchases of property and equipment (capex)"),
                          ("Purchases of treasury stock (buybacks)", "Purchases of treasury stock (buybacks)"), ("Net cash / (net debt)", "Net cash / (net debt) — cash and investments − financial debt"),
                          ("Net debt / Adjusted EBITDA (x)", "Net debt / Adjusted EBITDA (company) (x)"),
                          ("Total customer relationships (k)", "Total customer relationships (thousands)"), ("Total Internet customers (k)", "Total Internet customers (thousands)"),
                          ("Total mobile lines (k)", "Total mobile lines (thousands)")]
COCKPIT_BOLD = ("Net revenues", "Adjusted EBITDA (company)", "Net income (loss)", "Free cash flow (company)")
ASSUMPTION_DRIVERS = [("Total customer relationships growth %", "Total customer relationships growth %"), ("Internet customers growth %", "Internet customers growth %"),
                      ("Mobile lines net adds (thousands)", "Mobile lines net adds (thousands)"), ("Video customers net adds (thousands)", "Video customers net adds (thousands)"),
                      ("Total revenue per customer relationship per month (USD)", "Total revenue per customer relationship per month (USD)"),
                      ("Programming costs % of revenues", "Programming costs % of revenues"), ("Operating costs excl. programming % of revenues", "Operating costs excl. programming % of revenues"),
                      ("Adjusted EBITDA margin % (company)", "Adjusted EBITDA margin % (company)"), ("D&A % of revenues", "D&A % of revenues"), ("Stock compensation % of revenues", "Stock compensation % of revenues"),
                      ("Interest expense, net / average total financial debt %", "Interest expense, net / average total financial debt % (approx. cost of debt)"), ("Effective tax rate %", "Effective tax rate %"),
                      ("Capex % of revenues", "Capex % of revenues (cash flow statement)"), ("Buybacks (USD m)", None), ("Net debt / Adjusted EBITDA target (x)", None)]

# ---------------------------------------------------------------------------------------------- methodology notes (Notes sheet)
PRESENTATION_NOTES = [
    "Most-recent-report rule: for every line and year the figure comes from the latest annual report that presents that year (P&L/CF: year N from report N+2; balance sheet: year N from report N+1). Earlier figures are kept in the Audit sheet ('Cross-report consistency') and any difference is listed there as RESTATED. Source: ten Forms 10-K (FY2016-FY2025) downloaded from SEC EDGAR and printed to PDF; page numbers refer to those PDFs.",
    "Scope: FY2016 is the first year after the Time Warner Cable and Bright House transactions (closed 18 May 2016), so 2016 contains Legacy Charter for the full year and TWC/Bright House from May. Pre-transaction years (2015 and earlier) are not transcribed; the FY2017 report's pro forma 2016 (revenues 40,023; Adjusted EBITDA 14,464) is kept in the Business combinations note.",
    "Signs: the income statement is transcribed as printed, i.e. the three 'Costs and expenses' lines positive (shown negative in the model) and every 'Other income (expenses)' line, income taxes and the noncontrolling interest already signed. 'Income tax benefit (expense)' is therefore positive for the 2016 and 2017 benefits (release of valuation allowance in 2016; 9,093 benefit from the 2017 Tax Cuts and Jobs Act remeasurement) and negative for expenses; the tax note follows the same sign.",
    "Share counts are kept as printed (actual shares); the analysis rows divide by 1,000,000 where millions are needed (shares outstanding, EPS checks, per-share figures). Charter does not present total liabilities, so the balance sheet subtotal checked is 'Total liabilities and shareholders' equity' = current liabilities + each long-term liability + total equity.",
    "Income statement presentation change (FY2021 report): loss on extinguishment of debt, gain (loss) on financial instruments and pension benefits (costs) were folded into a single 'Other income (expenses), net' line (detail moved to a note). 2019-2025 use the bundled presentation; 2016-2018 keep the detailed lines plus the residual 'Other expense, net (pre-2021 presentation)'. Labels differ because the content differs, so no false restatement is flagged.",
    "FY2017 report restated 2016 for ASU 2017-07 (pension): the 899 'Other pension benefits' moved from operating expenses to below operating income — 2016 'Other operating expenses, net' 86 -> 985 and income from operations 3,355 -> 2,456 (RESTATED in Audit). FY2018 report restated 2016 for ASU 2016-18 (restricted cash): the 22,264 escrow release moved out of investing activities into the cash balance (net change in cash 1,530 -> -20,734).",
    "Balance sheet: FY2019 report presented operating lease ROU assets and liabilities as separate lines; from the FY2020 report they sit in other noncurrent assets / accrued liabilities / other long-term liabilities, so 2019 is shown in the FY2020 presentation and the FY2019 lines appear only in the Audit as RESTATED. FY2021 report reclassified 2020 accounts receivable (2,201 -> 2,539) and prepaid expenses (707 -> 369) and merged the 3 of restricted cash into cash. FY2023 report renamed 'Accounts payable and accrued liabilities' to 'Accounts payable, accrued and other current liabilities'. 2024 Equipment installment plan financing facility first appears in the FY2024 report.",
    "Cash flow statement: 'Other, net' lines absorb items shown separately in earlier reports (accelerated vesting, pension, extinguishment, financial instruments in operating; real estate VIE investments in investing; VIE borrowings in financing), so several cross-report differences on 'Other, net' are presentation reclassifications (RESTATED, totals unchanged). The FY2025 report dropped the 'cash paid for taxes' supplemental line; 2024 is kept from the FY2024 report (1,581).",
    "Customer statistics: the FY2025 report redefined customer relationships to include mobile-only customers and renamed SMB as 'Small Business' and Enterprise PSUs as 'Mid-market & Large Business PSUs'; 2024 is shown under the new definition (32,214 total relationships vs 31,473 under the previous definition, kept as a memo row and flagged RESTATED). Connectivity customers are only disclosed from the FY2025 report. Reports up to FY2018 printed residential and small-business PSUs by product; the same figures are mapped to the residential/small-business customer rows.",
    "Revenue by product: three presentations. Up to the FY2022 report, 'Mobile' (service and device sales) and 'Other' were separate lines and residential/SMB/commercial excluded mobile; from the FY2023 report mobile service is inside residential/SMB and device sales inside 'Other'. The FY2025 report reallocated small amounts between video, small business, mid-market and other for 2023-2024 (RESTATED). Lines whose content changed carry the presentation in their label; 2021-2022 are shown in both presentations.",
    "Operating costs by type: the FY2023 report replaced 'Regulatory, connectivity and produced content / Costs to service customers / Marketing / Mobile / Other' with 'Other costs of revenue / Costs to service customers / Sales and marketing / Other'; the FY2024 report split costs to service customers into 'Field and technology operations' and 'Customer operations' and showed stock compensation separately; the FY2025 report re-allocated the functional lines again (e.g. 2024 sales and marketing 3,714 -> 3,590). Programming, other costs of revenue and stock compensation are comparable across presentations.",
    "Adjusted EBITDA (non-GAAP, as reconciled by the company in the MD&A): from FY2019 the reconciliation starts from net income attributable to Charter shareholders; FY2016-FY2018 started from consolidated net income. 'Other, net' includes other operating (income) expenses and, from the FY2021 report, all other income/expense items. The model also computes EBITDA (EBIT + D&A) and 'Adjusted EBITDA (calculated)' = EBITDA + stock compensation + other operating expenses, net; the grey check row shows the difference versus the company figure.",
    "Capital expenditures (NCTA categories, MD&A): 'Line extensions' is split into subsidized rural and other from the FY2023 report; the FY2023 report also restated 2022 categories (RESTATED). Pro forma 2016 capex (7,545) is not transcribed.",
    "Debt: instrument-level principal and accreted values come from the debt note (FY2016-FY2021 reports, two years each) and from the MD&A debt table (FY2022-FY2025 reports, year-end only); the note itself summarises debt by type from the FY2022 report. Accreted values are individually rounded, so the 2018 instrument sum is 2 above the printed total (tolerance applied). Sterling notes are remeasured at year-end rates.",
    "Notes transcribed in 3-year windows (P&L type): FY2025 (2023-2025), FY2022 (2020-2022), FY2019 (2017-2019) and FY2018 (2016), plus FY2023/FY2021/FY2020 where read; balance-sheet type notes (PP&E, intangibles, accrued liabilities, leases, deferred taxes, debt) from every report. Depreciation and amortization expense are only disclosed rounded to USD 0.1 bn and are kept as such.",
    "Not disclosed by the company in the 10-K: segment P&L (single reportable segment), passings by year (only narrative), quarterly figures (not requested), dividends (none paid). Comprehensive income statements exist only up to FY2018; from 2019 the company states that comprehensive income equals net income attributable to Charter shareholders.",
]
