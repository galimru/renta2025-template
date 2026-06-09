# IRPF 2025 - Special Regimes and Cases

Reference document for non-standard tax situations: inbound expatriate regime (Beckham regime (Ley Beckham)), cryptocurrencies, non-residents, complex capital gains, and other special regimes.

Primary source: AEAT - Sede Electrónica
https://sede.agenciatributaria.gob.es

---

## INDEX

1. Special inbound expatriate regime (Beckham regime (Ley Beckham))
2. Taxation of cryptocurrencies and digital assets
3. Non-residents with income in Spain
4. Complex capital gains
5. Foreign-source income
6. Digital impatriates (digital nomads)
7. Income attribution regime
8. Anti-abuse clause and tax-planning options

---

## 1. SPECIAL INBOUND EXPATRIATE REGIME (BECKHAM REGIME (LEY BECKHAM))

### Legal basis
Article 93 of the Ley del IRPF (Ley 35/2006). Amended by Ley 28/2022 (Startups).

Source: https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/manual-tributacion-no-residentes/regimenes-opcionales/regimen-especial-impatriados.html

### What it is
It allows natural persons who transfer their tax residence to Spain to be taxed under the Non-Resident Income Tax (IRNR) while retaining IRPF taxpayer status, during the year of the change and the following 5 years (6 years in total).

### Tax rate

**Employment income (total gross tax liability):**
- Up to 600.000 euros: 24%
- Excess over 600.000 euros: 47%

**Savings income (savings base - progressive IRNR scale):**

| Savings taxable base up to (euros) | Applicable rate (%) |
|---|---|
| 6.000,00 | 19 |
| 50.000,00 | 21 |
| 200.000,00 | 23 |
| 300.000,00 | 27 |
| Onwards | 30 |

**Important note:** Those under the inbound expatriate regime do NOT pay a flat 19% rate on all savings income. The savings base (dividends, interest, capital gains) is taxed under a progressive scale specific to the IRNR, ranging from 19% to 30% (from 2025), different both from the general IRPF scale and from the fixed employment-income rate.

### Requirements to qualify (since the 2023 reform)

The taxpayer must meet ALL of the following:
1. Not having been a tax resident in Spain in the 5 tax periods prior to relocation
2. That the relocation occurs for one of these reasons:
   a) Employment contract with a Spanish company or relocation ordered by the employer
   b) Acquisition of director status in an entity (non-asset-holding, shareholding < 25%)
   c) Carrying out an entrepreneurial economic activity (favorable ENISA report)
   d) Highly qualified professional providing services to startups or carrying out R&D&i
3. Not obtaining income through a permanent establishment in Spain

### Procedure
- Modelo 149: Communication of election/waiver/exclusion from the regime
- Deadline: 6 months from the date of registration with Social Security or from the start of the activity
- Modelo 151: Specific annual return for those under the regime

### Important implications
- Autonomous-community deductions cannot be applied
- Joint taxation is not possible
- There is no obligation to file the Wealth Tax (since 2023, if taxed under the IRNR)
- Family members (spouse and children under 25 years of age) may also qualify if they meet their own requirements

### Waiver and exclusion
- Waiver: voluntary by means of Modelo 149
- Exclusion: automatic if requirements are not met (for example, ceasing to be a resident)

---

## 2. TAXATION OF CRYPTOCURRENCIES AND DIGITAL ASSETS

### Regulatory framework
The AEAT considers cryptocurrencies as "virtual currencies" for IRPF purposes. Their taxation is governed by the general rules on capital gains and income from movable capital.

Source: https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2024/c11-ganancias-perdidas-patrimoniales/monedas-virtuales/compra-venta-monedas-virtuales-tributacion-inversor.html

### 2.1. Buying and selling cryptocurrencies (trading)

**Nature:** Capital gains or losses of the savings base.

**Calculation:**
Gain/Loss = Transfer value in euros - Acquisition value in euros

- Valuation method: FIFO (First In, First Out) when there are multiple purchases of the same crypto
- Fees must be included as a higher acquisition cost or a lower transfer value
- **Box in the return:** 1804

**Taxation:** Savings scale (19% - 30%)

**Taxable event:** A gain/loss is generated in each of these operations:
- Sale of crypto for euros (fiat)
- Exchange of one crypto for another (swap)
- Use of crypto as a means of payment
- Donation of crypto (for the donor)

**No gain/loss is generated in:**
- Purchase of crypto with euros
- Transfer between own wallets (same holder)
- Holding (keeping without trading)

### 2.2. Staking, farming and other returns

**Nature:** Income from movable capital of the savings base.

- Staking: rewards obtained for locking cryptocurrencies are considered income from movable capital
- Lending: interest obtained from lending cryptocurrencies is considered income from movable capital
- Airdrops: considered a capital gain not derived from a transfer (general base)
- Mining: if carried out as an economic activity, it is taxed as income from economic activities

**Box in the return:** 0027 (income from movable capital)

### 2.3. Reporting obligations

- **Modelo 721:** Informative return on virtual currencies located abroad. Mandatory if the balance at 31 December exceeds 50.000 euros on foreign exchanges.
- **Modelo 172:** Informative return on balances in virtual currencies (obligation of exchanges domiciled in Spain)
- **Modelo 173:** Informative return on operations with virtual currencies (obligation of exchanges)

### 2.4. NFTs

NFTs are treated for tax purposes according to their nature:
- If they are collectibles/digital art: capital gains on transfer
- If they generate royalties: income from movable capital or economic activity depending on the case

### 2.5. Practical completion guide in Renta Web: "Virtual Currencies" section (boxes 1800-1814)

When declaring gains or losses arising from the transfer of cryptocurrencies (brokers such as eToro, Binance, Coinbase, Kraken, Bitstamp, national exchanges such as Bit2Me, self-custody wallets, etc.), Renta Web opens a specific capture window for each distinct crypto. The structure is:

| Field | Description | Box |
|---|---|---|
| Taxpayer holder of the virtual currencies transferred | DECLARANT; or each spouse / child of the family unit separately if they have their own positions | 1800 |
| Time of imputation | Mark X only if opting for the installment or deferred-price criterion (rare in crypto) | 1801 |
| Denomination of the virtual currency transferred | Common name of the crypto (bitcoin, ethereum, xrp, cardano, solana, etc). Text field, **only accepts lowercase letters and numbers**, max ~30 characters. No accents or uppercase | 1802 |
| Identification of what was received in exchange (dropdown) | F = Legal-tender currency (sold for euros/dollars/etc); N = Another virtual currency (crypto-to-crypto swap); O = Other virtual asset (e.g. NFT, token); B = Goods or services (use as a means of payment) | 1803 |
| Transfer value: Amount of the transfer | Total sum of sales (or fiat equivalent in swaps/payments) during the year in EUR | 1804 |
| Transfer value: Expenses of the transfer | Exchange fees associated with the sale (usually 0 if already included in the price) | 1804 (subfield) |
| Acquisition value: Amount of the acquisition | Original cost of the crypto units sold, valued at the exchange rate on the day of purchase | 1806 |
| Acquisition value: Expenses of the acquisition | Exchange fees associated with the purchase (usually 0 if already included in the price) | 1806 (subfield) |
| Checkbox "Installment operations" | Mark only if part of the collection is deferred to later years | (text) |
| Exemption for reinvestment in life annuities for those over 65: Amount reinvested | Only complete if >=65 years old, reinvesting up to 240.000 EUR in a life annuity, and meeting the deadlines | (text) |

**Automatic result calculated by Renta Web**:
- If Acquisition value > Transfer value: it fills in box 1807 (Capital loss obtained) and box 1808 (Capital loss attributable to 2025).
- If Acquisition value < Transfer value: it fills in box 1809 (Capital gain obtained), box 1811 (Non-exempt gain) and box 1812 (Non-exempt gain attributable to 2025).
- Boxes 1813 and 1814 are the sum of losses and gains respectively from all entries in the section.

**Practical rules**:

1. **Aggregation by homogeneous crypto**: each distinct crypto is its own entry. If the taxpayer closed several lots of the same crypto during the year (for example, 3 sales of XRP on different days), they are aggregated into a single entry. If they closed lots of different cryptos (XRP + BTC + ETH), they go in separate entries. This is a direct consequence of the concept of "homogeneous securities" of art. 8 RIRPF applied to crypto.

2. **FIFO valuation method**: when only part of the units held of a crypto is transferred, the ones acquired first are deemed to be sold first (FIFO method). The taxpayer may also opt for the average-cost method if applied consistently, but FIFO is the default and most widespread criterion.

3. **Type of consideration (field 1803)**:
   - F (Legal-tender currency): the most common case; sold crypto in exchange for EUR/USD/GBP/etc.
   - N (Another virtual currency): direct crypto-to-crypto swap (for example, sold ETH in exchange for SOL). Generates a gain/loss calculated in EUR at the exchange rate at the time.
   - O (Other virtual asset): for example, exchange for an NFT, governance token, etc.
   - B (Goods or services): use of crypto as a means of payment to buy something. Generates a gain/loss likewise.

4. **Conversion to EUR**: transfer and acquisition values **must be expressed in EUR**. Three accepted approaches (from most precise to simplest):
   - **Per operation at the ECB rate of the day**: convert each purchase/sale at the official European Central Bank rate of that day (most precise, more work).
   - **Broker's implicit ratio**: if the broker issues account statements with totals in USD and EUR, use the implicit ratio of the totals to convert.
   - **Annual average ECB rate**: for small volumes, it is acceptable to use the annual average for the year published by the AEAT.

5. **CFDs on crypto do NOT go in this section**: contracts for difference on cryptocurrencies (e.g. CFD on BTC in eToro, Plus500, IG, etc.) are financial derivatives, not virtual currencies. Their P/L goes in "Other capital gains and losses" (boxes around 0341). The virtual-currencies section is only for spot holdings.

6. **Repurchase of homogeneous securities: does NOT apply directly to crypto**. Art. 33.5.f LIRPF (anti-coupon-washing rule) refers to "securities admitted to trading on official secondary markets", and cryptocurrencies are not listed on official regulated markets. Therefore, a loss on crypto repurchased within 2 months **is indeed computed** in the year in which it is realized, unlike what happens with listed shares. **Warning**: the DGT has, in binding rulings (V0999-22, V1604-22 and similar), applied criteria analogous to art. 33.5.f to cryptocurrencies in some cases, considering the repurchase abusive. The interpretation is not uniform and it is advisable to document the trading in case the AEAT were to question the timing of loss imputation.

**Documentary support for a possible AEAT audit**:
- Account statements from the broker/exchange with dates, amounts, fees and valuation in EUR (or USD with documented conversion)
- Tax reports if the broker issues them (eToro issues a tax report oriented to Modelo 720/721 + realized gain/loss)
- For self-custody wallets: the user's own records (CSV export of the wallet, screenshot of operations)
- If there were crypto-to-crypto swaps (field 1803 = N): proof of the EUR exchange rate at the time of each swap (relevant because the AEAT requires the swap to be valued in EUR even if both legs are crypto)

Sources:
- AEAT Manual Práctico Renta 2025, Ch. 11, section "Monedas Virtuales": https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025/c11-ganancias-perdidas-patrimoniales/monedas-virtuales.html
- DGT V0999-22, V1604-22 (crypto repurchase)
- Art. 33.5 LIRPF and art. 8 RIRPF (concept of homogeneous securities)

---

## 3. NON-RESIDENTS WITH INCOME IN SPAIN

### 3.1. Real obligation to contribute

Non-resident natural persons who obtain income in Spain are taxed under the Non-Resident Income Tax (IRNR), not under the IRPF.

### 3.2. IRNR rates

| Type of income | Tax rate |
|---|---|
| Employment income (general) | 24% |
| Employment income (EU/EEA residents) | 19% |
| Dividends | 19% |
| Interest | 19% |
| Royalties (canones) | 24% |
| Capital gains | 19% |
| Pensions | Specific progressive scale |

### 3.3. Taxpayers who leave Spain

If a taxpayer ceases to be a tax resident in Spain, they must file the IRPF return for the period in which they were a resident (from 1 January to the date of change of residence).

**Exit tax:** Taxpayers who have been residents in Spain for at least 10 of the last 15 tax periods must be taxed on the unrealized capital gain of:
- Shares/holdings whose value exceeds 4 million euros, or
- Shares/holdings representing more than 25% of the capital with a value exceeding 1 million

---

## 4. COMPLEX CAPITAL GAINS

### 4.1. Transfer of real estate

**Calculation of the acquisition value:**
- Purchase price + notary fees + registry + ITP/IVA + commissions + improvements
- Less depreciation (if it was rented)
- Coefficient updating: ELIMINATED since 2015 for real estate acquired before 31/12/1994

**Calculation of the transfer value:**
- Sale price - operation expenses (municipal capital gains tax, commissions, etc.)
- Minimum value: cadastral reference value (if higher than declared, the Administration may verify)

**Transitional regime (assets acquired before 31/12/1994):**
- Reduction (abatement) coefficients: reduction of 11,11% for each year of holding prior to 31/12/1994
- Limit: applies only to the gain generated up to 20/01/2006
- Cumulative transfer limit: 400.000 euros of transfer value

### 4.2. Transfer of shares and holdings

- FIFO valuation for homogeneous shares
- Anti-coupon-washing rule: the loss is not computed if homogeneous securities are repurchased in the 2 months before or after (1 year for unlisted securities)

### 4.3. Transfer of investment funds

- Taxation on redemption or transfer: difference between transfer value and acquisition value
- Transfer between funds: NOT taxed (tax deferral)
- Only taxed when the definitive redemption occurs

### 4.4. Dation in payment and mortgage foreclosure

- Exemption for the primary residence if the taxpayer does not have other assets sufficient to pay the debt
- If the exemption is not met: a normal capital gain/loss is generated

---

## 5. FOREIGN-SOURCE INCOME

### 5.1. Income exempt under article 7.p (work abroad)

Exemption of up to 60.100 euros per year for employment income obtained abroad if:
- The work is carried out for a non-resident company or a permanent establishment abroad
- In the country where the work is carried out there is a tax analogous to the IRPF (not necessarily a double-taxation treaty)
- The country is not a tax haven

### 5.2. Deduction for international double taxation

If the foreign-source income is not exempt under article 7.p, the following may be deducted from the tax liability:
- The lesser of: the tax paid abroad on that income, or the liability that would correspond in Spain

#### 5.2.1. Double entry in Renta Web (regular boxes + section 0588)

Income from movable capital obtained abroad (bank interest, dividends via non-Spanish brokers, cashback from payment platforms of other countries, etc.) does NOT usually appear in the AEAT draft because those entities do not file Modelo 196. It is declared manually in Renta Web in TWO different places, not just one:

**1) Regular boxes of section B "Income from movable capital to be integrated into the savings taxable base":**

- **0027** Interest on accounts, deposits and financial assets in general: gross amount of interest from foreign bank and payment accounts, broker cash interest, payment-platform cashback if applicable
- **0029** Dividends and income from participation in the equity of entities: gross amount of dividends via foreign brokers
- **0030** / **0031** Other financial assets
- **Gross** amount (not net), added together with Spanish-source income
- The "Withholdings" column records only Spanish withholdings (0 if the paying entity is foreign)

**2) "Deduction for international double taxation" section** (around box 0588), subsection "Income included in the savings base":

- The FOREIGN PART of the gross amount is again indicated (not the net)
- Plus the **tax paid abroad** (with the treaty cap, see 5.2.2)
- Renta Web automatically calculates the double-taxation credit

**Critical**: omitting step 1 and filling in only step 2 generates an inconsistent draft. The double-taxation credit would be applied to income that does not appear in the savings taxable base, which the AEAT can detect and regularize.

#### 5.2.2. Treaty caps for the credit

The "Tax paid abroad" field of the double-taxation section is limited to the **lesser** of three amounts:

1. Tax actually withheld at source
2. Theoretical Spanish liability on that income (Renta Web calculates it automatically)
3. Maximum cap of the Double Taxation Treaty (CDI) between Spain and the country of origin

Typical treaty caps (always consult the specific treaty):

| Type of income | Typical treaty cap |
|---|---|
| Interest | 10% (Spain/Belgium art. 11, similar to others), variable by country |
| Dividends | 15% (general OECD clause), variable by country |
| Royalties | varies by treaty |

If the country of origin withholds more than the treaty cap (e.g. Belgium withholds 30% of domestic law on payment-platform cashback, but the Spain/Belgium treaty only allows 10%), the excess is NOT recovered via the Spanish IRPF. It must be claimed directly from the tax administration of the country of origin through the corresponding refund procedure.

Official sources:
- AEAT, Manual Práctico Renta 2025, Ch. 18, "Deducción por doble imposición internacional, por razón de las rentas obtenidas y gravadas en el extranjero" (Art. 80 LIRPF): https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025/c18-cuota-liquida-resultante-autoliquidacion/deducciones-cuota-liquida-total/deduccion-doble-imposicion-internacional.html
- Art. 80 Ley 35/2006 del IRPF (BOE): https://www.boe.es/buscar/act.php?id=BOE-A-2006-20764&tn=1#a80
- AEAT, Manual Práctico Renta 2025, Ch. 18, "Objeto y régimen general de la deducción": https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025/c18-cuota-liquida-resultante-autoliquidacion/deducciones-cuota-liquida-total/deduccion-doble-imposicion-internacional/objeto-regimen-general-deduccion.html
- Treaty caps by country: AEAT, Anexo III "Límites de imposición en los convenios" (Manual de Tributación de No Residentes): https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/manual-tributacion-no-residentes/anexos/limites-imposicion-convenios.html

### 5.3. Accounts and assets abroad (Modelo 720 and Modelo 721)

**Modelo 720 and Modelo 721 are purely INFORMATIVE returns, not tax returns. NO tax is paid when filing them. Deadline: 1 January to 31 March of the year following the year being declared.**

#### 5.3.1. Modelo 720, assets and rights abroad

Mandatory for tax residents in Spain who, at 31 December, hold balances abroad exceeding **50.000 EUR in any of the following INDEPENDENT blocks** (each block has its own threshold; only the block or blocks exceeding it are filed):

- **Block C:** Accounts in banking entities abroad
- **Block V:** Securities representing participation in entities (shares, bonds)
- **Block I:** Shares and holdings in Collective Investment Institutions (funds, ETFs)
- **Block B:** Life or disability insurance and temporary or life annuities
- **Block Real Estate:** Real estate and rights over it

**The threshold looks at the TOTAL aggregated sum of each block at 31/12**, including assets from previous years, NOT only new acquisitions of the year. If the taxpayer has accounts or securities in SEVERAL foreign entities (several brokers, several payment platforms), all balances of the same block must be **summed BEFORE comparing with the threshold**. Example: if they have 30.000 EUR in securities at an EU broker and 25.000 EUR in securities at another EU broker, the combined block V is 55.000 EUR and there is an obligation.

#### 5.3.2. Frequency in subsequent years

After the first filing, a block is only filed again if:

1. The **total balance of the block at 31/12** has increased by **more than 20.000 EUR** compared to the value of the **last filed return** (not compared to the immediately preceding year), OR
2. Ownership of a previously declared asset ceases (account closure, total sale, etc.), even if there is no increase of 20.000 EUR.

Literal AEAT text: *"solamente deberá volver a presentarse este Modelo, cuando en relación con una o varias de estas obligaciones se produzca un incremento del límite conjunto establecido para cada bloque de información superior a 20.000 euros respecto del que determinó la presentación de la última declaración."*

Example: if the taxpayer filed block V in 2026 with 70.000 EUR, in 2027 they only file it again if the balance at 31/12/2027 exceeds 90.000 EUR. If in 2027 it is at 85.000 EUR, they do not file. If in 2028 it is at 95.000 EUR, they compare against 70.000 (last filed, not against 85.000) and since the increase is 25.000 > 20.000, they file.

#### 5.3.3. Modelo 721, crypto-assets abroad

Analogous to Modelo 720 but specific to cryptocurrencies on foreign exchanges (not in self-custody wallets). Same threshold: 50.000 EUR at 31/12. Same deadline: 1 January to 31 March. Same frequency rule (>20.000 EUR increase compared to the last filed return).

#### 5.3.4. Penalty regime (post Ley 5/2022)

The specific pre-2022 penalty regime was repealed following the CJEU ruling in case C-788/19 (27 January 2022) as disproportionate. Penalties eliminated:
- Fixed fine of 5.000 EUR for each undeclared item of data, with a minimum of 10.000 EUR
- Surcharge of 150% on the value of the undeclared assets
- Non-prescriptibility of the breach

Current applicable regime (Ley 58/2003 LGT, articles 198 and 199): tax infringements for late filing or filing with errors, typically between 300 and 20.000 EUR depending on the case. Correct filing does not entail additional taxation.

Indirect risk: if the AEAT detects undeclared foreign assets by other means (CRS, requirements, etc.), it may treat them as an "unjustified capital gain" (art. 39 LIRPF), but now with the normal 4-year statute of limitations, not non-prescriptible.

#### 5.3.5. Review checklist during Phase 3 (discovery)

If the taxpayer answers Yes to questions 31, 36 or 54 of the questionnaire (`references/regiones/preguntas-descubrimiento.md`), apply this list:

1. **Sum by block at 31/12 of the year**, aggregating ALL entities:
   - Block C: all balances in non-Spanish bank or payment accounts (payment platforms such as Wise, Revolut, N26, Bunq, PayPal; cash accounts of foreign brokers)
   - Block V: all securities at foreign brokers (such as Trading 212, eToro, DEGIRO, Interactive Brokers, XTB, Saxo Bank)
   - Block I: all CIIs (funds, ETFs) in foreign custody
   - Modelo 721: all cryptocurrencies on foreign exchanges (such as Binance, Coinbase, Kraken, Bitstamp; exclude self-custody wallets)
2. **Compare each block with the 50.000 EUR threshold**. If it exceeds it, there is an obligation to file that block.
3. **If Modelo 720 was filed in previous years**, compare the current balance with that of the last filed return. If the increase exceeds 20.000 EUR in any block, there is also an obligation.
4. **Warn the taxpayer**:
   - It is an informative return, NO tax is paid when filing
   - Deadline: 31 March of the following year
   - The current penalty regime is the general LGT one (300 to 20.000 EUR), not the brutal pre-2022 one

Official sources:
- AEAT FAQ Modelo 720, Frequency of filing: https://sede.agenciatributaria.gob.es/Sede/todas-gestiones/impuestos-tasas/declaraciones-informativas/modelo-720-decla_____sobre-bienes-derechos-extranjero_/preguntas-frecuentes/frecuencia-presentacion-declaracion.html
- AEAT FAQ Modelo 720, Penalties and effects: https://sede.agenciatributaria.gob.es/Sede/todas-gestiones/impuestos-tasas/declaraciones-informativas/modelo-720-decla_____sobre-bienes-derechos-extranjero_/preguntas-frecuentes/sanciones-efectos.html
- Ley 5/2022 (BOE): https://www.boe.es/buscar/doc.php?id=BOE-A-2022-3771

### 5.4. Treaty caps by country (official reference)

The maximum withholding caps at source that each paying country may apply to Spanish tax residents are established by each bilateral Double Taxation Treaty (CDI) signed by Spain. The AEAT maintains a consolidated, updated table in the Manual de Tributación de No Residentes, Anexo III.

**Official AEAT source (Anexo III)**: https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/manual-tributacion-no-residentes/anexos/limites-imposicion-convenios.html

The AEAT table specifies maximum rates by country for three main categories:

- **Dividends**: typically between 5% and 15% depending on country and scenario (significant shareholding, institutional investor, etc.). The general OECD rate is 15%.
- **Interest**: typically between 0% and 10% depending on country and scenario. Some countries maintain rates higher than the OECD model.
- **Royalties**: typically between 0% and 10% depending on country.

Some countries have multiple rates in the same category depending on the specific scenario (for example: parent-subsidiary dividends with >25% shareholding, investment-fund dividends, general dividends). For atypical cases, always consult the literal text of the bilateral treaty.

**Important**: when the withholding actually applied at source exceeds the treaty cap, the excess is NOT recovered via the deduction for international double taxation in the Spanish IRPF (the deduction is limited to the lesser of tax paid, theoretical Spanish liability, and treaty cap). The excess is claimed directly from the tax administration of the country of origin through the refund procedure that each country has established (for example, form W-8BEN for the USA allows the treaty rate to be applied directly and avoid the excess; in other countries it must be claimed afterwards).

---

## 6. DIGITAL NOMAD REGIME

### Legal basis
Ley 28/2022, of 21 December, on the promotion of the startup ecosystem (Ley de Startups). It amends article 93 of Ley 35/2006 del IRPF.

Sources:
- https://www.boe.es/buscar/doc.php?id=BOE-A-2022-21739
- https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/manual-tributacion-no-residentes/regimenes-opcionales/regimen-especial-impatriados.html

### 6.1. Digital nomad visa

It allows employees or self-employed workers of non-Spanish companies to reside in Spain.

**Visa requirements:**
- Graduate or postgraduate degree from a university of recognized prestige, OR minimum professional experience of 3 years
- Minimum income: approximately 200% of the Spanish SMI (2.600-3.000 EUR/month)
- Employment contract with a foreign company with a minimum of 3 months' seniority, or accreditation of professional activity
- The company must expressly authorize work from Spain
- Health insurance with coverage comparable to the National Health System, contracted with an insurer authorized in Spain
- Limitation: a maximum of 20% of the activity may be with Spanish companies

**Duration and renewal:**
- Initial duration: 1 year (requested from abroad) or 3 years (requested while already in Spain)
- Renewal: additional periods of 2 years
- Total maximum: up to 5 years
- Access to permanent residence: after 3 continuous years

### 6.2. Access to the inbound expatriate tax regime

Digital nomads may qualify for the special regime of article 93 LIRPF (Beckham regime (Ley Beckham)) if they meet the general requirements:
- Not having been a tax resident in Spain in the 5 prior tax periods (Ley 28/2022 reduced this from 10 to 5 years)
- Relocation to Spain for one of the foreseen reasons
- Not obtaining income through a permanent establishment in Spain
- Filing Modelo 149 within 6 months of registration with Social Security or the start of the activity

**Tax rates of the regime:**
- Employment income: 24% up to 600.000 EUR, 47% on the excess
- Savings income: progressive IRNR scale (19% to 30%)

### 6.3. Comparison: Classic Beckham regime (Ley Beckham) vs Digital Nomads

| Aspect | Classic Beckham regime (Ley Beckham) (pre-2023) | Digital Nomads (Ley 28/2022) |
|---|---|---|
| Prior non-residence period | 10 years | 5 years |
| Type of worker | Employee, relocated to Spain | Remote teleworkers, entrepreneurs, qualified professionals |
| Company location | Spanish or foreign | Mandatorily foreign (at least 80% of activity) |
| Work modality | On-site in Spain | 100% remote for a foreign company permitted |
| Entrepreneurial activities | Not expressly included | Included (with favorable ENISA report) |
| Extension to family members | Limited | Spouse and children under 25 years of age may qualify |
| Employment-income rate | 24% up to 600.000 EUR | Same: 24% up to 600.000 EUR |
| Duration | 6 years (year of change + following 5) | 6 years (same) |
| R&D&i | Not specified | R&D&i professionals expressly included |

### 6.4. Self-employed workers and freelancers

Self-employed workers (autónomos) may NOT qualify for the fixed 24% rate on their income from economic activity. The Beckham regime (Ley Beckham) applies its reduced rate to "employment income", and income from economic activities has a different nature. Self-employed workers must be taxed under the general IRPF with a progressive scale (up to 47%).

**Structural alternative:** Setting up a limited company and receiving the income as salary as a director/employee, which would allow access to the inbound expatriate regime for the salary part. This option requires professional advice.

### 6.5. Practical implications

- Those under the inbound expatriate regime may NOT apply autonomous-community deductions
- They may NOT file jointly
- They file by means of Modelo 151 (not Modelo 100)
- Since 2023, they have no obligation to file the Wealth Tax
- Voluntary waiver: by means of Modelo 149
- Automatic exclusion: for failure to meet requirements (ceasing to reside in Spain, etc.)

---

## 7. INCOME ATTRIBUTION REGIME

Legal basis: Articles 86-90 of Ley 35/2006 del IRPF.

Source: https://sede.agenciatributaria.gob.es/Sede/irpf/empresarios-individuales-profesionales/entidades-regimen-atribucion-renta.html

### 7.1. Entities subject to the regime

The income attribution regime applies to entities without their own legal personality that obtain income:

- **Joint-property entities (comunidades de bienes) (CB):** A grouping of persons for the joint exploitation of assets (for example, two siblings co-owners of a rented apartment). They lack legal personality.
- **Undistributed estates:** The estate pending acceptance and distribution among the heirs. It exists from the death of the deceased until the division of the estate.
- **Civil-law companies without a commercial purpose:** Civil-law companies not registered in the Commercial Registry, with a private agreement among partners and a civil nature.
- **Analogous entities incorporated abroad:** They receive the same treatment as Spanish ones.

### 7.2. How attribution works

**Fundamental principle (art. 86 LIRPF):** The entity is not taxed as a taxable person. Income is attributed to the co-owners, heirs, partners or participants according to the applicable rules or agreements. If they are not reliably evidenced to the Administration: in equal parts.

**Preservation of nature:** The attributed income retains the SAME nature it has in the entity:
- If the entity generates income from real-estate capital (rental), each participant is taxed under that same nature
- If the entity generates income from economic activities, it is attributed as such
- Capital gains from the sale of the entity's assets are attributed as capital gains

**Calculation of the return:** The net return of the entity is determined (income minus deductible expenses) and then distributed among the participants according to their percentage. Withholdings are distributed in the same proportion.

### 7.3. Modelo 184 - Informative return

Entities under the income attribution regime must file the Modelo 184 (informative return) annually, which communicates to the Tax Authority the distribution of income among the members.

Source: https://sede.agenciatributaria.gob.es/Sede/procedimientoini/GI04.shtml

**Required to file:**
- Entities with economic activity: ALWAYS, with no turnover limit
- Entities without economic activity: only if total income exceeds 3.000 EUR per year

**Filing deadline:** January of the following year (1-31 January).

**Content:** Identification of the entity and each participant, percentage of participation, net income attributed broken down by nature, withholdings borne distributed proportionally.

### 7.4. Practical example: Real-estate joint-property entity (comunidad de bienes)

Two siblings (50% each) are co-owners of a rented apartment:
- Rent collected: 12.000 EUR/year
- Deductible expenses (IBI, community fees, insurance, repairs): 3.000 EUR
- Net return: 9.000 EUR
- Withholdings applied: 2.280 EUR (19%)

**Attribution:**
- Sibling 1: Income from real-estate capital 4.500 EUR + Withholdings 1.140 EUR
- Sibling 2: Income from real-estate capital 4.500 EUR + Withholdings 1.140 EUR
- Each declares it in their Modelo 100 (individual IRPF) as income from real-estate capital

**Important:** The reduction for primary-residence rental (50%-90%) does NOT apply under the income attribution regime. It is only applicable when the lessor is a direct natural person, not when taxed through an entity under attribution.

### 7.5. Undistributed estates - Specific rules

While the estate is pending acceptance and distribution:
- The undistributed estate is the "entity" that generates and attributes the income
- It is attributed to the heirs according to their inheritance percentage (not in equal parts)
- Each heir declares their share in their own IRPF
- Once the estate has been accepted and distributed, the attribution regime ends and each heir is taxed directly as owner

### 7.6. Sale of real estate in a joint-property entity (comunidad de bienes)

When the CB sells a property:
- A capital gain or loss is generated in the entity
- It is attributed to each co-owner according to their percentage
- Each co-owner declares their part of the gain in their IRPF as a capital gain of the savings base
- The acquisition and transfer value are calculated for the entire property and then distributed

---

## 8. ANTI-ABUSE CLAUSE AND PRECAUTIONS

### 8.1. Related-party transactions
Transactions between related parties (for example, the sale of an asset to a family member) must be valued at market price.

### 8.2. Simulation and abuse of law
The Administration may reclassify transactions it considers simulated or carried out in abuse of law.

### 8.3. Amnesties and regularizations
There is currently no tax amnesty regime in force. Taxpayers who detect errors must file supplementary self-assessments (if the result is to pay) or rectifying ones (if the result is to refund).

### 8.4. Obligation to declare assets abroad
Failure to comply with the obligation to file Modelo 720 entails penalties, although the CJEU (2022) declared the original penalties disproportionate and they have been moderated.

---

## OFFICIAL SOURCES

- AEAT Régimen impatriados: https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/manual-tributacion-no-residentes/regimenes-opcionales/regimen-especial-impatriados.html
- AEAT Modelo 149: https://sede.agenciatributaria.gob.es/Sede/procedimientoini/G606.shtml
- AEAT Modelo 151: https://sede.agenciatributaria.gob.es/Sede/procedimientoini/G615.shtml
- AEAT Monedas virtuales: https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2024/c11-ganancias-perdidas-patrimoniales/monedas-virtuales/compra-venta-monedas-virtuales-tributacion-inversor.html
- AEAT Modelo 721: https://sede.agenciatributaria.gob.es/Sede/procedimientoini/GI55.shtml
- BOE Ley 28/2022 (Startups): https://www.boe.es/buscar/act.php?id=BOE-A-2022-21739
- AEAT Rentas Ceuta/Melilla: https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025/c16-deducciones-generales-cuota/deduccion-rentas-obtenidas-ceuta-melilla.html
