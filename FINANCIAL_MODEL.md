# Flusswächter — Financial Model

**Status:** Pre-launch scenario arithmetic, not a validated forecast · **Date:** 2026-12-31
**Canonical evidence and corrections:** [VALIDATION_REPORT.md](VALIDATION_REPORT.md)

> **Decision-use limitation:** No paying customers, measured churn, realized savings, or production COGS exist. All commercial inputs below are **[A] planning assumptions**. Derived arithmetic is reproducible but does not validate the inputs. Net income, LTV, and the former 90–93% blended-margin claim are not used for the continue/pivot/stop decision.

## 1. Pricing Hypotheses

| Tier | Monthly | Annual | Scope hypothesis |
|---|---:|---:|---|
| Pre-Check | CHF 0 | — | One statement; top candidate findings only |
| SME Audit | CHF 79 | CHF 790 | Manual statement audit and source-cited candidate findings |
| SME Benchmark Pro | CHF 149 | CHF 1,490 | Only after benchmark data, privacy, and willingness-to-pay gates pass |
| Fiduciary White-Label | CHF 249 | CHF 2,490 | Up to 15 client mandates; per-mandate COGS must be measured |

Prices are **[A]**, not validated willingness-to-pay evidence. Annual billing gives two months free.

## 2. Canonical Assumptions

A **paying account** means one direct SME subscription or one fiduciary office subscription. A **client mandate** is a client inside a fiduciary account; the two units must not be mixed.

| Input | Y1 | Y2 | Y3 P50 | Status |
|---|---:|---:|---:|---|
| Quarter-end accounts | 10 / 32 / 58 / 85 | 100 / 113 / 124 / 135 | 147 / 160 / 176 / 193 | [A] |
| Audit / Pro / Fiduciary mix | 75% / 15% / 10% | 60% / 30% / 10% | 55% / 35% / 10% | [A] |
| Derived monthly ARPU | CHF 106.50 | CHF 117.00 | CHF 120.50 | Derived from mix |
| Gross-margin assumption | 91.0% | 91.5% | 91.8% | [A]; unmeasured |
| Fixed-overhead assumption | CHF 12,000 | CHF 14,000 | CHF 15,500 | [A]; itemization incomplete (§5) |
| Annual-churn assumption | 24% | 18% | 16% | [A]; no cohort data |

ARPU formula: `Audit share × 79 + Pro share × 149 + Fiduciary share × 249`.

The Y2 mix is made explicit to remove the former unexplained CHF 118 ARPU. No additional revenue source is assumed.

## 3. Reproducible Revenue and Pre-Tax Scenario

For each quarter, average active accounts are `(opening accounts + ending accounts) / 2`. Revenue is:

`Σ quarterly average accounts × 3 months × monthly ARPU`.

Pre-tax scenario profit is `revenue × gross-margin assumption − fixed-overhead assumption`. It is **not** founder net income and excludes a verified tax/social-contribution calculation.

| Derived output | Y1 | Y2 | Y3 P50 |
|---|---:|---:|---:|
| Account-months | 427.5 | 1,341 | 1,941 |
| Recognized revenue | CHF 45,528.75 | CHF 156,897.00 | CHF 233,890.50 |
| Exit MRR | CHF 9,052.50 | CHF 15,795.00 | CHF 23,256.50 |
| Exit annualized run-rate | CHF 108,630 | CHF 189,540 | CHF 279,078 |
| Pre-tax scenario profit | CHF 29,431.16 | CHF 129,560.76 | CHF 199,211.48 |

Recognized revenue and exit annualized run-rate are different measures; neither is ARR evidence without customers.

The separate P25 stress arithmetic retains its original **[A]** inputs: CHF 96,800 revenue, 89.5% margin, CHF 13,000 overhead, 92 exit accounts, and CHF 10,300 exit MRR. It derives CHF 73,636 pre-tax scenario profit. It is not directly comparable until its account build and account definition are documented.

## 4. Market-Arithmetic Corrections

The former TAM used the wrong payer ARPU and spend-filter result. The corrected mechanical scenario is:

| Step | Formula | Derived result |
|---|---|---:|
| Annual revenue averaged across **all** firms | `35% × 948 + 25% × 1,788 + 40% × 0` | CHF 778.80 |
| Annual ARPU among **payers only** | `CHF 778.80 ÷ 60%` | CHF 1,298.00 |
| Spend-filtered band | `20–25% × 122,700` | 24,540–30,675 firms |
| Unfiltered theoretical TAM | `122,700 × 778.80` | CHF 95.56M |
| Filtered TAM scenario | `24,540–30,675 × 778.80` | CHF 19.11M–23.89M |
| Self-serve SAM scenario | `15–20%` of the filtered band | 3,681–6,135 firms / CHF 2.87M–4.78M |

The 122,700 employee-band total and every percentage in these formulas require the limitations recorded in [VALIDATION_REPORT.md](VALIDATION_REPORT.md). These values are scenario arithmetic, not market validation.

## 5. Unit-Economics Corrections

### 5.1 Annual-billing COGS

Using the former technical-COGS assumptions and a CHF 0.40 annual transaction fee:

| Tier | Amortized payment fee/month | Total annual-billing COGS/month | Margin on discounted monthly revenue |
|---|---:|---:|---:|
| Audit | CHF 3.325 | CHF 6.975 | 89.41% |
| Pro | CHF 6.242 | CHF 10.992 | 91.15% |
| Fiduciary | CHF 10.408 | CHF 20.308 | 90.21% |

Formula: `technical COGS + ((annual price × 5%) + 0.40) ÷ 12`.

These are still **[A]**. In particular, CHF 9.90 technical COGS for a 15-mandate fiduciary account is not validated and may materially understate 15 times the ingestion, storage, review, and support workload. Measure COGS **per client mandate** before using a blended-margin claim.

### 5.2 Overhead, CAC, break-even, and LTV

- The itemized CHF 170/month overhead totals **CHF 2,040/year**. The Y3 assumption of CHF 15,500 therefore leaves **CHF 13,460 unitemized**. Profit remains unusable until that gap is explained.
- Channel-weighted CAC is `45% × 45–65 + 35% × 70–120 + 20% × 25–60` = **CHF 49.75–83.25 [A]**, not CHF 85–115 or CHF 120–250.
- At an assumed CHF 110 monthly contribution, fixed-cost break-even is `12,000–15,500 ÷ (110 × 12)` = **9.09–11.74 accounts**, rounded up to **10–12 [A]**.
- The former LTV omitted the annualization factor. Use `monthly ARPU × 12 ÷ annual churn × gross margin` only after churn and margin are measured. Current LTV:CAC ratios are withdrawn rather than replaced with misleading precision.

### 5.3 Customer-return scenarios

CHF 3,000–15,000 against annual fees of CHF 948–1,788 spans **1.68–15.82×**. The full assumed CHF 1,600–20,000 leakage range spans **0.89–21.10×**. These are scenario ratios, not evidenced realized returns. Reports must separate detected exposure, confirmed errors, and realized net savings.

## 6. Two-Driver Sensitivity

Only the two decision-relevant commercial drivers are shown: benchmark/adoption effect on ARPU and fiduciary/channel effect on account volume. Each is a linear mechanical sensitivity around Y3 P50, not an elasticity estimate.

| Driver | Revenue | Pre-tax scenario profit |
|---|---:|---:|
| Y3 base | CHF 233,890.50 | CHF 199,211.48 |
| ARPU −30% | CHF 163,723.35 | CHF 134,798.04 |
| ARPU +20% | CHF 280,668.60 | CHF 242,153.77 |
| Accounts −30% | CHF 163,723.35 | CHF 134,798.04 |
| Accounts +25% | CHF 292,363.13 | CHF 252,889.35 |

## 7. Validation Gates

| Gate | Minimum evidence before relying on the model |
|---|---|
| Audit value | Annotated finding precision, user-confirmed errors, realized net savings, and founder time from the small paid pilot |
| Willingness to pay | Paid conversion and retention by tier; no substitution of survey interest for payment |
| Fiduciary economics | Activation, per-mandate COGS, support time, CAC, and client-mandate counts |
| Benchmark | Separate opt-in; distinct SME/mandate contributors deduplicated across fiduciaries and pre-aggregated per cell, comparability QA, privacy/legal review, and paid Benchmark Pro demand |

## 8. Tax and Legal Boundary

No net-income or VAT conclusion is made here. Swiss social contributions, income tax, VAT, legal form, and Merchant-of-Record responsibilities require qualified review against actual revenue and fact patterns. Paddle involvement must not be described as making other obligations irrelevant.

## 9. Document Links

- [VALIDATION_REPORT.md](VALIDATION_REPORT.md) — evidence, corrections, and decision.
- [MARKET_POTENTIAL.md](MARKET_POTENTIAL.md) — market evidence and limitations.
- [BUSINESS_PLAN.md](BUSINESS_PLAN.md) — gated pilot plan.
- [VALUE_PROPOSITION.md](VALUE_PROPOSITION.md) — value hypotheses, not realized outcomes.
- [TECHNICAL_ARCHITECTURE.md](TECHNICAL_ARCHITECTURE.md) — feasibility and deferred benchmark design.
- [WARGAMING_CONSENSUS.md](WARGAMING_CONSENSUS.md) — historical panel record, not independent validation.
