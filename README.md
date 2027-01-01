# Flusswächter — Swiss SME Spend-Audit Concept

> **Validation status (2026-12-31):** Pre-launch concept; no application, paying customers, or peer corpus exists. **Current decision:** paid audit-first pilot; benchmark and broad platform deferred. See [VALIDATION_REPORT.md](VALIDATION_REPORT.md) and [MADR-0001](docs/adr/0001-gated-audit-first-pilot.md).
> Capabilities, prices, savings, margins, and timelines below are historical hypotheses unless explicitly corrected. Diagrams and panel claims are not current architecture or independent validation.

> **Proposal:** manual `camt.053` upload, duplicate candidates, observed payment changes, recurring-charge inventory, source citations, and human confirmation. Peer benchmarks are an unproven option, not an existing capability.

`kvasir-inc/flusswaechter` · Concept documentation · Swiss privacy and security review required before processing real data

---

## The Hypothesis: Swiss SMEs May Lose 2–5% of Indirect Spend

Switzerland counts **629,975 of 631,801 market-economy enterprises with fewer than 250 employees**; **567,551 are micro-enterprises — 89.8%** `[E: BFS STATENT CSV 2024]`. These are employee/headcount bands, **not FTE**, and do not prove that every small firm lacks accounting help. Meanwhile:

- **Recurring vendor spend may leak 2–5% per year `[A]`** through duplicate payments, renewal hikes, unused licenses, FX/PSP fees, and VAT errors. Reviewed sources do not measure this rate across Swiss SME indirect spend; CHF 80k–400k × 2–5% gives **CHF 1.6k–20k**, not a proven recoverable saving.
- **Every incumbent is structurally blind to peer pricing.** bexio and Abacus know what *you* pay Swisscom — and will never publish that their other customers pay 30% less; it's adversarial to their vendor relationships. Accounting tools reconcile; they don't compare.
- **Card-first spend suites (Pleo, Moss, Yokoy) demand full migration** — new cards, new workflows, per-seat fees — to see *card* spend only. A Swiss GmbH with a PostFinance account and legacy supplier invoices is unserved.
- **Consultants and renegotiation services (e.g., Sparquai at ~CHF 290/mo) put a human on the phone** — expensive, opaque, and not what a 12-person GmbH wants between two sprints.

**German benchmark (KfW-Mittelstandspanel 2024): SMEs spend ~32 hrs/month *per company* on legal-admin compliance (median 15 hrs) — German data; Swiss impact not measured** `[E: KfW Research Fokus 495, Apr 2025]`. The leakage itself is never quantified because no tool has ever had the peer data to quantify it.

## Historical Four-Pillar Concept — Current Pilot Narrowed

> Only manual `camt.053` candidate review is in the current pilot. The pillars below are historical hypotheses; benchmarks, mobile/PWA, autonomous agents, and white-label GA are deferred.

| Pillar | What it does | Why it's defensible |
|---|---|---|
| **1. Zero-Migration `camt.053` Forensics** | Upload bank statements (ISO 20022 `camt.053/054` XML/CSV) + AP invoice PDFs. Deterministic + confidence-gated multimodal extraction finds duplicate payments, silent renewal price-creep, zombie SaaS seats, FX/PSP fee leakage, VAT miscoding. | Works with **any** Swiss bank export — UBS, ZKB, Raiffeisen, PostFinance, Revolut. No ERP migration, no card switch, no bank credentials stored (user uploads files; read-only aggregation optional). |
| **2. Anonymized Swiss Vendor Price-Benchmark Ledger** | *"You pay CHF 189/mo for vendor X. Peer median across n=340 Swiss GmbHs of your size and sector: CHF 134/mo."* `[ILLUSTRATIVE EXAMPLE — no corpus exists pre-launch]` Longitudinal, sector/size-normalized, opt-in aggregation. | **The data asset nobody can copy.** Incumbents won't build it (vendor-relationship optics); chat-agent point tools (Scyron, Phacet) have no longitudinal corpus; it **compounds per client-month** and appreciates as detection commoditizes. |
| **3. Mobile Renewal Radar** | Snap a vendor renewal notice or invoice with your phone; the PWA reads the price change, new term, and notice deadline — then alerts you **45 days before every *Kündigungsfrist*** (cancellation window). 1-click cancellation/renegotiation **letter templates the user sends themselves**. | The year-round retention anchor. The audit pays for itself in month 1; the radar keeps earning every quarter when drift returns — the exact re-earn mechanism that killed one-and-done competitors. |
| **4. Fiduciary White-Label Channel** | *Treuhänder* run up to 15 client mandates under their own brand, with white-label PDF leak reports. | The highest-ARPU, lowest-CAC distribution route in Swiss SME software — and the channel incumbents won't copy quickly. Seeded corpus anonymizes across fiduciary books. |

## Historical System & Business Schemas — Superseded

> Panel-era diagrams are retained for history, not current architecture. They include external LLMs, autonomous agents, and the stopped benchmark flow. See [TECHNICAL_ARCHITECTURE.md](TECHNICAL_ARCHITECTURE.md) for the current boundary.

### 1. High-Level Logical Architecture

Pure cloud-native SaaS hosted in Switzerland (`revDSG` / `nFADP` aligned), combining a deterministic calculation core (~90% of runtime) with a stateless background AI-agent shell (~10% extraction, canonicalization, and support).

<!-- GitHub Mermaid target: v12.3.0 (checked 2026-12-22; baseline) -->
```mermaid
flowchart TB
    subgraph Clients["Client Surfaces (DE / FR / IT / EN)"]
        WebApp(["SME Web Dashboard"])
        MobilePWA(["Mobile PWA (Renewal Camera & Push)"])
        FidPortal(["Treuhand White-Label Portal"])
    end

    subgraph CloudCH["Swiss Cloud SaaS Core (Serverless / Scale-to-Zero)"]
        Gateway["HTTPS API & Auth Gateway"]
        Ingest["Confidence-Gated Ingestion Queue (camt.053 XML / CSV / AP PDF)"]
        DetCore["Deterministic Audit Engine (Exact CHF Math, Duplicate Hashes, Creep & VAT Rules)"]
        BenchEngine["Peer Benchmark Query & k-Anonymity Gate (50+ Peer Floor)"]
        AgentFleet["4 Autonomous Background Agents (Vendor SKU Match, Parser Heal, L10n, Tier-1 Support)"]
    end

    subgraph DataCH["Swiss Data Layer (revDSG Isolated)"]
        Vault[("Encrypted Document Vault (CH Object Storage)")]
        TenantDB[("Tenant Ledger DB (Row-Level Isolated Postgres)")]
        BenchDB[("Anonymized Benchmark MV (Normalized Aggregates Only)")]
    end

    subgraph ExtServices["Stateless External Cloud APIs"]
        ZDRLLM["Zero-Retention Vision & LLM API (OCR & Entity Extraction Only)"]
        Paddle["Paddle MoR & TWINT (Subscriptions & Swiss/EU VAT)"]
    end

    WebApp -->|HTTPS| Gateway
    MobilePWA -->|HTTPS| Gateway
    FidPortal -->|HTTPS| Gateway
    Gateway --> Ingest
    Paddle -->|Billing Webhooks| Gateway
    Ingest --> Vault
    Ingest -->|"OCR / Parse (No CHF Math)"| ZDRLLM
    ZDRLLM -->|Structured JSON| Ingest
    Ingest --> DetCore
    DetCore --> TenantDB
    TenantDB -->|"Opt-In HMAC Normalized Rows"| BenchEngine
    BenchDB -->|Peer Percentiles| BenchEngine
    BenchEngine -->|Aggregated Observations| BenchDB
    BenchEngine -->|"Ranked Leak Report + Templates"| Gateway
    AgentFleet -.->|"Async Upkeep (Under 3.5 hrs/wk Ops)"| Ingest
    AgentFleet -.->|"Vendor Taxonomy Updates"| BenchDB
```

### 2. High-Level Business Process

End-to-end self-serve B2B and fiduciary (*Treuhänder*) lifecycle — zero ERP migration, zero bank credential storage, zero human negotiation, and monthly recurring value regeneration.

<!-- GitHub Mermaid target: v12.3.0 (checked 2026-12-22; baseline) -->
```mermaid
flowchart LR
    subgraph P1["1. Zero-Touch Acquisition"]
        PreCheck(["SME or Treuhand Drops 1-Month camt.053"]) --> Teaser["Instant Free Leak Count & CHF Band"]
        Teaser -->|"Self-Serve Checkout (Paddle / TWINT)"| Sub["Active Subscription (CHF 79 / 149 / 249 per mo)"]
    end

    subgraph P2["2. Zero-Migration Intake"]
        Sub --> Upload["Upload camt.053 + AP PDFs or Snap Contract on Mobile PWA"]
        Upload --> Gate{"Extraction Confidence 93%+?"}
        Gate -->|Yes| Canon["Canonical Ledger Entries"]
        Gate -->|No| Digest["Batched Monthly Digest (Max 3 Clarifications)"]
        Digest --> Canon
    end

    subgraph P3["3. Forensic Audit & Flywheel"]
        Canon --> Audit["Deterministic Duplicate, Price-Creep, Zombie & VAT Check"]
        Canon -->|"If Opted In (Normalized)"| Pool[("Swiss Peer Price Corpus")]
        Pool -->|"Enforce k=50 Floor & Show n"| Bench["Sector & Size Peer Percentile"]
        Audit --> Grade["Grade Findings: Verified / Probable / Verify Yourself"]
        Bench --> Grade
    end

    subgraph P4["4. Self-Serve Recovery & Retention"]
        Grade --> Report["Monthly CHF Leak Report + White-Label PDF"]
        Grade --> Radar["45-Day Kündigungsfrist Mobile Alert"]
        Report --> Action["1-Click User-Sent Cancel / Renegotiate Letter"]
        Radar --> Action
        Action -->|"100% Savings Kept by Client"| Retain(["Next Month Statement & Quarterly Benchmark Refresh"])
    end

    Retain -.->|"Recurring Monthly Cycle"| Upload
```

## Why AI Wrappers & Incumbents Can't Copy This

1. **The report is prompt-derivable; the benchmark is not.** A competent fiduciary with ChatGPT can reproduce ~70% of the duplicate/creep findings from one export. Nobody — not OpenAI, not bexio — can synthesize an anonymized longitudinal peer-price ledger without a customer base that opted in. That's the moat.
2. **bexio/Abacus are structurally unwilling** to tell their own customers "you overpay vendor X vs. your peers" — it indicts their vendor ecosystem and their bookkeeping pitch.
3. **Pleo/Moss/Yokoy require card migration** — their business model *is* the card. We work with the statements you already have.
4. **Sparquai-style services scale humans, not software.** Their unit economics (CHF 290/mo, phone calls) can't reach the 5–20 FTE segment; our COGS is LLM batch analysis at CHF 4–7/user/month.
5. **Point agents (Scyron, Phacet, Kontera, Fiduza) are feature-sized** — chat agents and ingestion apps with no cross-bank continuity, no ledger, no fiduciary channel, no 45-day deadline engine.

## Canonical Pricing & Unit Economics

| Tier | Price | Includes |
|---|---|---|
| **Direct SME — Leak Audit** | **CHF 79/mo** | 1 bank feed, monthly Leak Report, Renewal Radar, letter templates, mobile PWA |
| **Direct SME — Benchmark Intelligence** | **CHF 149/mo** | + 3 feeds, quarterly deep audit, VAT miscoding checks, **Peer Price-Benchmark Ledger**, negotiation dossier |
| **Fiduciary White-Label** | **CHF 249/mo** | Up to 15 client mandates, white-label reports, multi-mandate portal, 20% referral program |

| Metric | Value |
|---|---|
| Illustrative post-gate scenario | Historical Y1–Y3 assumptions are not active pilot economics; see [FINANCIAL_MODEL.md](FINANCIAL_MODEL.md) and [PILOT_ECONOMICS.md](PILOT_ECONOMICS.md) |
| Y3 net ARPU / revenue / exit MRR | CHF 108.45 / 210,501.45 / 20,930.85 `[A]`; not ARR evidence or customer traction |
| Y3 blended gross margin | **90.54%** `[A]`; 90.80% monthly / 90.33% annual, not 91.8% |
| Y3 pre-tax scenario profit | **CHF 175,081.94**, not net income or a forecast |
| P25 pre-tax scenario profit Y1 / Y2 / Y3 | CHF 9,379.10 / 42,990.67 / 74,609.08 `[A]` |
| CAC / break-even / LTV / founder hours | CHF 49.75–83.25 `[A]` / ≈10–12 accounts `[A]` / withdrawn / unvalidated |

## Market Opportunity

- **Beachhead hypothesis:** Swiss SMEs in the 5–99 **employee** band (the claimed bands total 122,749 and still need a primary BFS tabulation) plus **12,772** NOGA-6920 accounting/fiduciary firms `[E: BFS STATENT/PXWeb 2024]`. The 100-employee band is not included; association-reachable firm counts are unverified.
- **Value scenario `[A]`:** CHF 80k–400k recurring spend × 2–5% = CHF 1.6k–20k potential exposure. Realized net savings and willingness to pay must be measured in a paid pilot.
- **DACH expansion:** deferred. ISO 20022 alignment does not establish identical bank implementations, vendor data, legal content, or zero-change expansion.
- Historical analysis: [`MARKET_POTENTIAL.md`](MARKET_POTENTIAL.md) · Active pilot inputs and evidence registers: [`PILOT_ECONOMICS.md`](PILOT_ECONOMICS.md) · Post-gate notice: [`FINANCIAL_MODEL.md`](FINANCIAL_MODEL.md)

## Historical 5-Specialist Consensus Scorecard (Wargame, 3 rounds, 15→2)

| Specialist | Score /135 | Note |
|---|---:|---|
| IT Architect | 96.0 | Deterministic core + parsers-as-data ingestion robustness |
| Business Analyst | 95.0 | Self-serve, zero-touch ops profile, trust-gated launch |
| **Innovator** | **91.8** | Benchmark flywheel converts D3 weakness into moat |
| Finance Expert | 88.0 | Re-earn-every-period retention; 90–93% margin |
| Market Analyst | 87.8 | Fragmented competition, unoccupied data-asset position |
| **Printed Consensus Mean** | **91.7 / 135.0** | Historical panel output only; dimension totals and final votes are inconsistent — see [WARGAMING_CONSENSUS.md](WARGAMING_CONSENSUS.md) correction note |

Kill-screen pedigree: selected *after* 13 of 15 original ideas were killed on live competitor evidence — including three Round-2 #1 contenders (e-invoice corridor, ZEV billing, withholding-tax radar) that died when the supply side was audited deeper. See [`WARGAMING_CONSENSUS.md`](WARGAMING_CONSENSUS.md).

## Solo-Dev + AI Agents Operating Footprint

| Function | Operator |
|---|---|
| Statement/PDF ingestion & confidence QA | AI agents (confidence-gated queues; <5% human taps) |
| Benchmark corpus aggregation & normalization | Deterministic pipelines + opt-in revDSG firewall |
| Tier-1 support (DE/FR/IT/EN) | Support agent with citations; escalations batch-cleared weekly |
| Format/price-list drift maintenance | Standards-watch agent (PSP price pages, bank format changes) |
| **Founder steady-state** | **< 3–3.5 hrs/wk**: review agent-drafted change reports, false-positive audits, fiduciary pilot oversight |

Proposed guardrails: **zero human negotiators** (user sends every letter), **zero funds custody** (qualified regulatory review still required), distinct SME/mandate contributors deduplicated across fiduciaries with one pre-aggregated value per SME per cell, source-cited candidate grades, and a small paid pilot before launch. `k ≥ 50` is only a coverage/suppression input, not an anonymity or legal safe harbor.

## Historical Monthly Leak Report — Superseded

Every report is a **ranked list of money**, not a dashboard:

- **Duplicate payments** — same IBAN + amount + invoice reference within a window, graded `Verified` with both source lines highlighted.
- **Silent renewal price-creep** — recurring vendor charges that stepped up since the last period ("VendorSoft AG: CHF 189 → CHF 246/mo, +30% since March, no new invoice on file").
- **Zombie SaaS & forgotten subscriptions** — recurring charges nobody can name, with per-vendor annualized cost.
- **FX/PSP fee leakage** — method-mix and conversion-fee drift on cross-border receipts.
- **VAT miscoding anomalies** — recurring suppliers whose coded rate drifted from the invoice evidence.
- **Peer benchmarks** — every recurring vendor contract above the `k ≥ 50` observation floor, sector/size-normalized, with explicit `n=`.
- **The letter drawer** — 1-click cancellation, credit-request, and renegotiation letter drafts (DE/FR/IT/EN) for every flagged position. **You send them; we never do.**

## Current Security Review

`@cyber-security` gave **final AC5 approval** after all required wording and consistency fixes: [final approval](https://github.com/kvasir-inc/flusswaechter/issues/1#issuecomment-8257750363). Residual inference, residency, erasure, small-sample, and qualified-legal-review risks remain explicit in [VALIDATION_REPORT.md](VALIDATION_REPORT.md).

## Historical Trust Architecture — Superseded

| Mechanism | Purpose |
|---|---|
| Finding grades: `Verified` / `Probable` / `Verify Yourself` | One false accusation can kill word-of-mouth in the tight-knit Swiss SME scene — grading is the engineered defense |
| Source-line citations on every finding | The report is auditable by the customer's own fiduciary, line by line |
| 10-fiduciary vouching cohort before public launch | Trust cold-start solved by co-ownership of the accuracy record |
| `k ≥ 50` suppression + explicit `n=` | No benchmark is ever published on thin data |
| UWG comparative-publication discipline (Art. 3 Abs. 1 lit. e SR 241; BGE 132 III 414) | Public Index stays **category-level** until a vendor exceeds `k ≥ 200`; named vendor benchmarks are subscriber-gated with full SKU methodology and `n=`; neutral statistical phrasing — never "vendor X overcharges"; no self-favoring in any published ranking |
| Read-only ingestion; no credential custody | camt.053 files come from the user's own e-banking export |
| Swiss-hosted, revDSG/nFADP-aligned aggregation | The privacy posture is a purchase criterion, not a footnote |

## Design Principles (Solo-Operator Law)

1. **Deterministic core, agentic shell.** Every CHF amount is computed by versioned, regression-tested code. LLM agents extract, classify, explain, and support — they never assert a number.
2. **Confidence-gated queues, not tickets.** Sub-threshold extractions batch into one monthly digest per user — the anti-"panic-support" pattern that kills solo SaaS.
3. **Re-earn the fee every period.** Monthly leak-drift + quarterly benchmark refresh + 45-day *Kündigungsfrist* alerts. A month where the report says "all clear" is the *product working*, not churn risk.
4. **Decline-gate the edge cases.** Exotic feeds and bespoke integrations are politely declined — the support swamp is avoided by refusing to enter it.
5. **Counter-cyclical portfolio fit.** Flusswächter runs flat monthly all year. *(Round-5 update: the originally paired sibling repo `kvasir-inc/nebenkost` was **archived as Post-Audit Kill #14** in the primary-source post-audit; the confirmed **Winner #2 sibling is [`kvasir-inc/indexguard`](https://github.com/kvasir-inc/indexguard)** — the Contractual Revenue & `BFS LIK` Indexation Radar. Any combined portfolio claims are `[CONDITIONAL PRE-LAUNCH HYPOTHESIS]`.)*

## Roadmap Highlights

- **Phase 1 — gated pilot:** one bank/product’s version-tested `camt.053`, duplicate candidates, observed payment changes, recurring-charge inventory, and human review for 5 paid fiduciary design partners covering 10–15 distinct SMEs.
- **Phase 2 — only if pilot gates pass:** measured paid retention, per-mandate economics, and a separately authorized one-SKU benchmark feasibility pilot.
- **Deferred:** external LLMs, autonomous agents, mobile/PWA, VAT/FX/seat-usage verdicts, fiduciary white-label GA, DACH expansion, and benchmark publication.

## FAQ

**Is this another "AI wrapper"?**
No — and the wargame killed two genuine wrappers to prove the filter works. The wrapper layer here (LLM extraction/explanation) is deliberately thin; the products are a deterministic calculation core and a **data asset** (the peer-price ledger) that gets more valuable as LLMs get cheaper.

**Do you store my bank credentials?**
No credential-based connection is proposed for the MVP. SIX publishes SPS 2026 Cash Management IG v2.3 and Business Rules v3.3 (2026-02-20, effective 2026-11-14): `camt.053` is the account statement and `camt.054` a debit/credit notification. Fields and implementations vary; no universal coverage or completeness is claimed. We never hold, move, or touch money.

**What happens when the report says "no findings"?**
That's the product working. The Renewal Radar and the quarterly benchmark refresh keep earning the fee; drift always returns.

**Which banks work?**
Only the bank/product/version explicitly tested in the pilot. Add another only after its export and use case pass. Ordinary CSV has no established common Swiss column dictionary.

**Why should I trust the peer benchmarks?**
No peer corpus exists. Any future benchmark needs separate opt-in, distinct SME/mandate contributors deduplicated across fiduciaries, one pre-aggregated value per SME per cell, comparability and selection-bias analysis, and independent privacy/legal review. HMAC and `k ≥ 50` are not anonymization guarantees.

**What does this cost my fiduciary relationship?**
Nothing — it strengthens it. The fiduciary tier white-labels the output so your *Treuhänder* can present the Spend Health Review under their own brand.

---

## Documentation Index

| File | Contents |
|---|---|
| [`README.md`](README.md) | This page — executive overview & Mermaid architecture/process schemas |
| [`BUSINESS_PLAN.md`](BUSINESS_PLAN.md) | Strategy, GTM, roadmap, risks |
| [`VALUE_PROPOSITION.md`](VALUE_PROPOSITION.md) | Full Value Proposition Canvas (SME + Treuhänder), the <2-minute "Aha!", worked value math |
| [`MARKET_POTENTIAL.md`](MARKET_POTENTIAL.md) | TAM/SAM/SOM, competitive teardown, demand evidence |
| [`TECHNICAL_ARCHITECTURE.md`](TECHNICAL_ARCHITECTURE.md) | Ingestion, deterministic engine, agent fleet, Swiss hosting |
| [`FINANCIAL_MODEL.md`](FINANCIAL_MODEL.md) | Pricing, unit economics, 3-year projections |
| [`WARGAMING_CONSENSUS.md`](WARGAMING_CONSENSUS.md) | Historical panel record with correction notes |
| [`VALIDATION_REPORT.md`](VALIDATION_REPORT.md) | Evidence register, feasibility, top risks, financial reconciliation, and pilot decision |
| [`MADR-0001`](docs/adr/0001-gated-audit-first-pilot.md) | Proposed gated audit-first decision; benchmark deferred |

No current portfolio or sibling-product conclusion is made in this spike. The unavailable `round5_market_analyst.md` artifact is `[U]` and is not relied upon.

---

*Flusswächter · kvasir-inc · Zurich, Switzerland · contact: see repo maintainer*
