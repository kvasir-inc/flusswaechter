# MARKET POTENTIAL — `Flusswächter` (`kvasir-inc/flusswaechter`)

> **Validation status (2026-12-31):** Corrected market hypothesis, not independent validation. **Current decision:** paid audit-first pilot; benchmark deferred. See [VALIDATION_REPORT.md](VALIDATION_REPORT.md) for canonical sources and locators.  
> Original `[E]`/`[A]` labels below are panel-era claims, not canonical evidence labels. Canonical labels: `[E]` independently checked evidence · `[A]` assumption · `[U]` unverified · `[C]` contradicted. Uncorrected content is historical hypothesis, not current decision evidence.
**Zero-Migration Swiss SME Spend-Leakage Auditor & Anonymized Swiss Vendor Price-Benchmarking Platform**
*Author: Market Agent (Market Analyst lens) · Status: Round 4 canonical · Date: 2026-12-31 · Consensus Mean: 91.7/135.0 (5/5 unanimous)*
*Tagging: `[E]` = externally verified fact with named source · `[A]` = explicit planning assumption (owned by this document, challenge via `WARGAMING_CONSENSUS.md`)*

---

## 1. Product thesis in one paragraph

Swiss SMEs (5–100 FTE) and their fiduciaries (*Treuhänder*) upload bank **`camt.053/054` XML/CSV** statements and AP invoice PDFs — **zero ERP migration, zero corporate-card switch, zero bank-credential custody** — and a deterministic + confidence-gated multimodal pipeline surfaces **duplicate payments, silent renewal price-creep, zombie SaaS licenses, FX/PSP fee leakage and VAT-coding anomalies**, then benchmarks every recurring Swiss vendor contract against an **anonymized, longitudinal Swiss SME peer-price ledger**: *"You pay CHF 189/mo for vendor X; peer median across n=340 Swiss GmbHs is CHF 134/mo."* Findings are graded `Verified / Probable / Verify-Yourself` with source-line citations; every recurring contract feeds the 45-day *Kündigungsfrist* renewal radar (mobile push + PWA capture of renewal notices). Every finding ships with a 1-click **user-sent** cancellation/renegotiation letter — **no human negotiators, no funds custody, no advice**.

---

## 2. Macro & structural demand drivers `[E]`

### 2.1 The buyer pool is large, fragmented and under-tooled
- **629,975 KMU (1–249 FTE) among 631,801 total enterprises (2024)** — 99.7% of all firms; **567,551 are micro-enterprises (<10 FTE, 89.8%)** and 52,618 are small (10–49 FTE) `[E: BFS STATENT 2024, published Aug 2026]`.
- The claimed 5–99 band sums to **122,749**, not a 5–100 total; its detailed split was not retrieved from a primary BFS table `[U]`. Treat ~122,700 as pending a custom BFS tabulation and exclude 100-employee firms from the cited total.
- **12,772 firms** operate in Buchführung/Wirtschaftsprüfung/Steuerberatung/Treuhand (NOGA 6920, 2024) `[E: BFS STATENT, via ValIndex/TransactionPartner industry reports]`; the association-reachable core is ≈ **5,100 firms** (TREUHAND|SUISSE ~4,300 members `[E: treuhandsuisse.ch]`, EXPERTsuisse ~800 member firms `[E: valindex.ch]`). This is the single most leveraged distribution asset in the plan (§5).

### 2.2 Payment & AP Drag — Evidence Limits
- Late-payment statistics are `[U]` in this spike and are not ROI evidence: they concern receivables timing/default, not duplicate payments, unused licenses, or recoverable indirect-spend leakage.
- SIX defines `camt.053` as the account statement and `camt.054` as a debit/credit notification `[E: SPS 2026 IG v2.3 / Business Rules v3.3]`. SPS is voluntary market practice, not proof of universal regulation or identical implementation.
- Bank CSV exports are configurable and lack an established common Swiss column dictionary `[E: bank documentation]`; parser coverage and field completeness remain empirical gates `[U]`.

### 2.3 Vendor & SaaS spend waste is quantified and large
- Zylo's 2026 release says organizations leave **36% of licenses unused measured against industry-recommended utilization levels**, not that only 54% are actually used `[E: Zylo, 2026-01-29]`. It is vendor-controlled enterprise data, not Swiss SME evidence.
- The average SaaS portfolio carries **~7 duplicate subscriptions** `[E: Zylo via stackstoneadvisory 2026]`; first-time audits of SME stacks find **20–35% of spend wasted** `[E: Beancount, "The Quiet SaaS Leak," Aug 2026]`.
- `[A1]` A 10–50 FTE Swiss SME spends CHF 80k–400k/yr on recurring indirect vendor spend (SaaS, telecom, insurance, energy, logistics, leasing, marketing tools). At a conservative 2–5% leakage rate that is **CHF 2k–20k/yr recoverable per firm** — the value equation that makes CHF 79–149/mo trivially rational (Finance Expert's ≥10× rule, R1).

### 2.4 The 2026 vendor-side repricing asymmetry (why the leak re-opens every year)
- SaaS vendors increasingly run **annual/algorithmic price increases and seat-true-up mechanics** while Swiss SME contracts carry **silent auto-renewal (stillschweigende Verlängerung) clauses with tight *Kündigungsfristen*** `[A2: synthesis of Zylo/Procr SaaS-pricing findings + standard Swiss B2B contract practice; not a single-statistic claim]`.
- Consequence: the leakage re-creates itself after every cleanup — which is precisely the retention mechanic (Finance Expert charter test #5, "re-earn the fee every month"). Flusswächter's renewal radar (45-day pre-deadline push, mobile capture of renewal notices) operationalizes this: **the vendor reprices automatically; the SME's counter-move is automated for CHF 79–149/mo.**

### 2.5 Why the demand curve steepens in 2026–2027
- AI-native procurement/pricing on the **vendor side** (dynamic quotes, seat audits) vs. Excel + memory on the **SME side** — a widening asymmetry `[A3]`.
- The ingestion substrate is commoditized (§4), meaning the *cost of serving* is falling faster than the *size of the leak* — the window where a solo operator can build the benchmark corpus before platform players bother is 18–36 months `[A4]`.

---

## 3. Bottom-up TAM / SAM / SOM (explicit formulas)

### 3.1 Swiss beachhead

| Step | Formula | Result | Status |
|---|---|---|---|
| CH SME universe | BFS STATENT 2024: 631,801 enterprises / 629,975 KMU | 629,975 | `[E: BFS]` |
| Addressable band | Firms 5–100 FTE with ≥CHF 50k/yr recurring indirect spend (≈ 20–25% of the ~122,700 5–100-FTE firms `[E]`) | **≈ 120k–125k firms** | `[A5]` |
| Realistic annual WTP | CHF 79–149/mo × 12 = CHF 948–1,788/yr; assume 35% take the CHF 79 tier, 25% the CHF 149 tier, 40% non-buyers | blended paid ARPU ≈ **CHF 1,100/yr** | `[A6]` |
| **TAM (CH, theoretical)** | ~122,700 firms (5–100 FTE `[E]`) × CHF 1,100 blended | **≈ CHF 135M/yr** | `[A]` |
| **SAM (CH, self-serve-ready)** | Firms whose finance owner would self-serve a read-only audit without a sales call (≈ 15–20% of band) | **≈ 18k–25k firms → CHF 20–27M/yr** | `[A7]` |
| Fiduciary multiplier | ≈12,800 NOGA-6920 firms `[E]` (association-reachable ≈ 5,100 `[E]`) × avg 8–15 mandates each `[A]` | up to **40k–190k client relationships** one channel away | `[A8]` |
| **Y3 SOM — base case (P50)** | ~150 direct SMEs × CHF 105 blended/mo `[A9: 60/40 mix of CHF 79/149]` + ~18 fiduciary mandates × CHF 249/mo | **≈ CHF 245k ARR** (≈ CHF 160–220k solo net at 90–93% gross margin `[E: CONSENSUS_DECISION §3]`) | `[A9]` |
| **Y3 SOM — upside (benchmark panel scaled)** | 300–500 direct SMEs + 50–80 fiduciary mandates + anonymized benchmark data products (category price reports at CHF 290–590 one-off) | **CHF 460k–830k ARR** | `[A10]` |
| **P25 downside** | Trust-gate slows conversion; 80–100 direct + 10 fiduciary | CHF 120k–150k ARR | `[A]` |

### 3.2 DACH Expansion — Deferred
- Previous German/Austrian market-size and universal-standard claims are `[U]`; no current expansion case is validated.
- ISO 20022 alignment does not establish identical bank implementations, vendor data, legal content, or zero-change expansion.
- Each country requires separate parser, taxonomy, privacy, and demand validation `[A]`.

### 3.3 Trust and Demand Are Both Unproven
Late-payment figures `[U]`, Zylo’s 36% recommended-utilization metric `[E]`, and Sparquai’s displayed prices `[E]` do not establish Swiss SME willingness to pay. False positives are a material trust risk `[A]`; the current gate is a small paid pilot with measured precision and renewal, not a claimed market-access solution.

---

## 4. Historical Competitive Matrix — Targeted Source Corrections

Legend: ✅ = yes · ⚠️ = partial/limited · ❌ = no. Columns: **(1)** Migration required to adopt, **(2)** `camt.053` native ingestion, **(3)** Forensic duplicate/creep audit of *historical* statements, **(4)** Cross-SME anonymized Swiss vendor price benchmarks, **(5)** Fiduciary white-label/multi-mandate, **(6)** Verified public pricing.

| Competitor | (1) Migration | (2) camt native | (3) Forensic audit | (4) CH benchmarks | (5) Fiduciary WL | (6) Verified pricing |
|---|---|---|---|---|---|---|
| **Flusswächter** | ❌ none (file upload) | ✅ | ✅ core | ✅ **proprietary corpus** | ✅ CHF 249/mo | CHF 79 / 149 / 249 per mo |
| **Zylo** | enterprise SaaS workflow | not established | unused-license/redundancy workflows | ✅ pricing benchmarks informed by $100B+ processed spend | not established | enterprise; narrow Swiss SME gap `[U]` |
| **Pleo** (DK) | ✅ corporate cards + receipt flow | ⚠️ bank feeds | ⚠️ expense-level only | ❌ | ❌ | £8–18/user/mo `[E: pleo.io]` |
| **Moss** (DE) | ✅ cards + modules | ⚠️ | ⚠️ | ❌ | ❌ | free ≤3 users; quote above `[E: getmoss.com]` |
| **Payhawk** (UK/BG) | ✅ cards + AP | ⚠️ | ⚠️ 2/3-way match | ❌ | ❌ | £149/mo Growth; AI agents $299+ `[E: payhawk.com]` |
| **Spendesk** (FR) | ✅ cards + AP | ⚠️ | ⚠️ duplicate detection | ❌ | ❌ | quote-only `[E: spendesk.com]` |
| **Perk Spend (ex-Yokoy, Zürich-founded)** | ✅ enterprise card programme | ⚠️ | ⚠️ AI validation | ❌ | ❌ | $9–13/user/mo `[E: perk.com]` |
| **Soldo** (UK/IT) | ✅ budget wallets | ⚠️ | ❌ | ❌ | ❌ | from £27/mo `[E: soldo.com]` |
| **bexio** | ✅ full ERP adoption | ✅ (banking module) | ❌ | ❌ | ⚠️ Treuhandpakete CHF 10–19/client/mo `[E: treuflow.ch]` | from CHF 35/mo `[E: bexio.com]` |
| **AbaNinja / Abacus** | ✅ ERP ecosystem | ✅ | ❌ | ❌ | ⚠️ AbaPlato portal CHF 1–9/client/mo; AI CHF 0.05/box `[E: treuflow.ch]` | AbaPlato CHF 78/user/mo `[E: treuflow.ch]` |
| **Accounty (SEBONA Treuhand)** | ⚠️ booking workflow `[U]` | `[U]` | `[U]` | `[U]` | `[U]` | Claimed CHF 29/mo all modules `[U: direct site HTTP 403]` |
| **norman.finance** | ⚠️ solo/SME bookkeeping | ✅ KI-Belegerkennung | ❌ | ❌ | ❌ | CHF 9/mo Pro (Einzelfirma) `[E: norman.finance comparison]` |
| **Numezis** (Geneva-hosted) | ✅ admin-agent platform | ✅ camt.053/054 + read-only bLink | ⚠️ reconciliation, not forensic statement audit established | ❌ Swiss peer benchmarks not established | ⚠️ "Fiduciaries" solution page | CHF 0 / 99 / 399 / 1'999 per company/month incl. VAT `[E: banking hero and pricing headings]` |
| **Fiduza** (Zürich, founded 2026) | ⚠️ works *with* existing books (Banana, bexio, Crésus, Topal, Winbiz…) | ✅ bank reconciliation + statement ingest | ❌ (booking prep, not forensic) | ❌ | ⚠️ Kundenportal für Treuhänder | CHF 49/mo first company + CHF 15/each; CHF 0.25/booking credits; DE/FR/IT/EN; MCP server for ChatGPT/Claude `[E: fiduza.com]` |
| **Scyron.ai** | — fiduciary/AI accounting automation | — | — | ❌ | — | `[E via R3 docket; public pricing not re-verified in MA searches — flag]` |
| **LumaBill** | ⚠️ | ✅ CAMT.053/CSV import + reconciliation | ❌ forensic audit not established | ❌ Swiss peer corpus not established | ⚠️ | Default annual display CHF 7.50/15.83/24.17 per month = CHF 90/190/290 annually `[E: “Bank & Revolut” and plan cards]` |
| **Axolot** | ⚠️ | ✅ `camt.053` categorization, 30+ CH banks | ❌ | ❌ | ❌ | `[E: axolot.ch — IT R3 §F5d]` |
| **Phacet** | ⚠️ CFO/KMU AI agents over card+bank data | ✅ | ⚠️ duplicate/subscription detection agents (5–15% savings claim) | ❌ | ❌ | `[E: phacetlabs.com — IT R3 §F5e]` |
| **Saldora** | banking infra | ✅ `camt.053/054`, pain.001, SIX-validated | ❌ | ❌ | ❌ | `[E: saldora.ch — IT R3 §F5c]` |
| **Aboscan** (consumer) | ❌ | ✅ camt/CSV/PDF/screenshots | ⚠️ subscription finder only | ❌ | ❌ | €24.99 one-off `[E: aboscan.app — IT R3 §F5f]` |
| **Sparquai** (CH) | ❌ files + phone call | ⚠️ manual submission | ✅ Abo- & Ausgabenregister, KI + human check | ❌ | ❌ | **CHF 290 / 590 / 890 per month**, call-based, no self-serve, min 3-month `[E: sparquai.site]` |
| **Klyrenta** (CH) | ❌ pre-*payment* checker | ❌ page-based PDF upload | ⚠️ duplicate supplier invoices, changed-IBAN/fraud checks pre-payment | ❌ found | ✅ fiduciary receipt inbox CHF 79/149/299 per month for 10/20/60 client folders; white-label depth `[U]` | Invoice plans CHF 39/mo (200 pages), CHF 129/mo (1,000) `[E: pricing headings]` |
| **Kostenradar** (DE, self-hosted) | ⚠️ | — | ⚠️ | ❌ (DE scope) | ❌ | `[E via R3 docket; DE market only]` |
| **ki-blick.ch** (CH consultancy) | service, not SaaS | — | ⚠️ AI invoice-audit service | ❌ | ❌ | benchmark CHF 50–200/mo `[E: ki-blick.ch]` |

### Observed Whitespace — Not Proof of Absence
The reviewed sample shows a **narrower** whitespace than the panel claimed. Zylo advertises pricing benchmarks; Klyrenta publishes fiduciary plans; Phacet, Aboscan, Klyrenta, and Sparquai overlap detection workflows. A narrow anonymous longitudinal Swiss SME benchmark gap remains `[U]`, not a proven empty field. Sparquai's prices indicate commercial activity, not willingness to pay or realized savings. See [VALIDATION_REPORT.md §2.1](VALIDATION_REPORT.md#21-market-and-commercial-claims) for records M1–M14 and exact locators.

---

## 5. Search intent, organic channels & the fiduciary multiplier

### 5.1 Keyword clusters (DE / FR / IT)
- **DE (primary):** "Doppelzahlungen finden", "doppelt bezahlte Rechnungen", "Abos kündigen Firma", "SaaS Kosten senken KMU", "Ausgaben prüfen KMU", "Kostenleak", "Vertragsfristen verpassen", "Kündigungsfrist Software". Modest volume but **high intent and zero incumbent content dominance** `[A12: volume estimates pending SEO-tool check in TECHNICAL_ARCHITECTURE.md §GTM]`.
- **FR (Romandie):** "vérifier ses abonnements entreprise", "dédoublonner les factures", "coûts récurrents PME" — structurally unserved by German-first competitors `[A13]`.
- **IT (Ticino):** "verificare abbonamenti azienda", "costi ricorrenti PMI" — same pattern `[A13]`.
- **Free-tool funnel `[A]`:** Aboscan advertises CSV/PDF/CAMT/MT940/screenshot import `[E: homepage]`; actual demand, conversion, and current pricing are `[U]`.

**Comparative-publication boundary:** no public index or `k ≥ 200` rule is approved. Any later comparison needs objective, verifiable, like-for-like methodology, neutral phrasing, and qualified UWG review. Any `k` threshold is an internal coverage/privacy risk control, **not a statutory safe harbor**. The former publication rule is historical `[U]`.

### 5.2 Historical Quarterly PR Engine — Superseded
- **"Swiss SME Telecom & SaaS Price Index"** — a quarterly, anonymized, n-disclosed benchmark report (e.g., "median Swiss GmbH pays CHF 74/mo for a 50/10 fibre line; 25th percentile CHF 49") is inherently press-quotable (NZZ/Blick/Inside-IT class outlets covered unclaimed-WHT "billions" angles the same way `[E: FI R1 E8 pattern]`) and is only publishable by whoever holds the corpus — i.e., us. Each issue is both PR and benchmark-tier lead gen `[A14]`.

### 5.3 Fiduciary multiplier dynamics
- Channel math `[A]`: CHF 249/mo across 15 mandates equals CHF 16.60 per mandate before COGS and support. Resale margin, referral behavior, corpus growth, and white-label demand are `[U]`; Klyrenta already publishes fiduciary plans `[E]`.
- Current gate `[A]`: 5 paid fiduciary design partners covering 10–15 distinct SMEs. Benchmark reuse needs separate opt-in, distinct SME/mandate contributors deduplicated across fiduciaries, pre-aggregation per cell, and independent privacy/legal review `[U]`.

---

## 6. Market risks & defenses

| # | Risk | Class | Defense |
|---|---|---|---|
| R1 | **False-positive trust collapse** (one wrong accusation kills word-of-mouth) | Existential | `Verified match` only for deterministic evidence; `Probable match` requires corroboration; `Verify yourself` for the rest; every candidate cites source lines and human review. Small paid pilot gate `[A]`. |
| R2 | **bexio/Abacus ships a "cost check" feature** | High | Incumbent response and incentives are `[U]`; do not assume structural unwillingness. Defense hypothesis `[A]`: measured accuracy and fiduciary neutrality, not a claimed unbuildable corpus. |
| R3 | **Phacet/Sparquai-class entrant copies the audit** | Medium | Expected and survivable — audit is the hook, not the moat. The copyable layer is the feature; the non-copyable layer is 12–24 months of longitudinal Swiss price points `[A16]`. Speed-to-corpus is the real race. |
| R4 | **Benchmark cold-start** (no credibility below ~k=50 per vendor category) | Medium | Launch audit-only pilot `[A]`; benchmark remains deferred until distinct-contributor supply, comparability, and paid demand exist `[U]`. Publish explicit `n=` only from real data. |
| R5 | **revDSG/nFADP aggregation scrutiny** | Medium | Separate opt-in and minimization `[A]`; actual hosting, processors, retention, and resale flows are `[U]` and require documented security/legal review before any benchmark tier ships. |
| R6 | **SME churn after first "aha"** (cleanup done → why pay?) | Medium | Monthly re-earn design: renewal radar (45-day Kündigungsfrist pushes), price-drift alerts, and the benchmark tier that re-benchmarks every quarter. Finance models 1.5–2% monthly churn only if the monthly report stays decision-relevant `[A18]`. |
| R7 | **Card-suite giants (Pleo/Moss/Payhawk) add forensic audit** | Low–Med | Their economics are per-card/transaction — they monetize spend *flow*, not spend *truth*; benchmark corpus is outside their roadmap incentives `[A19]`. |

---

## 7. Canonical alignment
- Pricing: **CHF 79/mo** (Leak Audit + Renewal Radar) · **CHF 149/mo** (+ Peer Price-Benchmark Intelligence) · **CHF 249/mo** Fiduciary White-Label (≤15 mandates). Gross margin ~90–93% `[E: CONSENSUS_DECISION §3]`.
- Year-3: **P50 base case ≈ CHF 245k ARR** (solo net CHF 160–220k at ~3 hrs/wk steady-state `[E: CONSENSUS_DECISION §3/§4]`); **benchmark-scaled upside CHF 460–830k ARR** `[A10]`; P25 ≈ CHF 120–150k.
- Anti-collision: no human negotiation or funds custody is proposed; regulatory characterization requires qualified review `[A/U]`.

---

## 8. Sibling documents (this repository)
Full dossier at [`github.com/kvasir-inc/flusswaechter`](https://github.com/kvasir-inc/flusswaechter):
- [`README.md`](README.md) — product overview & quick facts
- [`BUSINESS_PLAN.md`](BUSINESS_PLAN.md) — GTM sequencing & fiduciary pilot design
- [`VALUE_PROPOSITION.md`](VALUE_PROPOSITION.md) — persona value math & finding taxonomy
- [`TECHNICAL_ARCHITECTURE.md`](TECHNICAL_ARCHITECTURE.md) — deterministic core, agent fleet, revDSG posture
- [`FINANCIAL_MODEL.md`](FINANCIAL_MODEL.md) — P50/P25 cashflow, churn & margin model (source of the canonical Y3 numbers)
- [`WARGAMING_CONSENSUS.md`](WARGAMING_CONSENSUS.md) — 3-round adversarial history, kill evidence & 5/5 sign-off

*(Historical Round-5 claim `[U]`: the inline `round5_market_analyst.md` artifact is unavailable; no current portfolio conclusion is made.)*
