# Renta 2025 — filing summary (TEMPLATE)

> **This file is generated, not hand-written.** It has no real figures in the template.
> When the user's documents and `calc/inputs/` are in place, Claude (using the
> `declaracion-renta-espana` skill) regenerates this file from:
> 1. the **decisions** made with the skill (what is income, which expenses are
>    deductible/capped, which reductions and deductions apply — and which do **not**), and
> 2. the **numbers** printed by `calc/renta_2025.py`.
>
> Replace every `` `<placeholder>` `` below with the real value, delete any row that does
> not apply, and remove these instruction blocks from the generated copy.

**Final result: `<RESULT>` €** (`<joint | individual>` filing). Validated: the same engine
reproduces the filed prior-year return to the cent (see `calc/inputs/selftest_prior.json`).
Figures provisional until Renta WEB applies the official scales.

> ⚠️ If the AEAT *borrador* shows a refund that looks too good, check **why** before
> trusting it — a common cause is that it contains your Modelo 130 payments but **none**
> of your activity income. Describe that situation here if it applies, then list what must
> be added below.

## What's already correct in the borrador (leave as-is)

> List the items AEAT pre-filled correctly, with their boxes. Examples of the shape:
- `<Filing unit / community / family facts and any joint reduction>`.
- `<Bank interest, gross and withholding>` [box `<00xx>`].
- `<Pagos fraccionados>` [box 0604].

## What you must ADD in Renta WEB

**1. Activity block — Rendimientos de actividades económicas (`<regime>`, IAE `<code>`):**

| Box | Concept | Amount |
|---|---|---|
| 0171 / 0180 | Ingresos de explotación | **`<income>`** |
| 0186 | Seguridad Social (RETA) | `<reta>` |
| (gastos) | Seguro de salud (capped €500 × insured) | `<health_capped>` |
| (gastos) | Servicios profesionales (gestoría, ex-VAT) | `<fees>` |
| (gastos) | Desplazamientos (business travel) | `<travel>` |
| (gastos) | Amortización (e.g. laptop, annual %) | `<amortization>` |
| 0218 | **Suma gastos deducibles** | **`<expenses_total>`** |
| 0222 | Gastos difícil justificación (7%, capped €2,000) | `<dificil>` |
| 0224/0226 | **Rendimiento neto reducido** | **`<net_income>`** |

> Note any reduction you deliberately did **not** apply and why (e.g. the 20% start-up
> reduction can be blocked by the anti-abuse rule of art. 32.3 LIRPF when >50% of income
> comes from a former employer). State the reason here.

**2. Savings — capital mobiliario:**

| Box | Concept | Amount |
|---|---|---|
| 0027 | `<interest source(s)>` | `<savings>` |
| → savings base | | `<savings_base>` |

## Expected outcome after entry
- Base liquidable general ≈ `<blg>` · Base liquidable ahorro `<bla>`
- Cuota líquida total ≈ `<cuota>` − pagos a cuenta `<pagos>` = **`<result>` a `<ingresar | devolver>`**
- If to pay, it can usually be split 60% (June) / 40% (November).

## Pre-submission checklist
- [ ] Activity income `<income>` entered (`<N>` invoices).
- [ ] All expense lines entered; net = `<net_income>`.
- [ ] Savings interest `<savings>` added.
- [ ] Result shows ≈ `<result>` (sanity-check against the borrador).
- [ ] Keep retained: all invoices, RETA/health/gestoría receipts, asset invoices,
      and the FX conversion basis (this folder).

## Optional / not done (your call)
- `<Regional deduction you could claim with proper documentation, e.g. gym in CV>`.
- `<Rectificación of a prior year to recover missed deductions>`.

---
REMINDER: guidance is based on the user's documents and IRPF 2025 rules. Given any amount
to pay, a quick cross-check with a tax advisor before filing is sensible. Deductions
require the supporting documents above to be retained.
