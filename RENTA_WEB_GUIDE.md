# Renta WEB — filing guide (autónomo, Estimación Directa Simplificada)

A step-by-step guide for entering an autónomo IRPF return in AEAT Renta WEB (Modelo 100).
Written for tax year 2025 and structured to be reused: the **box numbers, navigation and
rules are general**, only the amounts change. Replace every `` `<placeholder>` `` with that
year's output from `calc/renta_2025.py`.

> **This is a template.** It ships with no personal figures. When the user's `calc/inputs/`
> are filled and `renta_2025.py` runs clean (its prior-year self-test passing), Claude
> substitutes the placeholders below with the real figures and the user's actual
> providers, then removes these instruction blocks.

The calculated figures come from `renta_2025.py`, which is self-validated (the same engine
reproduces an already-filed prior-year return to the cent before it computes the current
year).

General notes before you start:
- Renta WEB uses a **comma** as the decimal separator: enter `12345,67`, not `12345.67`.
- Box numbers (e.g. `[0171]`) are stable year to year; the figures are not.
- This profile: autónomo, professional activity, Estimación Directa Simplificada, joint or
  individual filing per your situation in `CLAUDE.md`.

Headings below mirror the section titles shown inside the Renta WEB form, so you can match
each table to what is on screen. The first column of every table tells you what to do with each box:
- **✏️** — you enter or select this value yourself.
- **👁** — don't type: just check the value matches (whether pre-filled or auto-calculated).
- **🚫** — must stay blank (shown only so you know it is intentionally left empty).

---

## 1. D1. Rendimientos de actividades económicas en estimación directa

### Navigate to the form

1. Click **Apartados declaración** at the top of Renta WEB.
2. In the left-hand tree, open **Datos Económicos**.
3. Expand **Rendimientos de actividades económicas**.
4. Click **Actividades económicas en estimación directa**.

This page has two sections — "Actividades económicas realizadas y rendimientos obtenidos"
(boxes 0165–0226) and "Rendimiento neto reducido total de las actividades económicas en
estimación directa" (boxes 0231–0235) — covered in 1.1 and 1.2.

### Unlock the form

A default (empty) activity is normally already created, so you usually do not need **Alta de
actividad**. The catch: the rest of the form stays **locked** until you first set box **0168**
(modalidad: `S` for simplificada). Select 0168 and the identification, income and expense fields
become editable.

### 1.1 Actividades económicas realizadas y rendimientos obtenidos (0165–0226)

This section identifies the activity and works income minus expenses down to the rendimiento
neto reducido of this single activity.

#### Actividades realizadas — identification (0165–0170)

| Do | Box | Field | Value | Notes |
|---|---|---|---|---|
| 👁 | 0165 | Contribuyente que realiza la actividad | DECLARANTE | Confirm it is the filer, not the spouse. |
| 👁 | 0166 | Código y tipo de actividad | `<e.g. A05>` | e.g. "Resto de actividades profesionales" for a professional (not business/empresarial) activity. |
| ✏️ | 0168 | Modalidad del método de estimación directa (N: normal / S: simplificada) | `<S>` | Set this first — it unlocks the rest of the form. Simplificada applies when net income is below the €600,000 threshold and the regime has not been waived. Choosing S is what enables the 7% gastos de difícil justificación in box 0222. |
| ✏️ | 0167 | Grupo o epígrafe I.A.E. | `<IAE code>` | Don't type it directly. After setting 0168, click the **Buscador Actividades** button, find and select your epígrafe; 0167 is then filled automatically. |
| 👁 | — | Descripción | `<activity description>` | Fills when you pick the epígrafe in the Buscador. |
| 🚫 | 0169 | Criterio de cobros y pagos (cash basis) | unchecked | Leave unchecked = accrual basis (devengo): income is recognised by invoice date, which is how the calculation was done. |
| 🚫 | 0170 | Anticipo de derechos de autor a medida que se devengan | unchecked | Not applicable. |

#### Ingresos íntegros (0171–0180)

Opening box 0171 shows a detail popup ("Ingresos íntegros"). Only one line is used.

| Do | Box | Field | Value | Notes |
|---|---|---|---|---|
| ✏️ | 0171 | Ingresos de explotación | `<income>` | Sum of the year's invoices; foreign-currency invoices converted to EUR (see `inputs/income_2025.csv`). |
| 🚫 | 0172 | Ingresos financieros por aplazamiento de operaciones | — | |
| 🚫 | 0173 | Ingresos por subvenciones corrientes | — | |
| 🚫 | 0174 | Imputación de subvenciones de capital | — | |
| 🚫 | 0175 | Autoconsumo de bienes y servicios | — | |
| 🚫 | — | IVA devengado (recargo equivalencia / agricultura) | — | Not under those special regimes. |
| 🚫 | — | Variación de existencias / otros ingresos | — | |
| 🚫 | — | Retenciones a cuenta relativas a la actividad | — | If your client does not apply Spanish withholding (e.g. a foreign client), this is zero. |
| 👁 | 0180 | Total ingresos computables | `<income>` | Auto-sum of [0171] to [0179]. |

The popup notes that pagos fraccionados (Modelo 130) go on Página 22, not here — see section 3.

#### Gastos fiscalmente deducibles (0181–0220)

Each expense category has its own box. Enter only the lines that apply.

| Do | Box | Field | Value | What it is |
|---|---|---|---|---|
| ✏️ | 0186 | Seguridad Social del titular de la actividad | `<reta>` | RETA — monthly TGSS contributions. |
| ✏️ | 0199 | Servicios de profesionales independientes | `<fees>` | Gestoría / accounting service fees (ex-VAT base; the VAT is recovered via Modelo 303). |
| ✏️ | 0200 | Primas de seguros | `<health_capped>` | Private health policy. The titular's health-insurance deduction is **capped at €500 per insured person** (titular + spouse + children), even if more was actually paid. |
| ✏️ | 0202 | Otros servicios exteriores | `<travel>` | Business travel: flights, hotels, local transport. Travel/lodging/transport go here — **not** in box 0191, which is only for the self-employed person's meal per-diems with daily caps. |
| ✏️ | 0208 | Dotaciones para amortización de inmovilizado material | `<amortization>` | Depreciation of investment goods (e.g. a laptop at its annual %, ex-VAT base). The asset should be registered in the libro de bienes de inversión. |
| 🚫 | — | All other gasto boxes | — | Leave blank. |
| 👁 | 0218 | Suma gastos deducibles | `<expenses_total>` | Auto-sum of the lines above. |

Reminder for future years: VAT that is recovered through Modelo 303 is never an IRPF expense —
always deduct the ex-VAT base. Health insurance is capped at €500 per family member.

#### Rendimiento neto y rendimiento neto reducido (0219–0226)

After the expense list, Renta WEB splits the page by regime. Use the **modalidad simplificada** rows.

| Do | Box | Field | Value | Notes |
|---|---|---|---|---|
| 🚫 | 0219 / 0220 | (modalidad normal — provisiones / total) | — | Not applicable under simplificada. |
| 👁 | 0221 | Diferencia ([0180] − [0218]) | `<net_previo>` | Rendimiento neto previo. |
| ✏️ | 0222 | Conjunto de provisiones deducibles y gastos de difícil justificación | `<dificil>` | The simplificada-only flat deduction: 7% of box 0221, capped at €2,000. |
| 👁 | 0223 | Total gastos deducibles ([0218] + [0222]) | `<gastos_total>` | |
| 👁 | 0224 | Rendimiento neto ([0180] − [0223]) | `<net_income>` | |
| 🚫 | 0225 | Reducción rendimientos irregulares (>2 años) | — | No irregular income. |
| 🚫 | 0236 | Reducción régimen "XXXVII Copa América Barcelona" | — | Not applicable. |
| 👁 | 0226 | Rendimiento neto reducido ([0224] − [0225] − [0236]) | `<net_income>` | Carried into the total in 1.2. |
| 🚫 | — | Casilla "reducción por inicio de actividad" (20%) | unchecked | Check only if you qualify. The 20% start-up reduction is **excluded** under the anti-abuse rule of art. 32.3 LIRPF when more than 50% of the income comes from a former employer — state in `SUMMARY` whether this applies to you. |

### 1.2 Rendimiento neto reducido total de las actividades económicas en estimación directa (0231–0235)

This second section sums the rendimiento neto reducido of all estimación-directa activities
and lets you apply optional reductions. **You usually enter nothing here — it is all
auto-calculated; just confirm the total.** Leave the "clave de reducción" dropdown unselected
unless a reduction applies to you.

| Do | Box | Field | Value | Notes |
|---|---|---|---|---|
| 👁 | 0231 | Suma de rendimientos netos reducidos (suma de las casillas [0226]) | `<net_income>` | |
| 🚫 | — | Clave de reducción (dropdown) | — | Leave unselected unless you meet the requirements for one of the reductions below. |
| 🚫 | 0232 | Reducción por el ejercicio de determinadas actividades económicas (art. 32.2.1º) | — | Phases out at higher income levels. |
| 🚫 | 0233 | Reducción por el ejercicio de determinadas actividades económicas (art. 32.2.3º) | — | Apply only if applicable. |
| 🚫 | 0234 | Reducción por inicio de una actividad económica (art. 32.3) | — | The 20% start-up reduction — claim only if eligible (blocked by the anti-abuse rule if >50% income from a former employer). This is the box the start-up checkbox in 1.1 would fill. |
| 🚫 | 0237 | Reducción por rendimientos de actividades artísticas excepcionales (DA 60ª) | — | Apply only if applicable. |
| 👁 | 0235 | Rendimiento neto reducido total ([0231] − [0232] − [0233] − [0234] − [0237]) | `<net_income>` | Flows to the general taxable base (box 0435). |

---

## 2. B. Rendimientos del capital mobiliario

### Navigate to the form

Click **Apartados declaración → Datos Económicos → Rendimientos del capital mobiliario
(intereses, dividendos, seguros de vida, etc.)**. This page has two sections; typically only
the savings one is used.

### 2.1 Rendimientos del capital mobiliario a integrar en la base imponible del ahorro (0026–0041)

| Do | Box | Field | Value | Notes |
|---|---|---|---|---|
| 👁 | 0026 | Contribuyente que obtiene los rendimientos | DECLARANTE | This is the taxpayer, not an amount. |
| ✏️ | 0027 | Intereses de cuentas, depósitos y de activos financieros en general | `<savings_base>` | May be pre-filled with domestic-bank interest. Click the box to open the detail popup and add any record AEAT does not already have (e.g. foreign interest); the box total then reads the sum. |
| 🚫 | 0028–0041 | Other savings capital-income boxes | — | Add only what applies. |

#### Detail popup — Intereses de cuentas, depósitos y activos financieros (box 0027)

Clicking box 0027 opens a popup listing one record per payer.

If a domestic bank's interest is pre-filled (with its withholding), **do not edit it**. To add
another payer that AEAT does not have (e.g. foreign interest with no Spanish withholding), click
**Alta Capital mobiliario**, fill the record, then **Aceptar**:

| Do | Field | Value | Notes |
|---|---|---|---|
| ✏️ | Ingresos íntegros | `<interest>` | Gross interest from this payer. |
| 🚫 | Retenciones | `<withholding or —>` | Foreign source typically has no Spanish withholding. |
| 🚫 | Gastos (*) | — | Administration/deposit fees, if any. |

After Aceptar, box 0027 totals the sum of all records. Keeping each payer as its own record
leaves each one's withholding correctly tied to it.

### 2.2 Rendimientos del capital mobiliario a integrar en la base imponible general (0045–0060)

| Do | Box | Field | Value | Notes |
|---|---|---|---|---|
| 🚫 | 0045–0060 | (general-base capital income) | — | Leave blank unless applicable. |

---

## 3. Items already in the borrador — leave unchanged

These are pre-filled by AEAT and must not be re-entered:

| Do | Box | Field | Value |
|---|---|---|---|
| 👁 | 0027 | Bank interest (pre-filled) | `<interest>` |
| 👁 | 0597 | Retenciones de capital mobiliario | `<withholding>` |
| 👁 | 0604 | Pagos fraccionados (Modelo 130) | `<pagos_fraccionados>` |

The Modelo 130 quarterly payments are reflected on Página 22; do not duplicate them inside the
activity form.

---

## 4. Expected result — validate and choose filing mode

Open **Resumen de declaraciones**. This is the review screen: it lists the whole return and,
crucially, compares **CONJUNTA** (joint) against **INDIVIDUALES** (declarante + cónyuge), so you
can pick the cheaper option before filing. All values are calculated by Renta WEB — just confirm
they match.

### Joint vs individual

| Option | Resultado | |
|---|---|---|
| **CONJUNTA (joint)** | `<result_joint>` | `<← file this if cheaper>` |
| Individual (declarante `<result_declarante>` + cónyuge `<result_spouse>`) | `<result_individual>` | |

If the spouse has little or no income, joint filing is usually cheaper (you keep the spouse's
personal minimum and the €3,400 joint reduction). Click **Presentar declaración** under the
cheaper column.

### Key figures to confirm

| Do | Box | Concept | Amount |
|---|---|---|---|
| 👁 | 0435 | Base imponible general | `<net_income>` |
| 👁 | 0491 | Reducción por tributación conjunta | `<−3.400,00 if joint>` |
| 👁 | 0505 | Base liquidable general | `<blg>` |
| 👁 | 0460 / 0510 | Base liquidable del ahorro | `<bla>` |
| 👁 | 0587 | Cuota líquida incrementada total | `<cuota>` |
| 👁 | 0609 | Retenciones y demás pagos a cuenta | `<pagos>` |
| 👁 | 0610 | Cuota diferencial — RESULTADO | `<result>` |

(Expect a possible 1-cent difference between the calculator and Renta WEB from rounding in the
official scales. That is normal.)

If the summary shows an unexpectedly large refund, the activity block may not have saved —
re-open D1 and check that box 0171 and the gastos were stored.

### Before pressing Presentar

- **Vista previa** — open the PDF draft and skim the full return.
- **Ver datos fiscales** — cross-check that withholdings/income match AEAT's records.
- After filing, an amount to pay can usually be split 60% in June and 40% in November.

---

## 5. Records to retain (4 years minimum)

- All issued invoices and the FX conversion basis (this `calc/` folder).
- RETA receipts (TGSS), health-insurance premium receipts, gestoría invoices.
- Any asset purchase invoice; register depreciable assets in the libro de bienes de inversión.
- Travel documentation (flights, hotels, transport) linking each trip to the activity.

---

This guide is based on the documents provided and IRPF 2025 rules; figures are provisional until
Renta WEB applies the official scales. If the return results in tax to pay, a cross-check with a
tax advisor before filing is sensible.
