# Flusswächter — Market Potential

**Status:** Corrected market hypothesis, not independent market validation · **Date:** 2026-12-31
**Evidence register:** [VALIDATION_REPORT.md §2](VALIDATION_REPORT.md#2-evidence-register) · **Financial formulas:** [FINANCIAL_MODEL.md](FINANCIAL_MODEL.md)

**Labels:** `[E]` independently checked external evidence · `[A]` planning assumption · `[U]` unverified · `[C]` contradicted. All sources were accessed 2026-12-31.

## 1. Current Product Thesis

Test a narrow, paid audit-first product for Swiss SMEs and fiduciaries: manual `camt.053` import, matching AP/contract documents, duplicate candidates, observed payment changes, recurring-charge inventory, source citations, and human confirmation.

Peer benchmarks are a **deferred option**, not an existing corpus or proven moat. No application, paying customers, or realized savings have been demonstrated.

## 2. Buyer Pool Evidence

- **629,975 of 631,801 market-economy enterprises have fewer than 250 employees (2024)**; 567,551 are micro-enterprises and 52,618 small `[E: BFS STATENT CSV, 2026-08-20]`. These are employee/headcount bands, **not FTE**.
- The claimed 5–100 band sums to 122,749, but its detailed 5–9/10–19/20–49/50–99 split was not retrieved from a primary BFS table `[U]`. Treat ~122,700 as pending a custom BFS tabulation.
- **12,772 firms** operate in NOGA 692000 (audit/tax/accounting/fiduciary, 2024) `[E: BFS PXWeb px-x-0602010000_105]`. This is not a commercially reachable count.
- The claimed ~5,100 association-reachable firms is `[U]`: TREUHAND|SUISSE reports individual **and** firm members, EXPERTsuisse could not be verified, and overlap is unknown.

Primary sources: [BFS STATENT CSV](https://dam-api.bfs.admin.ch/hub/api/dam/assets/36734598/master), [BFS PXWeb table](https://www.pxweb.bfs.admin.ch/api/v1/de/px-x-0602010000_105/px-x-0602010000_105.px), [TREUHAND|SUISSE](https://www.treuhandsuisse.ch/zentralverband/organisation).

## 3. Demand Evidence and Limits

| Proposition | Evidence-based conclusion |
|---|---|
| License waste exists | Zylo reports **36% unused licenses measured against industry-recommended utilization levels**, not 54% actual usage `[E]`. Vendor-controlled enterprise data; not Swiss SME evidence. |
| Recovery percentages | The cited Procr.io, Productiv, seven-duplicate-subscription, and Beancount 20–35% figures lack retrievable primary methodology or are vendor-blog assertions `[U]`. Do not use them as empirical recovery rates. |
| Swiss indirect-spend leakage | CHF 80k–400k spend and 2–5% leakage are `[A]`. Arithmetic gives CHF **1.6k–20k potential exposure**, not proven recoverable cash. |
| Late payments | Receivables timing/default does not establish duplicate payments, unused licenses, or recoverable indirect-spend leakage. |
| Willingness to pay | Sparquai advertises CHF 290/590/890 per month + VAT with human review, but publishes no customer counts or realized savings and explicitly gives no savings promise. Price display is not proof of sales `[E/U]`. |

Sources: [Zylo 2026 Index](https://zylo.com/news/2026-saas-management-index), [Sparquai](https://sparquai.site/), [Beancount example of an unsupported vendor assertion](https://beancount.io/blog/2026/08/17/saas-subscription-audit-stop-paying-unused-software-guide).

## 4. Corrected Market Scenario

The former TAM used the wrong payer ARPU and spend-filter result. The canonical formulas are maintained in [FINANCIAL_MODEL.md §4](FINANCIAL_MODEL.md#4-market-arithmetic-corrections).

| Step | Derived result | Status |
|---|---:|---|
| Annual revenue averaged across all firms | CHF 778.80 | Derived from `[A]` tier adoption |
| Annual ARPU among payers only | CHF 1,298.00 | Derived; not CHF 1,100 |
| Spend-filtered band | 24,540–30,675 firms | 20–25% of 122,700 `[A]` |
| Unfiltered theoretical TAM | CHF 95.56M | Scenario, not validated demand |
| Filtered TAM scenario | CHF 19.11M–23.89M | Scenario, not validated demand |
| Self-serve SAM scenario | 3,681–6,135 firms / CHF 2.87M–4.78M | Scenario, not validated demand |

The Y3 commercial scenario derives **CHF 233,890.50 recognized revenue**, **CHF 23,256.50 exit MRR**, and **CHF 199,211.48 pre-tax scenario profit**. These are not ARR evidence, net income, or a forecast. Benchmark-scaled upside is withdrawn until supply, comparability, privacy, and paid demand are demonstrated.

DACH expansion is deferred. ISO 20022 alignment does not establish identical bank implementations, vendor data, legal content, or zero-change expansion; the previous market-size claims were not independently validated in this spike `[U]`.

## 5. Reviewed Competitive Sample

This is a decision-relevant sample, **not an exhaustive competitor census** and not proof of market absence. Marketing claims were not independently capability-tested.

| Player | Directly observed offer | Limitation / consequence |
|---|---|---|
| [Zylo](https://zylo.com/) | Pricing benchmarks informed by $100B+ processed spend; unused-license and redundancy workflows | Contradicts a broad “no incumbent benchmarks” claim. Narrow anonymous longitudinal Swiss SME coverage remains `[U]`. |
| [Phacet](https://www.phacetlabs.com/pricing) | Pro $69/month, Studio $299/month, Studio Max from $799; historical invoice and anomaly workflows | Closer competitor than “point agent” suggests. Native `camt.053` and Swiss peer benchmarks not verified. |
| [Klyrenta](https://klyrenta.ch/pricing) | Invoice pre-checks plus fiduciary receipt inbox at CHF 79/149/299 per month for 10/20/60 client folders | Contradicts “no fiduciary channel.” Historical `camt` forensics and white-label depth not established. |
| [Aboscan](https://aboscan.app/) | CSV/PDF/CAMT/MT940/screenshot import; recurring payments, duplicate services, price increases, renewal deadlines | Closer low-cost substitute than “subscription finder only.” No fiduciary white-label or cross-SME corpus found. |
| [Sparquai](https://sparquai.site/) | CHF 290/590/890 per month + VAT; human-reviewed expense/subscription service | Indicates commercial activity, not proven WTP or equivalent scope; no savings promise. |
| [LumaBill](https://lumabill.ch/de) | CAMT.053/CSV import and AI bookkeeping/reconciliation | Reviewed pages support bookkeeping, not the claimed forensic audit or Swiss peer corpus. |
| [Numezis](https://www.numezis.com/en/pricing) | `camt.053` import/reconciliation and company-tier pricing | Reviewed pages do not establish the dossier’s forensic or peer-benchmark claims. |
| Accounty / SEBONA | Claimed CHF 29 all-modules offer | Direct site returned HTTP 403; price and capabilities remain `[U]`. |

**Conclusion:** whitespace is narrower than previously presented. A proprietary Swiss SME corpus could become defensible only after distinct opted-in supply, comparability, privacy, and paid demand are proven.

## 6. Current Go-to-Market Boundary

Do not execute the former SEO-scale, quarterly-index, or 500-customer plan. The next channel test is a **six-month paid concierge-first pilot** with 5 fiduciary design partners covering 10–15 distinct SMEs. Measure activation, paid renewal, realized net benefit, referral behavior, CAC, and actual operator time.

Search-keyword volumes, conversion rates, fiduciary mandates per office, and association reach remain `[A/U]`. No public benchmark index is approved. Comparative publication requires objective, verifiable, like-for-like methodology and qualified UWG review; any `k` threshold is an internal risk control, **not a statutory safe harbor**.

## 7. Decision-Relevant Risks

| Risk | Current evidence | Required response |
|---|---|---|
| False-positive trust event | Amount+IBAN/hash cannot confirm an erroneous duplicate | Candidate labels, contextual evidence, human confirmation, measured precision |
| Commodity detection | Phacet, Aboscan, Klyrenta, and Sparquai overlap the workflow | Compete on measured accuracy/value, not feature claims |
| Benchmark cold start | Rows and fiduciary tenants are not distinct SME contributors; initial cohort is small | Defer; deduplicate SMEs across fiduciaries and pre-aggregate one value per SME per cell after final pooling |
| Privacy/re-identification | HMAC and `k ≥ 50` are not anonymization guarantees | Stop current row-level design; independent security/privacy review |
| One-and-done churn | No cohort evidence | Measure paid renewal and realized net benefit |
| Founder overload | <3–3.5 hrs/week is unsupported | Concierge pilot with actual time tracking and a 5 hr/week rollback gate `[A]` |

## 8. Document Links

- [VALIDATION_REPORT.md](VALIDATION_REPORT.md) — full sources, limitations, and decision.
- [FINANCIAL_MODEL.md](FINANCIAL_MODEL.md) — canonical assumptions and formulas.
- [BUSINESS_PLAN.md](BUSINESS_PLAN.md) — gated pilot plan.
- [VALUE_PROPOSITION.md](VALUE_PROPOSITION.md) — value hypotheses.
- [TECHNICAL_ARCHITECTURE.md](TECHNICAL_ARCHITECTURE.md) — minimal pilot and deferred benchmark.
- [WARGAMING_CONSENSUS.md](WARGAMING_CONSENSUS.md) — historical panel record with correction note.
- [MADR-0001](docs/adr/0001-gated-audit-first-pilot.md) — proposed decision record.
