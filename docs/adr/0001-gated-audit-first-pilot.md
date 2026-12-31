# MADR-0001: Run a gated audit-first pilot and defer peer benchmarks

- **Status:** proposed
- **Date:** 2026-12-31
- **Deciders:** @architect; PO acceptance by @fpittelo is pending

## Context

Issue #1 asked whether the Flusswächter dossier is supported by auditable evidence and a feasible architecture. The repository contains concept documentation but no application, customers, peer corpus, or measured outcomes. Direct source review found useful `camt.053` data, overlapping commercial products, unsupported savings and market claims, contradictory financial arithmetic, and privacy/design contradictions in the proposed row-level benchmark ledger.

The team needs the smallest reversible next step that can falsify the concept without building the broad platform or processing unnecessary data. Evidence and proposed gates are recorded in [VALIDATION_REPORT.md](../../VALIDATION_REPORT.md).

## Decision Drivers

- KIS/YAGNI: validate the riskiest assumptions before implementation.
- Finding accuracy and human confirmation must precede any error or savings claim.
- Paid value, retention, per-mandate COGS, and operator time are unmeasured.
- Benchmark comparability, distinct-contributor supply, privacy, erasure, and processor residency are unresolved.
- Security-impacting designs require `@cyber-security` review; technology introductions require separate ADRs.
- Swiss privacy, confidentiality, and qualified legal review remain mandatory before real-data processing or publication.

## Considered Options

### Option 1: Build the current broad platform

- Pros: Implements the original vision quickly and starts gathering data.
- Cons: Builds on unverified demand, unsafe finding semantics, contradictory economics, and a benchmark design that should be stopped. Creates the largest cost and privacy blast radius.

### Option 2: Run a gated audit-first pilot and defer benchmarks

- Pros: Tests data feasibility, finding quality, paid value, retention, and operator load with minimal scope. Preserves the benchmark as a later option without committing to its current design.
- Cons: Delays the proposed moat and invalidates the previous roadmap and precision. Requires manual pilot work and may produce a no-go result.

### Option 3: Stop the concept now

- Pros: Avoids further spending and data processing.
- Cons: Discards a plausible problem and useful standard payment data before a small, reversible test has measured accuracy and paid value.

## Decision Outcome

Chosen option: "Run a gated audit-first pilot and defer benchmarks", because it is the smallest reversible step that can confirm or falsify the concept while avoiding the unsupported broad build and the current row-level benchmark design.

The pilot is limited to one bank/product’s version-tested `camt.053`, matching AP/contract documents, deterministic normalization and technical deduplication, candidate duplicates, observed payment changes, recurring-charge inventory, source citations, and human confirm/reject workflow. Optional renewal alerts use only user-confirmed explicit dates. No external LLM, automated VAT/FX/zombie/peer verdicts, mobile/PWA scope, public index, or recovered-CHF headline is approved.

The former `ledger_observation` design must not be implemented. A later benchmark option is limited to a manual one-vendor/one-SKU/one-quarter comparability pilot after security and processor review, with separate opt-in/legal basis rather than reused audit consent. A contributor is a distinct SME/mandate deduplicated across fiduciaries; repeated observations are pre-aggregated to one value per SME per cell. The manual pilot uses a restricted contributor roster and erasure procedure, not a production KMS. Any scale-up requires distinct stable contributors, validated comparability, re-identification analysis, processor evidence, paid demand, and independent security and qualified legal review; key-rotation design is required only if a future pseudonymous system is used.

## Consequences

- **Positive:** Smaller cost and privacy blast radius; explicit falsification gates; accurate separation of matches, confirmed errors, estimated avoidance, and realized savings; one canonical financial scenario.
- **Negative:** The benchmark moat and previous financial/roadmap claims are delayed or withdrawn. The pilot may show that customers will not pay or that accurate extraction is not economically viable.
- **Mitigations:** Use a six-month paid concierge-first pilot with 5 fiduciary design partners and 10–15 distinct SMEs; publish sample sizes and negative results; stop or pivot when the proposed gates fail. Require separate MADRs for any later technology introduction and `@cyber-security` review for security-impacting changes.
