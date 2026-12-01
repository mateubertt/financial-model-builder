# -*- coding: utf-8 -*-
"""PayPal — notes from the older reports (FY2018-FY2024), transcribed AS REPORTED.
Key metrics and revenue disaggregation were read in EVERY report, so the most-recent-report rule
and the cross-report checks apply to them. The remaining notes were read on a 3-year-window basis:
FY2022 (2020-2022), FY2019 (2017-2019), FY2018 (2016) for income-statement type notes, and
FY2023 / FY2021 / FY2019 / FY2018 for the debt table (balance-sheet type).
"""
NOTES_OLDER = {}

NOTES_OLDER["FY2024"] = {
    "Key metrics (MD&A)": dict(page=172, years=[2024, 2023, 2022], rows={
        "Active accounts at period end (millions)": [434, 426, 435],
        "Number of payment transactions (millions)": [26334, 24981, 22349],
        "Total payment volume - TPV (USD millions)": [1681150, 1528579, 1357122],
        "Number of payment transactions per active account": [60.6, 58.7, 51.4],
        "Percent of cross-border TPV": [0.12, 0.12, 0.13],
    }),
    "Revenue by category and geography (Note 2)": dict(page=212, years=[2024, 2023, 2022], rows={
        "Transaction revenues": [28842, 26857, 25206],
        "Revenues from other value added services": [2955, 2914, 2312],
        "Total net revenues": [31797, 29771, 27518],
        "Net revenues - U.S.": [18267, 17253, 15807],
        "Net revenues - Other countries": [13530, 12518, 11711],
    }),
    "Transaction and credit losses split (MD&A)": dict(page=175, years=[2024, 2023, 2022], rows={
        "Transaction losses": [1114, 1192, 1170],
        "Credit losses": [328, 490, 402],
        "Transaction expense rate (reported)": [0.0093, 0.0094, 0.0090],
    }),
    "Employees": dict(page="Item 1 - Human Capital", years=[2024], rows={"Employees at year end (approx.)": [24400]}),
}

NOTES_OLDER["FY2023"] = {
    "Key metrics (MD&A)": dict(page=188, years=[2023, 2022, 2021], rows={
        "Active accounts at period end (millions)": [426, 435, 426],
        "Number of payment transactions (millions)": [24981, 22349, 19348],
        "Total payment volume - TPV (USD millions)": [1528579, 1357122, 1245879],
        "Number of payment transactions per active account": [58.7, 51.4, 45.4],
        "Percent of cross-border TPV": [0.12, 0.13, 0.16],
    }),
    "Revenue by category and geography (Note 2)": dict(page=228, years=[2023, 2022, 2021], rows={
        "Transaction revenues": [26857, 25206, 23402],
        "Revenues from other value added services": [2914, 2312, 1969],
        "Total net revenues": [29771, 27518, 25371],
        "Net revenues - U.S.": [17253, 15807, 13712],
        "Net revenues - Other countries": [12518, 11711, 11659],
    }),
    "Transaction and credit losses split (MD&A)": dict(page=191, years=[2023, 2022, 2021], rows={
        "Transaction losses": [1192, 1170, 1153],
        "Credit losses": [490, 402, -93],
        "Transaction expense rate (reported)": [0.0094, 0.0090, 0.0083],
    }),
    "Debt (Note 12)": dict(page="257, 259", years=[2023, 2022], rows={
        "2.400% notes due 10/1/2024": [1250, 1250],
        "2.650% notes due 10/1/2026": [1250, 1250],
        "2.850% notes due 10/1/2029": [1500, 1500],
        "1.350% notes due 6/1/2023": [0, 418],
        "1.650% notes due 6/1/2025": [1000, 1000],
        "2.300% notes due 6/1/2030": [1000, 1000],
        "3.250% notes due 6/1/2050": [1000, 1000],
        "3.900% notes due 6/1/2027": [500, 500],
        "4.400% notes due 6/1/2032": [1000, 1000],
        "5.050% notes due 6/1/2052": [1000, 1000],
        "5.250% notes due 6/1/2062": [500, 500],
        "JPY 0.813% notes due 6/9/2025 (USD equiv.)": [213, 0],
        "JPY 0.972% notes due 6/9/2026 (USD equiv.)": [163, 0],
        "JPY 1.240% notes due 6/9/2028 (USD equiv.)": [262, 0],
        "Total term debt (principal)": [10638, 10418],
        "Unamortized premium (discount) and issuance costs, net": [-68, -74],
        "Less: current portion of term debt (in accrued expenses)": [-1249, -418],
        "Total carrying amount of term debt (in long-term debt)": [9321, 9926],
        "Future principal payments: year +1": [1250, None],
        "Future principal payments: year +2": [1213, None],
        "Future principal payments: year +3": [1413, None],
        "Future principal payments: year +4": [500, None],
        "Future principal payments: year +5": [262, None],
        "Future principal payments: thereafter": [6000, None],
        "Future principal payments: total": [10638, None],
    }),
    "Employees": dict(page="Item 1 - Human Capital", years=[2023], rows={"Employees at year end (approx.)": [27200]}),
}

NOTES_OLDER["FY2022"] = {
    "Key metrics (MD&A)": dict(page=183, years=[2022, 2021, 2020], rows={
        "Active accounts at period end (millions)": [435, 426, 377],
        "Number of payment transactions (millions)": [22349, 19348, 15423],
        "Total payment volume - TPV (USD millions)": [1357122, 1245879, 936062],
        "Number of payment transactions per active account": [51.4, 45.4, 40.9],
        "Percent of cross-border TPV": [0.13, 0.16, 0.17],
    }),
    "Revenue by category and geography (Note 2)": dict(page=222, years=[2022, 2021, 2020], rows={
        "Transaction revenues": [25206, 23402, 19918],
        "Revenues from other value added services": [2312, 1969, 1536],
        "Total net revenues": [27518, 25371, 21454],
        "Net revenues - U.S.": [15807, 13712, 11013],
        "Net revenues - United Kingdom": [2071, 2340, 2340],
        "Net revenues - Other countries (excl. U.K.)": [9640, 9319, 8101],
        "Memo: revenues outside ASC 606 scope (interest, fees, hedging) (USD billions, approx.)": [1.3, 0.425, 0.597],
    }),
    "FX impact (MD&A)": dict(page=181, years=[2022, 2021], rows={
        "FX impact on net revenues, exclusive of hedging": [-949, 440],
        "Hedging impact on net revenues": [462, -190],
        "Total FX impact on net revenues": [-487, 250],
        "Total FX impact on operating expense": [492, -181],
        "Net FX impact on operating income": [5, 69],
    }),
    "Transaction and credit losses split (MD&A)": dict(page="184-185", years=[2022, 2021, 2020], rows={
        "Transaction losses": [1170, 1153, 1135],
        "Credit losses": [402, -93, 606],
        "Transaction expense rate (reported)": [0.0090, 0.0083, 0.0085],
    }),
    "Other income (expense), net (Note 7)": dict(page=231, years=[2022, 2021, 2020], rows={
        "Interest income": [174, 57, 88],
        "Interest expense": [-304, -232, -209],
        "Net gains (losses) on strategic investments": [-304, 46, 1914],
        "Other": [-37, -34, -17],
        "Other income (expense), net": [-471, -163, 1776],
    }),
    "Depreciation and amortization split": dict(page="229, 226", years=[2022, 2021, 2020], rows={
        "Depreciation and amortization of property and equipment": [846, 822, 738],
        "Amortization of intangible assets": [471, 443, 451],
        "Total depreciation and amortization (cash flow statement)": [1317, 1265, 1189],
    }),
    "Stock-based compensation (Note 15)": dict(page=259, years=[2022, 2021, 2020], rows={
        "SBC - Customer support and operations": [269, 263, 250],
        "SBC - Sales and marketing": [151, 175, 172],
        "SBC - Technology and development": [512, 515, 529],
        "SBC - General and administrative": [383, 468, 460],
        "Total stock-based compensation expense": [1315, 1421, 1411],
        "SBC capitalized as internal use software": [52, 68, 48],
        "Income tax benefit on total SBC expense": [209, 221, 226],
        "Unearned SBC at year end (USD billions, approx.)": [1.4, None, None],
    }),
    "Share repurchases and dividends (Note 14)": dict(page=257, years=[2022, 2021, 2020], rows={
        "Shares repurchased (millions)": [41, 15, 12],
        "Repurchase amount (USD billions, approx.)": [4.2, 3.4, 1.6],
        "Average cost per share repurchased (USD)": [103.47, 219.75, 136.19],
        "Remaining authorization at year end (USD billions)": [15.861, 5.1, 8.4],  # 2022: 0.861 (Jul-2018 program) + 15.0 (Jun-2022 program)
    }),
    "Income taxes (Note 16)": dict(page="260, 180", years=[2022, 2021, 2020], rows={
        "Income before income taxes - United States": [-155, 290, 1504],
        "Income before income taxes - International": [3521, 3809, 3561],
        "Current tax - Federal": [688, 6, 310],
        "Current tax - State and local": [104, 80, 143],
        "Current tax - Foreign": [966, 326, 245],
        "Total current income tax expense": [1758, 412, 698],
        "Deferred tax - Federal": [-563, -401, 259],
        "Deferred tax - State and local": [-101, -45, -32],
        "Deferred tax - Foreign": [-147, -36, -62],
        "Total deferred income tax expense (benefit)": [-811, -482, 165],
        "Income tax expense": [947, -70, 863],
        "Effective income tax rate": [0.28, -0.02, 0.17],  # as rounded in the MD&A
    }),
    "Leases (Note 6)": dict(page=227, years=[2022, 2021, 2020], rows={
        "Operating lease expense": [171, 170, 166],
        "Sublease income": [-8, -8, -6],
        "Total lease expense, net": [163, 162, 160],
        "Operating lease ROU assets (year end)": [574, 659, None],
        "Operating lease liabilities - current": [151, 142, None],
        "Operating lease liabilities - long-term": [569, 620, None],
        "Total operating lease liabilities": [720, 762, None],
        "Weighted-average remaining lease term - operating (years)": [5.7, None, None],
    }),
    "Goodwill and intangibles (Note 5)": dict(page=226, years=[2022, 2021], rows={
        "Intangibles gross - Total": [3596, 3694],
        "Intangibles accumulated amortization - Total": [-2808, -2362],
        "Intangible assets, net": [788, 1332],
    }),
    "Allowances - Schedule II": dict(page=265, years=[2022, 2021, 2020], rows={
        "Allowance for transaction losses and negative customer balances - beginning": [355, 414, 399],
        "Allowance for transaction losses - charged to net income": [1170, 1153, 1135],
        "Allowance for transaction losses - charges utilized / write-offs": [-1247, -1212, -1120],
        "Allowance for transaction losses and negative customer balances - ending": [278, 355, 414],
        "Allowance for loans and interest receivable - beginning": [491, 838, 258],
        "Allowance for loans and interest receivable - charged to net income": [437, -104, 689],
        "Allowance for loans and interest receivable - CECL adoption adjustment": [0, 0, 210],
        "Allowance for loans and interest receivable - charges utilized / write-offs": [-330, -243, -319],
        "Allowance for loans and interest receivable - ending": [598, 491, 838],
    }),
    "Employees": dict(page="Item 1 - Human Capital", years=[2022], rows={"Employees at year end (approx.)": [29900]}),
}

NOTES_OLDER["FY2021"] = {
    "Key metrics (MD&A)": dict(page=137, years=[2021, 2020, 2019], rows={
        "Active accounts at period end (millions)": [426, 377, 305],
        "Number of payment transactions (millions)": [19348, 15423, 12361],
        "Total payment volume - TPV (USD millions)": [1245879, 936062, 711925],
        "Number of payment transactions per active account": [45.4, 40.9, 40.6],
        "Percent of cross-border TPV": [0.16, 0.17, 0.18],
    }),
    "Revenue by category and geography (Note 2)": dict(page=175, years=[2021, 2020, 2019], rows={
        "Transaction revenues": [23402, 19918, 16099],
        "Revenues from other value added services": [1969, 1536, 1673],
        "Total net revenues": [25371, 21454, 17772],
        "Net revenues - U.S.": [13712, 11013, 9417],
        "Net revenues - United Kingdom": [2340, 2340, 1872],
        "Net revenues - Other countries (excl. U.K.)": [9319, 8101, 6483],
    }),
    "Transaction and credit losses split (MD&A)": dict(page="138-139", years=[2021, 2020, 2019], rows={
        "Transaction losses": [1153, 1135, 1092],
        "Credit losses": [-93, 606, 288],
        "Transaction expense rate (reported)": [0.0083, 0.0085, 0.0095],
    }),
    "Debt (Note 12)": dict(page="197, 199", years=[2021, 2020], rows={
        "2.200% notes due 9/26/2022": [1000, 1000],
        "2.400% notes due 10/1/2024": [1250, 1250],
        "2.650% notes due 10/1/2026": [1250, 1250],
        "2.850% notes due 10/1/2029": [1500, 1500],
        "1.350% notes due 6/1/2023": [1000, 1000],
        "1.650% notes due 6/1/2025": [1000, 1000],
        "2.300% notes due 6/1/2030": [1000, 1000],
        "3.250% notes due 6/1/2050": [1000, 1000],
        "Total term debt (principal)": [9000, 9000],
        "Unamortized premium (discount) and issuance costs, net": [-50, -61],
        "Less: current portion of term debt (in accrued expenses)": [-999, 0],
        "Total carrying amount of term debt (in long-term debt)": [7951, 8939],
        "Future principal payments: year +1": [1000, None],
        "Future principal payments: year +2": [1000, None],
        "Future principal payments: year +3": [1250, None],
        "Future principal payments: year +4": [1000, None],
        "Future principal payments: year +5": [1250, None],
        "Future principal payments: thereafter": [3500, None],
        "Future principal payments: total": [9000, None],
    }),
    "Employees": dict(page="Item 1 - Human Capital", years=[2021], rows={"Employees at year end (approx.)": [30900]}),
}

NOTES_OLDER["FY2020"] = {
    "Key metrics (MD&A)": dict(page=124, years=[2020, 2019, 2018], rows={
        "Active accounts at period end (millions)": [377, 305, 267],
        "Number of payment transactions (millions)": [15423, 12361, 9871],
        "Total payment volume - TPV (USD millions)": [936062, 711925, 578419],
        "Number of payment transactions per active account": [40.9, 40.6, 36.9],
    }),
    "Revenue by category and geography (Note 2)": dict(page=161, years=[2020, 2019, 2018], rows={
        "Transaction revenues": [19918, 16099, 13709],
        "Revenues from other value added services": [1536, 1673, 1742],
        "Total net revenues": [21454, 17772, 15451],
        "Net revenues - U.S.": [11013, 9417, 8324],
        "Net revenues - United Kingdom": [2340, 1872, 1658],
        "Net revenues - Other countries (excl. U.K.)": [8101, 6483, 5469],
    }),
    "Transaction and credit losses split (MD&A)": dict(page="125-126", years=[2020, 2019, 2018], rows={
        "Transaction losses": [1135, 1092, 1059],
        "Credit losses": [606, 288, 215],
        "Transaction expense rate (reported)": [0.0085, 0.0095, 0.0096],
        "Transaction loss rate (reported)": [0.0012, 0.0015, 0.0018],
    }),
    "Employees": dict(page="Item 1 - Human Capital", years=[2020], rows={"Employees at year end (approx.)": [26500]}),
}

NOTES_OLDER["FY2019"] = {
    "Key metrics (MD&A)": dict(page=146, years=[2019, 2018, 2017], rows={
        "Active accounts at period end (millions)": [305, 267, 229],
        "Number of payment transactions (millions)": [12361, 9871, 7769],
        "Total payment volume - TPV (USD millions)": [711925, 578419, 456179],
        "Number of payment transactions per active account": [40.6, 36.9, 34.0],
        "Percent of cross-border TPV": [0.18, 0.19, 0.21],
    }),
    "Revenue by category and geography (Note 2)": dict(page=179, years=[2019, 2018, 2017], rows={
        "Transaction revenues": [16099, 13709, 11501],
        "Revenues from other value added services": [1673, 1742, 1593],
        "Total net revenues": [17772, 15451, 13094],
        "Net revenues - U.S.": [9417, 8324, 7084],
        "Net revenues - United Kingdom": [1872, 1658, 1402],
        "Net revenues - Other countries (excl. U.K.)": [6483, 5469, 4608],
        "Memo: revenues outside ASC 606 scope (interest, fees, hedging) (USD billions, approx.)": [1.1, 1.2, 1.3],
    }),
    "FX impact (MD&A)": dict(page=145, years=[2019, 2018], rows={
        "FX impact on net revenues, exclusive of hedging": [-316, 123],
        "Hedging impact on net revenues": [238, -23],
        "Total FX impact on net revenues": [-78, 100],
        "Total FX impact on operating expense": [158, -18],
        "Net FX impact on operating income": [80, 82],
    }),
    "Transaction and credit losses split (MD&A)": dict(page="147-148", years=[2019, 2018, 2017], rows={
        "Transaction losses": [1092, 1059, 823],
        "Credit losses": [288, 215, 188],  # reported as "Loan losses"
        "Transaction expense rate (reported)": [0.0095, 0.0096, 0.0097],
        "Transaction and credit loss rate (reported)": [0.0019, 0.0022, 0.0022],
    }),
    "Other income (expense), net (Note 7)": dict(page=187, years=[2019, 2018, 2017], rows={
        "Interest income": [197, 168, 85],
        "Interest expense": [-115, -77, -7],
        "Net gains (losses) on strategic investments": [208, 87, 0],
        "Other": [-11, 4, -5],
        "Other income (expense), net": [279, 182, 73],
    }),
    "Depreciation and amortization split": dict(page="185, 182", years=[2019, 2018, 2017], rows={
        "Depreciation and amortization of property and equipment": [701, 627, 649],
        "Amortization of intangible assets": [211, 149, 126],
        "Total depreciation and amortization (cash flow statement)": [912, 776, 805],
    }),
    "Stock-based compensation (Note 15)": dict(page=209, years=[2019, 2018, 2017], rows={
        "SBC - Customer support and operations": [198, 174, 142],
        "SBC - Sales and marketing": [127, 125, 107],
        "SBC - Technology and development": [420, 303, 277],
        "SBC - General and administrative": [305, 269, 218],
        "Total stock-based compensation expense": [1050, 871, 744],
        "SBC capitalized as internal use software": [38, 38, 24],
        "Income tax benefit on total SBC expense": [176, 154, 218],
        "Unearned SBC at year end (USD billions, approx.)": [1.0, None, None],
    }),
    "Share repurchases and dividends (Note 14)": dict(page=206, years=[2019], rows={
        "Shares repurchased (millions)": [14],
        "Repurchase amount (USD billions, approx.)": [1.4],  # 0.656 open market + 0.750 ASR (7.7m shares at $96.91)
        "Remaining authorization at year end (USD billions)": [10.068],
    }),
    "Income taxes (Note 16)": dict(page=210, years=[2019, 2018, 2017], rows={
        "Income before income taxes - United States": [8, -474, -593],
        "Income before income taxes - International": [2990, 2850, 2793],
        "Current tax - Federal": [132, 180, 1522],
        "Current tax - State and local": [47, 32, 36],
        "Current tax - Foreign": [629, 278, 146],
        "Total current income tax expense": [808, 490, 1704],
        "Deferred tax - Federal": [-107, -115, -1304],
        "Deferred tax - State and local": [-39, -35, -3],
        "Deferred tax - Foreign": [-123, -21, 8],
        "Total deferred income tax expense (benefit)": [-269, -171, -1299],
        "Income tax expense": [539, 319, 405],
        "Effective income tax rate": [0.180, 0.134, 0.184],
    }),
    "Leases (Note 6)": dict(page=184, years=[2019], rows={
        "Operating lease expense": [136],
        "Sublease income": [-6],
    }),
    "Debt (Note 12)": dict(page="200, 202", years=[2019, 2018], rows={
        "2.200% notes due 9/26/2022": [1000, None],
        "2.400% notes due 10/1/2024": [1250, None],
        "2.650% notes due 10/1/2026": [1250, None],
        "2.850% notes due 10/1/2029": [1500, None],
        "Total term debt (principal)": [5000, None],
        "Unamortized premium (discount) and issuance costs, net": [-35, None],
        "Total carrying amount of term debt (in long-term debt)": [4965, None],
        "Credit facility borrowings (notes payable / short-term debt)": [0, 1998],
        "Future principal payments: year +1": [0, None],
        "Future principal payments: year +2": [0, None],
        "Future principal payments: year +3": [1000, None],
        "Future principal payments: year +4": [0, None],
        "Future principal payments: year +5": [1250, None],
        "Future principal payments: thereafter": [2750, None],
        "Future principal payments: total": [5000, None],
    }),
    "Allowances - Schedule II": dict(page=215, years=[2019, 2018, 2017], rows={
        "Allowance for transaction losses and negative customer balances - beginning": [344, 266, 222],
        "Allowance for transaction losses - charged to net income": [1092, 1059, 823],
        "Allowance for transaction losses - charges utilized / write-offs": [-1037, -981, -779],
        "Allowance for transaction losses and negative customer balances - ending": [399, 344, 266],
        "Allowance for loans and interest receivable - beginning": [172, 129, 339],
        "Allowance for loans and interest receivable - charged to net income": [325, 243, 274],
        "Allowance for loans and interest receivable - charges utilized / write-offs": [-239, -200, -484],
        "Allowance for loans and interest receivable - ending": [258, 172, 129],
    }),
    "Employees": dict(page="Item 1 - Human Capital", years=[2019], rows={"Employees at year end (approx.)": [23200]}),
}

NOTES_OLDER["FY2018"] = {
    "Key metrics (MD&A)": dict(page=129, years=[2018, 2017, 2016], rows={
        "Active accounts at period end (millions)": [267, 229, 199],
        "Number of payment transactions (millions)": [9871, 7769, 6295],
        "Total payment volume - TPV (USD millions)": [578419, 456179, 359928],
        "Number of payment transactions per active account": [36.9, 34.0, 31.6],
        "Percent of cross-border TPV": [0.19, 0.21, 0.22],
    }),
    "Revenue by category and geography (Note 2)": dict(page=166, years=[2018, 2017, 2016], rows={
        "Transaction revenues": [13709, 11501, 9585],
        "Revenues from other value added services": [1742, 1593, 1257],
        "Total net revenues": [15451, 13094, 10842],
        "Net revenues - U.S.": [8324, 7084, 5760],
        "Net revenues - United Kingdom": [1658, 1402, 1257],
        "Net revenues - Other countries (excl. U.K.)": [5469, 4608, 3825],
        "Memo: revenues outside ASC 606 scope (interest, fees, hedging) (USD billions, approx.)": [1.2, 1.3, 1.0],
    }),
    "FX impact (MD&A)": dict(page=128, years=[2018, 2017], rows={
        "FX impact on net revenues, exclusive of hedging": [123, 10],
        "Hedging impact on net revenues": [-23, 17],
        "Total FX impact on net revenues": [100, 27],
        "Total FX impact on operating expense": [-18, -21],
        "Net FX impact on operating income": [82, 6],
    }),
    "Transaction and credit losses split (MD&A)": dict(page="130-131", years=[2018, 2017, 2016], rows={
        "Transaction losses": [1059, 823, 655],
        "Credit losses": [215, 188, 433],  # "Loan losses"; 2016 = 1,088 total - 655 transaction losses
        "Transaction expense rate (reported)": [0.0096, 0.0097, 0.0093],
        "Transaction and credit loss rate (reported)": [0.0022, 0.0022, 0.0030],
    }),
    "Other income (expense), net (Note 7)": dict(page=173, years=[2018, 2017, 2016], rows={
        "Interest income": [168, 85, 59],
        "Interest expense": [-77, -7, -3],
        "Other (2016-2018 presentation, includes gains on strategic investments)": [91, -5, -11],  # 2018 'Other' includes the 87 of gains on strategic investments shown separately from FY2019 onwards
        "Other income (expense), net": [182, 73, 45],
    }),
    "Depreciation and amortization split": dict(page="171, 170", years=[2018, 2017, 2016], rows={
        "Depreciation and amortization of property and equipment": [627, 649, 574],
        "Amortization of intangible assets": [149, 126, 150],
        "Total depreciation and amortization (cash flow statement)": [776, 805, 724],
    }),
    "Stock-based compensation (Note 15)": dict(page=192, years=[2018, 2017, 2016], rows={
        "SBC - Customer support and operations": [164, 142, 85],
        "SBC - Sales and marketing": [165, 140, 84],
        "SBC - Technology and development": [266, 240, 139],  # reported as "Product development"
        "SBC - General and administrative": [256, 210, 130],
        "SBC - Depreciation and amortization": [20, 12, 6],
        "Total stock-based compensation expense": [871, 744, 444],
        "SBC capitalized as internal use software": [38, 24, 13],
        "Income tax benefit on total SBC expense": [154, 218, 127],
    }),
    "Share repurchases and dividends (Note 14)": dict(page="MD&A 2018", years=[2018, 2017], rows={
        "Repurchase amount (USD billions, approx.)": [3.5, 1.0],  # 2018: 2.5 open market + 1.0 ASR
        "Remaining authorization at year end (USD billions)": [11.5, None],
    }),
    "Income taxes (Note 16)": dict(page=194, years=[2018, 2017, 2016], rows={
        "Income before income taxes - United States": [-474, -593, -342],
        "Income before income taxes - International": [2850, 2793, 1973],
        "Current tax - Federal": [180, 1522, 44],
        "Current tax - State and local": [32, 36, 19],
        "Current tax - Foreign": [278, 146, 115],
        "Total current income tax expense": [490, 1704, 178],
        "Deferred tax - Federal": [-115, -1304, 90],
        "Deferred tax - State and local": [-35, -3, -35],
        "Deferred tax - Foreign": [-21, 8, -3],
        "Total deferred income tax expense (benefit)": [-171, -1299, 52],
        "Income tax expense": [319, 405, 230],
        "Effective income tax rate": [0.134, 0.184, 0.141],
    }),
    "Debt (Note 12)": dict(page=184, years=[2018, 2017], rows={
        "Credit facility borrowings (notes payable / short-term debt)": [1998, 1000],
        "Weighted average interest rate on credit facility borrowings": [0.0334, 0.0278],
    }),
    "Allowances - Schedule II": dict(page=198, years=[2018, 2017, 2016], rows={
        "Allowance for transaction losses and negative customer balances - beginning": [266, 222, 185],
        "Allowance for transaction losses - charged to net income": [1059, 823, 655],
        "Allowance for transaction losses - charges utilized / write-offs": [-981, -779, -618],
        "Allowance for transaction losses and negative customer balances - ending": [344, 266, 222],
        "Allowance for loans and interest receivable - beginning": [129, 339, 233],
        "Allowance for loans and interest receivable - charged to net income": [243, 274, 555],
        "Allowance for loans and interest receivable - charges utilized / write-offs": [-200, -484, -449],
        "Allowance for loans and interest receivable - ending": [172, 129, 339],
    }),
    "Employees": dict(page="Item 1 - Human Capital", years=[2018], rows={"Employees at year end (approx.)": [21800]}),
}

# Additions to the FY2025 block (read after notes.py was first written)
NOTES_FY2025_EXTRA = {
    "Employees": dict(page="Item 1 - Human Capital", years=[2025], rows={"Employees at year end (approx.)": [23800]}),
    "Transaction and credit losses split (MD&A)": dict(page="192-193", years=[2025, 2024, 2023], rows={
        "Transaction losses": [1337, 1114, 1192],
        "Credit losses": [383, 328, 490],
        "Credit losses - net charge-offs": [328, 372, 549],
        "Credit losses - reserve build (release)": [55, -44, -59],
        "Transaction expense rate (reported)": [0.0089, 0.0093, 0.0094],
        "Transaction and credit loss rate (reported)": [0.0010, 0.0009, 0.0011],
        "Transaction loss rate (reported)": [0.0007, 0.0007, 0.0008],
    }),
}
