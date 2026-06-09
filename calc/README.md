# Renta 2025 calculator

A reproducible, self-checking IRPF 2025 calculation. **Not** a general tax engine —
it models a specific shape of case: autónomo (Estimación Directa Simplificada),
business activity as the only general income, bank/fund interest as savings income,
joint or individual filing. It ships as a **template** with no personal figures: the
data lives in the gitignored `inputs/` files, which you (or Claude) recreate from your
documents.

## Run

```bash
cd calc
python3 renta_2025.py
```

No dependencies beyond the Python standard library.

## How correctness is proven

Before printing the 2025 figures, the script runs `selftest_prior()`: it feeds the
**known figures of your already-filed prior-year return** (from the gitignored
`inputs/selftest_prior.json`) through the *same* tax engine and asserts it reproduces
the official AEAT boxes — including the final cuota diferencial — to the cent. If anything
is off, the script raises `AssertionError` and refuses to trust the current-year numbers.
If the fixture is absent (fresh template), the self-test is skipped with a notice.

This works when the prior-year and current-year state + autonomic scales are identical
(verify against the official AEAT manual; if a rate changed, update the scales in the script).

## Files

| File | What it is | Edit it to… |
|---|---|---|
| `inputs/income_2025.csv` | One row per invoice; foreign currency converted via `fx_to_eur` | change FX method, fix an amount |
| `inputs/expenses_2025.csv` | One row per deductible expense, with `deductible_base_eur` | add/remove an expense |
| `inputs/personal_2025.json` | Minimums, reductions, caps, savings, payments, deductions | toggle a regional deduction, etc. |
| `inputs/selftest_prior.json` | Prior-year filed figures for the engine self-check | repoint at the latest filed return |
| `renta_2025.py` | The law: scales (with source URLs), method, printout, self-test | (only if a rate/rule changes) |

**Separation of concerns:** your *data* is in `inputs/`; the *law* is in the script.
None of the `inputs/` files are committed (see the repo `.gitignore`).

## Common what-ifs

- **Claim a regional deduction** (e.g. a Comunitat Valenciana credit): set
  `autonomic_deductions_eur` in `personal_2025.json` → result drops by that amount.
  (Only with the required supporting documentation and payment method.)
- **Change the FX basis** (e.g. ECB accrual-date rate vs the bank's rate): edit the
  `fx_to_eur` (and `eur`) of the foreign-currency rows in `income_2025.csv`.
- **Drop a savings entry** (if AEAT's pre-filled interest already includes it):
  remove that entry from `savings_income` in the JSON.
- **Treat a fee at gross instead of ex-VAT:** change its `deductible_base_eur` in
  `expenses_2025.csv`.

## Output

Running the script prints the prior-year self-test result, then the full current-year
breakdown grouped by Renta WEB section — income, expenses, net income, bases, cuotas, and
the final result to pay/refund — each line tagged with its Modelo 100 box.

Figures are provisional — Renta WEB applies the official scales when you file. Whether the
20% start-up reduction applies (and the art. 32.3 LIRPF anti-abuse exclusion when >50% of
income comes from a former employer) is decided per your situation, not hard-coded.
