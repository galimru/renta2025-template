# Preparation Mode - IRPF 2025 Return from scratch

Workflow for calculating the IRPF return when the taxpayer has no prior draft or wants to reconstruct their return from raw documentation.

---

## 1. Principles of preparation mode

- **When to use this mode vs. review mode**: Preparation mode is used when we start from scratch: unprocessed tax documents (payslips, bank certificates, self-employed invoices, etc.). Review mode analyzes a pre-existing AEAT draft.

- **Critical distinction**: The skill CALCULATES amounts from documents and IRPF rules. It does NOT complete or file the return in Renta WEB. The taxpayer or their advisor is responsible for entering the data into the AEAT platform.

- **Prudence rule**: In case of any interpretive doubt, exclude the amount and warn. It is better to request additional documentation than to include an incorrect amount.

- **Traceability**: Each calculated amount must be traceable to a specific source document. A record is kept of which certificate, payslip or invoice generates each line of calculation.

- **Incomplete information**: When documentation is missing, the skill requests it explicitly. It never assumes values (average salaries, yield rates, etc.).

- **Final responsibility**: The taxpayer or their advisor must review all calculated amounts and verify them against their tax data at the AEAT before filing.

---

## 2. Data blocks to collect

Preparation mode structures the collection of information into thematic blocks. They are processed in order. Not all taxpayers have all blocks: first ask which ones apply.

### 2.1 Identity and family unit

- NIF/NIE of the taxpayer
- Marital status as of 31 December 2025 (single, married, separated, divorced, widowed)
- Marital property regime (if applicable): community property (sociedad de gananciales), separation of property
- Children: total number, exact dates of birth, custody (shared or exclusive), whether they are of legal age
- Cohabiting ascendants: age, whether they have income, degree of disability
- Disabilities in the family unit: degree of disability of each member
- Autonomous community of residence as of 31/12/2025 (important for deductions)
- Exact municipality of residence (some municipalities have depopulation deductions)
- Large family: general category (3+ children) or special (4+ children). Current certificate.
- Single-parent family: if applicable (exclusive custody or compensatory pension)
- Individual vs. joint taxation: if there is a spouse, assess both options

**Documents**: DNI/NIF, family book, disability certificate, judicial resolution of separation/divorce, large-family certificate

---

### 2.2 Employment income

**Typical documents**: monthly payslips, withholding certificate (payer's modelo 10T), INSS pension certificate, SEPE benefits, service certificates

**Data to extract**:

- Gross remuneration: base salary, extra payments, bonus, gratuities, per diems (indicate which are exempt), supplements, benefits
- Seguridad Social contributions borne by the worker (deducted from the payslip)
- IRPF withholdings applied by each payer ("withholding" or "IRPF withheld" line)
- Number of different payers during 2025
- Income in kind: valuation of company canteen, health insurance, company vehicles (use cadastral value if applicable)
- Severance pay for dismissal: total amount, exempt portion (up to 180 000 EUR with additional limits) vs. non-exempt portion
- Arrears from previous years (irregular income qualified as such)
- Potentially exempt income: art. 7.p (work abroad) or other causes

**Calculation**:

1. Gross income = sum of all gross remuneration from all payers + income in kind
2. Deductible expenses art. 19 LIRPF: SS contributions, professional associations, unions, legal defense expenses
3. Prior net income (net yield) = gross income - deductible expenses
4. Reduction for employment income (bracket and formula systems according to the prior net amount)
5. Reduced net income (net yield) from employment

See complete references in `nacional.md` section 5.

---

### 2.3 Income from movable capital

**Documents**: bank interest certificates, dividend certificates, investment fund settlements, broker statements, savings insurance certificates, Treasury bills

**Data to extract**:

- Interest on current accounts and term deposits
- Dividends on shares of public limited companies
- Income from Treasury bills, State bonds, debentures
- Income from investment funds: difference between final redemption value and initial subscription value
- Income from life/savings insurance policies
- Withholdings applied (normally 19% on income)
- Acquisition date (relevant for calculating gains/losses if liquidated)

**Classification**:

- Income to be integrated into the savings base: most (interest, dividends from unrelated companies, funds, etc.)
- Income to be integrated into the general base: intellectual property of the author themselves, income from assets that cease or are transferred

See references in `nacional.md` section 7.

---

### 2.4 Income from real estate capital

**Documents**: lease contracts, receipts of rents collected, IBI receipts, insurance policies, mortgage statements (interest), community fee receipts, repair invoices, cadastral certificate

**For each leased property**:

- Gross income: monthly rents collected + amounts pending collection (debtors)
- Deductible expenses:
  * Interest on a mortgage loan or credit line for acquisition or improvement
  * Taxes: IBI, municipal fees (waste, etc.)
  * Owners' community fee
  * Home insurance premium
  * Conservation and repair expenses (NOT capital improvement)
  * Personal services: concierge, security, gardening
  * Depreciation: 3% per year on the greater of (acquisition cost less land value) or (cadastral value of the construction)
  * Utilities borne by the owner: water, electricity, gas, internet
  * Doubtful debt balances: unpaid rents of sufficient age

- Reduction for residential leasing: 50% on dwellings leased under a new contract (since 26/05/2023) with the requirements of the Housing Law; 60% or 90% in stressed areas according to conditions

- Reduced net income (net yield) = (income - expenses - reduction %)

**NON-leased properties** (second homes, empty premises): imputation of real estate income = 1,1% or 2% of the cadastral value according to a recent cadastral revision

See references in `nacional.md` section 6.

---

### 2.5 Business/professional (economic) activities (self-employed)

If the taxpayer declares a business/professional (economic) activity, load `references/autonomos.md` for the complete workflow.

**Minimum data to decide the regime**:

- Business owner or professional: main IAE heading(s)
- Date of registration in the census of business/professional (economic) activities
- Turnover (invoicing) for the 2025 tax year
- Chosen regime: Estimación Directa (Simplificada or Normal) or Estimación Objetiva (Módulos)
- Main activity category (trade, services, profession, etc.)
- Number of employees
- Investment/capital assets acquired during 2025 (value, depreciation)
- Advance (installment) payments made (Modelo 130/131, amounts for each quarter)
- Multi-activity: whether it is combined with employed work and self-employment

**Tax documentation**: payers' modelo 10T, Modelo 130/131 from previous quarters, balance sheets, income statements, invoice record ledger

All the detail in `references/autonomos.md`.

---

### 2.6 Capital gains and losses

**Documents**: real estate purchase-sale deeds, broker settlements (shares sold), cryptocurrency exchange statements, prize certificates, documentation of transfers by inheritance

**Categories**:

a) **Onerous transfers**: sale of assets (real estate, shares, funds, cryptocurrencies)
   - Acquisition value: purchase price + notarial expenses + improvements - prior depreciation
   - Transfer value: sale price - disposal expenses
   - FIFO method for shares and crypto instruments
   - Tapering coefficients: assets acquired before 31/12/1994, limit 400 000 EUR accumulated

b) **Gains not derived from transfer**: prizes, grants/subsidies, compensation (if applicable)

c) **Losses**: offsettable against gains of the same type in 2025 and the following 4 years

See references in `nacional.md` section 9 and `referencias/casos-especiales.md` for cryptocurrencies and exit tax.

---

### 2.7 Withholdings and payments on account (consolidation)

Aggregate ALL withholdings from all the previous blocks:

- Withholdings on payslips (modelo 10T certificate)
- Withholdings on movable capital (bank certificates, dividends)
- Withholdings on real estate capital (if any)
- Withholdings on business/professional (economic) activities (if the client has an activity)
- Advance (installment) payments (Modelo 130/131, quarters 1-4)
- Withholdings on capital gains
- Payments on account for income in kind

**Consolidated total** = sum of all withholdings and payments. It is subtracted from the total net tax due to obtain the final tax result (to be paid or refunded).

---

### 2.8 Deductible contributions and donations

- **Pension plans**: limit 1 500 EUR per year (or 4 250 EUR if self-employed with a special reduction, or 8 500 EUR if there is a complementary employer contribution). *Temporal requirement: the contribution must be paid in before 31/12 of the declared tax year; the filing deadline for the return does NOT extend the contribution deadline.*
- **Compensatory pensions**: to the ex-spouse by judicial resolution
- **Donations**: to entities covered by the Patronage Law: 80% of the first 250 EUR, 40% of the rest (45% if recurring)
- **Union fees**: deductible as an employment expense (already included in 2.2) or as a deduction from the base
- **Contributions to political parties**: 20% of the contribution, maximum 600 EUR of taxable base

---

### 2.9 State and regional deductions

Ask specifically about:

- **Habitual residence**: mortgage formalized before 01/01/2013 (15% deduction up to 9 040 EUR per year if requirements are met)
- **Energy efficiency**: works with a prior and subsequent energy certificate
- **Electric vehicle**: acquisition of vehicles with a CERO or ECO label (up to 2 500 EUR in certain circumstances)
- **Investment in new companies (EECC)**: contribution to newly created companies
- **Maternity**: working mother with children under 3 years of age (up to 1 200 EUR if they are under 1 year old)
- **Large family or persons with disabilities as dependents**
- **Regional deductions**: vary by autonomous community. Load the regional file and follow the key questions

---

## 3. Normalization of heterogeneous inputs

### 3.1 Accepted formats

The skill accepts any source document format:

- Scanned PDF (payslip, bank certificate, contract)
- Photographic image or screenshot (broker statement, receipt)
- Excel or CSV file (list of income, expenses)
- Pasted plain text (verbal description of data)
- Word document or similar

The format does not matter: it is normalized to structured data.

### 3.2 Normalization procedure

1. Identify the type of document: payslip, withholding certificate, lease contract, bank statement, Modelo 130, invoice, etc.
2. Extract relevant fields according to the thematic block (section 2 above)
3. Show the user a summary table with interpreted amounts
4. Request explicit confirmation before using the amounts
5. If a value is illegible or ambiguous: request manual transcription from the user

### 3.3 Safety rules

- **NEVER guess an illegible or doubtful amount**
- Mark with `[ESTIMATED]` any value that cannot be verified with certainty
- If a document appears incomplete (an 11-month payslip instead of 12): warn and ask whether there are more pages
- Always distinguish between gross and net amounts: work with gross + withholding separately
- Detect inconsistencies: if a bank certificate shows a 25% withholding but the rule says 19%, flag the discrepancy

---

## 4. Consolidation and calculation

Once all relevant blocks are complete, the IRPF calculation follows the flow of `nacional.md` section 13:

1. **General taxable base** = employment income + real estate capital + business/professional (economic) activities + gains not derived from transfer + income imputations
2. **Savings taxable base** = movable capital (savings) + gains derived from transfer
3. Apply base reductions (pension plans, compensatory pensions, etc.)
4. **General and savings net taxable base**
5. Apply scales: state + regional (or foral if applicable)
6. **Full tax due**
7. Subtract deductions: state + regional
8. **Total net tax due**
9. Subtract withholdings + payments on account + advance (installment) payments
10. **Final tax result** (positive = pay, negative = refund)

This flow is complete in `nacional.md`. It is not duplicated here.

---

## 5. Final deliverable: Renta WEB package

### 5.1 Table of main boxes

Present a table with the most relevant IRPF boxes:

| Box | Concept | Calculated amount | Supporting document |
|---------|----------|-------------------|-----------------------|
| 0001 | Gross employment income | XXX EUR | Payer certificate, payslips |
| 0012 | Employment withholdings | XXX EUR | Modelo 10T |
| 0100 | Net income from movable capital | XXX EUR | Bank certificates, broker |
| 0200 | Net income from real estate capital | XXX EUR | Rent receipts, IBI |
| 0500 | Net income from business/professional (economic) activities | XXX EUR | Modelo 130/131, balance sheet |
| 0700 | Capital gain/loss | XXX EUR | Broker settlements, deeds |
| 1000 | General taxable base | XXX EUR | Consolidation 4.1 to 4.3 |
| 1100 | Savings taxable base | XXX EUR | Consolidation 4.2 |
| 2000 | Full tax due | XXX EUR | Apply tax scale |
| 3000 | Net tax due | XXX EUR | Subtract deductions |
| 3200 | Withholdings and payments on account | XXX EUR | Consolidation 2.7 |
| 3300 | Final tax result | XXX EUR | (2000 or 3000) - 3200 |

### 5.2 Comparison with AEAT tax data

If the taxpayer has access to "Mis datos" in Renta WEB or the tax portal, compare:

- Declared income vs. income recorded by the Tax Authority (cross-check of payer data)
- Calculated withholdings vs. withholding certificates held by the AEAT
- Discrepancies: warn and request clarification from the taxpayer

---

### 5.3 Professional verification checklist

Before transferring amounts to Renta WEB, review:

- [ ] All declared income matches official certificates (10T, 10A, bank certificates)
- [ ] Withholdings match exactly with payer certificates
- [ ] Deductible expenses of business/professional (economic) activities are correctly classified (current expense vs. investment)
- [ ] Regional deductions meet ALL access requirements (documentation, limits, periods)
- [ ] Individual vs. joint taxation option is the most favorable (if applicable)
- [ ] Advance (installment) payments (130/131) are correctly reconciled
- [ ] There is no omitted income that the Tax Authority could detect through cross-checking third-party data
- [ ] Imputation of real estate income (empty dwellings) correctly calculated
- [ ] Capital gains: acquisition value calculation method verified against documents
- [ ] Holding period (pre-1995 assets with tapering) evidenced with documentation

---

## OFFICIAL SOURCES

- Practical Income Tax Manual 2025 (AEAT): https://sede.agenciatributaria.gob.es/Sede/Ayuda/25Manual/100.html
- Renta WEB program: https://sede.agenciatributaria.gob.es/Sede/Renta.html
- Personal Income Tax Law (LIRPF): https://www.boe.es/
- Royal Decree 439/1997 (IRPF Regulation): https://www.boe.es/
