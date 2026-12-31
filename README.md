# Flusswächter — *We read your bank statements. And we know what your peers pay.*

> **Zero-migration Swiss SME spend-leakage auditor + the anonymized Swiss vendor price-benchmark ledger.**
> Upload your `camt.053`. Keep your bank, your ERP, your cards. Find every franc you're overpaying — and see what your Swiss peers actually pay. `[ILLUSTRATIVE EXAMPLE — pre-launch figures like "n=340" are placeholders]`

`kvasir-inc/flusswaechter` · Web + Mobile PWA · 🇨🇭 Swiss-hosted · revDSG/nFADP-aligned · 100% read-only analytics

---

## The Problem: Swiss SMEs bleed 2–5% of indirect spend, invisibly

Switzerland counts **629,975 KMU** (1–249 FTE) among **631,801** enterprises; **567,551 are micro-enterprises (<10 FTE) — 89.8% of all firms** `[E: BFS STATENT 2024]`. In firms this small there is no accounting department — the owner does the books in the evening, or a *Treuhänder* does. Meanwhile:

- **Recurring vendor spend (SaaS, telecom, insurance, energy, logistics) leaks 2–5% per year** through duplicate payments, silent renewal hikes, zombie licenses, FX/PSP fee creep, and VAT miscoding — money already spent, never itemized, never benchmarked.
- **Every incumbent is structurally blind to peer pricing.** bexio and Abacus know what *you* pay Swisscom — and will never publish that their other customers pay 30% less; it's adversarial to their vendor relationships. Accounting tools reconcile; they don't compare.
- **Card-first spend suites (Pleo, Moss, Yokoy) demand full migration** — new cards, new workflows, per-seat fees — to see *card* spend only. A Swiss GmbH with a PostFinance account and legacy supplier invoices is unserved.
- **Consultants and renegotiation services (e.g., Sparquai at ~CHF 290/mo) put a human on the phone** — expensive, opaque, and not what a 12-person GmbH wants between two sprints.

**German benchmark (KfW-Mittelstandspanel 2024): SMEs spend ~32 hrs/month *per company* on legal-admin compliance (median 15 hrs) — German data; Swiss impact not measured** `[E: KfW Research Fokus 495, Apr 2025]`. The leakage itself is never quantified because no tool has ever had the peer data to quantify it.

## The Solution: Four Pillars, Zero Migration

| Pillar | What it does | Why it's defensible |
|---|---|---|
| **1. Zero-Migration `camt.053` Forensics** | Upload bank statements (ISO 20022 `camt.053/054` XML/CSV) + AP invoice PDFs. Deterministic + confidence-gated multimodal extraction finds duplicate payments, silent renewal price-creep, zombie SaaS seats, FX/PSP fee leakage, VAT miscoding. | Works with **any** Swiss bank export — UBS, ZKB, Raiffeisen, PostFinance, Revolut. No ERP migration, no card switch, no bank credentials stored (user uploads files; read-only aggregation optional). |
| **2. Anonymized Swiss Vendor Price-Benchmark Ledger** | *"You pay CHF 189/mo for vendor X. Peer median across n=340 Swiss GmbHs of your size and sector: CHF 134/mo."* `[ILLUSTRATIVE EXAMPLE — no corpus exists pre-launch]` Longitudinal, sector/size-normalized, opt-in aggregation. | **The data asset nobody can copy.** Incumbents won't build it (vendor-relationship optics); chat-agent point tools (Scyron, Phacet) have no longitudinal corpus; it **compounds per client-month** and appreciates as detection commoditizes. |
| **3. Mobile Renewal Radar** | Snap a vendor renewal notice or invoice with your phone; the PWA reads the price change, new term, and notice deadline — then alerts you **45 days before every *Kündigungsfrist*** (cancellation window). 1-click cancellation/renegotiation **letter templates the user sends themselves**. | The year-round retention anchor. The audit pays for itself in month 1; the radar keeps earning every quarter when drift returns — the exact re-earn mechanism that killed one-and-done competitors. |
| **4. Fiduciary White-Label Channel** | *Treuhänder* run up to 15 client mandates under their own brand, with white-label PDF leak reports. | The highest-ARPU, lowest-CAC distribution route in Swiss SME software — and the channel incumbents won't copy quickly. Seeded corpus anonymizes across fiduciary books. |

## System & Business Schemas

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
| Gross margin | **~90–93%** (COGS: CHF 4–7/user/mo LLM batch + infra) |
| Retention anchor | Monthly leak-drift + quarterly benchmark refresh + 45-day *Kündigungsfrist* alerts — re-earns the fee every period |
| Blended CAC | ~CHF 85–115 `[PRE-LAUNCH HYPOTHESIS — per FINANCIAL_MODEL §4 channel table]` (SEO + fiduciary referrals + free-tool funnel); LTV:CAC ≈ 6–8× |
| Break-even | ≈ 12–18 paying accounts (mix-dependent; derived from fixed overhead CHF 12–15.5k/yr ÷ blended contribution ≈ CHF 110/mo) |
| Y3 P50 solo net | **CHF 160–220k/yr** (P25 downside ~CHF 66–75k after the corrected BSV self-employed AHV/IV/EO scale — see FINANCIAL_MODEL §6) |
| Steady-state founder ops | **< 3–3.5 hrs/wk** (agent-run ingestion QA, batched low-confidence queues, agent tier-1 support) |

## Market Opportunity

- **Beachhead:** Swiss SMEs 5–100 FTE (**~122,700 firms** of 629,975 KMU `[E: BFS STATENT 2024]`) + **≈12,800 accounting/fiduciary firms** (NOGA 6920 `[E: BFS STATENT 2024]`; association-reachable core ≈ 5,100: TREUHAND|SUISSE ~4,300 members + EXPERTsuisse ~800 member firms) as the B2B2C multiplier.
- **Conservative 2–5% leakage on CHF 80k–400k/yr recurring vendor spend = CHF 2k–20k/yr recoverable per SME.** Paying CHF 79–149/mo to recover CHF 3,000–15,000 is a 3–10× annual return the customer can verify within 30 days.
- **DACH expansion** (German `camt`/EBICS standard is identical) doubles TAM without code changes; the benchmark ledger re-seeds per market.
- Full analysis: [`MARKET_POTENTIAL.md`](MARKET_POTENTIAL.md) · Unit math: [`FINANCIAL_MODEL.md`](FINANCIAL_MODEL.md)

## 5-Specialist Consensus Scorecard (Wargame, 3 rounds, 15→2)

| Specialist | Score /135 | Note |
|---|---:|---|
| IT Architect | 96.0 | Deterministic core + parsers-as-data ingestion robustness |
| Business Analyst | 95.0 | Self-serve, zero-touch ops profile, trust-gated launch |
| **Innovator** | **91.8** | Benchmark flywheel converts D3 weakness into moat |
| Finance Expert | 88.0 | Re-earn-every-period retention; 90–93% margin |
| Market Analyst | 87.8 | Fragmented competition, unoccupied data-asset position |
| **Consensus Mean** | **91.7 / 135.0** | **5/5 unanimous winner #1** |

Kill-screen pedigree: selected *after* 13 of 15 original ideas were killed on live competitor evidence — including three Round-2 #1 contenders (e-invoice corridor, ZEV billing, withholding-tax radar) that died when the supply side was audited deeper. See [`WARGAMING_CONSENSUS.md`](WARGAMING_CONSENSUS.md).

## Solo-Dev + AI Agents Operating Footprint

| Function | Operator |
|---|---|
| Statement/PDF ingestion & confidence QA | AI agents (confidence-gated queues; <5% human taps) |
| Benchmark corpus aggregation & normalization | Deterministic pipelines + opt-in revDSG firewall |
| Tier-1 support (DE/FR/IT/EN) | Support agent with citations; escalations batch-cleared weekly |
| Format/price-list drift maintenance | Standards-watch agent (PSP price pages, bank format changes) |
| **Founder steady-state** | **< 3–3.5 hrs/wk**: review agent-drafted change reports, false-positive audits, fiduciary pilot oversight |

Hard guardrails baked into the product: **zero human negotiators** (user sends every letter), **zero funds custody** (100% outside FINMA/Banking Act), benchmark suppression below **k ≥ 50** observations with explicit `n=` on every claim, every finding graded `Verified / Probable / Verify Yourself` with source-line citations, launch gated on a 10-fiduciary vouching cohort.

## What's Inside a Monthly Leak Report

Every report is a **ranked list of money**, not a dashboard:

- **Duplicate payments** — same IBAN + amount + invoice reference within a window, graded `Verified` with both source lines highlighted.
- **Silent renewal price-creep** — recurring vendor charges that stepped up since the last period ("VendorSoft AG: CHF 189 → CHF 246/mo, +30% since March, no new invoice on file").
- **Zombie SaaS & forgotten subscriptions** — recurring charges nobody can name, with per-vendor annualized cost.
- **FX/PSP fee leakage** — method-mix and conversion-fee drift on cross-border receipts.
- **VAT miscoding anomalies** — recurring suppliers whose coded rate drifted from the invoice evidence.
- **Peer benchmarks** — every recurring vendor contract above the `k ≥ 50` observation floor, sector/size-normalized, with explicit `n=`.
- **The letter drawer** — 1-click cancellation, credit-request, and renegotiation letter drafts (DE/FR/IT/EN) for every flagged position. **You send them; we never do.**

## Trust Architecture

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

- **Phase 1 (MVP):** camt.053/CSV ingestion, Leak Report, letter drawer, mobile PWA capture, 5 seed vendor-benchmark categories, 10-fiduciary pilot cohort.
- **Phase 2:** Benchmark Intelligence tier GA (8–12 vendor categories), PSP/API feeds, fiduciary multi-mandate portal GA.
- **Phase 3:** DACH expansion (same ISO 20022 rails), APR-anomaly class expansion, annual "Spend Health Certificate" PDF for negotiation dossiers.

## FAQ

**Is this another "AI wrapper"?**
No — and the wargame killed two genuine wrappers to prove the filter works. The wrapper layer here (LLM extraction/explanation) is deliberately thin; the products are a deterministic calculation core and a **data asset** (the peer-price ledger) that gets more valuable as LLMs get cheaper.

**Do you store my bank credentials?**
No. `camt.053`/CSV files are uploaded from your own e-banking export — the format every Swiss bank emits is fixed by **Swiss Payment Standards v2.3 (SIX, 20.02.2026, effective 14 Nov 2026; `camt.053.001.08`)** `[E: SIX SPS v2.3]`. Any future direct bank connection would run over **SIX bLink** (Common API) — an admission-based platform, not a PSD2-style legal right (Switzerland has no PSD2); the MVP needs no bank credentials at all. We never hold, move, or touch your money.

**What happens when the report says "no findings"?**
That's the product working. The Renewal Radar and the quarterly benchmark refresh keep earning the fee; drift always returns.

**Which banks work?**
Any Swiss bank that produces ISO 20022 `camt.053` — which is effectively all of them (UBS, ZKB, Raiffeisen, PostFinance, BCV, Valiant, Revolut Business, …) `[E: SIX Swiss Payment Standards v2.3; UBS bLink activation docs]`.

**Why should I trust the peer benchmarks?**
Every benchmark shows its `n=`; nothing publishes below 50 normalized observations; aggregation is opt-in and anonymized at the boundary; and you can always see your own raw statements next to the claim.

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
| [`WARGAMING_CONSENSUS.md`](WARGAMING_CONSENSUS.md) | The 3-round adversarial record & 5/5 consensus decision |

**Sibling winner:** [kvasir-inc/indexguard](https://github.com/kvasir-inc/indexguard) — Contractual Revenue & `BFS LIK` Indexation Radar (Winner #2; replaces `kvasir-inc/nebenkost`, archived as Post-Audit Kill #14). Combined portfolio claims: `[CONDITIONAL PRE-LAUNCH HYPOTHESIS]`.

---

*Flusswächter · kvasir-inc · Zurich, Switzerland · contact: see repo maintainer*
