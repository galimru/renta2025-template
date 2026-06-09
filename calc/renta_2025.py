#!/usr/bin/env python3
"""
Renta 2025 (IRPF) calculator — for a single-autónomo case (template).

NOT a general-purpose tax engine. It models this shape of case:
  - Autonomo, Estimacion Directa Simplificada, professional activity.
  - Only general income = business activity (no employment income).
  - Savings income = bank/fund interest.
  - Joint or individual filing; autonomic scale configurable (template uses CV).

DESIGN: all PERSONAL DATA lives in inputs/ (income_2025.csv, expenses_2025.csv,
personal_2025.json, and the prior-year self-test fixture selftest_prior.json).
The LAW (scales, method) lives here, with source URLs. This file is a template and
ships with no personal figures.

OUTPUT: the breakdown is grouped under the same sections as the AEAT Renta WEB
form (see RENTA_WEB_GUIDE.md) and every line is printed as
    [box]  field name ......... value
so each figure can be matched to the box you type it into on screen.

PROOF OF CORRECTNESS: run() also executes selftest_prior(), which feeds the known
figures of an *already-filed* prior-year return (read from inputs/selftest_prior.json)
through the SAME tax engine and asserts it reproduces the official AEAT boxes to the
cent. If the engine is wrong, the script fails loudly. If the fixture is absent
(fresh template), the self-test is skipped with a notice.

Usage:
    python3 renta_2025.py

Sources (verified June 2026):
  - State general scale 2025: AEAT Manual IRPF 2025, cap.15 (and references/nacional.md).
  - CV autonomic general scale 2025:
    https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025/c15-calculo-impuesto-determinacion-cuotas-integras/gravamen-base-liquidable-general/gravamen-autonomico/comunitat-valenciana.html
  - Savings scale 2025 (state + regional halves): AEAT Manual IRPF 2025, cap.15.
"""

import csv, json, os
from collections import OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
INP = os.path.join(HERE, "inputs")


# --------------------------------------------------------------------------
# TAX SCALES (euros). Each scale is a list of (threshold, cumulative_quota, rate).
# quota(base) = cumulative_quota_of_bracket + (base - threshold) * rate
# --------------------------------------------------------------------------

# State general scale (escala general estatal) 2024 & 2025 — unchanged.
STATE_GENERAL = [
    (0.00,        0.00,    0.0950),
    (12450.00,    1182.75, 0.1200),
    (20200.00,    2112.75, 0.1500),
    (35200.00,    4362.75, 0.1850),
    (60000.00,    8950.75, 0.2250),
    (300000.00,  62950.75, 0.2450),
]

# Comunitat Valenciana autonomic general scale 2024 & 2025 — identical
# (verified against the official AEAT manual). Swap for your community's scale if different.
CV_GENERAL = [
    (0.00,        0.00,    0.0900),
    (12000.00,    1080.00, 0.1200),
    (22000.00,    2280.00, 0.1500),
    (32000.00,    3780.00, 0.1750),
    (42000.00,    5530.00, 0.2000),
    (52000.00,    7530.00, 0.2250),
    (62000.00,    9780.00, 0.2500),
    (72000.00,   12280.00, 0.2650),
    (100000.00,  19700.00, 0.2750),
    (150000.00,  33450.00, 0.2850),
    (200000.00,  47700.00, 0.2950),
]

# Savings scale — each half (state + regional) identical. (2025: top bracket 15%.)
SAVINGS_HALF = [
    (0.00,        0.00,    0.0950),
    (6000.00,     570.00,  0.1050),
    (50000.00,    5190.00, 0.1150),
    (200000.00,  22440.00, 0.1350),
    (300000.00,  35940.00, 0.1500),
]


def scale_quota(base, scale):
    """Gross quota for `base` under a bracket `scale`. Rounded to 2 decimals (AEAT)."""
    if base <= 0:
        return 0.00
    chosen = scale[0]
    for row in scale:
        if base >= row[0]:
            chosen = row
        else:
            break
    thr, cum, rate = chosen
    return round(cum + (base - thr) * rate, 2)


# --------------------------------------------------------------------------
# BOX METADATA — labels (and the expense category -> box map) as shown on the
# Renta WEB form. Keeps the printed output aligned with RENTA_WEB_GUIDE.md.
# --------------------------------------------------------------------------

# Modelo 100 box labels used in the cuota/result sections.
BOX_LABELS = {
    "0528": "Cuota estatal s/ base liquidable general",
    "0530": "Cuota estatal s/ minimo personal y familiar",
    "0532": "Cuota estatal general ([0528] - [0530])",
    "0529": "Cuota autonomica s/ base liquidable general",
    "0531": "Cuota autonomica s/ minimo personal y familiar",
    "0533": "Cuota autonomica general ([0529] - [0531])",
    "0540": "Cuota estatal del ahorro",
    "0541": "Cuota autonomica del ahorro",
    "0545": "Cuota integra estatal",
    "0546": "Cuota integra autonomica",
    "0570": "Cuota liquida estatal",
    "0571": "Cuota liquida autonomica",
    "0587": "Cuota liquida incrementada total",
}

# Each deductible-expense category -> (box, field name) in section 1.1 "Gastos
# fiscalmente deducibles". Unknown categories fall back to a generic line.
EXPENSE_BOX = OrderedDict([
    ("social_security",  ("0186", "Seguridad Social del titular de la actividad")),
    ("professional_fees",("0199", "Servicios de profesionales independientes")),
    ("health_insurance", ("0200", "Primas de seguros")),
    ("travel",           ("0202", "Otros servicios exteriores")),
    ("amortization",     ("0208", "Amortizacion de inmovilizado material")),
])


# --------------------------------------------------------------------------
# OUTPUT HELPERS — section headers and "[box]  field name ..... value" lines.
# --------------------------------------------------------------------------

WIDTH = 90

def head(title):
    print("\n" + "=" * WIDTH)
    print(title)
    print("=" * WIDTH)

def section(title):
    print("\n" + "-" * WIDTH)
    print("  " + title)
    print("-" * WIDTH)

def sub(title):
    print("\n  " + title)

def field(code, label, value):
    """Print one form line: box code first, then field name, then value."""
    tag = f"[{code}]" if code else ""
    left = f"    {tag:<10} {label} "
    print(f"{left:.<{WIDTH - 14}}{value:>14,.2f}")

def detail(text):
    print(f"        {text}")


# --------------------------------------------------------------------------
# CORE TAX ENGINE — shared by 2025 and the 2024 self-test.
# Mirrors Modelo 100 boxes. The personal/family minimum is taxed at the bottom
# brackets and SUBTRACTED (art. 63/74 LIRPF). It is applied first to the general
# base; any excess (min > general base) spills to the savings base.
# Returns an OrderedDict keyed by AEAT box code (string) -> value.
# --------------------------------------------------------------------------

def compute(blg, bla, min_state, min_auto, state_ded=0.0, auto_ded=0.0):
    # Split the minimum between general and savings bases.
    min_state_gen = min(min_state, blg); min_state_sav = round(min_state - min_state_gen, 2)
    min_auto_gen  = min(min_auto,  blg); min_auto_sav  = round(min_auto  - min_auto_gen, 2)

    # --- General base: state half ---
    est_g_base = scale_quota(blg, STATE_GENERAL)            # [0528]
    est_g_min  = scale_quota(min_state_gen, STATE_GENERAL)  # [0530]
    cuota_est_general = round(est_g_base - est_g_min, 2)    # [0532]

    # --- General base: autonomic half ---
    aut_g_base = scale_quota(blg, CV_GENERAL)               # [0529]
    aut_g_min  = scale_quota(min_auto_gen, CV_GENERAL)      # [0531]
    cuota_aut_general = round(aut_g_base - aut_g_min, 2)    # [0533]

    # --- Savings base: state + autonomic halves (minimum remainder, if any) ---
    est_s_base = scale_quota(bla, SAVINGS_HALF)
    est_s_min  = scale_quota(min_state_sav, SAVINGS_HALF)
    cuota_est_savings = round(est_s_base - est_s_min, 2)    # [0540]
    aut_s_base = scale_quota(bla, SAVINGS_HALF)
    aut_s_min  = scale_quota(min_auto_sav, SAVINGS_HALF)
    cuota_aut_savings = round(aut_s_base - aut_s_min, 2)    # [0541]

    cuota_integra_estatal    = round(cuota_est_general + cuota_est_savings, 2)  # [0545]
    cuota_integra_autonomica = round(cuota_aut_general + cuota_aut_savings, 2)  # [0546]

    cuota_liquida_estatal    = round(cuota_integra_estatal - state_ded, 2)      # [0570]
    cuota_liquida_autonomica = round(cuota_integra_autonomica - auto_ded, 2)    # [0571]
    cuota_liquida_total      = round(cuota_liquida_estatal + cuota_liquida_autonomica, 2)  # [0587]

    return OrderedDict([
        ("0505", round(blg, 2)),
        ("0510", round(bla, 2)),
        ("0528", est_g_base),
        ("0530", est_g_min),
        ("0532", cuota_est_general),
        ("0529", aut_g_base),
        ("0531", aut_g_min),
        ("0533", cuota_aut_general),
        ("0540", cuota_est_savings),
        ("0541", cuota_aut_savings),
        ("0545", cuota_integra_estatal),
        ("0546", cuota_integra_autonomica),
        ("0570", cuota_liquida_estatal),
        ("0571", cuota_liquida_autonomica),
        ("0587", cuota_liquida_total),
    ])


# --------------------------------------------------------------------------
# INPUT LOADERS
# --------------------------------------------------------------------------

def load_income():
    rows = []
    with open(os.path.join(INP, "income_2025.csv")) as f:
        for x in csv.DictReader(f):
            sub = float(x["subtotal"]); fx = float(x["fx_to_eur"]); eur = float(x["eur"])
            chk = round(sub * fx, 2)
            rows.append({**x, "subtotal": sub, "fx": fx, "eur": eur,
                         "fx_check_diff": round(eur - chk, 2)})
    return rows


def load_expenses():
    rows = []
    with open(os.path.join(INP, "expenses_2025.csv")) as f:
        for x in csv.DictReader(f):
            rows.append({**x,
                         "gross_eur": float(x["gross_eur"]),
                         "deductible_base_eur": float(x["deductible_base_eur"])})
    return rows


def load_personal():
    with open(os.path.join(INP, "personal_2025.json")) as f:
        return json.load(f)


# --------------------------------------------------------------------------
# PRIOR-YEAR SELF-TEST — proves the engine against an already-filed AEAT return.
# Figures are read from inputs/selftest_prior.json (gitignored personal data); see
# calc/inputs/README.md for the schema. If the fixture is missing, the self-test is
# skipped so a fresh template still runs.
# --------------------------------------------------------------------------

def selftest_prior():
    path = os.path.join(INP, "selftest_prior.json")
    if not os.path.exists(path):
        head("SELF-TEST: skipped (no inputs/selftest_prior.json)")
        print("  Provide your filed prior-year figures to enable the engine self-check.")
        print("  See calc/inputs/README.md for the schema.")
        return

    with open(path) as f:
        t = json.load(f)
    year = t.get("year", "prior")
    res = compute(t["blg"], t["bla"], t["min_state"], t["min_auto"])
    pagos = round(t["retenciones"] + t["fraccionados"], 2)
    resultado = round(res["0587"] - pagos, 2)

    ok = True
    head(f"SELF-TEST: reproduce filed {year} return")
    def check(code, label, got, exp):
        nonlocal ok
        good = abs(got - exp) <= 0.01; ok &= good
        print(f"  {'OK ' if good else 'FAIL'} [{code}] {label:<44} "
              f"got {got:>10,.2f}  exp {exp:>10,.2f}")
    for code, exp in t["expected"].items():
        check(code, BOX_LABELS[code], res[code], exp)
    check("0610", "Cuota diferencial", resultado, t["expected_result"])
    print(f"\n  ==> {year} engine validation: {'PASSED' if ok else 'FAILED'}")
    assert ok, f"{year} self-test FAILED — do not trust the current-year figures."


# --------------------------------------------------------------------------
# 2025 CALCULATION
# --------------------------------------------------------------------------

def run():
    selftest_prior()

    p = load_personal()
    income = load_income()
    expenses = load_expenses()

    head("RENTA 2025 — Declaracion IRPF (Modelo 100)\n"
         "Autonomo · Est. Directa Simplificada · escala autonomica CV")

    # ======================================================================
    # D1. Rendimientos de actividades economicas en estimacion directa
    # ======================================================================
    section("D1. Rendimientos de actividades economicas (estimacion directa)")

    # ---- 1.1 Ingresos integros (0171-0180) ----
    sub("1.1 Ingresos integros")
    total_income = 0.0
    for x in income:
        flag = "" if abs(x["fx_check_diff"]) <= 0.50 else f"  <-- fx rounding {x['fx_check_diff']:+.2f}"
        detail(f"{x['date']}  {x['invoice']:<16} {x['subtotal']:>9,.2f} {x['currency']} "
               f"x{x['fx']:.4f} = {x['eur']:>9,.2f} EUR{flag}")
        total_income += x["eur"]
    total_income = round(total_income, 2)
    field("0171", "Ingresos de explotacion", total_income)
    field("0180", "Total ingresos computables", total_income)

    # ---- Gastos fiscalmente deducibles (0181-0218) ----
    sub("Gastos fiscalmente deducibles")
    cats = OrderedDict()
    for e in expenses:
        cats.setdefault(e["category"], 0.0)
        cats[e["category"]] += e["deductible_base_eur"]
    cats = {k: round(v, 2) for k, v in cats.items()}

    health_cap = p["health_insurance_cap_eur"]
    applied = OrderedDict()
    # Print in the form's box order, then any unmapped categories.
    ordered_cats = [c for c in EXPENSE_BOX if c in cats] + [c for c in cats if c not in EXPENSE_BOX]
    for cat in ordered_cats:
        amt = cats[cat]
        box, name = EXPENSE_BOX.get(cat, ("", cat))
        if cat == "health_insurance" and amt > health_cap:
            field(box, name, health_cap)
            detail(f"(capped: paid {amt:,.2f}, deductible limit {health_cap:,.2f} = 500 x insured)")
            applied[cat] = health_cap
        else:
            field(box, name, amt)
            applied[cat] = amt
    total_real_gastos = round(sum(applied.values()), 2)
    field("0218", "Suma gastos deducibles", total_real_gastos)

    # ---- Rendimiento neto y reducido (0221-0226) ----
    sub("Rendimiento neto y rendimiento neto reducido")
    neto_previo = round(total_income - total_real_gastos, 2)
    field("0221", "Rendimiento neto previo ([0180] - [0218])", neto_previo)
    dj = round(min(p["dificil_justificacion_rate"] * neto_previo,
                   p["dificil_justificacion_cap"]), 2)
    field("0222", f"Gastos dificil justificacion (7%, cap {p['dificil_justificacion_cap']:.0f})", dj)
    total_gastos_ded = round(total_real_gastos + dj, 2)
    field("0223", "Total gastos deducibles ([0218] + [0222])", total_gastos_ded)
    neto = round(total_income - total_gastos_ded, 2)
    field("0224", "Rendimiento neto ([0180] - [0223])", neto)
    field("0226", "Rendimiento neto reducido", neto)

    # ---- 1.2 Rendimiento neto reducido total (0231-0235) ----
    sub("1.2 Rendimiento neto reducido total")
    field("0231", "Suma de rendimientos netos reducidos", neto)
    if p.get("startup_reduction_eligible"):
        startup = round(neto * 0.20, 2)
        field("0234", "Reduccion por inicio de actividad (20%)", -startup)
    else:
        startup = 0.0
        field("0234", "Reduccion inicio actividad 20% (no aplicada, art. 32.3)", 0.00)
    rnr_total = round(neto - startup, 2)
    field("0235", "Rendimiento neto reducido total", rnr_total)

    # ======================================================================
    # B. Rendimientos del capital mobiliario (base del ahorro)
    # ======================================================================
    section("B. Rendimientos del capital mobiliario (base del ahorro)")
    sav_gross = round(sum(s["gross_eur"] for s in p["savings_income"]), 2)
    sav_wh = round(sum(s["withholding_eur"] for s in p["savings_income"]), 2)
    for s in p["savings_income"]:
        detail(f"{s['source']:<28} {s['gross_eur']:>8,.2f}  (ret. {s['withholding_eur']:.2f})")
    field("0027", "Intereses de cuentas, depositos y activos financieros", sav_gross)

    # ======================================================================
    # Base imponible / liquidable
    # ======================================================================
    section("Base imponible / liquidable")
    bi_general = rnr_total  # only general income source
    field("0435", "Base imponible general", bi_general)
    red_conj = p["reduccion_tributacion_conjunta"]
    field("0491", "Reduccion por tributacion conjunta", -red_conj)
    blg = round(bi_general - red_conj, 2)
    field("0505", "Base liquidable general", blg)
    field("0460/0510", "Base liquidable del ahorro", sav_gross)

    # ======================================================================
    # Cuotas (escala estatal + escala autonomica CV)
    # ======================================================================
    section("Cuotas (escala estatal + escala autonomica CV)")
    res = compute(blg, sav_gross,
                  p["minimo_personal_familiar_estatal"],
                  p["minimo_personal_familiar_autonomico"],
                  state_ded=p["state_deductions_eur"],
                  auto_ded=p["autonomic_deductions_eur"])
    for code in BOX_LABELS:  # cuota boxes only, in form order
        field(code, BOX_LABELS[code], res[code])

    # ======================================================================
    # Resultado de la declaracion
    # ======================================================================
    section("Resultado de la declaracion")
    pagos = round(p["pagos_fraccionados_eur"] + sav_wh, 2)
    field("0604", "Pagos fraccionados (Modelo 130)", p["pagos_fraccionados_eur"])
    field("0597", "Retenciones de capital mobiliario", sav_wh)
    field("0609", "Total pagos a cuenta", pagos)
    resultado = round(res["0587"] - pagos, 2)
    verb = "A INGRESAR (to pay)" if resultado > 0 else "A DEVOLVER (refund)"
    field("0610", f"Cuota diferencial: {verb}", resultado)

    print("\n" + "=" * WIDTH)
    print("Note: figures provisional; Renta WEB applies the official 2025 scales.")
    print("Sources for the scales are cited at the top of this file.")
    print("=" * WIDTH)


if __name__ == "__main__":
    run()
