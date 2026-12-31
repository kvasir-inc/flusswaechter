# Flusswächter — Executive Business Plan

> **Validation status (2026-12-31):** Historical business hypothesis corrected. **Current decision:** paid audit-first pilot; benchmark and broad platform deferred. See [VALIDATION_REPORT.md](VALIDATION_REPORT.md) and [MADR-0001](docs/adr/0001-gated-audit-first-pilot.md).
> Later phases, GTM scale, agent-run operations, legal-clean labels, and financial forecasts below are historical hypotheses unless explicitly corrected. The inline `round5_market_analyst.md` artifact is unavailable `[U]` and is not relied upon.
**Repository:** [`kvasir-inc/flusswaechter`](https://github.com/kvasir-inc/flusswaechter) · **Canonical name:** `Flusswächter`
**Panel record:** Historical brainstorming only; printed mean 91.7/135.0 with arithmetic and voting corrections in [WARGAMING_CONSENSUS.md](WARGAMING_CONSENSUS.md), not independent validation.
**Companion documents:** [VALIDATION_REPORT.md](VALIDATION_REPORT.md) · [MADR-0001](docs/adr/0001-gated-audit-first-pilot.md) · [README](README.md) · [Value Proposition](VALUE_PROPOSITION.md) · [Market Potential](MARKET_POTENTIAL.md) · [Technical Architecture](TECHNICAL_ARCHITECTURE.md) · [Financial Model](FINANCIAL_MODEL.md) · [Wargaming Record](WARGAMING_CONSENSUS.md)
**Author of record:** Business Analyst (panel) with targeted validation corrections · **Date:** 2026-12-31
**Source note:** The inline `round5_market_analyst.md` artifact is unavailable `[U]`; no current conclusion relies on it.

---

## 1. Executive Summary

**Flusswächter** is a proposed manual statement-review product for Swiss SMEs and fiduciaries. The first test is limited to `camt.053`, matching AP/contract documents, duplicate candidates, observed payment changes, recurring-charge inventory, source citations, and human confirmation.

- **Buyer hypothesis:** Swiss SMEs in the 5–99 employee band and their fiduciaries; commercial reach is unverified.
- **Current decision:** run a small paid audit-first pilot. Peer benchmarks are deferred because comparability, distinct-contributor supply, privacy, and paid demand are unproven. Adjacent products already overlap detection, benchmarking, and fiduciary workflows.
- **Economics:** CHF 79 / 149 / 249 are pricing hypotheses. Y3 net ARPU is CHF 108.45; recognized revenue is CHF 210,501.45 and pre-tax scenario profit is CHF 175,081.94 at a 90.54% blended-margin assumption, not net income or a forecast.
- **Boundary:** no funds custody or vendor contact is proposed. Regulatory, tax, privacy, and comparative-publication claims require qualified review; no blanket “clean” certification is made.

**Testable thesis:** a narrow, source-cited review can produce accurate candidates and realized net value for a small paid cohort before any broader platform or benchmark investment.

---

## 2. Problem & Market Timing

### 2.1 Pain Evidence and Hypotheses
- Late-payment statistics are `[U]` in this spike and are not ROI evidence: they concern receivables timing/default, not duplicate payments, unused licenses, or recoverable indirect-spend leakage.
- Zylo reports **36% unused licenses against industry-recommended utilization**, not 54% actual usage; it is vendor-controlled enterprise evidence, not Swiss SME evidence `[E]`. Other cited recovery percentages lack retrievable methodology `[U]`.
- CHF 80k–400k recurring spend and 2–5% leakage are **[A]**. Arithmetic gives CHF 1.6k–20k potential exposure, not proven recoverable cash or a provable return.
- Fiduciary demand, current manual effort, and CHF 150–250/hr value are `[A/U]` until interviewed and observed.

### 2.2 Why Now — Evidence and Hypotheses
1. **ISO 20022 provides a useful common message family `[E]`:** SIX defines `camt.053` and `camt.054`, but field optionality, delivery frequency, bank implementation, and CSV exports vary. Coverage and completeness must be tested per bank/product.
2. **LLM extraction may make vendor normalization cheaper `[A]`:** no evidence was retrieved that this makes cross-client aggregation feasible, accurate, or economically defensible.
3. **SaaS sprawl and 2026 price volatility are `[A/U]`:** the 30–50+ tool count and recurring-drift rate were not independently measured for the target segment.
4. **Fiduciary margin pressure and white-label demand are `[U]`:** the paid pilot must test actual interest, workload, and willingness to pay.

### 2.3 Competitive Evidence and Limits
Direct source checks in December 2026 found overlapping offers from Phacet, Aboscan, Klyrenta, Sparquai, and Zylo. Zylo advertises pricing benchmarks; Klyrenta publishes fiduciary plans; Phacet advertises historical invoice anomaly checks; Aboscan imports CAMT and detects price/deadline changes. Accounty's claimed price/capabilities could not be independently retrieved. The narrow Swiss SME benchmark gap is **[U]**, not a proven empty field; see [VALIDATION_REPORT.md §2.1](VALIDATION_REPORT.md#21-market-and-commercial-claims).

---

## 3. Product Scope

### 3.1 Current MVP Boundary — Gated Audit-First Pilot
- **Ingestion:** one bank/product’s version-tested `camt.053` plus matching AP/contract documents. Add `camt.054` or CSV only for a demonstrated use case; no universal-coverage claim.
- **Deterministic review:** booking-level technical deduplication, duplicate candidates, observed payment changes, recurring-charge inventory, and source citations.
- **Human workflow:** confirm/reject candidates and supply missing context. `Verified match` does not mean confirmed error or recovered money.
- **Optional renewal capture:** user-confirmed explicit dates with configurable email alerts; no binding-deadline inference or fixed-45-day-only rule.
- **Excluded:** external LLM, automated VAT/FX/zombie/peer verdicts, mobile/PWA, autonomous agents, white-label GA, and recovered-CHF headlines.
- **Entry gates:** for the manual concierge pilot, use consent, a restricted roster, encrypted transport/storage, least-privilege access, retention limits, deletion verification, and qualified privacy/legal review. Before a software upload pilot, add STRIDE, server-side tenant-isolation tests, signed uploads, and secure XML/file handling.

### 3.2 Phase 2 (Months 6–18) — "Benchmark Pro" (the moat)
- **Anonymized Cross-SME Swiss Vendor Price-Benchmark Ledger:** normalized vendor × service × volume × canton × sector price series. Benchmarks surface only above **k ≥ 50 normalized observations**, always with an explicit `n=` on screen.
- **Benchmark Pro tier:** "You pay CHF 189/mo; peer median across n=340 Swiss GmbHs of your size/sector is CHF 134/mo" + longitudinal drift view ("this vendor raised your effective price 9%/yr for 3 years").
- **Fiduciary white-label portal:** multi-mandate dashboard (up to 15 clients), white-label PDF reports, batch ingestion.
- **Quarterly "Swiss SME Vendor Price Index"** — anonymized aggregate publication (PR + SEO asset, see GTM).

### 3.3 Phase 3 (Year 2+) — DACH & adjacent surfaces
- German/Austrian camt dialects and vendor universe (DE first — largest fiduciary market in DACH).
- Optional corridor *module* (per Round 3 verdict: export any client invoice XRechnung/ZUGFeRD-compliant via partner rails — a feature, never a standalone product).
- Benchmark API for insurers/lenders (read-only, aggregate-only, opt-in) — evaluated only after k ≥ 500 per vertical.

### 3.4 Explicit non-goals (wargame-locked)
- ❌ No funds custody, payment intermediation, or refund forwarding (FINMA).
- ❌ No human negotiators, no vendor contact on the user's behalf (`Counterweight` collision).
- ❌ No bookkeeping/ERP replacement (bexio/Accounty battlefield) — vendor-neutral overlay only.
- ❌ No personalized investment/insurance advice (FIDLEG).
- ❌ No scraping of vendor portals (brittle; killed `RailRight`-class ideas).

### 3.5 End-to-End User Journey (self-serve, <10 minutes to first value)

1. **Landing (SEO):** programmatic page or the Free Leak Pre-Check ("Was kostet Sie [vendor] wirklich?"). No account needed to see the teaser.
2. **Pre-Check (2 min):** upload one `camt.053`/CSV statement → anonymous, in-browser-ish batch analysis → the 3 biggest leaks, graded, with a benchmark teaser ("n=212 observations exist for this vendor — subscribe to see your position") `[ILLUSTRATIVE EXAMPLE]`.
3. **Onboarding (5 min):** account + tier selection → drag in 12–24 months of statements + AP invoice PDFs → the extraction agent builds the vendor ledger; low-confidence items land in a weekly digest, never a modal popup.
4. **First Leak Report (48 h):** ranked list of money — duplicate payments (`Verified`), renewal creeps, zombie subscriptions, VAT anomalies — each with source lines and a 1-click letter draft.
5. **Renewal Radar (ambient):** snap a price letter with the phone; the 45-day *Kündigungsfrist* engine starts watching that vendor; push alerts do the remembering.
6. **Benchmark Pro moment:** the first quarterly benchmark refresh shows the user's position vs. peers, with drift history — the report that makes the CHF 70/mo tier upgrade self-explanatory.
7. **Annual loop:** the "Spend Health Certificate" PDF (Phase 3) summarizes the year saved; renewal decision happens against 12 months of found money, not against a demo.

**Fiduciary variant:** same pipeline, ×15 mandates, white-branded PDFs, one batch exception queue — the fiduciary looks like a hero in front of each client without billing forensic hours.

### 3.6 Competitive positioning (verified Dec 2026)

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

- **Unit economics:** Y3 list ARPU is CHF 120.50 and net ARPU after a 60% annual-billing share is CHF 108.45. Channel-weighted CAC is CHF 49.75–83.25 `[A]`; break-even is approximately 10–12 accounts `[A]` at CHF 110 monthly contribution. Gross margin, churn, LTV, and founder hours are unmeasured; former LTV ratios are withdrawn.
- **Canonical scenario:** Y3 P50 derives CHF 210,501.45 recognized revenue, CHF 20,930.85 exit MRR, and CHF 175,081.94 pre-tax scenario profit at a 90.54% blended-margin assumption. Complete P25 Y1/Y2/Y3 pre-tax scenario profits are CHF 9,379.10 / 42,990.67 / 74,609.08. These are reproducible **[A]** scenarios, not forecasts or net income; see [FINANCIAL_MODEL.md](FINANCIAL_MODEL.md#canonical-validation-baseline-supersedes-historical-model-below).
- **Overhead warning:** CHF 13,460 of the Y3 overhead assumption is unitemized, and fiduciary COGS must be measured per client mandate before using profit for a decision.

---

## 5. Zero-Sales-Team Go-To-Market Playbook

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

## 6. Solo-Dev + AI-Agent Operating Playbook (<3–3.5 hrs/week)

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
1. The MVP uses manual files and no external LLM. Raw documents have a documented purpose and retention period; default “retention-proof” storage is withdrawn. CAMT/CSV/XML, AP/contracts, normalized bookings, findings/review rationales, logs, and exports are confidential and potentially personal.
2. No cross-client projection is approved. The former row-level price plus tenant-pseudonym design is stopped, not described as aggregate-only or anonymous. Audit authorization does not permit benchmark reuse; any later pilot needs separate documented opt-in/legal basis and minimization.
3. Any later benchmark requires distinct SME/mandate contributors deduplicated across fiduciaries, one pre-aggregated value per SME per cell after final pooling, comparability and selection-bias analysis, re-identification testing, and independent security/privacy review.
4. Erasure must cover primary data, materialized views, exports, caches, logs, and backups. Key rotation requires a stable contributor-identity runbook only if a future pseudonymous system is used; the manual pilot needs a restricted contributor roster and erasure procedure, not a production KMS.
5. Actual LLM/Paddle/Postmark providers, regions, DPAs, subprocessors, logs, and support access are undocumented. “Swiss hosting end-to-end” and automatic VAT/compliance coverage are not claimed; email-alert content is minimized.

---

## 7. Legal / FINMA / Swiss revDSG / Anti-Collision Boundaries

> **Current status:** every “Clean”, “Zero overlap”, or compliance-safe label below is historical, not a current conclusion. Actual flows, content, controller/processor roles, fiduciary authority, natural-person versus corporate confidentiality, and comparative publication require qualified review. Any `k` threshold is an internal risk control, not a statutory safe harbor.

| Boundary | Status | Mechanism |
|---|---|---|
| FINMA / Banking Act | **Clean** | No funds held, transmitted, or intermediated; read-only analytics on the customer's own exports |
| FIDLEG/FinSA | **Clean** | Published-price comparison + statutory-pattern analytics; no personalized investment/insurance advice; no PSP/insurer kickbacks (deliberately commission-free) |
| revDSG / nFADP / GDPR | **Clean by design** | Swiss-hosted; processing of customer's own data; **explicit opt-in** for cross-client aggregation; aggregates only, k ≥ 50, no individual re-identification; customer data never sold |
| `Counterweight` anti-collision | **Zero overlap** | Zero human negotiators; templates only; user sends everything |
| Other kvasir-inc concepts | **Zero overlap** | No coaching, accessibility, DAC7, CSRD, RPM, succession, wills, guardianship, tenancy law (that is `NebenkoST`'s separate domain) |
| Benchmark data ethics | **Hard conditions** | Cold-start suppression (< k = 50 → no benchmark shown); explicit `n=` disclosure; opt-out honored; vendor-level aggregates only |
| Legal-services boundary | **Clean** | Letters are user-sent templates; no RDG-style representation; disclaimer on every artifact |
| Comparative-benchmark publication (UWG Art. 3 Abs. 1 lit. e SR 241; BGE 132 III 414; BGE 125 III 286) | **Managed** | Objective, verifiable, apples-to-apples SKU comparisons with disclosed methodology and `n=`; neutral statistical phrasing (medians, never "vendor X overcharges"); public Index **category-level** until a vendor exceeds `k ≥ 200`; named vendor benchmarks subscriber-gated; no self-favoring in any published ranking; pre-launch legal opinion on aggregate commercial speech |

---

## 8. Risk Register (top 6, with mitigations)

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

Use the gated experiment and complete thresholds in [VALIDATION_REPORT.md §6](VALIDATION_REPORT.md#6-smallest-next-experiment-and-kill-criteria): six months, 5 paid fiduciary design partners, 10–15 distinct SMEs, one bank/product. Small samples are inconclusive where stated.

**Units:** paying account = direct SME or fiduciary office subscription; client mandate = client inside that account. Benchmark contributor = distinct SME/mandate deduplicated across fiduciaries, pre-aggregated to one value per SME per cell after final pooling. Custody, negotiation, unapproved advice, or unreviewed real-data processing triggers an immediate stop.

## 9.A The Monthly Leak Report — what the customer actually receives

Every report is a **ranked list of money**, not a dashboard. Sections, in order of expected recovery:

1. **Duplicate payments** — same IBAN + amount + invoice reference within a detection window; graded `Verified` with both source lines highlighted; letter draft: refund request with references.
2. **Silent renewal price-creep** — recurring vendor charges that stepped up ("VendorSoft AG: CHF 189 → CHF 246/mo, +30% since March, no new contract on file"); graded `Verified`/`Probable`; letter draft: contract-match request or cancellation.
3. **Zombie SaaS & forgotten subscriptions** — recurring charges nobody can name, per-vendor annualized cost, last-human-evidence date; letter drafts: cancellation.
4. **FX/PSP fee leakage** — method-mix and conversion-fee drift on cross-border receipts; optimization note with the published price table cited.
5. **VAT miscoding anomalies** — recurring suppliers whose coded rate drifted from invoice evidence; caution note (verify before correcting; never auto-asserted).
6. **Peer benchmarks (Benchmark Pro)** — every recurring vendor contract above the `k ≥ 50` floor, sector/size/canton-normalized, explicit `n=`, 36-month drift sparkline, and a negotiation dossier template where the gap exceeds 15%.
7. **The letter drawer** — DE/FR/IT/EN 1-click drafts. **The user sends everything; Flusswächter never contacts a vendor.**

## 9.B Trust architecture (why Swiss SMEs will believe a no-brand founder)

| Mechanism | Purpose |
|---|---|
| `Verified / Probable / Verify Yourself` grading | One false accusation kills word-of-mouth; grading is deterministic code, not LLM judgment |
| Source-line citations on every finding | The report is auditable by the customer's own Treuhänder, line by line |
| 10-fiduciary vouching cohort before public launch | Trust cold-start solved by co-ownership of the accuracy record (8/10 must vouch) |
| `k ≥ 50` suppression + explicit `n=` | No benchmark is ever published on thin data — honesty as the product's signature |
| Opt-in aggregation firewall, aggregates-only | revDSG posture is a purchase criterion, not a footnote |
| Read-only ingestion; zero credential custody | Files come from the user's own e-banking export |
| Decline-gates | Exotic inputs are refused politely — every decline is a future support ticket that never exists |

## 9.C Delivery Sequence

Use the gated concierge → narrow-software → separate benchmark-option sequence in [VALIDATION_REPORT.md §6](VALIDATION_REPORT.md#6-smallest-next-experiment-and-kill-criteria). External LLMs, agents, mobile/PWA, VAT/FX/zombie verdicts, white-label GA, DACH, and public index are deferred.

### Historical Build Sequence — Superseded

| Sprint | Deliverable | Exit criteria |
|---|---|---|
| 1–2 | camt.053/054 + CSV parsers (5 major banks), statement model | 1,000 real statements parse without human fixes |
| 3–4 | Deterministic detection engine (duplicates, recurrence, creep) + grading | Golden corpus of 200 annotated findings passes regression |
| 5–6 | Invoice PDF extraction agent + confidence gates; letter drawer (DE) | Pilot fiduciary #1 completes 3 mandates end-to-end |
| 7–8 | Leak Report generation, Paddle billing, FR/IT/EN narratives | First 10-fiduciary pilot cohort fully onboarded |
| 9–10 | Free Leak Pre-Check funnel + SEO pages | Funnel live; first organic pre-checks recorded |
| 11–18 | Benchmark ledger: normalization pipeline, aggregate store, `k≥50` gate, Benchmark Pro tier, Quarterly Index #1 | 150+ normalized observations on top-50 vendors; Index published |

---

## 10. Document Map

- [VALIDATION_REPORT.md](VALIDATION_REPORT.md) and [MADR-0001](docs/adr/0001-gated-audit-first-pilot.md) — current evidence and proposed decision.
- [README.md](README.md) · [VALUE_PROPOSITION.md](VALUE_PROPOSITION.md) · [MARKET_POTENTIAL.md](MARKET_POTENTIAL.md) · [TECHNICAL_ARCHITECTURE.md](TECHNICAL_ARCHITECTURE.md) · [FINANCIAL_MODEL.md](FINANCIAL_MODEL.md) · [WARGAMING_CONSENSUS.md](WARGAMING_CONSENSUS.md) — corrections and labeled history.

The unavailable `round5_market_analyst.md` artifact and related portfolio claims are `[U]`; no current portfolio conclusion relies on them.
