# Flusswächter — Pilot Economics

> **Status:** Proposed v1 planning baseline; no customer telemetry exists.
> **Decision use:** Six-month audit-first pilot only. All fees, rates, and time ranges below are assumptions until invoiced, collected, or measured.
> **Tax:** Amounts are in CHF. Tax treatment requires qualified Swiss review. External fee wording: **CHF; any applicable taxes specified in the partner agreement**. No tax exemption is asserted here.

This is the active financial decision document for the pilot. It separates operator delivery economics from the PO's all-in net-benefit gate. It does not use the illustrative post-gate SaaS scenario as evidence.

## 1. Counting Rules

- **Paying account:** one Direct SME subscription or one fiduciary-office subscription.
- **Audited entity:** one distinct SME legal entity whose records are reviewed. A fiduciary mandate is one audited entity; repeated mandates for the same legal entity are deduplicated.
- **Wave 1:** 1–2 paid fiduciary accounts **and** 2–3 Direct SME accounts, with at most **6 audited entities** across all accounts.
- **Default Wave 1 model:** 1 fiduciary account with 3 mandates + 3 Direct SME accounts = **4 paying accounts and 6 audited entities**.
- **Alternative Wave 1 model:** 2 fiduciary accounts with 2 mandates each + 2 Direct SME accounts = **4 paying accounts and 6 audited entities**.
- **Wave 2:** joins in Month 3 only after the expansion gate. Target 5 fiduciary accounts and 10–15 total audited entities, subject to measured workload. Record actual Direct SME accounts and all denominators before enrollment.
- Wave 1 begins in Month 1 and continues through Month 6. Its Months 1–2 stage is the expansion-gate window, not the end of its participation.

### Evidence Status

| Input | V1 assumption | Actual | Evidence |
|---|---|---|---|
| Wave 1 / Wave 2 fees | Section 3 | Not yet invoiced or collected | Account and fee register in Section 6 |
| Operator minutes and shadow rates | Section 4 | Not yet measured | Time and COGS register in Section 6 |
| Fiduciary and SME partner time | Section 5 | Not yet measured | Time and COGS register in Section 6 |
| Per-mandate onboarding/fiduciary cash COGS (subset of direct expenses) | No numeric estimate approved | Not yet measured | Invoices and activity records in Section 6 |
| Other direct pilot expenses | No numeric estimate approved | Not yet measured | Receipts and processor invoices in Section 6 |
| Benefits and renewal | No outcome assumed | Not yet measured | Three benefit ledgers and Month-6 renewal register |

## 2. Cost Taxonomy and Decision Formulas

Use exactly these categories in both lenses:

- **Operator labor:** shadow-priced internal operator minutes at CHF 150/h (primary) or CHF 100/h (sensitivity), not an additional cash expense.
- **Fiduciary time and customer effort:** shadow-priced **unpaid** partner time at CHF 160/h and CHF 120/h respectively. If the same activity is paid in cash, use the evidenced cash cost instead and do not also value its minutes.
- **Direct pilot expenses:** every external cash cost directly attributable to the pilot and not already represented by time valuation, **including per-mandate onboarding/fiduciary cash COGS**, approved transfer/scanning, storage, alerts, billing, qualified review, and other direct costs. Exclude internal payroll and any cost already valued as time. Record direct expenses gross and require receipts or processor invoices; record reimbursements only in realized cash refunds/credits, never also as an expense adjustment.
- **Pilot fees:** amounts invoiced and collected from the partner; revenue in the operator lens and a participation cost in the all-in gate.

No cost may appear in two categories. Subtract each cash cost exactly once in each lens and value each unpaid time category once. Workload logs always retain actual minutes; the cash-versus-time valuation choice affects only the CHF formula. Never add the two lens results together, and do not allocate the legacy Y3 overhead plug to the pilot.

### Operator delivery contribution

`collected pilot fees − operator labor − direct pilot expenses`

### All-in pilot net benefit (PO gate)

`realized cash refunds/credits + verified avoided expenditure − pilot fees − operator labor − fiduciary time − customer effort − direct pilot expenses`

- `operator labor = operator minutes ÷ 60 × applicable operator shadow rate`.
- `fiduciary time = unpaid fiduciary minutes ÷ 60 × CHF 160/h`.
- `customer effort = unpaid SME minutes ÷ 60 × CHF 120/h`.
- Direct pilot expenses include cash delivery COGS; there is no separate cash-COGS subtraction.
- Allocate shared account costs to entities only with a documented, consistent allocation key. Report the paying-account result as primary; never double-count a benefit across mandates.
- **Unverified estimates are excluded** from this formula and from every ROI pass/fail decision.
- This is a program gate metric, not accounting profit or a customer-only return calculation.

## 3. Fee Inputs — V1 Assumptions

Wave 1 has one baseline in Month 1 and five recurring charges in Months 2–6. Wave 2 has one baseline in Month 3 and three recurring charges in Months 4–6. Both waves co-terminate at the Month-6 gate.

| Segment | Wave 1 baseline | Wave 1 recurring | Wave 1 total | Wave 2 baseline | Wave 2 recurring | Wave 2 total |
|---|---:|---:|---:|---:|---:|---:|
| Direct SME, one legal entity | CHF 350 | CHF 120 × 5 | **CHF 950** | CHF 500 | CHF 180 × 3 | **CHF 1,040** |
| Fiduciary, 3 active mandates | CHF 500 | CHF 100 × 5 × 3 | **CHF 2,000** | CHF 750 | CHF 150 × 3 × 3 | **CHF 2,100** |
| Fiduciary, 5 active mandates | Not in the default Wave-1 bundle | — | — | CHF 750 | CHF 130 × 3 × 5 | **CHF 2,700** |

General fiduciary formulas:

- Wave 1, up to 3 active mandates: `CHF 500 + CHF 500 × active mandates`.
- Wave 2, 1–4 active mandates: `CHF 750 + CHF 450 × active mandates`.
- Wave 2, 5 or more active mandates: `CHF 750 + CHF 390 × active mandates`.
- The Wave-2 volume-rate interpretation applies the CHF 130 monthly rate to **every** active mandate once the account reaches 5 mandates. This interpretation requires PO confirmation before external distribution.
- A partner joining after Month 3 receives only the remaining recurring reviews through Month 6. `prorated recurring fees = monthly rate × active mandates where applicable × remaining whole monthly reviews through Month 6`. `late-joiner total = applicable baseline/setup fee + prorated recurring fees`; any proration of the one-time baseline/setup fee must be explicit in the partner agreement. No late-joiner total is assumed here.
- Fees are decision inputs only when **invoiced and collected**, not when a prospect expresses interest.

### Default Wave-1 full-pilot fee scenario

`1 fiduciary account (CHF 2,000) + 3 Direct SME accounts (3 × CHF 950) = CHF 4,850`

This is an assumed billing scenario, not booked revenue.

## 4. Labor, COGS, and Expense Inputs

| Input | V1 planning value | Actual evidence required |
|---|---:|---|
| Operator shadow rate | CHF 150/h; CHF 100/h sensitivity | Approved rate decision plus minutes logged in all six categories |
| Fiduciary time valuation | CHF 160/h | Fiduciary minutes by mandate and activity |
| SME/customer time valuation | CHF 120/h | SME minutes by entity and activity |
| Operator minutes | **Not yet measured; no numeric estimate approved** | Per-account and per-entity setup and steady-state logs |
| Per-mandate onboarding/fiduciary cash COGS (subset of direct pilot expenses) | **Not yet measured; no numeric estimate approved** | Cash invoices plus onboarding, cleanup, review, support, reporting, and remediation records; exclude any activity already valued as time |
| Other direct pilot expenses | **Not yet measured; no numeric estimate approved** | Receipts/processor invoices for approved transfer/scanning, storage, alerts, billing, qualified review, and other external cash costs not already valued as time |

Mandatory operator time categories are `onboarding`, `data cleanup`, `candidate review`, `clarification/support`, `reporting`, and `remediation`. Log one-time setup separately from steady-state work, but include both in the **300-minute all-in weekly program cap**.

## 5. Partner-Time Assumptions

These ranges record partner effort, not measured telemetry. CHF valuations below apply only to unpaid time.

| Participant | Baseline month | Recurring effort | Derived full-pilot effort |
|---|---:|---:|---:|
| Direct SME, Wave 1 | 90–120 min | 20–30 min/month × 5 | **190–270 min (3.17–4.50 h)** |
| Direct SME, Wave 2 | 90–120 min | 20–30 min/month × 3 | **150–210 min (2.50–3.50 h)** |
| Fiduciary, 3-mandate bundle, Wave 1 | 2.5–3.5 h | 15–20 min/month/mandate × 3 × 5 | **6.25–8.50 h** |
| Fiduciary, 3-mandate bundle, Wave 2 | 2.5–3.5 h | 15–20 min/month/mandate × 3 × 3 | **4.75–6.50 h** |

Derived unpaid-time valuation examples, still assumptions:

- Wave-1 Direct SME time: **CHF 380–540 per entity** at CHF 120/h.
- Wave-1 three-mandate fiduciary bundle time: **CHF 1,000–1,360** at CHF 160/h.
- Default Wave-1 partner-time valuation across 3 Direct SMEs and one 3-mandate fiduciary bundle: **CHF 2,140–2,980**.

Partner-time valuation applies only to unpaid time. If the same activity is paid, use the evidenced cash amount in direct pilot expenses instead; never deduct both. Operator delivery contribution deducts direct pilot expenses exactly once.

## 6. Actual Pilot Register

Complete these registers from evidence during the pilot. “Not yet measured” is an explicit absence of evidence, not a zero.

### Account and fee register

| Account ID | Channel / wave | Audited entities | Baseline invoiced / collected | Recurring months invoiced / collected | Direct expenses / evidence |
|---|---|---:|---:|---:|---|
| Not yet enrolled | — | — | Not yet measured | Not yet measured | Not yet measured |

### Time and COGS register

| Account / entity | Activity category | Setup or steady-state | Operator min | Fiduciary min | SME min | Direct expense / evidence |
|---|---|---|---:|---:|---:|---|
| Not yet measured | onboarding / data cleanup / candidate review / clarification/support / reporting / remediation | Separate setup from steady-state | — | — | — | — |

### Benefit ledgers

| Ledger | Permitted evidence | Pilot value |
|---|---|---:|
| Realized cash refunds/credits | Refund/credit received or verifiably applied; bank/credit evidence | Not yet measured |
| Verified avoided expenditure | Documented action and like-for-like post-action reduction, with horizon and costs | Not yet measured |
| Unverified estimates | Assumptions and counterfactuals; reporting only | Not yet measured; **excluded from ROI** |

Do not count the same refund, credit, or avoided payment in more than one ledger or more than one entity.

### Renewal register

| Account ID | Channel | Renewal offered / date | Renewed / date | Evidence |
|---|---|---|---|---|
| Not yet measured | — | Not yet measured | Not yet measured | Not yet measured |

## 7. Gate Economics

### End of Wave 1 / expansion gate

Expand only when authorization and intake are complete, required sample checks pass, finding-quality evidence meets the ADR gate, collected fees are recorded, and **all-in operator time remains ≤300 minutes in every week**. Record steady-state minutes per active entity and use a conservative observed workload for the next cohort size. Small samples are inconclusive, not proof of ROI or renewal.

The referenced finding-quality rule is `adjudicated precision = TP ÷ (TP + FP)`. Customer Rejected (commercial exception) and Unverifiable cases are excluded from that ratio but reported separately with n. Scale-up of a finding type requires **≥90% precision on ≥30 adjudicated TP+FP candidates**; smaller n is inconclusive.

### Month-6 go/no-go gate

Fix denominators before enrollment. The proposed PO rule is:

- At least **40% of enrolled paying accounts** achieve positive all-in pilot net benefit, with a minimum of 2 accounts.
- At least **60% of enrolled paying accounts** renew, with a minimum of 3 accounts.
- Report overall and separately for Direct SME and fiduciary channels. A channel with fewer than 5 accounts is inconclusive for channel scale-up.
- Unverified estimates never count toward either result. Report actual n, unresolved cases, and all-in weekly hours.

## 8. Boundary

No application build, financial-verification script, real customer metric, tax conclusion, or numerical allocation of legacy overhead is produced by this document. The illustrative post-gate scenario and its unitemized overhead remainder are maintained separately in [FINANCIAL_MODEL.md](FINANCIAL_MODEL.md).
