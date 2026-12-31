# Flusswächter — Swiss SME Spend-Audit Concept

> **Status:** Pre-launch concept; no application, paying customers, or peer corpus exists.
> **Current decision:** test a narrow, paid audit-first pilot; defer the benchmark ledger and broad platform scope. See [VALIDATION_REPORT.md](VALIDATION_REPORT.md) and [MADR-0001](docs/adr/0001-gated-audit-first-pilot.md).
>
> **Proposal:** manual `camt.053` upload, duplicate candidates, observed payment changes, recurring-charge inventory, source citations, and human confirmation. Peer benchmarks are an unproven option, not an existing capability.

## 1. Problem and Evidence Boundary

Swiss SMEs may have duplicate outflows, recurring-price changes, forgotten subscriptions, and missed contract dates. The size and recoverability of that problem in Swiss SME indirect spend are **not established** by the reviewed evidence.

- BFS supports 629,975 of 631,801 market-economy enterprises having fewer than 250 employees in 2024. These are employee/headcount bands, **not FTE**. The detailed 5–100 split still needs a primary tabulation.
- BFS PXWeb supports 12,772 NOGA-6920 accounting/fiduciary firms; this is not a commercially reachable count.
- Zylo reports 36% unused licenses **against recommended utilization**, not 54% actual usage, and its data is enterprise/vendor-controlled rather than Swiss SME evidence.
- CHF 80k–400k recurring spend and 2–5% leakage are **[A] assumptions**. Arithmetic gives CHF 1.6k–20k potential exposure, not proven recoverable cash.

Full sources and limitations: [VALIDATION_REPORT.md §2](VALIDATION_REPORT.md#2-evidence-register) and [MARKET_POTENTIAL.md](MARKET_POTENTIAL.md).

## 2. Current Pilot Scope

### Included

1. One bank/product’s version-tested `camt.053` and matching AP/contract documents.
2. Deterministic normalization and booking-level technical deduplication.
3. Duplicate candidates, observed payment changes, and recurring-charge inventory.
4. Source-linked evidence and a human confirm/reject workflow.
5. Optional user-confirmed explicit renewal dates with configurable email alerts.
6. A six-month paid concierge-first pilot with 5 fiduciary design partners covering 10–15 distinct SMEs.

### Deferred or Excluded

- External LLMs, autonomous agents, mobile/PWA, and white-label GA.
- Automated VAT, FX/PSP-leakage, zombie-seat, fairness, or peer-benchmark verdicts.
- Universal bank/CSV coverage, binding-deadline inference, and recovered-CHF headlines.
- The former row-level benchmark ledger, public price index, DACH expansion, and broad ten-week platform build.

The minimal architecture and security controls are in [TECHNICAL_ARCHITECTURE.md](TECHNICAL_ARCHITECTURE.md).

## 3. Finding and Money Semantics

| Label | Meaning |
|---|---|
| `Verified match` | Deterministic evidence matches the stated rule and links to sources; **not** a confirmed duplicate or recovery |
| `Probable match` | Heuristic candidate with alternatives still open |
| `Verify yourself` | Low-signal candidate excluded from headline totals |
| `Confirmed error` | Contextual evidence and human review resolve the alternatives; recovery is still unproven |
| `Estimated avoidable spend` | Action-specific counterfactual with horizon, volume, costs, and uncertainty |
| `Realized savings` | Refund/credit received or verifiably applied, or measured like-for-like reduction net of costs |

Same IBAN + amount + **same invoice reference** is stronger duplicate evidence than distinct references, but still requires context and confirmation. Distinct references may be separate invoices. Hashes prove provenance, not the real-world conclusion.

## 4. Competitive Hypotheses to Test

- **Detection is contestable:** Phacet, Aboscan, Klyrenta, and Sparquai advertise overlapping duplicate, anomaly, subscription, price, or deadline workflows.
- **Benchmarking exists in adjacent markets:** Zylo advertises pricing benchmarks informed by processed spend. A narrow Swiss SME gap remains unverified.
- **Fiduciary distribution is not exclusive:** Klyrenta publishes fiduciary receipt-inbox plans.
- **Incumbent incentives are hypotheses:** do not claim bexio, Abacus, or others cannot or will not respond without direct evidence.
- **A corpus is only a potential asset:** distinct opted-in supply, comparability, privacy, and paid demand must be proven first.

Reviewed sources and limitations: [MARKET_POTENTIAL.md §5](MARKET_POTENTIAL.md#5-reviewed-competitive-sample).

## 5. Pricing and Financial Scenario

CHF 79 / 149 / 249 per month are **pricing hypotheses**, not validated willingness to pay.

| Metric | Current canonical value | Meaning |
|---|---:|---|
| Y3 monthly ARPU | CHF 120.50 | Derived from 55% / 35% / 10% tier mix `[A]` |
| Y3 recognized revenue | CHF 233,890.50 | Scenario arithmetic, not ARR evidence |
| Y3 exit MRR | CHF 23,256.50 | 193 accounts × CHF 120.50 `[A]` |
| Y3 pre-tax scenario profit | CHF 199,211.48 | Not net income or a forecast |
| P25 pre-tax scenario profit | CHF 73,636 | Separate `[A]` stress arithmetic |
| Channel-weighted CAC | CHF 49.75–83.25 `[A]` | No acquisition data exists |
| Break-even | ≈10–12 accounts `[A]` | Assumes CHF 110 monthly contribution |
| Gross margin / LTV / founder hours | **Unvalidated** | Measure per-mandate COGS, cohorts, and actual time |

The itemized overhead is CHF 2,040/year; CHF 13,460 of the Y3 overhead assumption is unitemized. Former LTV ratios are withdrawn. See [FINANCIAL_MODEL.md](FINANCIAL_MODEL.md) for formulas and the two-driver sensitivity.

## 6. Benchmark Boundary

**Deferred; the current row-level design is stopped.** A contributor is a **distinct SME/mandate deduplicated across fiduciaries**, not a row, fiduciary tenant, or rotatable HMAC. Repeated observations must be pre-aggregated to one value per SME per cell after final pooling.

A later manual test is limited to one vendor, exact SKU/unit, and quarter, with separate opt-in/legal basis and no public percentile. Proposed `[A]` gate: at least 90% two-reviewer agreement on at least 30 records spanning at least 10 distinct SMEs; smaller samples are inconclusive. Any scale-up requires distinct-contributor supply, comparability and selection-bias analysis, formal re-identification assessment, erasure and processor evidence, paid demand, and independent security and qualified legal review. `k ≥ 50`, HMAC, rounding, and Swiss region selection are not safe harbors.

`@cyber-security` completed review and **approved** the corrected documents after two narrow consistency fixes: [final approval](https://github.com/kvasir-inc/flusswaechter/issues/1#issuecomment-8256729303). Residual inference, residency, erasure, small-sample, and qualified-legal-review risks remain explicit.

## 7. Trust, Security, and Privacy

- No funds custody or vendor contact is proposed; the user decides and sends every communication.
- CAMT/CSV/XML, AP/contracts, normalized bookings, findings/review rationales, logs, and exports are confidential and potentially personal.
- Audit-pilot authorization does not permit benchmark reuse.
- The manual pilot uses a restricted contributor roster, encrypted transport/storage, least-privilege access, documented retention, and deletion verification.
- Signed uploads, malware/XML checks, and server-side cross-tenant isolation tests are required before a software upload pilot.
- Actual processors, regions, contracts, subprocessors, logs, support access, and backups must be inventoried. “No external LLM” does not mean “no external processor.”
- No blanket FINMA, FIDLEG, revDSG/nFADP, VAT, UWG, residency, or legal-services “clean” claim is made. Qualified review is required for actual flows and content.

## 8. Decision Gates

The proposed `[A]` pilot gates are:

- report field completeness and parse failures, with manual fallback for material gaps;
- at least 90% reviewer precision on at least 30 evaluated candidates, with no unresolved severe false confirmed error;
- at least 2 of 5 accounts realizing net benefit above fees and at least 3 of 5 renewing;
- no more than 5 operator hours/week;
- separate benchmark opt-in, comparability sample, distinct-contributor supply, and paid Pro demand before any benchmark scale-up.

Smaller samples are inconclusive where stated. A no-go or pivot is a valid result. Full thresholds: [VALIDATION_REPORT.md §6](VALIDATION_REPORT.md#6-smallest-next-experiment-and-kill-criteria).

## 9. FAQ

**Do you store bank credentials?**
No credential-based connection is proposed for the MVP. Files must come through an approved secure channel. SIX defines `camt.053` as the account statement and `camt.054` as a debit/credit notification; it does not establish universal field completeness or identical bank implementations.

**Which banks work?**
Only the bank/product/version explicitly tested in the pilot. Add another only after its export and use case pass. Ordinary CSV has no established common Swiss column dictionary.

**What if there are no findings?**
That can be a valid result. Retention and recurring value are hypotheses to measure, not guarantees.

**Can I trust a peer benchmark?**
No peer corpus exists. Do not rely on illustrative `n=` values. Any future benchmark needs real distinct contributors, comparability, coverage, privacy review, and explicit limitations.

**Does this replace my fiduciary?**
No such conclusion is made. The pilot tests whether fiduciaries find the review useful and economically viable.

## 10. Documentation Index

| File | Contents |
|---|---|
| [VALIDATION_REPORT.md](VALIDATION_REPORT.md) | Evidence register, feasibility, corrections, security review, and pilot decision |
| [MADR-0001](docs/adr/0001-gated-audit-first-pilot.md) | Proposed gated audit-first decision; benchmark deferred |
| [BUSINESS_PLAN.md](BUSINESS_PLAN.md) | Current pilot plan and historical hypotheses |
| [VALUE_PROPOSITION.md](VALUE_PROPOSITION.md) | Value hypotheses and evidence boundaries |
| [MARKET_POTENTIAL.md](MARKET_POTENTIAL.md) | Corrected market scenario and reviewed competitor sample |
| [TECHNICAL_ARCHITECTURE.md](TECHNICAL_ARCHITECTURE.md) | Minimal pilot architecture and deferred benchmark boundary |
| [FINANCIAL_MODEL.md](FINANCIAL_MODEL.md) | Canonical assumptions and reproducible scenario arithmetic |
| [WARGAMING_CONSENSUS.md](WARGAMING_CONSENSUS.md) | Historical panel record with arithmetic, voting, and source correction notes |

*Flusswächter · kvasir-inc · concept documentation · 2026-12-31*
