# MADR-0001: Run a gated audit-first pilot and defer cross-SME price comparison

- **Status:** proposed
- **Date:** 2027-01-01
- **Deciders:** @architect; PO acceptance by @fpittelo is pending final review with the pilot economics and partner brief

## Context

Issue #1 found useful bank-statement data but unsupported savings, demand, financial-return, and anonymity claims. The repository contains concept documentation, not an application, customers, or measured outcomes. The smallest reversible next step is therefore a paid manual audit experiment, not a broad platform build.

The PO's 2027-01-01 remediation request refines that proposal into two waves, separates Direct SME accounts from fiduciary mandates, and requires operational metric definitions. Evidence and the original audit trail remain in [VALIDATION_REPORT.md](../../VALIDATION_REPORT.md). Normative commercial inputs are incorporated from [PILOT_ECONOMICS.md](../../PILOT_ECONOMICS.md).

**Prior documentation review does not constitute approval of changed scope, operational controls, external distribution, real-data processing, or software upload; each requires its designated gate.**

The required `docs/architecture/arc42/03-cross-cutting-and-security.md` baseline is absent. [#12](https://github.com/kvasir-inc/flusswaechter/issues/12) is the prerequisite for authoring and reviewing that baseline and the pre-outreach and real-data gates. Pre-specification @cyber-security review on 2027-01-01 permitted documentation-only drafting subject to these gates; it did not approve outreach, real data, or upload. The interim review inputs are `VALIDATION_REPORT.md` §5/§6 and the former `TECHNICAL_ARCHITECTURE.md` §8; they are not represented as arc42 compliance.

## Decision Drivers

- KIS/YAGNI: falsify the riskiest assumptions before implementation.
- Deterministic evidence, named human adjudication, and honest money semantics must precede any error or savings claim.
- Repeated monthly utility, paid value, renewal, per-entity cost, and all-in operator load are unmeasured.
- Direct SME and fiduciary channels must be tested without confusing paying accounts with audited legal entities.
- Manual files still require secure handling; removing an external LLM does not remove processor, malware, privacy, or confidentiality risks.
- Cross-SME comparison reuse requires a separate purpose, legal basis, comparability evidence, and privacy review.
- Security-impacting changes require @cyber-security review; technology introductions require separate ADRs.

## Considered Options

### Option 1: Build the broad platform

- Pros: Implements the original vision quickly.
- Cons: Builds on unverified demand and unsafe finding semantics, with the largest cost and privacy blast radius.

### Option 2: Start directly with 5 fiduciaries and 10–15 SMEs

- Pros: Reaches the target cohort sooner.
- Cons: Exposes too many entities before intake, accuracy, and workload are measured; small samples would still not prove market demand.

### Option 3: Run a staged, paid audit-first pilot

- Pros: Tests both channels with a capped initial cohort, repeated monthly reviews, explicit expansion evidence, and separate financial and security gates.
- Cons: Delays scale, requires manual work and disciplined logging, and may produce an inconclusive or no-go result.

### Option 4: Stop now

- Pros: Avoids further spending and data processing.
- Cons: Discards a plausible problem before a small reversible test.

## Decision Outcome

Chosen option: **Option 3 — staged, paid audit-first pilot**, because it is the smallest reversible design that can test accuracy, repeated utility, paid value, and operating economics while limiting data exposure.

### Scope and Cadence

- **Wave 1 Month 1:** historical baseline audit. **Months 2–6:** recurring monthly statement review. The end-of-Month-2 expansion review does not end Wave-1 participation.
- **Wave 2 Month 3:** baseline/setup for expansion partners. **Months 4–6:** three recurring monthly reviews. Both waves co-terminate at the Month-6 go/no-go and renewal gate. Later joiners prorate the remaining months through Month 6.
- In scope: deterministic normalization, booking-level technical deduplication, duplicate candidates, observed payment changes, recurring-charge inventory, source citations, human adjudication, and optional alerts based only on user-confirmed explicit dates.
- No external LLM processing is approved for any pilot data or workflow, including extraction, normalization, classification, explanation, support, or finding assignment. No automated tax, legal, FX, seat-usage, or recoverability verdicts; no recovered-CHF headline; no mobile capture, public comparison index, or cross-SME data reuse.

| Input | Approved pilot boundary |
|---|---|
| `camt.053` XML | Primary manual e-banking export. Availability, history, and field population vary by bank/product/account; activation may be required and some exports may be prospective only. |
| `camt.054` | Conditional and sample-tested only when collective bookings are reported separately and the file is needed for interpretation. It does not alone prove underlying transactions or duplicates. |
| Standard bank CSV | Verified Month-1 historical fallback only, after encoding/delimiter/date/decimal/sign/reference mapping and count/total reconciliation. Months 2–6 use requires separate documented approval. |
| AP, invoice, credit-note, and contract PDFs | Supporting evidence only; never bank-statement substitutes. |
| Live bank connections (EBICS, bLink, APIs), PDF bank/credit-card statements, accounting/ERP write-back | Out of scope. |

Before the applicable baseline/setup—Month 1 for Wave 1 and Month 3 or the actual later joining date for Wave 2—check one sample for the exact bank/product/version/export profile. This establishes feasibility only; every file requires safety and structural validation, and every changed bank, version, or profile requires separate sample evidence.

### Cohort and Expansion Gate

- **Paying account:** one Direct SME or fiduciary-office subscription.
- **Audited entity:** one distinct SME legal entity; deduplicate repeated mandates for the same entity.
- **Wave 1:** 1–2 paid fiduciary accounts **and** 2–3 Direct SME accounts, with at most **6 audited entities** in total. Default model: 1 fiduciary account with 3 mandates + 3 Direct SME accounts = **4 paying accounts / 6 audited entities**. Alternative model: 2 fiduciary accounts with 2 mandates each + 2 Direct SME accounts = **4 paying accounts / 6 audited entities**.
- **Wave 2:** target 5 fiduciary accounts and 10–15 total audited entities only to the extent measured workload fits the cap. Record actual Direct SME accounts, paying-account denominators, and entity denominators before enrollment.

At the end of Month 2, expand only if all of the following are evidenced:

1. Verified mandate/authority, legal basis, access roster, retention records, and required processor review are complete for every active entity.
2. Intake and field-completeness reports exist for each bank/product/version/profile; material missing-field classes have a manual fallback within the workload cap.
3. Finding-quality evidence meets the applicable precision gate below; a type with insufficient n is inconclusive and cannot be scaled on that evidence.
4. Fees are invoiced and collected, not merely proposed.
5. All-in operator time is at most **300 minutes in every week**, including setup, and steady-state minutes per active entity are recorded. Use a conservative observed per-entity workload for the next cohort size; onboarding weeks must also remain within the cap.

Wave 1 expansion is only an **intake/precision/workload/paid-fee gate**, not proof of final ROI or renewal. Each cohort expansion requires separate PO and security/privacy approval after acceptance of the expansion evidence and **before any new entity's data is received**. Failure narrows, pivots, or stops the pilot. Expansion is never automatic.

### Finding Adjudication and Precision

Name an authorized adjudicator for each mandate before review. The operator may recommend a classification but may not confirm their own candidate. Record the adjudicator's role, evidence, rationale, and classification in the restricted pilot register.

| Finding type | Minimum documentary proof |
|---|---|
| Duplicate candidate | Booked bank entries plus AP invoice/credit/payment-run context; evaluate reversals, installments, refunds, references, and separate service periods. |
| Observed payment change | Historical/current bank entries plus contract, invoice, or notice with SKU, quantity, service period, currency, tax, and discounts where applicable. |
| Recurring-charge inventory | Bank recurrence plus contract/invoice evidence. Recurrence alone does not prove unused seats or avoidable spend. |
| Explicit renewal date | Complete contract/amendments and user confirmation of the explicit date and notice rules; never infer a binding deadline from recurrence. |

Use exactly four mutually exclusive classifications:

| Classification | Decision rule |
|---|---|
| **Confirmed True Positive (TP)** | Required evidence confirms only that the predefined technical finding rule is met and no commercial exception applies. It does not alone establish an error, unauthorized payment, avoidable or recoverable expenditure, a legal/tax conclusion, or realized savings. |
| **Confirmed False Positive (FP)** | Evidence demonstrates that the candidate does not meet the predefined technical finding rule. |
| **Customer Rejected (commercial exception)** | Evidence supports the candidate, but the customer documents a decision not to act for commercial reasons. This is always Customer Rejected, never FP; it is not a confirmed error and is excluded from ROI pass/fail. |
| **Unverifiable** | Evidence is missing or conflicting. This is the default when proof is insufficient; it is not “no finding.” |

Report TP, FP, commercial exceptions, and Unverifiable counts separately **per finding type**, with reviewed n and unresolved n. Calculate:

- `adjudicated precision = TP ÷ (TP + FP)`;
- `conservative reviewed ratio = TP ÷ all reviewed candidates` as a secondary disclosure.

Commercial exceptions and Unverifiable cases are excluded from the first ratio but never hidden from the reports. Scale-up of a finding type requires **at least 90% adjudicated precision on at least 30 TP+FP candidates** and no unresolved severe falsely confirmed error. Smaller samples are inconclusive. Do not pool unlike finding types to mask a failing or insufficient type.

### Net-Benefit Accounting

Maintain three separate ledgers:

1. **Realized cash refunds/credits:** cash received or a credit verifiably applied, supported by bank/credit evidence.
2. **Verified avoided expenditure:** a documented action followed by a measured like-for-like reduction, with horizon and costs stated.
3. **Unverified estimates:** assumptions and counterfactuals, reported separately and **excluded from ROI pass/fail**.

The all-in pilot gate formula is:

`realized cash refunds/credits + verified avoided expenditure − pilot fees − operator labor − fiduciary time − customer effort − direct pilot expenses`

Use the rates, cost taxonomy, and evidence registers in [PILOT_ECONOMICS.md](../../PILOT_ECONOMICS.md). Direct pilot expenses are the single external-cash category and include cash delivery COGS not already valued as time; operator labor and unpaid partner time are separate shadow-cost categories. Record direct expenses gross and reimbursements only in realized cash refunds/credits, never also as an expense adjustment. Never subtract the same cost twice or value the same activity as both cash and time. `Operator delivery contribution = collected pilot fees − operator labor − direct pilot expenses`. Do not double-count the same outcome across ledgers, accounts, or entities, and never add the operator and all-in lens results together.

### All-In Workload Cap

Log operator, fiduciary, and SME time per account/entity in these mandatory operator categories: `onboarding`, `data cleanup`, `candidate review`, `clarification/support`, `reporting`, and `remediation`.

- Report one-time setup separately from steady-state work per active entity.
- Include both in the **300-minute all-in weekly program cap**; setup must not be hidden from the cap.
- Include time/COGS logs in the confidential pilot-record controls below.

### Commercial Baseline

The normative v1 fees, shadow rates, partner-time ranges, proration formulas, and evidence registers are incorporated from [PILOT_ECONOMICS.md](../../PILOT_ECONOMICS.md); they are assumptions, not telemetry. Wave-2 totals are **CHF 1,040 per Direct SME**, **CHF 2,100 per 3-mandate fiduciary**, and **CHF 2,700 per 5-mandate fiduciary**. External fee wording is **CHF; any applicable taxes specified in the partner agreement**. Tax treatment requires qualified review; no tax exemption or certified treatment is claimed.

### Security, Privacy, and Distribution Gates

Storage, email, support, billing, backup, and other processors may still process data despite the prohibition on external LLM processing. Hosting locations, remote access, subprocessors, and cross-border transfers must be verified and disclosed before distribution or real-data processing.

**Documentation sprint:** archiving, internal rewrites, specifications, synthetic/redacted tests, and an undistributed draft brief only.

**External outreach:** additionally requires completion of the applicable [#12](https://github.com/kvasir-inc/flusswaechter/issues/12) pre-outreach gate, PO sign-off, qualified privacy/legal review of the actual claims, and a verified data-flow/processor inventory. The inventory and review must cover hosting, backup/log locations, remote support, onward subprocessors, and cross-border transfers, including applicable nFADP adequacy/exception and information duties. Interim review inputs must not be represented as arc42 compliance. Until then, every partner-brief page remains **DRAFT — DO NOT DISTRIBUTE**.

**Before any real file:** require an approved transfer channel, quarantine, malware scanning, file-type/size/resource limits, and controlled processing on managed systems, including supporting PDFs. XML parsing must disable DTDs, external entities, external schema resolution, and active transformations, with depth/size/time limits. CSV profiles must define encoding, delimiter, dates, decimals, signs, and references; reconcile counts/totals; reject ambiguous mappings; and sanitize spreadsheet-formula prefixes in derived exports while preserving source evidence read-only.

**Hashes support file identity/integrity only; they do not prove source authenticity, completeness, provenance, or malware safety.**

**Real-data processing:** additionally requires all applicable controls to be implemented and tested, with evidence accepted through the designated security/privacy gate, before separate explicit approval. Real-data approval must also fix the minimum authorized historical lookback and data categories; unspecified or unlimited history is prohibited. Approval follows the arc42/manual-workflow STRIDE baseline, verified SME mandate and fiduciary authority, applicable legal basis, documented controller/processor roles, and qualified privacy/legal review. Authorization must cover purposes, data categories, named recipients/adjudicator, alerts, retention/deletion, processors/cross-border access, withdrawal, confidentiality, and prohibition of cross-SME comparison reuse.

Implement encrypted transport and storage, named mandate-to-person rosters, MFA, least privilege, managed devices, access logging/revocation/review, and per-category retention/deletion across local downloads, primary storage, exports, email, logs, replicas, backups, and processors, including restore/re-deletion handling. Inventory each processor's legal entity, service, data categories, storage/backup/log locations, remote support, subprocessors, contracts, retention, and deletion capability. These controls remain proposals until implemented and tested.

Bank/CAMT/CSV/XML files, AP/contract PDFs, normalized bookings, finding and adjudication registers, account/fee and benefit ledgers, renewal records, time/COGS logs, reports, exports, and access/email logs are confidential and potentially personal. Apply the same named-roster, purpose-limitation, processor, and retention/deletion controls to all of them, and prohibit cross-SME comparison reuse.

Optional alerts are revocable and based only on user-confirmed explicit dates. Subject/body must exclude IBANs, amounts, vendor/mandate details, and document content; use an opaque notification and authorized retrieval channel. Verify recipients, inventory email metadata/logs, and never use ordinary email for source-file transfer.

External materials must not claim end-to-end Swiss hosting or residency, that data never leaves Switzerland/EEA, anonymity, non-reversibility, nFADP compliance, zero retention, immediate deletion, or bank-level security. Any future factual hosting, retention, or deletion statement requires verified evidence and separate approval.

**Software upload:** additionally requires a separate architecture/technology ADR and security review, STRIDE, authentication/authorization, server-side cross-tenant isolation tests, short-lived signed uploads/downloads, strict output encoding, hardened file parsing/scanning, and deletion verification across all platform stores and backups.

### Final Month-6 Gate

Fix denominators before enrollment and report actual n. The proposed PO rule is:

- At least **40% of enrolled paying accounts** achieve positive realized net benefit under the all-in formula above, minimum 2 accounts.
- At least **60% of enrolled paying accounts** renew, minimum 3 accounts.
- Report overall and separately for Direct SME and fiduciary channels; a channel with fewer than 5 accounts is inconclusive for channel scale-up.
- Unverified estimates never count. Finding-quality and 300-minute weekly-cap gates also apply.

Continue, narrow, pivot, or stop according to the evidenced result; small samples are not market-wide proof.

## Consequences

- **Positive:** Smaller cost/privacy blast radius; both channels tested; repeated utility measured; explicit adjudication, money, workload, and expansion rules; active pilot economics separated from illustrative post-gate scenarios.
- **Negative:** Scale is delayed; manual work and logging are mandatory; conditional input profiles add onboarding effort; several results may remain inconclusive; the pilot may fail.
- **Mitigations:** Cap Wave 1, use synthetic/redacted tests in the documentation sprint, preserve separate outreach/real-data/upload gates, and stop or narrow when evidence is insufficient.
- **Publication:** Report actual n and negative results in restricted pilot records. Any external publication requires a separate PO and privacy/disclosure review, including aggregation or suppression where necessary. No participant-level or row-level finding, benefit, fee, renewal, time, or adjudication record may be published or reused for cross-SME comparison.
- **Documentation control:** CI may check Markdown hygiene and deprecated-phrase drift only; it must not be represented as financial, legal, security, or product validation.
