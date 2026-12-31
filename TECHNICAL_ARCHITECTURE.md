# Flusswächter — Technical Architecture

**Status:** Proposed validation outcome, not implementation approval · **Date:** 2026-12-31
**Decision record:** [MADR-0001](docs/adr/0001-gated-audit-first-pilot.md) · **Evidence:** [VALIDATION_REPORT.md](VALIDATION_REPORT.md)

> **Current boundary:** design a small, paid, audit-first pilot. Defer peer benchmarks, public indices, autonomous agents, mobile/PWA scope, and the former ten-week platform build. No application has been implemented and no real customer data has been processed.

## 1. Design Contract

1. **Deterministic evidence first.** Normalization, technical deduplication, date/amount comparisons, and source citations are versioned deterministic functions. No LLM computes money, assigns verdicts, or creates savings.
2. **Human confirmation separates match from error.** A deterministic match can be reproducible without proving that a payment was erroneous, avoidable, or recoverable.
3. **Minimal input and retention.** Start with one bank/product’s version-tested `camt.053` and matching AP/contract documents. Add `camt.054` or CSV only for a demonstrated export and use case.
4. **No external LLM in the MVP.** This removes an unreviewed processor and reduces cost and privacy scope. OCR/extraction may be added later only after accuracy and processor review.
5. **Technology selection is deferred.** Next.js, Drizzle, BullMQ, Redis, a cloud provider, and an LLM vendor are not approved by this spike. A separate MADR and security review are required before introduction.

## 2. Verified Input Facts and Limits

SIX publishes SPS 2026 Cash Management Implementation Guidelines v2.3 and Business Rules v3.3, dated 2026-02-20 and effective 2026-11-14. `camt.053` is the account statement; `camt.054` is a debit/credit notification, not universally a QR-reference detail avis. See the [SIX ISO 20022 page](https://www.six-group.com/en/products-services/banking-services/payment-standardization/standards/iso-20022.html) and [Cash Management guidelines](https://www.six-group.com/dam/download/banking-services/standardization/sps/ig-cash-management-sps-2026-en.pdf).

- Amount, currency, direction, and dates are standard capabilities. Counterparty name/IBAN, references, remittance details, charges, and FX fields are optional or procedure-specific.
- `AcctSvcrRef` can identify the same bank event across messages; it does not prove two separate AP payments are duplicates.
- Overlapping files, reversals, cancellations, installments, and refunds require booking-level technical deduplication and contextual review.
- Statement frequency is configurable. SPS is voluntary market practice, not proof of universal coverage or identical bank implementations.
- Ordinary CSV has no established common Swiss column dictionary. Bank exports must be tested individually.

The English Cash Management IG cover says SPS 2025 while the SIX release page, German IG, and Business Rules say SPS 2026. This source inconsistency is recorded in [VALIDATION_REPORT.md](VALIDATION_REPORT.md) rather than hidden.

## 3. Minimal Pilot Pipeline

1. **Ingest:** manual upload of one supported `camt.053` version and matching AP/contract documents; record source hash, filename, bank/product, message version, and import time.
2. **Validate:** XML/schema and file-type checks, size limits, malware scanning, and explicit rejection of unsupported variants.
3. **Normalize:** booked entry ID, account/credit context, booking date, amount/currency, direction, counterparty where present, references, and source location.
4. **Technically deduplicate:** distinguish repeated file imports, the same bank event across messages, reversals, and genuinely separate bookings.
5. **Detect candidates:** repeated-outflow candidates, observed payment changes, and recurring-charge inventory. Do not infer tax, usage, fairness, or realized savings.
6. **Review:** user or fiduciary confirms/rejects each candidate and supplies missing context. Preserve the reviewer, timestamp, rationale, and evidence version.
7. **Report:** detected exposure separately from suspected/confirmed errors, estimated avoidable spend, and realized savings.
8. **Optional renewal capture:** only explicit contract dates confirmed by the user, with configurable email alerts. No binding-deadline inference from recurring debits.

## 4. Finding and Money Semantics

| Label | Permitted meaning | Prohibited shortcut |
|---|---|---|
| `Verified match` | Deterministic evidence matches the stated rule and links to source entries | Does not mean verified duplicate, confirmed error, or recovered money |
| `Probable match` | Heuristic candidate with alternatives still open | Must not be promoted automatically |
| `Verify yourself` | Low-signal candidate shown outside headline totals | No CHF headline inclusion |
| `Confirmed error` | Contextual evidence and human review resolve the alternatives | Still does not prove recovery |
| `Estimated avoidable spend` | Action-specific counterfactual with horizon, volume, costs, and uncertainty | Not realized savings |
| `Realized savings` | Refund/credit received or verifiably applied, or measured like-for-like reduction net of costs | Requires subsequent outcome evidence |

For duplicates, same IBAN + amount + **same invoice reference** is stronger evidence than distinct references, but still requires context and confirmation. Distinct references may represent separate invoices and must not be promoted by the former `Verified` rule. Source hashes prove provenance, not the real-world conclusion.

The full capability matrix—including price changes, seats, FX/PSP, VAT, renewal deadlines, and benchmarks—is in [VALIDATION_REPORT.md §3](VALIDATION_REPORT.md#3-product-and-data-feasibility).

## 5. Conceptual Data Boundary

No production schema is approved. The pilot needs only these logical, tenant-scoped records:

- **Source document:** tenant ID, source hash, kind, bank/product/message version, retention class, import timestamp.
- **Normalized booking:** source reference, booking/date/amount/currency/direction, optional counterparty/reference fields, normalization version.
- **Evidence link:** source document and exact entry/document location; no hash-only conclusion.
- **Candidate finding:** rule-pack version, candidate type, confidence label, detected exposure, evidence links.
- **Review decision:** confirm/reject, reviewer, timestamp, rationale, missing-evidence class.
- **Outcome:** confirmed error, credit/refund or measured like-for-like reduction, evidence, and net realized saving where available.
- **Explicit renewal date:** source document, user-confirmed date, alert lead time, confirmation state.

Raw documents are retained only for a documented, user-approved purpose and period. The former default “retention-proof” `camt_entry_xml` storage is withdrawn. Tenant isolation, object-storage authorization, job-queue isolation, backup deletion, and export controls must be tested before a software upload pilot; the manual concierge pilot uses the proportionate controls in §7.

## 6. Benchmark Boundary — Deferred and Current Design Stopped

Do **not** implement the former `ledger_observation` table or publish from it. Its exact row-level monthly price plus tenant pseudonym contradicts the aggregate-only claim; `count(*)` counts rows rather than contributors; key rotation breaks stable deduplication/erasure; and HMAC plus `k ≥ 50` is not an anonymization or legal safe-harbor proof. A contributor is a **distinct SME/mandate deduplicated across fiduciaries**, not a fiduciary tenant or rotatable HMAC; the former tenant-level uniqueness could collapse different SMEs under one fiduciary.

A later manual pilot is limited to **one vendor, one exact SKU/unit, one quarter**, using existing documents where possible, with two independent reviewers and no public percentile. Audit-pilot authorization is not benchmark-reuse permission: separate documented opt-in/legal basis, purpose limitation, and minimization are required. Proposed gate `[A]`: at least 90% agreement on at least 30 records spanning at least 10 distinct SMEs; smaller samples are inconclusive. The manual pilot needs a restricted contributor roster and erasure procedure, not a production KMS/key hierarchy. Any scale-up requires:

- one pre-aggregated value per distinct SME per cell after final pooling, then distinct-contributor counting and contributor-weighted percentiles;
- validated comparability taxonomy and selection-bias analysis;
- formal singling-out, linkability, and inference assessment, including dominant contributors and overlapping releases;
- if a future pseudonymous system is used, stable contributor identity through key rotation, plus erasure across views, exports, caches, and backups;
- documented processor/subprocessor regions, contracts, retention, and support access;
- independent `@cyber-security` and qualified legal review. The 50-contributor gate is only a coverage/suppression input, not proof of anonymity, legality, or residency.

See [VALIDATION_REPORT.md §5](VALIDATION_REPORT.md#5-benchmark-feasibility-and-privacy-decision) for the complete reasoning and cold-start arithmetic.

## 7. Security and Privacy Baseline

Controls are proportionate to the pilot stage. CAMT/CSV/XML, AP/contracts, normalized bookings, findings/review rationales, logs, and exports are **confidential and potentially personal**; hashes prove provenance only. Audit authorization does not permit benchmark reuse.

**Manual concierge pilot:**

- Use a restricted contributor roster, encrypted transport/storage, least-privilege access, documented retention, and deletion verification.
- Minimize email-alert content and inventory storage, email, support, billing, backups, regions, contracts, and subprocessors as applicable. “No external LLM” does not mean “no external processor.”
- Record controller/processor roles, fiduciary authority, natural-person versus corporate confidentiality, legal basis, and cross-border disclosures for qualified review.

**Before a software upload pilot:**

- Complete a STRIDE/threat model covering upload, XML/PDF parsing, tenant isolation, fiduciary mandates, exports, jobs, backups, and support access.
- Enforce server-side tenant authorization and row-level isolation with cross-tenant tests; do not rely only on `tenant_id` columns.
- Use short-lived signed uploads/downloads, malware scanning, secure XML parsing, strict output encoding, and least privilege.
- Verify deletion across primary storage, replicas, searches, logs, exports, and backups.

For both stages, do not claim “end-to-end Swiss hosting,” “anonymous/non-reversible,” “revDSG-compliant,” or “100% outside FINMA” without evidence and qualified review. Use incident wording based on actual law and facts; FADP Art. 24 does not support the former blanket “customer notice within 72h” statement.

## 8. Delivery Sequence

| Stage | Scope | Exit evidence |
|---|---|---|
| Concierge pilot | Manual/small-tool analysis for 5 paid fiduciary design partners and 10–15 distinct SMEs; one bank/product | Field completeness, reviewer precision, realized net benefit, renewal, and actual operator hours |
| Narrow software pilot | Only the supported import, normalization, candidate queue, evidence, and review workflow | Repeatable accuracy and tenant-isolation tests; measured per-mandate COGS |
| Benchmark option | Separate opt-in and one-SKU manual comparability pilot after privacy/processor review | Agreement on ≥30 records spanning ≥10 SMEs (smaller is inconclusive), distinct-contributor supply, paid demand, and independent approvals |
| Deferred | External LLM, autonomous agents, mobile/PWA, VAT/FX/zombie verdicts, white-label GA, DACH, public index | No delivery commitment |

Proposed pilot thresholds and kill rules are in [VALIDATION_REPORT.md §6](VALIDATION_REPORT.md#6-smallest-next-experiment-and-kill-criteria). They are decision rules `[A]`, not measured performance.

## 9. Document Links

- [VALIDATION_REPORT.md](VALIDATION_REPORT.md) — sources, feasibility, financial corrections, and decision.
- [MADR-0001](docs/adr/0001-gated-audit-first-pilot.md) — proposed architectural outcome.
- [FINANCIAL_MODEL.md](FINANCIAL_MODEL.md) — canonical scenario arithmetic.
- [BUSINESS_PLAN.md](BUSINESS_PLAN.md) — gated commercial validation.
- [VALUE_PROPOSITION.md](VALUE_PROPOSITION.md) — value hypotheses and evidence boundaries.
- [MARKET_POTENTIAL.md](MARKET_POTENTIAL.md) — market evidence and limitations.
- [WARGAMING_CONSENSUS.md](WARGAMING_CONSENSUS.md) — historical panel record, not independent validation.
