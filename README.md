# Flusswächter — Audit-First Pilot

> **Status:** Proposed documentation baseline; no application, paying cohort, or measured outcomes. ADR-0001 remains proposed. Distribution and real-data processing require separate gates.

Flusswächter tests manual, deterministic review of bank exports and supporting documents for accurate, useful payment candidates and realized net value.

## Pilot Scope

- **Wave 1:** Month 1 baseline, then recurring review in Months 2–6. **Wave 2:** Month 3 baseline/setup, then three reviews in Months 4–6 after the expansion gate.
- **Checks:** duplicate candidates, payment changes, recurring-charge inventory, citations, and human adjudication. Optional alerts use only user-confirmed explicit dates.
- The four finding classifications, realized cash refunds/credits, verified avoided expenditure, and unverified estimates remain separate. Confirmed True Positive establishes only technical rule satisfaction, not error, unauthorized payment, recoverability, or realized savings.

### Accepted Inputs

- `camt.053` XML (primary); `camt.054` (only for separately reported collective bookings needed for interpretation, sample-tested); standard CSV (verified Month-1 fallback only; recurring use needs separate approval); AP/invoice/credit-note/contract PDFs (supporting evidence only).
- Availability and history vary; activation may be required and exports may be prospective only. Before the applicable baseline/setup—Month 1 for Wave 1 and Month 3 or the actual later joining date for Wave 2—check one sample for the exact bank/product/version/export profile. This establishes feasibility only; every file requires safety and structural validation, and every changed bank, version, or profile requires separate sample evidence.
- Out of scope: live bank connections, PDF bank/credit-card statements, accounting/ERP write-back, automated tax/legal verdicts, and cross-SME data reuse. No external LLM processing is approved for any pilot data or workflow.

## Cohort and Gates

- **Wave 1:** 1–2 paid fiduciary accounts **and** 2–3 Direct SME accounts, capped at **6 audited entities**.
- **Expansion:** requires intake, finding-quality, collected-fee, and workload evidence, plus separate PO and security/privacy approval before new entity data. All-in operator work is capped at **300 minutes/week**, including setup.
- **Wave 2:** target 5 fiduciary accounts and 10–15 total audited entities only where workload fits. Month 6 continues, narrows, pivots, or stops using actual n, all-in net benefit, renewal, and workload.

## Data Handling

All pilot files, normalized data, findings/adjudications, fees/benefits, renewals, time/COGS, reports/exports, and access/email logs are confidential and potentially personal. Proposed controls include verified authority/legal basis/roles, named MFA rosters, least privilege, managed devices, encryption, quarantine/scanning, processor/cross-border inventory, and verified deletion across all copies.

Controls are **not operational until implemented and tested**. Real-data approval accepts that evidence and fixes minimum authorized historical lookback and data categories; unlimited history is prohibited. Storage, email, support, billing, and backup processors may still process data. Swiss nFADP posture requires documented roles, processor terms, cross-border assessment, and qualified privacy/legal review; no compliance certification is claimed.

## Active Documents

- [MADR-0001](docs/adr/0001-gated-audit-first-pilot.md) · [PILOT_ECONOMICS](PILOT_ECONOMICS.md) · [TECHNICAL_ARCHITECTURE](TECHNICAL_ARCHITECTURE.md)
- [FINANCIAL_MODEL — post-gate notice only](FINANCIAL_MODEL.md) · [VALIDATION_REPORT — historical audit trail](VALIDATION_REPORT.md) · [Pilot partner brief — DRAFT — DO NOT DISTRIBUTE](PILOT_PARTNER_BRIEF.md)

External partner material remains undistributed until the applicable [#12 pre-outreach gate](https://github.com/kvasir-inc/flusswaechter/issues/12), PO sign-off, and qualified privacy/legal and processor/claims reviews are complete.
