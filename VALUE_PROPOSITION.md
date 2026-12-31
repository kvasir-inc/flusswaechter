# Flusswächter — Value Proposition

**Status:** Pre-launch value hypotheses, not measured customer outcomes · **Date:** 2026-12-31
**Evidence and decision:** [VALIDATION_REPORT.md](VALIDATION_REPORT.md) · **Pilot boundary:** [MADR-0001](docs/adr/0001-gated-audit-first-pilot.md)

> **Current promise to test:** “Upload one supported statement and matching documents. Review source-cited payment candidates with a human, and learn which issues are real and what action recovered.”
>
> No application, peer corpus, paying cohort, or realized savings exists. Do not use “find every franc,” “verified duplicate,” “fair price,” or guaranteed recovery in customer material.

## 1. Target Users — Hypotheses

### SME Owner or Finance Lead

- Proposed initial segment: Swiss GmbH/AG with recurring supplier payments and limited finance capacity. BFS size bands use employees/headcount, not FTE.
- Jobs to test: find possible duplicate outflows, notice payment changes, inventory recurring charges, and keep explicit renewal dates visible.
- Pains to validate: fragmented documents, limited review time, and uncertainty about which candidates matter.
- Value boundary: bank data alone does not prove unused seats, correct VAT treatment, a fair market price, or realized savings.

### Fiduciary / Treuhänder

- Jobs to test: review client candidates efficiently, explain evidence, and offer a paid review without taking custody or contacting vendors.
- Channel hypothesis: fiduciaries may provide document access, trust, and distribution. The 12,772 NOGA-6920 firm count is not a commercially reachable count.
- Value boundary: white-label demand, per-mandate workload, liability allocation, and client consent must be validated before offering a portal.

## 2. Jobs, Supported Output, and Missing Evidence

| Job | Output the pilot may support | Evidence still required |
|---|---|---|
| Find possible duplicates | Repeated-outflow candidate with amount, counterparty/reference where present, and source links | Invoice/credit context, AP allocation, reversals/installments/refunds, human confirmation, later credit |
| Notice price changes | Observed amount/frequency change and historical baseline | Like-for-like SKU, quantity/seats/usage, service period, currency, tax, discounts, contract/notice |
| Inventory subscriptions | Recurring-spend list, run-rate, last-seen date, invoiced seats where available | Owner confirmation and admin/usage evidence before calling a seat unused |
| Review explicit fees | Bank/PSP fee inventory where fields exist | Complete gross-to-net settlements and tariff/contract evidence before calling leakage |
| Check invoice arithmetic | Arithmetic/completeness warning | VAT status, supply context, GL coding/return, and qualified review before a tax conclusion |
| Remember renewal dates | User-confirmed explicit date and configurable alert | Complete contract/amendments and notice/receipt rules before calling a deadline binding |
| Compare prices | Own historical baseline | Distinct comparable contributors, validated SKU taxonomy, privacy review, and outcome evidence before peer claims |

The complete feasibility matrix is in [VALIDATION_REPORT.md §3](VALIDATION_REPORT.md#3-product-and-data-feasibility).

## 3. First-Value Experience to Test

The pilot does not promise a two-minute automated “aha.” Test a careful manual workflow:

1. **Upload:** one supported `camt.053` and matching AP/contract documents through an approved secure channel.
2. **Review:** a ranked candidate list with source entries, missing-evidence notes, and `Verified match` / `Probable match` / `Verify yourself` labels.
3. **Confirm:** the user or fiduciary marks each candidate confirmed, rejected, or unresolved and supplies context.
4. **Act:** the user decides whether to send a query, credit request, cancellation, or renegotiation letter. Flusswächter does not contact the vendor.
5. **Measure:** record the subsequent credit/refund or like-for-like reduction net of costs. Only then report realized savings.

Optional renewal alerts use explicit user-confirmed dates and configurable lead times, not deadlines inferred from recurring debits.

## 4. Value Equation — Scenarios Only

The former CHF 3,000–15,000 recovery headline is not empirical evidence. Use four separate measures:

- **Detected exposure:** observed candidate, spend, delta, or run-rate.
- **Confirmed error:** alternatives resolved by contextual evidence and human review.
- **Estimated avoidable spend:** action-specific counterfactual with horizon, volume, costs, and uncertainty.
- **Realized savings:** refund/credit received or verifiably applied, or measured like-for-like post-action reduction net of costs.

Scenario arithmetic only:

- CHF 80k–400k recurring spend × 2–5% = **CHF 1.6k–20k potential exposure `[A]`**.
- CHF 3,000–15,000 against annual fees of CHF 948–1,788 spans **1.68–15.82×**, not 3–10×.
- The full CHF 1.6k–20k exposure range against those fees spans **0.89–21.10×**.

These ratios are not realized returns. The pilot must report actual net outcomes and sample sizes.

## 5. Competitive Hypotheses to Test

- **Detection is not defensible by itself.** Phacet, Aboscan, Klyrenta, and Sparquai advertise overlapping duplicate, anomaly, subscription, price, or deadline workflows.
- **Benchmarking is not absent everywhere.** Zylo advertises pricing benchmarks informed by processed spend. A narrow anonymous longitudinal Swiss SME gap remains unverified.
- **Fiduciary distribution is not exclusive.** Klyrenta publishes fiduciary receipt-inbox plans. White-label depth, trust, and adoption remain to be tested.
- **Incumbent incentives are not evidence.** Do not claim bexio, Abacus, or others are structurally unable or unwilling to respond.
- **A corpus is only a potential asset.** It becomes useful only with distinct opted-in contributors, comparable SKU/unit data, acceptable selection bias, privacy review, and customers willing to pay.

See [MARKET_POTENTIAL.md §5](MARKET_POTENTIAL.md#5-reviewed-competitive-sample) for direct sources and limitations.

## 6. Benchmark Integrity Boundary

The benchmark is **deferred** and the current row-level design is stopped. Any later test must satisfy all of the following:

1. Separate explicit opt-in; no contribution is required to buy the audit pilot.
2. One vendor, exact SKU/unit, and quarter for the first manual comparability test; two independent reviewers.
3. Proposed `[A]` gate: at least 90% reviewer agreement on at least 30 records spanning at least 10 distinct SMEs; smaller samples are inconclusive, not a pass.
4. A contributor is a distinct SME/mandate deduplicated across fiduciaries. Pre-aggregate repeated observations to one value per SME per cell after final pooling; raw rows, fiduciary tenants, and repeated quarters do not count as new peers.
5. Explicit `n=`, vintage, methodology, coverage, and selection-bias disclosure.
6. Formal singling-out, linkability, and inference assessment. HMAC, rounding, and `k ≥ 50` are not anonymization or legal safe-harbor proof.
7. If a future pseudonymous system is used, stable contributor identity through key rotation and erasure across base data, views, exports, caches, logs, and backups. The manual pilot needs only a restricted contributor roster and erasure procedure, not a production KMS/key hierarchy.
8. Independent `@cyber-security` and qualified legal review before real projection or publication.

No synthetic observations, illustrative `n=340`, or fabricated maturity may be presented as a real corpus.

## 7. Guardrails

- **No funds custody or vendor contact:** the user decides and sends every communication.
- **No automated verdicts:** no external LLM or automated VAT/FX/zombie/peer conclusion in the MVP.
- **Human confirmation:** `Verified match` never means confirmed error or recovered money.
- **Minimal retention:** raw documents require a documented purpose and period; deletion includes derived stores and backups.
- **Proportionate security controls:** the manual concierge pilot uses a restricted roster, encrypted transport/storage, least-privilege access, retention limits, and deletion verification. STRIDE, server-side tenant-isolation tests, signed uploads, and secure XML/file handling are required before a software upload pilot, not before manual review. Fiduciary authorization and processor inventory apply at both stages.
- **Qualified review:** no blanket FINMA, FIDLEG, revDSG/nFADP, VAT, UWG, or legal-services “clean” claim. Assess actual flows, content, and jurisdiction.

## 8. Objections to Test in the Pilot

These are anticipated objections, **not questions from completed pilots**:

- “Can my fiduciary or a generic LLM already do this?” Measure accuracy, continuity, evidence quality, and total cost rather than claiming they cannot.
- “Will I pay after the first cleanup?” Measure renewal and realized net benefit by cohort.
- “Are the peers comparable?” Publish taxonomy, distinct `n=`, vintage, and selection limitations only after a real sample exists.
- “What happens to my documents?” Provide actual retention, processor, access, deletion, and incident information before upload.
- “Is a candidate definitely wrong?” Show why it is only a candidate until context and human review confirm it.

## 9. Pilot Success Measures

Use the proposed `[A]` gates in [VALIDATION_REPORT.md §6](VALIDATION_REPORT.md#6-smallest-next-experiment-and-kill-criteria): field completeness, at least 90% reviewer precision on at least 30 evaluated candidates, realized net benefit above fees for at least 2 of 5 accounts, renewal by at least 3 of 5, and no more than 5 operator hours/week. Small samples are inconclusive where stated; they are not market-wide proof.

## 10. Document Links

- [VALIDATION_REPORT.md](VALIDATION_REPORT.md) — evidence and decision.
- [BUSINESS_PLAN.md](BUSINESS_PLAN.md) — gated commercial pilot.
- [MARKET_POTENTIAL.md](MARKET_POTENTIAL.md) — market evidence and limitations.
- [TECHNICAL_ARCHITECTURE.md](TECHNICAL_ARCHITECTURE.md) — minimal pilot architecture.
- [FINANCIAL_MODEL.md](FINANCIAL_MODEL.md) — canonical scenario arithmetic.
- [WARGAMING_CONSENSUS.md](WARGAMING_CONSENSUS.md) — historical panel record with correction note.
- [MADR-0001](docs/adr/0001-gated-audit-first-pilot.md) — proposed decision record.
