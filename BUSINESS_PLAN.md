# Flusswächter — Executive Business Plan
**Repository:** [`kvasir-inc/flusswaechter`](https://github.com/kvasir-inc/flusswaechter) · **Canonical name:** `Flusswächter`
**Status:** Historical business hypothesis corrected on 2026-12-31. **Current decision:** gated audit-first pilot; benchmark and broad platform deferred. See [VALIDATION_REPORT.md](VALIDATION_REPORT.md) and [MADR-0001](docs/adr/0001-gated-audit-first-pilot.md).
**Companion documents:** [README](README.md) · [Value Proposition](VALUE_PROPOSITION.md) · [Market Potential](MARKET_POTENTIAL.md) · [Technical Architecture](TECHNICAL_ARCHITECTURE.md) · [Financial Model](FINANCIAL_MODEL.md) · [Wargaming Record](WARGAMING_CONSENSUS.md)
**Evidence note:** The panel score is historical, not independent validation. The inline `round5_market_analyst.md` artifact is unavailable and is not relied upon. Sections describing later phases, GTM scale, and agent-run operations are unvalidated hypotheses, not committed scope.

---

## 1. Executive Summary

**Flusswächter** is a proposed manual statement-review product for Swiss SMEs and fiduciaries. The first test is limited to `camt.053`, matching AP/contract documents, duplicate candidates, observed payment changes, recurring-charge inventory, source citations, and human confirmation.

- **Buyer hypothesis:** Swiss SMEs and their fiduciaries; employee-band counts are not FTE measurements and commercial reach is unverified.
- **Current decision:** run a small paid audit-first pilot. Peer benchmarks are deferred because comparability, distinct-contributor supply, privacy, and paid demand are unproven. Adjacent products already overlap detection, benchmarking, and fiduciary workflows.
- **Economics:** CHF 79 / 149 / 249 are pricing hypotheses. The canonical Y3 scenario derives CHF 233,890.50 recognized revenue and CHF 199,211.48 pre-tax scenario profit, not net income or a forecast. Margins, CAC, churn, and founder hours are unmeasured.
- **Boundary:** no funds custody or vendor contact is proposed. Regulatory, tax, privacy, and comparative-publication claims require qualified review; no blanket “clean” certification is made.

**Testable thesis:** a narrow, source-cited review can produce accurate candidates and realized net value for a small paid cohort before any broader platform or benchmark investment.

---

## 2. Problem & Market Timing

### 2.1 Pain Evidence and Hypotheses
- Late-payment statistics may describe receivables friction, but they do not establish duplicate payments, unused licenses, or recoverable indirect-spend leakage.
- Zylo reports **36% unused licenses against industry-recommended utilization**, not 54% actual usage; it is vendor-controlled enterprise evidence, not Swiss SME evidence `[E]`. Other cited recovery percentages lack retrievable methodology `[U]`.
- CHF 80k–400k recurring spend and 2–5% leakage are **[A]**. Arithmetic gives CHF 1.6k–20k potential exposure, not proven recoverable cash or a provable return.
- Fiduciary demand, current manual effort, and CHF 150–250/hr value are **[A]** until interviewed and observed.

### 2.2 Why now (2026–2027)
1. **ISO 20022 provides a useful common message family:** SIX defines `camt.053` and `camt.054`, but field optionality, delivery frequency, bank implementation, and CSV exports vary. Coverage and completeness must be tested per bank/product.
2. **LLM extraction made vendor-name normalization cheap** — the exact step that made cross-client aggregation infeasible for Excel-era tools.
3. **SaaS/subscription sprawl is peaking** (30–50+ tools per SME `[A]`), and 2026's price-list volatility (PSP fees, insurance premiums, energy) makes drift a recurring, not one-off, phenomenon.
4. **The fiduciary channel is under margin pressure** and actively looking for white-label tools that let them show clients found money instead of billing hours.

### 2.3 The competitive gap (Round 3 kill-screen survivorship)
Direct source checks in December 2026 found overlapping offers from Phacet, Aboscan, Klyrenta, Sparquai, and Zylo. Zylo advertises pricing benchmarks; Klyrenta publishes fiduciary plans; Phacet advertises historical invoice anomaly checks; Aboscan imports CAMT and detects price/deadline changes. Accounty's claimed price/capabilities could not be independently retrieved. The narrow Swiss SME benchmark gap is **[U]**, not a proven empty field; see [VALIDATION_REPORT.md](VALIDATION_REPORT.md) §2.1.

---

## 3. Product Scope

### 3.1 Current MVP Boundary — Gated Audit-First Pilot
- **Ingestion:** one bank/product’s version-tested `camt.053` plus matching AP/contract documents. Add `camt.054` or CSV only for a demonstrated use case; no universal-coverage claim.
- **Deterministic review:** booking-level technical deduplication, duplicate candidates, observed payment changes, recurring-charge inventory, and source citations.
- **Human workflow:** confirm/reject candidates and supply missing context. `Verified match` does not mean confirmed error or recovered money.
- **Optional renewal capture:** user-confirmed explicit dates with configurable email alerts; no binding-deadline inference or fixed-45-day-only rule.
- **Excluded:** external LLM, automated VAT/FX/zombie/peer verdicts, mobile/PWA, autonomous agents, white-label GA, and recovered-CHF headlines.
- **Entry gates:** for the manual concierge pilot, use consent, a restricted roster, encrypted transport/storage, least-privilege access, retention limits, deletion verification, and qualified privacy/legal review. Before a software upload pilot, add STRIDE, server-side tenant-isolation tests, signed uploads, and secure XML/file handling.

### 3.2 Deferred Option — Benchmark Pro (not approved)

> Historical concept only. The current contributor, consent, comparability, and privacy gates in [VALIDATION_REPORT.md §5](VALIDATION_REPORT.md#5-benchmark-feasibility-and-privacy-decision) supersede the observations and anonymity wording below.

- **Anonymized Cross-SME Swiss Vendor Price-Benchmark Ledger:** normalized vendor × service × volume × canton × sector price series. Benchmarks surface only above **k ≥ 50 normalized observations**, always with an explicit `n=` on screen.
- **Benchmark Pro tier:** "You pay CHF 189/mo; peer median across n=340 Swiss GmbHs of your size/sector is CHF 134/mo" + longitudinal drift view ("this vendor raised your effective price 9%/yr for 3 years").
- **Fiduciary white-label portal:** multi-mandate dashboard (up to 15 clients), white-label PDF reports, batch ingestion.
- **Quarterly "Swiss SME Vendor Price Index"** — anonymized aggregate publication (PR + SEO asset, see GTM).

### 3.3 Deferred Options — DACH & Adjacent Surfaces (historical concepts only)
- German/Austrian camt dialects and vendor universe (DE first — largest fiduciary market in DACH).
- Optional corridor *module* (per Round 3 verdict: export any client invoice XRechnung/ZUGFeRD-compliant via partner rails — a feature, never a standalone product).
- Benchmark API for insurers/lenders (read-only, aggregate-only, opt-in) — evaluated only after k ≥ 500 per vertical.

### 3.4 Explicit non-goals (wargame-locked)
- ❌ No funds custody, payment intermediation, or refund forwarding (FINMA).
- ❌ No human negotiators, no vendor contact on the user's behalf (`Counterweight` collision).
- ❌ No bookkeeping/ERP replacement (bexio/Accounty battlefield) — vendor-neutral overlay only.
- ❌ No personalized investment/insurance advice (FIDLEG).
- ❌ No scraping of vendor portals (brittle; killed `RailRight`-class ideas).

### 3.5 Historical End-to-End User Journey — Not Current MVP

1. **Landing (SEO):** programmatic page or the Free Leak Pre-Check ("Was kostet Sie [vendor] wirklich?"). No account needed to see the teaser.
2. **Pre-Check (2 min):** upload one `camt.053`/CSV statement → anonymous, in-browser-ish batch analysis → the 3 biggest leaks, graded, with a benchmark teaser ("n=212 observations exist for this vendor — subscribe to see your position") `[ILLUSTRATIVE EXAMPLE]`.
3. **Onboarding (5 min):** account + tier selection → drag in 12–24 months of statements + AP invoice PDFs → the extraction agent builds the vendor ledger; low-confidence items land in a weekly digest, never a modal popup.
4. **First Leak Report (48 h):** ranked list of money — duplicate payments (`Verified`), renewal creeps, zombie subscriptions, VAT anomalies — each with source lines and a 1-click letter draft.
5. **Renewal Radar (ambient):** snap a price letter with the phone; the 45-day *Kündigungsfrist* engine starts watching that vendor; push alerts do the remembering.
6. **Benchmark Pro moment:** the first quarterly benchmark refresh shows the user's position vs. peers, with drift history — the report that makes the CHF 70/mo tier upgrade self-explanatory.
7. **Annual loop:** the "Spend Health Certificate" PDF (Phase 3) summarizes the year saved; renewal decision happens against 12 months of found money, not against a demo.

**Fiduciary variant:** same pipeline, ×15 mandates, white-branded PDFs, one batch exception queue — the fiduciary looks like a hero in front of each client without billing forensic hours.

### 3.6 Historical Competitive Positioning — Superseded

Use the directly sourced sample and limitations in [MARKET_POTENTIAL.md §5](MARKET_POTENTIAL.md#5-reviewed-competitive-sample); the table below is retained only as panel-era history.

| Player | Model/price | What they cannot do |
|---|---|---|
| bexio / Abacus / KLARA | Bookkeeping suites CHF 35–119/mo | Publish cross-client peer pricing (adversarial to their vendor ecosystem); vendor-neutral across banks |
| Accounty (SEBONA) | All-in CHF 29/mo incl. camt import | No benchmark ledger; bookkeeping-first worldview |
| Numezis | AI agent on bexio/Abacus/Odoo | Requires ERP integration; no vendor-neutral corpus |
| norman.finance | CHF 9/mo subscription detection | Single-tenant view; no peer benchmarks; bookkeeping product |
| Pleo/Moss/Yokoy | Card-first spend suites | Demand card migration; card spend only |
| sparquai | CHF 290/mo service hybrid | Human phone calls; can't reach 5–20 FTE segment |
| Phacet / Fiduza / Axolot / Klyrenta | Point AI agents & AP pre-payment checkers | No longitudinal corpus, no fiduciary channel, no deadline engine |

---

## 4. Business Model & Pricing

| Tier | Price | Contents | Target buyer |
|---|---|---|---|
| **Free** | CHF 0 | Leak Pre-Check: upload one statement, see your 3 biggest leaks + benchmark teaser counts | Lead generation (SEO magnet) |
| **Direct SME** | **CHF 79/mo** | Leak Audit + Renewal Radar + graded findings + 1-click letters + mobile PWA | 5–20 FTE SMEs |
| **Benchmark Pro** | **CHF 149/mo** | Everything + Peer Price-Benchmark Intelligence + drift history + negotiation dossier templates | 20–100 FTE SMEs |
| **Fiduciary White-Label** | **CHF 249/mo** | Up to 15 client mandates, white-label PDFs, batch ingestion, priority exception queue | Treuhänder (multiplier channel) |

- **Unit economics:** Y3 mix derives CHF 120.50 ARPU. Channel-weighted CAC is CHF 49.75–83.25 `[A]`; break-even is approximately 10–12 accounts `[A]` at CHF 110 monthly contribution. Gross margin, churn, LTV, and founder hours are unmeasured; former LTV ratios are withdrawn.
- **Canonical scenario:** Y3 P50 derives CHF 233,890.50 recognized revenue, CHF 23,256.50 exit MRR, and CHF 199,211.48 pre-tax scenario profit. P25 derives CHF 96,800 revenue and CHF 73,636 pre-tax scenario profit. These are reproducible **[A]** scenarios, not forecasts or net income; see [FINANCIAL_MODEL.md](FINANCIAL_MODEL.md).
- **Overhead warning:** CHF 13,460 of the Y3 overhead assumption is unitemized, and fiduciary COGS must be measured per client mandate before using profit for a decision.

---

## 5. Historical GTM Hypotheses — Not Current Commitment

**Stage 1 — First 10 Fiduciary Vouching Pilots (the trust gate; Months 1–3).**
The single non-self-serve element, deliberately bounded: 10 Swiss fiduciaries are onboarded personally (founder time, ~2 hrs each, front-loaded). Each ingests 3–5 client mandates, sees graded findings with a human-QA pass, and provides a vouchable testimonial + bug list. **Launch gate: 8/10 fiduciaries publicly vouch.** No public launch before this gate — a false "you were double-billed by Post" headline in the tight-knit Swiss SME scene is the one unrecoverable failure mode.

**Stage 2 — First 100 SMEs (Months 3–9).**
- **Free Leak Pre-Check** as the SEO magnet ("Doppelzahlungen finden", "Abo-Kosten KMU prüfen", "Kosten prüfen KMU") — anonymous, one statement, instant graded top-3 findings.
- Fiduciary white-label referrals: every pilot fiduciary's client base (10 fiduciaries × 10–40 SME clients each).
- Swiss SME communities (LinkedIn groups, KMU-Verbände newsletters, fintech meetups) — content, never cold outreach.

**Stage 3 — First 500 SMEs (Months 9–24).**
- **Quarterly "Swiss SME Vendor Price Index"** — anonymized aggregate report (top-50 vendors, per sector/canton price medians and drift). Every publication is a PR/SEO event that (a) earns backlinks from business press, (b) demonstrates the data asset's existence to every reader, (c) makes the benchmark tier self-evidently worth CHF 70/mo more.
- Programmatic SEO: per-vendor price-benchmark pages ("Was kostet [Swisscom/Sunrise/AXA/…] für KMU wirklich?") — each page ranks on a commercial query and cites live `n=`.
- Fiduciary channel compounding: target 40–60 white-label fiduciaries by Month 24; each brings 5–15 mandates at near-zero CAC.

**Explicitly banned:** cold outbound, paid-ad burn, enterprise RFPs, demo-gating.

### 5.4 Funnel math (the stages, in numbers) — **`[PRE-LAUNCH HYPOTHESIS; kill-gate K1 tests every conversion rate]`**

| Stage | Mechanism | Target | Conversion assumption |
|---|---|---|---|
| Free Pre-Check sessions | SEO + PR (Quarterly Index) | 2,000/mo by M9 | 4–6% email capture |
| Pre-Check → trial | Benchmark teaser + graded top-3 | 8% | — |
| Trial → paying | First Leak Report value | 35–45% | — |
| Fiduciary white-label | Pilot cohort referrals + KMU-Verband content | 40–60 offices by M24 | each 5–15 mandates |
| Blended CAC | CHF 49.75–83.25 `[A]` from channel weights | — | LTV withdrawn until cohort evidence exists |

The quarterly Index PR cycle is the flywheel's engine: every publication demonstrates the data asset publicly, earns press backlinks, and converts exactly the reader who just checked their own vendor pricing.

### 5.5 What we refuse to do (GTM discipline)
No cold outbound, no paid-ad burn, no demo-gating, no enterprise RFPs, no "book a call" walls. If a channel requires a human salesperson, it is not our channel — that constraint killed 13 ideas before this one survived.

---

## 6. Historical Solo-Operator Hypotheses — Unvalidated

### 6.1 Weekly time budget (steady state)
| Slot | Cadence | Minutes | Content |
|---|---|---|---|
| Extraction-confidence review | Weekly | 45 | Agent-flagged low-confidence parses (<5% of volume); approve/fix/delete |
| Findings spot-QA | Weekly | 30 | Random 10% sample of `Verified` findings re-checked against source lines |
| Fiduciary exception queue | Weekly | 45 | Batched escalations across all white-label mandates (one sitting) |
| Benchmark ledger curation | Weekly | 30 | New vendor families, normalization-rule drift, k-threshold integrity |
| Tier-1 support digest | Weekly | 30 | Template-replied tickets only; anything else is a product bug |
| Infra/spec watch | Weekly | 15 | camt dialect changes, aggregator notices, Paddle/hosting health |
| **Total** | | **~195 min ≈ 3.25 hrs** | Peak quarters: +30–60 min/wk |

### 6.2 Support-elimination SOPs (AI-agent operated, human-escalation-free)
1. **Rejection-not-drafting:** unparseable input → field-precise rejection message with fix instructions; never a half-baked draft that creates a downstream dispute.
2. **Grading discipline:** the engine may never present a `Probable` as `Verified`; the grading is deterministic code, not LLM judgment.
3. **Template-only tier-1:** support agent answers from a versioned FAQ corpus with citations; anything touching interpretation of a vendor contract is answered with the boundary statement ("software analytics; confirm with your vendor/Treuhänder") — never interpretation.
4. **Batched questions:** all user clarification requests accumulate into one weekly digest per mandate; no real-time interruptions, ever.
5. **Decline gates:** corporate groups, >100 FTE, non-Swiss statements, or custody-adjacent requests → polite decline with routing note. Growth ≠ scope creep.
6. **Escalation blackout:** founder is never on-call; the platform degrades gracefully (queued ingestion, scheduled reports) and no SLA promises real-time response.

### 6.3 AI-agent fleet roster
Extraction agent (multimodal, confidence-gated) · Normalization agent (vendor-name canonicalization) · Standards-watch agent (camt/bank dialect drift) · Report & l10n agent (DE/FR/IT/EN narratives) · Tier-1 support agent (corpus-cited) · Benchmark-integrity agent (k-threshold enforcement, drift-detection QA) · Growth agent (quarterly Index compilation, programmatic SEO pages).

### 6.4 Data-Flow and Privacy Boundary
1. The MVP uses manual files and no external LLM. Raw documents have a documented purpose and retention period; default “retention-proof” storage is withdrawn.
2. No cross-client projection is approved. The former row-level price plus tenant-pseudonym design is stopped, not described as aggregate-only or anonymous. Audit authorization does not permit benchmark reuse; any later pilot needs separate documented opt-in/legal basis and minimization.
3. Any later benchmark requires distinct SME/mandate contributors deduplicated across fiduciaries, one pre-aggregated value per SME per cell after final pooling, comparability and selection-bias analysis, re-identification testing, and independent security/privacy review.
4. Erasure must cover primary data, materialized views, exports, caches, logs, and backups. Key rotation requires a stable contributor-identity runbook only if a future pseudonymous system is used; the manual pilot needs a restricted contributor roster and erasure procedure, not a production KMS.
5. Actual LLM/Paddle/Postmark providers, regions, DPAs, subprocessors, logs, and support access are undocumented. “Swiss hosting end-to-end” and automatic VAT/compliance coverage are not claimed.

---

## 7. Legal / FINMA / Swiss revDSG / Anti-Collision Boundaries

| Boundary | Current status | Required mechanism |
|---|---|---|
| FINMA / Banking Act | **Review required** | Proposed no-custody/no-transmission design; qualified assessment of actual flows before launch |
| FIDLEG/FinSA | **Review required** | No personalized investment/insurance advice or kickbacks proposed; assess actual comparisons and content |
| revDSG / nFADP / GDPR | **Review required** | Controller/processor roles, legal basis, natural-person and corporate confidentiality, retention, erasure, and foreign processors |
| Vendor contact | **Proposed boundary** | User sends any letter; no negotiation or funds custody |
| Benchmark ethics/privacy | **Deferred** | Distinct contributors, comparability, re-identification analysis, and independent review; `k` is not a safe harbor |
| Legal services | **Review required** | User-sent templates and disclaimers; qualified review of actual content and jurisdiction |
| Comparative publication | **Deferred** | Objective, verifiable, comparable methodology and neutral phrasing; qualified UWG review. Any `k` threshold is an internal risk control, not a statutory safe harbor |

---

## 8. Historical Risk Register — Superseded by VALIDATION_REPORT.md

| # | Risk | Likelihood | Impact | Mitigation / kill trigger |
|---|---|---|---|---|
| R1 | False-positive trust event in the Swiss SME scene | Medium | Fatal | Graded findings + 10-fiduciary vouching gate + spot-QA; any public false `Verified` claim → immediate root-cause + policy change |
| R2 | Incumbent (Numezis/norman/bexio) ships benchmarking | Low-Medium | High | Speed to corpus; fiduciary channel lock-in; longitudinal history cannot be backfilled |
| R3 | Cold-start: benchmarks too thin to show | High (early) | Medium | Suppression rule is the product's honesty feature; Index PR starts at k≥50 verticals only; audit tier carries revenue meanwhile |
| R4 | camt/bank dialect drift breaks parsers | Medium | Medium | Parsers-as-data; standards-watch agent; regression corpus per bank |
| R5 | FADP consent friction reduces aggregation supply | Medium | Medium | Opt-in UX at onboarding with clear value exchange ("benchmarks only exist because peers contribute"); anonymize before storage |
| R6 | Founder overload from fiduciary onboarding | Low | Medium | Capped at 10 pilots pre-launch; white-label self-serve after; batch onboarding agent |

---

## 9. Current Validation and Kill Criteria

Use the single gated experiment in [VALIDATION_REPORT.md §6](VALIDATION_REPORT.md#6-smallest-next-experiment-and-kill-criteria): a six-month paid concierge-first pilot with 5 fiduciary design partners and 10–15 distinct SMEs, one bank/product, and manual/small-tool analysis before broad software delivery.

| Gate | Proposed threshold `[A]` | Failure action |
|---|---|---|
| Data feasibility | Field completeness and parse failures reported; every material gap has a manual fallback | Narrow or stop the supported export |
| Finding quality | ≥90% reviewer precision on ≥30 evaluated candidates; no unresolved severe false confirmed error | Fewer than 30 is inconclusive; otherwise recalibrate or stop |
| Paid value | ≥2 of 5 accounts realize net benefit above fees and ≥3 of 5 renew | Pivot or stop; interest is not payment |
| Operating load | ≤5 operator hours/week | Roll back scope and count all manual work in COGS |
| Benchmark option | Separate opt-in; one-SKU agreement ≥90% on ≥30 records spanning ≥10 distinct SMEs (smaller is inconclusive), then ≥3 useful cells with ≥50 distinct eligible SMEs after final pooling and 5 paid Pro commitments | Keep deferred or stop; no public index |

**Unit definitions:** a paying account is one direct SME or fiduciary office subscription; a client mandate belongs to a fiduciary account. A normalized observation is not a distinct contributor. A benchmark contributor is a distinct SME/mandate deduplicated across fiduciaries; repeated observations are pre-aggregated to one value per SME per cell after final pooling.

**Standing rule:** any custody, negotiation, unapproved advice, or unreviewed real-data processing triggers an immediate stop and scope review.

## 9.A Report and Trust Semantics

Use the canonical definitions in [VALIDATION_REPORT.md §3](VALIDATION_REPORT.md#3-product-and-data-feasibility) and [TECHNICAL_ARCHITECTURE.md §4](TECHNICAL_ARCHITECTURE.md#4-finding-and-money-semantics):

- `Verified match` describes deterministic evidence of a match, not a confirmed duplicate or recovery.
- Detected exposure, suspected/confirmed error, estimated avoidable spend, and realized savings are separate measures.
- Every candidate links to source evidence and a human confirm/reject decision.
- No benchmark is approved. Distinct-contributor suppression is a risk control, not proof of anonymity or comparability.
- User-sent letter templates remain optional and require qualified review of actual content and jurisdiction.

## 9.C Current Delivery Sequence

| Stage | Deliverable | Exit evidence |
|---|---|---|
| Concierge pilot | Manual/small-tool review for one bank/product and a small paid cohort | Field completeness, reviewer precision, realized net benefit, renewal, and actual hours |
| Narrow software pilot | Supported import, normalization, candidate queue, evidence, and human review | Repeatable accuracy, tenant-isolation tests, and per-mandate COGS |
| Benchmark option | Separate one-SKU manual comparability pilot after security/processor review | Reviewer agreement, distinct-contributor supply, paid demand, and independent approvals |
| Deferred | External LLM, agents, mobile/PWA, VAT/FX/zombie verdicts, white-label GA, DACH, public index | No delivery commitment |

---

## 10. Document Map

- [README.md](README.md) — concept overview and current scope.
- [VALIDATION_REPORT.md](VALIDATION_REPORT.md) — evidence, corrections, and pilot decision.
- [MADR-0001](docs/adr/0001-gated-audit-first-pilot.md) — proposed architectural outcome.
- [VALUE_PROPOSITION.md](VALUE_PROPOSITION.md) — value hypotheses and evidence boundaries.
- [MARKET_POTENTIAL.md](MARKET_POTENTIAL.md) — market evidence and limitations.
- [TECHNICAL_ARCHITECTURE.md](TECHNICAL_ARCHITECTURE.md) — minimal pilot boundary and deferred benchmark.
- [FINANCIAL_MODEL.md](FINANCIAL_MODEL.md) — canonical scenario arithmetic.
- [WARGAMING_CONSENSUS.md](WARGAMING_CONSENSUS.md) — historical panel record with correction note.
