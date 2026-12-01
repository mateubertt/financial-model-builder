# -*- coding: utf-8 -*-
"""Charter — canonical topic names and row labels shared by notes.py / notes_older.py / spec.py.
Where the company changed the CONTENT of a line between reports, the label carries the presentation
(e.g. '(pre-FY2023 presentation)') so that the audit does not flag false restatements."""

# ---- topics
T_CUST = "Customer statistics (MD&A, thousands)"
T_REV = "Revenue by product line (Note: Revenues / MD&A)"
T_OPEX = "Operating costs and expenses by type (Note / MD&A)"
T_AEBITDA = "Adjusted EBITDA and free cash flow (MD&A, non-GAAP)"
T_CAPEX = "Capital expenditures by category (MD&A, NCTA guidelines)"
T_EMPL = "Employees"
T_OTHOP = "Other operating (income) expenses, net (Note)"
T_OTHINC = "Other income (expenses), net (Note)"
T_FIN = "Gain (loss) on financial instruments, net (Note: derivatives)"
T_EXT = "Loss on extinguishment of debt (Note)"
T_TAX = "Income taxes (Note)"
T_DTA = "Deferred tax assets and liabilities (Note)"
T_DEBTSUM = "Debt summary by type, fair value and rates (Note / MD&A)"
T_DEBTP = "Debt by instrument — principal amount (Note / MD&A)"
T_DEBTA = "Debt by instrument — accreted (carrying) value (Note / MD&A)"
T_MAT = "Debt maturities (Note / contractual obligations)"
T_PPE = "Property, plant and equipment (Note)"
T_INT = "Franchises, goodwill and other intangible assets (Note)"
T_AP = "Accounts payable, accrued and other current liabilities (Note)"
T_LEASE = "Leases (Note)"
T_SBC = "Stock compensation plans (Note; shares in thousands, prices in USD)"
T_BUYBACK = "Share repurchases and Class A shares (Note: Common stock; actual shares)"
T_NCI = "Noncontrolling interests — Advance/Newhouse (Note)"
T_PENSION = "Pension (Note)"
T_ALLOW = "Allowance for doubtful accounts (Note)"
T_INV = "Investments, EIP receivables and contract balances (Note)"
T_MA = "Business combinations — TWC and Bright House (Note 3, FY2017 report)"

# ---- customer statistics
C_RES_CR = "Residential customer relationships"
C_SB_CR = "Small business customer relationships (SMB)"
C_TOT_CR = "Total customer relationships"
C_RES_ARPU = "Monthly residential revenue per residential customer (USD)"
C_SB_ARPU = "Monthly small business revenue per small business customer (USD)"
C_RES_CONN, C_SB_CONN, C_TOT_CONN = "Residential connectivity customers", "Small business connectivity customers", "Total connectivity customers"
C_RES_INT, C_SB_INT, C_TOT_INT = "Residential Internet customers", "Small business Internet customers", "Total Internet customers"
C_RES_VID, C_SB_VID, C_TOT_VID = "Residential video customers", "Small business video customers", "Total video customers"
C_RES_VOI, C_SB_VOI, C_TOT_VOI = "Residential voice customers", "Small business voice customers", "Total voice customers"
C_RES_MOB, C_SB_MOB, C_TOT_MOB = "Residential mobile lines", "Small business mobile lines", "Total mobile lines"
C_RES_PSU, C_SB_PSU = "Total residential PSUs (video + Internet + voice)", "Total small business PSUs (video + Internet + voice)"
C_ENT_PSU = "Mid-market & large business PSUs (Enterprise PSUs)"
C_MEMO_OLD = "Memo: total customer relationships excl. mobile-only customers (pre-FY2025 definition)"

# ---- revenue by product
R_INT, R_MOB, R_CONN, R_VID, R_VOI = "Internet", "Mobile service", "Connectivity (Internet + mobile service)", "Video", "Voice"
R_RES = "Residential revenue"
R_SB = "Small business (SMB)"
R_ENT = "Mid-market & large business (Enterprise)"
R_COM = "Commercial revenue"
R_ADV = "Advertising sales"
R_OTH = "Other (incl. mobile and video device sales; FY2023+ presentation)"
R_TOT = "Total revenues"
R_RES_OLD = "Residential revenue excl. mobile (Internet + video + voice; reported line up to FY2022)"
R_SB_OLD = "Small and medium business (pre-FY2023 presentation, excl. mobile)"
R_COM_OLD = "Commercial revenue (pre-FY2023 presentation, excl. mobile)"
R_MOB_OLD = "Mobile (service and devices; pre-FY2023 presentation)"
R_OTH_OLD = "Other (pre-FY2023 presentation, excl. mobile devices)"

# ---- operating costs by type
O_PROG = "Programming"
O_OCR = "Other costs of revenue"
O_FTO25, O_CO25, O_MKT25, O_OTH25 = "Field and technology operations (FY2025 presentation)", "Customer operations (FY2025 presentation)", "Marketing and residential sales (FY2025 presentation)", "Other expense (FY2025 presentation)"
O_SBC = "Stock compensation expense (within operating costs)"
O_TRANS25 = "Transition expenses (Cox Transactions)"
O_FTO24, O_CO24, O_OTH24 = "Field and technology operations (FY2024 presentation)", "Customer operations (FY2024 presentation)", "Other (FY2024 presentation)"
O_SM = "Sales and marketing (FY2023-FY2024 presentation)"
O_CTSC23, O_OTH23 = "Costs to service customers (FY2023 presentation)", "Other (FY2023 presentation, incl. stock compensation)"
O_REG = "Regulatory, connectivity and produced content (pre-FY2023 presentation)"
O_CTSC, O_MKT, O_MOBILE, O_OTH = "Costs to service customers (pre-FY2023 presentation)", "Marketing (pre-FY2023 presentation)", "Mobile (pre-FY2023 presentation)", "Other (pre-FY2023 presentation)"
O_CTSC17, O_MKT17, O_TRANS17, O_OTH17 = "Costs to service customers (FY2016-FY2017 presentation)", "Marketing (FY2016-FY2017 presentation)", "Transition costs (TWC/Bright House integration)", "Other (FY2016-FY2017 presentation)"
O_TOT = "Total operating costs and expenses"

# ---- Adjusted EBITDA
A_NI = "Net income attributable to Charter shareholders"
A_NCI = "Plus: net income attributable to noncontrolling interest"
A_CNI = "Consolidated net income (pre-FY2019 presentation start)"
A_INT = "Interest expense, net"
A_TAX = "Income tax (benefit) expense"
A_DA = "Depreciation and amortization"
A_SBC = "Stock compensation expense"
A_EXT = "Loss on extinguishment of debt"
A_FIN = "(Gain) loss on financial instruments, net"
A_PEN = "Other pension (benefits) costs, net"
A_OTH_OLD = "Other, net (pre-FY2021 presentation: other expense and other operating expenses)"
A_OTH = "Other, net (FY2021+ presentation: all other income/expense and other operating items)"
A_OTH16 = "Other, net (FY2016 report presentation, incl. pension benefit)"
A_EBITDA = "Adjusted EBITDA"
A_OCF = "Net cash flows from operating activities"
A_CAPEX = "Less: purchases of property, plant and equipment"
A_ACCR = "Change in accrued expenses related to capital expenditures"
A_FCF = "Free cash flow"
A_MGMT = "Memo: management fees excluded from covenant Adjusted EBITDA"

# ---- capex
X_CPE, X_SI, X_UR, X_SC = "Customer premise equipment", "Scalable infrastructure", "Upgrade/rebuild", "Support capital"
X_EXLE = "Capital expenditures, excluding line extensions"
X_RURAL, X_OTHLE, X_LE = "Subsidized rural construction line extensions", "Other line extensions", "Total line extensions"
X_TOT = "Total capital expenditures"
X_COM, X_RURALI, X_MOB, X_DIG, X_TRANS = "Of which: commercial services", "Of which: subsidized rural construction initiative", "Of which: mobile", "Of which: all-digital transition", "Of which: transition (integration)"
X_GRANTS = "Memo: state broadband grants recorded as reduction of PP&E"

# ---- other operating
G_SPECIAL, G_MA, G_MR, G_DISP, G_PEN16, G_TOT = "Special charges, net", "Merger and acquisition costs (Cox)", "Merger and restructuring costs (TWC/Bright House)", "(Gain) loss on disposal of assets, net", "Other pension benefits (within other operating, FY2016 report only)", "Other operating (income) expenses, net"
# ---- other income
I_EXT, I_FIN, I_PEN, I_EQ, I_TOT = "Gain (loss) on extinguishment of debt", "Gain (loss) on financial instruments, net", "Net periodic pension benefit (costs)", "Loss on equity investments, net", "Other income (expenses), net (note total)"
# ---- financial instruments
F_CC, F_FX, F_IR, F_TERM, F_AOCI, F_TOT = "Change in fair value of cross-currency derivative instruments", "Foreign currency remeasurement of Sterling Notes to U.S. dollars", "Change in fair value of interest rate derivative instruments", "Loss on termination of interest rate derivative instruments", "Reclassification from AOCI on discontinuance of hedge accounting", "Gain (loss) on financial instruments, net"
# ---- extinguishment
E_CCOH, E_TWC, E_CCO, E_CF, E_TOT = "CCO Holdings notes redemption", "Time Warner Cable, LLC notes redemption", "Charter Operating notes redemption", "Charter Operating credit facility refinancing", "Loss on extinguishment of debt"
# ---- taxes (sign convention of the income statement: benefit positive, expense negative)
TX_CF, TX_CS, TX_C = "Current federal income taxes", "Current state income taxes", "Current income tax benefit (expense)"
TX_DF, TX_DS, TX_D = "Deferred federal income taxes", "Deferred state income taxes", "Deferred income tax benefit (expense)"
TX_TOT = "Income tax benefit (expense)"
TX_STAT, TX_STATE, TX_UTP, TX_ND, TX_NCI, TX_SBC, TX_CRED, TX_RATE, TX_VA, TX_ORG, TX_OTH = "Statutory federal income taxes", "State income taxes, net of federal effect", "Change in uncertain tax positions", "Nondeductible or nontaxable items", "Net income attributable to noncontrolling interest", "Excess stock compensation", "Federal tax credits", "Tax rate changes", "Change in valuation allowance", "Organizational restructuring", "Other (rate reconciliation)"
TX_ETR = "Effective tax rate (as stated)"
TX_CASHF, TX_CASHS, TX_CASH = "Cash paid for U.S. federal income taxes, net", "Cash paid for state and local income taxes, net", "Cash paid for income taxes (tax note)"
# ---- deferred taxes (assets and liabilities as positive amounts)
D_CF, D_ACC, D_GROSS, D_VA, D_DTA, D_PART, D_LACC, D_DTL, D_NET = "DTA: loss carryforwards", "DTA: accrued and other", "Total gross deferred tax assets", "Less: valuation allowance", "Deferred tax assets, net of valuation allowance", "DTL: investment in partnership", "DTL: accrued and other", "Deferred tax liabilities", "Net deferred tax liabilities"
# ---- debt summary
S_UP, S_UC, S_UF, S_UR = "Senior unsecured notes — principal", "Senior unsecured notes — carrying value", "Senior unsecured notes — fair value", "Senior unsecured notes — weighted average interest rate"
S_SP, S_SC, S_SF, S_SR = "Senior secured notes and debentures — principal", "Senior secured notes and debentures — carrying value", "Senior secured notes and debentures — fair value", "Senior secured notes and debentures — weighted average interest rate"
S_CP, S_CC, S_CF, S_CR = "Credit facilities — principal", "Credit facilities — carrying value", "Credit facilities — fair value", "Credit facilities — weighted average interest rate"
S_TP, S_TC, S_TF, S_TR = "Total debt — principal", "Total debt — carrying value", "Total debt — fair value", "Total debt — weighted average interest rate"
S_NC, S_NF = "Senior notes and debentures — carrying value (fair value note, pre-FY2022)", "Senior notes and debentures — fair value (fair value note, pre-FY2022)"
S_AVAIL = "Availability under Charter Operating credit facilities (approx.)"
S_FIXED = "Percent of principal at fixed rate"
S_LEV = "CCO Holdings leverage ratio (indenture)"
# ---- maturities
M_P = "Principal payments: year +%d"
M_I = "Interest payments: year +%d"
M_PT, M_PTOT, M_IT, M_ITOT = "Principal payments: thereafter", "Principal payments: total", "Interest payments: thereafter", "Interest payments: total"
M_P1, M_P13, M_P35, M_P5 = "Principal due within 1 year (contractual obligations)", "Principal due in 1-3 years", "Principal due in 3-5 years", "Principal due after 5 years"
# ---- PP&E
P_CDS, P_CPE, P_VEH, P_BLD, P_FFE, P_GROSS, P_ACC, P_NET, P_DEPR = "Cable distribution systems", "Customer premise equipment and installations", "Vehicles and equipment", "Buildings and improvements", "Furniture, fixtures and equipment", "Total property, plant and equipment, gross", "Less: accumulated depreciation", "Property, plant and equipment, net", "Depreciation expense (USD bn, as stated)"
# ---- intangibles
N_FR, N_GW, N_SPEC, N_TM, N_OTHI, N_INDEF = "Franchises (indefinite-lived)", "Goodwill", "Wireless spectrum licenses (CBRS)", "Trademarks", "Other indefinite-lived intangible assets", "Total indefinite-lived intangible assets"
N_CRG, N_CRA, N_CRN = "Customer relationships — gross", "Customer relationships — accumulated amortization", "Customer relationships — net"
N_OG, N_OA, N_ON = "Other finite-lived intangible assets — gross", "Other finite-lived intangible assets — accumulated amortization", "Other finite-lived intangible assets — net"
N_FG, N_FA, N_FN = "Total finite-lived intangible assets — gross", "Total finite-lived intangible assets — accumulated amortization", "Total finite-lived intangible assets — net"
N_AMORT = "Amortization expense (customer relationships and other intangibles; USD bn, as stated)"
N_EXP = "Expected amortization: year +%d"
N_EXPT, N_EXPTOT = "Expected amortization: thereafter", "Expected amortization: total"
# ---- accrued liabilities
L_AP, L_DEF, L_PROG, L_LAB, L_CAPEX, L_INT, L_TAX, L_PC, L_OL, L_STB, L_OTH, L_TOT = "Accounts payable — trade", "Deferred revenue", "Accrued programming costs", "Accrued labor (compensation)", "Accrued capital expenditures", "Accrued interest", "Taxes and regulatory fees", "Property and casualty", "Operating lease liabilities (current)", "Short-term borrowings (deferred payment program)", "Other accrued and current liabilities", "Total accounts payable, accrued and other current liabilities"
L_SCF, L_DPP = "Memo: supply chain finance obligations outstanding (in AP trade / accrued capex)", "Memo: deferred payment program obligations outstanding (in short-term borrowings)"
# ---- leases
LE_EXP, LE_CASH, LE_ROUOBT, LE_ROU, LE_CUR, LE_LT, LE_TOT, LE_TERM, LE_RATE = "Operating lease expense (incl. short-term and variable)", "Cash paid for operating lease liabilities", "ROU assets obtained in exchange for operating lease obligations", "Operating lease right-of-use assets (in other noncurrent assets)", "Operating lease liabilities — current", "Operating lease liabilities — long-term", "Total operating lease liabilities", "Weighted average remaining lease term (years)", "Weighted average discount rate"
LE_M = "Lease maturities: year +%d"
LE_MT, LE_UND, LE_DISC = "Lease maturities: thereafter", "Undiscounted lease cash flow commitments", "Reconciling impact from discounting"
LE_FIN_AM, LE_FIN_INT, LE_SUB, LE_NETEXP, LE_FROU, LE_FLIAB = "Finance lease expense — amortization of ROU assets", "Finance lease expense — interest", "Sublease income", "Total lease related expenses, net", "Finance lease ROU assets (in PP&E)", "Total finance lease liabilities"
# ---- stock comp
K_OB, K_OG, K_OC, K_OX, K_OCAN, K_OE, K_OWAEP, K_OEX, K_OFV = "Stock options outstanding, beginning of period (thousands)", "Stock options granted (thousands)", "Stock options converted (TWC awards, thousands)", "Stock options exercised (thousands)", "Stock options canceled (thousands)", "Stock options outstanding, end of period (thousands)", "Weighted average exercise price of options outstanding (USD)", "Options exercisable, end of period (thousands)", "Weighted average fair value of options granted (USD)"
K_RB, K_RG, K_RC, K_RV, K_RCAN, K_RE, K_RP, K_UNREC = "RSUs outstanding, beginning of period (thousands)", "RSUs granted (thousands)", "RSUs converted (TWC awards, thousands)", "RSUs vested (thousands)", "RSUs canceled (thousands)", "RSUs outstanding, end of period (thousands)", "Weighted average grant price of RSUs outstanding (USD)", "Unrecognized compensation — stock options"
# ---- buybacks / shares
B_SH, B_USD, B_TWSH, B_TWUSD, B_EXSH, B_TOTSH, B_TOTUSD = "Share buybacks (shares)", "Share buybacks (USD m)", "Shares withheld for income tax (shares)", "Shares withheld for income tax (USD m)", "Shares withheld for option exercise cost (shares)", "Total purchase of treasury stock (shares)", "Total purchase of treasury stock (USD m)"
B_LBSH, B_LBUSD, B_AUTH = "Of which: shares purchased from Liberty Broadband (shares)", "Of which: shares purchased from Liberty Broadband (USD m)", "Remaining board repurchase authority at year end (USD m)"
B_END, B_OPT, B_RS, B_RSU, B_ESPP, B_ISS, B_ANX, B_TWC, B_LBI, B_REORG = "Class A shares outstanding, end of period (shares)", "Exercise of stock options (shares)", "Restricted stock issuances, net of cancellations (shares)", "Restricted stock unit vesting (shares)", "Employee stock purchase plan issuances (shares)", "Issuance of equity (shares)", "Exchange of Charter Holdings units held by A/N (shares)", "Issuance of shares in TWC Transaction (shares)", "Issuance of shares to Liberty Broadband for cash (shares)", "Reorganization of common stock (shares)"
# ---- NCI
Q_UNITS, Q_PRICE, Q_USD, Q_CV, Q_APIC = "Charter Holdings common units purchased from A/N (units)", "Average price per unit purchased (USD)", "Purchase of noncontrolling interest (USD m)", "Decrease in noncontrolling interest based on carrying value", "Excess purchase price recorded to APIC, net of tax"
Q_CHG_NCI, Q_CHG_APIC = "Change in NCI ownership — (decrease) increase in noncontrolling interest", "Change in NCI ownership — increase (decrease) in APIC, net of tax"
Q_XU, Q_XUSD, Q_XCV, Q_XAPIC = "A/N exchange — units exchanged (units)", "A/N exchange — amount (USD m)", "A/N exchange — decrease in NCI carrying value", "A/N exchange — increase in APIC, net of tax and TRA"
Q_HELD, Q_PREF, Q_NIAN, Q_DIST, Q_OWN = "A/N Charter Holdings common units held, year end (millions)", "A/N Charter Holdings convertible preferred units held (millions)", "Net income of Charter Holdings attributable to A/N common interest", "Pro rata tax distributions to A/N", "A/N weighted average effective common ownership (approx.)"
# ---- pension
PN_SVC, PN_INT, PN_RET, PN_CURT, PN_REM, PN_NET = "Service cost", "Interest cost", "Expected return on plan assets", "Pension curtailment gain", "Remeasurement gain (loss)", "Net periodic pension benefit (costs)"
PN_PBO, PN_FVA, PN_FUND, PN_RECOG, PN_ERR, PN_DR = "Projected benefit obligation, end of year (qualified plan)", "Fair value of plan assets, end of year", "Funded status", "Net amounts recognized in the balance sheet", "Expected long-term rate of return on plan assets", "Discount rate (net periodic cost)"
# ---- allowance
AL_B, AL_C, AL_W, AL_E = "Allowance — balance, beginning of period", "Allowance — charged to expense", "Allowance — uncollected balances written off, net of recoveries", "Allowance — balance, end of period"
# ---- investments
V_EQ, V_OTH, V_TOT, V_LOSS, V_BASIS = "Equity method investments", "Other investments", "Total investments (in other noncurrent assets)", "Net losses from investments (in other expenses, net)", "Unamortized basis difference on equity method investments"
V_EIPC, V_EIPNC, V_CONTR, V_PREPAY = "EIP receivables, net — current (in accounts receivable)", "EIP receivables, net — noncurrent (in other noncurrent assets)", "Contract acquisition and fulfillment costs (in other noncurrent assets)", "Customer prepayments and upfront deferred installation fees (deferred revenue)"
# ---- M&A
MA_ROWS = ["Cash and cash equivalents", "Current assets", "Property, plant and equipment", "Customer relationships", "Franchises", "Goodwill", "Other noncurrent assets",
           "Accounts payable and accrued liabilities", "Debt", "Deferred income taxes", "Other long-term liabilities", "Noncontrolling interests", "Total purchase price"]
