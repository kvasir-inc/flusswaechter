# Flusswächter — Executive Business Plan
**Repository:** [`kvasir-inc/flusswaechter`](https://github.com/kvasir-inc/flusswaechter) · **Canonical name:** `Flusswächter` · **Working title during wargame:** `FlossBench` (IT Architect, Round 3)
**Wargame consensus:** 5/5 unanimous · Mean score **91.7 / 135.0** · Round 3 winner #1
**Companion documents:** [`README.md`](README.md) · [`VALUE_PROPOSITION.md`](VALUE_PROPOSITION.md) · [`MARKET_POTENTIAL.md`](MARKET_POTENTIAL.md) · [`TECHNICAL_ARCHITECTURE.md`](TECHNICAL_ARCHITECTURE.md) · [`FINANCIAL_MODEL.md`](FINANCIAL_MODEL.md) · [`WARGAMING_CONSENSUS.md`](WARGAMING_CONSENSUS.md) · Sibling repo: [`kvasir-inc/nebenkost`](https://github.com/kvasir-inc/nebenkost)
**Author of record:** Business Analyst (consolidated on behalf of the 5-specialist panel) · **Date:** 2026-12-31
**Round-5 audit note:** the 12 primary-source hardening fixes from `round5_market_analyst.md` §Part B were applied to all 7 repository files (BFS STATENT 2024 figures; SIX SPS v2.3/bLink wording; BSV AHV/IV/EO self-employed scale; UWG Art. 3 lit. e guardrails; hypothesis-hygiene tags; consistency harmonization C1–C6).

---

## 1. Executive Summary

**Flusswächter** is a zero-migration Swiss SME spend-integrity platform: banks' `camt.053/054` statements and accounts-payable invoice PDFs go in; duplicate payments, silent renewal price-creep, zombie SaaS licenses, FX/PSP fee leakage, VAT coding anomalies and **anonymized cross-SME Swiss vendor price benchmarks** come out — as graded, source-cited findings and 1-click letters the customer sends themselves.

- **Buyer:** Swiss SMEs (5–100 FTE, GmbH/AG) and their fiduciaries (*Treuhänder*) via a white-label multi-mandate portal.
- **Why it wins where 13 other wargame ideas died:** the detection layer is commoditized (proven in Round 3), but the **longitudinal, anonymized Swiss vendor price-benchmark ledger** ("You pay CHF 189/mo for vendor X; peer median across n=340 Swiss GmbHs is CHF 134/mo") exists **nowhere in the Swiss market** and is structurally unbuildable by bookkeeping incumbents who monetize their own worldview. The audit is the onboarding hook; the benchmark corpus is the company.
- **Economics:** CHF 79 / 149 / 249 per month tiers, ~90–93% gross margin, Year-3 P50 solo net **CHF 160–220k** (P25 ~CHF 66–75k after the corrected BSV self-employed social-insurance scale) at **<3–3.5 hrs/week** steady-state. All figures are **`[PRE-LAUNCH HYPOTHESES]`** modeled in `FINANCIAL_MODEL.md` §6.
- **Liability boundary:** pure read-only analytics. No funds custody, no negotiation, no advice — 100% outside FINMA, no `Counterweight` overlap.

**One-sentence thesis:** *In a market where every audit rule is prompt-derivable and every parser is a commodity, the only durable solo-dev asset is pricing truth no one else is allowed to see — accumulated one fiduciary mandate at a time.*

---

## 2. Problem & Market Timing

### 2.1 The verified pain (Round 1–3 evidence trail)
- 42% of Swiss B2B invoices are overdue; late-payment drag is 3–5% of turnover; Swiss SMEs pay suppliers after ~37 days (Atradius/Coface 2025).
- Organizations use only ~54% of paid SaaS licenses; first audits typically recover 15–25% of software spend (Zylo/Procr 2026).
- A 10–50 FTE Swiss SME spends CHF 80k–400k/yr on recurring vendors; even a conservative 2–5% leakage = **CHF 2k–20k/yr recoverable** — against a CHF 948–1,788/yr subscription, a 3–10x+ provable return.
- *Treuhänder* report leakage findings as a routine value-add they currently do by hand — at an assumed CHF 150–250/hr of junior time `[A]`.

### 2.2 Why now (2026–2027)
1. **ISO 20022 is universal in CH:** every Swiss bank delivers `camt.053/054` as a standard — the raw input is now uniform, machine-readable, and free.
2. **LLM extraction made vendor-name normalization cheap** — the exact step that made cross-client aggregation infeasible for Excel-era tools.
3. **SaaS/subscription sprawl is peaking** (30–50+ tools per SME `[A]`), and 2026's price-list volatility (PSP fees, insurance premiums, energy) makes drift a recurring, not one-off, phenomenon.
4. **The fiduciary channel is under margin pressure** and actively looking for white-label tools that let them show clients found money instead of billing hours.

### 2.3 The competitive gap (Round 3 kill-screen survivorship)
Verified December 2026: Accounty (CHF 29/mo all-in incl. camt import), LumaBill (CHF 19–29), Saldora, Axolot, Phacet, Aboscan, Abomate, Numezis (agent on bexio/Abacus/Odoo), norman.finance (CHF 9/mo subscription detection), sparquai (CHF 290/mo, call-based), bexio native reconciliation. **Every one of them sells detection or bookkeeping integration. None ships cross-client, anonymized, longitudinal Swiss vendor price benchmarks.** That is the wedge — and it compounds: every mandate ingested makes the benchmark sharper, which is the retention and pricing-power engine.

---

## 3. Product Scope

### 3.1 MVP (Months 1–6) — "Leak Audit + Renewal Radar"
- **Ingestion (zero migration):** drag-and-drop `camt.053/054` XML/CSV (all major Swiss banks) + AP invoice PDF/photo upload. No bank credentials, no ERP connection, no card integrations.
- **Deterministic detection engine (pure code):** duplicate payments (amount/IBAN/reference-hash matching), recurring-payment pattern extraction (3-occurrence rule), renewal-date inference, price-creep deltas (>5% or >CHF 0.50), VAT-rate anomalies, FX/PSP fee sanity checks.
- **AI agent layer (extraction & language only):** multimodal invoice parsing with confidence gates; vendor-name normalization; DE/FR/IT/EN report narratives; tier-1 support from a curated corpus.
- **Graded findings:** every finding is `Verified` (deterministic match) / `Probable` (pattern match ≥ threshold) / `Verify Yourself` (below threshold, evidence attached). No finding ever ships without its source citation.
- **1-click action templates:** cancellation letters, renegotiation-request letters, refund-request letters — *the user sends them; we never contact vendors.*
- **Mobile PWA:** snap renewal notices/price letters; push alert **45 days before inferred auto-renewal notice deadlines** (*Kündigungsfristen*).
- **Swiss-hosted (revDSG-compliant), Paddle as Merchant of Record.**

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

- **Unit economics:** blended ARPU ~CHF 110/mo; COGS CHF 6–9/user/mo (LLM batch analysis + infra) → **~90–93% gross margin**; monthly churn 1.5–2.0% anchored on monthly drift + quarterly benchmark refresh; LTV:CAC ≥ 6x blended. **`[PRE-LAUNCH HYPOTHESES — modeled in FINANCIAL_MODEL §3–§4]`**
- **Projections (Finance-Expert model, `FINANCIAL_MODEL.md` §6):** Y3 P50 solo net **CHF 160–220k** (≈ 193 paying accounts, blended ARPU ~CHF 126/mo), P25 **~CHF 66–75k** (after the corrected BSV self-employed AHV/IV/EO scale); bootstrap capital < CHF 4k; break-even ≈ 12–18 paying accounts (mix-dependent).
- **Cash shape:** monthly recurring. *(Round-5 update: the originally paired sibling `kvasir-inc/nebenkost` was **archived as Kill #14** in the primary-source post-audit; Flusswächter is the portfolio's sole active product pending the Round-5B Slot-#2 decision.)*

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
| Blended CAC | CHF 120–250 | — | LTV:CAC ≥ 6x |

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

### 6.4 Data-flow & privacy architecture summary (revDSG posture)
1. Statements/PDFs are processed as transient jobs; normalized line items and *vendor aggregates* are stored; raw documents only at the user's explicit opt-in (needed for letter-evidence bundles).
2. Cross-client aggregation happens on **anonymized, normalized tuples only** (vendor family, service class, volume band, canton, sector, month, price) — never names, IBANs, or counterparty details.
3. Aggregates are recomputed behind the `k ≥ 50` gate; every benchmark query reads from the aggregate store, never from raw ledgers.
4. Opt-out is honored at the next aggregate recompute cycle; deletion requests propagate to both stores.
5. Swiss hosting end-to-end; Paddle handles merchant-of-record/VAT — no card data ever touches our stack.

---

## 7. Legal / FINMA / Swiss revDSG / Anti-Collision Boundaries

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

## 9. Measurable 30/90/180-Day Validation & Kill Criteria

| Horizon | Must-true checkpoints | Kill criteria (any one) |
|---|---|---|
| **Day 30** | 10 fiduciary pilots onboarded; ≥ 3 real mandates fully ingested; graded-findings QA error rate < 2%; Pre-Check funnel live | < 5/10 fiduciaries willing to vouch; QA error rate > 5%; ingestion fails on 2+ major Swiss banks' camt dialects |
| **Day 90** | ≥ 25 paying mandates (direct + white-label); benchmark ledger ≥ 150 normalized observations on top-50 Swiss vendors; ≥ 2 fiduciaries at 10+ mandates; monthly logo churn < 3% | < 12 paying mandates; zero fiduciary expansion; benchmark corpus unfit for publication (normalization integrity < 90%) |
| **Day 180** | ≥ 100 paying mandates; ≥ CHF 8k MRR; first Quarterly Swiss SME Vendor Price Index published with ≥ 1 earned-media pickup; support < 0.15 tickets/user/mo | MRR < CHF 5k; churn > 5%/mo; benchmark tier attach rate < 20% of direct customers (moat thesis falsified → consider merge as module per [`WARGAMING_CONSENSUS.md`](./WARGAMING_CONSENSUS.md) §5) |

**Standing kill rule (from the charter):** any steady-state breach of 5 hrs/week for two consecutive months, or any boundary breach (custody, negotiation, advice), triggers an immediate scope rollback review — the product is deliberately narrower than its market; keep it that way.

### 9.1 Metric definitions (so kill criteria can't be gamed)
- **Paying mandate:** any direct SME subscription or fiduciary office with ≥ 3 active client mandates, 30+ days after first payment.
- **Normalized observation:** one vendor × service-class × month price point that passed extraction confidence ≥ threshold and deduplication.
- **Benchmark integrity:** share of published benchmarks whose underlying observations re-pass normalization QA on a re-run — must stay ≥ 90%.
- **Support load:** inbound tickets per paying user per month, template-replied ones included — we count the cheap ones too.
- **Steady-state hours:** founder time logged in a weekly note (self-reported, deliberately honest — the mission dies quietly if fudged).

### 9.2 The one-sentence stress test
If, at any checkpoint, a competitor ships a credible cross-client Swiss vendor benchmark first, the moat thesis is falsified and the correct response is the pre-agreed fallback: the audit becomes a fiduciary-channel module and the corridor/validator tech remains a Phase-3 feature — both documented in [`WARGAMING_CONSENSUS.md`](./WARGAMING_CONSENSUS.md) §5. No pivot-by-improvisation.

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

## 9.C Build sequence & MVP milestones (10-week core + 8-week moat)

| Sprint | Deliverable | Exit criteria |
|---|---|---|
| 1–2 | camt.053/054 + CSV parsers (5 major banks), statement model | 1,000 real statements parse without human fixes |
| 3–4 | Deterministic detection engine (duplicates, recurrence, creep) + grading | Golden corpus of 200 annotated findings passes regression |
| 5–6 | Invoice PDF extraction agent + confidence gates; letter drawer (DE) | Pilot fiduciary #1 completes 3 mandates end-to-end |
| 7–8 | Leak Report generation, Paddle billing, FR/IT/EN narratives | First 10-fiduciary pilot cohort fully onboarded |
| 9–10 | Free Leak Pre-Check funnel + SEO pages | Funnel live; first organic pre-checks recorded |
| 11–18 | Benchmark ledger: normalization pipeline, aggregate store, `k≥50` gate, Benchmark Pro tier, Quarterly Index #1 | 150+ normalized observations on top-50 vendors; Index published |

---

## 10. Document Map (all 7 repository files)

- **This repository (`kvasir-inc/flusswaechter`):** [`README.md`](README.md) · [`BUSINESS_PLAN.md`](BUSINESS_PLAN.md) (this file) · [`VALUE_PROPOSITION.md`](VALUE_PROPOSITION.md) · [`MARKET_POTENTIAL.md`](MARKET_POTENTIAL.md) · [`TECHNICAL_ARCHITECTURE.md`](TECHNICAL_ARCHITECTURE.md) · [`FINANCIAL_MODEL.md`](FINANCIAL_MODEL.md) · [`WARGAMING_CONSENSUS.md`](WARGAMING_CONSENSUS.md)
- **Portfolio sibling (`kvasir-inc/nebenkost`):** [Repository](https://github.com/kvasir-inc/nebenkost) · [Business Plan](https://github.com/kvasir-inc/nebenkost/blob/main/BUSINESS_PLAN.md) · [Wargaming Consensus](https://github.com/kvasir-inc/nebenkost/blob/main/WARGAMING_CONSENSUS.md)
