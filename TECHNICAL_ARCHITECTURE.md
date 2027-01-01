# Flusswächter — Pilot Technical Architecture

> **Status:** Proposed manual-pilot boundary, not implementation approval. No application or technology provider is selected. ADR-0001 remains proposed.
>
> **Prior documentation review does not constitute approval of changed scope, operational controls, external distribution, real-data processing, or software upload; each requires its designated gate.**

## 1. Design Contract

The pilot is a deterministic, human-adjudicated review service:

1. Normalize only the accepted export profile and supporting evidence.
2. Generate booking-level candidates with versioned deterministic rules.
3. Cite the source records for every candidate.
4. Require a named adjudicator to classify the evidence.
5. Keep the four finding classifications, realized cash refunds/credits, verified avoided expenditure, and unverified estimates separate. Confirmed True Positive establishes only technical rule satisfaction, not error, unauthorized payment, recoverability, or realized savings.

No external LLM processing is approved for any pilot data or workflow, including extraction, normalization, classification, explanation, support, or finding assignment. No live bank connection, accounting/ERP write-back, automated tax/legal verdict, cross-SME data reuse, or recovered-CHF headline is in the pilot.

## 2. Building Blocks

| Block | Responsibility | Boundary |
|---|---|---|
| Approved intake channel | Transfer files from the authorized mandate contact to a restricted pilot location | Ordinary email is not a source-file channel. |
| Quarantine and file safety | Malware scanning, file-type/size/resource limits, managed processing | Required before any real file, including PDFs. |
| Export-profile validation | Structural and semantic checks for the exact bank/product/version/profile | A one-file entry sample establishes feasibility only; every file is validated. |
| Deterministic normalizer | Versioned booking, date, amount, currency, direction, reference, and recurrence normalization | No universal bank-field or CSV dictionary is assumed. |
| Candidate rules | Duplicate candidates, observed payment changes, recurring-charge inventory, explicit-date capture | Candidates and Confirmed True Positive classifications establish only technical rule satisfaction, not error, unauthorized payment, recoverability, or realized savings. |
| Evidence and adjudication register | Source citations, named adjudicator, rationale, four classifications | Missing or conflicting evidence defaults to Unverifiable. |
| Benefit and time registers | Three separate benefit ledgers and six mandatory time categories | Unverified estimates never enter ROI pass/fail. |
| Retention and deletion | Per-category expiry and verified deletion across every store and processor | Includes downloads, exports, email, logs, replicas, backups, and restore handling. |

The operational classifications, precision formula, benefit formula, cohort denominators, and gates are normatively defined in [MADR-0001](docs/adr/0001-gated-audit-first-pilot.md); commercial inputs and actual-evidence registers are in [PILOT_ECONOMICS.md](PILOT_ECONOMICS.md).

## 3. Manual Runtime Sequence

1. Verify SME mandate, fiduciary authority, legal basis, controller/processor roles, named recipients, and purpose limitation.
2. Inventory the actual storage, email, support, billing, backup, remote-access, subprocessors, locations, and cross-border access before transfer.
3. Receive the file through the approved channel into quarantine; scan and enforce file limits.
4. Validate the exact export profile and reconcile counts/totals where applicable.
5. Normalize bookings deterministically and generate source-cited candidates.
6. Obtain missing AP/contract context and record the named adjudicator's classification and rationale.
7. Update the appropriate benefit ledger and all-in time logs without double-counting.
8. Issue the report through the authorized channel, then apply the documented retention/deletion schedule.

## 4. Input Profiles

| Profile | Use | Required verification |
|---|---|---|
| `camt.053` XML | Primary statement input | Before the applicable baseline/setup—Month 1 for Wave 1 and Month 3 or the actual later joining date for Wave 2—check one sample for the exact bank/product/version/export profile; availability, activation, history, and field population confirmed for that profile. |
| `camt.054` | Conditional supporting input for separately reported collective bookings | Separate sample evidence; never sufficient alone to prove underlying transactions or duplicates. |
| Standard bank CSV | Month-1 historical fallback only | Encoding, delimiter, dates, decimals, signs, references, ambiguous-mapping rejection, and count/total reconciliation. Recurring use needs separate approval. |
| AP/invoice/credit-note/contract PDF | Supporting evidence | Malware/file controls and human evidence review; not a bank-statement substitute. |

Bank availability and history vary. Activation may be required and some exports may be prospective only. The applicable baseline/setup sample establishes feasibility only; every file requires safety and structural validation, and every changed bank, version, or profile requires separate sample evidence.

## 5. File and Data Controls

Before **any real file**, use an approved transfer channel, quarantine, malware scanning, file-type/size/resource limits, and controlled processing on managed systems.

- XML parsing disables DTDs, external entities, external schema resolution, and active transformations, with depth/size/time limits.
- CSV profiles reject ambiguous mappings and reconcile counts/totals. Derived CSV exports sanitize spreadsheet-formula prefixes while source evidence remains read-only.
- **Hashes support file identity/integrity only; they do not prove source authenticity, completeness, provenance, or malware safety.**
- Implement encrypted transport and storage, named mandate-to-person rosters, MFA, least privilege, managed devices, access logging/revocation/review, and the specified retention/deletion controls.
- Retention periods and deletion triggers are defined per data category and verified across local downloads, primary storage, exports, email, logs, replicas, backups, and processors, including restore/re-deletion.
- Optional alerts are revocable and based only on user-confirmed explicit dates. Subject/body excludes IBANs, amounts, vendor/mandate details, and document content; retrieval uses an authorized channel. Email metadata/logs enter the processor and retention inventories.

Bank/CAMT/CSV/XML files, AP/contract PDFs, normalized bookings, finding and adjudication registers, account/fee and benefit ledgers, renewal records, time/COGS logs, reports, exports, and access/email logs are confidential and potentially personal. Apply the same named-roster, purpose-limitation, processor, and retention/deletion controls to all of them, and prohibit cross-SME comparison reuse.

These controls remain proposals until implemented and tested. External materials must not claim end-to-end Swiss hosting or residency, that data never leaves Switzerland/EEA, anonymity, non-reversibility, nFADP compliance, zero retention, immediate deletion, or bank-level security. Any future factual hosting, retention, or deletion statement requires verified evidence and separate approval.

## 6. Stage Gates

| Stage | Required evidence |
|---|---|
| Documentation sprint | Internal rewrites, specifications, synthetic/redacted tests, and undistributed drafts only. |
| External outreach | Completion of the applicable #12 pre-outreach gate, PO sign-off, qualified privacy/legal review of actual claims, and verified data-flow/processor inventory covering hosting, backup/log locations, remote support, onward subprocessors, cross-border transfers, and applicable nFADP duties. |
| Real-data processing | Separate explicit approval after the arc42/manual-workflow STRIDE baseline, verified authority/legal basis/roles, implemented and tested controls with evidence accepted through the designated security/privacy gate, processor/cross-border review, and qualified privacy/legal review. Approval fixes minimum authorized historical lookback and data categories; unspecified or unlimited history is prohibited. |
| Software upload | Separate architecture/technology ADR and security review, STRIDE, authentication/authorization, server-side cross-tenant isolation tests, short-lived signed transfers, strict output encoding, hardened parsing/scanning, and deletion verification. |

Each cohort expansion requires separate PO and security/privacy approval after acceptance of the expansion evidence and before any new entity's data is received. Actual n and negative results stay in restricted pilot records. Any external publication requires separate PO and privacy/disclosure review, including aggregation or suppression where necessary; no participant-level or row-level finding, benefit, fee, renewal, time, or adjudication record may be published or reused for cross-SME comparison.

The required `docs/architecture/arc42/03-cross-cutting-and-security.md` baseline is currently absent and tracked in [#12](https://github.com/kvasir-inc/flusswaechter/issues/12) as a pre-outreach and real-data prerequisite. Former platform material is quarantined in the [historical archive](docs/archive/README.md). The historical evidence and reasons for the pivot remain in [VALIDATION_REPORT.md](VALIDATION_REPORT.md).
