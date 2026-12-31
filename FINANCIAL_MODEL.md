# Flusswächter — FINANCIAL_MODEL.md

> **Validation status (2026-12-31):** Pre-launch scenario arithmetic, not a validated forecast. See [VALIDATION_REPORT.md](VALIDATION_REPORT.md) and [MADR-0001](docs/adr/0001-gated-audit-first-pilot.md). All commercial inputs are `[A]` assumptions; founder net income is not modeled. The canonical baseline below supersedes the historical model that follows it.
**Repo:** `kvasir-inc/flusswaechter` · **Status:** Pre-launch scenario arithmetic, not a validated forecast · **Date:** 2026-12-31
**Companion documents:** [VALIDATION_REPORT.md](VALIDATION_REPORT.md), [MADR-0001](docs/adr/0001-gated-audit-first-pilot.md), `README.md`, `BUSINESS_PLAN.md`, `VALUE_PROPOSITION.md`, `MARKET_POTENTIAL.md`, `TECHNICAL_ARCHITECTURE.md`, `WARGAMING_CONSENSUS.md`
**Tagging:** `[E]` = independently checked external evidence · `[A]` = planning assumption · `[U]` = unverified · `[C]` = contradicted. Derived arithmetic does not validate inputs.

---

## Canonical Validation Baseline (Supersedes Historical Model Below)

A **paying account** is one direct SME or fiduciary office subscription; a **client mandate** belongs to a fiduciary account. All inputs are `[A]`; derived arithmetic does not validate them.

| Input | Y1 P50 | Y2 P50 | Y3 P50 | Y1 P25 | Y2 P25 | Y3 P25 |
|---|---:|---:|---:|---:|---:|---:|
| Audit / Pro / Fiduciary mix | 75/15/10% | 60/30/10% | 55/35/10% | 80/10/10% | 80/10/10% | 80/10/10% |
| Monthly list price: Audit / Pro / Fiduciary (CHF) `[A]` | 79 / 149 / 249 | 79 / 149 / 249 | 79 / 149 / 249 | 79 / 149 / 249 | 79 / 149 / 249 | 79 / 149 / 249 |
| Annual list price: Audit / Pro / Fiduciary (CHF) `[A]` | 790 / 1,490 / 2,490 | 790 / 1,490 / 2,490 | 790 / 1,490 / 2,490 | 790 / 1,490 / 2,490 | 790 / 1,490 / 2,490 | 790 / 1,490 / 2,490 |
| Technical COGS per account-month: Audit / Pro / Fiduciary (CHF) `[A]` | 3.65 / 4.75 / 9.90 | 3.65 / 4.75 / 9.90 | 3.65 / 4.75 / 9.90 | 3.65 / 4.75 / 9.90 | 3.65 / 4.75 / 9.90 | 3.65 / 4.75 / 9.90 |
| Fiduciary included mandates / extra-mandate monthly price `[A]` | 15 / CHF 12 | 15 / CHF 12 | 15 / CHF 12 | 15 / CHF 12 | 15 / CHF 12 | 15 / CHF 12 |
| Fiduciary COGS per client mandate `[U]` | Measure in pilot | Measure in pilot | Measure in pilot | Measure in pilot | Measure in pilot | Measure in pilot |
| Payment fee per transaction `[A]` | 5% + CHF 0.40 | 5% + CHF 0.40 | 5% + CHF 0.40 | 5% + CHF 0.40 | 5% + CHF 0.40 | 5% + CHF 0.40 |
| Channel CAC inputs: fiduciary / SEO / funnel (CHF) `[A]` | 45–65 / 70–120 / 25–60 | 45–65 / 70–120 / 25–60 | 45–65 / 70–120 / 25–60 | 45–65 / 70–120 / 25–60 | 45–65 / 70–120 / 25–60 | 45–65 / 70–120 / 25–60 |
| Channel weights: fiduciary / SEO / funnel `[A]` | 45% / 35% / 20% | 45% / 35% / 20% | 45% / 35% / 20% | 45% / 35% / 20% | 45% / 35% / 20% | 45% / 35% / 20% |
| Break-even contribution assumption (CHF/account-month) `[A]` | 110 | 110 | 110 | 110 | 110 | 110 |
| Annual-billing share | 40% | 50% | 60% | 25% | 35% | 45% |
| Account-months | 427.5 | 1,341 | 1,941 | 240 | 640 | 1,020 |
| Exit accounts | 85 | 135 | 193 | 50 | 78 | 92 |
| Fixed overhead (CHF) | 12,000 | 14,000 | 15,500 | 12,000 | 13,000 | 13,000 |
| Annual churn | 24% | 18% | 16% | 28% | 28% | 28% |

**Input sources and formulas:** prices are tier hypotheses `[A]`; technical COGS values are unvalidated `[A]` and fiduciary COGS must be measured per client mandate `[U]`; payment fee is `5% + CHF 0.40` `[A]` subject to provider/tax review; channel-weighted CAC is `45% × 45–65 + 35% × 70–120 + 20% × 25–60` = CHF 49.75–83.25 `[A]`; break-even is `fixed overhead ÷ (110 × 12)` = 9.09–11.74 accounts, rounded up to 10–12 `[A]`.

| Derived output | Y1 P50 | Y2 P50 | Y3 P50 | Y1 P25 | Y2 P25 | Y3 P25 |
|---|---:|---:|---:|---:|---:|---:|
| List ARPU (CHF/month) | 106.50 | 117.00 | 120.50 | 103.00 | 103.00 | 103.00 |
| Net ARPU after discount | 99.40 | 107.25 | 108.45 | 98.71 | 96.99 | 95.28 |
| Recognized revenue (CHF) | 42,493.50 | 143,822.25 | 210,501.45 | 23,690.00 | 62,074.67 | 97,180.50 |
| Exit MRR (CHF) | 8,449.00 | 14,478.75 | 20,930.85 | 4,935.42 | 7,565.35 | 8,765.30 |
| Blended gross margin | 90.28% | 90.50% | 90.54% | 90.25% | 90.20% | 90.15% |
| **Pre-tax scenario profit (CHF)** | **26,362.43** | **116,165.28** | **175,081.94** | **9,379.10** | **42,990.67** | **74,609.08** |

**Formulas:** `net ARPU = annual share × weighted annual-price/12 + (1 − annual share) × weighted monthly price`; `revenue = account-months × net ARPU`; `pre-tax = account-months × (net ARPU − billing-weighted COGS) − fixed overhead`. COGS assumes technical CHF 3.65/4.75/9.90 plus 5% + CHF 0.40 per transaction. Y3 margin is **90.80% monthly**, **90.33% annual**, and **90.54% blended**, not 91.8%. Fiduciary COGS must be measured per client mandate. Displayed values are rounded to cents; formulas use unrounded values.

**Other canonical corrections:** channel-weighted CAC is CHF 49.75–83.25 `[A]`; break-even is 10–12 accounts `[A]` at CHF 110 monthly contribution; itemized overhead is CHF 2,040/year, leaving CHF 13,460 of the Y3 assumption unitemized; LTV is withdrawn. Filtered TAM scenario is CHF 19.11M–23.89M using CHF 778.80 across all firms (payer-only ARPU CHF 1,298).

| Y3 sensitivity (mechanical, margin and overhead held constant) | Revenue (CHF) | Pre-tax scenario profit (CHF) |
|---|---:|---:|
| Base | 210,501.45 | 175,081.94 |
| ARPU −30% | 147,351.02 | 117,907.36 |
| ARPU +20% | 252,601.74 | 213,198.33 |
| Accounts −30% | 147,351.02 | 117,907.36 |
| Accounts +25% | 263,126.81 | 222,727.42 |

## Historical Model Below — Superseded

> The original model is retained only for audit history. Its ARPU, margin, LTV, net-income, and forecast claims are not canonical; use the baseline above and [VALIDATION_REPORT.md §4](VALIDATION_REPORT.md#4-financial-baseline-and-corrections).

## 1. Model Summary (Board View)

| Metric | Y1 | Y2 | Y3 (P50) | Y3 (P25 stress) |
|---|---:|---:|---:|---:|
| Exit MRR (CHF) | ~9,200 | ~15,900 | ~24,300 | ~10,300 |
| Revenue recognized (CHF) | 46,200 | 158,200 | 244,600 | 96,800 |
| Blended gross margin | 91.0% | 91.5% | 91.8% | 89.5% |
| Fixed overhead (CHF) | 12,000 | 14,000 | 15,500 | 13,000 |
| **Pre-tax founder profit (CHF)** | **~30,000** | **~130,000** | **~208,000** | **~73,500** |
| After mandatory AHV/IV/EO — selbständigerwerbend, sinkende Beitragsskala 5.371–10.0% of profit `[E: BSV / ahv-iv.ch Merkblatt 2.02, Stand 1.1.2026]` | ~28,280 | ~117,700 | **~187,200** | ~66,300 |
| Exit active accounts | 85 | 135 | 193 | 92 |
| Annual churn | ~24% | ~18% | ~16% | ~28% |
| Blended LTV:CAC | ~4.9x | ~6.5x | **~7.6x** | ~4.5x |
| Founder hours/week (steady-state) | 6–8 (build+launch) | 4–5 | **~3** | 5–6 |

Bootstrap capital requirement: **< CHF 4,000** total pre-revenue (§7). Zero debt, zero paid-acquisition budget, zero working-capital lockup (annual prepay option, §5).

---

## 2. Pricing Architecture & Competitive Anchoring

### 2.1 Tiers (locked per `WARGAMING_CONSENSUS.md` §3)

| Tier | Price | Billing | Scope |
|---|---|---|---|
| **Pre-Check (free)** | CHF 0 | n/a | Single-month statement upload (one `camt.053`/CSV or ≤10 invoice PDFs) → top-3 leak findings, count + CHF magnitude, no full report. Deliberate single-month cap: the free tier proves the audit engine works on *your* data but cannot substitute the subscription. |
| **SME Audit** | **CHF 79/mo** · **CHF 790/yr** (2 months free) | Monthly or annual | Full continuous audit: duplicate payments, silent renewal price-creep, zombie SaaS licenses, FX/PSP fee leakage, VAT coding anomalies; **Renewal Radar** (push alert 45 days before every vendor `Kündigungsfrist`); monthly CHF-denominated Leak Report; 1-click user-sent cancellation/renegotiation letter templates. Zero negotiators, zero custody. |
| **SME Benchmark Pro** | **CHF 149/mo** · **CHF 1,490/yr** | Monthly or annual | Everything in Audit **+ anonymized Swiss peer price-benchmarking** on every recurring vendor line (*"CHF 189/mo for vendor X vs. peer median CHF 134 across n=340 Swiss GmbHs"*, suppressed below `k ≥ 50` observations, explicit `n=` displayed), quarterly peer-percentile drift report, benchmark-aware renegotiation dossier export. |
| **Fiduciary White-Label** | **CHF 249/mo** · **CHF 2,490/yr** | Monthly or annual | Multi-mandate portal, up to **15 client mandates included**; **+ CHF 12/mo per additional mandate**; white-label PDF report branding; bulk statement ingestion; per-mandate leak summaries for the Treuhand's client meetings. |

### 2.2 Competitive anchoring `[E]`

| Competitor | Price | What they are | Flusswächter's wedge against them |
|---|---|---|---|
| **Sparquai** (CH) | **CHF 290/mo** (CHF 3,480/yr), human-assisted: "Wir rufen Sie an" — call-based register building `[E; sparquai.site, checked Dec 2026]` | Validates that Swiss SMEs pay ~CHF 3,500/yr for expense/subscription control *when a human calls them*. We sell the same outcome self-serve at 45–72% less, zero-touch — and our benchmark ledger is something no call-center model can build. |
| **Pleo / Payhawk / Spendesk** | **CHF 150–500+/mo** `[E; published plan pages, 2026]` | Spend management requires migrating the company to their corporate cards/ERP rails — a high-friction, IT-approved switch. We require **zero migration, zero card switch, zero bank credentials**: read-only file upload of statements the SME already receives. |
| **Accounty / bexio** | **CHF 29–65/mo** `[E; published pricing, 2026]` | Bookkeeping systems: they record what happened; they do not audit for leakage and have **no peer-price benchmark corpus** (they monetize their own bookkeeping worldview and will not benchmark their customers against each other). We sit on top of any of them. |
| **Kostenradar** (DE) | On-premise tool, DE market | No Swiss vendor benchmarking, no SaaS renewal radar, no fiduciary channel; self-hosted/local-only (CSV, CAMT, MT940, PDF), demo-led with no published self-serve pricing `[E; kostenradar.com, checked Dec 2026]`. |
| **Numezis** (CH, Geneva-hosted) | camt.052/053/054 + MT940 import and a **read-only bLink bank connection**; Bankabgleich/Autopilot reconciliation service (Platform ab CHF 99/company/mo) | Nearest structural threat on the ingestion/reconciliation layer; reconciliation-first worldview — no forensic leak audit, no cross-client peer benchmarks `[E; numezis.com + docs.numezis.com, checked Dec 2026]`. |

**Pricing logic `[A]`:** The Audit tier is priced at 3.3–9x the *expected monthly recovered amount* for a typical 5–50 FTE Swiss SME with CHF 80k–400k/yr recurring vendor spend and a 2–5% leakage rate (CHF 130–1,600/mo recoverable; see `VALUE_PROPOSITION.md`). The Benchmark Pro tier monetizes the data asset that appreciates with scale — the only feature class that cannot be prompt-engineered (R3 wargame finding). Annual billing = 2 months free (−16.7% discount) in exchange for cash-up-front and one Paddle transaction instead of twelve.

---

## 3. Per-Account COGS & Gross Margin (~91–94%)

### 3.1 Variable COGS per account per month (CHF)

| Component | SME Audit (79) | Benchmark Pro (149) | Fiduciary (249 + 12×extra mandates) |
|---|---:|---:|---:|
| Deterministic parsing/classification (regex, IBAN/hash matching, QR-reference logic — ~85–90% of detection runs here, zero marginal cost) | 0.20 | 0.20 | 0.60 |
| Multimodal LLM extraction — **only low-confidence subset** routed to LLM (~10–15% of lines; batch API, small-model first): ~400–600 bank lines/mo + 15–30 invoice PDF pages | 1.60 | 1.90 | 4.20 |
| LLM report narrative + finding explanations (1 monthly report + on-demand) | 0.90 | 1.20 | 2.40 |
| Benchmark computation (SQL over anonymized ledger — near-zero marginal) | — | 0.30 | 0.60 |
| Swiss-hosted DB + object storage (variable slice; see fixed below) | 0.70 | 0.90 | 1.60 |
| E-mail/push infrastructure (transactional) | 0.25 | 0.25 | 0.50 |
| **Subtotal technical COGS** | **3.65** | **4.75** | **9.90** |
| Paddle MoR fee: ~5% + **USD 0.50** (≈ CHF 0.40–0.45) per transaction, **absorbing global + Swiss VAT compliance/admin** `[E: paddle.com MSA §3.2(i) & pricing page, checked Dec 2026]`; annual B2B prepay could alternatively run over **Paddle Invoicing at 3.5%** (bank transfer) — upside not modeled | 4.45 (monthly) / 4.05 (annual-amortized) | 7.95 / 7.05 | 12.95 / 12.45 |
| **Total COGS** | **8.10 (monthly) / 7.70 (annual)** | **12.70 / 11.80** | **22.85 / 22.35** |
| **Gross margin** | **89.7–90.3%** | **91.5–92.1%** | **90.8%** |

- Fixed infrastructure (Swiss VPS/managed Postgres, CHF 60–150/mo; monitoring; domain) treated as fixed overhead in §7, not per-account COGS.
- **Blended margin: ~91.0% (Y1) → ~91.8% (Y3)** as annual-billing mix rises from ~40% to ~60% (one Paddle transaction per year beats twelve: −0.4pt fee drag) and Pro mix grows (higher fixed-fee amortization) `[A]`.
- **Deterministic-first architecture is a financial decision, not just an engineering one:** if LLM routing doubled (lazy engineering), technical COGS would ~2.3x and blended margin would fall to ~86–88% — this is kill-gate K4 (§9).

### 3.2 Net contribution margin per tier (monthly, P50 mix)

| Tier | Price | COGS | Contribution |
|---|---:|---:|---:|
| SME Audit | 79 | 7.90 | **71.10** |
| Benchmark Pro | 149 | 12.20 | **136.80** |
| Fiduciary (15 mandates) | 249 | 22.60 | **226.40** (+ CHF 12/extra mandate at ~85% contribution) |

---

## 4. CAC, Channel Mix & LTV:CAC (target >7x)

### 4.1 Channel economics

| Channel | Mechanics | CAC per *paying account* | Share of Y3 signups |
|---|---|---:|---:|
| **Fiduciary white-label (primary B2B2C multiplier)** | 1 Treuhand seat = 10–15 SME mandates; the fiduciary onboards their own clients (they already hold the bank statements and the trust relationship). Founder cost: 10–20 h pilot/onboarding support per fiduciary ≈ CHF 500–800 effective effort cost, spread over 12 mandates ≈ **CHF 45–65/mandate**. Optional **20% partner rev-share** on mandate revenue as an alternative to the CHF 249 seat for fiduciaries who prefer commission-only — only activated where a partner demonstrably drives >15 mandates. | **CHF 45–65** | ~45% |
| **SEO / programmatic content** | German-language long-tail cluster: "Doppelzahlungen finden", "Abos kündigen Firma", "Kosten senken KMU Schweiz", per-vendor renewal-deadline pages; quarterly "Swiss SME spend leak index" PR asset generated from anonymized ledger aggregates (k≥50 gate respected) | **CHF 70–120** (content production amortized over converting cohort) `[A]` | ~35% |
| **Free Leak-Check funnel** | Free single-month Pre-Check → in-product upgrade prompt priced against the user's *own detected leak CHF* ("Your findings suggest CHF 1,860/yr recoverable — Audit is CHF 948/yr") | **CHF 25–60** (highest-converting: value proven on the user's own data) | ~20% |

**Blended CAC: ~CHF 85–115 `[A]`.** No paid acquisition anywhere in the plan (mission hard constraint: no paid-ad death spiral).

### 4.2 LTV:CAC trajectory

| Phase | Annual churn | Implied avg lifetime | Margin-adjusted LTV (ARPU ~CHF 115–126) | LTV:CAC (blended CAC ~CHF 100) |
|---|---:|---:|---:|---:|
| Y1 (pre-benchmark) | ~24% `[A]` | 4.2 yr | ~CHF 440 | **~4.4–4.9x** |
| Y2 (benchmark tier live, M7+) | ~18% | 5.6 yr | ~CHF 590 | **~5.9–6.5x** |
| Y3 steady-state | ~16% | 6.3 yr | ~CHF 700–760 | **~7.0–7.6x ✅** |
| P25 stress | ~28% | 3.6 yr | ~CHF 400 | ~4.0–4.5x |

The benchmark tier is not an upsell line-item — **it is the churn mechanism**: the ledger appreciates the longer the client feeds it, so switching cost grows every month the client stays. This is the single structural difference between Flusswächter and every "one-and-done audit" competitor profile we killed in Rounds 2–3.

---

## 5. Cold-Start Sequencing Economics

### Phase 1 — Months 1–6: "Forensic Audit + Renewal Radar" (standalone ROI, no benchmark needed)
- The Audit tier must pay for itself **without** the benchmark ledger: duplicate payments, price-creep and zombie licenses are provable from the client's own documents alone (deterministic hash/IBAN/invoice matching → `Verified`/`Probable`/`Verify Yourself` grading, per consensus trust gate).
- Launch gate: **10-fiduciary vouching cohort** (consensus condition) — 10 Treuhänder run ≥3 client statements each before public marketing; their false-positive tolerance sets the `Probable` threshold calibration.
- Unit target by M6: ≥25 paying accounts, first fiduciary seat sold, gross margin ≥88% (guards against LLM-cost blowout).

### Phase 2 — Months 7–12: Benchmark Ledger unlock (`k ≥ 50`)
- With ~85 accounts × ~12 months × ~20 recurring vendors each, the ledger crosses the `k ≥ 50` suppression threshold for the ~15–25 most common Swiss SME vendor categories (telecom, insurance, energy, SaaS, logistics) around **M7–M9** `[A]`.
- Benchmark Pro becomes sellable; existing Audit accounts get a **free 60-day Pro preview** computed on their own vendor lines — the preview *is* the upgrade CTA.
- Modeled effect: Pro mix 15% → 35% of direct accounts by Y3; annual churn **24% → 16%** (§4.2); upgrade revenue requires zero incremental CAC.
- Phase 3 (Y2–Y3): fiduciary channel compounding (45% of new accounts); Romandie/Ticino FR/IT localization via the agent fleet (content + UI, not new code paths).

---

## 6. 36-Month P50 Base Case & P25 Stress-Test

### 6.1 P50 subscriber build (active paying accounts, end of quarter)

| | Q1 | Q2 | Q3 | Q4 | Exit MRR |
|---|---:|---:|---:|---:|---:|
| **Y1** | 10 | 32 | 58 | 85 | ~CHF 9,200 |
| **Y2** | 100 | 113 | 124 | 135 | ~CHF 15,900 |
| **Y3** | 147 | 160 | 176 | 193 | ~CHF 24,300 |

- Mix shift: Y1 ≈ 75% Audit / 15% Pro / 10% Fiduciary → Y3 ≈ 55% / 35% / 10%. Blended ARPU: Y1 CHF 108 → Y2 CHF 118 → Y3 CHF 126 `[A]`.
- Growth mechanics: Y1 = funnel + first fiduciary cohort; Y2 = benchmark unlock + fiduciary compounding (net adds slowed deliberately to protect solo ops capacity — see hours/wk row, §1); Y3 = FR/IT expansion + benchmark-led renewals.

### 6.2 P50 P&L (CHF)

| | Y1 | Y2 | Y3 |
|---|---:|---:|---:|
| Revenue recognized (Σ quarterly avg-active × blended ARPU × 3) | 46,200 | 158,200 | 244,600 |
| Variable COGS (incl. Paddle MoR) | 4,160 | 13,420 | 20,060 |
| **Gross profit** | 42,040 | 144,780 | **224,540** |
| Fixed overhead (§7) | 12,000 | 14,000 | 15,500 |
| **Pre-tax founder profit (Einzelfirma)** | **30,040** | **130,780** | **~208,000** |
| Mandatory social contributions AHV/IV/EO — selbständigerwerbend: **sinkende Beitragsskala 5.371–10.0% of profit** (max 10.0% above CHF ~60,500 profit; min. contribution CHF 530; ALV voluntary — excluded; BVV pillar-2 voluntary — excluded) `[E: BSV / ahv-iv.ch Merkblatt 2.02, Stand 1.1.2026]` | ~1,760 | ~13,080 | **~20,800** |
| **Founder net income (before personal income tax, canton-dependent)** | **~28,280** | **~117,700** | **~187,200** |

**Cash-flow note:** ~55% of accounts on annual prepay by Y3 → cash arrives before service (negative working capital); worst-month cash position stays positive from M4 onward `[A; modeled]`.

### 6.3 P25 stress-test (everything that can go slower, does)
- Fiduciary channel delayed 2 quarters (only 3 fiduciary seats by Y2); benchmark `k ≥ 50` unlock slips to M15; funnel traffic −50% (SEO slower); churn stays ~28% (benchmark adoption <10%).
- Build: Y1 exit 50 → Y2 exit 78 → Y3 exit 92; blended ARPU CHF 108–112.

| | Y1 | Y2 | Y3 |
|---|---:|---:|---:|
| Revenue | 24,000 | 62,000 | 96,800 |
| Gross profit (89.5%) | 21,400 | 55,200 | 86,700 |
| Fixed overhead | 12,000 | 13,000 | 13,000 |
| **Pre-tax founder profit** | ~9,400 | ~42,200 | ~73,700 |
| **Founder net income (after AHV/IV/EO at the BSV sliding scale)** | **~8,870** | **~39,260** | **~66,330** |

Even P25 covers a lean Swiss solo living cost from Y2 onward — the downside case is a modest income, not a death spiral.

### 6.4 Sensitivity table (Y3 founder net income, CHF)

| Lever → | −30% ARPU | Base | +20% ARPU |
|---|---:|---:|---:|
| Accounts −30% (P25 build) | 52,000 | 73,500 | 88,000 |
| **Accounts P50** | **145,000** | **205,000** | **245,000** |
| Accounts +25% | 195,000 | 258,000 | 305,000 |
| Gross margin −4pts (LLM cost blowout) | — | 175,000 | 208,000 |
| Churn +8pts annual (no benchmark retention effect) | — | 152,000 | 182,000 |

Dominant sensitivities, in order: (1) benchmark-tier adoption (drives both ARPU and churn), (2) fiduciary channel velocity, (3) LLM cost discipline, (4) ARPU. *(Basis note: the table is anchored on the pre-tax P50 of CHF 208k; after the corrected BSV self-employed AHV/IV/EO scale the post-AHV base is ≈ CHF 187k — relative sensitivities unchanged.)*

---

## 7. Bootstrap Capital & Fixed Overhead (<CHF 4,000 initial)

| One-time / setup | CHF |
|---|---:|
| Domain + DNS (3 yr) | 45 |
| Swiss VPS/hosting deposit + first 3 months (Metanet/Nine class) | 250 |
| Design/brand assets (AI-assisted, self-made) | 400 |
| Legal consult (ToS, revDSG aggregation firewall, disclaimer review) | 900 |
| Accounting setup + first-year software (Banana CHF 89 `[E; vendor pricing]`) | 250 |
| LLM API development credits (build phase) | 1,200 |
| Contingency | 900 |
| **Total bootstrap** | **~3,945** |

| Recurring fixed overhead (monthly avg) | CHF/mo |
|---|---:|
| Swiss hosting + DB + backups (scales to ~CHF 150/mo by Y3) | 90 |
| Tooling (monitoring, e-mail, error tracking) | 40 |
| Accounting/tax filing amortized | 40 |
| **Fixed overhead total** | **~170/mo → ~CHF 15,500/yr by Y3** (incl. annual software/licenses/audit) |

---

## 8. Legal-Tax Framing: Einzelfirma → GmbH `[A]`
- **Y1–Y2: Einzelfirma.** Business profit flows to personal income tax; mandatory AHV/IV/EO self-employed contributions ≈ 6.4% of net profit within the CHF 9,800–90,800 band, reduced marginal rate above (model: CHF 9,200 at Y3 P50) `[A; SVA/ESTV parameters]`. No VAT registration required below CHF 100,000 turnover — and irrelevant once crossed, because **Paddle as Merchant of Record carries the VAT compliance** for the SaaS sales.
- **Y2/Y3 trigger to GmbH:** at sustained profit > CHF 150k/yr or before hiring/contracting, convert (GmbH capital CHF 20k; effective cantonal corporate tax ~11–19%; salary/dividend split optimization with the fiduciary). Modeled as a Y3 option, not a requirement; conversion costs ~CHF 3–5k (outside bootstrap).
- Liability posture: read-only analytics, no custody, no negotiation on client's behalf → no licensing perimeter (see `BUSINESS_PLAN.md` §Regulatory).

---

## 9. Financial Kill Gates (pre-committed, quarterly review)

| Gate | Threshold | Consequence |
|---|---|---|
| **K1 — Demand** | <20 paying accounts by M6 | Stop; re-position wedge or fold audit engine into a partner product (do not burn Y2 on a dead funnel) |
| **K2 — Fiduciary channel** | <5 fiduciary seats signed by M9 | Kill white-label tier; pivot to pure direct; if direct CAC >CHF 200 for 2 quarters, kill |
| **K3 — Benchmark thesis** | Benchmark tier adoption <15% of direct accounts by M15 | Ledger thesis falsified → revert to pure Audit pricing (CHF 59/mo) and accept lower ceiling, or kill if churn >28% persists |
| **K4 — Margin integrity** | Blended gross margin <85% for 2 consecutive quarters | Re-engineer LLM routing (more deterministic share); if unreachable, kill (the model's 7x LTV:CAC collapses below ~84%) |
| **K5 — Retention** | Annual churn >30% post-M15 | The "appreciating asset" thesis failed; kill rather than run a leak-of-the-month content business |
| **K6 — Time discipline** | Steady-state >6 hrs/wk for 2 consecutive months | Cut fiduciary onboarding scope or pause new-channel work — passivity is a mission constraint, not a preference |

---

## 10. Cross-Links to Sibling Documents
- [`README.md`](README.md) — product overview & positioning
- [`BUSINESS_PLAN.md`](BUSINESS_PLAN.md) — go-to-market, roadmap, legal perimeter (FINMA-clean analytics; Paddle MoR VAT)
- [`VALUE_PROPOSITION.md`](VALUE_PROPOSITION.md) — the CHF 10x value math & false-positive trust grading
- [`MARKET_POTENTIAL.md`](MARKET_POTENTIAL.md) — TAM/SAM/SOM & competitor teardowns (Sparquai, Pleo/Payhawk/Spendesk, Accounty/bexio, Numezis)
- [`TECHNICAL_ARCHITECTURE.md`](TECHNICAL_ARCHITECTURE.md) — deterministic-first pipeline, `k ≥ 50` suppression, revDSG firewall
- [`WARGAMING_CONSENSUS.md`](WARGAMING_CONSENSUS.md) — full 3-round elimination record & locked consensus spec
- **Portfolio note:** the sibling repo [`kvasir-inc/nebenkost`](https://github.com/kvasir-inc/nebenkost) was **archived as Kill #14** in the Round-5 primary-source post-audit (secondary-source contamination; see `round5_market_analyst.md`); the combined-portfolio projections are withdrawn. Flusswächter is the portfolio's sole active product pending the Round-5B Slot-#2 decision.
