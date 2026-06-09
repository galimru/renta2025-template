# `calc/inputs/` — input data for the calculator

`renta_2025.py` reads **all personal data** from this folder (the script itself only
holds the tax law: scales and method). Four files are expected (three for the current
year plus one prior-year self-test fixture). **None of the data files are committed** —
they are gitignored because they contain personal/financial data. Only this README is
tracked.

Recreate these three files each year from your raw documents
(`activity-records/`, `bank-statements/`, `declarations/`). Amounts are in **EUR**;
foreign-currency income is converted with the per-invoice `fx_to_eur` rate.

---

## `income_<year>.csv` — issued invoices (accrual basis, by invoice date)

One row per issued invoice. The script sums `eur` into *ingresos computables* [0171/0180]
and warns if `subtotal × fx_to_eur` disagrees with `eur` by more than €0.50.

| Column      | Type   | Meaning |
|-------------|--------|---------|
| `invoice`   | text   | Invoice number (e.g. `FACT-2025-00001`). |
| `date`      | date   | Invoice/accrual date `YYYY-MM-DD`. |
| `client`    | text   | Client name. |
| `currency`  | text   | Invoice currency (`EUR`, `GBP`, …). |
| `subtotal`  | number | Net amount in `currency` (ex-VAT). |
| `fx_to_eur` | number | FX rate to EUR (`1.0` if already EUR). |
| `eur`       | number | Amount in EUR (= `subtotal × fx_to_eur`). |
| `source`    | text   | Where the figure came from (audit trail). |

## `expenses_<year>.csv` — deductible business expenses

One row per expense. The script groups by `category`, sums `deductible_base_eur`, and
applies caps (see `personal_<year>.json`) into *gastos deducibles* [0218].

| Column                | Type   | Meaning |
|-----------------------|--------|---------|
| `date`                | date   | Expense date `YYYY-MM-DD`. |
| `payee`               | text   | Who was paid (e.g. `TGSS`, a health insurer, a gestoría). |
| `category`            | text   | Grouping key (see below). |
| `currency`            | text   | Original currency. |
| `amount_orig`         | number | Amount in `currency`. |
| `fx_to_eur`           | number | FX rate to EUR. |
| `gross_eur`           | number | Gross amount in EUR. |
| `deductible_base_eur` | number | Deductible base in EUR (e.g. ex-VAT, or the recoverable-VAT-removed figure). |
| `note`                | text   | Free-text note / justification. |

**`category` values** drive the logic — keep these stable:
- `social_security` — RETA / TGSS contributions.
- `health_insurance` — private health premium (capped, see JSON `health_insurance_cap_eur`).
- `professional_fees` — manager/accountant fees (e.g. Xolo), ex-VAT base.
- `travel` — business travel (*desplazamientos*).
- `amortization` — depreciation of investment goods (e.g. laptop at its annual %).

Any other category is summed and deducted at full `deductible_base_eur` with no cap.
Only `health_insurance` is capped automatically by the script.

## `personal_<year>.json` — taxpayer, family, minimums, deductions, payments

Keys read by the script (the `_comment_*` keys are human notes, ignored by code):

| Key | Meaning |
|-----|---------|
| `reduccion_tributacion_conjunta` | Joint-filing reduction (€3,400) [0491]. |
| `startup_reduction_eligible` | `true`/`false` — apply the 20% new-activity reduction? |
| `minimo_personal_familiar_estatal` | State personal+family minimum (from borrador box 0519). |
| `minimo_personal_familiar_autonomico` | Autonomic minimum (box 0520). |
| `health_insurance_cap_eur` | Cap for `health_insurance` (€500 × insured persons). |
| `dificil_justificacion_rate` / `_cap` | Hard-to-justify expenses: 7% of net, capped €2,000 (EDS only). |
| `savings_income[]` | List of `{source, gross_eur, withholding_eur}` (bank/fund interest). |
| `pagos_fraccionados_eur` | Sum of Modelo 130 quarterly payments [0604]. |
| `state_deductions_eur` / `autonomic_deductions_eur` | Tax-credit deductions (usually 0). |

## `selftest_prior.json` — prior-year figures for the engine self-check

The figures of your **already-filed** previous return, used to prove the engine
reproduces an official AEAT result to the cent before it computes the current year.
Read by `selftest_prior()`. If this file is absent, the self-test is skipped (with a
notice) and the script still runs.

| Key | Meaning |
|-----|---------|
| `year` | Label for the prior year (e.g. `2024`). |
| `blg` | Base liquidable general [0505]. |
| `bla` | Base liquidable del ahorro [0510]. |
| `min_state` / `min_auto` | Personal+family minimum, state and autonomic halves. |
| `retenciones` | All withholdings (trabajo [0596] + capital [0597] + …). |
| `fraccionados` | Pagos fraccionados (Modelo 130) [0604]. |
| `expected` | Object of `{"<box>": value}` the engine must reproduce (e.g. `0528`, `0532`, `0529`, `0533`, `0545`, `0546`, `0587`). |
| `expected_result` | Cuota diferencial [0610] the engine must reproduce. |

Example shape (replace with your filed figures):

```json
{
  "year": 2024,
  "blg": 0.00, "bla": 0.00,
  "min_state": 0.00, "min_auto": 0.00,
  "retenciones": 0.00, "fraccionados": 0.00,
  "expected": {"0528": 0.00, "0532": 0.00, "0529": 0.00, "0533": 0.00,
               "0545": 0.00, "0546": 0.00, "0587": 0.00},
  "expected_result": 0.00
}
```

---

## How the numbers are validated

`renta_2025.py` first runs `selftest_prior()` — it feeds the **already-filed** prior-year
figures (from `selftest_prior.json`) through the same engine and asserts it reproduces the
official AEAT boxes to the cent. If the engine is wrong, the script aborts. When reusing for
a new year, repoint this fixture at the most recent *filed* return so you keep that guarantee.
