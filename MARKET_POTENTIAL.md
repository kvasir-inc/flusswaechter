# MARKET POTENTIAL — `Flusswächter` (`kvasir-inc/flusswaechter`)
**Zero-Migration Swiss SME Spend-Leakage Auditor & Anonymized Swiss Vendor Price-Benchmarking Platform**
*Author: Market Agent (Market Analyst lens) · Status: Round 4 canonical · Date: 2026-12-31 · Consensus Mean: 91.7/135.0 (5/5 unanimous)*
*Tagging: `[E]` = externally verified fact with named source · `[A]` = explicit planning assumption (owned by this document, challenge via `WARGAMING_CONSENSUS.md`)*

---

## 1. Product thesis in one paragraph

Swiss SMEs (5–100 FTE) and their fiduciaries (*Treuhänder*) upload bank **`camt.053/054` XML/CSV** statements and AP invoice PDFs — **zero ERP migration, zero corporate-card switch, zero bank-credential custody** — and a deterministic + confidence-gated multimodal pipeline surfaces **duplicate payments, silent renewal price-creep, zombie SaaS licenses, FX/PSP fee leakage and VAT-coding anomalies**, then benchmarks every recurring Swiss vendor contract against an **anonymized, longitudinal Swiss SME peer-price ledger**: *"You pay CHF 189/mo for vendor X; peer median across n=340 Swiss GmbHs is CHF 134/mo."* Findings are graded `Verified / Probable / Verify-Yourself` with source-line citations; every recurring contract feeds the 45-day *Kündigungsfrist* renewal radar (mobile push + PWA capture of renewal notices). Every finding ships with a 1-click **user-sent** cancellation/renegotiation letter — **no human negotiators, no funds custody, no advice**.

---

## 2. Macro & structural demand drivers `[E]`

### 2.1 The buyer pool is large, fragmented and under-tooled
- **629,975 KMU (1–249 FTE) among 631,801 total enterprises (2024)** — 99.7% of all firms; **567,551 are micro-enterprises (<10 FTE, 89.8%)** and 52,618 are small (10–49 FTE) `[E: BFS STATENT 2024, published Aug 2026]`.
- The addressable band for Flusswächter — firms with 5–100 FTE — numbers **~122,700 firms** (5–9: 63,988 · 10–19: 33,667 · 20–49: 18,951 · 50–99: 6,143) `[E: BFS STATENT 2024 size bands]`; the "meaningful recurring indirect spend" filter is applied in §3 `[A]`.
- **12,772 firms** operate in Buchführung/Wirtschaftsprüfung/Steuerberatung/Treuhand (NOGA 6920, 2024) `[E: BFS STATENT, via ValIndex/TransactionPartner industry reports]`; the association-reachable core is ≈ **5,100 firms** (TREUHAND|SUISSE ~4,300 members `[E: treuhandsuisse.ch]`, EXPERTsuisse ~800 member firms `[E: valindex.ch]`). This is the single most leveraged distribution asset in the plan (§5).

### 2.2 Payment & AP drag is measurable, chronic and rising
- **42% of Swiss B2B invoices are paid late**; chasing costs 2–5% of the overdue amount; total late-payment drag ≈ **3–5% of turnover** `[E: BePaid 2025]`.
- Swiss SMEs pay suppliers on average after **37 days** (vs. 30-day terms); **80%+ experienced payment delays** in the last 12 months `[E: Coface Payment Practices, Switzerland, 2025]`.
- `[E: Intrum European Payment Report 2025 — CH country report]` corroborates elevated late-payment prevalence. Every duplicate or mis-coded payment in this environment flows through bank statements that **Swiss banks have emitted as ISO 20022 `camt.053/054` since 2016** — the input format is standardized by regulation, which is why a zero-migration parser is feasible at solo-dev economics `[E: ISO 20022/SIX SIS mandate]`.

### 2.3 Vendor & SaaS spend waste is quantified and large
- Organizations use only **54% of the licenses they pay for** `[E: Zylo 2026 SaaS Management Index]`; mid-market audits typically recover **15–25% of software spend** `[E: Procr.io mid-market SaaS audit, Jul 2026; Productiv: 53% unused licenses]`.
- The average SaaS portfolio carries **~7 duplicate subscriptions** `[E: Zylo via stackstoneadvisory 2026]`; first-time audits of SME stacks find **20–35% of spend wasted** `[E: Beancount, "The Quiet SaaS Leak," Aug 2026]`.
- `[A1]` A 10–50 FTE Swiss SME spends CHF 80k–400k/yr on recurring indirect vendor spend (SaaS, telecom, insurance, energy, logistics, leasing, marketing tools). At a conservative 2–5% leakage rate that is **CHF 2k–20k/yr recoverable per firm** — the value equation that makes CHF 79–149/mo trivially rational (Finance Expert's ≥10× rule, R1).

### 2.4 The 2026 vendor-side repricing asymmetry (why the leak re-opens every year)
- SaaS vendors increasingly run **annual/algorithmic price increases and seat-true-up mechanics** while Swiss SME contracts carry **silent auto-renewal (stillschweigende Verlängerung) clauses with tight *Kündigungsfristen*** `[A2: synthesis of Zylo/Procr SaaS-pricing findings + standard Swiss B2B contract practice; not a single-statistic claim]`.
- Consequence: the leakage re-creates itself after every cleanup — which is precisely the retention mechanic (Finance Expert charter test #5, "re-earn the fee every month"). Flusswächter's renewal radar (45-day pre-deadline push, mobile capture of renewal notices) operationalizes this: **the vendor reprices automatically; the SME's counter-move is automated for CHF 79–149/mo.**

### 2.5 Why the demand curve steepens in 2026–2027
- AI-native procurement/pricing on the **vendor side** (dynamic quotes, seat audits) vs. Excel + memory on the **SME side** — a widening asymmetry `[A3]`.
- The ingestion substrate is commoditized (§4), meaning the *cost of serving* is falling faster than the *size of the leak* — the window where a solo operator can build the benchmark corpus before platform players bother is 18–36 months `[A4]`.

---

## 3. Bottom-up TAM / SAM / SOM (explicit formulas)

### 3.1 Swiss beachhead
| Step | Formula | Result | Status |
|---|---|---|---|
| CH SME universe | BFS STATENT 2024: 631,801 enterprises / 629,975 KMU | 629,975 | `[E: BFS]` |
| Addressable band | Firms 5–100 FTE with ≥CHF 50k/yr recurring indirect spend (≈ 20–25% of the ~122,700 5–100-FTE firms `[E]`) | **≈ 120k–125k firms** | `[A5]` |
| Realistic annual WTP | CHF 79–149/mo × 12 = CHF 948–1,788/yr; assume 35% take the CHF 79 tier, 25% the CHF 149 tier, 40% non-buyers | blended paid ARPU ≈ **CHF 1,100/yr** | `[A6]` |
| **TAM (CH, theoretical)** | ~122,700 firms (5–100 FTE `[E]`) × CHF 1,100 blended | **≈ CHF 135M/yr** | `[A]` |
| **SAM (CH, self-serve-ready)** | Firms whose finance owner would self-serve a read-only audit without a sales call (≈ 15–20% of band) | **≈ 18k–25k firms → CHF 20–27M/yr** | `[A7]` |
| Fiduciary multiplier | ≈12,800 NOGA-6920 firms `[E]` (association-reachable ≈ 5,100 `[E]`) × avg 8–15 mandates each `[A]` | up to **40k–190k client relationships** one channel away | `[A8]` |
| **Y3 SOM — base case (P50)** | ~150 direct SMEs × CHF 105 blended/mo `[A9: 60/40 mix of CHF 79/149]` + ~18 fiduciary mandates × CHF 249/mo | **≈ CHF 245k ARR** (≈ CHF 160–220k solo net at 90–93% gross margin `[E: CONSENSUS_DECISION §3]`) | `[A9]` |
| **Y3 SOM — upside (benchmark panel scaled)** | 300–500 direct SMEs + 50–80 fiduciary mandates + anonymized benchmark data products (category price reports at CHF 290–590 one-off) | **CHF 460k–830k ARR** | `[A10]` |
| **P25 downside** | Trust-gate slows conversion; 80–100 direct + 10 fiduciary | CHF 120k–150k ARR | `[A]` |

### 3.2 DACH expansion (Phase 2, from Y2–Y3)
- Germany: **~3.4M KMU** and ISO 20022 `camt.053` universally standard `[E: ISO 20022 EU-wide payment-market adoption; DE KMU count per IfM Bonn ~3.4M — pin vintage in FINANCIAL_MODEL.md]`.
- The forensic engine is format-identical; only the benchmark panel needs per-country build-out (DE telecom/insurance/SaaS vendors). AT adds ~360k KMU `[E: WKO KMU statistics]`.
- Expansion is **data-led**: each country multiplies the benchmark corpus value, not just the seat count — DE/AT peer medians raise benchmark credibility for CH export-facing clients `[A11]`.

### 3.3 Why SOM is capped by trust, not by demand
The verified demand datum (42% late payments, 54% unused licenses, Sparquai selling the same job at CHF 290+/mo with human phone calls `[E: sparquai.site]`) establishes WTP. The binding constraint is the **false-positive trust gate**: a wrong "you were double-billed by Post" accusation in the tight-knit Swiss SME scene is unrecoverable word-of-mouth damage `[E: Finance Expert R1/R2 trust analysis]`. Hence the mandatory launch gate — 10-fiduciary vouching cohort before public launch — is a *market-access* requirement, not just an ops nicety.

---

## 4. Competitive teardown matrix — complete Dec-2026 field (all live players uncovered by all 5 specialists)

Legend: ✅ = yes · ⚠️ = partial/limited · ❌ = no. Columns: **(1)** Migration required to adopt, **(2)** `camt.053` native ingestion, **(3)** Forensic duplicate/creep audit of *historical* statements, **(4)** Cross-SME anonymized Swiss vendor price benchmarks, **(5)** Fiduciary white-label/multi-mandate, **(6)** Verified public pricing.

| Competitor | (1) Migration | (2) camt native | (3) Forensic audit | (4) CH benchmarks | (5) Fiduciary WL | (6) Verified pricing |
|---|---|---|---|---|---|---|
| **Flusswächter** | ❌ none (file upload) | ✅ | ✅ core | ✅ **proprietary corpus** | ✅ CHF 249/mo | CHF 79 / 149 / 249 per mo |
| **Pleo** (DK) | ✅ corporate cards + receipt flow | ⚠️ bank feeds | ⚠️ expense-level only | ❌ | ❌ | £8–18/user/mo `[E: pleo.io]` |
| **Moss** (DE) | ✅ cards + modules | ⚠️ | ⚠️ | ❌ | ❌ | free ≤3 users; quote above `[E: getmoss.com]` |
| **Payhawk** (UK/BG) | ✅ cards + AP | ⚠️ | ⚠️ 2/3-way match | ❌ | ❌ | £149/mo Growth; AI agents $299+ `[E: payhawk.com]` |
| **Spendesk** (FR) | ✅ cards + AP | ⚠️ | ⚠️ duplicate detection | ❌ | ❌ | quote-only `[E: spendesk.com]` |
| **Perk Spend (ex-Yokoy, Zürich-founded)** | ✅ enterprise card programme | ⚠️ | ⚠️ AI validation | ❌ | ❌ | $9–13/user/mo `[E: perk.com]` |
| **Soldo** (UK/IT) | ✅ budget wallets | ⚠️ | ❌ | ❌ | ❌ | from £27/mo `[E: soldo.com]` |
| **bexio** | ✅ full ERP adoption | ✅ (banking module) | ❌ | ❌ | ⚠️ Treuhandpakete CHF 10–19/client/mo `[E: treuflow.ch]` | from CHF 35/mo `[E: bexio.com]` |
| **AbaNinja / Abacus** | ✅ ERP ecosystem | ✅ | ❌ | ❌ | ⚠️ AbaPlato portal CHF 1–9/client/mo; AI CHF 0.05/box `[E: treuflow.ch]` | AbaPlato CHF 78/user/mo `[E: treuflow.ch]` |
| **Accounty (SEBONA Treuhand)** | ⚠️ booking workflow | ✅ `camt.053/054` + KI-Belegerkennung | ❌ (booking, not forensic) | ❌ | ⚠️ targets Treuhänder | **CHF 29/mo all modules** `[E: sebona-treuhand.ch — IT R3 §F5a]` |
| **norman.finance** | ⚠️ solo/SME bookkeeping | ✅ KI-Belegerkennung | ❌ | ❌ | ❌ | CHF 9/mo Pro (Einzelfirma) `[E: norman.finance comparison]` |
| **Numezis** (Geneva-hosted) | ✅ admin-agent platform | ⚠️ documents/payments | ⚠️ preps/controls, not forensic statement audit | ❌ | ⚠️ "Fiduciaries" solution page | Starter CHF 0 / Plus CHF 12 / Pro CHF 24 per user; Platform CHF 99 / Autopilot CHF 399 / Complete CHF 1,999 per company/mo `[E: numezis.com/pricing]` |
| **Fiduza** (Zürich, founded 2026) | ⚠️ works *with* existing books (Banana, bexio, Crésus, Topal, Winbiz…) | ✅ bank reconciliation + statement ingest | ❌ (booking prep, not forensic) | ❌ | ⚠️ Kundenportal für Treuhänder | CHF 49/mo first company + CHF 15/each; CHF 0.25/booking credits; DE/FR/IT/EN; MCP server for ChatGPT/Claude `[E: fiduza.com]` |
| **Scyron.ai** | — fiduciary/AI accounting automation | — | — | ❌ | — | `[E via R3 docket; public pricing not re-verified in MA searches — flag]` |
| **LumaBill** | ⚠️ | ✅ camt import + KI matching | ❌ | ❌ | ⚠️ | CHF 19–29/mo `[E: lumabill.ch — IT R3 §F5b]` |
| **Axolot** | ⚠️ | ✅ `camt.053` categorization, 30+ CH banks | ❌ | ❌ | ❌ | `[E: axolot.ch — IT R3 §F5d]` |
| **Phacet** | ⚠️ CFO/KMU AI agents over card+bank data | ✅ | ⚠️ duplicate/subscription detection agents (5–15% savings claim) | ❌ | ❌ | `[E: phacetlabs.com — IT R3 §F5e]` |
| **Saldora** | banking infra | ✅ `camt.053/054`, pain.001, SIX-validated | ❌ | ❌ | ❌ | `[E: saldora.ch — IT R3 §F5c]` |
| **Aboscan** (consumer) | ❌ | ✅ camt/CSV/PDF/screenshots | ⚠️ subscription finder only | ❌ | ❌ | €24.99 one-off `[E: aboscan.app — IT R3 §F5f]` |
| **Sparquai** (CH) | ❌ files + phone call | ⚠️ manual submission | ✅ Abo- & Ausgabenregister, KI + human check | ❌ | ❌ | **CHF 290 / 590 / 890 per month**, call-based, no self-serve, min 3-month `[E: sparquai.site]` |
| **Klyrenta** (CH, new entrant) | ❌ pre-*payment* checker (AP gate, not historical audit) | ❌ page-based PDF upload | ⚠️ duplicate supplier invoices, changed-IBAN/fraud checks pre-payment | ❌ | ❌ | free 40 pages; CHF 49/100 pages; CHF 39/mo (200 pages); CHF 129/mo (1,000) `[E: klyrenta.ch]` |
| **Kostenradar** (DE, self-hosted) | ⚠️ | — | ⚠️ | ❌ (DE scope) | ❌ | `[E via R3 docket; DE market only]` |
| **ki-blick.ch** (CH consultancy) | service, not SaaS | — | ⚠️ AI invoice-audit service | ❌ | ❌ | benchmark CHF 50–200/mo `[E: ki-blick.ch]` |

### The verified whitespace (0-competitor intersection)
Across **22 live rows**, the intersection **`camt.053`-native + zero-migration + historical forensic audit + cross-SME anonymized Swiss vendor price benchmarks + fiduciary white-label at self-serve pricing** is occupied by **exactly no one** `[E: absence verified across every row above]`. The audit alone is *feature parity territory* (Accounty CHF 29, LumaBill CHF 19–29, Phacet agents) — which is why the canonical consensus spec makes the **benchmark corpus the moat** and the audit the onboarding hook (IT Architect R3 §F5/F6: the only data asset in 15 ideas across 3 rounds that no incumbent has, can cheaply build, or is incentivized to build). Sparquai at **CHF 290–890/mo call-based** is the WTP proof: the same job, delivered *with humans and no self-serve onboarding*, clears 3–11× our price — leaving the self-serve, benchmark-armed segment to us.

---

## 5. Search intent, organic channels & the fiduciary multiplier

### 5.1 Keyword clusters (DE / FR / IT)
- **DE (primary):** "Doppelzahlungen finden", "doppelt bezahlte Rechnungen", "Abos kündigen Firma", "SaaS Kosten senken KMU", "Ausgaben prüfen KMU", "Kostenleak", "Vertragsfristen verpassen", "Kündigungsfrist Software". Modest volume but **high intent and zero incumbent content dominance** `[A12: volume estimates pending SEO-tool check in TECHNICAL_ARCHITECTURE.md §GTM]`.
- **FR (Romandie):** "vérifier ses abonnements entreprise", "dédoublonner les factures", "coûts récurrents PME" — structurally unserved by German-first competitors `[A13]`.
- **IT (Ticino):** "verificare abbonamenti azienda", "costi ricorrenti PMI" — same pattern `[A13]`.
- **Free-tool funnel:** "Abo-Scanner für Firmenkonto" (single-file instant leak teaser, CHF 0, one page = the entire top of funnel; Aboscan proves one-off parsing demand at €24.99 `[E]`).

**UWG comparative-publication guardrails (binding, added in the Round-5 audit):** comparative price statements are lawful in Switzerland only if they are objective, truthful and verifiably apples-to-apples, with the comparison bases disclosed (UWG Art. 3 Abs. 1 lit. e, SR 241; BGE 132 III 414; BGE 125 III 286). Therefore: (1) the public **Quarterly Price Index** publishes **category-level** medians until a vendor exceeds `k ≥ 200`; (2) **named vendor benchmarks are subscriber-gated** behind full SKU methodology + explicit `n=`; (3) neutral statistical phrasing only — never "vendor X overcharges"; (4) no self-favoring in any published ranking (Faire-Werbung case 138/20); (5) a pre-launch legal opinion on aggregate commercial speech is a Phase-1 checklist item.

### 5.2 The quarterly PR engine (unique to a data-moat product)
- **"Swiss SME Telecom & SaaS Price Index"** — a quarterly, anonymized, n-disclosed benchmark report (e.g., "median Swiss GmbH pays CHF 74/mo for a 50/10 fibre line; 25th percentile CHF 49") is inherently press-quotable (NZZ/Blick/Inside-IT class outlets covered unclaimed-WHT "billions" angles the same way `[E: FI R1 E8 pattern]`) and is only publishable by whoever holds the corpus — i.e., us. Each issue is both PR and benchmark-tier lead gen `[A14]`.

### 5.3 Fiduciary multiplier dynamics
- Channel math: CHF 249/mo white-label × 15 mandates means a fiduciary effectively resells at ~CHF 16.60/mandate/mo cost — well under the CHF 50–200/mo `[E: ki-blick.ch benchmark]` or CHF 290+/mo `[E: sparquai.site]` alternatives, so margin is theirs to keep. Each onboarded fiduciary (a) imports batch volume that grows the benchmark corpus, (b) vouches publicly for false-positive discipline, (c) refers direct SME accounts they decline to serve `[A15]`.
- Launch gate (consensus-locked): 10-fiduciary vouching cohort; `Verified/Probable/Verify-Yourself` grading on every finding; benchmarks suppressed below **k ≥ 50** normalized observations with explicit `n=` disclosure; revDSG/nFADP aggregation opt-in; Swiss-hosted storage `[E: CONSENSUS_DECISION §3 guardrails]`.

---

## 6. Market risks & defenses

| # | Risk | Class | Defense |
|---|---|---|---|
| R1 | **False-positive trust collapse** (one wrong accusation kills word-of-mouth) | Existential | `Verified` grade only on deterministic hash/IBAN/invoice matches; `Probable` requires corroboration; `Verify-Yourself` for the rest; every finding cites the source statement line. 10-fiduciary gate pre-launch `[E: consensus lock]`. |
| R2 | **bexio/Abacus ships a "cost check" feature** | High | Structurally unlikely: they monetize their own bookkeeping worldview; a cross-client price corpus requires ingesting *competitor-agnostic* data they don't hold `[E: IT R3 §F5/F6 reasoning]`. Defense: benchmark panel + fiduciary neutrality (works with any bank/ERP export). |
| R3 | **Phacet/Sparquai-class entrant copies the audit** | Medium | Expected and survivable — audit is the hook, not the moat. The copyable layer is the feature; the non-copyable layer is 12–24 months of longitudinal Swiss price points `[A16]`. Speed-to-corpus is the real race. |
| R4 | **Benchmark cold-start** (no credibility below ~k=50 per vendor category) | Medium | Launch audit-only pricing (CHF 79) first; benchmark tier gated at corpus maturity; publish `n=` honestly from day one (suppression is itself a trust signal) `[E: consensus guardrail; A17]`. |
| R5 | **revDSG/nFADP aggregation scrutiny** | Medium | Explicit opt-in aggregation firewall, Swiss hosting, no resale of client data, documented legal review before benchmark tier ships `[E: consensus guardrail]`. |
| R6 | **SME churn after first "aha"** (cleanup done → why pay?) | Medium | Monthly re-earn design: renewal radar (45-day Kündigungsfrist pushes), price-drift alerts, and the benchmark tier that re-benchmarks every quarter. Finance models 1.5–2% monthly churn only if the monthly report stays decision-relevant `[A18]`. |
| R7 | **Card-suite giants (Pleo/Moss/Payhawk) add forensic audit** | Low–Med | Their economics are per-card/transaction — they monetize spend *flow*, not spend *truth*; benchmark corpus is outside their roadmap incentives `[A19]`. |

---

## 7. Canonical alignment
- Pricing: **CHF 79/mo** (Leak Audit + Renewal Radar) · **CHF 149/mo** (+ Peer Price-Benchmark Intelligence) · **CHF 249/mo** Fiduciary White-Label (≤15 mandates). Gross margin ~90–93% `[E: CONSENSUS_DECISION §3]`.
- Year-3: **P50 base case ≈ CHF 245k ARR** (solo net CHF 160–220k at ~3 hrs/wk steady-state `[E: CONSENSUS_DECISION §3/§4]`); **benchmark-scaled upside CHF 460–830k ARR** `[A10]`; P25 ≈ CHF 120–150k.
- Anti-collision: zero human negotiators (no `Counterweight` overlap), zero custody/FINMA, zero MDR, zero fieldwork.

---

## 8. Sibling documents (this repository)
Full dossier at [`github.com/kvasir-inc/flusswaechter`](https://github.com/kvasir-inc/flusswaechter):
- [`README.md`](README.md) — product overview & quick facts
- [`BUSINESS_PLAN.md`](BUSINESS_PLAN.md) — GTM sequencing & fiduciary pilot design
- [`VALUE_PROPOSITION.md`](VALUE_PROPOSITION.md) — persona value math & finding taxonomy
- [`TECHNICAL_ARCHITECTURE.md`](TECHNICAL_ARCHITECTURE.md) — deterministic core, agent fleet, revDSG posture
- [`FINANCIAL_MODEL.md`](FINANCIAL_MODEL.md) — P50/P25 cashflow, churn & margin model (source of the canonical Y3 numbers)
- [`WARGAMING_CONSENSUS.md`](WARGAMING_CONSENSUS.md) — 3-round adversarial history, kill evidence & 5/5 sign-off

*(Round-5 portfolio note: the sibling repo `kvasir-inc/nebenkost` was **archived as Kill #14** in the primary-source post-audit — this repository is the portfolio's sole active product pending the Round-5B Slot-#2 decision.)*
