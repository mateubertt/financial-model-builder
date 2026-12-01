# Financial Model Builder

Turns a company's annual reports (Forms 10-K) into a **10-year, as-reported historical financial model in Excel**, with every subtotal checked against the filing and an audit trail inside the workbook.

| Example | Years | Reports read | Audit checks | Differences | Restatements found |
|---|---|---|---|---|---|
| [Charter Communications (CHTR)](output/Charter/Charter%20Model.xlsx) | FY2016–FY2025 | 10 Forms 10-K | 4,821 | 0 | 144 |
| [PayPal Holdings (PYPL)](output/Paypal/PayPal%20Model.xlsx) | FY2016–FY2025 | 8 annual reports | 2,188 | 0 | 91 |

![Charter cockpit](docs/img/charter-cockpit.png)

**Browse the models without Excel:** GitHub does not preview `.xlsx` files, so each model is also exported to PDF. You can open [Charter](docs/pdf/Charter%20Model.pdf), [PayPal](docs/pdf/PayPal%20Model.pdf) or my [Uber valuation model](docs/pdf/Uber%20Tech%20Model%20VF.pdf) in the browser. The Audit sheet is shortened to its first rows in the PDFs; the full audit is in the Excel files.

## Why

Building historicals by hand is slow and error-prone. Companies rename lines, reclassify items and restate prior years, so copying numbers from the latest report is not enough. This project:

- **Captures everything as reported.** It takes the three statements, comprehensive income, equity movements and every note the company reports systematically. That covers KPIs, revenue by product, cost breakdown, capex, debt by instrument, taxes, leases, PP&E, intangibles and share buybacks.
- **Uses the latest figure.** For each year it uses the most recent report that presents that year, and keeps the original figure when it was restated.
- **Proves every number.** Each subtotal is a live `SUM` formula with a red "check vs reported" row underneath. An `Audit` sheet lists every check with its source page.

## How it works

```
SEC EDGAR ──► 10-K PDFs ──► text per page ──► transcription per report ──► validation ──► Excel model + audit
edgar_10k.py   (Edge)      extract_pdfs.py   work/<Co>/statements.py      validate_      build_model.py
                                             work/<Co>/notes.py           statements.py  render_sheets.py
                                                                                         recalc_check.py
```

1. **Download.** `scripts/edgar_10k.py` fetches every 10-K of a company from SEC EDGAR and prints it to PDF.
2. **Read.** `extract_pdfs.py`, `pg.py`, `stmt.py` and `tbl.py` extract the text and locate statement and note tables by page.
3. **Transcribe.** Each report is transcribed separately into Python data files (`work/<Company>/`), with canonical labels for lines the company renamed.
4. **Validate.** `validate_statements.py` re-adds every subtotal of every report. Transcription must give 0 failures before moving on.
5. **Build.** `build_model.py` writes the workbook. Company-specific choices (line names, analysis rows, KPIs) live in `work/<Company>/spec.py`, so the builder itself is generic.
6. **Audit.** The workbook runs cross-statement checks, note-vs-statement checks, roll-forwards and cross-report consistency. Each check is tagged OK, DIFF, RESTATED (changed in a later report) or INFO (expected difference, explained).
7. **Review.** `render_sheets.py` exports every sheet to PNG for a visual check. `recalc_check.py` recalculates in Excel and confirms 0 formula errors. `export_pdf.py` exports the whole workbook to PDF.

## What the workbook contains

| Sheet | Content |
|---|---|
| Cockpit | Cap table, EV, multiples, key financials of the last five years |
| Assumptions | Base, Bull and Bear skeleton with scenario selector, last actual linked |
| Model | KPIs and segments, then full P&L, balance sheet, cash flow and equity movements, with analysis rows such as margins, EBITDA, net debt, FCF and returns |
| Notes detail | Every other note, as reported |
| Highlights | Per-year summary of results and events from the MD&A (in Spanish) |
| Valuation | DCF with exit multiple and a WACC × multiple sensitivity table |
| Notes | Sources, methodology and every presentation change explained |
| Audit | Every check, its status and its source page |

Formatting convention: blue figures are typed from the report, black cells are formulas, and yellow cells are analyst inputs.

| KPIs and revenue by product | Balance sheet with checks |
|---|---|
| ![KPIs](docs/img/charter-kpis.png) | ![Balance sheet](docs/img/charter-balance-sheet.png) |

![Audit](docs/img/charter-audit.png)

## Examples of what the audit catches (Charter)

- **2016 pension restatement.** The FY2017 report moved the 2016 pension benefit of USD 899m out of operating expenses (ASU 2017-07). Operating income went from 3,355 to 2,456.
- **2016 restricted cash restatement.** The FY2018 report moved USD 22.3bn of acquisition escrow into the cash balance (ASU 2016-18). The 2016 investing cash flow changes accordingly.
- **Customer redefinition.** In FY2025 Charter redefined customer relationships to include mobile-only customers. The 2024 figure moves from 31.5m to 32.2m, and the model keeps both.
- **Three presentations of revenue and operating costs.** They are kept on separately labelled rows, so series are never mixed.

## Repository structure

```
scripts/                     pipeline (download, read, build, render, recalc)
work/Charter, work/Paypal    transcribed data and company spec (one block per annual report)
output/                      finished models (Excel)
reference/                   my own Uber valuation model, whose Valuation layout the builder follows
.claude/skills/              the Claude Code skill that runs the workflow (in Spanish)
docs/img, docs/pdf             screenshots and PDF versions of the models
```

## Run it

Requirements: Windows with Excel and Microsoft Edge (for rendering, recalculation and PDF printing), and Python 3.11+.

```bash
pip install -r requirements.txt
python scripts/edgar_10k.py 1091667 Input/Charter 2016 2025 --prefix Charter   # download the 10-Ks (not stored in the repo)
python work/Charter/validate_statements.py                                     # TOTAL FAILS: 0
python scripts/build_model.py work/Charter                                     # writes output/Charter/Charter Model.xlsx
python scripts/recalc_check.py "output/Charter/Charter Model.xlsx"             # Formula errors: 0
```

## How it was built

I developed this with **Claude Code** (Anthropic) as an AI pair programmer and transcription assistant. I defined the methodology, the audit rules, the model format and the conventions, and I reviewed the output. The workflow is packaged as a Claude Code skill in `.claude/skills/modelo-historico/`.

## Related

This is the first step of a larger set of AI agents for equity research: see [investment-research-agents](https://github.com/mateubertt/investment-research-agents).

## Resumen en español

Herramienta que convierte los informes anuales (10-K) de una compañía en un modelo histórico de 10 años en Excel. El modelo es as-reported y cada subtotal se verifica contra el informe. Incluye una hoja de auditoría con miles de checks y la explicación de cada reexpresión. Ejemplos completos: Charter Communications y PayPal.

## License

MIT. Financial data comes from public SEC filings.
