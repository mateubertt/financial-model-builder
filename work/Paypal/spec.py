# -*- coding: utf-8 -*-
"""Company-specific layout spec for the historical model builder (PayPal Holdings, Inc.)."""

COMPANY = "PayPal Holdings, Inc."
SHORT = "PayPal"
TICKER = "PYPL (NASDAQ)"
UNITS = "USD m"
FY_END = "31-Dec"
YEARS = list(range(2016, 2026))         # income statement / cash flow / equity flows
BS_YEARS = list(range(2017, 2026))      # balance sheet (first report in the folder is FY2018 -> opening 2017)
SOURCE_FOLDER = "input/Paypal"
OUTPUT = "output/Paypal/PayPal Model.xlsx"

# Subtotal rows (as printed by the company) and the rows that add up to them. The Excel cell holds
# a SUM formula over the components; the Audit sheet compares it with the reported figure.
SUBTOTALS = {
    "IS": {
        "Total operating expenses": ["Transaction expense", "Transaction and credit losses", "Customer support and operations",
                                     "Sales and marketing", "Technology and development", "General and administrative",
                                     "Depreciation and amortization (separate line, pre-2019 presentation)", "Restructuring and other"],
        "Operating income": [("Net revenues", 1), ("Total operating expenses", -1)],
        "Income before income taxes": ["Operating income", "Other income (expense), net"],
        "Net income (loss)": [("Income before income taxes", 1), ("Income tax expense", -1)],
    },
    "CI": {
        "Other comprehensive income (loss), net of tax": [
            "Foreign currency translation adjustments (CTA)", "Tax (expense) benefit on foreign CTA, net",
            "Net investment hedges CTA gains (losses), net", "Tax (expense) benefit on net investment hedges CTA, net",
            "Unrealized gains (losses) on cash flow hedges, net", "Tax (expense) benefit on cash flow hedges, net",
            "Unrealized gains (losses) on available-for-sale debt securities / investments, net",
            "Tax (expense) benefit on available-for-sale debt securities / investments, net"],
        "Comprehensive income (loss)": ["Net income (loss)", "Other comprehensive income (loss), net of tax"],
    },
    "BS": {
        "Total current assets": ["Cash and cash equivalents", "Short-term investments", "Accounts receivable, net",
                                 "Loans and interest receivable, held for sale", "Loans and interest receivable, net of allowances",
                                 "Funds receivable and customer accounts", "Prepaid expenses and other current assets"],
        "Total assets": ["Total current assets", "Long-term investments", "Property and equipment, net", "Goodwill",
                         "Intangible assets, net", "Other assets"],
        "Total current liabilities": ["Accounts payable", "Short-term debt / notes payable", "Funds payable and amounts due to customers",
                                      "Accrued expenses and other current liabilities", "Income taxes payable"],
        "Total liabilities": ["Total current liabilities", "Deferred tax liability and other long-term liabilities", "Long-term debt"],
        "Total PayPal stockholders' equity": ["Common stock", "Preferred stock", "Treasury stock at cost", "Additional paid-in-capital",
                                              "Retained earnings", "Accumulated other comprehensive income (loss)"],
        "Total equity": ["Total PayPal stockholders' equity", "Noncontrolling interest"],
        "Total liabilities and equity": ["Total liabilities", "Total equity"],
    },
    "CF": {
        # components are "all rows between the previous subtotal and this one" -> resolved by the builder (SECTION_TOTALS)
    },
}
# Cash-flow statement: each total sums every row above it back to the previous total (statement order).
CF_SECTION_TOTALS = ["Net cash provided by operating activities",
                     "Net cash provided by (used in) investing activities",
                     "Net cash provided by (used in) financing activities"]
CF_NET_CHANGE = "Net change in cash, cash equivalents, and restricted cash"
CF_FX = "Effect of exchange rate changes on cash, cash equivalents, and restricted cash"
CF_BOP = "Cash, cash equivalents, and restricted cash at beginning of period"
CF_EOP = "Cash, cash equivalents, and restricted cash at end of period"
CF_RECON_TOTAL = "Reconciliation: total cash, cash equivalents, and restricted cash"
CF_RECON_PARTS = ["Reconciliation: cash and cash equivalents",
                  "Reconciliation: restricted cash in short-term and long-term investments",
                  "Reconciliation: restricted cash in funds receivable and customer accounts"]
CF_NON_FLOW_ROWS = ["Supplemental: cash paid for interest", "Supplemental: cash paid for income taxes, net"] + CF_RECON_PARTS + [CF_RECON_TOTAL]

# Rows shown as memo (not part of the statement arithmetic)
BS_MEMO_ROWS = ["Memo: shares outstanding (millions)", "Memo: treasury shares (millions)", "Memo: allowance on loans and interest receivable"]
IS_PER_SHARE_ROWS = ["EPS - Basic", "EPS - Diluted", "Weighted average shares - Basic", "Weighted average shares - Diluted"]

# Cross-statement checks (label pairs that must be equal for the same year)
CROSS_CHECKS = [
    ("IS", "Net income (loss)", "CF", "Net income (loss)", "Net income: income statement = cash flow statement"),
    ("IS", "Net income (loss)", "CI", "Net income (loss)", "Net income: income statement = comprehensive income"),
    ("IS", "Transaction and credit losses", "CF", "Transaction and credit losses", "Transaction and credit losses: P&L = CF add-back"),
    ("BS", "Cash and cash equivalents", "CF", "Reconciliation: cash and cash equivalents", "Cash: balance sheet = CF reconciliation"),
    ("BS", "Accumulated other comprehensive income (loss)", "NOTE:Accumulated other comprehensive income (Note 7)", "AOCI - total (ending)", "AOCI: balance sheet = AOCI note"),
    ("BS", "Memo: allowance on loans and interest receivable", "NOTE:Allowances - Schedule II", "Allowance for loans and interest receivable - ending", "Loan allowance: balance sheet = Schedule II"),
    ("BS", "Memo: shares outstanding (millions)", "EQ", "Shares outstanding at end of period (millions)", "Shares outstanding: balance sheet = equity statement"),
    ("IS", "Net revenues", "NOTE:Revenue by category and geography (Note 2)", "Total net revenues", "Net revenues: P&L = revenue note"),
    ("IS", "Other income (expense), net", "NOTE:Other income (expense), net (Note 7)", "Other income (expense), net", "Other income: P&L = note"),
    ("IS", "Income tax expense", "NOTE:Income taxes (Note 16)", "Income tax expense", "Income tax: P&L = tax note"),
    ("CF", "Depreciation and amortization", "NOTE:Depreciation and amortization split", "Total depreciation and amortization (cash flow statement)", "D&A: CF = D&A split note"),
    ("IS", "Restructuring and other", "NOTE:Restructuring and other (Note 17)", "Restructuring and other (income statement)", "Restructuring: P&L = note"),
    ("EQ", "Common stock repurchased (millions of shares)", "NOTE:Share repurchases and dividends (Note 14)", "Shares repurchased (millions)", "Shares repurchased: equity statement = buyback note (sign ignored)"),
    ("BS", "Long-term debt", "NOTE:Debt (Note 12)", "Total carrying amount of term debt (in long-term debt)", "Long-term debt: balance sheet vs term debt carrying amount (difference = Paidy facility)"),
]

# Note-internal sum checks: (topic, total row, component rows, description, compare_with=(stmt,label) or None)
NOTE_SUMS = [
    ("Revenue by category and geography (Note 2)", "Total net revenues", ["Transaction revenues", "Revenues from other value added services"], "Revenue by category adds to total"),
    ("Revenue by category and geography (Note 2)", ("IS", "Net revenues"), ["Net revenues - U.S.", "Net revenues - Other countries"], "Revenue by geography (U.S. + other countries, FY2023+ presentation) adds to net revenues (all components)"),
    ("Revenue by category and geography (Note 2)", ("IS", "Net revenues"), ["Net revenues - U.S.", "Net revenues - United Kingdom", "Net revenues - Other countries (excl. U.K.)"], "Revenue by geography (U.S. + U.K. + other, pre-FY2023 presentation) adds to net revenues (all components)"),
    ("Transaction and credit losses split (MD&A)", ("IS", "Transaction and credit losses"), ["Transaction losses", "Credit losses"], "Transaction losses + credit losses = P&L line"),
    ("Other income (expense), net (Note 7)", "Other income (expense), net", ["Interest income", "Interest expense", "Net gains (losses) on strategic investments", "Other", "Other (2016-2018 presentation, includes gains on strategic investments)"], "Other income components add to total"),
    ("Depreciation and amortization split", "Total depreciation and amortization (cash flow statement)", ["Depreciation and amortization of property and equipment", "Amortization of intangible assets"], "PP&E depreciation + intangible amortization = total D&A (info: in 2017 the company's own notes leave a 30 gap vs the cash flow statement — 649 + 126 vs 805)"),
    ("Stock-based compensation (Note 15)", "Total stock-based compensation expense", ["SBC - Customer support and operations", "SBC - Sales and marketing", "SBC - Technology and development", "SBC - General and administrative", "SBC - Restructuring and other", "SBC - Depreciation and amortization"], "SBC by line adds to total"),
    ("Income taxes (Note 16)", "Income tax expense", ["Total current income tax expense", "Total deferred income tax expense (benefit)"], "Current + deferred = income tax expense"),
    ("Income taxes (Note 16)", "Total current income tax expense", ["Current tax - Federal", "Current tax - State and local", "Current tax - Foreign"], "Current tax components"),
    ("Income taxes (Note 16)", "Total deferred income tax expense (benefit)", ["Deferred tax - Federal", "Deferred tax - State and local", "Deferred tax - Foreign"], "Deferred tax components"),
    ("Income taxes (Note 16)", ("IS", "Income before income taxes"), ["Income before income taxes - United States", "Income before income taxes - International"], "Pre-tax income US + International = P&L"),
    ("Income taxes (Note 16)", ("CF", "Deferred income taxes"), ["Total deferred income tax expense (benefit)"], "Deferred tax note = CF deferred income taxes"),
    ("Debt (Note 12)", "Total term debt (principal)", None, "Notes outstanding add to total term debt"),  # None -> all rows containing 'notes due'
    ("Debt (Note 12)", "Total carrying amount of term debt (in long-term debt)", ["Total term debt (principal)", "Unamortized premium (discount) and issuance costs, net", "Less: current portion of term debt (in accrued expenses)"], "Term debt carrying amount"),
    ("Debt (Note 12)", "Future principal payments: total", ["Future principal payments: year +1", "Future principal payments: year +2", "Future principal payments: year +3", "Future principal payments: year +4", "Future principal payments: year +5", "Future principal payments: thereafter"], "Debt maturities add to total"),
    ("Allowances - Schedule II", "Allowance for transaction losses and negative customer balances - ending", ["Allowance for transaction losses and negative customer balances - beginning", "Allowance for transaction losses - charged to net income", "Allowance for transaction losses - charges utilized / write-offs"], "Transaction loss allowance roll-forward"),
    ("Allowances - Schedule II", "Allowance for loans and interest receivable - ending", ["Allowance for loans and interest receivable - beginning", "Allowance for loans and interest receivable - charged to net income", "Allowance for loans and interest receivable - CECL adoption adjustment", "Allowance for loans and interest receivable - charges utilized / write-offs"], "Loan allowance roll-forward"),
    ("Allowances - Schedule II", ("NOTE:Transaction and credit losses split (MD&A)", "Transaction losses"), ["Allowance for transaction losses - charged to net income"], "Transaction losses charged to allowance = MD&A transaction losses"),
    ("Segment significant expenses (Note 18)", ("IS", "Net income (loss)"), ["Segment net income (loss)"], "Segment net income = consolidated net income"),
    ("Leases (Note 6)", "Total lease expense, net", ["Operating lease expense", "Finance lease expense - amortization of ROU assets", "Sublease income"], "Lease expense components"),
    ("Leases (Note 6)", "Total operating lease liabilities", ["Operating lease liabilities - current", "Operating lease liabilities - long-term"], "Operating lease liabilities current + long-term"),
    ("Leases (Note 6)", "Future minimum operating lease payments: total undiscounted", ["Future minimum operating lease payments: year +1", "Future minimum operating lease payments: year +2", "Future minimum operating lease payments: year +3", "Future minimum operating lease payments: year +4", "Future minimum operating lease payments: year +5", "Future minimum operating lease payments: thereafter"], "Lease maturities add to total"),
    ("Property and equipment (Note 7)", "Total property and equipment, gross", ["Computer equipment and software", "Internal use software and website development costs", "Land and buildings", "Leasehold improvements", "Furniture and fixtures", "Development in progress and other"], "PP&E gross components"),
    ("Property and equipment (Note 7)", "Total property and equipment, net", ["Total property and equipment, gross", "Accumulated depreciation and amortization"], "PP&E net = gross - accumulated depreciation"),
    ("Property and equipment (Note 7)", ("BS", "Property and equipment, net"), ["Total property and equipment, net"], "PP&E note = balance sheet"),
    ("Goodwill and intangibles (Note 5)", "Goodwill - end of year", ["Goodwill - beginning of year", "Goodwill acquired", "Goodwill adjustments (FX)"], "Goodwill roll-forward"),
    ("Goodwill and intangibles (Note 5)", ("BS", "Goodwill"), ["Goodwill - end of year"], "Goodwill note = balance sheet"),
    ("Goodwill and intangibles (Note 5)", ("BS", "Intangible assets, net"), ["Intangible assets, net"], "Intangibles note = balance sheet"),
    ("Goodwill and intangibles (Note 5)", "Intangibles gross - Total", ["Intangibles gross - Customer lists and user base", "Intangibles gross - Marketing related", "Intangibles gross - Developed technology", "Intangibles gross - All other"], "Intangibles gross components"),
    ("Restructuring and other (Note 17)", "Restructuring and other (income statement)", ["Restructuring charges (workforce / plans)", "Asset impairment charges (real estate)", "Losses on loans held for sale (sales and fair value adjustments) in restructuring and other", "Gain on sale of Happy Returns (net of transaction costs)"], "Restructuring and other components (approx.; other minor items)"),
    ("Accumulated other comprehensive income (Note 7)", "AOCI - total (ending)", ["AOCI - unrealized gains (losses) on cash flow hedges (ending)", "AOCI - unrealized gains (losses) on AFS debt securities (ending)", "AOCI - foreign CTA (ending)", "AOCI - net investment hedges CTA (ending)", "AOCI - estimated tax (ending)"], "AOCI components"),
    ("Key metrics (MD&A)", "Number of payment transactions per active account", None, "Transactions per active account = transactions / active accounts (±0.2)"),
    ("Share repurchases and dividends (Note 14)", ("EQ", "Cash dividends declared"), ["Dividends declared (total)"], "Dividends: note = equity statement (sign ignored)"),
    ("Loans and interest receivable (Note 11)", ("BS", "Loans and interest receivable, held for sale"), ["Loans and interest receivable, held for sale"], "Loans HFS: note = balance sheet"),
    ("Business combinations and divestitures (Note 4)", ("CF", "Proceeds from divestiture of business, net of cash divested"), ["Proceeds from divestiture (Happy Returns, net of cash)"], "Divestiture proceeds: note = CF"),
]

# Detail rows that later reports stopped disclosing: allowed to be filled from the most recent older
# report that has them (they are additional detail consistent with the totals, not a different figure).
NOTE_FILL_FROM_OLDER = {
    "Revenue by category and geography (Note 2)": ["Net revenues - United Kingdom", "Net revenues - Other countries (excl. U.K.)"],
    "Key metrics (MD&A)": ["Percent of cross-border TPV"],                       # 2018: FY2020 MD&A graph page did not print it; FY2019 table has 19%
    "Debt (Note 12)": ["Weighted average interest rate on credit facility borrowings"],
}

# Topics shown at the top of 'Historicals' (before the statements); the rest go to 'Notes detail'
TOP_TOPICS = ["Key metrics (MD&A)", "Revenue by category and geography (Note 2)", "Transaction and credit losses split (MD&A)", "Employees"]

# Derived KPI rows (formulas) placed under the KPI block. fn(y, sref, RN, href) -> formula string.
#   sref(stmt, label, y): cell of a statement line; RN(topic, label, y): cell of a note line; href(label, y): cell of an analysis row
KM, RV = "Key metrics (MD&A)", "Revenue by category and geography (Note 2)"
DERIVED_KPIS = [
    ("TPV growth %", lambda y, s, n, h: f"={n(KM,'Total payment volume - TPV (USD millions)',y)}/{n(KM,'Total payment volume - TPV (USD millions)',y-1)}-1", '0.0%_);\\(0.0%\\);"-"_);@_)'),
    ("Transaction revenues growth %", lambda y, s, n, h: f"={n(RV,'Transaction revenues',y)}/{n(RV,'Transaction revenues',y-1)}-1", '0.0%_);\\(0.0%\\);"-"_);@_)'),
    ("Other value added services growth %", lambda y, s, n, h: f"={n(RV,'Revenues from other value added services',y)}/{n(RV,'Revenues from other value added services',y-1)}-1", '0.0%_);\\(0.0%\\);"-"_);@_)'),
    ("Take rate % (transaction revenues / TPV)", lambda y, s, n, h: f"={n(RV,'Transaction revenues',y)}/{n(KM,'Total payment volume - TPV (USD millions)',y)}", '0.00%_);\\(0.00%\\);"-"_);@_)'),
    ("Total take rate % (net revenues / TPV)", lambda y, s, n, h: f"={s('IS','Net revenues',y)}/{n(KM,'Total payment volume - TPV (USD millions)',y)}", '0.00%_);\\(0.00%\\);"-"_);@_)'),
    ("Transaction expense rate % (of TPV)", lambda y, s, n, h: f"=-{s('IS','Transaction expense',y)}/{n(KM,'Total payment volume - TPV (USD millions)',y)}", '0.00%_);\\(0.00%\\);"-"_);@_)'),
    ("Transaction and credit loss rate % (of TPV)", lambda y, s, n, h: f"=-{s('IS','Transaction and credit losses',y)}/{n(KM,'Total payment volume - TPV (USD millions)',y)}", '0.00%_);\\(0.00%\\);"-"_);@_)'),
    ("Transaction margin rate % (of TPV)", lambda y, s, n, h: f"={h('Transaction margin (net revenues − transaction expense − losses)',y)}/{n(KM,'Total payment volume - TPV (USD millions)',y)}", '0.00%_);\\(0.00%\\);"-"_);@_)'),
    ("Active accounts growth %", lambda y, s, n, h: f"={n(KM,'Active accounts at period end (millions)',y)}/{n(KM,'Active accounts at period end (millions)',y-1)}-1", '0.0%_);\\(0.0%\\);"-"_);@_)'),
    ("Payment transactions growth %", lambda y, s, n, h: f"={n(KM,'Number of payment transactions (millions)',y)}/{n(KM,'Number of payment transactions (millions)',y-1)}-1", '0.0%_);\\(0.0%\\);"-"_);@_)'),
    ("Transactions per active account (calculated)", lambda y, s, n, h: f"={n(KM,'Number of payment transactions (millions)',y)}/{n(KM,'Active accounts at period end (millions)',y)}", '#,##0.0_);\\(#,##0.0\\);"-"_);@_)'),
    ("Net revenues per active account (USD)", lambda y, s, n, h: f"={s('IS','Net revenues',y)}/{n(KM,'Active accounts at period end (millions)',y)}", '#,##0.00_);\\(#,##0.00\\);"-"_);@_)'),
    ("Average transaction size (USD) — TPV / transactions", lambda y, s, n, h: f"={n(KM,'Total payment volume - TPV (USD millions)',y)}/{n(KM,'Number of payment transactions (millions)',y)}", '#,##0.00_);\\(#,##0.00\\);"-"_);@_)'),
    ("Revenues from other value added services % of net revenues", lambda y, s, n, h: f"={n(RV,'Revenues from other value added services',y)}/{s('IS','Net revenues',y)}", '0.0%_);\\(0.0%\\);"-"_);@_)'),
    ("U.S. % of net revenues", lambda y, s, n, h: f"={n(RV,'Net revenues - U.S.',y)}/{s('IS','Net revenues',y)}", '0.0%_);\\(0.0%\\);"-"_);@_)'),
    ("Net revenues per employee (USD k)", lambda y, s, n, h: f"={s('IS','Net revenues',y)}/{n('Employees','Employees at year end (approx.)',y)}*1000", '#,##0_);\\(#,##0\\);"-"_);@_)'),
]

# Order of topics in the "Notes detail" sheet (anything not listed is appended alphabetically)
KPI_TOPIC_ORDER = [
    "Key metrics (MD&A)", "Revenue by category and geography (Note 2)", "Transaction and credit losses split (MD&A)",
    "Segment significant expenses (Note 18)", "FX impact (MD&A)", "Other income (expense), net (Note 7)",
    "Depreciation and amortization split", "Stock-based compensation (Note 15)", "Income taxes (Note 16)",
    "Debt (Note 12)", "Leases (Note 6)", "Property and equipment (Note 7)", "Goodwill and intangibles (Note 5)",
    "Loans and interest receivable (Note 11)", "Allowances - Schedule II", "Share repurchases and dividends (Note 14)",
    "Restructuring and other (Note 17)", "Accumulated other comprehensive income (Note 7)",
    "Business combinations and divestitures (Note 4)", "Employees",
]
# Rows that are ratios/percentages (formatted 0.0%) or per-unit figures (0.00)
PCT_HINTS = ["Percent", "Effective income tax rate", "Weighted-average discount rate", "(% of total)", "Weighted average interest rate"]  # whole-word 'rate'/'percent' handled by the builder
DEC_HINTS = ["per active account", "per share", "(USD)", "(years)", "USD billions", "EPS"]

# Presentation changes / methodology notes (free text for the Notes sheet)
PRESENTATION_NOTES = [
    "Most-recent-report rule: for every line and year the figure comes from the latest annual report that presents that year "
    "(P&L/CF: year N from report N+2; balance sheet: year N from report N+1). Earlier figures are kept in the Audit sheet "
    "('Cross-report consistency') and any difference is listed there as a restatement.",
    "FY2018 report (years 2016-2018) presents operating expenses with a separate 'Depreciation and amortization' line and "
    "'Product development'. From the FY2019 report onwards D&A is allocated into the functional lines and the line is renamed "
    "'Technology and development'. 2017 and 2018 are shown in the new presentation (from the FY2019 report); 2016 is only "
    "available in the old presentation, so its D&A (724) sits on the separate line and 2016 functional lines are not comparable.",
    "'Transaction and loan losses' (reports up to FY2019) was renamed 'Transaction and credit losses' (CECL, 2020). "
    "'Restructuring and other charges' was renamed 'Restructuring and other' (FY2023 report).",
    "In Q1-2018 PayPal redefined 'active accounts' and 'TPV' (platform access partners, partner payment solutions, merchant debit "
    "card); 2016-2017 key metrics are the restated figures of the FY2018 report.",
    "The FY2023 report merged 'Income taxes payable' into 'Accrued expenses and other current liabilities' and restated 2022 "
    "funds receivable / funds payable (netting); the FY2025 report restated the 2024 balance sheet for SAB 122 (crypto "
    "safeguarding asset and liability of 2,886 derecognized: prepaid expenses and accrued expenses) and reclassified 2024 cash "
    "flow items (collateral / other). See Audit sheet for every restated figure.",
    "Revenue by geography: the U.K. was shown separately until the FY2022 report; from FY2023 the company only discloses U.S. / "
    "Other countries (U.K. included). For 2021-2022 both presentations are shown: 'Other countries' (FY2023/FY2024 reports, "
    "includes U.K.) and 'United Kingdom' + 'Other countries (excl. U.K.)' (FY2022 report). Not a restatement.",
    "Other presentation changes flagged RESTATED in the Audit sheet but not changes of figures: (a) FY2025 report splits the tax "
    "effect on foreign CTA from the CTA line (2024: -204 shown as -218 + 14); (b) FY2019 report shows 'gains on strategic "
    "investments' separately inside other income (2018: 91 'Other' becomes 4 'Other' + 87 gains); (c) FY2019 report reallocates "
    "2017-2018 stock-based compensation by function in line with the D&A reclassification; (d) cash flow statement: the FY2022 "
    "report merged 'Income taxes payable' into other liabilities, the FY2023 report moved collateral posted/received out of "
    "'other assets/liabilities' into investing/financing, and the FY2025 report reclassified 2024 'other' investing items and "
    "customer-account restricted cash (+100).",
    "Notes other than key metrics and revenue disaggregation were transcribed from the FY2025 (2023-2025), FY2022 (2020-2022), "
    "FY2019 (2017-2019) and FY2018 (2016) reports; the debt table from FY2025, FY2023, FY2021, FY2019 and FY2018.",
    "Not disclosed by the company in the 10-K: segment P&L (single segment), capex by type, non-GAAP measures (only in earnings "
    "releases), quarterly figures (not requested).",
]
