# Renta 2025 — Spanish income tax return (IRPF) for an autónomo

A **template** to help **calculate and submit the Spanish personal income tax return
(Renta / IRPF)** for a self-employed person (*autónomo*) — tax year **2025**. It ships
with **no personal data**: you describe your situation, drop in your documents, and let
Claude (with the skill) generate the figures, summary and guide.

The case shape this template models:
- Autónomo under **Estimación Directa Simplificada**, professional activity (set your IAE/CNAE).
- Joint or individual filing; configurable autonomous community (drives regional deductions).
- Income possibly invoiced abroad (any currency), expenses in EUR; bank/fund interest as savings income.

> ⚠️ **Private data stays local.** Most inputs are **gitignored** (bank statements,
> activity records, AEAT PDFs, and the filled `calc/inputs/` data). Only the
> code, guides and schema/template docs are committed — and those carry no real figures.
> See `.gitignore`. Keep this repo private even so.

## How it works — two halves

1. **LLM for the decisions (judgement).** The repo carries the Claude Code skill
   [`declaracion-renta-espana`](.claude/skills/declaracion-renta-espana/) with the
   official 2025 IRPF rules (state + your autonomous community). Claude reads the raw
   documents, decides what is income, which expenses are deductible and capped, which
   deductions/reductions apply (and which **don't** — e.g. whether the 20% start-up
   reduction is blocked by the anti-abuse rule), and how to enter everything in Renta WEB.
2. **Python for the arithmetic (determinism).** [`calc/renta_2025.py`](calc/renta_2025.py)
   applies the tax scales to the decided figures and produces the Modelo 100 boxes. It
   is **self-validating**: before computing the current year it reproduces the
   *already-filed* prior-year return to the cent, and aborts if it can't.

The split is deliberate: the law/judgement is reviewable by an LLM and a human; the
maths is exact and reproducible.

## What's in here

| Path | What it is | Committed? |
|------|------------|:---------:|
| `README.md` | This file. | ✅ |
| `CLAUDE.md` | Project context for Claude Code (situation template + source-data map). | ✅ |
| `SUMMARY_RENTA_2025.md` | Filing-summary **template** — instructions + placeholders Claude fills in. | ✅ |
| `RENTA_WEB_GUIDE.md` | Step-by-step guide for entering the return in AEAT Renta WEB (placeholder figures). | ✅ |
| `calc/renta_2025.py` | The calculator + prior-year self-test (law only, no figures). | ✅ |
| `calc/README.md` | How the calculator works and how to tweak assumptions. | ✅ |
| `calc/inputs/README.md` | **Schema** of the input files the script expects. | ✅ |
| `calc/inputs/*.csv`, `*.json` | The actual personal figures fed to the script. | ❌ ignored |
| `.claude/skills/declaracion-renta-espana/` | The IRPF rules/skill. | ✅ |
| `activity-records/` | Economic-activity data (income/expense exports, invoices — e.g. from Xolo). | ❌ ignored |
| `bank-statements/` | Bank & savings statements (any bank). | ❌ ignored |
| `declarations/` | AEAT PDFs: filed returns, the draft (*borrador*), data-incorporated report. | ❌ ignored |

## Running the calculator

```bash
python3 calc/renta_2025.py
```

Once `calc/inputs/` are filled, it prints the prior-year self-test result, then the full
2025 breakdown (income, expenses, net income, bases, cuotas, and the final result to
pay/refund). On a fresh template (no inputs yet) the self-test is skipped with a notice.
See `calc/inputs/README.md` for the input file format and `calc/README.md` for assumptions
you can change.

## Workflow (start here)

1. **Describe your situation** to Claude. It updates the "Your situation" section of
   `CLAUDE.md` with your facts (status, activity, family, community, etc.).
2. **Add your documents** to `activity-records/`, `bank-statements/`, `declarations/`
   (all gitignored).
3. **Ask Claude (with the `declaracion-renta-espana` skill)** to review them and the AEAT
   *borrador*, and decide income, deductible expenses, reductions and deductions.
4. **Claude fills `calc/inputs/`** (see its README for the schema), including
   `selftest_prior.json` from your last filed return.
5. **Run `calc/renta_2025.py`**; confirm the prior-year self-test passes.
6. **Claude regenerates** `SUMMARY_RENTA_2025.md` and substitutes the real figures into
   `RENTA_WEB_GUIDE.md`, then you follow the guide to enter the return in Renta WEB.
7. Consider a quick sanity check with a tax advisor before submitting.

## Reusing this next year (Renta 2026)

The project is structured to be cloned forward:

1. **Clone & rename** — `git clone … renta2026` (or copy the folder), then update names
   (`SUMMARY_RENTA_2026.md`, `calc/renta_2026.py`, etc.).
2. **Clean up** — empty the ignored data folders (`activity-records/`, `bank-statements/`,
   `declarations/`) and `calc/inputs/` of the old year's files.
3. **Drop in the new year's files** — new exports, statements, and the new AEAT draft.
4. **Ask Claude to adapt the project:**
   - Update the `declaracion-renta-espana` skill / figures to the new tax year's rules
     (scales, minimums, regional deductions) — let Claude verify against official AEAT sources.
   - Point the calculator's **self-test (`inputs/selftest_prior.json`) at the now-filed
     previous return** (this year's), so the "reproduce a filed return to the cent" guarantee carries over.
   - Re-derive `calc/inputs/` from the new documents (per `calc/inputs/README.md`).
   - Regenerate `SUMMARY_*` and refresh the figures in `RENTA_WEB_GUIDE.md`.
5. **Run, review, file.**

Treat every figure as provisional until Renta WEB applies the official scales, and keep
all supporting documents retained.
