# Flusswächter — Pilot Partner Brief

> **DRAFT — DO NOT DISTRIBUTE**
> **V1 commercial assumptions; final PO confirmation is required.**

Flusswächter is a proposed manual, deterministic audit pilot for Swiss SMEs and fiduciaries. It tests whether source-cited payment candidates are accurate, useful, and economically worthwhile. No outcome or saving is guaranteed.

## Scope and Schedule

- **Wave 1:** Month 1 historical baseline, then recurring monthly statement review in Months 2–6. The end-of-Month-2 expansion review does not end Wave-1 participation.
- **Review scope:** booking-level duplicate candidates, observed payment changes, recurring-charge inventory, source citations, and named human adjudication. Optional alerts use only user-confirmed explicit dates.
- **Wave 2:** baseline/setup in Month 3, then three recurring reviews in Months 4–6. Both waves end at the Month-6 go/no-go and renewal gate.
- **Out of scope:** live bank connections (EBICS, bLink, APIs), PDF bank or credit-card statements, accounting/ERP write-back, automated tax/legal verdicts, and guaranteed-recovery claims. AP, invoice, credit-note, and contract PDFs are supporting evidence only. No external LLM processing is approved for any pilot data or workflow.

### Cohort and Expansion

Wave 1 has **1–2 paid fiduciary accounts and 2–3 Direct SME accounts**, counted separately, with at most **6 audited legal entities**. The default is 4 paying accounts / 6 entities. Expansion requires complete intake, applicable finding-quality evidence, collected fees, all-in operator time **≤300 minutes/week including setup**, and separate PO and security/privacy approval before any new entity's data is received. It is not proof of final ROI or renewal.

Wave 2 targets **5 fiduciary accounts and 10–15 total audited entities**, only where measured workload fits that cap. Actual account/entity denominators are fixed before enrollment. Month-6 continue/narrow/pivot/stop decisions use actual sample sizes, all-in net benefit, renewal, and workload; small samples are inconclusive.

## Accepted Inputs

| Input | Condition |
|---|---|
| `camt.053` XML | Primary manual e-banking export. Availability, history, and fields vary by bank/product/account; activation may be required and some exports may be prospective only. |
| `camt.054` | Only when collective bookings are reported separately and interpretation requires it; sample-tested. It does not alone prove underlying transactions or duplicates. |
| Standard bank CSV | Verified Month-1 historical fallback only, after field mapping and count/total reconciliation. Months 2–6 use requires separate approval. |
| AP/invoice/credit-note/contract PDF | Supporting evidence only; never a bank-statement substitute. |

Before the applicable baseline/setup—Month 1 for Wave 1 and Month 3 or the actual later joining date for Wave 2—check one sample for the exact bank/product/version/export profile. This establishes feasibility only; every file requires safety and structural validation, and every changed bank, version, or profile requires separate sample evidence.

## Data Handling and Swiss nFADP Posture

Bank/CAMT/CSV/XML files, AP/contract PDFs, normalized bookings, finding/adjudication registers, account/fee and benefit ledgers, renewal records, time/COGS logs, reports, exports, and access/email logs are confidential and potentially personal. They are used only for the participating mandate's own audit. Proposed controls include verified SME mandate and fiduciary authority, applicable legal basis and controller/processor roles, named access rosters, MFA, least privilege, managed devices, encrypted transfer/storage, quarantine, malware scanning, and per-category retention/deletion across downloads, storage, exports, email, logs, backups, and processors.

Storage, email, support, billing, backup, and other processors may still process data despite the prohibition on external LLM processing. Hosting locations, remote access, subprocessors, and cross-border transfers must be verified and disclosed before distribution or real-data processing. **Controls are not represented as operational until implemented and tested.** Real-data approval requires accepted implemented/tested-control evidence and fixes the minimum authorized historical lookback and data categories; unspecified or unlimited history is prohibited. Completion of the applicable [#12](https://github.com/kvasir-inc/flusswaechter/issues/12) pre-outreach gate and qualified privacy/legal review remain prerequisites; no legal or arc42 compliance certification is claimed.

**Prior documentation review does not constitute approval of changed scope, operational controls, external distribution, real-data processing, or software upload; each requires its designated gate.**

Optional alerts are revocable and use opaque subject/body text without IBANs, amounts, vendor/mandate details, or document content. Retrieval requires an authorized channel; ordinary email is never used for source-file transfer.

## V1 Fees and Partner Time

Wave 1 has five recurring charges in Months 2–6. Wave 2 has three in Months 4–6. Later joiners receive only remaining whole monthly reviews through Month 6; recurring fees are prorated accordingly, and any setup-fee proration must be explicit in the agreement.

| Segment | Wave 1 total | Wave 2 total |
|---|---:|---:|
| Direct SME, one entity | CHF 350 + 5 × CHF 120 = **CHF 950** | CHF 500 + 3 × CHF 180 = **CHF 1,040** |
| Fiduciary, 3 active mandates | CHF 500 + 5 × 3 × CHF 100 = **CHF 2,000** | CHF 750 + 3 × 3 × CHF 150 = **CHF 2,100** |
| Fiduciary, 5 active mandates | Not in the default Wave-1 bundle | CHF 750 + 3 × 5 × CHF 130 = **CHF 2,700** |

Other mandate counts: `Wave 1 (m≤3): CHF 500 + CHF 500 × m`; `Wave 2: CHF 750 + CHF 450 × m (m≤4) or CHF 750 + CHF 390 × m (m≥5)`. The v1 volume rate applies to every active mandate at 5+; final PO confirmation is required. Fees count only when invoiced and collected.

**CHF; any applicable taxes specified in the partner agreement.** Tax treatment requires qualified review; no exemption or certified treatment is claimed.

| Participant | Baseline month | Recurring effort |
|---|---:|---:|
| Direct SME, Wave 1 | 90–120 min | 20–30 min/month × 5 (Months 2–6) |
| Direct SME, Wave 2 | 90–120 min | 20–30 min/month × 3 (Months 4–6) |
| Fiduciary, 3 mandates, Wave 1 | 2.5–3.5 h | 15–20 min/month/mandate × 3 × 5 |
| Fiduciary, 3 mandates, Wave 2 | 2.5–3.5 h | 15–20 min/month/mandate × 3 × 3 |

These fees and time ranges are **assumptions, not telemetry**. Actual invoice, collection, benefit, renewal, and time evidence is recorded in [PILOT_ECONOMICS.md](PILOT_ECONOMICS.md). Scope, adjudication, security, and gates are defined in [MADR-0001](docs/adr/0001-gated-audit-first-pilot.md).
