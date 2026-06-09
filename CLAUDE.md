# Renta 2025 — project context

This folder is a **template** for preparing a Spanish personal income tax return
(**Renta / IRPF**, tax year 2025). It ships with no personal data: fill in your own
situation below, drop your documents into the source-data folders, and let Claude (with
the skill) generate the calculator inputs, the filing summary and the Renta WEB guide.

## Use the skill

For any Renta/IRPF work, use the installed skill **`declaracion-renta-espana`**
(`.claude/skills/declaracion-renta-espana/`). It carries the official 2025 rules and
workflows. Defer to the skill's figures and flow; do not recompute rates or
deductions from memory.

## Your situation (fill this in)

> **To Claude:** when the user describes their situation, replace the bracketed
> placeholders below with their facts (and add/remove lines as needed). Keep this
> section accurate — every downstream document and calculation reads from it. Do not
> invent details; ask the user for anything missing that affects the return.

- Employment/activity status: `<e.g. self-employed (autónomo) / employee / mixed>`.
- If autónomo: registered since `<DD/MM/YYYY>`; regime `<e.g. Estimación Directa Simplificada>`; files `<e.g. Modelo 130 quarterly>`.
- Activity: `<description>` — CNAE `<code>` / IAE epígrafe `<code>`.
- Clients / income source: `<e.g. domestic / foreign (which country); invoiced in which currency>`.
- Nationality and residence status: `<nationality; residence permit since DD/MM/YYYY, if applicable>`.
- Tax residence: `<Spanish tax resident for 2025? yes/no>`.
- Civil status: `<single / married>`; spouse income: `<none / amount / N/A>`.
- Children / dependants: `<number and birth dates, or none>`.
- Autonomous community of residence: `<e.g. Comunidad Valenciana>` (drives regional deductions).
- Disabilities in the family unit: `<none / details>`.
- Pension plan / other relevant facts: `<none / details>`.
- Bookkeeping/manager: `<self / a gestoría or online service, e.g. Xolo>`.

## Source data

- `activity-records/` — economic-activity records (from Xolo or any other
  source/provider): income & expense CSVs and supporting documents.
  - `Income_*.csv` — income / issued invoices.
  - `Expenses_*.csv` — expenses.
  - `dataexport/` — PDF documents, organized in subfolders:
    - `INVOICE/` — issued invoices.
    - `EXPENSE/` — expense documents.
    - `TAX_REPORT/` — tax reports.
    - `COMPANY/` — company documents.
- `bank-statements/` — bank & savings account statements (any bank), full year:
  - `account-statement_*.csv` — business account statement.
  - `savings-statement_*.csv` — savings account statement (includes interest).
- `declarations/` — AEAT Renta PDFs (submitted returns and drafts):
  - `PDFDeclaracion_2024.pdf` — submitted Renta 2024 return.
  - `PDFborrador_2025.pdf` — AEAT draft (*borrador*) for 2025.
  - `Declarante-*-Datos incorporados-.pdf` — AEAT data-incorporated report.
